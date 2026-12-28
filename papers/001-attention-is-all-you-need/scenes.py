#!/usr/bin/env python3
"""
Attention Is All You Need (Vaswani et al., NeurIPS 2017)
Public-shareable 10-scene explainer video with genuine LaTeX formulas and zero-overlap spatial layout.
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
    ReplacementTransform,
    Indicate,
    LaggedStart,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    PI,
    smooth,
)

from manim_theme import (
    SyncedScene,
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
    category_label = "核心直觉 · 架构原点"
    style_color = ACCENT_BLUE

    def construct(self):
        top_line = Line([-6.5, 3.45, 0], [6.5, 3.45, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge("NeurIPS 2017 · 架构奠基经典", color=ACCENT_GOLD, font_size=18)
        venue_badge.move_to([0, 2.82, 0])

        main_title = Text(
            "Attention Is All You Need",
            font="Noto Sans CJK SC",
            font_size=52,
            weight="BOLD",
            color=TEXT_PRIMARY,
        ).move_to([0, 1.92, 0])

        sub_meta = cn_text(
            "Vaswani et al.  ·  Google Brain & Google Research  ·  arXiv:1706.03762",
            font_size=20,
            color=ACCENT_BLUE,
        ).next_to(main_title, DOWN, buff=0.20)

        self.play_synced(FadeIn(top_line), FadeIn(venue_badge, shift=DOWN * 0.15), run_time=0.6)
        self.play_synced(Write(main_title), FadeIn(sub_meta, shift=UP * 0.12), run_time=1.2)

        # Historical evolution timeline
        self.wait_until_line(1, offset=0.2)
        nodes_data = [
            ("2014", "Seq2Seq\nRNN / LSTM", TEXT_MUTED),
            ("2015", "Bahdanau\nAttention 辅助外挂", ACCENT_BLUE),
            ("2017", "Transformer\n全注意力唯一骨架", ACCENT_GOLD),
            ("2018+", "BERT / GPT\n现代通用大模型", ACCENT_GREEN),
        ]
        timeline_line = Line([-5.2, 0.25, 0], [5.2, 0.25, 0], stroke_width=2.4, color=PANEL_BORDER)
        tl_nodes = Group()
        xs = [-4.6, -1.55, 1.55, 4.6]
        for x, (yr, desc, col) in zip(xs, nodes_data):
            dot = Dot([x, 0.25, 0], radius=0.11 if yr != "2017" else 0.15, color=col)
            yr_t = mono_text(yr, font_size=18, color=col).next_to(dot, UP, buff=0.16)
            desc_t = cn_text(desc, font_size=17, color=TEXT_PRIMARY if yr == "2017" else TEXT_SECONDARY)
            desc_t.next_to(dot, DOWN, buff=0.18)
            if yr == "2017":
                glow = Circle(radius=0.25, stroke_color=ACCENT_GOLD, stroke_width=2.2).move_to(dot)
                tl_nodes.add(Group(glow, dot, yr_t, desc_t))
            else:
                tl_nodes.add(Group(dot, yr_t, desc_t))

        self.play_synced(
            Create(timeline_line),
            LaggedStart(*[FadeIn(n, shift=UP * 0.12) for n in tl_nodes], lag_ratio=0.16),
            run_time=1.6,
        )

        # Compact top section & reveal three core questions cleanly
        self.wait_until_line(2, offset=0.2)
        title_grp = Group(venue_badge, main_title, sub_meta)
        tl_grp = Group(timeline_line, tl_nodes)
        self.play_synced(
            title_grp.animate.scale(0.68).move_to([0, 3.05, 0]),
            FadeOut(top_line),
            tl_grp.animate.scale(0.84).move_to([0, 1.48, 0]),
            run_time=0.9,
        )

        q_specs = [
            (
                "01",
                "为何敢叫 All You Need？",
                "拆掉循环与卷积死锁\n从检索外挂扶正为唯一骨架",
                ACCENT_BLUE,
            ),
            (
                "02",
                "第一性原理数学直觉",
                r"$\sqrt{d_k}$ 方差守恒 · 多头子空间" + "\n正弦多进制时钟与旋转几何",
                ACCENT_GOLD,
            ),
            (
                "03",
                "消融密码与现代演进",
                "原文图表与反直觉消融规律\n现代大模型推翻了哪些设计？",
                ACCENT_GREEN,
            ),
        ]
        cards = Group()
        card_xs = [-4.22, 0.0, 4.22]
        for x_pos, (num, qtitle, qdesc, col) in zip(card_xs, q_specs):
            c = make_card(3.92, 2.45, stroke_color=col).move_to([x_pos, -0.78, 0])
            n_m = mono_text(num, font_size=26, color=col).move_to(c.get_top() + DOWN * 0.40 + LEFT * 1.42)
            qt_m = cn_text(qtitle, font_size=21, color=TEXT_PRIMARY, weight="BOLD", max_width=3.50)
            qt_m.move_to(c.get_center() + UP * 0.22)
            qd_m = cn_text(qdesc, font_size=17, color=TEXT_SECONDARY, math_color=ACCENT_GOLD, max_width=3.50, align="center")
            qd_m.move_to(c.get_center() + DOWN * 0.58)
            cards.add(Group(c, n_m, qt_m, qd_m))

        self.wait_until_line(3)
        self.play_synced(FadeIn(cards[0], shift=UP * 0.22), run_time=0.8)
        self.wait_until_line(5)
        self.play_synced(FadeIn(cards[1], shift=UP * 0.22), run_time=0.8)
        self.wait_until_line(8)
        self.play_synced(FadeIn(cards[2], shift=UP * 0.22), run_time=0.8)

        self.finish_sync()


# =============================================================================
# Scene 02: Physical Bottleneck — RNN Sequential Lock vs Self-Attention O(1)
# =============================================================================
class S02Bottleneck(SyncedScene):
    seg_id = "s02_bottleneck"
    chapter_tag = "02 / 10"
    section_title = "物理瓶颈 · RNN 的串行锁与长程信号衰减"
    category_label = "核心直觉 · 第一性原理"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        left_panel = make_card(5.95, 4.90, stroke_color=ACCENT_CORAL).move_to([-3.22, 0.24, 0])
        right_panel = make_card(5.95, 4.90, stroke_color=ACCENT_BLUE).move_to([3.22, 0.24, 0])

        l_title = cn_text("RNN / LSTM 循环架构", font_size=23, color=ACCENT_CORAL, weight="BOLD")
        l_title.move_to(left_panel.get_top() + DOWN * 0.38)
        r_title = cn_text("Self-Attention 全连接架构", font_size=23, color=ACCENT_BLUE, weight="BOLD")
        r_title.move_to(right_panel.get_top() + DOWN * 0.38)

        self.play_synced(
            FadeIn(left_panel), FadeIn(l_title),
            FadeIn(right_panel), FadeIn(r_title),
            run_time=0.9,
        )

        # Build 5-step RNN chain on left with clean vertical separation
        rnn_xs = np.linspace(-5.30, -1.14, 5)
        rnn_nodes = Group()
        rnn_arrows = VGroup()
        for i, x in enumerate(rnn_xs):
            box = RoundedRectangle(
                corner_radius=0.10, width=0.68, height=0.68,
                fill_color="#1E293B", fill_opacity=1.0,
                stroke_color=TEXT_MUTED, stroke_width=2.0,
            ).move_to([x, 0.42, 0])
            lbl = self.math_img(f"h_{i+1}", height=0.28, color=TEXT_PRIMARY).move_to(box)
            in_lbl = self.math_img(f"x_{i+1}", height=0.22, color=TEXT_MUTED).next_to(box, DOWN, buff=0.16)
            rnn_nodes.add(Group(box, lbl, in_lbl))
        for i in range(4):
            a = Arrow(
                rnn_nodes[i][0].get_right(), rnn_nodes[i + 1][0].get_left(),
                buff=0.05, stroke_width=2.5, color=TEXT_MUTED, max_tip_length_to_length_ratio=0.28,
            )
            rnn_arrows.add(a)

        rnn_eq = self.math_img(r"h_t = f(h_{t-1},\, x_t)", height=0.38, color=ACCENT_CORAL)
        rnn_eq.move_to([-3.22, 1.78, 0])

        self.wait_until_line(3)
        self.play_synced(FadeIn(rnn_eq), FadeIn(rnn_nodes), Create(rnn_arrows), run_time=0.9)

        # Animate strictly sequential t=1..5 lock
        step_badge = make_badge(r"顺序操作数：$O(n)$  串行排队锁死并行", color=ACCENT_CORAL, font_size=17, max_width=5.4)
        step_badge.move_to([-3.22, -0.68, 0])
        self.wait_until_line(4)
        self.play_synced(FadeIn(step_badge), run_time=0.4)
        for i in range(5):
            anims = [rnn_nodes[i][0].animate.set_stroke(ACCENT_CORAL, width=3.4).set_fill("#3B1922", opacity=1.0)]
            if i > 0:
                anims.append(rnn_arrows[i - 1].animate.set_color(ACCENT_CORAL))
            self.play_synced(*anims, run_time=0.38)

        # Signal & gradient decay across O(n) hops (y=1.04 sits cleanly between box top 0.76 and rnn_eq bottom 1.59)
        self.wait_until_line(6)
        path_badge = make_badge(r"最大信号路径：$O(n)$  长程梯度逐层衰减", color=ACCENT_ORANGE, font_size=17, max_width=5.4)
        path_badge.move_to([-3.22, -1.30, 0])
        self.play_synced(FadeIn(path_badge), run_time=0.45)

        grad_dots = Group()
        opacities = [1.0, 0.70, 0.45, 0.24, 0.10]
        radii = [0.12, 0.105, 0.09, 0.08, 0.065]
        for idx, x in enumerate(reversed(rnn_xs)):
            d = Dot([x, 1.00, 0], radius=radii[idx], color=ACCENT_GOLD, fill_opacity=opacities[idx])
            pct = mono_text(f"{int(opacities[idx]*100)}%", font_size=13, color=ACCENT_GOLD).next_to(d, UP, buff=0.05)
            grad_dots.add(Group(d, pct))
        self.play_synced(LaggedStart(*[FadeIn(gd) for gd in grad_dots], lag_ratio=0.28), run_time=1.5)

        # CNN locality note with true LaTeX O(log_k n)
        self.wait_until_line(8)
        cnn_note = cn_text(
            r"注：CNN 受限于核宽 $k$，连通全局仍需堆叠 $O(\log_k n)$ 至 $O(n/k)$ 层",
            font_size=15, color=TEXT_MUTED, math_color=TEXT_SECONDARY, max_width=5.45,
        ).move_to([-3.22, -1.86, 0])
        self.play_synced(FadeIn(cnn_note), run_time=0.6)

        # Right side: Self-Attention O(1) direct all-pairs graph (bounded height so zero overlap with headers!)
        self.wait_until_line(10)
        att_xs = np.linspace(1.14, 5.30, 5)
        att_nodes = Group()
        for i, x in enumerate(att_xs):
            box = RoundedRectangle(
                corner_radius=0.10, width=0.68, height=0.68,
                fill_color="#12283A", fill_opacity=1.0,
                stroke_color=ACCENT_BLUE, stroke_width=2.4,
            ).move_to([x, 0.18, 0])
            lbl = self.math_img(f"x_{i+1}", height=0.24, color=TEXT_PRIMARY).move_to(box)
            att_nodes.add(Group(box, lbl))
        self.play_synced(FadeIn(att_nodes, shift=UP * 0.12), run_time=0.7)

        self.wait_until_line(12)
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
                    stroke_width=3.4 if is_long else 1.5,
                    color=ACCENT_GOLD if is_long else ACCENT_BLUE,
                    stroke_opacity=1.0 if is_long else 0.45,
                )
                # Strictly cap arc height to <= 0.94 so top stays <= 1.50 (well below direct_lbl at 1.82!)
                target_h = 0.22 + 0.18 * dist
                arc.stretch_to_fit_height(target_h)
                arc.move_to([(p1[0] + p2[0]) / 2.0, p1[1] + target_h / 2.0 + 0.04, 0])
                arcs.add(arc)

        direct_lbl = cn_text(r"任意两位置 $1$ 步直连！", font_size=19, color=ACCENT_GOLD, weight="BOLD")
        direct_lbl.move_to([3.22, 1.82, 0])

        sa_b1 = make_badge(r"顺序操作数：$O(1)$  全序列一次矩阵并行", color=ACCENT_GREEN, font_size=17, max_width=5.4)
        sa_b1.move_to([3.22, -0.68, 0])
        sa_b2 = make_badge(r"最大信号路径：$O(1)$  长程依赖无损直达", color=ACCENT_GOLD, font_size=17, max_width=5.4)
        sa_b2.move_to([3.22, -1.30, 0])
        sa_note = cn_text(
            "Attention 成为唯一计算骨架 → 彻底释放 GPU 稠密矩阵算力",
            font_size=15, color=TEXT_SECONDARY, max_width=5.45,
        ).move_to([3.22, -1.86, 0])

        self.play_synced(Create(arcs), FadeIn(direct_lbl), run_time=1.2)
        self.play_synced(FadeIn(sa_b1), FadeIn(sa_b2), FadeIn(sa_note), run_time=0.8)

        self.finish_sync()


# =============================================================================
# Scene 03: Scaled Dot-Product Attention — Why 1/sqrt(d_k)?
# =============================================================================
class S03ScaledDotProduct(SyncedScene):
    seg_id = "s03_scaled_dot_product"
    chapter_tag = "03 / 10"
    section_title = r"魔鬼细节 · 为什么要除以 $\sqrt{d_k}$ ？"
    category_label = "核心直觉 · 第一性原理"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        hero_eq = self.math_img(
            r"\mathrm{Attention}(Q, K, V) = \mathrm{softmax}\!\left(\frac{Q K^T}{\sqrt{d_k}}\right) V",
            height=1.12,
            color=TEXT_PRIMARY,
        ).move_to([0, 1.25, 0])

        self.play_synced(FadeIn(hero_eq, scale=0.94), run_time=1.0)

        self.wait_until_line(2)
        q_badge = make_badge(r"核心追问：不除以 $\sqrt{d_k}$ 为什么会直接训练崩溃？", color=ACCENT_GOLD, font_size=19)
        q_badge.move_to([0, -0.15, 0])
        self.play_synced(FadeIn(q_badge, shift=UP * 0.15), run_time=0.7)

        # Dock formula neatly at top and open two well-proportioned cards
        self.wait_until_line(4)
        self.play_synced(
            FadeOut(q_badge),
            hero_eq.animate.scale(0.64).move_to([0, 2.42, 0]),
            run_time=0.8,
        )

        proof_card = make_card(5.85, 4.18, stroke_color=ACCENT_PURPLE).move_to([-3.25, -0.22, 0])
        p_head = cn_text("原论文 Footnote 4 · 方差膨胀推导", font_size=20, color=ACCENT_PURPLE, weight="BOLD")
        p_head.move_to(proof_card.get_top() + DOWN * 0.36)
        self.play_synced(FadeIn(proof_card), FadeIn(p_head), run_time=0.6)

        eq1 = self.math_img(
            r"q_i,\, k_i \stackrel{\mathrm{i.i.d.}}{\sim} \mathcal{N}(0, 1)",
            height=0.46, color=TEXT_PRIMARY,
        ).move_to([-3.25, 0.86, 0])
        self.wait_until_line(5)
        self.play_synced(FadeIn(eq1, shift=RIGHT * 0.12), run_time=0.7)

        eq2 = self.math_img(r"\mathbb{E}[q \cdot k] = 0", height=0.36, color=TEXT_SECONDARY)
        eq2.move_to([-3.25, 0.24, 0])
        eq3 = self.math_img(
            r"\mathrm{Var}\!\left(\sum_{i=1}^{d_k} q_i k_i\right) = \sum_{i=1}^{d_k} 1 = d_k",
            height=0.62, color=ACCENT_CORAL,
        ).move_to([-3.25, -0.48, 0])
        self.wait_until_line(6)
        self.play_synced(FadeIn(eq2), run_time=0.5)
        self.wait_until_line(7)
        self.play_synced(FadeIn(eq3, shift=UP * 0.12), run_time=0.8)

        # Right card: Live Softmax Saturation Bar Chart (with guaranteed clearance under status badge!)
        chart_card = make_card(5.95, 4.18, stroke_color=ACCENT_BLUE).move_to([3.20, -0.22, 0])
        c_head = cn_text("Softmax 概率分布与梯度动态演示", font_size=20, color=ACCENT_BLUE, weight="BOLD")
        c_head.move_to(chart_card.get_top() + DOWN * 0.36)

        base_logits = np.array([1.15, 0.35, -0.20, -0.75, 0.65])

        def softmax_probs(scale: float) -> np.ndarray:
            z = base_logits * scale
            z = z - np.max(z)
            e = np.exp(z)
            return e / np.sum(e)

        scale_tracker = ValueTracker(1.0)
        bar_base_y = -1.32
        bar_max_h = 1.56  # Max bar top = +0.24, value label = +0.44, well below status pill bottom (+0.82)!
        bar_xs = np.linspace(1.15, 5.25, 5)
        bar_labels = ["k1", "k2", "k3", "k4", "k5"]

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
                    width=0.56, height=h,
                    fill_color=col_main if p == np.max(probs) else ACCENT_BLUE,
                    fill_opacity=0.88, stroke_width=1.2, stroke_color=TEXT_PRIMARY,
                ).move_to([bx, bar_base_y + h / 2.0, 0])
                p_txt = Text(f"{p:.2f}", font="DejaVu Sans Mono", font_size=14, color=TEXT_PRIMARY).next_to(bar, UP, buff=0.05)
                l_txt = Text(bl, font="DejaVu Sans Mono", font_size=15, color=TEXT_MUTED).move_to([bx, bar_base_y - 0.22, 0])
                grp.add(bar, p_txt, l_txt)

            status_str = (
                f"未缩放 (std = {sc:.1f}) · 坍缩独热！局部梯度 ≈ 0"
                if saturated
                else f"方差守恒 (std = {sc:.1f}) · Softmax 梯度健康充沛"
            )
            st_col = ACCENT_CORAL if saturated else ACCENT_GREEN
            st_txt = Text(status_str, font="Noto Sans CJK SC", font_size=15, color=st_col, weight="BOLD")
            st_box = RoundedRectangle(
                corner_radius=0.10, width=st_txt.width + 0.32, height=st_txt.height + 0.18,
                stroke_color=st_col, stroke_width=1.5, fill_color=st_col, fill_opacity=0.13,
            ).move_to([3.20, 1.00, 0])
            st_txt.move_to(st_box)
            grp.add(st_box, st_txt)
            return grp

        dyn_bars = always_redraw(make_bars)

        self.wait_until_line(8)
        self.play_synced(FadeIn(chart_card), FadeIn(c_head), FadeIn(dyn_bars), run_time=0.8)

        self.wait_until_line(9)
        self.play_synced(scale_tracker.animate.set_value(8.0), run_time=2.2, rate_func=smooth)

        self.wait_until_line(11)
        grad_warn = cn_text(
            r"$p \to 0$ 或 $1 \implies \frac{\partial\,\mathrm{softmax}}{\partial z} \approx 0$（梯度消失）",
            font_size=16, color=ACCENT_CORAL, max_width=5.35,
        ).move_to([-3.25, -1.52, 0])
        self.play_synced(FadeIn(grad_warn), run_time=0.7)

        # Apply 1/sqrt(d_k) -> variance restored to 1
        self.wait_until_line(12)
        fix_eq = self.math_img(
            r"\mathrm{Var}\!\left(\frac{q \cdot k}{\sqrt{d_k}}\right) = \frac{d_k}{d_k} = 1",
            height=0.60, color=ACCENT_GREEN,
        ).move_to([-3.25, -1.54, 0])
        self.play_synced(
            FadeOut(grad_warn),
            FadeIn(fix_eq, shift=UP * 0.10),
            scale_tracker.animate.set_value(1.0),
            run_time=1.8,
            rate_func=smooth,
        )

        self.wait_until_line(14)
        gemm_note = cn_text(
            "硬件红利：点积 = 高度优化的稠密矩阵乘 (GEMM)，远快于加性注意力",
            font_size=15, color=ACCENT_GOLD, max_width=5.45,
        ).move_to([3.20, -1.96, 0])
        self.play_synced(FadeIn(gemm_note), run_time=0.7)

        self.finish_sync()


# =============================================================================
# Scene 04: Multi-Head Attention — Equal-FLOP Multi-Subspace Routing + Fig 3
# =============================================================================
class S04MultiHead(SyncedScene):
    seg_id = "s04_multi_head"
    chapter_tag = "04 / 10"
    section_title = "Multi-Head 本质 · 同算力下的多子空间并行路由"
    category_label = "核心直觉 · 第一性原理"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        in_bar = RoundedRectangle(
            corner_radius=0.08, width=0.52, height=3.05,
            fill_color=ACCENT_BLUE, fill_opacity=0.25,
            stroke_color=ACCENT_BLUE, stroke_width=2.4,
        ).move_to([-5.65, 0.48, 0])
        in_lbl = cn_text("输入表征\n$d_{\\mathrm{model}} = 512$", font_size=16, color=TEXT_PRIMARY, align="center")
        in_lbl.next_to(in_bar, DOWN, buff=0.14)

        self.play_synced(FadeIn(in_bar), FadeIn(in_lbl), run_time=0.7)

        head_specs = [
            (r"Head 1 ($d_k=64$)", "追踪句法主谓搭配", ACCENT_BLUE),
            (r"Head 2 ($d_k=64$)", "捕获动词远程补语", ACCENT_GOLD),
            (r"Head 3 ($d_k=64$)", "解析代词指代消解", ACCENT_PURPLE),
            (r"Head 4..8 ($d_k=64$)", "刻画局部短语边界", ACCENT_GREEN),
        ]
        head_boxes = Group()
        head_arrows = VGroup()
        ys = [1.85, 0.85, -0.15, -1.15]
        for y, (hname, hrole, col) in zip(ys, head_specs):
            hb = make_card(3.55, 0.80, stroke_color=col, corner_radius=0.12).move_to([-2.40, y, 0])
            t1 = cn_text(hname, font_size=16, color=col, weight="BOLD")
            t1.move_to(hb.get_center() + UP * 0.16).align_to(hb.get_left() + RIGHT * 0.22, LEFT)
            t2 = cn_text(hrole, font_size=15, color=TEXT_SECONDARY)
            t2.move_to(hb.get_center() + DOWN * 0.18).align_to(hb.get_left() + RIGHT * 0.22, LEFT)
            arr = Arrow(
                in_bar.get_right(), hb.get_left(), buff=0.10,
                stroke_width=2.0, color=col, max_tip_length_to_length_ratio=0.18,
            )
            head_boxes.add(Group(hb, t1, t2))
            head_arrows.add(arr)

        cost_badge = make_badge(
            r"$8 \times 64 = 512 \implies$ 总计算量与 $512$ 维单头几乎一致",
            color=ACCENT_GREEN, font_size=15, max_width=5.8,
        ).move_to([-3.20, -2.18, 0])

        self.wait_until_line(2)
        self.play_synced(
            LaggedStart(*[Create(a) for a in head_arrows], lag_ratio=0.12),
            LaggedStart(*[FadeIn(hb, shift=RIGHT * 0.18) for hb in head_boxes], lag_ratio=0.12),
            run_time=1.3,
        )
        self.wait_until_line(3)
        self.play_synced(FadeIn(cost_badge), run_time=0.6)

        # Right panel: Phase 1 — Single-head averaging dilution trap
        self.wait_until_line(4)
        trap_card = make_card(5.90, 4.15, stroke_color=ACCENT_CORAL).move_to([3.15, 0.35, 0])
        trap_head = cn_text("为什么单头不够？—— 平均化稀释效应", font_size=20, color=ACCENT_CORAL, weight="BOLD")
        trap_head.move_to(trap_card.get_top() + DOWN * 0.40)

        b1 = cn_text(r"• 单头仅有一组 $\mathrm{Softmax}$ 概率权重", font_size=17, color=TEXT_PRIMARY, max_width=5.3)
        b2 = cn_text("• 语法、指代、语义被迫混在一起加权平均", font_size=17, color=TEXT_SECONDARY, max_width=5.3)
        b3 = cn_text(r"• 多头通过独立投影 $W_i^Q,\, W_i^K,\, W_i^V$", font_size=17, color=ACCENT_GOLD, max_width=5.3)
        b4 = cn_text("  在互补低维子空间并行路由，互不稀释", font_size=17, color=ACCENT_GREEN, max_width=5.3)
        bullets = Group(b1, b2, b3, b4).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([3.15, 0.48, 0])

        mh_eq = self.math_img(
            r"\mathrm{MultiHead}(Q,K,V) = \mathrm{Concat}(\mathrm{head}_1,\dots,\mathrm{head}_h) W^O",
            height=0.38, color=ACCENT_BLUE, max_width=5.35,
        ).move_to([3.15, -1.25, 0])

        self.play_synced(FadeIn(trap_card), FadeIn(trap_head), run_time=0.6)
        self.wait_until_line(5)
        self.play_synced(FadeIn(b1, shift=UP * 0.1), FadeIn(b2, shift=UP * 0.1), run_time=0.9)
        self.wait_until_line(7)
        self.play_synced(FadeIn(b3, shift=UP * 0.1), FadeIn(b4, shift=UP * 0.1), FadeIn(mh_eq), run_time=0.9)

        # Phase 2 — Original Paper Figure 3 with clean non-overlapping equation below
        self.wait_until_line(8)
        fig3_path = self.assets_dir / "fig3_long_dep.png"
        fig3_frame = make_paper_frame(
            fig3_path,
            caption="原论文 Figure 3 (Encoder Layer 5)：多头协同锁定 making → more difficult",
            max_width=5.85,
            max_height=3.20,
            border_color=ACCENT_GOLD,
        ).move_to([3.15, 0.62, 0])

        self.play_synced(
            FadeOut(trap_card), FadeOut(trap_head), FadeOut(bullets),
            FadeIn(fig3_frame, scale=0.96),
            mh_eq.animate.move_to([3.15, -2.02, 0]),
            run_time=1.0,
        )

        self.finish_sync()


# =============================================================================
# Scene 05: Sinusoidal Positional Encoding — Multi-base Clock & Rotation Matrix
# =============================================================================
class S05PositionalEncoding(SyncedScene):
    seg_id = "s05_positional_encoding"
    chapter_tag = "05 / 10"
    section_title = "位置编码的几何本质 · 多进制时钟与旋转伏笔"
    category_label = "核心直觉 · 第一性原理"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        # Phase 1: Permutation equivariance demo
        s1_box = make_card(4.6, 1.12, stroke_color=ACCENT_BLUE).move_to([-3.0, 1.25, 0])
        s1_txt = cn_text("“猫   追   老鼠”", font_size=27, color=TEXT_PRIMARY, weight="BOLD").move_to(s1_box)
        s2_box = make_card(4.6, 1.12, stroke_color=ACCENT_CORAL).move_to([3.0, 1.25, 0])
        s2_txt = cn_text("“老鼠   追   猫”", font_size=27, color=TEXT_PRIMARY, weight="BOLD").move_to(s2_box)

        eq_warn = cn_text(
            "纯注意力天生置换等变：不注入位置，两句算出的特征集合完全相同！",
            font_size=21, color=ACCENT_CORAL, weight="BOLD",
        ).move_to([0, -0.15, 0])

        self.play_synced(FadeIn(s1_box), FadeIn(s1_txt), FadeIn(s2_box), FadeIn(s2_txt), run_time=0.8)
        self.wait_until_line(1)
        self.play_synced(FadeIn(eq_warn, shift=UP * 0.12), run_time=0.7)

        # Phase 2: Sinusoidal formula + Multi-frequency clock & True LaTeX 2x2 Rotation Matrix
        self.wait_until_line(2)
        self.play_synced(FadeOut(s1_box, s1_txt, s2_box, s2_txt, eq_warn), run_time=0.55)

        pe_eq = self.math_img(
            r"\mathrm{PE}_{(pos,\, 2i)} = \sin\!\left(\frac{pos}{10000^{2i/d_{\mathrm{model}}}}\right),\qquad "
            r"\mathrm{PE}_{(pos,\, 2i+1)} = \cos\!\left(\frac{pos}{10000^{2i/d_{\mathrm{model}}}}\right)",
            height=0.68, color=TEXT_PRIMARY, max_width=12.2,
        ).move_to([0, 2.34, 0])
        self.play_synced(FadeIn(pe_eq), run_time=0.8)

        # Left card: 3 frequency waves with generous top clearance under card title
        wave_panel = make_card(6.25, 3.88, stroke_color=ACCENT_BLUE).move_to([-3.10, -0.34, 0])
        wp_title = cn_text(r"几何级数多频波形（波长 $2\pi \to 10000\cdot 2\pi$）", font_size=18, color=ACCENT_BLUE, weight="BOLD")
        wp_title.move_to(wave_panel.get_top() + DOWN * 0.34)

        freqs = [
            (2.2, ACCENT_BLUE, "低维高频（秒针 · 区分相邻词元）", 0.16),
            (0.65, ACCENT_GOLD, "中维中频（分针 · 刻画短语跨度）", -0.76),
            (0.18, ACCENT_PURPLE, "高维低频（时针 · 锚定全局坐标）", -1.68),
        ]
        wave_axes = VGroup()
        wave_labels = Group()
        for w, col, lbl_str, cy in freqs:
            ax = Axes(
                x_range=[0, 12, 3], y_range=[-1.2, 1.2, 1],
                x_length=5.45, y_length=0.46,
                tips=False,
                axis_config={"stroke_width": 1.0, "color": PANEL_BORDER},
            ).move_to([-3.10, cy, 0])
            curve = ax.plot(lambda x, freq=w: np.sin(freq * x), color=col, stroke_width=2.5)
            lbl = cn_text(lbl_str, font_size=14, color=col).next_to(ax, UP, buff=0.05).align_to(ax, LEFT)
            wave_axes.add(ax, curve)
            wave_labels.add(lbl)

        self.wait_until_line(3)
        self.play_synced(FadeIn(wave_panel), FadeIn(wp_title), Create(wave_axes), FadeIn(wave_labels), run_time=1.4)

        pos_tracker = ValueTracker(1.5)
        cursor_line = always_redraw(
            lambda: DashedLine(
                [-5.82 + (pos_tracker.get_value() / 12.0) * 5.45, 0.66, 0],
                [-5.82 + (pos_tracker.get_value() / 12.0) * 5.45, -2.02, 0],
                color=ACCENT_GOLD, stroke_width=2.2,
            )
        )
        self.wait_until_line(4)
        self.add(cursor_line)
        self.play_synced(pos_tracker.animate.set_value(9.5), run_time=2.2, rate_func=smooth)

        # Right card: 2D Unit Circle + Genuine LaTeX pmatrix Rotation Matrix
        rot_panel = make_card(5.95, 3.88, stroke_color=ACCENT_GOLD).move_to([3.25, -0.34, 0])
        rp_title = cn_text("核心直觉：相对偏移 = 二维正交旋转", font_size=18, color=ACCENT_GOLD, weight="BOLD")
        rp_title.move_to(rot_panel.get_top() + DOWN * 0.34)

        self.wait_until_line(6)
        self.play_synced(FadeIn(rot_panel), FadeIn(rp_title), run_time=0.6)

        cc = np.array([1.42, 0.04, 0.0])
        circ = Circle(radius=0.62, stroke_color=PANEL_BORDER, stroke_width=2.0).move_to(cc)
        ang0 = 0.35
        ang_k = 1.12
        v0 = Arrow(cc, cc + 0.62 * np.array([math.cos(ang0), math.sin(ang0), 0]), buff=0, color=ACCENT_BLUE, stroke_width=2.8)
        v1 = Arrow(cc, cc + 0.62 * np.array([math.cos(ang0 + ang_k), math.sin(ang0 + ang_k), 0]), buff=0, color=ACCENT_GOLD, stroke_width=2.8)
        arc_k = Arc(radius=0.32, start_angle=ang0, angle=ang_k, color=ACCENT_GREEN, stroke_width=2.4).move_arc_center_to(cc)
        t_v0 = self.math_img(r"\mathrm{PE}_{pos}", height=0.22, color=ACCENT_BLUE).next_to(v0.get_end(), DOWN, buff=0.06).shift(RIGHT * 0.15)
        t_v1 = self.math_img(r"\mathrm{PE}_{pos+k}", height=0.22, color=ACCENT_GOLD).next_to(v1.get_end(), UP, buff=0.05)
        t_dk = self.math_img(r"+\omega_i k", height=0.20, color=ACCENT_GREEN).move_to(cc + [0.22, 0.36, 0])

        # Genuine TeXLive pmatrix! Zero bracket overlap!
        rot_mat = self.math_img(
            r"\mathrm{PE}_{pos+k} = \begin{pmatrix} \cos\omega_i k & \sin\omega_i k \\ -\sin\omega_i k & \cos\omega_i k \end{pmatrix} \mathrm{PE}_{pos}",
            height=0.82,
            max_width=3.55,
            color=TEXT_PRIMARY,
        ).move_to([4.32, 0.04, 0])

        self.wait_until_line(7)
        self.play_synced(Create(circ), GrowArrow(v0), FadeIn(t_v0), run_time=0.7)
        self.wait_until_line(8)
        self.play_synced(Create(arc_k), GrowArrow(v1), FadeIn(t_v1), FadeIn(t_dk), FadeIn(rot_mat), run_time=1.0)

        self.wait_until_line(9)
        key_note = make_badge(r"旋转矩阵仅依赖相对距离 $k$，与绝对位置 $pos$ 无关", color=ACCENT_GREEN, font_size=15, max_width=5.5)
        key_note.move_to([3.25, -1.16, 0])
        self.play_synced(FadeIn(key_note), run_time=0.6)

        self.wait_until_line(10)
        rope_badge = make_badge("几何伏笔：这一旋转思想日后直接演化为现代标配 RoPE", color=ACCENT_GOLD, font_size=15, max_width=5.5)
        rope_badge.move_to([3.25, -1.78, 0])
        self.play_synced(FadeIn(rope_badge), run_time=0.8)

        self.finish_sync()


# =============================================================================
# Scene 06: Original Paper Figure 1 Architecture Walkthrough
# =============================================================================
class S06ArchitectureWalkthrough(SyncedScene):
    seg_id = "s06_architecture_walkthrough"
    chapter_tag = "06 / 10"
    section_title = "原文精读 · Figure 1 全局架构与隐藏工程细节"
    category_label = "原文图表 · 架构拆解"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        fig1_path = self.assets_dir / "fig1_architecture.png"
        fig1_frame = make_paper_frame(
            fig1_path,
            caption="原论文 Figure 1: The Transformer Model Architecture",
            max_width=4.75,
            max_height=4.68,
            border_color=ACCENT_GOLD,
        ).move_to([-3.68, 0.14, 0])
        img = fig1_frame[1]

        self.play_synced(FadeIn(fig1_frame, shift=RIGHT * 0.18), run_time=0.8)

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

        right_card = make_card(6.55, 4.90, stroke_color=PANEL_BORDER).move_to([2.95, 0.20, 0])
        self.play_synced(FadeIn(right_card), run_time=0.4)

        def show_note(title_str: str, color: str, bullets: list[str], extra_mob=None, extra_y: float = -1.15):
            t = cn_text(title_str, font_size=22, color=color, weight="BOLD", max_width=5.95)
            t.move_to([2.95, 2.18, 0])
            grp = Group(t)
            y_cur = 1.48
            for b in bullets:
                bm = cn_text(b, font_size=18, color=TEXT_PRIMARY, math_color=ACCENT_BLUE, max_width=5.85)
                bm.move_to([2.95, y_cur, 0]).align_to([0.02, 0, 0], LEFT)
                grp.add(bm)
                y_cur -= 0.56
            if extra_mob is not None:
                extra_mob.move_to([2.95, extra_y, 0])
                grp.add(extra_mob)
            return grp

        # Step 1: Encoder Stack + FFN knowledge memory (strictly bounded inside right_card!)
        self.wait_until_line(1)
        spot1 = fig_spot(0.32, 0.54, 0.34, 0.36, ACCENT_BLUE)
        ffn_eq = self.math_img(
            r"\mathrm{FFN}(x) = \max(0,\, xW_1 + b_1)W_2 + b_2 \quad (512 \to 2048 \to 512)",
            height=0.42, color=ACCENT_BLUE, max_width=5.75,
        )
        note1 = show_note(
            r"① Encoder $\times 6$ · 双向编码与键值记忆",
            ACCENT_BLUE,
            [
                "• 双向 Self-Attention：每个词元同时聚合上下文全局特征",
                r"• Position-wise FFN：维度放大 $4\times$ 至 $2048$ 再压回 $512$",
                "• 机理分工：Attention 动态路由信息，FFN 储存事实知识",
            ],
            extra_mob=ffn_eq,
            extra_y=-1.05,
        )
        self.play_synced(Create(spot1), FadeIn(note1), run_time=0.9)

        # Step 2: Decoder Masked Self-Attention + 4x4 Causal Mask
        self.wait_until_line(4)
        spot2 = fig_spot(0.66, 0.63, 0.32, 0.16, ACCENT_CORAL)

        mask_grid = Group()
        cell_sz = 0.42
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
                val = (
                    self.math_img(r"-\infty", height=0.14, color=ACCENT_CORAL).move_to(sq)
                    if illegal
                    else mono_text("✓", font_size=14, color=ACCENT_GREEN).move_to(sq)
                )
                mask_grid.add(Group(sq, val))
        mask_cap = cn_text(r"Causal Mask（上三角置 $-\infty$，$\mathrm{Softmax}$ 后权重严格为 $0$）", font_size=15, color=ACCENT_CORAL, max_width=5.7)
        mask_grid.move_to([2.95, -0.82, 0])
        mask_cap.next_to(mask_grid, DOWN, buff=0.14)
        mask_full = Group(mask_grid, mask_cap)

        note2 = show_note(
            "② Decoder 底层 · Masked Self-Attention",
            ACCENT_CORAL,
            [
                r"• 训练时整句并行输入，必须阻止位置 $i$ 偷看未来词元",
                r"• $\mathrm{Softmax}$ 前对非法连接注入 $-\infty$，严格保持自回归因果性",
            ],
        )
        note2.add(mask_full)
        self.play_synced(FadeOut(note1), ReplacementTransform(spot1, spot2), FadeIn(note2), run_time=0.95)

        # Step 3: Cross-Attention
        self.wait_until_line(7)
        spot3 = fig_spot(0.66, 0.45, 0.32, 0.14, ACCENT_GOLD)
        ca_badge = make_badge(r"$Q \leftarrow$ Decoder 隐状态   |   $K,\, V \leftarrow$ Encoder 顶层输出", color=ACCENT_GOLD, font_size=16, max_width=5.8)
        note3 = show_note(
            "③ Decoder 中层 · Cross-Attention 跨序列对齐",
            ACCENT_GOLD,
            [
                "• 将传统 Seq2Seq 软对齐优雅推广至多头子空间",
                "• 解码器每一步主动向源序列全文发起按需检索",
                "• 后来也成为多模态模型跨模态特征融合的经典范式",
            ],
            extra_mob=ca_badge,
            extra_y=-1.05,
        )
        self.play_synced(FadeOut(note2), ReplacementTransform(spot2, spot3), FadeIn(note3), run_time=0.9)

        # Step 4: Two overlooked engineering details
        self.wait_until_line(8)
        spot4 = fig_spot(0.50, 0.83, 0.68, 0.16, ACCENT_GREEN)
        gem_eq = self.math_img(
            r"\mathrm{Post\text{-}LN}:\ \mathrm{LN}(x + \mathrm{Sublayer}(x)) \quad \big| \quad E_{\mathrm{in}} = E_{\mathrm{out}} = W_{\mathrm{pre\text{-}softmax}} \cdot \sqrt{d_{\mathrm{model}}}",
            height=0.38, color=ACCENT_GREEN, max_width=5.75,
        )
        note4 = show_note(
            "④ 极易忽略的两处原版工程细节",
            ACCENT_GREEN,
            [
                "• Post-LN 结构：先做残差相加再过 LayerNorm（埋下深网训练隐患）",
                "• 3.4 节三方权重共享：输入嵌入、输出嵌入与分类头共享矩阵",
                r"• 嵌入层额外乘以 $\sqrt{d_{\mathrm{model}}}$，防止词向量量级被位置编码淹没",
            ],
            extra_mob=gem_eq,
            extra_y=-1.10,
        )
        self.play_synced(FadeOut(note3), ReplacementTransform(spot3, spot4), FadeIn(note4), run_time=0.95)

        self.finish_sync()


# =============================================================================
# Scene 07: Table 1 Complexity Reversal (Zero Curve-Label Intersection!)
# =============================================================================
class S07ComplexityTradeoff(SyncedScene):
    seg_id = "s07_complexity_tradeoff"
    chapter_tag = "07 / 10"
    section_title = "原文精读 · Table 1 的复杂度反转之谜"
    category_label = "原文图表 · 复杂度分析"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        t1_path = self.assets_dir / "table1_complexity.png"
        t1_frame = make_paper_frame(
            t1_path,
            caption="",
            max_width=10.6,
            max_height=1.88,
            border_color=ACCENT_GOLD,
        ).move_to([0, 2.00, 0])

        self.play_synced(FadeIn(t1_frame, shift=DOWN * 0.12), run_time=0.8)

        self.wait_until_line(1)
        t1_img = t1_frame[1]
        sa_hl = RoundedRectangle(
            corner_radius=0.06, width=t1_img.width * 0.95, height=t1_img.height * 0.17,
            stroke_color=ACCENT_GREEN, stroke_width=2.6, fill_color=ACCENT_GREEN, fill_opacity=0.14,
        ).move_to([t1_img.get_center()[0], t1_img.get_top()[1] - t1_img.height * 0.44, 0])
        self.play_synced(Create(sa_hl), run_time=0.6)

        # Bottom Crossover Plot: Dedicated Left Plot Zone [-5.8, +0.2] & Dedicated Right Insight Zone [+0.8, +6.0]
        self.wait_until_line(2)
        plot_card = make_card(12.4, 3.25, stroke_color=PANEL_BORDER).move_to([0, -0.78, 0])
        ax = Axes(
            x_range=[0, 1550, 512],
            y_range=[0, 10, 2],
            x_length=5.35,
            y_length=1.82,
            tips=True,
            axis_config={"color": TEXT_MUTED, "stroke_width": 1.8},
        ).move_to([-2.95, -0.96, 0])

        x_lbl = cn_text(r"序列长度 $n$", font_size=15, color=TEXT_SECONDARY)
        x_lbl.next_to(ax.x_axis.get_right(), DOWN, buff=0.12).shift(LEFT * 0.28)
        y_lbl = cn_text("每层计算量", font_size=15, color=TEXT_SECONDARY)
        y_lbl.next_to(ax.y_axis.get_top(), UP, buff=0.10).align_to(ax.y_axis, LEFT)

        d_val = 512.0
        rnn_curve = ax.plot(lambda n: 1.8 * (n / d_val), x_range=[0, 1500], color=ACCENT_ORANGE, stroke_width=3.0)
        sa_curve = ax.plot(lambda n: 1.8 * (n / d_val) ** 2, x_range=[0, 1180], color=ACCENT_BLUE, stroke_width=3.2)

        # Clean horizontal 1-row legend above plot — zero overlap with curves, y_lbl, or n=d dashed line!
        l1_line = Line(LEFT * 0.20, RIGHT * 0.20, color=ACCENT_BLUE, stroke_width=3.4)
        l1_txt = cn_text(r"Self-Attn: $O(n^2 \cdot d)$", font_size=14, color=ACCENT_BLUE)
        row_l1 = Group(l1_line, l1_txt).arrange(RIGHT, buff=0.10)
        l2_line = Line(LEFT * 0.20, RIGHT * 0.20, color=ACCENT_ORANGE, stroke_width=3.4)
        l2_txt = cn_text(r"RNN: $O(n \cdot d^2)$", font_size=14, color=ACCENT_ORANGE)
        row_l2 = Group(l2_line, l2_txt).arrange(RIGHT, buff=0.10)
        leg_items = Group(row_l1, row_l2).arrange(RIGHT, buff=0.34)
        leg_bg = make_card(
            leg_items.width + 0.34, 0.44,
            fill_color="#0E1626", stroke_color=PANEL_BORDER, stroke_width=1.2, corner_radius=0.08,
        ).move_to([-2.05, 0.42, 0])
        leg_items.move_to(leg_bg)
        legend_grp = Group(leg_bg, leg_items)

        cross_pt = ax.c2p(512, 1.8)
        cross_dot = Dot(cross_pt, radius=0.09, color=ACCENT_GOLD)
        cross_v = DashedLine(ax.c2p(512, 0), ax.c2p(512, 9.5), color=ACCENT_GOLD, stroke_width=1.8)
        cross_lbl = cn_text(r"$n = d\ (512)$", font_size=14, color=ACCENT_GOLD).next_to(ax.c2p(512, 0), DOWN, buff=0.10)

        self.play_synced(FadeIn(plot_card), Create(ax), FadeIn(x_lbl), FadeIn(y_lbl), run_time=0.8)
        self.play_synced(Create(rnn_curve), Create(sa_curve), FadeIn(legend_grp), run_time=1.1)
        self.wait_until_line(3)
        self.play_synced(Create(cross_v), FadeIn(cross_dot), FadeIn(cross_lbl), run_time=0.7)

        # Sweet zone (n << d)
        self.wait_until_line(4)
        sweet_poly = Polygon(
            ax.c2p(0, 0), ax.c2p(512, 0), ax.c2p(512, 9.5), ax.c2p(0, 9.5),
            fill_color=ACCENT_GREEN, fill_opacity=0.13, stroke_width=0,
        )
        sweet_card = make_card(5.15, 1.18, stroke_color=ACCENT_GREEN, corner_radius=0.12).move_to([3.30, -0.14, 0])
        sweet_txt = cn_text(
            r"2017 短序列甜蜜区 ($n \ll d$)" + "\n" + r"翻译句长 $n \approx 50 < 512$：总算力更低 + 全并行 + $O(1)$ 路径",
            font_size=15, color=ACCENT_GREEN, max_width=4.80,
        ).move_to(sweet_card)
        self.play_synced(FadeIn(sweet_poly), FadeIn(sweet_card), FadeIn(sweet_txt), run_time=0.9)

        # Red zone (n >> d) + Table 1 Restricted Self-Attention foresight
        self.wait_until_line(6)
        red_poly = Polygon(
            ax.c2p(512, 0), ax.c2p(1500, 0), ax.c2p(1500, 9.5), ax.c2p(512, 9.5),
            fill_color=ACCENT_CORAL, fill_opacity=0.13, stroke_width=0,
        )
        red_card = make_card(5.15, 1.24, stroke_color=ACCENT_CORAL, corner_radius=0.12).move_to([3.30, -1.50, 0])
        red_txt = cn_text(
            r"现代长上下文红区 ($n \gg d$)" + "\n" + r"$128\mathrm{K} \sim 1\mathrm{M}$ 词元触发 $O(n^2)$ 瓶颈 → 催生稀疏 / 线性 / FlashAttn",
            font_size=15, color=ACCENT_CORAL, max_width=4.80,
        ).move_to(red_card)

        rest_hl = RoundedRectangle(
            corner_radius=0.06, width=t1_img.width * 0.95, height=t1_img.height * 0.17,
            stroke_color=ACCENT_GOLD, stroke_width=2.6, fill_color=ACCENT_GOLD, fill_opacity=0.16,
        ).move_to([t1_img.get_center()[0], t1_img.get_top()[1] - t1_img.height * 0.87, 0])

        self.play_synced(
            FadeIn(red_poly), FadeIn(red_card), FadeIn(red_txt),
            ReplacementTransform(sa_hl, rest_hl),
            run_time=1.0,
        )

        self.finish_sync()


# =============================================================================
# Scene 08: Table 2 SOTA Dominance & Table 3 Sub-pixel Accurate Ablations
# =============================================================================
class S08ExperimentsAblations(SyncedScene):
    seg_id = "s08_experiments_ablations"
    chapter_tag = "08 / 10"
    section_title = "原文精读 · Table 2 算力碾压与 Table 3 消融密码"
    category_label = "原文图表 · 实验与消融"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        t2_path = self.assets_dir / "table2_bleu.png"
        t2_frame = make_paper_frame(
            t2_path,
            caption="原论文 Table 2: WMT 2014 英德 & 英法翻译 BLEU 与训练算力对比",
            max_width=7.30,
            max_height=4.05,
            border_color=ACCENT_BLUE,
        ).move_to([-2.48, 0.25, 0])

        self.play_synced(FadeIn(t2_frame), run_time=0.8)

        s_cards = Group()
        stat_specs = [
            ("28.4 BLEU (EN-DE)", r"超越最强旧集成 $+2.0$ BLEU" + "\n" + r"$8\times\mathrm{P100}$ 仅训 $3.5$ 天", ACCENT_GOLD),
            ("41.8 BLEU (EN-FR)", r"刷新单模型最高纪录" + "\n" + r"训练总算力不足对手 $1/4$", ACCENT_GREEN),
            (r"Base $65\mathrm{M}$ · $12$ 小时", r"$3.3\times 10^{18}$ FLOPs 极低成本" + "\n单模型击败所有旧时代集成", ACCENT_BLUE),
        ]
        for head, body, col in stat_specs:
            c = make_card(4.40, 1.28, stroke_color=col, corner_radius=0.14)
            h_m = cn_text(head, font_size=19, color=col, weight="BOLD", max_width=4.05).move_to(c.get_top() + DOWN * 0.34)
            b_m = cn_text(body, font_size=15, color=TEXT_SECONDARY, max_width=4.05, align="center").move_to(c.get_center() + DOWN * 0.22)
            s_cards.add(Group(c, h_m, b_m))
        s_cards.arrange(DOWN, buff=0.25).move_to([3.95, 0.28, 0])

        t2_img = t2_frame[1]
        t2_hl = RoundedRectangle(
            corner_radius=0.06, width=t2_img.width * 0.95, height=t2_img.height * 0.19,
            stroke_color=ACCENT_GOLD, stroke_width=2.8, fill_color=ACCENT_GOLD, fill_opacity=0.15,
        ).move_to([t2_img.get_center()[0], t2_img.get_top()[1] - t2_img.height * 0.85, 0])

        self.wait_until_line(1)
        self.play_synced(Create(t2_hl), FadeIn(s_cards[0], shift=LEFT * 0.18), FadeIn(s_cards[1], shift=LEFT * 0.18), run_time=0.95)
        self.wait_until_line(3)
        self.play_synced(FadeIn(s_cards[2], shift=LEFT * 0.18), run_time=0.7)

        # Phase 2: Table 3 with PyMuPDF-measured exact row coordinates!
        self.wait_until_line(4)
        t3_path = self.assets_dir / "table3_ablation.png"
        t3_frame = make_paper_frame(
            t3_path,
            caption="原论文 Table 3: Transformer 核心消融实验 (WMT14 EN-DE dev)",
            max_width=7.30,
            max_height=4.52,
            border_color=ACCENT_GOLD,
        ).move_to([-2.48, 0.20, 0])
        t3_img = t3_frame[1]

        self.play_synced(
            FadeOut(t2_frame, t2_hl, s_cards),
            FadeIn(t3_frame, shift=UP * 0.18),
            run_time=0.95,
        )

        def t3_row_spot(y_frac: float, h_frac: float, col: str) -> RoundedRectangle:
            return RoundedRectangle(
                corner_radius=0.05,
                width=t3_img.width * 0.95,
                height=t3_img.height * h_frac,
                stroke_color=col,
                stroke_width=2.8,
                fill_color=col,
                fill_opacity=0.14,
            ).move_to([t3_img.get_center()[0], t3_img.get_top()[1] - t3_img.height * y_frac, 0])

        # Insight 1: Exact Rows (A) & (B) -> y_mid=0.293, h=0.254
        self.wait_until_line(5)
        ab_spot = t3_row_spot(0.293, 0.254, ACCENT_BLUE)
        c1 = make_card(4.42, 1.54, stroke_color=ACCENT_BLUE, corner_radius=0.14).move_to([3.95, 1.74, 0])
        c1_t = Group(
            cn_text(r"① (A)(B) 头数倒 U 曲线与 $d_k$ 下限", font_size=17, color=ACCENT_BLUE, weight="BOLD", max_width=4.1),
            cn_text(r"• 单头 $h=1$ 暴跌 $-0.9$ BLEU ($24.9$)", font_size=15, color=TEXT_PRIMARY, max_width=4.1),
            cn_text(r"• $h=32\ (d_k=16)$ 反而跌回 $25.4$", font_size=15, color=ACCENT_CORAL, max_width=4.1),
            cn_text(r"• 单头键维度 $d_k$ 不可过度压缩", font_size=15, color=ACCENT_GOLD, max_width=4.1),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.09).move_to(c1)
        self.play_synced(Create(ab_spot), FadeIn(c1, c1_t, shift=LEFT * 0.18), run_time=0.85)

        # Insight 2: Exact Row (D) -> y_mid=0.790, h=0.164
        self.wait_until_line(7)
        d_spot = t3_row_spot(0.790, 0.164, ACCENT_CORAL)
        c2 = make_card(4.42, 1.58, stroke_color=ACCENT_CORAL, corner_radius=0.14).move_to([3.95, -0.02, 0])
        c2_t = Group(
            cn_text("② (D) 标签平滑的反直觉现象", font_size=17, color=ACCENT_CORAL, weight="BOLD", max_width=4.1),
            cn_text(r"• $\epsilon_{\mathrm{ls}}=0.1$ 使 PPL 变差：$4.67 \to 4.92$", font_size=15, color=TEXT_PRIMARY, max_width=4.1),
            cn_text(r"• 但生成指标 BLEU 反涨：$25.3 \to 25.8$", font_size=15, color=ACCENT_GREEN, max_width=4.1),
            cn_text("• 抑制过度自信，提升束搜索泛化质量", font_size=15, color=ACCENT_GOLD, max_width=4.1),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.09).move_to(c2)
        self.play_synced(ReplacementTransform(ab_spot, d_spot), FadeIn(c2, c2_t, shift=LEFT * 0.18), run_time=0.85)

        # Insight 3: Exact Row (E) -> y_mid=0.898, h=0.048
        self.wait_until_line(9)
        e_spot = t3_row_spot(0.898, 0.048, ACCENT_GREEN)
        c3 = make_card(4.42, 1.10, stroke_color=ACCENT_GREEN, corner_radius=0.14).move_to([3.95, -1.58, 0])
        c3_t = Group(
            cn_text("③ (E) 可学习位置嵌入 vs 正弦编码", font_size=17, color=ACCENT_GREEN, weight="BOLD", max_width=4.1),
            cn_text(r"$25.7$ vs $25.8$ 几乎打平，正弦胜在理论外推性", font_size=14, color=TEXT_SECONDARY, max_width=4.1),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.10).move_to(c3)
        self.play_synced(ReplacementTransform(d_spot, e_spot), FadeIn(c3, c3_t, shift=LEFT * 0.18), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 09: Critical Review — 4 Designs Modern LLMs Overturned
# =============================================================================
class S09CriticalReview(SyncedScene):
    seg_id = "s09_critical_review"
    chapter_tag = "09 / 10"
    section_title = "批判性复盘 · 现代大模型改掉了原版哪四处设计？"
    category_label = "批判复盘 · 现代演进"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        h_old = cn_text("2017 原版 Transformer", font_size=19, color=ACCENT_CORAL, weight="BOLD").move_to([-4.35, 2.52, 0])
        h_new = cn_text("现代主流大模型方案", font_size=19, color=ACCENT_GREEN, weight="BOLD").move_to([-0.25, 2.52, 0])
        h_why = cn_text("解决的核心规模化痛点", font_size=19, color=ACCENT_GOLD, weight="BOLD").move_to([4.15, 2.52, 0])
        h_line = Line([-6.25, 2.22, 0], [6.25, 2.22, 0], stroke_width=1.6, color=PANEL_BORDER)

        self.play_synced(FadeIn(h_old, h_new, h_why), Create(h_line), run_time=0.8)

        rows_data = [
            (
                "Post-LN 残差归一化\n" + r"$\mathrm{LN}(x + \mathrm{Sub}(x))$",
                "Pre-LN + RMSNorm\n" + r"$x + \mathrm{Sub}(\mathrm{RMS}(x))$",
                r"消除深层残差主干梯度爆炸" + "\n" + r"摆脱脆弱的 $4000$ 步预热依赖",
                ACCENT_BLUE,
                2,
            ),
            (
                "输入端加法正弦编码\n" + r"$x + \mathrm{PE}_{pos}$",
                "RoPE 旋转位置编码\n" + r"乘性旋转每层 $Q,\, K$",
                "避免多层后位置与语义纠缠退化\n" + r"内积天然只依赖相对距离 $m - n$",
                ACCENT_GOLD,
                4,
            ),
            (
                "两层标准前馈网络\n" + r"$\mathrm{ReLU}$ 激活函数",
                "SwiGLU 门控前馈层\n三矩阵门控线性单元",
                "同等参数预算下显著提升\n事实知识存储密度与收敛效率",
                ACCENT_PURPLE,
                6,
            ),
            (
                "标准多头注意力 MHA\n全量 KV Cache 存储",
                "GQA / MLA +\nFlashAttention",
                "打破自回归推理 KV 显存带宽墙\n与 GPU HBM 硬件访存瓶颈",
                ACCENT_GREEN,
                7,
            ),
        ]

        ys = [1.55, 0.36, -0.83, -2.02]
        for y, (old_s, new_s, why_s, col, trigger_line) in zip(ys, rows_data):
            self.wait_until_line(trigger_line)
            row_bg = make_card(12.55, 1.00, fill_color=PANEL_BG, stroke_color=col, stroke_width=1.6, corner_radius=0.14)
            row_bg.move_to([0, y, 0])

            old_t = cn_text(old_s, font_size=16, color=TEXT_SECONDARY, max_width=3.35, align="center").move_to([-4.35, y, 0])
            arr = Arrow([-2.42, y, 0], [-1.88, y, 0], buff=0, color=col, stroke_width=2.8, max_tip_length_to_length_ratio=0.35)
            new_t = cn_text(new_s, font_size=16, color=col, weight="BOLD", max_width=3.35, align="center").move_to([-0.25, y, 0])
            sep = Line([1.68, y - 0.34, 0], [1.68, y + 0.34, 0], stroke_width=1.4, color=PANEL_BORDER)
            why_t = cn_text(why_s, font_size=15, color=TEXT_PRIMARY, max_width=4.35, align="center").move_to([4.15, y, 0])

            self.play_synced(
                FadeIn(row_bg, shift=UP * 0.10),
                FadeIn(old_t), GrowArrow(arr), FadeIn(new_t), Create(sep), FadeIn(why_t),
                run_time=0.9,
            )

        self.finish_sync()


# =============================================================================
# Scene 10: Architecture Branching — Encoder-Only / Decoder-Only / Enc-Dec
# =============================================================================
class S10BranchingNext(SyncedScene):
    seg_id = "s10_branching_next"
    chapter_tag = "10 / 10"
    section_title = "架构分岔路口 · 从 Transformer 到现代智能基座"
    category_label = "历史脉络 · 架构分岔"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        root_card = make_card(6.10, 0.90, stroke_color=ACCENT_GOLD, stroke_width=2.5).move_to([0, 2.25, 0])
        root_txt = cn_text("Transformer (2017) · 对称 Encoder-Decoder 原点", font_size=20, color=ACCENT_GOLD, weight="BOLD")
        root_txt.move_to(root_card)
        self.play_synced(FadeIn(root_card, root_txt, scale=0.96), run_time=0.8)

        branches = [
            (
                "Encoder-Only",
                "双向 Self-Attention · 掩码语言建模",
                "BERT / RoBERTa 家族",
                "双向全局上下文深层表征\n统领自然语言理解、检索与判别任务",
                ACCENT_PURPLE,
                -4.25,
                1,
            ),
            (
                "Decoder-Only ★",
                "因果掩码自回归 · Next-Token 预测",
                "GPT 系列 → 现代大模型与智能体",
                "极简生成接口统一理解、长链推理\n代码生成与多步环境交互决策",
                ACCENT_GOLD,
                0.0,
                2,
            ),
            (
                "Encoder-Decoder",
                "双向条件编码 + 交叉注意力解码",
                "T5 / BART 系列",
                "延续经典 Seq2Seq 双塔范式\n擅长机器翻译、摘要与跨模态条件生成",
                ACCENT_BLUE,
                4.25,
                4,
            ),
        ]

        for title_s, mech_s, fam_s, desc_s, col, x_pos, trig_line in branches:
            self.wait_until_line(trig_line)
            is_center = x_pos == 0.0
            card = make_card(
                3.85 if not is_center else 4.15,
                2.80 if not is_center else 3.00,
                stroke_color=col,
                stroke_width=3.0 if is_center else 1.8,
            ).move_to([x_pos, 0.02, 0])

            arr = Arrow(
                root_card.get_bottom() + RIGHT * (x_pos * 0.25),
                card.get_top(),
                buff=0.08,
                color=col,
                stroke_width=3.2 if is_center else 2.2,
                max_tip_length_to_length_ratio=0.18,
            )

            t1 = mono_text(title_s, font_size=21 if is_center else 19, color=col).move_to(card.get_top() + DOWN * 0.42)
            t2 = cn_text(mech_s, font_size=15, color=TEXT_MUTED, max_width=3.65).next_to(t1, DOWN, buff=0.18)
            t3 = cn_text(fam_s, font_size=18, color=TEXT_PRIMARY, weight="BOLD", max_width=3.65).next_to(t2, DOWN, buff=0.22)
            t4 = cn_text(desc_s, font_size=15, color=TEXT_SECONDARY, max_width=3.65, align="center").next_to(t3, DOWN, buff=0.22)

            self.play_synced(GrowArrow(arr), FadeIn(card, t1, t2, t3, t4, shift=UP * 0.16), run_time=0.9)

        self.wait_until_line(5)
        legacy = make_badge(
            "深远遗产：极简稠密矩阵乘法 + 动态软路由 = 可随算力无限扩展的通用计算骨架",
            color=ACCENT_GREEN,
            font_size=17,
            max_width=12.2,
        ).move_to([0, -2.02, 0])
        self.play_synced(FadeIn(legacy, shift=UP * 0.12), run_time=0.85)

        self.finish_sync()
