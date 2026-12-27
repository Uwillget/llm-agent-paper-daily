#!/usr/bin/env python3
"""
Edge-TTS segmented voiceover synthesis + exact timing + SRT & ASS subtitle generator.

Usage:
    python scripts/tts_engine.py papers/001-attention-is-all-you-need
"""

import asyncio
import json
import math
import os
import subprocess
import sys
from pathlib import Path
import edge_tts


DEFAULT_VOICE = "zh-CN-YunxiNeural"
DEFAULT_RATE = "+5%"
SAMPLE_RATE = 48000


def ffprobe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def fmt_srt_time(sec: float) -> str:
    ms_total = max(0, int(round(sec * 1000)))
    h = ms_total // 3600000
    m = (ms_total % 3600000) // 60000
    s = (ms_total % 60000) // 1000
    ms = ms_total % 1000
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def fmt_ass_time(sec: float) -> str:
    cs_total = max(0, int(round(sec * 100)))
    h = cs_total // 360000
    m = (cs_total % 360000) // 6000
    s = (cs_total % 6000) // 100
    cs = cs_total % 100
    return f"{h:d}:{m:02d}:{s:02d}.{cs:02d}"


def wrap_subtitle_text(text: str, max_chars: int = 34) -> str:
    """Split long subtitle lines into at most 2 balanced lines at natural punctuation."""
    t = text.strip()
    if len(t) <= max_chars:
        return t
    # Find punctuation near midpoint
    mid = len(t) // 2
    punc = "，。；：、！？,.;:!?"
    best_idx = -1
    best_dist = 999
    for i, ch in enumerate(t):
        if ch in punc and 6 <= i <= len(t) - 5:
            if ch == "." and t[i - 1].isdigit() and t[i + 1].isdigit():
                continue
            dist = abs(i - mid)
            if dist < best_dist:
                best_dist = dist
                best_idx = i
    if best_idx != -1:
        left = t[: best_idx + 1].strip()
        right = t[best_idx + 1 :].strip()
        if right:
            return f"{left}\\N{right}"
    # Fallback: split near midpoint without breaking ASCII words
    split_at = mid
    while split_at < len(t) - 3 and t[split_at].isascii() and t[split_at].isalnum():
        split_at += 1
    return f"{t[:split_at].strip()}\\N{t[split_at:].strip()}"


async def synth_one(text: str, out_mp3: Path, voice: str, rate: str, sem: asyncio.Semaphore):
    async with sem:
        for attempt in range(4):
            try:
                comm = edge_tts.Communicate(text=text, voice=voice, rate=rate)
                await comm.save(str(out_mp3))
                if out_mp3.exists() and out_mp3.stat().st_size > 200:
                    return
            except Exception as exc:
                if attempt == 3:
                    raise RuntimeError(f"Edge-TTS failed for '{text[:30]}...': {exc}") from exc
                await asyncio.sleep(1.2 * (attempt + 1))


def make_silence_wav(duration: float, out_wav: Path):
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-f",
            "lavfi",
            "-i",
            f"anullsrc=r={SAMPLE_RATE}:cl=mono",
            "-t",
            f"{duration:.4f}",
            "-c:a",
            "pcm_s16le",
            str(out_wav),
        ],
        check=True,
    )


def mp3_to_clean_wav(in_mp3: Path, out_wav: Path):
    # Trim excess digital silence at start/end while preserving natural cadence
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(in_mp3),
            "-af",
            "silenceremove=start_periods=1:start_silence=0.04:start_threshold=-48dB,"
            "areverse,silenceremove=start_periods=1:start_silence=0.06:start_threshold=-48dB,areverse",
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "1",
            "-c:a",
            "pcm_s16le",
            str(out_wav),
        ],
        check=True,
    )


def concat_wavs(wav_list: list[Path], out_wav: Path):
    list_file = out_wav.with_suffix(".concat.txt")
    with open(list_file, "w", encoding="utf-8") as f:
        for w in wav_list:
            f.write(f"file '{w.resolve()}'\n")
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(list_file),
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            "1",
            "-c:a",
            "pcm_s16le",
            str(out_wav),
        ],
        check=True,
    )
    list_file.unlink(missing_ok=True)


async def build_tts(paper_dir: Path):
    script_path = paper_dir / "script.json"
    with open(script_path, "r", encoding="utf-8") as f:
        script = json.load(f)

    voice = script.get("voice", DEFAULT_VOICE)
    rate = script.get("rate", DEFAULT_RATE)

    build_dir = paper_dir / "build"
    audio_dir = build_dir / "audio"
    lines_dir = audio_dir / "lines"
    lines_dir.mkdir(parents=True, exist_ok=True)

    # 1. Synthesize all spoken lines concurrently (bounded concurrency)
    sem = asyncio.Semaphore(4)
    tasks = []
    line_jobs = []
    for seg in script["segments"]:
        seg_id = seg["id"]
        for idx, line in enumerate(seg["lines"]):
            mp3_path = lines_dir / f"{seg_id}_{idx:03d}.mp3"
            wav_path = lines_dir / f"{seg_id}_{idx:03d}.wav"
            line_jobs.append((seg_id, idx, line, mp3_path, wav_path))
            if not mp3_path.exists() or mp3_path.stat().st_size < 200:
                tasks.append(synth_one(line["text"], mp3_path, voice, rate, sem))

    if tasks:
        print(f"[TTS] Synthesizing {len(tasks)} lines with {voice} (rate={rate})...")
        await asyncio.gather(*tasks)
    else:
        print("[TTS] All line MP3s already cached.")

    # 2. Convert to clean WAVs and assemble per-segment audio + exact timings
    timings = {
        "voice": voice,
        "rate": rate,
        "total_duration": 0.0,
        "segments": {},
        "segment_order": [],
    }
    srt_entries = []
    ass_entries = []

    global_cursor = 0.0
    for seg in script["segments"]:
        seg_id = seg["id"]
        lead_in = float(seg.get("lead_in", 0.35))
        tail_pad = float(seg.get("tail_pad", 0.65))

        seg_wavs = []
        lead_wav = lines_dir / f"{seg_id}_lead.wav"
        make_silence_wav(lead_in, lead_wav)
        seg_wavs.append(lead_wav)

        local_cursor = lead_in
        seg_lines_meta = []

        for idx, line in enumerate(seg["lines"]):
            mp3_path = lines_dir / f"{seg_id}_{idx:03d}.mp3"
            wav_path = lines_dir / f"{seg_id}_{idx:03d}.wav"
            mp3_to_clean_wav(mp3_path, wav_path)
            dur = ffprobe_duration(wav_path)

            start_local = local_cursor
            end_local = local_cursor + dur
            start_global = global_cursor + start_local
            end_global = global_cursor + end_local

            sub_text = line.get("subtitle", line["text"]).strip()
            seg_lines_meta.append(
                {
                    "index": idx,
                    "text": line["text"],
                    "subtitle": sub_text,
                    "start": round(start_local, 4),
                    "end": round(end_local, 4),
                    "duration": round(dur, 4),
                    "global_start": round(start_global, 4),
                    "global_end": round(end_global, 4),
                }
            )
            srt_entries.append((start_global, end_global, sub_text))
            ass_entries.append((start_global, end_global, wrap_subtitle_text(sub_text)))

            seg_wavs.append(wav_path)
            local_cursor = end_local

            # Inter-line pause (except after last line, which uses tail_pad)
            if idx < len(seg["lines"]) - 1:
                pause = float(line.get("pause_after", 0.28))
                if pause > 0:
                    p_wav = lines_dir / f"{seg_id}_{idx:03d}_pause.wav"
                    make_silence_wav(pause, p_wav)
                    seg_wavs.append(p_wav)
                    local_cursor += pause

        tail_wav = lines_dir / f"{seg_id}_tail.wav"
        make_silence_wav(tail_pad, tail_wav)
        seg_wavs.append(tail_wav)

        seg_out_wav = audio_dir / f"{seg_id}.wav"
        concat_wavs(seg_wavs, seg_out_wav)
        actual_seg_dur = ffprobe_duration(seg_out_wav)

        timings["segment_order"].append(seg_id)
        timings["segments"][seg_id] = {
            "id": seg_id,
            "title": seg["title"],
            "style": seg.get("style", "3b1b"),
            "duration": round(actual_seg_dur, 4),
            "global_start": round(global_cursor, 4),
            "global_end": round(global_cursor + actual_seg_dur, 4),
            "audio_path": str(seg_out_wav),
            "lines": seg_lines_meta,
        }
        print(f"  [SEG] {seg_id:24s} | {len(seg_lines_meta):2d} lines | {actual_seg_dur:6.2f}s")
        global_cursor += actual_seg_dur

    timings["total_duration"] = round(global_cursor, 4)

    # Save timings.json
    timings_path = build_dir / "timings.json"
    with open(timings_path, "w", encoding="utf-8") as f:
        json.dump(timings, f, ensure_ascii=False, indent=2)

    # Save subtitles.srt (committed to git)
    srt_path = paper_dir / "subtitles.srt"
    with open(srt_path, "w", encoding="utf-8") as f:
        for i, (st, en, txt) in enumerate(srt_entries, start=1):
            f.write(f"{i}\n{fmt_srt_time(st)} --> {fmt_srt_time(en)}\n{txt}\n\n")

    # Save styled subtitles.ass (for crisp burn-in)
    ass_path = build_dir / "subtitles.ass"
    ass_header = """[Script Info]
Title: LLM & Agent Paper Daily Subtitles
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Noto Sans CJK SC,42,&H00F8FAFC,&H000000FF,&H00090D16,&HA8090D16,0,0,0,0,100,100,0.8,0,3,10,0,2,110,110,34,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    with open(ass_path, "w", encoding="utf-8") as f:
        f.write(ass_header)
        for st, en, txt in ass_entries:
            safe_txt = txt.replace("\n", "\\N")
            f.write(f"Dialogue: 0,{fmt_ass_time(st)},{fmt_ass_time(en)},Default,,0,0,0,,{safe_txt}\n")

    mins = timings["total_duration"] / 60.0
    print(f"[TTS] Done! Total duration: {timings['total_duration']:.2f}s ({mins:.2f} min)")
    print(f"[TTS] Wrote {timings_path}, {srt_path}, {ass_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/tts_engine.py <paper_dir>")
        sys.exit(1)
    asyncio.run(build_tts(Path(sys.argv[1]).resolve()))
