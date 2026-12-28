#!/usr/bin/env python3
"""
True LaTeX + Noto Sans CJK SC inline rich text & subtitle renderer.

Features:
- Compiles genuine LaTeX math ($...$ or display formulas) via `latex` + `dvipng --depth` at 600 DPI.
- Batch-precompiles all unique formulas in a single LaTeX pass (~0.4s for 100 formulas).
- Baseline-aligns LaTeX math tokens (`dvipng` depth) with `Noto Sans CJK SC` (`anchor="ls"`) at 2x supersampling.
- Renders both:
  1) Transparent RGBA rich-text PNGs for Manim `ImageMobject` (on-screen titles, bullets, badges, equations).
  2) 1920x170 RGBA bottom-strip subtitle PNGs with rounded translucent pill background for crisp LaTeX subtitles.
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


FONT_REGULAR_CANDIDATES = [
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
]
FONT_BOLD_CANDIDATES = [
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
]

BASE_DPI = 600
_FONT_CACHE: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}
_CALIB_CAP_600: int | None = None


def _find_font_path(bold: bool = False) -> str:
    cands = FONT_BOLD_CANDIDATES if bold else FONT_REGULAR_CANDIDATES
    for p in cands:
        if Path(p).exists():
            return p
    raise FileNotFoundError("No CJK font found on system.")


def get_cjk_font(size_px: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    key = ("B" if bold else "R", size_px)
    if key not in _FONT_CACHE:
        path = _find_font_path(bold=bold)
        # Index 2 in NotoSansCJK-*.ttc is SC (Simplified Chinese); fallback to index 0
        try:
            _FONT_CACHE[key] = ImageFont.truetype(path, size=size_px, index=2)
        except Exception:
            _FONT_CACHE[key] = ImageFont.truetype(path, size=size_px, index=0)
    return _FONT_CACHE[key]


def hex_to_rgba(hex_color: str, alpha: int = 255) -> tuple[int, int, int, int]:
    h = hex_color.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)


def _formula_key(tex: str, display: bool = False) -> str:
    mode = "D2" if display else "I"
    return hashlib.sha256(f"{mode}|{tex.strip()}".encode("utf-8")).hexdigest()[:18]


def batch_compile_formulas(
    items: list[tuple[str, bool]],
    cache_dir: Path,
) -> None:
    """
    Batch-compile a list of (tex_expr, is_display) formulas in one single `latex` + `dvipng` run.
    Stores white-mask PNG + JSON metadata (`width`, `height`, `depth`) in `cache_dir`.
    """
    cache_dir.mkdir(parents=True, exist_ok=True)
    todo: list[tuple[str, bool, str]] = []
    seen: set[str] = set()
    for tex, disp in items:
        t = tex.strip()
        if not t:
            continue
        k = _formula_key(t, disp)
        if k in seen:
            continue
        seen.add(k)
        meta_p = cache_dir / f"tex_{k}.json"
        png_p = cache_dir / f"tex_{k}.png"
        if not (meta_p.exists() and png_p.exists()):
            todo.append((t, disp, k))

    if not todo:
        return

    lines = [
        r"\documentclass[12pt]{article}",
        r"\usepackage{amsmath,amssymb,bm}",
        r"\usepackage[active,tightpage]{preview}",
        r"\setlength{\PreviewBorder}{0pt}",
        r"\setlength{\textwidth}{50in}",
        r"\pagestyle{empty}",
        r"\begin{document}",
    ]
    for t, disp, _ in todo:
        if disp:
            lines.append(r"\begin{preview}\mbox{$\displaystyle " + t + r"$}\end{preview}")
        else:
            lines.append(r"\begin{preview}$" + t + r"$\end{preview}")
    lines.append(r"\end{document}")

    with tempfile.TemporaryDirectory(prefix="rich_latex_") as tmp:
        tmpdir = Path(tmp)
        tex_file = tmpdir / "batch.tex"
        tex_file.write_text("\n".join(lines) + "\n", encoding="utf-8")

        res = subprocess.run(
            ["latex", "-interaction=nonstopmode", "-halt-on-error", "batch.tex"],
            cwd=str(tmpdir),
            capture_output=True,
            text=True,
        )
        if res.returncode != 0:
            raise RuntimeError(f"LaTeX compilation failed:\n{res.stdout[-2000:]}\n{res.stderr[-1000:]}")

        dvi_res = subprocess.run(
            [
                "dvipng",
                "-D",
                str(BASE_DPI),
                "-T",
                "tight",
                "-bg",
                "Transparent",
                "-fg",
                "rgb 0.0 0.0 0.0",
                "--depth",
                "--height",
                "-o",
                "out_%04d.png",
                "batch.dvi",
            ],
            cwd=str(tmpdir),
            capture_output=True,
            text=True,
            check=True,
        )

        # Parse `[1 depth=12 height=45]` metrics from dvipng stdout
        metrics_map: dict[int, tuple[int, int]] = {}
        for m in re.finditer(r"\[(\d+)\s+depth=(-?\d+)\s+height=(-?\d+)\]", dvi_res.stdout):
            idx = int(m.group(1))
            metrics_map[idx] = (int(m.group(2)), int(m.group(3)))

        for i, (t, disp, k) in enumerate(todo, start=1):
            out_png = tmpdir / f"out_{i:04d}.png"
            if not out_png.exists():
                raise RuntimeError(f"dvipng missing output for formula #{i}: {t}")
            im = Image.open(out_png).convert("RGBA")
            # Convert glyph coverage into pure alpha mask with gentle optical gamma boost for dark UI legibility
            _, _, _, a = im.split()
            a = a.point(lambda p: min(255, int(round(255.0 * ((p / 255.0) ** 0.70)))) if p > 0 else 0)
            white = Image.new("L", im.size, 255)
            alpha_mask = Image.merge("RGBA", (white, white, white, a))
            dest_png = cache_dir / f"tex_{k}.png"
            alpha_mask.save(str(dest_png))

            depth, height = metrics_map.get(i, (0, im.height))
            meta = {
                "tex": t,
                "display": disp,
                "width": im.width,
                "height": im.height,
                "depth": depth,
                "tex_height": height,
            }
            (cache_dir / f"tex_{k}.json").write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")


def _get_calib_cap_height_600(cache_dir: Path) -> int:
    global _CALIB_CAP_600
    if _CALIB_CAP_600 is None:
        batch_compile_formulas([("X", False)], cache_dir)
        k = _formula_key("X", False)
        meta = json.loads((cache_dir / f"tex_{k}.json").read_text(encoding="utf-8"))
        _CALIB_CAP_600 = max(10, int(meta["height"]) - max(0, int(meta["depth"])))
    return _CALIB_CAP_600


def get_tinted_formula(
    tex: str,
    cache_dir: Path,
    color: str = "#F8FAFC",
    target_cap_px: float | None = None,
    display: bool = False,
) -> tuple[Image.Image, float]:
    """
    Return `(rgba_image, depth_px)` for a LaTeX formula tinted to `color`.
    If `target_cap_px` is given, scales the 600-DPI formula so uppercase `X` matches `target_cap_px`.
    """
    t = tex.strip()
    batch_compile_formulas([(t, display)], cache_dir)
    k = _formula_key(t, display)
    meta = json.loads((cache_dir / f"tex_{k}.json").read_text(encoding="utf-8"))
    base_im = Image.open(cache_dir / f"tex_{k}.png").convert("RGBA")

    depth = float(meta["depth"])
    if target_cap_px is not None:
        cap_600 = _get_calib_cap_height_600(cache_dir)
        scale = target_cap_px / float(cap_600)
        new_w = max(1, int(round(base_im.width * scale)))
        new_h = max(1, int(round(base_im.height * scale)))
        base_im = base_im.resize((new_w, new_h), Image.Resampling.LANCZOS)
        depth = depth * scale

    r_val, g_val, b_val, a_mul = hex_to_rgba(color)
    _, _, _, alpha = base_im.split()
    if a_mul < 255:
        alpha = alpha.point(lambda p: int(p * a_mul / 255))
    colored = Image.merge(
        "RGBA",
        (
            Image.new("L", base_im.size, r_val),
            Image.new("L", base_im.size, g_val),
            Image.new("L", base_im.size, b_val),
            alpha,
        ),
    )
    return colored, depth


def render_display_math_png(
    tex: str,
    cache_dir: Path,
    color: str = "#F1F5F9",
    target_cap_px: float = 48.0,
) -> Path:
    """Render a standalone display LaTeX equation to a cached high-DPI transparent PNG."""
    expr = tex.strip()
    if expr.startswith("$") and expr.endswith("$"):
        expr = expr[1:-1].strip()
    out_key = hashlib.sha256(f"DISP2|{expr}|{color}|{target_cap_px:.1f}".encode("utf-8")).hexdigest()[:18]
    out_path = cache_dir / f"disp_{out_key}.png"
    if out_path.exists():
        return out_path
    im, _ = get_tinted_formula(expr, cache_dir, color=color, target_cap_px=target_cap_px, display=True)
    # Add tiny transparent padding
    padded = Image.new("RGBA", (im.width + 12, im.height + 12), (0, 0, 0, 0))
    padded.paste(im, (6, 6), im)
    padded.save(str(out_path))
    return out_path


_MATH_TOKEN_RE = re.compile(r"\$([^$]+)\$")


def tokenize_rich_text(s: str) -> list[tuple[str, str]]:
    """Split a string into `[('text', ...), ('math', ...)]` preserving order."""
    tokens: list[tuple[str, str]] = []
    pos = 0
    for m in _MATH_TOKEN_RE.finditer(s):
        if m.start() > pos:
            tokens.append(("text", s[pos : m.start()]))
        tokens.append(("math", m.group(1).strip()))
        pos = m.end()
    if pos < len(s):
        tokens.append(("text", s[pos:]))
    return tokens


def extract_all_inline_formulas(strings: list[str]) -> list[tuple[str, bool]]:
    out: list[tuple[str, bool]] = []
    for s in strings:
        for kind, val in tokenize_rich_text(s):
            if kind == "math" and val:
                out.append((val, False))
    return out


def _split_tokens_into_lines(
    tokens: list[tuple[str, str]],
    font: ImageFont.FreeTypeFont,
    cache_dir: Path,
    color: str,
    math_color: str,
    cap_px: float,
    math_pad_px: int,
    max_width_px: int | None,
) -> list[list[dict]]:
    """
    Break a rich token stream into atomic visual units (individual characters/words + atomic math blocks)
    and wrap cleanly into lines if `max_width_px` is exceeded, NEVER breaking inside a math formula or decimal number.
    """
    units: list[dict] = []
    # Split text tokens into atomic units (ASCII words/numbers kept whole, CJK chars individual)
    atom_re = re.compile(r"[A-Za-z0-9_.\-+:/']+|\s+|.")
    for kind, val in tokens:
        if kind == "math":
            im, depth = get_tinted_formula(val, cache_dir, color=math_color, target_cap_px=cap_px, display=False)
            ascent = im.height - depth
            units.append(
                {
                    "kind": "math",
                    "im": im,
                    "w": im.width + 2 * math_pad_px,
                    "ascent": max(ascent, 0.0),
                    "descent": max(depth, 0.0),
                    "pad": math_pad_px,
                    "raw": f"${val}$",
                }
            )
        else:
            f_asc, f_desc = font.getmetrics()
            for m in atom_re.finditer(val):
                piece = m.group(0)
                w = int(round(font.getlength(piece)))
                units.append(
                    {
                        "kind": "text",
                        "text": piece,
                        "w": w,
                        "ascent": float(f_asc),
                        "descent": float(f_desc),
                        "raw": piece,
                    }
                )

    if not units:
        return []

    total_w = sum(u["w"] for u in units)
    if max_width_px is None or total_w <= max_width_px:
        return [units]

    # Balanced two-line wrap (preferring CJK punctuation near midpoint if total_w <= 1.85 * max_width_px)
    if total_w <= max_width_px * 1.85:
        half_w = total_w / 2.0
        punc = set("，。；：、！？,;:!? ")
        best_split = -1
        best_dist = 1e18
        acc = 0
        for idx, u in enumerate(units[:-1]):
            acc += u["w"]
            left_w = acc
            right_w = total_w - acc
            if left_w <= max_width_px and right_w <= max_width_px:
                is_punc = u["kind"] == "text" and u["text"].strip() in punc
                penalty = 0.0 if is_punc else max_width_px * 0.28
                dist = abs(acc - half_w) + penalty
                if dist < best_dist:
                    best_dist = dist
                    best_split = idx + 1
        if best_split != -1:
            l1 = units[:best_split]
            l2 = units[best_split:]
            # Trim leading whitespace on line 2
            while l2 and l2[0]["kind"] == "text" and l2[0]["text"].isspace():
                l2 = l2[1:]
            return [l1, l2]

    # General greedy multi-line wrap
    lines: list[list[dict]] = []
    cur: list[dict] = []
    cur_w = 0
    for u in units:
        if cur and cur_w + u["w"] > max_width_px:
            lines.append(cur)
            cur = []
            cur_w = 0
            if u["kind"] == "text" and u["text"].isspace():
                continue
        cur.append(u)
        cur_w += u["w"]
    if cur:
        lines.append(cur)
    return lines


def render_rich_text_image(
    content: str,
    cache_dir: Path,
    font_px: int = 36,
    color: str = "#F1F5F9",
    math_color: str | None = None,
    bold: bool = False,
    max_width_px: int | None = None,
    align: str = "left",
    line_gap_px: int = 12,
    supersample: int = 2,
) -> Image.Image:
    """
    Render mixed CJK + inline `$...$` LaTeX into a crisp anti-aliased RGBA PIL Image.
    Supports multi-line `\n` as well as automatic `max_width_px` wrapping.
    """
    m_col = math_color or color
    ss = max(1, supersample)
    s_font_px = font_px * ss
    s_max_w = max_width_px * ss if max_width_px is not None else None
    s_gap = line_gap_px * ss

    font = get_cjk_font(s_font_px, bold=bold)
    bbox_x = font.getbbox("X")
    cap_px = float(bbox_x[3] - bbox_x[1]) * 1.12
    math_pad = max(4 * ss, int(round(s_font_px * 0.11)))
    # Optical baseline nudge: CJK characters visually extend slightly below Latin baseline
    math_base_nudge = s_font_px * 0.045

    all_lines: list[list[dict]] = []
    for para in content.split("\n"):
        toks = tokenize_rich_text(para)
        wrapped = _split_tokens_into_lines(toks, font, cache_dir, color, m_col, cap_px, math_pad, s_max_w)
        if wrapped:
            all_lines.extend(wrapped)
        else:
            f_asc, f_desc = font.getmetrics()
            all_lines.append([{"kind": "text", "text": " ", "w": 1, "ascent": float(f_asc), "descent": float(f_desc)}])

    line_metrics = []
    max_line_w = 1
    for ln in all_lines:
        lw = sum(u["w"] for u in ln)
        asc = max((u["ascent"] for u in ln), default=float(s_font_px))
        desc = max((u["descent"] + (math_base_nudge if u["kind"] == "math" else 0.0) for u in ln), default=float(s_font_px * 0.25))
        line_metrics.append((lw, asc, desc))
        max_line_w = max(max_line_w, lw)

    pad_x = 8 * ss
    pad_y = 6 * ss
    canvas_w = max_line_w + 2 * pad_x
    canvas_h = int(round(sum(asc + desc for _, asc, desc in line_metrics) + s_gap * max(0, len(all_lines) - 1) + 2 * pad_y))

    canvas = Image.new("RGBA", (canvas_w, canvas_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(canvas)
    text_rgba = hex_to_rgba(color)

    y_top = float(pad_y)
    for ln, (lw, asc, desc) in zip(all_lines, line_metrics):
        baseline_y = y_top + asc
        if align == "center":
            x_cur = pad_x + (max_line_w - lw) // 2
        elif align == "right":
            x_cur = pad_x + (max_line_w - lw)
        else:
            x_cur = pad_x

        for u in ln:
            if u["kind"] == "text":
                draw.text((x_cur, int(round(baseline_y))), u["text"], font=font, fill=text_rgba, anchor="ls")
                x_cur += u["w"]
            else:
                im = u["im"]
                top_y = int(round(baseline_y + math_base_nudge - u["ascent"]))
                canvas.paste(im, (x_cur + u["pad"], top_y), im)
                x_cur += u["w"]

        y_top += asc + desc + s_gap

    if ss > 1:
        out_w = max(1, int(round(canvas.width / ss)))
        out_h = max(1, int(round(canvas.height / ss)))
        canvas = canvas.resize((out_w, out_h), Image.Resampling.LANCZOS)
    return canvas


def render_rich_text_png(
    content: str,
    cache_dir: Path,
    font_px: int = 36,
    color: str = "#F1F5F9",
    math_color: str | None = None,
    bold: bool = False,
    max_width_px: int | None = None,
    align: str = "left",
    line_gap_px: int = 10,
) -> Path:
    """Cached PNG wrapper for Manim `ImageMobject` mixed CJK + inline LaTeX strings."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    sig = f"RICH|{content}|{font_px}|{color}|{math_color}|{bold}|{max_width_px}|{align}|{line_gap_px}"
    key = hashlib.sha256(sig.encode("utf-8")).hexdigest()[:18]
    out_p = cache_dir / f"rich_{key}.png"
    if not out_p.exists():
        im = render_rich_text_image(
            content=content,
            cache_dir=cache_dir,
            font_px=font_px,
            color=color,
            math_color=math_color,
            bold=bold,
            max_width_px=max_width_px,
            align=align,
            line_gap_px=line_gap_px,
            supersample=2,
        )
        im.save(str(out_p))
    return out_p


def render_subtitle_strip_png(
    sub_latex: str,
    out_png: Path,
    cache_dir: Path,
    strip_w: int = 1920,
    strip_h: int = 176,
    font_px: int = 38,
) -> Path:
    """
    Render a 1920x176 bottom-of-screen RGBA subtitle overlay strip with true LaTeX formulas
    inside a sleek translucent rounded dark pill.
    """
    out_png.parent.mkdir(parents=True, exist_ok=True)
    strip = Image.new("RGBA", (strip_w, strip_h), (0, 0, 0, 0))
    if not sub_latex.strip():
        strip.save(str(out_png))
        return out_png

    txt_im = render_rich_text_image(
        content=sub_latex.strip(),
        cache_dir=cache_dir,
        font_px=font_px,
        color="#F8FAFC",
        math_color="#7DD3FC",  # Subtle sky-cyan tint makes inline LaTeX formulas effortless to read!
        bold=False,
        max_width_px=1640,
        align="center",
        line_gap_px=10,
        supersample=2,
    )

    pad_x, pad_y = 26, 14
    pill_w = min(strip_w - 40, txt_im.width + 2 * pad_x)
    pill_h = min(strip_h - 12, txt_im.height + 2 * pad_y)
    pill_x = (strip_w - pill_w) // 2
    # Anchor near bottom of strip (leaving 24px bottom margin on 1080p frame)
    pill_y = max(4, strip_h - 24 - pill_h)

    draw = ImageDraw.Draw(strip)
    draw.rounded_rectangle(
        [pill_x, pill_y, pill_x + pill_w, pill_y + pill_h],
        radius=16,
        fill=(9, 13, 22, 212),
        outline=(56, 189, 248, 70),
        width=1,
    )

    tx = pill_x + (pill_w - txt_im.width) // 2
    ty = pill_y + (pill_h - txt_im.height) // 2
    strip.paste(txt_im, (tx, ty), txt_im)
    strip.save(str(out_png))
    return out_png
