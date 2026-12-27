#!/usr/bin/env python3
"""
Day 001: Attention Is All You Need (Vaswani et al., NeurIPS 2017)
10-Scene Hybrid Video: 3B1B / Manshi First-Principles Intuition + Dr. Lau Cloud-Seminar Walkthrough.
"""

import math
import numpy as np
from manim import (
    VGroup,
    Group,
    Text,
    Line,
    Arrow,
    DashedLine,
    CurvedArrow,
    Circle,
    Dot,
    Square,
    Rectangle,
    RoundedRectangle,
    Axes,
    Polygon,
    Arc,
    ValueTracker,
    always_redraw,
    FadeIn,
    FadeOut,
    Create,
    Write,
    GrowArrow,
    GrowFromEdge,
    GrowFromCenter,
    Transform,
    ReplacementTransform,
    Indicate,
    LaggedStart,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    UL,
    UR,
    DL,
    DR,
    ORIGIN,
    PI,
    TAU,
    linear,
    smooth,
)

from manim_theme import (
    SyncedScene,
    BG_COLOR,
    PANEL_BG,
    PANEL_BORDER,
    ACCENT_BLUE,
    ACCENT_GOLD,
    ACCENT_CORAL,
    ACCENT_GREEN,
    ACCENT_PURPLE,
    ACCENT_ORANGE,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    TEXT_MUTED,
    cn_text,
    mono_text,
    make_badge,
    make_card,
    make_paper_frame,
)


# =============================================================================
# Scene 01: Intro — Why "All You Need"?
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 10"
    section_title = "开篇立意 · 为什么敢叫 All You Need？"
    style_label = "3B1B 直觉篇"
    style_color = ACCENT_BLUE

    def construct(self):
        # Ambient subtle glowing horizontal rules
        top_line = Line([-6.5, 3.35, 0], [6.5, 3.35, 0], stroke_width=1.4, color=PANEL_BORDER)
        day_badge = make_badge("DAY 001 · 经典奠基", color=ACCENT_GOLD, font_size=19)
        day_badge.move_to([0, 2.75, 0])

        main_title = Text(
            "Attention Is All You Need",
            font="Noto Sans CJK SC",
            font_size=54,
            weight="BOLD",
            color=TEXT_PRIMARY,
        ).move_to([0, 1.85, 0])

        sub_meta = cn_text(
            "Vaswani et al.  ·  NeurIPS 2017  ·  arXiv:1706.03762",
            font_size=22,
            color=ACCENT_BLUE,
        ).next_to(main_title, DOWN, buff=0.22)

        self.play_synced(FadeIn(top_line), FadeIn(day_badge, shift=DOWN * 0.2), run_time=0.7)
        self.play_synced(Write(main_title), FadeIn(sub_meta, shift=UP * 0.15), run_time=1.3)

        # Timeline across middle
        self.wait_until_line(1, offset=0.5)
        nodes_data = [
            ("2014", "Seq2Seq\nRNN / LSTM", TEXT_MUTED),
            ("2015", "Bahdanau\nAttention 外挂", ACCENT_BLUE),
            ("2017", "Transformer\n全注意力骨架", ACCENT_GOLD),
            ("2018–2026", "BERT / GPT\n现代大模型时代", ACCENT_GREEN),
        ]
        timeline_line = Line([-5.2, 0.25, 0], [5.2, 0.25, 0], stroke_width=2.5, color=PANEL_BORDER)
        tl_nodes = VGroup()
        xs = [-4.6, -1.55, 1.55, 4.6]
        for x, (yr, desc, col) in zip(xs, nodes_data):
            dot = Dot([x, 0.25, 0], radius=0.11 if yr != "2017" else 0.15, color=col)
            yr_t = mono_text(yr, font_size=18, color=col).next_to(dot, UP, buff=0.18)
            desc_t = cn_text(desc, font_size=18, color=TEXT_PRIMARY if yr == "2017" else TEXT_SECONDARY)
            desc_t.next_to(dot, DOWN, buff=0.20)
            if yr == "2017":
                glow = Circle(radius=0.26, stroke_color=ACCENT_GOLD, stroke_width=2.2).move_to(dot)
                tl_nodes.add(VGroup(glow, dot, yr_t, desc_t))
            else:
                tl_nodes.add(VGroup(dot, yr_t, desc_t))

        self.play_synced(Create(timeline_line), LaggedStart(*[FadeIn(n, shift=UP * 0.15) for n in tl_nodes], lag_ratio=0.18), run_time=1.8)

        # Three deep questions cards
        self.wait_until_line(2, offset=0.5)
        self.play_synced(
            VGroup(day_badge, main_title, sub_meta).animate.scale(0.68).to_edge(UP, buff=0.28),
            FadeOut(top_line),
            VGroup(timeline_line, tl_nodes).animate.shift(UP * 1.15).scale(0.84),
            run_time=1.0,
        )

        q_specs = [
            ("01", "为何敢叫 All You Need？", "从辅助检索外挂跃迁为\n唯一序列计算骨架", ACCENT_BLUE),
            ("02", "第一性原理数学直觉", "√d_k 方差守恒 · 多头子空间\n正弦旋转矩阵伏笔", ACCENT_GOLD),
            ("03", "云组会批判与演进", "原论文图表消融拆解\n现代 LLM 改掉了什么？", ACCENT_GREEN),
        ]
        cards = VGroup()
        for idx, (num, qtitle, qdesc, col) in enumerate(q_specs):
            c = make_card(3.85, 2.35, stroke_color=col)
            n_m = mono_text(num, font_size=28, color=col).move_to(c.get_top() + DOWN * 0.42 + LEFT * 1.35)
            qt_m = cn_text(qtitle, font_size=22, color=TEXT_PRIMARY, weight="BOLD", max_width=3.45)
            qt_m.move_to(c.get_center() + UP * 0.15)
            qd_m = cn_text(qdesc, font_size=18, color=TEXT_SECONDARY, max_width=3.45)
            qd_m.move_to(c.get_center() + DOWN * 0.62)
            cards.add(VGroup(c, n_m, qt_m, qd_m))
        cards.arrange(RIGHT, buff=0.35).move_to([0, -0.78, 0])

        self.wait_until_line(3)
        self.play_synced(FadeIn(cards[0], shift=UP * 0.25), run_time=0.8)
        self.wait_until_line(4)
        self.play_synced(FadeIn(cards[1], shift=UP * 0.25), run_time=0.8)
        self.wait_until_line(5)
        self.play_synced(FadeIn(cards[2], shift=UP * 0.25), run_time=0.8)

        # Dual style roadmap pill at bottom of safe zone
        self.wait_until_line(6)
        b1 = make_badge("前半段 · 3B1B / 漫士风：核心思想与几何直觉", color=ACCENT_BLUE, font_size=18)
        arr = Arrow(LEFT * 0.4, RIGHT * 0.4, color=TEXT_MUTED, stroke_width=2.5, max_tip_length_to_length_ratio=0.25)
        b2 = make_badge("后半段 · 云组会精读：原图实验与批判反思", color=ACCENT_GOLD, font_size=18)
        footer_bar = VGroup(b1, arr, b2).arrange(RIGHT, buff=0.28).move_to([0, -2.25, 0])
        self.play_synced(FadeIn(footer_bar, shift=UP * 0.15), run_time=0.9)

        self.finish_sync()


# =============================================================================
# Scene 02: Physical Bottleneck — RNN Sequential Lock vs Self-Attention O(1)
# =============================================================================
class S02Bottleneck(SyncedScene):
    seg_id = "s02_bottleneck"
    chapter_tag = "02 / 10"
    section_title = "物理瓶颈 · RNN 的串行锁与信号衰减"
    style_label = "3B1B 直觉篇"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        # Two side-by-side comparison panels
        left_panel = make_card(5.95, 4.95, stroke_color=ACCENT_CORAL).move_to([-3.22, 0.22, 0])
        right_panel = make_card(5.95, 4.95, stroke_color=ACCENT_BLUE).move_to([3.22, 0.22, 0])

        l_title = cn_text("RNN / LSTM 循环架构", font_size=24, color=ACCENT_CORAL, weight="BOLD")
        l_title.move_to(left_panel.get_top() + DOWN * 0.42)
        r_title = cn_text("Self-Attention 全连接架构", font_size=24, color=ACCENT_BLUE, weight="BOLD")
        r_title.move_to(right_panel.get_top() + DOWN * 0.42)

        self.play_synced(
            FadeIn(left_panel), FadeIn(l_title),
            FadeIn(right_panel), FadeIn(r_title),
            run_time=0.9,
        )

        # Build RNN chain (5 nodes) on left
        tokens = ["x₁", "x₂", "x₃", "x₄", "x₅"]
        rnn_nodes = VGroup()
        rnn_arrows = VGroup()
        rnn_xs = np.linspace(-5.35, -1.10, 5)
        for i, (x, tok) in enumerate(zip(rnn_xs, tokens)):
            box = RoundedRectangle(
                corner_radius=0.10, width=0.72, height=0.72,
                fill_color="#1E293B", fill_opacity=1.0,
                stroke_color=TEXT_MUTED, stroke_width=2.0,
            ).move_to([x, 0.52, 0])
            lbl = mono_text(f"h{i+1}", font_size=20, color=TEXT_PRIMARY).move_to(box)
            in_lbl = mono_text(tok, font_size=17, color=TEXT_MUTED).next_to(box, DOWN, buff=0.18)
            rnn_nodes.add(VGroup(box, lbl, in_lbl))
        for i in range(4):
            a = Arrow(
                rnn_nodes[i][0].get_right(), rnn_nodes[i + 1][0].get_left(),
                buff=0.06, stroke_width=2.6, color=TEXT_MUTED, max_tip_length_to_length_ratio=0.28,
            )
            rnn_arrows.add(a)

        rnn_eq = self.math_img(r"h_t = f(h_{t-1}, x_t)", height=0.40, color=ACCENT_CORAL)
        rnn_eq.move_to([-3.22, 1.88, 0])

        self.wait_until_line(2)
        self.play_synced(FadeIn(rnn_eq), FadeIn(rnn_nodes), Create(rnn_arrows), run_time=1.0)

        # Animate strictly sequential execution t=1 -> t=5
        step_badge = make_badge("顺序计算步数：O(n)  无法并行", color=ACCENT_CORAL, font_size=18)
        step_badge.move_to([-3.22, -0.68, 0])
        self.wait_until_line(3)
        self.play_synced(FadeIn(step_badge), run_time=0.4)
        for i in range(5):
            anims = [rnn_nodes[i][0].animate.set_stroke(ACCENT_CORAL, width=3.5).set_fill("#3B1922", opacity=1.0)]
            if i > 0:
                anims.append(rnn_arrows[i - 1].animate.set_color(ACCENT_CORAL))
            self.play_synced(*anims, run_time=0.42)

        # Animate signal/gradient decay from h5 -> h1
        self.wait_until_line(4)
        path_badge = make_badge("最大信号路径：O(n)  长程梯度衰减", color=ACCENT_ORANGE, font_size=18)
        path_badge.move_to([-3.22, -1.32, 0])
        self.play_synced(FadeIn(path_badge), run_time=0.5)

        grad_dots = VGroup()
        opacities = [1.0, 0.70, 0.45, 0.24, 0.10]
        radii = [0.14, 0.12, 0.10, 0.085, 0.07]
        for idx, x in enumerate(reversed(rnn_xs)):
            d = Dot([x, 1.08, 0], radius=radii[idx], color=ACCENT_GOLD, fill_opacity=opacities[idx])
            pct = mono_text(f"{int(opacities[idx]*100)}%", font_size=14, color=ACCENT_GOLD).next_to(d, UP, buff=0.06)
            grad_dots.add(VGroup(d, pct))
        self.play_synced(LaggedStart(*[FadeIn(gd) for gd in grad_dots], lag_ratio=0.32), run_time=1.8)

        # Brief CNN note at bottom of left panel
        self.wait_until_line(6)
        cnn_note = cn_text(
            "注：CNN 虽可并行，但受限于卷积核 k，全局连接仍需 O(log_k n) 层",
            font_size=16, color=TEXT_MUTED, max_width=5.4,
        ).move_to([-3.22, -1.85, 0])
        self.play_synced(FadeIn(cnn_note), run_time=0.7)

        # Right side: Self-Attention complete graph
        self.wait_until_line(7)
        att_xs = np.linspace(1.10, 5.35, 5)
        att_nodes = VGroup()
        for i, (x, tok) in enumerate(zip(att_xs, tokens)):
            box = RoundedRectangle(
                corner_radius=0.10, width=0.72, height=0.72,
                fill_color="#12283A", fill_opacity=1.0,
                stroke_color=ACCENT_BLUE, stroke_width=2.4,
            ).move_to([x, 0.55, 0])
            lbl = mono_text(tok, font_size=20, color=TEXT_PRIMARY).move_to(box)
            att_nodes.add(VGroup(box, lbl))

        self.play_synced(FadeIn(att_nodes, shift=UP * 0.15), run_time=0.7)

        # All pairwise arcs light up simultaneously!
        self.wait_until_line(8)
        arcs = VGroup()
        for i in range(5):
            for j in range(i + 1, 5):
                dist = j - i
                is_long = (i == 0 and j == 4)
                p1 = att_nodes[i][0].get_top()
                p2 = att_nodes[j][0].get_top()
                arc = Arc(
                    radius=(p2[0] - p1[0]) / 2.0,
                    start_angle=PI,
                    angle=-PI,
                    stroke_width=3.6 if is_long else 1.5,
                    color=ACCENT_GOLD if is_long else ACCENT_BLUE,
                    stroke_opacity=1.0 if is_long else 0.45,
                )
                # Position arc smoothly above token boxes
                arc.scale([1.0, 0.48 + 0.05 * dist, 1.0])
                arc.move_to([(p1[0] + p2[0]) / 2.0, p1[1] + arc.height / 2.0 + 0.04, 0])
                arcs.add(arc)

        direct_lbl = cn_text("任意两点 1 步直连！", font_size=20, color=ACCENT_GOLD, weight="BOLD")
        direct_lbl.move_to([3.22, 2.08, 0])

        sa_b1 = make_badge("顺序计算步数：O(1)  全序列矩阵并行", color=ACCENT_GREEN, font_size=18)
        sa_b1.move_to([3.22, -0.45, 0])
        sa_b2 = make_badge("最大信号路径：O(1)  长程依赖无损直达", color=ACCENT_GOLD, font_size=18)
        sa_b2.move_to([3.22, -1.15, 0])
        sa_note = cn_text(
            "Attention 从外挂扶正为唯一骨架 → 释放 GPU 全部矩阵算力",
            font_size=17, color=TEXT_SECONDARY, max_width=5.4,
        ).move_to([3.22, -1.85, 0])

        self.play_synced(Create(arcs), FadeIn(direct_lbl), run_time=1.3)
        self.play_synced(FadeIn(sa_b1), FadeIn(sa_b2), FadeIn(sa_note), run_time=0.9)

        self.finish_sync()


# =============================================================================
# Scene 03: Scaled Dot-Product Attention — Why 1/sqrt(d_k)?
# =============================================================================
class S03ScaledDotProduct(SyncedScene):
    seg_id = "s03_scaled_dot_product"
    chapter_tag = "03 / 10"
    section_title = "魔鬼细节 · 为什么要除以 √d_k ？"
    style_label = "3B1B 直觉篇"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        # Hero formula
        hero_eq = self.math_img(
            r"\mathrm{Attention}(Q, K, V) = \mathrm{softmax}\!\left(\frac{Q K^T}{\sqrt{d_k}}\right) V",
            height=1.18,
            color=TEXT_PRIMARY,
        ).move_to([0, 1.35, 0])

        self.play_synced(FadeIn(hero_eq, scale=0.92), run_time=1.0)

        # Highlight sqrt(d_k)
        self.wait_until_line(1, offset=0.2)
        sqrt_box = RoundedRectangle(
            corner_radius=0.10, width=1.15, height=0.58,
            stroke_color=ACCENT_GOLD, stroke_width=3.0,
            fill_color=ACCENT_GOLD, fill_opacity=0.14,
        ).move_to([2.42, 1.00, 0])
        q_mark = cn_text("为什么要除它？", font_size=22, color=ACCENT_GOLD, weight="BOLD")
        q_mark.next_to(sqrt_box, DOWN, buff=0.22)
        self.play_synced(Create(sqrt_box), FadeIn(q_mark), run_time=0.8)

        # Move formula to top compact bar and open two-column proof + live Softmax animation
        self.wait_until_line(2)
        self.play_synced(
            FadeOut(sqrt_box), FadeOut(q_mark),
            hero_eq.animate.scale(0.65).move_to([0, 2.38, 0]),
            run_time=0.8,
        )

        # Left card: Variance proof (Footnote 4)
        proof_card = make_card(5.85, 4.10, stroke_color=ACCENT_PURPLE).move_to([-3.25, -0.22, 0])
        p_head = cn_text("原论文 Footnote 4 · 方差膨胀推导", font_size=21, color=ACCENT_PURPLE, weight="BOLD")
        p_head.move_to(proof_card.get_top() + DOWN * 0.38)
        self.play_synced(FadeIn(proof_card), FadeIn(p_head), run_time=0.6)

        eq1 = self.math_img(r"q_i, k_i \sim \mathcal{N}(0, 1)\ \ (\mathrm{i.i.d.})", height=0.46, color=TEXT_PRIMARY)
        eq1.move_to([-3.25, 0.65, 0])
        self.wait_until_line(3)
        self.play_synced(FadeIn(eq1, shift=RIGHT * 0.15), run_time=0.7)

        eq2 = self.math_img(r"\mathbb{E}[q \cdot k] = 0", height=0.45, color=TEXT_SECONDARY)
        eq2.move_to([-3.25, -0.02, 0])
        eq3 = self.math_img(
            r"\mathrm{Var}\!\left(\sum_{i=1}^{d_k} q_i k_i\right) = \sum_{i=1}^{d_k} 1 = d_k",
            height=0.78, color=ACCENT_CORAL,
        ).move_to([-3.25, -0.82, 0])
        self.wait_until_line(4)
        self.play_synced(FadeIn(eq2), FadeIn(eq3, shift=UP * 0.15), run_time=1.0)

        # Right card: Live Softmax Saturation Bar Chart
        chart_card = make_card(5.95, 4.10, stroke_color=ACCENT_BLUE).move_to([3.20, -0.22, 0])
        c_head = cn_text("Softmax 概率分布与梯度动态演示", font_size=21, color=ACCENT_BLUE, weight="BOLD")
        c_head.move_to(chart_card.get_top() + DOWN * 0.38)

        base_logits = np.array([1.15, 0.35, -0.20, -0.75, 0.65])

        def softmax_probs(scale: float) -> np.ndarray:
            z = base_logits * scale
            z = z - np.max(z)
            e = np.exp(z)
            return e / np.sum(e)

        scale_tracker = ValueTracker(1.0)
        bar_base_y = -1.45
        bar_max_h = 2.05
        bar_xs = np.linspace(1.15, 5.25, 5)
        bar_labels = ["k₁", "k₂", "k₃", "k₄", "k₅"]

        def make_bars():
            sc = scale_tracker.get_value()
            probs = softmax_probs(sc)
            saturated = sc > 3.5
            col_main = ACCENT_CORAL if saturated else ACCENT_GREEN
            grp = VGroup()
            baseline = Line([0.60, bar_base_y, 0], [5.80, bar_base_y, 0], stroke_width=2, color=PANEL_BORDER)
            grp.add(baseline)
            for bx, p, bl in zip(bar_xs, probs, bar_labels):
                h = max(0.04, p * bar_max_h)
                bar = Rectangle(
                    width=0.58, height=h,
                    fill_color=col_main if p == np.max(probs) else ACCENT_BLUE,
                    fill_opacity=0.88, stroke_width=1.2, stroke_color=TEXT_PRIMARY,
                ).move_to([bx, bar_base_y + h / 2.0, 0])
                p_txt = mono_text(f"{p:.2f}", font_size=15, color=TEXT_PRIMARY).next_to(bar, UP, buff=0.06)
                l_txt = mono_text(bl, font_size=16, color=TEXT_MUTED).move_to([bx, bar_base_y - 0.24, 0])
                grp.add(bar, p_txt, l_txt)

            # Scale & status readout
            status_str = (
                f"未缩放 (std = {sc:.1f}) · 坍缩独热！梯度 → 0"
                if saturated
                else f"方差稳定 (std = {sc:.1f}) · Softmax 梯度健康"
            )
            st_col = ACCENT_CORAL if saturated else ACCENT_GREEN
            st_badge = make_badge(status_str, color=st_col, font_size=16).move_to([3.20, 0.92, 0])
            grp.add(st_badge)
            return grp

        dyn_bars = always_redraw(make_bars)

        self.wait_until_line(5)
        self.play_synced(FadeIn(chart_card), FadeIn(c_head), FadeIn(dyn_bars), run_time=0.8)
        # Ramp up std from 1.0 -> 8.0 (d_k = 64 unscaled!)
        self.wait_until_line(6)
        self.play_synced(scale_tracker.animate.set_value(8.0), run_time=2.2, rate_func=smooth)

        # Show gradient vanishing note on left
        self.wait_until_line(7)
        grad_warn = cn_text("p → 1 或 0 ⇒ ∂softmax/∂z ≈ 0（梯度消失）", font_size=17, color=ACCENT_CORAL, max_width=5.3)
        grad_warn.move_to([-3.25, -1.65, 0])
        self.play_synced(FadeIn(grad_warn), run_time=0.6)

        # Apply 1/sqrt(d_k) scaling -> smooth recovery back to std = 1.0!
        self.wait_until_line(8)
        fix_eq = self.math_img(
            r"\mathrm{Var}\!\left(\frac{q \cdot k}{\sqrt{d_k}}\right) = \frac{d_k}{d_k} = 1",
            height=0.72, color=ACCENT_GREEN,
        ).move_to([-3.25, -1.68, 0])
        self.play_synced(
            FadeOut(grad_warn),
            FadeIn(fix_eq, shift=UP * 0.12),
            scale_tracker.animate.set_value(1.0),
            run_time=1.8,
            rate_func=smooth,
        )

        # Bottom GPU GEMM note
        self.wait_until_line(9)
        gemm_note = cn_text(
            "工程红利：点积注意力 = 高度优化的稠密矩阵乘 (GEMM)，比加性注意力更快更省显存",
            font_size=17, color=ACCENT_GOLD, max_width=5.5,
        ).move_to([3.20, -2.02, 0])
        self.play_synced(FadeIn(gemm_note), run_time=0.7)

        self.finish_sync()


# =============================================================================
# Scene 04: Multi-Head Attention — Equal-FLOP Multi-Subspace Routing + Fig 3
# =============================================================================
class S04MultiHead(SyncedScene):
    seg_id = "s04_multi_head"
    chapter_tag = "04 / 10"
    section_title = "Multi-Head 本质 · 同算力多子空间并行路由"
    style_label = "3B1B 直觉篇"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        # Left side: 512-dim splitting into 8x64 subspaces
        in_bar = RoundedRectangle(
            corner_radius=0.08, width=0.52, height=3.15,
            fill_color=ACCENT_BLUE, fill_opacity=0.25,
            stroke_color=ACCENT_BLUE, stroke_width=2.4,
        ).move_to([-5.65, 0.45, 0])
        in_lbl = cn_text("输入向量\nd = 512", font_size=17, color=TEXT_PRIMARY).next_to(in_bar, DOWN, buff=0.14)

        self.play_synced(FadeIn(in_bar), FadeIn(in_lbl), run_time=0.7)

        # Split into 4 representative subspace heads (showing 8×64 = 512)
        head_specs = [
            ("Head 1 (64维)", "句法主谓依赖", ACCENT_BLUE),
            ("Head 2 (64维)", "动词远程补语", ACCENT_GOLD),
            ("Head 3 (64维)", "代词指代消解", ACCENT_PURPLE),
            ("... Head 8 (64维)", "局部短语边界", ACCENT_GREEN),
        ]
        head_boxes = VGroup()
        head_arrows = VGroup()
        ys = [1.85, 0.85, -0.15, -1.15]
        for y, (hname, hrole, col) in zip(ys, head_specs):
            hb = make_card(3.45, 0.80, stroke_color=col, corner_radius=0.12).move_to([-2.45, y, 0])
            t1 = mono_text(hname, font_size=17, color=col).move_to(hb.get_left() + RIGHT * 1.05 + UP * 0.16)
            t2 = cn_text(hrole, font_size=16, color=TEXT_SECONDARY).move_to(hb.get_left() + RIGHT * 1.15 + DOWN * 0.18)
            arr = Arrow(
                in_bar.get_right(), hb.get_left(), buff=0.10,
                stroke_width=2.0, color=col, max_tip_length_to_length_ratio=0.18,
            )
            head_boxes.add(VGroup(hb, t1, t2))
            head_arrows.add(arr)

        cost_badge = make_badge("8 × 64 = 512  ⇒  总计算量与单头几乎一致", color=ACCENT_GREEN, font_size=16)
        cost_badge.move_to([-3.20, -2.22, 0])

        self.wait_until_line(2)
        self.play_synced(
            LaggedStart(*[Create(a) for a in head_arrows], lag_ratio=0.12),
            LaggedStart(*[FadeIn(hb, shift=RIGHT * 0.2) for hb in head_boxes], lag_ratio=0.12),
            run_time=1.3,
        )
        self.play_synced(FadeIn(cost_badge), run_time=0.6)

        # Right panel: First explain single-head averaging trap, then reveal real Paper Figure 3!
        self.wait_until_line(3)
        trap_card = make_card(5.90, 4.15, stroke_color=ACCENT_CORAL).move_to([3.15, 0.35, 0])
        trap_head = cn_text("为什么单头不够？—— 平均化稀释效应", font_size=21, color=ACCENT_CORAL, weight="BOLD")
        trap_head.move_to(trap_card.get_top() + DOWN * 0.42)

        trap_body = VGroup(
            cn_text("• 单头只有 1 组 Softmax 权重分布", font_size=18, color=TEXT_PRIMARY),
            cn_text("• 语法、指代、语义被迫混合加权平均", font_size=18, color=TEXT_SECONDARY),
            cn_text("• 多头通过独立投影 W_i^Q, W_i^K, W_i^V", font_size=18, color=ACCENT_GOLD),
            cn_text("  在不同子空间并行路由，互不干扰", font_size=18, color=ACCENT_GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([3.15, 0.48, 0])

        mh_eq = self.math_img(
            r"\mathrm{MultiHead}(Q,K,V) = \mathrm{Concat}(\mathrm{head}_1,\dots,\mathrm{head}_h) W^O",
            height=0.38, color=ACCENT_BLUE,
        ).move_to([3.15, -1.25, 0])
        if mh_eq.width > 5.35:
            mh_eq.scale(5.35 / mh_eq.width)

        self.play_synced(FadeIn(trap_card), FadeIn(trap_head), run_time=0.6)
        self.wait_until_line(4)
        self.play_synced(LaggedStart(*[FadeIn(l, shift=UP * 0.12) for l in trap_body[:2]], lag_ratio=0.25), run_time=1.0)
        self.wait_until_line(6)
        self.play_synced(LaggedStart(*[FadeIn(l, shift=UP * 0.12) for l in trap_body[2:]], lag_ratio=0.25), FadeIn(mh_eq), run_time=1.0)

        # Reveal original Figure 3 (long-distance dependency "making ... more difficult")!
        self.wait_until_line(7)
        fig3_path = self.assets_dir / "fig3_long_dep.png"
        fig3_frame = make_paper_frame(
            fig3_path,
            caption="原论文 Figure 3 (Layer 5)：多头协同捕获 making → more difficult 远距搭配",
            max_width=5.95,
            max_height=3.95,
            border_color=ACCENT_GOLD,
        ).move_to([3.15, 0.35, 0])

        self.play_synced(
            FadeOut(trap_card), FadeOut(trap_head), FadeOut(trap_body),
            FadeIn(fig3_frame, scale=0.95),
            mh_eq.animate.move_to([3.15, -2.18, 0]),
            run_time=1.1,
        )

        self.finish_sync()


# =============================================================================
# Scene 05: Sinusoidal Positional Encoding — Multi-base Clock & Rotation Matrix
# =============================================================================
class S05PositionalEncoding(SyncedScene):
    seg_id = "s05_positional_encoding"
    chapter_tag = "05 / 10"
    section_title = "位置编码的几何本质 · 多进制时钟与旋转伏笔"
    style_label = "3B1B 直觉篇"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        # Phase 1: Permutation invariance demo
        s1_box = make_card(4.6, 1.15, stroke_color=ACCENT_BLUE).move_to([-3.0, 1.35, 0])
        s1_txt = cn_text("“猫   追   老鼠”", font_size=28, color=TEXT_PRIMARY, weight="BOLD").move_to(s1_box)
        s2_box = make_card(4.6, 1.15, stroke_color=ACCENT_CORAL).move_to([3.0, 1.35, 0])
        s2_txt = cn_text("“老鼠   追   猫”", font_size=28, color=TEXT_PRIMARY, weight="BOLD").move_to(s2_box)

        eq_warn = cn_text("无位置编码 ⇒ 集合置换等变，注意力输出集合完全相同！", font_size=22, color=ACCENT_CORAL, weight="BOLD")
        eq_warn.move_to([0, 0.05, 0])

        self.play_synced(FadeIn(s1_box), FadeIn(s1_txt), FadeIn(s2_box), FadeIn(s2_txt), run_time=0.9)
        self.wait_until_line(1)
        self.play_synced(FadeIn(eq_warn, shift=UP * 0.15), run_time=0.7)

        # Phase 2: Multi-frequency sinusoid waves + formula
        self.wait_until_line(2)
        self.play_synced(FadeOut(s1_box, s1_txt, s2_box, s2_txt, eq_warn), run_time=0.6)

        pe_eq = self.math_img(
            r"\mathrm{PE}_{(pos, 2i)} = \sin\!\left(\frac{pos}{10000^{2i/d}}\right),\quad "
            r"\mathrm{PE}_{(pos, 2i+1)} = \cos\!\left(\frac{pos}{10000^{2i/d}}\right)",
            height=0.72, color=TEXT_PRIMARY,
        ).move_to([0, 2.30, 0])
        self.play_synced(FadeIn(pe_eq), run_time=0.8)

        # 3 stacked frequency waves on left
        wave_panel = make_card(6.35, 3.85, stroke_color=ACCENT_BLUE).move_to([-3.05, -0.35, 0])
        wp_title = cn_text("多频率几何级数波形（连续多进制时钟）", font_size=19, color=ACCENT_BLUE, weight="BOLD")
        wp_title.move_to(wave_panel.get_top() + DOWN * 0.34)

        freqs = [
            (2.2, ACCENT_BLUE, "低维高频 (秒针 · 区分相邻词)", 0.25),
            (0.65, ACCENT_GOLD, "中维中频 (分针 · 短语跨度)", -0.72),
            (0.18, ACCENT_PURPLE, "高维低频 (时针 · 全局位置)", -1.68),
        ]
        wave_grp = VGroup()
        for w, col, lbl_str, cy in freqs:
            ax = Axes(
                x_range=[0, 12, 3], y_range=[-1.2, 1.2, 1],
                x_length=5.55, y_length=0.52,
                tips=False,
                axis_config={"stroke_width": 1.0, "color": PANEL_BORDER},
            ).move_to([-3.05, cy, 0])
            curve = ax.plot(lambda x, freq=w: np.sin(freq * x), color=col, stroke_width=2.6)
            lbl = cn_text(lbl_str, font_size=15, color=col).next_to(ax, UP, buff=0.05).align_to(ax, LEFT)
            wave_grp.add(ax, curve, lbl)

        self.wait_until_line(3)
        self.play_synced(FadeIn(wave_panel), FadeIn(wp_title), Create(wave_grp), run_time=1.5)

        # Sweeping vertical position cursor across all 3 waves
        pos_tracker = ValueTracker(1.5)
        cursor_line = always_redraw(
            lambda: DashedLine(
                [-5.82 + (pos_tracker.get_value() / 12.0) * 5.55, 0.72, 0],
                [-5.82 + (pos_tracker.get_value() / 12.0) * 5.55, -2.02, 0],
                color=ACCENT_GOLD, stroke_width=2.2,
            )
        )
        self.wait_until_line(4)
        self.add(cursor_line)
        self.play_synced(pos_tracker.animate.set_value(9.5), run_time=2.2, rate_func=smooth)

        # Right panel: 2D Unit Circle Rotation Matrix -> RoPE bridge!
        rot_panel = make_card(5.85, 3.85, stroke_color=ACCENT_GOLD).move_to([3.30, -0.35, 0])
        rp_title = cn_text("核心直觉：相对偏移 = 二维正交旋转", font_size=19, color=ACCENT_GOLD, weight="BOLD")
        rp_title.move_to(rot_panel.get_top() + DOWN * 0.34)

        self.wait_until_line(5)
        self.play_synced(FadeIn(rot_panel), FadeIn(rp_title), run_time=0.7)

        # Unit circle diagram
        cc = np.array([1.56, -0.18, 0.0])
        circ = Circle(radius=0.78, stroke_color=PANEL_BORDER, stroke_width=2.0).move_to(cc)
        ang0 = 0.42
        ang_k = 1.15
        v0 = Arrow(cc, cc + 0.78 * np.array([math.cos(ang0), math.sin(ang0), 0]), buff=0, color=ACCENT_BLUE, stroke_width=3.0)
        v1 = Arrow(cc, cc + 0.78 * np.array([math.cos(ang0 + ang_k), math.sin(ang0 + ang_k), 0]), buff=0, color=ACCENT_GOLD, stroke_width=3.0)
        arc_k = Arc(radius=0.38, start_angle=ang0, angle=ang_k, color=ACCENT_GREEN, stroke_width=2.4).move_arc_center_to(cc)
        t_v0 = mono_text("PE(pos)", font_size=13, color=ACCENT_BLUE).next_to(v0.get_end(), RIGHT, buff=0.05)
        t_v1 = mono_text("PE(pos+k)", font_size=13, color=ACCENT_GOLD).next_to(v1.get_end(), UP, buff=0.05)
        t_dk = mono_text("+ωk", font_size=14, color=ACCENT_GREEN).move_to(cc + [0.15, 0.46, 0])

        # Native 2x2 orthogonal rotation matrix equation (crisp vector rendering)
        lhs_m = mono_text("PE(pos+k) =", font_size=15, color=ACCENT_GOLD)
        m11 = mono_text("cos ωk", font_size=14, color=ACCENT_GREEN)
        m12 = mono_text("sin ωk", font_size=14, color=ACCENT_GREEN)
        m21 = mono_text("-sin ωk", font_size=14, color=ACCENT_GREEN)
        m22 = mono_text("cos ωk", font_size=14, color=ACCENT_GREEN)
        row1 = VGroup(m11, m12).arrange(RIGHT, buff=0.20)
        row2 = VGroup(m21, m22).arrange(RIGHT, buff=0.14)
        mat_rows = VGroup(row1, row2).arrange(DOWN, buff=0.16)
        lb = Text("[", font="DejaVu Sans", font_size=50, color=TEXT_PRIMARY).next_to(mat_rows, LEFT, buff=0.05)
        rb = Text("]", font="DejaVu Sans", font_size=50, color=TEXT_PRIMARY).next_to(mat_rows, RIGHT, buff=0.05)
        mat_box = VGroup(lb, mat_rows, rb)
        rhs_m = mono_text("PE(pos)", font_size=15, color=ACCENT_BLUE)
        rot_mat = VGroup(lhs_m, mat_box, rhs_m).arrange(RIGHT, buff=0.10).move_to([4.35, -0.18, 0])
        if rot_mat.width > 3.15:
            rot_mat.scale(3.15 / rot_mat.width)

        self.wait_until_line(6)
        self.play_synced(Create(circ), GrowArrow(v0), FadeIn(t_v0), run_time=0.8)
        self.play_synced(Create(arc_k), GrowArrow(v1), FadeIn(t_v1), FadeIn(t_dk), FadeIn(rot_mat), run_time=1.1)

        self.wait_until_line(7)
        key_note = make_badge("旋转矩阵仅依赖相对距离 k，与 pos 无关", color=ACCENT_GREEN, font_size=16)
        key_note.move_to([3.30, -1.35, 0])
        self.play_synced(FadeIn(key_note), run_time=0.6)

        self.wait_until_line(8)
        rope_badge = make_badge("几何伏笔 ⇒ 直接演化为现代标配 RoPE！", color=ACCENT_GOLD, font_size=17)
        rope_badge.move_to([3.30, -1.92, 0])
        self.play_synced(FadeIn(rope_badge, scale=1.05), Indicate(rope_badge, color=ACCENT_GOLD), run_time=0.9)

        self.finish_sync()


# =============================================================================
# Scene 06: Cloud Seminar — Original Figure 1 Architecture Walkthrough
# =============================================================================
class S06ArchitectureWalkthrough(SyncedScene):
    seg_id = "s06_architecture_walkthrough"
    chapter_tag = "06 / 10"
    section_title = "云组会精读 · 原文 Figure 1 全局架构拆解"
    style_label = "云组会精读篇"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Left side: Original Figure 1 cropped at 300 DPI
        fig1_path = self.assets_dir / "fig1_architecture.png"
        fig1_frame = make_paper_frame(
            fig1_path,
            caption="原论文 Figure 1: The Transformer Model Architecture",
            max_width=4.85,
            max_height=4.75,
            border_color=ACCENT_GOLD,
        ).move_to([-3.65, 0.12, 0])
        img = fig1_frame[1]  # actual ImageMobject for relative spotlight coordinates

        self.play_synced(FadeIn(fig1_frame, shift=RIGHT * 0.2), run_time=0.9)

        # Helper to place spotlight box using normalized fractions (fx, fy, fw, fh) of Figure 1 image
        def fig_spot(fx: float, fy: float, fw: float, fh: float, color: str) -> RoundedRectangle:
            cx = img.get_left()[0] + fx * img.width
            cy = img.get_top()[1] - fy * img.height
            return RoundedRectangle(
                corner_radius=0.08,
                width=fw * img.width,
                height=fh * img.height,
                stroke_color=color,
                stroke_width=3.2,
                fill_color=color,
                fill_opacity=0.12,
            ).move_to([cx, cy, 0])

        # Right side seminar card container
        right_card = make_card(6.55, 4.95, stroke_color=PANEL_BORDER).move_to([2.95, 0.18, 0])
        self.play_synced(FadeIn(right_card), run_time=0.4)

        def show_note(title_str: str, color: str, bullets: list[str], extra_mob=None):
            t = cn_text(title_str, font_size=23, color=color, weight="BOLD", max_width=6.0)
            t.move_to([2.95, 2.22, 0])
            grp = VGroup(t)
            y_cur = 1.52
            for b in bullets:
                bm = cn_text(b, font_size=19, color=TEXT_PRIMARY, max_width=5.95)
                bm.move_to([2.95, y_cur, 0]).align_to([0.05, 0, 0], LEFT)
                grp.add(bm)
                y_cur -= 0.56
            if extra_mob is not None:
                extra_mob.move_to([2.95, -1.10, 0])
                return Group(grp, extra_mob)
            return grp

        # Step 1: Encoder Stack + FFN knowledge memory
        self.wait_until_line(1)
        spot1 = fig_spot(0.32, 0.54, 0.34, 0.36, ACCENT_BLUE)
        ffn_eq = self.math_img(r"\mathrm{FFN}(x) = \max(0, xW_1 + b_1)W_2 + b_2\quad (512 \to 2048 \to 512)", height=0.44, color=ACCENT_BLUE)
        note1 = show_note(
            "① Encoder × 6 · 双向理解 + FFN 键值记忆",
            ACCENT_BLUE,
            [
                "• 双向 Self-Attention：每个位置可看全局上下文",
                "• Position-wise FFN：先 4× 升维至 2048 再压回 512",
                "• 机理洞见：Attention 路由信息，FFN 储存事实知识",
            ],
            extra_mob=ffn_eq,
        )
        self.play_synced(Create(spot1), FadeIn(note1), run_time=0.9)

        # Step 2: Decoder Masked Self-Attention + animated 4x4 Causal Mask
        self.wait_until_line(3)
        spot2 = fig_spot(0.66, 0.63, 0.32, 0.16, ACCENT_CORAL)

        # Build crisp 4x4 Causal Mask Matrix
        mask_grid = VGroup()
        cell_sz = 0.44
        for r in range(4):
            for c in range(4):
                illegal = c > r
                sq = Square(
                    side_length=cell_sz,
                    fill_color=ACCENT_CORAL if illegal else ACCENT_GREEN,
                    fill_opacity=0.25 if illegal else 0.22,
                    stroke_color=ACCENT_CORAL if illegal else ACCENT_GREEN,
                    stroke_width=1.4,
                ).move_to([c * cell_sz, -r * cell_sz, 0])
                val = mono_text("-∞" if illegal else "✓", font_size=15, color=ACCENT_CORAL if illegal else ACCENT_GREEN).move_to(sq)
                mask_grid.add(VGroup(sq, val))
        mask_cap = cn_text("Causal Mask（上三角置 -∞，Softmax 权重 = 0）", font_size=16, color=ACCENT_CORAL)
        mask_full = VGroup(mask_grid, mask_cap).arrange(DOWN, buff=0.14)

        note2 = show_note(
            "② Decoder 底层 · Masked Self-Attention",
            ACCENT_CORAL,
            [
                "• 训练时整句并行输入，必须防止位置 i 偷看未来词元",
                "• 在 Softmax 前给未来连接加上 -∞，严格维持自回归因果性",
            ],
            extra_mob=mask_full,
        )
        self.play_synced(FadeOut(note1), ReplacementTransform(spot1, spot2), FadeIn(note2), run_time=1.0)

        # Step 3: Cross-Attention
        self.wait_until_line(5)
        spot3 = fig_spot(0.66, 0.45, 0.32, 0.14, ACCENT_GOLD)
        ca_badge = make_badge("Q ← Decoder 隐状态   |   K, V ← Encoder 顶层输出", color=ACCENT_GOLD, font_size=17)
        note3 = show_note(
            "③ Decoder 中层 · Cross-Attention 跨序列对齐",
            ACCENT_GOLD,
            [
                "• 传统 Seq2Seq 软对齐机制在多头空间里的优雅推广",
                "• 解码器每一步主动向编码器全文发起语义检索",
                "• 也是后来多模态视觉-语言模型跨模态融合的核心范式",
            ],
            extra_mob=ca_badge,
        )
        self.play_synced(FadeOut(note2), ReplacementTransform(spot2, spot3), FadeIn(note3), run_time=0.9)

        # Step 4: Two overlooked engineering gems (Post-LN + Weight Tying & sqrt(d_model))
        self.wait_until_line(6)
        spot4 = fig_spot(0.50, 0.84, 0.68, 0.16, ACCENT_GREEN)
        gem_eq = self.math_img(
            r"\mathrm{Post\text{-}LN}:\ \mathrm{LN}(x + \mathrm{Sub}(x))\quad |\quad E_{\mathrm{in}} = E_{\mathrm{out}} = W_{\mathrm{lm}} \times \sqrt{d_{\mathrm{model}}}",
            height=0.40, color=ACCENT_GREEN,
        )
        if gem_eq.width > 6.0:
            gem_eq.scale(6.0 / gem_eq.width)
        note4 = show_note(
            "④ 极易忽略的两个原版工程细节",
            ACCENT_GREEN,
            [
                "• Post-LN 残差结构：先相加再做 LayerNorm（埋下深网训练隐患）",
                "• 3.4 节三方权重共享：输入嵌入、输出嵌入与分类头共享矩阵",
                "• 嵌入向量乘以 √d_model，避免词向量幅值被位置编码淹没",
            ],
            extra_mob=gem_eq,
        )
        self.play_synced(FadeOut(note3), ReplacementTransform(spot3, spot4), FadeIn(note4), run_time=1.0)

        self.finish_sync()


# =============================================================================
# Scene 07: Cloud Seminar — Table 1 Complexity Reversal (n < d vs n >> d)
# =============================================================================
class S07ComplexityTradeoff(SyncedScene):
    seg_id = "s07_complexity_tradeoff"
    chapter_tag = "07 / 10"
    section_title = "云组会精读 · Table 1 的复杂度反转之谜"
    style_label = "云组会精读篇"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Top: Original cropped Table 1
        t1_path = self.assets_dir / "table1_complexity.png"
        t1_frame = make_paper_frame(
            t1_path,
            caption="",
            max_width=10.8,
            max_height=1.95,
            border_color=ACCENT_GOLD,
        ).move_to([0, 1.98, 0])

        self.play_synced(FadeIn(t1_frame, shift=DOWN * 0.15), run_time=0.8)

        # Highlight Self-Attention O(1), O(1)
        self.wait_until_line(1)
        t1_img = t1_frame[1]
        sa_hl = RoundedRectangle(
            corner_radius=0.06, width=t1_img.width * 0.94, height=t1_img.height * 0.17,
            stroke_color=ACCENT_GREEN, stroke_width=2.6, fill_color=ACCENT_GREEN, fill_opacity=0.14,
        ).move_to([t1_img.get_center()[0], t1_img.get_top()[1] - t1_img.height * 0.44, 0])
        self.play_synced(Create(sa_hl), run_time=0.7)

        # Bottom: Animated Crossover Plot O(n^2 d) vs O(n d^2)
        self.wait_until_line(2)
        plot_card = make_card(12.2, 3.25, stroke_color=PANEL_BORDER).move_to([0, -0.78, 0])
        ax = Axes(
            x_range=[0, 1600, 512],
            y_range=[0, 10, 2],
            x_length=6.6,
            y_length=2.25,
            tips=True,
            axis_config={"color": TEXT_MUTED, "stroke_width": 1.8},
        ).move_to([-2.15, -0.82, 0])

        x_lbl = cn_text("序列长度 n", font_size=16, color=TEXT_SECONDARY).next_to(ax.x_axis, RIGHT, buff=0.12)
        y_lbl = cn_text("每层计算量", font_size=16, color=TEXT_SECONDARY).next_to(ax.y_axis, UP, buff=0.08)

        # Normalized so at d=512: RNN(512)=1.8, SA(512)=1.8; at n=1536: RNN=5.4, SA=16.2 (capped cleanly)
        d_val = 512.0
        rnn_curve = ax.plot(lambda n: 1.8 * (n / d_val), x_range=[0, 1550], color=ACCENT_ORANGE, stroke_width=3.0)
        sa_curve = ax.plot(lambda n: 1.8 * (n / d_val) ** 2, x_range=[0, 1200], color=ACCENT_BLUE, stroke_width=3.2)

        rnn_tag = mono_text("RNN: O(n·d²)", font_size=16, color=ACCENT_ORANGE).move_to([0.55, -0.68, 0])
        sa_tag = mono_text("Self-Attn: O(n²·d)", font_size=16, color=ACCENT_BLUE).move_to([-0.55, 0.20, 0])

        cross_pt = ax.c2p(512, 1.8)
        cross_dot = Dot(cross_pt, radius=0.09, color=ACCENT_GOLD)
        cross_v = DashedLine(ax.c2p(512, 0), ax.c2p(512, 9.5), color=ACCENT_GOLD, stroke_width=1.8)
        cross_lbl = mono_text("n = d (512)", font_size=15, color=ACCENT_GOLD).next_to(ax.c2p(512, 0), DOWN, buff=0.10)

        self.play_synced(FadeIn(plot_card), Create(ax), FadeIn(x_lbl), FadeIn(y_lbl), run_time=0.8)
        self.play_synced(Create(rnn_curve), Create(sa_curve), FadeIn(rnn_tag), FadeIn(sa_tag), run_time=1.2)
        self.wait_until_line(3)
        self.play_synced(Create(cross_v), FadeIn(cross_dot), FadeIn(cross_lbl), run_time=0.7)

        # Sweet zone (n < d) on left of crossing
        self.wait_until_line(4)
        sweet_poly = Polygon(
            ax.c2p(0, 0), ax.c2p(512, 0), ax.c2p(512, 9.5), ax.c2p(0, 9.5),
            fill_color=ACCENT_GREEN, fill_opacity=0.14, stroke_width=0,
        )
        sweet_card = make_card(4.15, 1.15, stroke_color=ACCENT_GREEN, corner_radius=0.12).move_to([3.75, -0.15, 0])
        sweet_txt = cn_text(
            "2017 甜蜜区 (n ≪ d)\n翻译句长 ~50 < 512\n算力更低 + 全并行 + O(1)路径",
            font_size=16, color=ACCENT_GREEN, max_width=3.85,
        ).move_to(sweet_card)
        self.play_synced(FadeIn(sweet_poly), FadeIn(sweet_card), FadeIn(sweet_txt), run_time=0.9)

        # Red zone (n >> d) on right of crossing + highlight Restricted Self-Attention in Table 1!
        self.wait_until_line(6)
        red_poly = Polygon(
            ax.c2p(512, 0), ax.c2p(1550, 0), ax.c2p(1550, 9.5), ax.c2p(512, 9.5),
            fill_color=ACCENT_CORAL, fill_opacity=0.13, stroke_width=0,
        )
        red_card = make_card(4.15, 1.25, stroke_color=ACCENT_CORAL, corner_radius=0.12).move_to([3.75, -1.52, 0])
        red_txt = cn_text(
            "现代长上下文红区 (n ≫ d)\n128K–1M tokens 触发 O(n²) 爆炸\n⇒ FlashAttn / 稀疏 / 线性注意力",
            font_size=16, color=ACCENT_CORAL, max_width=3.85,
        ).move_to(red_card)

        # Move Table 1 highlight to Restricted Self-Attention row
        rest_hl = RoundedRectangle(
            corner_radius=0.06, width=t1_img.width * 0.94, height=t1_img.height * 0.17,
            stroke_color=ACCENT_GOLD, stroke_width=2.6, fill_color=ACCENT_GOLD, fill_opacity=0.16,
        ).move_to([t1_img.get_center()[0], t1_img.get_top()[1] - t1_img.height * 0.87, 0])

        self.play_synced(
            FadeIn(red_poly), FadeIn(red_card), FadeIn(red_txt),
            ReplacementTransform(sa_hl, rest_hl),
            run_time=1.1,
        )

        self.finish_sync()


# =============================================================================
# Scene 08: Cloud Seminar — Table 2 SOTA Dominance & Table 3 Ablation Secrets
# =============================================================================
class S08ExperimentsAblations(SyncedScene):
    seg_id = "s08_experiments_ablations"
    chapter_tag = "08 / 10"
    section_title = "云组会精读 · Table 2 碾压与 Table 3 消融密码"
    style_label = "云组会精读篇"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Phase 1: Table 2
        t2_path = self.assets_dir / "table2_bleu.png"
        t2_frame = make_paper_frame(
            t2_path,
            caption="原论文 Table 2: WMT 2014 英德 & 英法翻译 BLEU 与训练算力对比",
            max_width=7.35,
            max_height=4.05,
            border_color=ACCENT_BLUE,
        ).move_to([-2.45, 0.25, 0])

        self.play_synced(FadeIn(t2_frame), run_time=0.8)

        # Callout stat cards on right
        s_cards = VGroup()
        stat_specs = [
            ("28.4 BLEU (EN-DE)", "超越最强旧集成 +2.0 BLEU\n8×P100 仅训 3.5 天", ACCENT_GOLD),
            ("41.8 BLEU (EN-FR)", "单模型刷新历史纪录\n训练算力不足对手 1/4", ACCENT_GREEN),
            ("Base 65M · 12 小时", "3.3×10¹⁸ FLOPs 轻量成本\n单模型吊打所有旧集成", ACCENT_BLUE),
        ]
        for head, body, col in stat_specs:
            c = make_card(4.35, 1.30, stroke_color=col, corner_radius=0.14)
            h_m = cn_text(head, font_size=21, color=col, weight="BOLD").move_to(c.get_top() + DOWN * 0.34)
            b_m = cn_text(body, font_size=16, color=TEXT_SECONDARY).move_to(c.get_center() + DOWN * 0.22)
            s_cards.add(VGroup(c, h_m, b_m))
        s_cards.arrange(DOWN, buff=0.26).move_to([3.95, 0.28, 0])

        t2_img = t2_frame[1]
        t2_hl = RoundedRectangle(
            corner_radius=0.06, width=t2_img.width * 0.94, height=t2_img.height * 0.19,
            stroke_color=ACCENT_GOLD, stroke_width=2.8, fill_color=ACCENT_GOLD, fill_opacity=0.15,
        ).move_to([t2_img.get_center()[0], t2_img.get_top()[1] - t2_img.height * 0.85, 0])

        self.wait_until_line(1)
        self.play_synced(Create(t2_hl), FadeIn(s_cards[0], shift=LEFT * 0.2), FadeIn(s_cards[1], shift=LEFT * 0.2), run_time=1.0)
        self.wait_until_line(2)
        self.play_synced(FadeIn(s_cards[2], shift=LEFT * 0.2), run_time=0.7)

        # Phase 2: Transition to Table 3 Ablation Study!
        self.wait_until_line(3)
        t3_path = self.assets_dir / "table3_ablation.png"
        t3_frame = make_paper_frame(
            t3_path,
            caption="原论文 Table 3: Transformer 架构核心消融实验 (WMT14 EN-DE dev)",
            max_width=7.35,
            max_height=4.55,
            border_color=ACCENT_GOLD,
        ).move_to([-2.45, 0.18, 0])
        t3_img = t3_frame[1]

        self.play_synced(
            FadeOut(t2_frame, t2_hl, s_cards),
            FadeIn(t3_frame, shift=UP * 0.2),
            run_time=1.0,
        )

        def t3_row_spot(y_frac: float, h_frac: float, col: str) -> RoundedRectangle:
            return RoundedRectangle(
                corner_radius=0.06,
                width=t3_img.width * 0.94,
                height=t3_img.height * h_frac,
                stroke_color=col,
                stroke_width=2.8,
                fill_color=col,
                fill_opacity=0.15,
            ).move_to([t3_img.get_center()[0], t3_img.get_top()[1] - t3_img.height * y_frac, 0])

        # Insight 1: Row (A) & (B)
        self.wait_until_line(4)
        ab_spot = t3_row_spot(0.292, 0.270, ACCENT_BLUE)
        c1 = make_card(4.35, 1.55, stroke_color=ACCENT_BLUE, corner_radius=0.14).move_to([3.95, 1.72, 0])
        c1_t = VGroup(
            cn_text("① (A)(B) 头数倒 U 曲线与 d_k 下限", font_size=18, color=ACCENT_BLUE, weight="BOLD"),
            cn_text("• h=1 暴跌 -0.9 BLEU (24.9)", font_size=16, color=TEXT_PRIMARY),
            cn_text("• h=32 (d_k=16) 反跌至 25.4", font_size=16, color=ACCENT_CORAL),
            cn_text("⇒ 单头几何维度不可过度压榨", font_size=16, color=ACCENT_GOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.10).move_to(c1)
        self.play_synced(Create(ab_spot), FadeIn(c1, c1_t, shift=LEFT * 0.2), run_time=0.9)

        # Insight 2: Row (D) Label Smoothing paradox
        self.wait_until_line(6)
        d_spot = t3_row_spot(0.778, 0.165, ACCENT_CORAL)
        c2 = make_card(4.35, 1.65, stroke_color=ACCENT_CORAL, corner_radius=0.14).move_to([3.95, -0.05, 0])
        c2_t = VGroup(
            cn_text("② (D) Label Smoothing 反直觉现象", font_size=18, color=ACCENT_CORAL, weight="BOLD"),
            cn_text("• ε_ls=0.1 让 PPL 变差: 4.67 → 4.92", font_size=16, color=TEXT_PRIMARY),
            cn_text("• 但 BLEU 反而上涨: 25.3 → 25.8!", font_size=16, color=ACCENT_GREEN),
            cn_text("⇒ 抑制过度自信，提升生成泛化", font_size=16, color=ACCENT_GOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.10).move_to(c2)
        self.play_synced(ReplacementTransform(ab_spot, d_spot), FadeIn(c2, c2_t, shift=LEFT * 0.2), run_time=0.9)

        # Insight 3: Row (E) Positional encoding parity
        self.wait_until_line(8)
        e_spot = t3_row_spot(0.892, 0.055, ACCENT_GREEN)
        c3 = make_card(4.35, 1.12, stroke_color=ACCENT_GREEN, corner_radius=0.14).move_to([3.95, -1.62, 0])
        c3_t = VGroup(
            cn_text("③ (E) 可学习 PE vs 正弦 PE", font_size=18, color=ACCENT_GREEN, weight="BOLD"),
            cn_text("25.7 vs 25.8 几乎打平，正弦胜在外推假设", font_size=15, color=TEXT_SECONDARY, max_width=4.0),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.10).move_to(c3)
        self.play_synced(ReplacementTransform(d_spot, e_spot), FadeIn(c3, c3_t, shift=LEFT * 0.2), run_time=0.9)

        self.finish_sync()


# =============================================================================
# Scene 09: Critical Review — 4 Designs Modern LLMs Overturned
# =============================================================================
class S09CriticalReview(SyncedScene):
    seg_id = "s09_critical_review"
    chapter_tag = "09 / 10"
    section_title = "批判性复盘 · 现代大模型改掉了原版哪四个设计？"
    style_label = "云组会精读篇"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Column header bar
        h_old = cn_text("2017 原版 Transformer", font_size=20, color=ACCENT_CORAL, weight="BOLD").move_to([-4.35, 2.52, 0])
        h_new = cn_text("现代 LLM 主流方案", font_size=20, color=ACCENT_GREEN, weight="BOLD").move_to([-0.25, 2.52, 0])
        h_why = cn_text("解决的核心规模化痛点", font_size=20, color=ACCENT_GOLD, weight="BOLD").move_to([4.15, 2.52, 0])
        h_line = Line([-6.25, 2.22, 0], [6.25, 2.22, 0], stroke_width=1.6, color=PANEL_BORDER)

        self.play_synced(FadeIn(h_old, h_new, h_why), Create(h_line), run_time=0.8)

        rows_data = [
            (
                "Post-LN\nLN(x + Sub(x))",
                "Pre-LN + RMSNorm\nx + Sub(RMS(x))",
                "消除深层残差梯度爆炸\n摆脱脆弱的 4000 步 Warmup",
                ACCENT_BLUE,
                2,
            ),
            (
                "加法正弦位置编码\nx + PE(pos)",
                "RoPE 旋转位置编码\n乘性注入每层 Q / K",
                "避免位置与语义纠缠退化\n内积天然依赖相对距离 (m-n)",
                ACCENT_GOLD,
                4,
            ),
            (
                "标准 ReLU FFN\n2 层线性变换",
                "SwiGLU 门控 FFN\n3 矩阵门控激活",
                "同参数量下显著提升\n事实知识密度与收敛效率",
                ACCENT_PURPLE,
                6,
            ),
            (
                "标准多头 MHA\n全量 KV Cache",
                "GQA / MLA +\nFlashAttention",
                "打破推理 KV 显存带宽墙\n与 GPU HBM IO 瓶颈",
                ACCENT_GREEN,
                7,
            ),
        ]

        ys = [1.55, 0.35, -0.85, -2.05]
        for y, (old_s, new_s, why_s, col, trigger_line) in zip(ys, rows_data):
            self.wait_until_line(trigger_line)
            row_bg = make_card(12.55, 1.02, fill_color=PANEL_BG, stroke_color=col, stroke_width=1.6, corner_radius=0.14)
            row_bg.move_to([0, y, 0])

            old_t = cn_text(old_s, font_size=17, color=TEXT_SECONDARY, max_width=3.3).move_to([-4.35, y, 0])
            arr = Arrow([-2.45, y, 0], [-1.85, y, 0], buff=0, color=col, stroke_width=3.0, max_tip_length_to_length_ratio=0.35)
            new_t = cn_text(new_s, font_size=18, color=col, weight="BOLD", max_width=3.3).move_to([-0.25, y, 0])
            sep = Line([1.68, y - 0.35, 0], [1.68, y + 0.35, 0], stroke_width=1.4, color=PANEL_BORDER)
            why_t = cn_text(why_s, font_size=16, color=TEXT_PRIMARY, max_width=4.35).move_to([4.15, y, 0])

            self.play_synced(
                FadeIn(row_bg, shift=UP * 0.12),
                FadeIn(old_t), GrowArrow(arr), FadeIn(new_t), Create(sep), FadeIn(why_t),
                run_time=0.95,
            )

        self.finish_sync()


# =============================================================================
# Scene 10: Branching into BERT / GPT / T5 & Roadmap Preview
# =============================================================================
class S10BranchingNext(SyncedScene):
    seg_id = "s10_branching_next"
    chapter_tag = "10 / 10"
    section_title = "架构分岔路口 · 通往 GPT、BERT 与后续脉络"
    style_label = "云组会精读篇"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Root Transformer Node
        root_card = make_card(5.8, 0.92, stroke_color=ACCENT_GOLD, stroke_width=2.5).move_to([0, 2.25, 0])
        root_txt = cn_text("Transformer (2017) · 完整 Encoder-Decoder 原点", font_size=21, color=ACCENT_GOLD, weight="BOLD")
        root_txt.move_to(root_card)
        self.play_synced(FadeIn(root_card, root_txt, scale=0.95), run_time=0.8)

        # Three Branch Cards
        branches = [
            (
                "Encoder-Only",
                "双向 Self-Attention · MLM",
                "BERT / RoBERTa",
                "理解与判别任务巅峰\n→ 经典主线 Day 005",
                ACCENT_PURPLE,
                -4.25,
                1,
            ),
            (
                "Decoder-Only ★",
                "因果掩码自回归 · Next Token",
                "GPT-1/2/3 → 现代统一 LLM",
                "统领生成、推理与 Agent 基座\n→ 经典主线 Day 003",
                ACCENT_GOLD,
                0.0,
                2,
            ),
            (
                "Encoder-Decoder",
                "条件编码 + 跨注意力解码",
                "T5 / BART",
                "经典 Seq2Seq 翻译与摘要\n双塔条件生成延续",
                ACCENT_BLUE,
                4.25,
                3,
            ),
        ]

        for title_s, mech_s, fam_s, desc_s, col, x_pos, trig_line in branches:
            self.wait_until_line(trig_line)
            is_center = x_pos == 0.0
            card = make_card(
                3.85 if not is_center else 4.10,
                2.75 if not is_center else 2.95,
                stroke_color=col,
                stroke_width=3.0 if is_center else 1.8,
            ).move_to([x_pos, 0.05, 0])

            arr = Arrow(
                root_card.get_bottom() + RIGHT * (x_pos * 0.25),
                card.get_top(),
                buff=0.08,
                color=col,
                stroke_width=3.2 if is_center else 2.2,
                max_tip_length_to_length_ratio=0.18,
            )

            t1 = mono_text(title_s, font_size=22 if is_center else 20, color=col).move_to(card.get_top() + DOWN * 0.42)
            t2 = cn_text(mech_s, font_size=16, color=TEXT_MUTED, max_width=3.6).next_to(t1, DOWN, buff=0.18)
            t3 = cn_text(fam_s, font_size=19, color=TEXT_PRIMARY, weight="BOLD", max_width=3.6).next_to(t2, DOWN, buff=0.22)
            t4 = cn_text(desc_s, font_size=16, color=TEXT_SECONDARY, max_width=3.6).next_to(t3, DOWN, buff=0.22)

            self.play_synced(GrowArrow(arr), FadeIn(card, t1, t2, t3, t4, shift=UP * 0.18), run_time=0.95)

        # Closing Legacy + Next Episode Banner
        self.wait_until_line(4)
        legacy = make_badge(
            "伟大遗产：极简矩阵乘法 + 动态路由 = 可无限规模化的通用智能骨架",
            color=ACCENT_GREEN,
            font_size=18,
        ).move_to([0, -1.85, 0])
        self.play_synced(FadeIn(legacy, shift=UP * 0.15), run_time=0.8)

        self.wait_until_line(6)
        next_bar = cn_text(
            "下期预告 · Day 002 (明早 08:00)：前沿爆点预印本   |   Day 003：GPT / Decoder-only 起源",
            font_size=18, color=ACCENT_GOLD, weight="BOLD",
        ).move_to([0, -2.35, 0])
        self.play_synced(FadeIn(next_bar), run_time=0.8)

        self.finish_sync()
