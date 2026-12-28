#!/usr/bin/env python3
"""
Parallel Manim scene renderer for a paper directory.

Usage:
    python scripts/render_scenes.py papers/001-attention-is-all-you-need [--quality 1080p30|720p30] [--workers 4]
"""

import argparse
import concurrent.futures
import json
import os
import subprocess
import sys
import time
from pathlib import Path


QUALITY_FLAGS = {
    "1080p30": ["-r", "1920,1080", "--fps", "30"],
    "720p30": ["-r", "1280,720", "--fps", "30"],
    "480p15": ["-r", "854,480", "--fps", "15"],
}


def render_one(paper_dir: Path, scripts_dir: Path, scene_class: str, quality: str, force: bool = False) -> tuple[str, float]:
    t0 = time.time()
    # Isolated per-scene media_dir prevents Manim's texts/ SVG hash race condition in parallel runs
    media_dir = paper_dir / "build" / "media" / scene_class
    existing = [
        p for p in (paper_dir / "build" / "media").rglob(f"{scene_class}.mp4")
        if "partial_movie_files" not in p.parts and p.stat().st_size > 10000
    ]
    if existing and not force:
        return scene_class, 0.0

    env = os.environ.copy()
    env["PAPER_DIR"] = str(paper_dir.resolve())
    prev_py = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = f"{scripts_dir.resolve()}:{prev_py}" if prev_py else str(scripts_dir.resolve())

    cmd = [
        sys.executable,
        "-m",
        "manim",
        "render",
        *QUALITY_FLAGS[quality],
        "--media_dir",
        str(media_dir),
        "--disable_caching",
        str(paper_dir / "scenes.py"),
        scene_class,
    ]
    res = subprocess.run(cmd, env=env, capture_output=True, text=True)
    dt = time.time() - t0
    if res.returncode != 0:
        raise RuntimeError(
            f"Manim failed on {scene_class} ({dt:.1f}s):\nSTDOUT:\n{res.stdout[-1500:]}\nSTDERR:\n{res.stderr[-2500:]}"
        )
    return scene_class, dt


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("paper_dir", type=Path)
    parser.add_argument("--quality", choices=list(QUALITY_FLAGS), default="1080p30")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--only", nargs="*", help="Optional subset of scene class names")
    parser.add_argument("--force", action="store_true", help="Re-render even if MP4 already exists")
    args = parser.parse_args()

    paper_dir = args.paper_dir.resolve()
    scripts_dir = Path(__file__).resolve().parent
    sys.path.insert(0, str(scripts_dir))
    from rich_latex import batch_compile_formulas, extract_all_inline_formulas
    import ast

    # Pre-compile all LaTeX expressions single-threaded to catch syntax errors early & avoid parallel cache contention
    src = (paper_dir / "scenes.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    all_strs: list[str] = []
    disp_exprs: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            all_strs.append(node.value)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "math_img":
            if node.args and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str):
                disp_exprs.append(node.args[0].value)
    tex_items = extract_all_inline_formulas(all_strs) + [(e, True) for e in disp_exprs]
    if tex_items:
        batch_compile_formulas(tex_items, paper_dir / "build" / "tex_cache")
        print(f"[PREFLIGHT] Compiled/verified {len(tex_items)} scene LaTeX formulas.", flush=True)

    with open(paper_dir / "script.json", "r", encoding="utf-8") as f:
        script = json.load(f)

    scene_classes = [seg["scene_class"] for seg in script["segments"]]
    if args.only:
        scene_classes = [c for c in scene_classes if c in args.only]

    print(f"[RENDER] Rendering {len(scene_classes)} scenes at {args.quality} with {args.workers} workers...", flush=True)
    t_all = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = {
            pool.submit(render_one, paper_dir, scripts_dir, sc, args.quality, args.force): sc
            for sc in scene_classes
        }
        for fut in concurrent.futures.as_completed(futs):
            sc, dt = fut.result()
            print(f"  [OK] {sc:30s} rendered in {dt:5.1f}s", flush=True)

    print(f"[RENDER] All {len(scene_classes)} scenes completed in {time.time() - t_all:.1f}s.", flush=True)


if __name__ == "__main__":
    main()
