#!/usr/bin/env python3
"""
Assemble Manim rendered segment videos + Edge-TTS segment WAVs + ASS subtitles into final 1080p MP4,
and extract per-scene keyframes + a visual QA contact sheet.

Usage:
    python scripts/assemble_video.py papers/001-attention-is-all-you-need output_name.mp4
"""

import json
import math
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw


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
    candidates = list(media_dir.rglob(f"{scene_class}.mp4"))
    # Prefer 1080p30 renders over partial_movie_files
    candidates = [p for p in candidates if "partial_movie_files" not in p.parts]
    if not candidates:
        raise FileNotFoundError(f"Could not find rendered MP4 for scene {scene_class} in {media_dir}")
    # Pick newest
    candidates.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return candidates[0]


def assemble(paper_dir: Path, output_filename: str):
    build_dir = paper_dir / "build"
    media_dir = build_dir / "media"
    muxed_dir = build_dir / "muxed"
    muxed_dir.mkdir(parents=True, exist_ok=True)
    keyframes_dir = paper_dir / "keyframes"
    keyframes_dir.mkdir(parents=True, exist_ok=True)

    with open(build_dir / "timings.json", "r", encoding="utf-8") as f:
        timings = json.load(f)
    with open(paper_dir / "script.json", "r", encoding="utf-8") as f:
        script = json.load(f)

    seg_to_class = {seg["id"]: seg["scene_class"] for seg in script["segments"]}

    muxed_files = []
    for idx, seg_id in enumerate(timings["segment_order"]):
        meta = timings["segments"][seg_id]
        scene_cls = seg_to_class[seg_id]
        vid_path = find_manim_video(media_dir, scene_cls)
        aud_path = Path(meta["audio_path"])
        target_dur = float(meta["duration"])
        vid_dur = ffprobe_duration(vid_path)

        out_seg = muxed_dir / f"{idx:02d}_{seg_id}.mp4"
        print(
            f"[MUX] {seg_id:24s} | video={vid_dur:6.2f}s | audio={target_dur:6.2f}s -> {out_seg.name}",
            flush=True,
        )

        # Clone last frame if video is slightly shorter, and hard-cap to exact audio duration
        vf = "tpad=stop_mode=clone:stop_duration=4,scale=1920:1080:flags=lanczos,fps=30"
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-i",
                str(vid_path),
                "-i",
                str(aud_path),
                "-map",
                "0:v:0",
                "-map",
                "1:a:0",
                "-vf",
                vf,
                "-t",
                f"{target_dur:.4f}",
                "-c:v",
                "libx264",
                "-crf",
                "18",
                "-preset",
                "ultrafast",
                "-threads",
                "4",
                "-pix_fmt",
                "yuv420p",
                "-c:a",
                "aac",
                "-b:a",
                "160k",
                "-ar",
                "48000",
                "-ac",
                "2",
                str(out_seg),
            ],
            check=True,
        )
        muxed_files.append(out_seg)

    # Concatenate all muxed segments
    concat_list = build_dir / "concat_segments.txt"
    with open(concat_list, "w", encoding="utf-8") as f:
        for p in muxed_files:
            f.write(f"file '{p.resolve()}'\n")

    raw_concat = build_dir / "concat_nosub.mp4"
    print("[ASM] Concatenating segments...", flush=True)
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

    # Burn crisp ASS subtitles + gentle audio loudness normalization
    ass_path = build_dir / "subtitles.ass"
    final_mp4 = build_dir / output_filename
    print(f"[ASM] Burning subtitles and encoding final MP4 -> {final_mp4}", flush=True)
    # Escape path for ffmpeg subtitles filter
    ass_escaped = str(ass_path.resolve()).replace("\\", "\\\\").replace(":", "\\:")
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(raw_concat),
            "-vf",
            f"ass='{ass_escaped}'",
            "-af",
            "loudnorm=I=-16:TP=-1.5:LRA=11",
            "-c:v",
            "libx264",
            "-crf",
            "23",
            "-preset",
            "veryfast",
            "-tune",
            "stillimage",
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
            "-movflags",
            "+faststart",
            str(final_mp4),
        ],
        check=True,
    )

    final_dur = ffprobe_duration(final_mp4)
    size_mb = final_mp4.stat().st_size / (1024 * 1024)
    print(f"[ASM] Final video ready: {final_mp4} | {final_dur:.2f}s ({final_dur/60:.2f} min) | {size_mb:.2f} MB")

    # Extract keyframes (mid-point of each segment from final subtitled video) for visual QA
    kf_paths = []
    for idx, seg_id in enumerate(timings["segment_order"]):
        meta = timings["segments"][seg_id]
        sample_t = meta["global_start"] + meta["duration"] * 0.58
        out_kf = keyframes_dir / f"{idx + 1:02d}_{seg_id}.png"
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
                str(out_kf),
            ],
            check=True,
        )
        kf_paths.append(out_kf)

    # Build a 3-column QA contact sheet
    if kf_paths:
        cols = 3
        rows = math.ceil(len(kf_paths) / cols)
        tw, th = 640, 360
        sheet = Image.new("RGB", (cols * tw, rows * th), (11, 16, 27))
        for i, kp in enumerate(kf_paths):
            im = Image.open(kp).resize((tw, th), Image.Resampling.LANCZOS)
            r, c = divmod(i, cols)
            sheet.paste(im, (c * tw, r * th))
        sheet_path = build_dir / "qa_contact_sheet.png"
        sheet.save(str(sheet_path))
        print(f"[QA] Saved {len(kf_paths)} keyframes and contact sheet -> {sheet_path}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python scripts/assemble_video.py <paper_dir> <output_filename.mp4>")
        sys.exit(1)
    assemble(Path(sys.argv[1]).resolve(), sys.argv[2])
