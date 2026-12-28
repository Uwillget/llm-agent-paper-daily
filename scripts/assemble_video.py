#!/usr/bin/env python3
"""
Zero-drift 1080p30 video assembler with true LaTeX subtitle overlay and 30-frame multi-phase QA sheets.

Key guarantees:
1. Cumulative frame-exact segment trimming (`F_k = round(cum_audio_end_k * 30)`): zero cumulative drift across segments.
2. Single-pass overlay of 1920x176 RGBA LaTeX subtitle strips + continuous 48kHz PCM `master_audio.wav`.
3. Extracts 10 committed representative keyframes AND two 15-panel multi-phase QA sheets (early 25%, mid 60%, late 92% of every scene).

Usage:
    python3 scripts/assemble_video.py papers/001-attention-is-all-you-need video.mp4
"""

from __future__ import annotations

import concurrent.futures
import json
import math
import subprocess
import sys
from pathlib import Path
from PIL import Image


FPS = 30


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


def find_manim_video(media_dir: Path, scene_class: str) -> Path:
    candidates = [
        p
        for p in media_dir.rglob(f"{scene_class}.mp4")
        if "partial_movie_files" not in p.parts and p.stat().st_size > 10000
    ]
    if not candidates:
        raise FileNotFoundError(f"Could not find rendered MP4 for scene {scene_class} in {media_dir}")
    candidates.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return candidates[0]


def assemble(paper_dir: Path, output_filename: str):
    build_dir = paper_dir / "build"
    media_dir = build_dir / "media"
    norm_dir = build_dir / "norm_segments"
    norm_dir.mkdir(parents=True, exist_ok=True)
    keyframes_dir = paper_dir / "keyframes"
    keyframes_dir.mkdir(parents=True, exist_ok=True)
    qa_dir = build_dir / "qa_frames"
    qa_dir.mkdir(parents=True, exist_ok=True)

    with open(build_dir / "timings.json", "r", encoding="utf-8") as f:
        timings = json.load(f)
    with open(paper_dir / "script.json", "r", encoding="utf-8") as f:
        script = json.load(f)

    seg_to_class = {seg["id"]: seg["scene_class"] for seg in script["segments"]}

    # 1. Normalize each rendered scene to exact cumulative frame boundaries in parallel (video-only, zero drift)
    norm_jobs: list[tuple[int, str, Path, Path, int]] = []
    norm_files: list[Path] = []
    prev_cum_frames = 0
    for idx, seg_id in enumerate(timings["segment_order"]):
        meta = timings["segments"][seg_id]
        scene_cls = seg_to_class[seg_id]
        vid_path = find_manim_video(media_dir, scene_cls)

        cum_end_sec = float(meta["global_end"])
        target_cum_frames = int(round(cum_end_sec * FPS))
        seg_frames = max(1, target_cum_frames - prev_cum_frames)
        prev_cum_frames = target_cum_frames

        out_seg = norm_dir / f"{idx:02d}_{seg_id}_{seg_frames}.mp4"
        norm_files.append(out_seg)
        if not (
            out_seg.exists()
            and out_seg.stat().st_size > 5000
            and out_seg.stat().st_mtime >= vid_path.stat().st_mtime
        ):
            norm_jobs.append((idx, seg_id, vid_path, out_seg, seg_frames))

    def _norm_one(job: tuple[int, str, Path, Path, int]) -> str:
        _, seg_id, vid_path, out_seg, seg_frames = job
        vid_dur = ffprobe_duration(vid_path)
        vf = "tpad=stop_mode=clone:stop_duration=5,fps=30"
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-i",
                str(vid_path),
                "-an",
                "-vf",
                vf,
                "-frames:v",
                str(seg_frames),
                "-c:v",
                "libx264",
                "-crf",
                "16",
                "-preset",
                "ultrafast",
                "-threads",
                "2",
                "-pix_fmt",
                "yuv420p",
                str(out_seg),
            ],
            check=True,
        )
        return f"[NORM] {seg_id:28s} | raw={vid_dur:6.2f}s | exact_frames={seg_frames:4d} ({seg_frames/FPS:6.2f}s)"

    if norm_jobs:
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            for msg in pool.map(_norm_one, norm_jobs):
                print(msg, flush=True)

    # 2. Losslessly concatenate frame-exact video segments
    concat_list = build_dir / "concat_segments.txt"
    with open(concat_list, "w", encoding="utf-8") as f:
        for p in norm_files:
            f.write(f"file '{p.resolve()}'\n")

    raw_concat = build_dir / "concat_nosub.mp4"
    print("[ASM] Concatenating frame-exact video stream...", flush=True)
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
            str(concat_list),
            "-c",
            "copy",
            str(raw_concat),
        ],
        check=True,
    )

    # 3. Single-pass overlay of LaTeX RGBA subtitle strips + sample-accurate master_audio.wav
    # Convert ~60 PNG strips to yuva420p BEFORE fps=30 expansion & blend natively in yuv420 (zero 1080p RGB roundtrip!)
    subs_concat_path = Path(timings["subs_concat_path"])
    master_wav_path = Path(timings["master_audio_path"])
    total_dur = float(timings["total_duration"])
    final_mp4 = build_dir / output_filename

    print(f"[ASM] Overlaying LaTeX subtitles + master audio -> {final_mp4}", flush=True)
    # Strip height is 176px -> y = 1080 - 176 = 904
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(raw_concat),
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(subs_concat_path),
            "-i",
            str(master_wav_path),
            "-filter_complex",
            "[1:v]format=yuva420p,fps=30[sub];[0:v][sub]overlay=0:904:format=yuv420:eof_action=pass[v]",
            "-map",
            "[v]",
            "-map",
            "2:a:0",
            "-t",
            f"{total_dur:.4f}",
            "-c:v",
            "libx264",
            "-crf",
            "21",
            "-preset",
            "superfast",
            "-threads",
            "4",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "128k",
            "-ar",
            "48000",
            "-ac",
            "2",
            "-movflags",
            "+faststart",
            str(final_mp4),
        ],
        check=True,
    )

    final_dur = ffprobe_duration(final_mp4)
    size_mb = final_mp4.stat().st_size / (1024 * 1024)
    print(
        f"[ASM] Final video ready: {final_mp4} | {final_dur:.2f}s ({final_dur/60:.2f} min) | {size_mb:.2f} MB",
        flush=True,
    )

    # 4. Extract committed keyframes (1 per scene) + 3-phase QA frames (early/mid/late = 3 per scene) in parallel
    qa_jobs: list[tuple[int, str, str, float, Path]] = []
    for idx, seg_id in enumerate(timings["segment_order"]):
        meta = timings["segments"][seg_id]
        gs, dur = float(meta["global_start"]), float(meta["duration"])
        for tag, frac in [("a_early", 0.25), ("b_mid", 0.60), ("c_late", 0.90)]:
            sample_t = min(final_dur - 0.1, gs + dur * frac)
            out_qa = qa_dir / f"{idx + 1:02d}_{seg_id}_{tag}.png"
            qa_jobs.append((idx, seg_id, tag, sample_t, out_qa))

    def _extract_qa(job: tuple[int, str, str, float, Path]) -> Path:
        idx, seg_id, tag, sample_t, out_qa = job
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-ss",
                f"{sample_t:.2f}",
                "-i",
                str(final_mp4),
                "-frames:v",
                "1",
                "-vf",
                "scale=1280:-1",
                str(out_qa),
            ],
            check=True,
        )
        if tag == "b_mid":
            out_kf = keyframes_dir / f"{idx + 1:02d}_{seg_id}.png"
            Image.open(out_qa).save(str(out_kf))
        return out_qa

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        all_qa_frames = list(pool.map(_extract_qa, qa_jobs))

    # Build multi-phase QA contact sheets (up to 15 frames per sheet = 3 cols x 5 rows)
    chunk_sz = 15
    for s_idx in range(0, len(all_qa_frames), chunk_sz):
        chunk = all_qa_frames[s_idx : s_idx + chunk_sz]
        cols = 3
        rows = math.ceil(len(chunk) / cols)
        tw, th = 640, 360
        sheet = Image.new("RGB", (cols * tw, rows * th), (11, 16, 27))
        for i, fp in enumerate(chunk):
            im = Image.open(fp).resize((tw, th), Image.Resampling.LANCZOS)
            r, c = divmod(i, cols)
            sheet.paste(im, (c * tw, r * th))
        sheet_num = (s_idx // chunk_sz) + 1
        sheet_path = build_dir / f"qa_sheet_{sheet_num}.png"
        sheet.save(str(sheet_path))
        print(f"[QA] Saved multi-phase QA sheet -> {sheet_path}", flush=True)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 scripts/assemble_video.py <paper_dir> <output_filename.mp4>")
        sys.exit(1)
    assemble(Path(sys.argv[1]).resolve(), sys.argv[2])
