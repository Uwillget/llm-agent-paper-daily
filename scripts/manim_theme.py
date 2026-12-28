#!/usr/bin/env python3
"""
Unified dark academic visual theme and audio-synced Manim Scene base class,
with seamless inline LaTeX ($...$) support in titles, badges, and text blocks.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from PIL import Image
from manim import (
    Scene,
    Mobject,
    Text,
    ImageMobject,
    RoundedRectangle,
    Line,
    VGroup,
    Group,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    UL,
    UR,
)

from rich_latex import render_display_math_png, render_rich_text_png


# ── Unified Dark Academic Palette ────────────────────────────────────────────
BG_COLOR = "#0B101B"
PANEL_BG = "#131C2E"
PANEL_BORDER = "#263654"
ACCENT_BLUE = "#58C4DD"      # Signature cyan-blue
ACCENT_GOLD = "#F4D03F"      # Highlight / insight yellow-gold
ACCENT_CORAL = "#FF6B6B"     # Bottleneck / warning / critical remark
ACCENT_GREEN = "#6EE7B7"     # Solution / gain / positive metric
ACCENT_PURPLE = "#C084FC"    # Mathematical / latent space accent
ACCENT_ORANGE = "#FB923C"    # Secondary emphasis
TEXT_PRIMARY = "#F1F5F9"
TEXT_SECONDARY = "#CBD5E1"
TEXT_MUTED = "#94A3B8"

CJK_FONT = "Noto Sans CJK SC"
MONO_FONT = "DejaVu Sans Mono"

# 1080p Manim pixel-to-unit ratio (frame_height = 8.0 over 1080 px)
PX_TO_UNIT = 8.0 / 1080.0

# Safe content region (bottom y < -2.50 reserved strictly for LaTeX subtitle pill!)
SAFE_TOP = 2.85
SAFE_BOTTOM = -2.42
SAFE_LEFT = -6.45
SAFE_RIGHT = 6.45


def _default_cache_dir() -> Path:
    pdir = os.environ.get("PAPER_DIR")
    if pdir:
        return Path(pdir).resolve() / "build" / "tex_cache"
    return Path("/tmp/manim_rich_latex_cache")


def rich_text(
    content: str,
    font_size: int = 24,
    color: str = TEXT_PRIMARY,
    math_color: str | None = None,
    bold: bool = False,
    max_width: float | None = None,
    align: str = "left",
    cache_dir: Path | None = None,
) -> ImageMobject:
    """
    Render mixed Chinese + inline `$...$` LaTeX math into a 1:1 pixel-accurate `ImageMobject`.
    """
    cdir = cache_dir or _default_cache_dir()
    font_px = max(14, int(round(font_size * 1.32)))
    max_w_px = int(round(max_width / PX_TO_UNIT)) if max_width is not None else None
    png_path = render_rich_text_png(
        content=content,
        cache_dir=cdir,
        font_px=font_px,
        color=color,
        math_color=math_color or color,
        bold=bold,
        max_width_px=max_w_px,
        align=align,
        line_gap_px=max(6, int(round(font_px * 0.28))),
    )
    with Image.open(png_path) as pil_im:
        pw, ph = pil_im.size
    im = ImageMobject(str(png_path))
    im.scale_to_fit_height(ph * PX_TO_UNIT)
    if max_width is not None and im.width > max_width:
        im.scale(max_width / im.width)
    return im


def cn_text(
    content: str,
    font_size: int = 26,
    color: str = TEXT_PRIMARY,
    weight: str = "NORMAL",
    max_width: float | None = None,
    line_spacing: float = 1.15,
    math_color: str | None = None,
    align: str = "left",
) -> Mobject:
    """
    Smart CJK text constructor: automatically switches to `rich_text` (true LaTeX inline rendering)
    whenever `$` is present in `content`.
    """
    if "$" in content:
        return rich_text(
            content=content,
            font_size=font_size,
            color=color,
            math_color=math_color,
            bold=(weight == "BOLD"),
            max_width=max_width,
            align=align,
        )
    t = Text(
        content,
        font=CJK_FONT,
        font_size=font_size,
        color=color,
        weight=weight,
        line_spacing=line_spacing,
    )
    if max_width is not None and t.width > max_width:
        t.scale(max_width / t.width)
    return t


def mono_text(
    content: str,
    font_size: int = 22,
    color: str = ACCENT_BLUE,
    max_width: float | None = None,
) -> Mobject:
    if "$" in content:
        return rich_text(content=content, font_size=font_size, color=color, max_width=max_width)
    t = Text(content, font=MONO_FONT, font_size=font_size, color=color)
    if max_width is not None and t.width > max_width:
        t.scale(max_width / t.width)
    return t


def make_badge(
    label: str,
    color: str = ACCENT_BLUE,
    font_size: int = 18,
    math_color: str | None = None,
    max_width: float | None = None,
) -> Group:
    txt = cn_text(
        label,
        font_size=font_size,
        color=color,
        weight="BOLD",
        math_color=math_color or color,
        max_width=(max_width - 0.36) if max_width else None,
    )
    box = RoundedRectangle(
        corner_radius=0.12,
        width=txt.width + 0.36,
        height=txt.height + 0.20,
        stroke_color=color,
        stroke_width=1.6,
        fill_color=color,
        fill_opacity=0.14,
    )
    txt.move_to(box.get_center())
    return Group(box, txt)


def make_card(
    width: float,
    height: float,
    fill_color: str = PANEL_BG,
    stroke_color: str = PANEL_BORDER,
    stroke_width: float = 1.8,
    fill_opacity: float = 0.92,
    corner_radius: float = 0.18,
) -> RoundedRectangle:
    return RoundedRectangle(
        corner_radius=corner_radius,
        width=width,
        height=height,
        fill_color=fill_color,
        fill_opacity=fill_opacity,
        stroke_color=stroke_color,
        stroke_width=stroke_width,
    )


def make_paper_frame(
    img_path: str | Path,
    caption: str = "",
    max_width: float = 6.2,
    max_height: float = 4.5,
    border_color: str = ACCENT_BLUE,
) -> Group:
    img = ImageMobject(str(img_path))
    scale_w = max_width / img.width
    scale_h = max_height / img.height
    img.scale(min(scale_w, scale_h))
    frame = RoundedRectangle(
        corner_radius=0.14,
        width=img.width + 0.20,
        height=img.height + 0.20,
        stroke_color=border_color,
        stroke_width=2.2,
        fill_color="#FFFFFF",
        fill_opacity=1.0,
    ).move_to(img.get_center())
    grp = Group(frame, img)
    if caption:
        cap = cn_text(caption, font_size=17, color=TEXT_MUTED, max_width=max(frame.width, 4.5))
        cap.next_to(frame, DOWN, buff=0.14)
        grp.add(cap)
    return grp


class SyncedScene(Scene):
    """
    Base Manim Scene synchronized tightly to sample-accurate `build/timings.json`.
    """

    seg_id: str = ""
    chapter_tag: str = ""
    section_title: str = ""
    category_label: str = "核心直觉"
    style_color: str = ACCENT_BLUE
    progress_frac: float = 0.0

    def setup(self):
        self.camera.background_color = BG_COLOR
        paper_dir_env = os.environ.get("PAPER_DIR")
        if not paper_dir_env:
            raise RuntimeError("PAPER_DIR environment variable must be set when rendering SyncedScene.")
        self.paper_dir = Path(paper_dir_env).resolve()
        self.build_dir = self.paper_dir / "build"
        self.tex_cache = self.build_dir / "tex_cache"
        self.assets_dir = self.build_dir / "assets"

        timings_path = self.build_dir / "timings.json"
        with open(timings_path, "r", encoding="utf-8") as f:
            self.all_timings = json.load(f)

        self.seg_meta = self.all_timings["segments"][self.seg_id]
        self.seg_duration = float(self.seg_meta["duration"])
        self.lines = self.seg_meta["lines"]
        self.elapsed = 0.0

        order = self.all_timings["segment_order"]
        if self.seg_id in order:
            self.progress_frac = (order.index(self.seg_id) + 1) / len(order)

    def math_img(
        self,
        tex: str,
        height: float | None = 0.65,
        color: str = TEXT_PRIMARY,
        cap_px: float = 44.0,
        max_width: float | None = None,
    ) -> ImageMobject:
        png = render_display_math_png(tex, self.tex_cache, color=color, target_cap_px=cap_px)
        im = ImageMobject(str(png))
        if height is not None:
            im.scale_to_fit_height(height)
        else:
            with Image.open(png) as pil_im:
                im.scale_to_fit_height(pil_im.height * PX_TO_UNIT)
        if max_width is not None and im.width > max_width:
            im.scale(max_width / im.width)
        return im

    def play_synced(self, *animations, run_time: float = 0.8, **kwargs):
        self.play(*animations, run_time=run_time, **kwargs)
        self.elapsed += run_time

    def wait_synced(self, duration: float):
        if duration > 0.02:
            self.wait(duration)
            self.elapsed += duration

    def wait_until_line(self, line_idx: int, offset: float = 0.0):
        target = self.lines[line_idx]["start"] + offset
        delta = target - self.elapsed
        if delta > 0.03:
            self.wait(delta)
            self.elapsed += delta

    def wait_until_line_end(self, line_idx: int, offset: float = 0.0):
        target = self.lines[line_idx]["end"] + offset
        delta = target - self.elapsed
        if delta > 0.03:
            self.wait(delta)
            self.elapsed += delta

    def finish_sync(self):
        remaining = self.seg_duration - self.elapsed
        if remaining > 0.03:
            self.wait(remaining)
            self.elapsed += remaining

    def add_header(self, title: str | None = None, tag: str | None = None) -> Group:
        """Render clean top header bar + progress line without invading content or subtitle safe zones."""
        t_str = title or self.section_title or self.seg_meta["title"]
        tag_str = tag or self.chapter_tag

        bg_bar = Line([-7.11, 3.96, 0], [7.11, 3.96, 0], stroke_width=5, color="#1E293B")
        fg_end = -7.11 + 14.22 * self.progress_frac
        fg_bar = Line([-7.11, 3.96, 0], [fg_end, 3.96, 0], stroke_width=5, color=self.style_color)

        badge = make_badge(self.category_label, color=self.style_color, font_size=16)
        badge.to_corner(UR, buff=0.30).shift(DOWN * 0.08)

        if tag_str:
            tag_m = mono_text(tag_str, font_size=19, color=self.style_color)
            title_m = cn_text(
                t_str,
                font_size=25,
                color=TEXT_PRIMARY,
                weight="BOLD",
                math_color=ACCENT_GOLD,
                max_width=8.8,
            )
            tag_m.to_corner(UL, buff=0.32).shift(DOWN * 0.12)
            title_m.next_to(tag_m, RIGHT, buff=0.22)
            header_left = Group(tag_m, title_m)
        else:
            title_m = cn_text(
                t_str,
                font_size=25,
                color=TEXT_PRIMARY,
                weight="BOLD",
                math_color=ACCENT_GOLD,
                max_width=9.6,
            )
            title_m.to_corner(UL, buff=0.32).shift(DOWN * 0.08)
            header_left = Group(title_m)

        divider = Line([-6.65, 3.12, 0], [6.65, 3.12, 0], stroke_width=1.2, color="#1E293B")

        header = Group(bg_bar, fg_bar, header_left, badge, divider)
        self.add(header)
        return header
