#!/usr/bin/env python3
"""
Backward-compatible wrapper pointing to genuine TeXLive LaTeX formula renderer (`rich_latex.py`).
"""

from pathlib import Path
from rich_latex import render_display_math_png


def render_math_png(
    tex: str,
    cache_dir: Path,
    color: str = "#F1F5F9",
    fontsize: int = 34,
    dpi: int = 320,
) -> Path:
    return render_display_math_png(tex, cache_dir, color=color, target_cap_px=float(fontsize) * 1.25)
