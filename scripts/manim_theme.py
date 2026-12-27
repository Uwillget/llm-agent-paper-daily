#!/usr/bin/env python3
"""
Unified 3B1B / Manshi-inspired dark academic visual theme and audio-synced Manim Scene base class.
"""

import json
import os
from pathlib import Path
from manim import (
    Scene,
    Text,
    ImageMobject,
    RoundedRectangle,
    Rectangle,
    Line,
    VGroup,
    Group,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    UL,
    UR,
    DL,
    DR,
    ORIGIN,
    FadeIn,
    FadeOut,
)

from math_render import render_math_png


# ── Unified 3B1B / Dark Seminar Palette ──────────────────────────────────────
BG_COLOR = "#0B101B"
PANEL_BG = "#131C2E"
PANEL_BORDER = "#263654"
ACCENT_BLUE = "#58C4DD"      # 3B1B signature cyan-blue
ACCENT_GOLD = "#F4D03F"      # Highlight / insight yellow-gold
ACCENT_CORAL = "#FF6B6B"     # Bottleneck / warning / critical remark
ACCENT_GREEN = "#6EE7B7"     # Solution / gain / positive metric
ACCENT_PURPLE = "#C084FC"    # Mathematical / latent space accent
ACCENT_ORANGE = "#FB923C"    # Query / secondary emphasis
TEXT_PRIMARY = "#F1F5F9"
TEXT_SECONDARY = "#CBD5E1"
TEXT_MUTED = "#94A3B8"

CJK_FONT = "Noto Sans CJK SC"
MONO_FONT = "DejaVu Sans Mono"

# Safe content region (bottom y < -2.65 reserved strictly for subtitles!)
SAFE_TOP = 2.85
SAFE_BOTTOM = -2.45
SAFE_LEFT = -6.4
SAFE_RIGHT = 6.4


def cn_text(
    content: str,
    font_size: int = 28,
    color: str = TEXT_PRIMARY,
    weight: str = "NORMAL",
    max_width: float | None = None,
    line_spacing: float = 1.15,
) -> Text:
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
) -> Text:
    t = Text(content, font=MONO_FONT, font_size=font_size, color=color)
    if max_width is not None and t.width > max_width:
        t.scale(max_width / t.width)
    return t


def make_badge(label: str, color: str = ACCENT_BLUE, font_size: int = 18) -> VGroup:
    txt = cn_text(label, font_size=font_size, color=color, weight="BOLD")
    box = RoundedRectangle(
        corner_radius=0.12,
        width=txt.width + 0.36,
        height=txt.height + 0.2,
        stroke_color=color,
        stroke_width=1.6,
        fill_color=color,
        fill_opacity=0.14,
    )
    txt.move_to(box.get_center())
    return VGroup(box, txt)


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
        width=img.width + 0.22,
        height=img.height + 0.22,
        stroke_color=border_color,
        stroke_width=2.2,
        fill_color="#FFFFFF",
        fill_opacity=1.0,
    ).move_to(img.get_center())
    grp = Group(frame, img)
    if caption:
        cap = cn_text(caption, font_size=18, color=TEXT_MUTED, max_width=frame.width)
        cap.next_to(frame, DOWN, buff=0.16)
        grp.add(cap)
    return grp


class SyncedScene(Scene):
    """
    Base Manim Scene synchronized tightly to `build/timings.json`.
    Subclasses set `seg_id` and `paper_dir` (or read PAPER_DIR env var).
    """

    seg_id: str = ""
    chapter_tag: str = ""
    section_title: str = ""
    style_label: str = "3B1B 直觉篇"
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

        # Compute global progress automatically
        order = self.all_timings["segment_order"]
        if self.seg_id in order:
            self.progress_frac = (order.index(self.seg_id) + 1) / len(order)

    def math_img(
        self,
        tex: str,
        height: float = 0.65,
        color: str = TEXT_PRIMARY,
        fontsize: int = 36,
    ) -> ImageMobject:
        png = render_math_png(tex, self.tex_cache, color=color, fontsize=fontsize)
        im = ImageMobject(str(png))
        im.scale_to_fit_height(height)
        return im

    def play_synced(self, *animations, run_time: float = 0.8, **kwargs):
        self.play(*animations, run_time=run_time, **kwargs)
        self.elapsed += run_time

    def wait_synced(self, duration: float):
        if duration > 0.02:
            self.wait(duration)
            self.elapsed += duration

    def wait_until_line(self, line_idx: int, offset: float = 0.0):
        """Wait until the narration reaches `line_idx` (+ optional offset)."""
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
        """Pad smoothly so total scene duration matches segment audio exactly."""
        remaining = self.seg_duration - self.elapsed
        if remaining > 0.03:
            self.wait(remaining)
            self.elapsed += remaining

    def add_header(self, title: str | None = None, tag: str | None = None) -> VGroup:
        """Render clean top header bar + progress line without invading content or subtitle safe zones."""
        t_str = title or self.section_title or self.seg_meta["title"]
        tag_str = tag or self.chapter_tag

        # Top subtle progress bar across full frame width
        bg_bar = Line([-7.11, 3.96, 0], [7.11, 3.96, 0], stroke_width=5, color="#1E293B")
        fg_end = -7.11 + 14.22 * self.progress_frac
        fg_bar = Line([-7.11, 3.96, 0], [fg_end, 3.96, 0], stroke_width=5, color=self.style_color)

        badge = make_badge(self.style_label, color=self.style_color, font_size=17)
        badge.to_corner(UR, buff=0.30).shift(DOWN * 0.08)

        header_left = VGroup()
        if tag_str:
            tag_m = mono_text(tag_str, font_size=19, color=self.style_color)
            title_m = cn_text(t_str, font_size=26, color=TEXT_PRIMARY, weight="BOLD", max_width=8.6)
            title_m.next_to(tag_m, RIGHT, buff=0.22)
            header_left.add(tag_m, title_m)
        else:
            title_m = cn_text(t_str, font_size=26, color=TEXT_PRIMARY, weight="BOLD", max_width=9.5)
            header_left.add(title_m)

        header_left.to_corner(UL, buff=0.32).shift(DOWN * 0.06)

        divider = Line([-6.65, 3.12, 0], [6.65, 3.12, 0], stroke_width=1.2, color="#1E293B")

        header = VGroup(bg_bar, fg_bar, header_left, badge, divider)
        self.add(header)
        return header
