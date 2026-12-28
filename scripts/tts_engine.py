#!/usr/bin/env python3
"""
Sample-accurate Edge-TTS voiceover engine with:
1. Strict phonetic validation (forbids underscores, raw LaTeX/math symbols in spoken `tts` text).
2. Sample-exact 48kHz PCM `master_audio.wav` synthesis (zero cumulative A/V drift).
3. True LaTeX-typeset RGBA subtitle strip generation (`1920x176`) + clean `.srt` export.

Usage:
    python3 scripts/tts_engine.py papers/001-attention-is-all-you-need
"""

from __future__ import annotations

import asyncio
import hashlib
import json
import re
import subprocess
import sys
import wave
from pathlib import Path
import edge_tts

from rich_latex import (
    batch_compile_formulas,
    extract_all_inline_formulas,
    render_subtitle_strip_png,
)


DEFAULT_VOICE = "zh-CN-YunxiNeural"
DEFAULT_RATE = "+5%"
SAMPLE_RATE = 48000

# Characters / patterns strictly forbidden inside `tts` (spoken phonetic script)
FORBIDDEN_TTS_CHARS_RE = re.compile(r"[_^{}\\\\$=<>√∞≈≪≫→⇒×÷±·•]")
FORBIDDEN_TTS_TOKENS_RE = re.compile(
    r"\b(?:O\(|dk|dv|dff|dmodel|ht|Wq|Wk|Wv|Wo|PE\(|softmax\(|LN\()\b",
    re.IGNORECASE,
)


def validate_script_phonetics(script: dict) -> None:
    """
    Ensure every line separates spoken `tts` from visual LaTeX `sub` cleanly,
    and that `tts` never contains raw math syntax that TTS would mispronounce (e.g. '下划线').
    """
    errors: list[str] = []
    for seg in script["segments"]:
        seg_id = seg["id"]
        for idx, line in enumerate(seg["lines"]):
            tts = line.get("tts", line.get("text", "")).strip()
            sub = line.get("sub", line.get("subtitle", tts)).strip()
            if not tts:
                errors.append(f"{seg_id}[{idx}]: empty `tts` field")
                continue
            bad_chars = FORBIDDEN_TTS_CHARS_RE.findall(tts)
            if bad_chars:
                errors.append(
                    f"{seg_id}[{idx}]: forbidden raw math symbol(s) {bad_chars} in `tts`: {tts!r} "
                    f"(spell out phonetically in `tts` and use `$...$` LaTeX in `sub`)"
                )
            bad_toks = FORBIDDEN_TTS_TOKENS_RE.findall(tts)
            if bad_toks:
                errors.append(
                    f"{seg_id}[{idx}]: unspaced math identifier(s) {bad_toks} in `tts`: {tts!r} "
                    f"(add spaces like 'd k', 'h t', 'O n' so TTS pronounces letters clearly)"
                )
            # Check `sub` has balanced `$` delimiters
            if sub.count("$") % 2 != 0:
                errors.append(f"{seg_id}[{idx}]: unbalanced `$` in `sub`: {sub!r}")
    if errors:
        msg = "Phonetic & LaTeX Script Validation Failed:\n  - " + "\n  - ".join(errors)
        raise ValueError(msg)


def fmt_srt_time(sec: float) -> str:
    ms_total = max(0, int(round(sec * 1000)))
    h = ms_total // 3600000
    m = (ms_total % 3600000) // 60000
    s = (ms_total % 60000) // 1000
    ms = ms_total % 1000
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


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


def mp3_to_clean_wav(in_mp3: Path, out_wav: Path):
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(in_mp3),
            "-af",
            "silenceremove=start_periods=1:start_silence=0.03:start_threshold=-48dB,"
            "areverse,silenceremove=start_periods=1:start_silence=0.05:start_threshold=-48dB,areverse",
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


def read_pcm_frames(wav_path: Path) -> bytes:
    with wave.open(str(wav_path), "rb") as wf:
        assert wf.getnchannels() == 1 and wf.getsampwidth() == 2 and wf.getframerate() == SAMPLE_RATE
        return wf.readframes(wf.getnframes())


def silence_pcm_bytes(duration_sec: float) -> tuple[bytes, int]:
    n_samples = max(0, int(round(duration_sec * SAMPLE_RATE)))
    return b"\x00\x00" * n_samples, n_samples


async def build_tts(paper_dir: Path):
    script_path = paper_dir / "script.json"
    with open(script_path, "r", encoding="utf-8") as f:
        script = json.load(f)

    validate_script_phonetics(script)

    voice = script.get("voice", DEFAULT_VOICE)
    rate = script.get("rate", DEFAULT_RATE)

    build_dir = paper_dir / "build"
    audio_dir = build_dir / "audio"
    lines_dir = audio_dir / "lines"
    sub_strips_dir = build_dir / "sub_strips"
    tex_cache_dir = build_dir / "tex_cache"
    lines_dir.mkdir(parents=True, exist_ok=True)
    sub_strips_dir.mkdir(parents=True, exist_ok=True)

    # 1. Synthesize spoken lines (content-hashed cache so edited lines always re-synthesize!)
    sem = asyncio.Semaphore(4)
    tasks = []
    line_records = []
    for seg in script["segments"]:
        seg_id = seg["id"]
        for idx, line in enumerate(seg["lines"]):
            tts_txt = line.get("tts", line.get("text", "")).strip()
            sub_txt = line.get("sub", line.get("subtitle", tts_txt)).strip()
            h = hashlib.sha256(f"{voice}|{rate}|{tts_txt}".encode("utf-8")).hexdigest()[:14]
            mp3_path = lines_dir / f"{seg_id}_{idx:03d}_{h}.mp3"
            wav_path = lines_dir / f"{seg_id}_{idx:03d}_{h}.wav"
            line_records.append((seg_id, idx, line, tts_txt, sub_txt, mp3_path, wav_path))
            if not mp3_path.exists() or mp3_path.stat().st_size < 200:
                tasks.append(synth_one(tts_txt, mp3_path, voice, rate, sem))

    if tasks:
        print(f"[TTS] Synthesizing {len(tasks)} lines with {voice} (rate={rate})...", flush=True)
        await asyncio.gather(*tasks)
    else:
        print("[TTS] All line MP3s cached by content hash.", flush=True)

    # Convert MP3s to trimmed 48kHz mono PCM WAVs
    rec_map: dict[tuple[str, int], tuple[str, str, Path]] = {}
    for seg_id, idx, line, tts_txt, sub_txt, mp3_path, wav_path in line_records:
        if not wav_path.exists() or wav_path.stat().st_size < 200:
            mp3_to_clean_wav(mp3_path, wav_path)
        rec_map[(seg_id, idx)] = (tts_txt, sub_txt, wav_path)

    # 2. Batch-precompile all inline LaTeX formulas used in subtitles
    all_subs = [rec_map[(seg["id"], idx)][1] for seg in script["segments"] for idx in range(len(seg["lines"]))]
    inline_formulas = extract_all_inline_formulas(all_subs)
    if inline_formulas:
        print(f"[LATEX-SUB] Batch-compiling {len(inline_formulas)} inline LaTeX tokens...", flush=True)
        batch_compile_formulas(inline_formulas, tex_cache_dir)

    # 3. Assemble sample-exact master_audio.wav + per-segment WAVs + exact sample-counted timings
    master_wav_path = audio_dir / "master_audio.wav"
    master_wf = wave.open(str(master_wav_path), "wb")
    master_wf.setnchannels(1)
    master_wf.setsampwidth(2)
    master_wf.setframerate(SAMPLE_RATE)

    timings = {
        "voice": voice,
        "rate": rate,
        "sample_rate": SAMPLE_RATE,
        "total_samples": 0,
        "total_duration": 0.0,
        "segments": {},
        "segment_order": [],
    }

    srt_entries: list[tuple[float, float, str]] = []
    sub_timeline: list[tuple[int, int, str]] = []  # (start_sample, end_sample, sub_latex)

    global_samples = 0
    for seg in script["segments"]:
        seg_id = seg["id"]
        lead_in = float(seg.get("lead_in", 0.35))
        tail_pad = float(seg.get("tail_pad", 0.65))

        seg_pcm = bytearray()
        seg_samples = 0

        lead_bytes, lead_n = silence_pcm_bytes(lead_in)
        seg_pcm.extend(lead_bytes)
        seg_samples += lead_n

        seg_lines_meta = []
        for idx, line in enumerate(seg["lines"]):
            tts_txt, sub_txt, wav_path = rec_map[(seg_id, idx)]
            pcm = read_pcm_frames(wav_path)
            n_samp = len(pcm) // 2

            start_local_samp = seg_samples
            end_local_samp = seg_samples + n_samp
            start_glob_samp = global_samples + start_local_samp
            end_glob_samp = global_samples + end_local_samp

            start_local = start_local_samp / SAMPLE_RATE
            end_local = end_local_samp / SAMPLE_RATE
            start_global = start_glob_samp / SAMPLE_RATE
            end_global = end_glob_samp / SAMPLE_RATE
            dur = n_samp / SAMPLE_RATE

            seg_lines_meta.append(
                {
                    "index": idx,
                    "tts": tts_txt,
                    "sub": sub_txt,
                    "start": round(start_local, 5),
                    "end": round(end_local, 5),
                    "duration": round(dur, 5),
                    "global_start": round(start_global, 5),
                    "global_end": round(end_global, 5),
                }
            )
            srt_entries.append((start_global, end_global, sub_txt))
            sub_timeline.append((start_glob_samp, end_glob_samp, sub_txt))

            seg_pcm.extend(pcm)
            seg_samples += n_samp

            if idx < len(seg["lines"]) - 1:
                pause = float(line.get("pause_after", 0.22))
                if pause > 0:
                    p_bytes, p_n = silence_pcm_bytes(pause)
                    seg_pcm.extend(p_bytes)
                    seg_samples += p_n

        tail_bytes, tail_n = silence_pcm_bytes(tail_pad)
        seg_pcm.extend(tail_bytes)
        seg_samples += tail_n

        seg_out_wav = audio_dir / f"{seg_id}.wav"
        with wave.open(str(seg_out_wav), "wb") as swf:
            swf.setnchannels(1)
            swf.setsampwidth(2)
            swf.setframerate(SAMPLE_RATE)
            swf.writeframes(seg_pcm)

        master_wf.writeframes(seg_pcm)

        seg_dur = seg_samples / SAMPLE_RATE
        glob_start = global_samples / SAMPLE_RATE
        glob_end = (global_samples + seg_samples) / SAMPLE_RATE

        timings["segment_order"].append(seg_id)
        timings["segments"][seg_id] = {
            "id": seg_id,
            "title": seg["title"],
            "duration": round(seg_dur, 6),
            "samples": seg_samples,
            "global_start": round(glob_start, 6),
            "global_end": round(glob_end, 6),
            "audio_path": str(seg_out_wav),
            "lines": seg_lines_meta,
        }
        print(f"  [SEG] {seg_id:28s} | {len(seg_lines_meta):2d} cues | {seg_dur:6.2f}s", flush=True)
        global_samples += seg_samples

    master_wf.close()
    total_dur = global_samples / SAMPLE_RATE
    timings["total_samples"] = global_samples
    timings["total_duration"] = round(total_dur, 6)
    timings["master_audio_path"] = str(master_wav_path)

    # 4. Render LaTeX-typeset RGBA subtitle strips + exact FFmpeg concat timeline
    # Clean stale concat strips
    for old_p in sub_strips_dir.glob("cue_*.png"):
        old_p.unlink(missing_ok=True)

    blank_png = sub_strips_dir / "blank.png"
    render_subtitle_strip_png("", blank_png, tex_cache_dir)

    print(f"[LATEX-SUB] Rendering {len(sub_timeline)} LaTeX subtitle strips...", flush=True)
    concat_lines: list[str] = []
    cursor_samp = 0
    for cue_idx, (st_samp, en_samp, sub_latex) in enumerate(sub_timeline, start=1):
        # Hold subtitle slightly (+0.10s into silent pause) if gap allows, for natural reading comfort
        gap_before = st_samp - cursor_samp
        if gap_before > 0:
            concat_lines.append(f"file '{blank_png.resolve()}'")
            concat_lines.append(f"duration {gap_before / SAMPLE_RATE:.6f}")
            cursor_samp = st_samp

        cue_png = sub_strips_dir / f"cue_{cue_idx:04d}.png"
        render_subtitle_strip_png(sub_latex, cue_png, tex_cache_dir)
        cue_dur = (en_samp - st_samp) / SAMPLE_RATE
        concat_lines.append(f"file '{cue_png.resolve()}'")
        concat_lines.append(f"duration {cue_dur:.6f}")
        cursor_samp = en_samp

    if global_samples > cursor_samp:
        rem = (global_samples - cursor_samp) / SAMPLE_RATE
        concat_lines.append(f"file '{blank_png.resolve()}'")
        concat_lines.append(f"duration {rem:.6f}")

    # FFmpeg concat demuxer requires repeating last image file without duration
    concat_lines.append(f"file '{blank_png.resolve()}'")
    subs_concat_path = sub_strips_dir / "subs_concat.txt"
    subs_concat_path.write_text("\n".join(concat_lines) + "\n", encoding="utf-8")
    timings["subs_concat_path"] = str(subs_concat_path)

    # Save timings.json
    timings_path = build_dir / "timings.json"
    with open(timings_path, "w", encoding="utf-8") as f:
        json.dump(timings, f, ensure_ascii=False, indent=2)

    # Save subtitles.srt (committed to git)
    srt_path = paper_dir / "subtitles.srt"
    with open(srt_path, "w", encoding="utf-8") as f:
        for i, (st, en, txt) in enumerate(srt_entries, start=1):
            f.write(f"{i}\n{fmt_srt_time(st)} --> {fmt_srt_time(en)}\n{txt}\n\n")

    print(
        f"[TTS] Complete! Total duration: {total_dur:.2f}s ({total_dur/60:.2f} min), "
        f"{len(sub_timeline)} LaTeX subtitle cues.",
        flush=True,
    )


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/tts_engine.py <paper_dir>")
        sys.exit(1)
    asyncio.run(build_tts(Path(sys.argv[1]).resolve()))
