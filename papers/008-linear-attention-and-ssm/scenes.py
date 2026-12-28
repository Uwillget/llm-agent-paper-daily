#!/usr/bin/env python3
"""
Episode 008 — Transformers are RNNs: Fast Autoregressive Transformers with Linear Attention
(Katharopoulos, Vyas, Pappas & Fleuret, ICML 2020, arXiv:2006.16236)
+ Modern Sub-Quadratic Evolution: Gated Linear Attention (GLA), Mamba Selective SSM, DeltaNet & Hybrid Architectures.
6-Scene Public-Shareable Explainer Video with True LaTeX UI and Zero-Overlap Layouts.
"""

import numpy as np
from manim import (
    VGroup,
    Group,
    Text,
    Line,
    DashedLine,
    Arrow,
    CurvedArrow,
    Axes,
    Square,
    Rectangle,
    RoundedRectangle,
    FadeIn,
    FadeOut,
    Create,
    Write,
    GrowArrow,
    UP,
    DOWN,
    LEFT,
    RIGHT,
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
# Scene 01: Intro — Beyond FlashAttention: Breaking O(N^2) & Growing KV Cache
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 06"
    section_title = "跨越 FlashAttention · 彻底打破二次方算力与 KV 缓存天花板"
    category_label = "核心直觉 · 线性突破"
    style_color = ACCENT_BLUE

    def construct(self):
        top_rule = Line([-6.5, 3.46, 0], [6.5, 3.46, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge(
            "ICML 2020 · 线性注意力、Transformer-RNN 对偶与现代 SSM 演进",
            color=ACCENT_GOLD,
            font_size=17,
            max_width=11.2,
        ).move_to([0, 2.88, 0])

        main_title = Text(
            "Transformers are RNNs",
            font="Noto Sans CJK SC",
            font_size=46,
            weight="BOLD",
            color=TEXT_PRIMARY,
        ).move_to([0, 2.04, 0])

        sub_meta = cn_text(
            "Katharopoulos, Vyas, Pappas & Fleuret  ·  延伸演化 GLA / Mamba SSM / DeltaNet / Hybrid",
            font_size=17,
            color=ACCENT_BLUE,
            max_width=12.2,
        ).next_to(main_title, DOWN, buff=0.18)

        self.play_synced(FadeIn(top_rule), FadeIn(venue_badge, shift=DOWN * 0.14), run_time=0.6)
        self.play_synced(Write(main_title), FadeIn(sub_meta, shift=UP * 0.12), run_time=1.1)

        # Two remaining mathematical ceilings even after FlashAttention
        self.wait_until_line(1)
        c1 = make_card(5.85, 2.15, stroke_color=ACCENT_CORAL).move_to([-3.20, -0.30, 0])
        c1_h = cn_text(
            r"天花板一 · 训练算力仍是 $O(N^2 d)$",
            font_size=18,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=5.45,
        ).move_to(c1.get_top() + DOWN * 0.36)
        c1_eq = self.math_img(
            r"N \times 10 \;\Longrightarrow\; \mathrm{FLOPs} \times 100",
            height=0.42,
            color=TEXT_PRIMARY,
            max_width=5.2,
        ).move_to([-3.20, -0.34, 0])
        c1_sub = cn_text(
            "算子融合攻克了显存 IO，但总浮点计算量仍是二次方",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.45,
        ).move_to([-3.20, -1.00, 0])
        ceil1 = Group(c1, c1_h, c1_eq, c1_sub)
        self.play_synced(FadeIn(ceil1, shift=UP * 0.14), run_time=0.85)

        self.wait_until_line(2)
        c2 = make_card(5.85, 2.15, stroke_color=ACCENT_ORANGE).move_to([3.20, -0.30, 0])
        c2_h = cn_text(
            r"天花板二 · 解码 KV 缓存 $O(N)$ 膨胀",
            font_size=18,
            color=ACCENT_ORANGE,
            weight="BOLD",
            max_width=5.45,
        ).move_to(c2.get_top() + DOWN * 0.36)
        kv_blocks = VGroup(
            *[
                RoundedRectangle(
                    corner_radius=0.05,
                    width=0.44,
                    height=0.38,
                    fill_color=ACCENT_ORANGE,
                    fill_opacity=0.22 + 0.08 * i,
                    stroke_color=ACCENT_ORANGE,
                    stroke_width=1.4,
                )
                for i in range(8)
            ]
        ).arrange(RIGHT, buff=0.09).move_to([3.20, -0.32, 0])
        c2_sub = cn_text(
            "每生成一个新词，都必须读取并搬运前面全部历史 KV",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.45,
        ).move_to([3.20, -1.00, 0])
        ceil2 = Group(c2, c2_h, kv_blocks, c2_sub)
        self.play_synced(FadeIn(ceil2, shift=UP * 0.14), run_time=0.85)

        # Core question banner
        self.wait_until_line(3)
        q_pill = make_badge(
            r"核心追问：能否训练期像 Transformer 全并行，推理期像 RNN 仅占 $O(1)$ 恒定显存？",
            color=ACCENT_GOLD,
            font_size=16,
            max_width=12.1,
        ).move_to([0, -1.98, 0])
        self.play_synced(FadeIn(q_pill, shift=UP * 0.12), run_time=0.8)

        # Transition to hero duality formula & 3-pillar roadmap
        self.wait_until_line(4)
        title_grp = Group(venue_badge, main_title, sub_meta)
        hero_eq = self.math_img(
            r"\bigl(\phi(Q)\phi(K)^\top\bigr)V \;=\; \phi(Q)\bigl(\phi(K)^\top V\bigr)"
            r"\quad\Longleftrightarrow\quad S_i = S_{i-1} + \phi(K_i)V_i^\top",
            height=0.48,
            color=ACCENT_GREEN,
            max_width=12.2,
        ).move_to([0, 1.54, 0])

        self.play_synced(
            FadeOut(top_rule),
            FadeOut(ceil1),
            FadeOut(ceil2),
            FadeOut(q_pill),
            title_grp.animate.scale(0.68).move_to([0, 3.04, 0]),
            run_time=0.85,
        )
        self.play_synced(FadeIn(hero_eq, shift=UP * 0.10), run_time=0.85)

        pillars = [
            (
                "01",
                "核函数结合律",
                r"$\mathrm{sim}(q,k)=\phi(q)^\top\phi(k)$" + "\n" + r"重排括号：$O(N^2 d) \to O(N d^2)$",
                ACCENT_BLUE,
                5,
                0.0,
            ),
            (
                "02",
                "因果 RNN 对偶",
                r"前缀和状态 $S_i, Z_i$ 取代 KV 缓存" + "\n" + r"训练并行 · 解码恒定 $O(1)$ 显存",
                ACCENT_GOLD,
                5,
                3.4,
            ),
            (
                "03",
                "容量溢出与现代演化",
                "固定矩阵无遗忘导致检索退化\nGLA · Mamba · DeltaNet · Hybrid",
                ACCENT_PURPLE,
                6,
                0.0,
            ),
        ]
        xs = [-4.22, 0.0, 4.22]
        for xpos, (num, pt, pd, col, trig_line, trig_off) in zip(xs, pillars):
            self.wait_until_line(trig_line, offset=trig_off)
            card = make_card(3.92, 2.52, stroke_color=col).move_to([xpos, -0.78, 0])
            n_m = mono_text(num, font_size=24, color=col).move_to(
                card.get_top() + DOWN * 0.36 + LEFT * 1.44
            )
            pt_m = cn_text(
                pt, font_size=19, color=TEXT_PRIMARY, weight="BOLD", max_width=3.52
            ).move_to(card.get_center() + UP * 0.24)
            pd_m = cn_text(
                pd, font_size=15, color=TEXT_SECONDARY, max_width=3.56, align="center"
            ).move_to(card.get_center() + DOWN * 0.54)
            self.play_synced(FadeIn(Group(card, n_m, pt_m, pd_m), shift=UP * 0.18), run_time=0.75)

        self.finish_sync()


# =============================================================================
# Scene 02: First-Principles Kernel Trick & Matrix Associativity O(N^2 d) -> O(N d^2)
# =============================================================================
class S02AssociativityTrick(SyncedScene):
    seg_id = "s02_associativity_trick"
    chapter_tag = "02 / 06"
    section_title = "第一性原理 · 核函数分解与矩阵乘法结合律"
    category_label = "数学推导 · 结合律"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        # Top card: Generalized Attention Eq. (3) & Kernel Replacement
        top_card = make_card(12.40, 1.42, stroke_color=ACCENT_BLUE).move_to([0, 2.08, 0])
        gen_eq = self.math_img(
            r"V'_i \;=\; \frac{\sum_{j=1}^{N}\mathrm{sim}(Q_i, K_j)\,V_j}{\sum_{j=1}^{N}\mathrm{sim}(Q_i, K_j)}",
            height=0.92,
            color=TEXT_PRIMARY,
            max_width=5.4,
        ).move_to([-3.00, 2.08, 0])

        self.play_synced(FadeIn(top_card), FadeIn(gen_eq), run_time=0.85)

        self.wait_until_line(1)
        softmax_note = cn_text(
            r"标准 $\mathrm{Softmax}$：$\mathrm{sim}(q,k) = \exp\!\left(\frac{q^\top k}{\sqrt{d}}\right)$"
            + "\n"
            + r"无穷维指数核死锁 $Q, K$ → 必先算 $N\times N$ 矩阵！",
            font_size=15,
            color=ACCENT_CORAL,
            max_width=5.75,
        ).move_to([2.95, 2.08, 0])
        self.play_synced(FadeIn(softmax_note, shift=LEFT * 0.14), run_time=0.8)

        # Left Card: Standard Left-Associative Order (phi(Q) phi(K)^T) V -> O(N^2 d)
        self.wait_until_line(2)
        l_card = make_card(5.96, 2.86, stroke_color=ACCENT_CORAL).move_to([-3.22, -0.36, 0])
        l_head = cn_text(
            r"左结合（标准顺序）：先构造 $N\times N$ 大矩阵",
            font_size=16,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=5.55,
        ).move_to(l_card.get_top() + DOWN * 0.32)

        # Matrix blocks for (Q K^T) V
        q_l = Rectangle(width=0.46, height=1.08, fill_color=ACCENT_BLUE, fill_opacity=0.32, stroke_color=ACCENT_BLUE, stroke_width=1.6).move_to([-5.58, -0.18, 0])
        q_l_t = self.math_img(r"Q", height=0.26, color=ACCENT_BLUE).move_to(q_l)
        kt_l = Rectangle(width=1.08, height=0.46, fill_color=ACCENT_GOLD, fill_opacity=0.32, stroke_color=ACCENT_GOLD, stroke_width=1.6).move_to([-4.68, -0.18, 0])
        kt_l_t = self.math_img(r"K^\top", height=0.28, color=ACCENT_GOLD).move_to(kt_l)
        arr_l = Arrow([-4.04, -0.18, 0], [-3.54, -0.18, 0], buff=0.04, stroke_width=2.2, color=ACCENT_CORAL, max_tip_length_to_length_ratio=0.28)
        nn_mat = Square(side_length=1.10, fill_color=ACCENT_CORAL, fill_opacity=0.30, stroke_color=ACCENT_CORAL, stroke_width=2.2).move_to([-2.92, -0.18, 0])
        nn_t = self.math_img(r"N\times N", height=0.28, color=ACCENT_CORAL).move_to(nn_mat)
        times_l = self.math_img(r"\times", height=0.22, color=TEXT_SECONDARY).move_to([-2.12, -0.18, 0])
        v_l = Rectangle(width=0.46, height=1.08, fill_color=ACCENT_PURPLE, fill_opacity=0.32, stroke_color=ACCENT_PURPLE, stroke_width=1.6).move_to([-1.66, -0.18, 0])
        v_l_t = self.math_img(r"V", height=0.26, color=ACCENT_PURPLE).move_to(v_l)

        # Dimension annotations under blocks
        dim_l = cn_text(
            r"$(N\times d)\cdot(d\times N) \to (N\times N)$ 中间态巨大！",
            font_size=13,
            color=TEXT_MUTED,
            max_width=5.45,
        ).move_to([-3.22, -0.98, 0])
        eq_l = self.math_img(
            r"\bigl(\phi(Q)\,\phi(K)^\top\bigr)V \;\implies\; O(N^2 d)",
            height=0.42,
            color=ACCENT_CORAL,
            max_width=5.45,
        ).move_to([-3.22, -1.44, 0])

        self.play_synced(
            FadeIn(Group(l_card, l_head, q_l, q_l_t, kt_l, kt_l_t, arr_l, nn_mat, nn_t, times_l, v_l, v_l_t, dim_l, eq_l)),
            run_time=0.95,
        )

        # Kernel non-negativity insight & finite positive feature map replacement
        self.wait_until_line(4)
        kernel_note = cn_text(
            r"有限维正核替换：$\mathrm{sim}(q,k) = \phi(q)^\top \phi(k) > 0$"
            + "\n"
            + r"唯一约束为非负 → $Q$ 与 $K$ 彻底解耦！",
            font_size=15,
            color=ACCENT_GREEN,
            max_width=5.75,
        ).move_to([2.95, 2.08, 0])
        self.play_synced(FadeOut(softmax_note), FadeIn(kernel_note, shift=LEFT * 0.14), run_time=0.8)

        # Right Card: Right-Associative Trick phi(Q) (phi(K)^T V) -> O(N d^2)
        self.wait_until_line(5)
        r_card = make_card(5.96, 2.86, stroke_color=ACCENT_GREEN).move_to([3.22, -0.36, 0])
        r_head = cn_text(
            r"右结合（结合律重排）：先压出 $d\times d$ 键值矩阵！",
            font_size=16,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=5.55,
        ).move_to(r_card.get_top() + DOWN * 0.32)

        q_r = Rectangle(width=0.46, height=1.08, fill_color=ACCENT_BLUE, fill_opacity=0.35, stroke_color=ACCENT_BLUE, stroke_width=1.6).move_to([0.92, -0.18, 0])
        q_r_t = self.math_img(r"Q", height=0.26, color=ACCENT_BLUE).move_to(q_r)
        times_r = self.math_img(r"\times", height=0.22, color=TEXT_SECONDARY).move_to([1.42, -0.18, 0])
        kt_r = Rectangle(width=1.04, height=0.46, fill_color=ACCENT_GOLD, fill_opacity=0.35, stroke_color=ACCENT_GOLD, stroke_width=1.6).move_to([2.24, -0.18, 0])
        kt_r_t = self.math_img(r"K^\top", height=0.28, color=ACCENT_GOLD).move_to(kt_r)
        v_r = Rectangle(width=0.46, height=1.08, fill_color=ACCENT_PURPLE, fill_opacity=0.35, stroke_color=ACCENT_PURPLE, stroke_width=1.6).move_to([3.12, -0.18, 0])
        v_r_t = self.math_img(r"V", height=0.26, color=ACCENT_PURPLE).move_to(v_r)
        # Green highlight bracket around K^T V
        kv_box = RoundedRectangle(
            corner_radius=0.08,
            width=1.80,
            height=1.28,
            stroke_color=ACCENT_GREEN,
            stroke_width=1.8,
            fill_opacity=0.0,
        ).move_to([2.54, -0.18, 0])
        arr_r = Arrow([3.52, -0.18, 0], [4.18, -0.18, 0], buff=0.04, stroke_width=2.2, color=ACCENT_GREEN, max_tip_length_to_length_ratio=0.28)
        dd_mat = Square(side_length=0.64, fill_color=ACCENT_GREEN, fill_opacity=0.36, stroke_color=ACCENT_GREEN, stroke_width=2.2).move_to([4.72, -0.18, 0])
        dd_t = self.math_img(r"d\times d", height=0.26, color=ACCENT_GREEN).move_to(dd_mat)
        reuse_lbl = cn_text("一次压缩\n全局复用", font_size=12, color=ACCENT_GREEN, align="center").move_to([5.62, -0.18, 0])

        dim_r = cn_text(
            r"先算 $(d\times N)\cdot(N\times d) \to (d\times d)$，彻底消灭 $N\times N$！",
            font_size=13,
            color=TEXT_MUTED,
            max_width=5.55,
        ).move_to([3.22, -0.98, 0])
        eq_r = self.math_img(
            r"\phi(Q)\bigl(\phi(K)^\top V\bigr) \;\implies\; O(N d^2)",
            height=0.42,
            color=ACCENT_GREEN,
            max_width=5.45,
        ).move_to([3.22, -1.44, 0])

        self.play_synced(
            FadeIn(Group(r_card, r_head, q_r, q_r_t, times_r, kt_r, kt_r_t, v_r, v_r_t, kv_box, arr_r, dd_mat, dd_t, reuse_lbl, dim_r, eq_r)),
            run_time=1.0,
        )

        # Bottom speedup takeaway badge (strictly y >= -2.40)
        self.wait_until_line(6)
        gain_badge = make_badge(
            r"当序列 $N = 65{,}536,\; d = 64$ 时：$N \gg d$，理论算力与显存直降超过 $1{,}000\times$！",
            color=ACCENT_GOLD,
            font_size=15,
            max_width=12.2,
        ).move_to([0, -2.14, 0])
        self.play_synced(FadeIn(gain_badge, shift=UP * 0.12), run_time=0.8)

        self.finish_sync()


# =============================================================================
# Scene 03: Causal Prefix-Sum Recurrence & Transformer-RNN Duality
# =============================================================================
class S03CausalPrefixRnnDuality(SyncedScene):
    seg_id = "s03_causal_prefix_rnn_duality"
    chapter_tag = "03 / 06"
    section_title = "对偶定理 · 因果前缀和让 Transformer 变身恒定显存 RNN"
    category_label = "核心突破 · RNN 对偶"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Left Panel: Causal Prefix Sum Equations (Eq. 10-12)
        l_card = make_card(5.96, 4.46, stroke_color=ACCENT_BLUE).move_to([-3.22, 0.45, 0])
        l_head = cn_text(
            "因果前缀和递推（论文 Eq. 10–12）",
            font_size=18,
            color=ACCENT_BLUE,
            weight="BOLD",
            max_width=5.55,
        ).move_to(l_card.get_top() + DOWN * 0.34)
        l_sub = cn_text(
            r"自回归约束：位置 $i$ 仅看历史 $j \le i$，截断求和上限即可递推",
            font_size=13,
            color=TEXT_SECONDARY,
            max_width=5.55,
        ).move_to([-3.22, 1.84, 0])

        self.play_synced(FadeIn(l_card, l_head, l_sub), run_time=0.85)

        # S_i matrix state box (L2)
        self.wait_until_line(2)
        s_box = make_card(5.52, 0.94, stroke_color=ACCENT_GOLD, corner_radius=0.12).move_to([-3.22, 1.00, 0])
        s_eq = self.math_img(
            r"S_i = \sum_{j=1}^{i}\phi(K_j)V_j^\top = S_{i-1} + \phi(K_i)V_i^\top \;\in\; \mathbb{R}^{d\times d}",
            height=0.52,
            color=ACCENT_GOLD,
            max_width=5.20,
        ).move_to(s_box)
        self.play_synced(FadeIn(Group(s_box, s_eq), shift=UP * 0.12), run_time=0.85)

        # Z_i normalizer vector box (L3)
        self.wait_until_line(3)
        z_box = make_card(5.52, 0.80, stroke_color=ACCENT_BLUE, corner_radius=0.12).move_to([-3.22, -0.02, 0])
        z_eq = self.math_img(
            r"Z_i = \sum_{j=1}^{i}\phi(K_j) = Z_{i-1} + \phi(K_i) \;\in\; \mathbb{R}^{d}",
            height=0.46,
            color=ACCENT_BLUE,
            max_width=5.20,
        ).move_to(z_box)
        self.play_synced(FadeIn(Group(z_box, z_eq), shift=UP * 0.12), run_time=0.8)

        # V'_i readout equation box (L4)
        self.wait_until_line(4)
        v_box = make_card(5.52, 1.06, stroke_color=ACCENT_GREEN, corner_radius=0.12).move_to([-3.22, -1.10, 0])
        v_eq = self.math_img(
            r"V'_i \;=\; \frac{\phi(Q_i)^\top S_i}{\phi(Q_i)^\top Z_i} \quad (\text{No } N\times N \text{ Mask!})",
            height=0.72,
            color=ACCENT_GREEN,
            max_width=5.15,
        ).move_to(v_box)
        self.play_synced(FadeIn(Group(v_box, v_eq), shift=UP * 0.12), run_time=0.85)

        # Right Panel: Transformer as RNN Diagram + KV Cache vs Fixed State Comparison (L5-L6)
        self.wait_until_line(5)
        r_card = make_card(5.96, 4.46, stroke_color=ACCENT_PURPLE).move_to([3.22, 0.45, 0])
        r_head = cn_text(
            "对偶定理：任意因果 Transformer 皆为 RNN",
            font_size=18,
            color=ACCENT_PURPLE,
            weight="BOLD",
            max_width=5.55,
        ).move_to(r_card.get_top() + DOWN * 0.34)

        # RNN recurrent cell schematic
        state_box = RoundedRectangle(
            corner_radius=0.14,
            width=2.36,
            height=1.04,
            fill_color=ACCENT_GOLD,
            fill_opacity=0.18,
            stroke_color=ACCENT_GOLD,
            stroke_width=2.0,
        ).move_to([3.22, 1.02, 0])
        state_lbl = cn_text(
            r"固定隐状态 $(S_i, Z_i)$" + "\n" + r"体积恒定 $d\times d + d$",
            font_size=14,
            color=ACCENT_GOLD,
            align="center",
            max_width=2.20,
        ).move_to(state_box)

        # Self-loop arrow on top of state_box
        loop_arr = CurvedArrow(
            start_point=[3.96, 1.56, 0],
            end_point=[2.48, 1.56, 0],
            angle=1.35,
            color=ACCENT_GOLD,
            stroke_width=2.0,
        )
        loop_lbl = self.math_img(r"+\phi(K_i)V_i^\top", height=0.28, color=ACCENT_GOLD).move_to([3.22, 2.04, 0])

        in_lbl = self.math_img(r"x_i", height=0.30, color=ACCENT_BLUE).move_to([0.92, 1.02, 0])
        in_arr = Arrow([1.22, 1.02, 0], [2.00, 1.02, 0], buff=0.04, stroke_width=2.2, color=ACCENT_BLUE)
        out_arr = Arrow([4.44, 1.02, 0], [5.22, 1.02, 0], buff=0.04, stroke_width=2.2, color=ACCENT_GREEN)
        out_lbl = self.math_img(r"y_i", height=0.30, color=ACCENT_GREEN).move_to([5.52, 1.02, 0])

        self.play_synced(
            FadeIn(Group(r_card, r_head, state_box, state_lbl, in_lbl, out_lbl, loop_lbl)),
            GrowArrow(in_arr),
            GrowArrow(out_arr),
            Create(loop_arr),
            run_time=1.0,
        )

        # Bottom half of Right Panel: Growing O(N) KV Cache vs Constant O(1) State (L6)
        self.wait_until_line(6)
        div_r = DashedLine([0.48, 0.24, 0], [5.96, 0.24, 0], stroke_width=1.2, color=PANEL_BORDER)

        kv_lbl = cn_text(
            r"标准解码：KV 缓存随 $N$ 无限暴涨 $O(N)$",
            font_size=14,
            color=ACCENT_CORAL,
            max_width=5.45,
        ).move_to([3.22, -0.06, 0])
        kv_strip = VGroup(
            *[
                RoundedRectangle(
                    corner_radius=0.04,
                    width=0.44,
                    height=0.34,
                    fill_color=ACCENT_CORAL,
                    fill_opacity=0.22 + 0.08 * i,
                    stroke_color=ACCENT_CORAL,
                    stroke_width=1.4,
                )
                for i in range(9)
            ]
        ).arrange(RIGHT, buff=0.08).move_to([3.22, -0.48, 0])

        rnn_lbl = cn_text(
            r"线性注意力 RNN 解码：原地覆写 $S_i$，显存恒定 $O(1)$！",
            font_size=14,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=5.45,
        ).move_to([3.22, -0.96, 0])
        rnn_box = RoundedRectangle(
            corner_radius=0.06,
            width=1.35,
            height=0.42,
            fill_color=ACCENT_GREEN,
            fill_opacity=0.35,
            stroke_color=ACCENT_GREEN,
            stroke_width=2.0,
        ).move_to([3.22, -1.42, 0])
        rnn_box_t = self.math_img(r"S_i \in \mathbb{R}^{d\times d}", height=0.26, color=TEXT_PRIMARY).move_to(rnn_box)

        dual_badge = make_badge(
            r"鱼与熊掌兼得（Dual Form）：训练期全序列并行榨干 GPU  ｜  推理期恒定 $O(1)$ 显存、$O(d^2)$ 步耗！",
            color=ACCENT_GREEN,
            font_size=15,
            max_width=12.3,
        ).move_to([0, -2.14, 0])

        self.play_synced(
            FadeIn(Group(div_r, kv_lbl, kv_strip, rnn_lbl, rnn_box, rnn_box_t)),
            FadeIn(dual_badge, shift=UP * 0.12),
            run_time=0.95,
        )

        self.finish_sync()


# =============================================================================
# Scene 04: ELU+1 Positive Feature Map & Fused Constant-Memory Causal Gradient
# =============================================================================
class S04FeatureMapAndCustomGrad(SyncedScene):
    seg_id = "s04_feature_map_and_custom_grad"
    chapter_tag = "04 / 06"
    section_title = "工程钥匙 · ELU+1 正核映射与恒定显存因果反向传播"
    category_label = "算法与核函数"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        # Left Top Card: ELU+1 Feature Map + Live Curve Comparison vs ReLU
        f_card = make_card(5.96, 2.74, stroke_color=ACCENT_BLUE).move_to([-3.26, 1.44, 0])
        f_head = cn_text(
            r"钥匙一 · 正核特征映射 $\phi(x) = \mathrm{elu}(x)+1$（Eq. 7）",
            font_size=16,
            color=ACCENT_BLUE,
            weight="BOLD",
            max_width=5.56,
        ).move_to(f_card.get_top() + DOWN * 0.30)

        self.play_synced(FadeIn(f_card, f_head), run_time=0.75)

        self.wait_until_line(2)
        f_eq = self.math_img(
            r"\phi(x) = \mathrm{elu}(x)+1 = \begin{cases} x+1, & x>0 \\ e^x, & x\le 0 \end{cases}",
            height=0.60,
            color=ACCENT_GOLD,
            max_width=5.35,
        ).move_to([-3.26, 2.02, 0])

        axes = Axes(
            x_range=[-3.0, 2.2, 1.0],
            y_range=[-0.2, 3.2, 1.0],
            x_length=4.55,
            y_length=1.24,
            axis_config={"color": TEXT_MUTED, "stroke_width": 1.4, "include_tip": False},
        ).move_to([-3.55, 0.90, 0])

        relu_curve = axes.plot(lambda x: max(0.0, x), x_range=[-3.0, 2.2], color=ACCENT_CORAL, stroke_width=2.2)
        elu1_curve = axes.plot(
            lambda x: (x + 1.0) if x > 0 else float(np.exp(x)),
            x_range=[-3.0, 2.2],
            color=ACCENT_GREEN,
            stroke_width=3.0,
        )
        zero_line = DashedLine(
            axes.c2p(-3.0, 0.0), axes.c2p(2.2, 0.0), color=PANEL_BORDER, stroke_width=1.2
        )
        leg_elu = cn_text(r"$\mathrm{elu}(x)+1 > 0$", font_size=13, color=ACCENT_GREEN).move_to([-1.20, 1.36, 0])
        leg_relu = cn_text(r"$\mathrm{ReLU}$ ($x<0$ 死区)", font_size=12, color=ACCENT_CORAL).move_to([-1.25, 0.62, 0])

        self.play_synced(FadeIn(f_eq), FadeIn(axes, zero_line), Create(relu_curve), Create(elu1_curve), run_time=1.0)

        self.wait_until_line(3)
        f_bullets = cn_text(
            r"严格正值保分母不发散 · 负半轴保留平滑梯度 · 维度 $d$ 零膨胀！",
            font_size=13,
            color=ACCENT_GREEN,
            max_width=5.55,
        ).move_to([-3.26, 0.28, 0])
        self.play_synced(FadeIn(leg_elu, leg_relu, f_bullets), run_time=0.75)

        # Left Bottom Card: Custom Streaming Gradient Avoiding O(N d^2) Memory Explosion
        self.wait_until_line(4)
        g_card = make_card(5.96, 2.22, stroke_color=ACCENT_CORAL).move_to([-3.26, -1.24, 0])
        g_head = cn_text(
            r"钥匙二 · 消灭 $O(N d^2)$ 显存爆炸的双向流式梯度",
            font_size=16,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=5.56,
        ).move_to(g_card.get_top() + DOWN * 0.30)
        g_warn = cn_text(
            r"• 朴素自动微分：前向缓存全部 $N$ 份 $S_i \in \mathbb{R}^{d\times d}$ → 显存爆成 $O(N d^2)$！",
            font_size=13,
            color=ACCENT_CORAL,
            max_width=5.55,
        ).move_to([-3.26, -0.96, 0])
        self.play_synced(FadeIn(Group(g_card, g_head, g_warn), shift=UP * 0.12), run_time=0.85)

        # Right Half: Original Paper Algorithm 1 (high-DPI crisp crop)
        self.wait_until_line(5)
        alg1_frame = make_paper_frame(
            self.assets_dir / "alg1_causal_grad.png",
            caption="原论文第五页 Algorithm 1：因果线性注意力前向与恒定显存反向传播",
            max_width=5.75,
            max_height=4.05,
            border_color=ACCENT_GOLD,
        )
        alg1_frame.next_to([3.20, 2.86, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(alg1_frame, shift=LEFT * 0.16), run_time=0.9)

        self.wait_until_line(6)
        g_sol = cn_text(
            r"• 正向 $1\to N$ 流式重算 $S_i$ 求 $\nabla_{\phi(Q_i)}\mathcal{L} = G_i S_i^\top$"
            + "\n"
            + r"• 反向 $N\to 1$ 后缀累加 $\sum_{j=i}^N \phi(Q_j)G_j^\top$ 求 $\nabla K, \nabla V$（BPTT）"
            + "\n"
            + r"• 仅 ~200 行 CUDA 核函数 → 显存彻底压回严格 $O(N d)$！",
            font_size=13,
            color=ACCENT_GREEN,
            max_width=5.55,
        ).move_to([-3.26, -1.72, 0])
        alg_pill = make_badge(
            r"前向/反向全程仅维护单块 $d\times d$ 累加器，零中间态实例化！",
            color=ACCENT_GREEN,
            font_size=14,
            max_width=5.88,
        ).move_to([3.20, -2.14, 0])
        self.play_synced(FadeIn(g_sol, shift=UP * 0.10), FadeIn(alg_pill, shift=UP * 0.10), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 05: Original Paper Experiments — Figure 1, Table 4 (4462x), Table 3
# =============================================================================
class S05PaperExperiments(SyncedScene):
    seg_id = "s05_paper_experiments"
    chapter_tag = "05 / 06"
    section_title = "原文实验精读 · 线性显存扩展与最高 4462 倍自回归提速"
    category_label = "原文图表 · 实测战绩"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Stage A: Original Figure 1 (Time & GPU Memory Scaling up to 2^16 = 65,536)
        fig1_frame = make_paper_frame(
            self.assets_dir / "fig1_scaling_time_mem.png",
            caption="原论文 Figure 1：GTX 1080 Ti (11GB) 上前反向耗时（左）与 GPU 显存占用（右）随序列长度扩展曲线",
            max_width=11.6,
            max_height=2.22,
            border_color=ACCENT_BLUE,
        )
        fig1_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(fig1_frame, shift=DOWN * 0.12), run_time=0.9)

        self.wait_until_line(1)
        a_left = make_card(5.92, 2.02, stroke_color=ACCENT_CORAL).move_to([-3.22, -1.24, 0])
        a_l_h = cn_text(
            "传统基线：二次方暴涨迅速显存溢出",
            font_size=17,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=5.5,
        ).move_to(a_left.get_top() + DOWN * 0.34)
        a_l_b = cn_text(
            r"• 标准 $\mathrm{Softmax}$：时间与显存陡峭二次方上升，$N=4{,}096\ (2^{12})$ 即 OOM"
            + "\n"
            + r"• Reformer ($\mathrm{lsh}\text{-}4/8$)：多轮哈希开销高，止步于 $N=16{,}384\ (2^{14})$",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.5,
        ).move_to([-3.22, -1.44, 0])
        stage_a_l = Group(a_left, a_l_h, a_l_b)
        self.play_synced(FadeIn(stage_a_l, shift=UP * 0.12), run_time=0.85)

        self.wait_until_line(2)
        a_right = make_card(5.92, 2.02, stroke_color=ACCENT_GREEN).move_to([3.22, -1.24, 0])
        a_r_h = cn_text(
            "Linear Attention：全程笔直斜线领跑",
            font_size=17,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=5.5,
        ).move_to(a_right.get_top() + DOWN * 0.34)
        a_r_b = cn_text(
            r"• 耗时与显存严格呈斜率 $1$ 的线性增长，一路无压力扩展至 $N=65{,}536\ (2^{16})$"
            + "\n"
            + "• 在全部测试长度区间同时实现最低延迟与最小显存占用！",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.5,
        ).move_to([3.22, -1.44, 0])
        stage_a_r = Group(a_right, a_r_h, a_r_b)
        self.play_synced(FadeIn(stage_a_r, shift=UP * 0.12), run_time=0.85)

        # Stage B: Transition cleanly to Table 4 (MNIST & CIFAR-10 Throughput) + Table 3 (WSJ Speech)
        self.wait_until_line(3)
        table4_frame = make_paper_frame(
            self.assets_dir / "table4_image_gen_throughput.png",
            caption="原论文附录 Table 4：MNIST (784 px) 与 CIFAR-10 (3072 px) 自回归图像生成吞吐量对比（含 KV 缓存 Stateful-softmax）",
            max_width=11.8,
            max_height=2.08,
            border_color=ACCENT_GOLD,
        )
        table4_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)

        self.play_synced(FadeOut(fig1_frame), FadeOut(stage_a_l), FadeOut(stage_a_r), run_time=0.65)
        self.play_synced(FadeIn(table4_frame, shift=DOWN * 0.12), run_time=0.85)

        # Bottom Left: Image generation highlights (L4, L5, L6)
        b_left = make_card(5.96, 2.26, stroke_color=ACCENT_GREEN).move_to([-3.22, -1.16, 0])
        b_l_h = cn_text(
            "自回归像素生成：恒定状态带来千倍吞吐飞跃",
            font_size=16,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=5.56,
        ).move_to(b_left.get_top() + DOWN * 0.30)

        self.wait_until_line(4)
        b_l_1 = cn_text(
            r"• MNIST ($784\ \mathrm{px}$)：Bits/dim $0.644$ 逼近 Softmax，$142.8\ \mathrm{img/s}$ ($\mathbf{317\times}$)",
            font_size=13,
            color=TEXT_PRIMARY,
            max_width=5.56,
        ).move_to([-3.22, -0.84, 0])
        self.play_synced(FadeIn(Group(b_left, b_l_h, b_l_1), shift=UP * 0.10), run_time=0.8)

        self.wait_until_line(5)
        b_l_2 = cn_text(
            r"• CIFAR-10 ($3072\ \mathrm{px}$)：7 天多跑 $3\times$ 轮次反超画质 ($3.40$)，速度 $\mathbf{4{,}462\times}$！",
            font_size=13,
            color=ACCENT_GOLD,
            max_width=5.56,
        ).move_to([-3.22, -1.36, 0])
        self.play_synced(FadeIn(b_l_2, shift=UP * 0.10), run_time=0.75)

        self.wait_until_line(6)
        b_l_3 = cn_text(
            r"• 对比开启完整 KV 缓存的 Stateful-softmax ($0.32$)，依然快出 $\mathbf{55.8\times}$！",
            font_size=13,
            color=ACCENT_GREEN,
            max_width=5.56,
        ).move_to([-3.22, -1.88, 0])
        self.play_synced(FadeIn(b_l_3, shift=UP * 0.10), run_time=0.75)

        # Bottom Right: Original Table 3 (WSJ Speech Recognition) — Reveals Accuracy Gap!
        self.wait_until_line(7)
        t3_frame = make_paper_frame(
            self.assets_dir / "table3_wsj_speech.png",
            caption="原论文 Table 3 (WSJ 语音)：训练快 3.3×，但 PER 8.08 明显落后 Softmax 5.12！",
            max_width=5.82,
            max_height=1.74,
            border_color=ACCENT_CORAL,
        ).move_to([3.24, -1.14, 0])
        self.play_synced(FadeIn(t3_frame, shift=LEFT * 0.14), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 06: Critique (Memory Capacity Overflow) -> GLA, Mamba SSM, DeltaNet & Hybrid
# =============================================================================
class S06MemoryBottleneckToMamba(SyncedScene):
    seg_id = "s06_memory_bottleneck_to_mamba"
    chapter_tag = "06 / 06"
    section_title = "批判与现代演化 · 从记忆溢出到门控遗忘、Mamba SSM 与混合架构"
    category_label = "现代演进 · SSM 与混合"
    style_color = ACCENT_PURPLE

    def construct(self):
        self.add_header()

        # Top Critique Card: Pure Additive State Overflow Bottleneck (L0-L2)
        crit_card = make_card(12.40, 1.66, stroke_color=ACCENT_CORAL).move_to([0, 1.98, 0])
        crit_head = cn_text(
            r"致命短板：无遗忘纯加法状态 $S_t = S_{t-1} + \phi(K_t)V_t^\top$ 的记忆容量溢出危机",
            font_size=17,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=11.8,
        ).move_to(crit_card.get_top() + DOWN * 0.30)
        self.play_synced(FadeIn(crit_card, crit_head), run_time=0.8)

        # Visual overflowing d x d matrix box (left) + capacity explanation (right)
        self.wait_until_line(1)
        ov_box = RoundedRectangle(
            corner_radius=0.10,
            width=1.78,
            height=0.88,
            fill_color=ACCENT_CORAL,
            fill_opacity=0.14,
            stroke_color=ACCENT_CORAL,
            stroke_width=2.0,
        ).move_to([-4.85, 1.68, 0])
        ov_bars = VGroup(
            *[
                Line(
                    [-5.55, 1.38 + 0.12 * i, 0],
                    [-4.15, 1.38 + 0.12 * i, 0],
                    stroke_width=3.2,
                    color=[ACCENT_BLUE, ACCENT_GOLD, ACCENT_PURPLE, ACCENT_ORANGE, ACCENT_CORAL, ACCENT_CORAL][i],
                    stroke_opacity=0.85,
                )
                for i in range(6)
            ]
        )
        ov_tag = cn_text(r"$d\times d$ 过载串扰!", font_size=12, color=ACCENT_CORAL, weight="BOLD").move_to([-2.92, 1.68, 0])
        crit_body = cn_text(
            r"• 秩上限约束：固定 $d\times d$ 矩阵最多无冲突容纳约 $d$ 组正交键值对，永不遗忘也永不擦除"
            + "\n"
            + r"• 序列一长新旧外积剧烈叠加干扰 → 联想回忆（Associative Recall）与大海捞针（NIAH）崩塌！",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=7.85,
        ).move_to([2.05, 1.68, 0])
        self.play_synced(FadeIn(Group(ov_box, ov_bars, ov_tag, crit_body), shift=UP * 0.10), run_time=0.95)

        # 2x2 Modern Evolution Grid (strictly y in [-2.30, +0.88])
        # Card 1: Gated Linear Attention (L4)
        self.wait_until_line(4)
        e1 = make_card(6.05, 1.46, stroke_color=ACCENT_BLUE).move_to([-3.18, 0.16, 0])
        e1_h = cn_text(
            "① 门控线性注意力 GLA · 选择性遗忘",
            font_size=16,
            color=ACCENT_BLUE,
            weight="BOLD",
            max_width=5.65,
        ).move_to(e1.get_top() + DOWN * 0.26)
        e1_eq = self.math_img(
            r"S_t \;=\; G_t \odot S_{t-1} + k_t v_t^\top",
            height=0.34,
            color=ACCENT_BLUE,
            max_width=5.4,
        ).move_to([-3.18, 0.14, 0])
        e1_d = cn_text(
            "数据依赖衰减门动态冲刷过期噪音 · 分块并行榨干 Tensor Core",
            font_size=13,
            color=TEXT_SECONDARY,
            max_width=5.65,
        ).move_to([-3.18, -0.34, 0])
        self.play_synced(FadeIn(Group(e1, e1_h, e1_eq, e1_d), shift=UP * 0.12), run_time=0.85)

        # Card 2: Mamba / Mamba-2 Selective SSM (L5)
        self.wait_until_line(5)
        e2 = make_card(6.05, 1.46, stroke_color=ACCENT_GOLD).move_to([3.18, 0.16, 0])
        e2_h = cn_text(
            "② Mamba / Mamba-2 · 选择性状态空间 SSM",
            font_size=16,
            color=ACCENT_GOLD,
            weight="BOLD",
            max_width=5.65,
        ).move_to(e2.get_top() + DOWN * 0.26)
        e2_eq = self.math_img(
            r"h_t = \bar{A}(\Delta_t)h_{t-1} + \bar{B}(\Delta_t)x_t \;\cong\; a_t S_{t-1} + k_t v_t^\top",
            height=0.33,
            color=ACCENT_GOLD,
            max_width=5.65,
        ).move_to([3.18, 0.14, 0])
        e2_d = cn_text(
            "输入选择性离散步长 · Mamba-2 SSD 证明与标量门控线性注意力同构",
            font_size=13,
            color=TEXT_SECONDARY,
            max_width=5.65,
        ).move_to([3.18, -0.34, 0])
        self.play_synced(FadeIn(Group(e2, e2_h, e2_eq, e2_d), shift=UP * 0.12), run_time=0.85)

        # Card 3: DeltaNet / Gated DeltaNet (L6)
        self.wait_until_line(6)
        e3 = make_card(6.05, 1.56, stroke_color=ACCENT_PURPLE).move_to([-3.18, -1.52, 0])
        e3_h = cn_text(
            "③ DeltaNet · 误差修正精准覆写规则",
            font_size=16,
            color=ACCENT_PURPLE,
            weight="BOLD",
            max_width=5.65,
        ).move_to(e3.get_top() + DOWN * 0.26)
        e3_eq = self.math_img(
            r"S_t = \alpha_t S_{t-1}\bigl(I - \beta_t k_t k_t^\top\bigr) + \beta_t v_t k_t^\top",
            height=0.36,
            color=ACCENT_PURPLE,
            max_width=5.65,
        ).move_to([-3.18, -1.50, 0])
        e3_d = cn_text(
            "写入新值前先减去旧键预测，实现按 key 定向精准擦除与更新",
            font_size=13,
            color=TEXT_SECONDARY,
            max_width=5.65,
        ).move_to([-3.18, -2.04, 0])
        self.play_synced(FadeIn(Group(e3, e3_h, e3_eq, e3_d), shift=UP * 0.12), run_time=0.85)

        # Card 4: Hybrid Transformer-SSM Consensus (L7)
        self.wait_until_line(7)
        e4 = make_card(6.05, 1.56, stroke_color=ACCENT_GREEN).move_to([3.18, -1.52, 0])
        e4_h = cn_text(
            "④ 工业界共识 · Hybrid 混合注意力-SSM",
            font_size=16,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=5.65,
        ).move_to(e4.get_top() + DOWN * 0.26)

        # Mini Hybrid Stack Diagram: 3:1 Linear/SSM + Full Softmax Attention anchor
        layer_specs = [
            ("SSM", ACCENT_BLUE),
            ("SSM", ACCENT_BLUE),
            ("SSM", ACCENT_BLUE),
            ("Full", ACCENT_GREEN),
            ("SSM", ACCENT_BLUE),
            ("SSM", ACCENT_BLUE),
            ("SSM", ACCENT_BLUE),
            ("Full", ACCENT_GREEN),
        ]
        layer_boxes = Group()
        for idx_l, (lbl_l, col_l) in enumerate(layer_specs):
            bx = RoundedRectangle(
                corner_radius=0.05,
                width=0.60,
                height=0.36,
                fill_color=col_l,
                fill_opacity=0.28 if lbl_l == "SSM" else 0.55,
                stroke_color=col_l,
                stroke_width=1.5 if lbl_l == "SSM" else 2.2,
            ).move_to([0.78 + idx_l * 0.68, -1.48, 0])
            bt = mono_text(lbl_l, font_size=12, color=TEXT_PRIMARY).move_to(bx)
            layer_boxes.add(Group(bx, bt))

        e4_d = cn_text(
            "Jamba / MiniMax-01 / Qwen3-Next：线性层换极速 + 少量全注意力无损捞针",
            font_size=13,
            color=ACCENT_GREEN,
            max_width=5.65,
        ).move_to([3.18, -2.04, 0])
        self.play_synced(FadeIn(Group(e4, e4_h, layer_boxes, e4_d), shift=UP * 0.12), run_time=0.9)

        self.finish_sync()
