#!/usr/bin/env python3
"""
High-DPI transparent LaTeX math formula renderer using matplotlib mathtext (zero TeXLive dependency).
"""

import hashlib
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


plt.rcParams["mathtext.fontset"] = "stix"
plt.rcParams["font.family"] = "STIXGeneral"


def render_math_png(
    tex: str,
    cache_dir: Path,
    color: str = "#F1F5F9",
    fontsize: int = 34,
    dpi: int = 320,
) -> Path:
    """Render a LaTeX math expression (without outer $...$ or with them) to a transparent PNG."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha256(f"{tex}|{color}|{fontsize}|{dpi}".encode("utf-8")).hexdigest()[:16]
    out_path = cache_dir / f"math_{key}.png"
    if out_path.exists():
        return out_path

    expr = tex.strip()
    if not (expr.startswith("$") and expr.endswith("$")):
        expr = f"${expr}$"

    fig = plt.figure(figsize=(0.1, 0.1), dpi=dpi)
    fig.patch.set_alpha(0.0)
    fig.text(0.0, 0.0, expr, fontsize=fontsize, color=color, ha="left", va="bottom")
    fig.savefig(
        out_path,
        dpi=dpi,
        transparent=True,
        bbox_inches="tight",
        pad_inches=0.06,
    )
    plt.close(fig)
    return out_path
