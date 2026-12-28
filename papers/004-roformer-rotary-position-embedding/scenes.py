#!/usr/bin/env python3
"""
Episode 004 — RoFormer: Enhanced Transformer with Rotary Position Embedding (Su et al., 2021)
7-Scene Public-Shareable Explainer Video with True LaTeX Subtitles/UI and Zero-Overlap Layouts.
"""

import math
import numpy as np
from manim import (
    VGroup,
    Group,
    Text,
    Line,
    Arrow,
    Circle,
    Arc,
    RoundedRectangle,
    ValueTracker,
    always_redraw,
    FadeIn,
    FadeOut,
    Create,
    Write,
    GrowArrow,
    LaggedStart,
    UP,
    DOWN,
    LEFT,
    RIGHT,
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
# Scene 01: Intro — Why Every Modern LLM Adopted RoPE
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 07"
    section_title = "现代大模型的时空标配 · 旋转位置编码 RoPE"
    category_label = "核心直觉 · 位置几何"
    style_color = ACCENT_BLUE

    def construct(self):
        top_rule = Line([-6.5, 3.45, 0], [6.5, 3.45, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge("RoFormer (2021) · 现代主流大模型标准位置编码", color=ACCENT_GOLD, font_size=18)
        venue_badge.move_to([0, 2.82, 0])

        main_title = Text(
            "Rotary Position Embedding (RoPE)",
            font="Noto Sans CJK SC",
            font_size=48,
            weight="BOLD",
            color=TEXT_PRIMARY,
        ).move_to([0, 1.94, 0])

        sub_meta = cn_text(
            "Jianlin Su et al.  ·  arXiv:2104.09864  ·  Adopted by Llama / Qwen / Mistral / DeepSeek",
            font_size=18,
            color=ACCENT_BLUE,
        ).next_to(main_title, DOWN, buff=0.20)

        self.play_synced(FadeIn(top_rule), FadeIn(venue_badge, shift=DOWN * 0.15), run_time=0.6)
        self.play_synced(Write(main_title), FadeIn(sub_meta, shift=UP * 0.12), run_time=1.1)

        # Paradigm shift badge: Additive x+p -> Multiplicative Complex Rotation q * e^(i m theta)
        self.wait_until_line(1)
        shift_eq = self.math_img(
            r"\text{Additive:}\ \mathbf{x}_m + \mathbf{p}_m \quad \Longrightarrow \quad \text{Multiplicative Rotation:}\ (\mathbf{W}_q \mathbf{x}_m)\, e^{i m \theta}",
            height=0.52, color=ACCENT_GOLD, max_width=11.0,
        ).move_to([0, 0.36, 0])
        self.play_synced(FadeIn(shift_eq, shift=UP * 0.12), run_time=0.9)

        self.wait_until_line(3)
        title_grp = Group(venue_badge, main_title, sub_meta)
        self.play_synced(
            FadeOut(top_rule),
            title_grp.animate.scale(0.68).move_to([0, 3.05, 0]),
            shift_eq.animate.scale(0.86).move_to([0, 1.50, 0]),
            run_time=0.85,
        )

        q_specs = [
            ("01", "加法编码的交叉污染", r"为什么 $x_m + p_m$ 在点积展开后" + "\n会混淆语义与相对距离？", ACCENT_CORAL, 4),
            ("02", "复平面第一性原理推导", r"如何从 $\langle f_q, f_k \rangle = g(m-n)$" + "\n" + r"唯一解出欧拉旋转 $e^{i m \theta}$？", ACCENT_GOLD, 5),
            ("03", "远程衰减与百万外推", "阿贝尔变换衰减上界与\nNTK / YaRN 长上下文几何", ACCENT_GREEN, 6),
        ]
        xs = [-4.22, 0.0, 4.22]
        for xpos, (num, qt, qd, col, trig) in zip(xs, q_specs):
            self.wait_until_line(trig)
            c = make_card(3.92, 2.42, stroke_color=col).move_to([xpos, -0.78, 0])
            n_m = mono_text(num, font_size=25, color=col).move_to(c.get_top() + DOWN * 0.38 + LEFT * 1.42)
            qt_m = cn_text(qt, font_size=20, color=TEXT_PRIMARY, weight="BOLD", max_width=3.52).move_to(c.get_center() + UP * 0.22)
            qd_m = cn_text(qd, font_size=16, color=TEXT_SECONDARY, max_width=3.52, align="center").move_to(c.get_center() + DOWN * 0.56)
            self.play_synced(FadeIn(Group(c, n_m, qt_m, qd_m), shift=UP * 0.20), run_time=0.75)

        self.finish_sync()


# =============================================================================
# Scene 02: Flaw of Additive PE & The First-Principles Functional Equation
# =============================================================================
class S02AdditiveFlawAndGoal(SyncedScene):
    seg_id = "s02_additive_flaw_and_goal"
    chapter_tag = "02 / 07"
    section_title = "加法编码的困境 · 第一性原理目标方程的建立"
    category_label = "核心直觉 · 问题形式化"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        # Top Card: Equation (6) 4-term cross-contamination expansion
        top_card = make_card(12.3, 2.42, stroke_color=ACCENT_CORAL).move_to([0, 1.46, 0])
        t_head = cn_text(r"传统加法位置编码 $\tilde{x}_m = x_m + p_m$ 的四项交叉展开（原文公式 6）", font_size=19, color=ACCENT_CORAL, weight="BOLD")
        t_head.move_to(top_card.get_top() + DOWN * 0.36)

        eq6 = self.math_img(
            r"\mathbf{q}_m^\top \mathbf{k}_n = \underbrace{\mathbf{x}_m^\top \mathbf{W}_q^\top \mathbf{W}_k \mathbf{x}_n}_{\text{content-content}} "
            r"+ \underbrace{\mathbf{x}_m^\top \mathbf{W}_q^\top \mathbf{W}_k \mathbf{p}_n + \mathbf{p}_m^\top \mathbf{W}_q^\top \mathbf{W}_k \mathbf{x}_n}_{\text{content-position entanglement}} "
            r"+ \underbrace{\mathbf{p}_m^\top \mathbf{W}_q^\top \mathbf{W}_k \mathbf{p}_n}_{\text{absolute pos-pos}}",
            height=0.74, color=TEXT_PRIMARY, max_width=11.6,
        ).move_to([0, 1.38, 0])

        flaw_note = cn_text(
            r"弊端：词义与绝对位置耦合在同一投影矩阵中，无纯粹 $(m-n)$；而硬加偏置 $b_{m-n}$ 又破坏标准内积结构（不兼容线性注意力）",
            font_size=15, color=TEXT_SECONDARY, max_width=11.7,
        ).move_to([0, 0.56, 0])

        self.play_synced(FadeIn(top_card, t_head), run_time=0.6)
        self.wait_until_line(2)
        self.play_synced(FadeIn(eq6, shift=UP * 0.10), run_time=0.9)
        self.wait_until_line(4)
        self.play_synced(FadeIn(flaw_note), run_time=0.75)

        # Bottom Hero Card: Equation (11) Functional Equation!
        self.wait_until_line(6)
        goal_card = make_card(12.3, 2.30, stroke_color=ACCENT_GOLD, stroke_width=2.5).move_to([0, -1.16, 0])
        g_head = cn_text("苏剑林的第一性原理泛函方程（原文公式 11）", font_size=20, color=ACCENT_GOLD, weight="BOLD")
        g_head.move_to(goal_card.get_top() + DOWN * 0.38)

        eq11 = self.math_img(
            r"\left\langle f_q(\mathbf{x}_m,\, m),\; f_k(\mathbf{x}_n,\, n) \right\rangle \;=\; g(\mathbf{x}_m,\, \mathbf{x}_n,\, m - n)",
            height=0.66, color=ACCENT_GOLD, max_width=10.8,
        ).move_to([0, -1.15, 0])

        g_sub = cn_text(
            r"单侧独立编码绝对坐标 $m$ 与 $n$  $\Longrightarrow$  双侧标准内积自动只剩相对距离 $(m - n)$！",
            font_size=16, color=ACCENT_GREEN, weight="BOLD", max_width=11.2,
        ).move_to([0, -1.92, 0])

        self.play_synced(FadeIn(goal_card, g_head), run_time=0.65)
        self.wait_until_line(7)
        self.play_synced(FadeIn(eq11, scale=0.96), run_time=0.85)
        self.wait_until_line(8)
        self.play_synced(FadeIn(g_sub, shift=UP * 0.1), run_time=0.7)

        self.finish_sync()


# =============================================================================
# Scene 03: 2D Complex Plane Polar Derivation & Animated Relative Angle Cancellation
# =============================================================================
class S03ComplexPlaneDerivation(SyncedScene):
    seg_id = "s03_complex_plane_derivation"
    chapter_tag = "03 / 07"
    section_title = "复平面极坐标推导 · 唯一涌现的欧拉旋转解"
    category_label = "核心直觉 · 数学推导"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        # Left Panel: Step-by-step Polar Derivation (Equations 23 -> 33)
        l_card = make_card(6.35, 4.88, stroke_color=ACCENT_PURPLE).move_to([-2.98, 0.24, 0])
        l_head = cn_text(r"二维复平面极坐标求解 ($d = 2$)", font_size=20, color=ACCENT_PURPLE, weight="BOLD")
        l_head.move_to(l_card.get_top() + DOWN * 0.38)

        s1 = self.math_img(r"\langle \mathbf{q}_m, \mathbf{k}_n \rangle = \mathrm{Re}\!\left[q_m k_n^*\right],\quad f(x, m) = R(x,m)\, e^{i\Theta(x,m)}", height=0.44, color=TEXT_PRIMARY, max_width=5.85).move_to([-2.98, 1.48, 0])
        s2 = cn_text(r"① 径向约束（令 $m=n$）：$R_q(x_m, m) = \|q\|$" + "\n   模长严格守恒 ⇒ 几何上必然是正交旋转！", font_size=15, color=ACCENT_BLUE, max_width=5.8).move_to([-2.98, 0.62, 0])
        s3 = cn_text(r"② 角向约束（令 $n=m+1$）：$\phi(m+1)-\phi(m) = \theta$" + "\n" + r"   等差相位递推 ⇒ $\phi(m) = m\theta$", font_size=15, color=ACCENT_GOLD, max_width=5.8).move_to([-2.98, -0.32, 0])
        s4 = self.math_img(
            r"f_q(\mathbf{x}_m, m) = (\mathbf{W}_q \mathbf{x}_m) e^{im\theta},\quad \mathrm{Re}\!\left[q k^* e^{i(m-n)\theta}\right]",
            height=0.48, color=ACCENT_GREEN, max_width=5.85,
        ).move_to([-2.98, -1.42, 0])

        self.play_synced(FadeIn(l_card, l_head), run_time=0.6)
        self.wait_until_line(1)
        self.play_synced(FadeIn(s1), run_time=0.8)
        self.wait_until_line(3)
        self.play_synced(FadeIn(s2, shift=RIGHT * 0.12), run_time=0.8)
        self.wait_until_line(5)
        self.play_synced(FadeIn(s3, shift=RIGHT * 0.12), run_time=0.8)
        self.wait_until_line(6)
        self.play_synced(FadeIn(s4, scale=0.96), run_time=0.8)

        # Right Panel: Live Animated Complex Plane Rigid Shift Invariance!
        # Shifting both m and n by +Delta rotates q_m and k_n together as a rigid body -> angle between them (m-n)theta stays CONSTANT!
        r_card = make_card(5.55, 4.88, stroke_color=ACCENT_GOLD).move_to([3.40, 0.24, 0])
        r_head = cn_text("几何奇观：整体平移 = 刚体同步旋转", font_size=19, color=ACCENT_GOLD, weight="BOLD")
        r_head.move_to(r_card.get_top() + DOWN * 0.38)

        cc = np.array([3.40, 0.32, 0.0])
        axes_h = Line(cc + LEFT * 1.65, cc + RIGHT * 1.65, stroke_width=1.2, color=PANEL_BORDER)
        axes_v = Line(cc + DOWN * 1.65, cc + UP * 1.65, stroke_width=1.2, color=PANEL_BORDER)
        unit_c = Circle(radius=1.35, stroke_color=PANEL_BORDER, stroke_width=2.0).move_to(cc)

        offset_tracker = ValueTracker(0.0)
        base_q_ang = 0.35
        base_k_ang = 1.35  # relative angle difference = 1.00 rad = CONSTANT!

        dyn_vectors = always_redraw(
            lambda: VGroup(
                Arrow(
                    cc,
                    cc + 1.35 * np.array([math.cos(base_q_ang + offset_tracker.get_value()), math.sin(base_q_ang + offset_tracker.get_value()), 0]),
                    buff=0, color=ACCENT_BLUE, stroke_width=3.6,
                ),
                Arrow(
                    cc,
                    cc + 1.35 * np.array([math.cos(base_k_ang + offset_tracker.get_value()), math.sin(base_k_ang + offset_tracker.get_value()), 0]),
                    buff=0, color=ACCENT_GOLD, stroke_width=3.6,
                ),
                Arc(
                    radius=0.62,
                    start_angle=base_q_ang + offset_tracker.get_value(),
                    angle=(base_k_ang - base_q_ang),
                    color=ACCENT_GREEN,
                    stroke_width=3.2,
                ).move_arc_center_to(cc),
            )
        )

        inv_badge = make_badge(
            r"两词同步右移 $+k$ 步：夹角恒为 $(n-m)\theta$，内积纹丝不动！",
            color=ACCENT_GREEN, font_size=14, max_width=5.2,
        ).move_to([3.40, -1.68, 0])

        self.wait_until_line(7)
        self.play_synced(FadeIn(r_card, r_head), Create(axes_h), Create(axes_v), Create(unit_c), FadeIn(dyn_vectors), run_time=0.9)
        self.wait_until_line(8)
        self.play_synced(FadeIn(inv_badge), offset_tracker.animate.set_value(2.4), run_time=2.6, rate_func=smooth)

        self.finish_sync()


# =============================================================================
# Scene 04: High-Dimensional Block Matrix (Figure 1) & O(d) Fast Realization (Eq 34)
# =============================================================================
class S04HighDimAndFastImpl(SyncedScene):
    seg_id = "s04_high_dim_and_fast_impl"
    chapter_tag = "04 / 07"
    section_title = r"原文精读 · Figure 1 高维分块旋转与 $O(d)$ 极速实现"
    category_label = "原文图表 · 工程实现"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Left: Original Figure 1 (d/2 2D sub-spaces)
        fig1_frame = make_paper_frame(
            self.assets_dir / "fig1_rope_diagram.png",
            caption="原论文 Figure 1：将 d 维向量两两分组为 d/2 个独立旋转的二维复平面",
            max_width=6.05,
            max_height=4.35,
            border_color=ACCENT_BLUE,
        ).move_to([-3.15, 0.24, 0])

        self.play_synced(FadeIn(fig1_frame, shift=RIGHT * 0.15), run_time=0.85)

        # Right Top: Block diagonal definition & frequency spectrum
        r_top = make_card(5.95, 1.85, stroke_color=ACCENT_PURPLE).move_to([3.25, 1.72, 0])
        rt_head = cn_text(r"$d/2$ 个正交子空间与几何频率谱", font_size=18, color=ACCENT_PURPLE, weight="BOLD").move_to(r_top.get_top() + DOWN * 0.34)
        freq_eq = self.math_img(
            r"\Theta = \left\{\theta_i = 10000^{-2(i-1)/d},\; i \in [1, 2, \dots, d/2]\right\}",
            height=0.44, color=TEXT_PRIMARY, max_width=5.45,
        ).move_to([3.25, 1.62, 0])
        lin_note = cn_text(r"内积可加性：$\mathbf{q}_m^\top \mathbf{k}_n = \mathbf{x}_m^\top \mathbf{W}_q \mathbf{R}_{\Theta, n-m}^d \mathbf{W}_k \mathbf{x}_n$", font_size=15, color=ACCENT_GOLD, max_width=5.5).move_to([3.25, 1.05, 0])

        self.wait_until_line(2)
        self.play_synced(FadeIn(r_top, rt_head, freq_eq), run_time=0.8)
        self.wait_until_line(3)
        self.play_synced(FadeIn(lin_note), run_time=0.65)

        # Right Bottom: Original cropped Equation (34) — O(d) Hadamard realization!
        self.wait_until_line(4)
        eq34_frame = make_paper_frame(
            self.assets_dir / "eq34_efficient_rope.png",
            caption="原文公式 (34)：避开稀疏矩阵乘法，化简为两次 O(d) 逐元素向量乘加",
            max_width=5.75,
            max_height=1.75,
            border_color=ACCENT_GREEN,
        ).move_to([3.25, -0.68, 0])

        code_badge = make_badge("源码等价写法：q * cos + rotate_half(q) * sin（零矩阵乘法开销！）", color=ACCENT_GREEN, font_size=14, max_width=5.95)
        code_badge.move_to([3.25, -2.18, 0])

        self.play_synced(FadeIn(eq34_frame, shift=UP * 0.14), run_time=0.85)
        self.wait_until_line(6)
        self.play_synced(FadeIn(code_badge), run_time=0.7)

        self.finish_sync()


# =============================================================================
# Scene 05: Original Figure 2 Long-Term Decay & Three Golden System Properties
# =============================================================================
class S05LongTermDecay(SyncedScene):
    seg_id = "s05_long_term_decay_and_properties"
    chapter_tag = "05 / 07"
    section_title = "原文精读 · Figure 2 远程衰减证明与三大系统级优势"
    category_label = "原文图表 · 理论性质"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        fig2_frame = make_paper_frame(
            self.assets_dir / "fig2_long_decay.png",
            caption="原论文 Figure 2：通过 Abel 变换证明注意力内积上界随相对距离自然衰减",
            max_width=6.15,
            max_height=3.65,
            border_color=ACCENT_GOLD,
        ).move_to([-3.10, 0.52, 0])

        abel_eq = self.math_img(
            r"\left|\sum_{i=0}^{d/2-1} q_{[2i:2i+1]} k_{[2i:2i+1]}^* e^{i(m-n)\theta_i}\right| \;\le\; \left(\max_i |h_{i+1}-h_i|\right)\sum_{i=0}^{d/2-1} |S_{i+1}|",
            height=0.58, color=ACCENT_BLUE, max_width=6.1,
        ).move_to([-3.10, -1.82, 0])

        self.play_synced(FadeIn(fig2_frame), run_time=0.85)
        self.wait_until_line(1)
        self.play_synced(FadeIn(abel_eq), run_time=0.75)

        props = [
            (
                "① 天然远程衰减先验 (Long-Term Decay)",
                r"近距词元相位一致同向增强；远距词元多频指针散开相消干涉，契合语言局部性先验",
                ACCENT_GOLD,
                1.74,
                2,
            ),
            (
                "② 严格正交保范性 (Norm Preservation)",
                r"$\|\mathbf{R}_{\Theta, m}^d \mathbf{q}\|_2 = \|\mathbf{q}\|_2$，每层直接乘性注入位置却丝毫不改变激活范数与梯度方差",
                ACCENT_BLUE,
                0.24,
                5,
            ),
            (
                "③ 零侵入算子兼容 (KV Cache & FlashAttn)",
                r"无需构造 $N\times N$ 相对位置偏置矩阵，历史旋转后的 $\tilde{k}_n$ 永久缓存复用，兼容线性注意力",
                ACCENT_GREEN,
                -1.26,
                6,
            ),
        ]
        for head_s, desc_s, col, ry, trig in props:
            self.wait_until_line(trig)
            c = make_card(5.95, 1.28, stroke_color=col, corner_radius=0.14).move_to([3.25, ry, 0])
            h = cn_text(head_s, font_size=17, color=col, weight="BOLD", max_width=5.55).move_to(c.get_top() + DOWN * 0.34).align_to(c.get_left() + RIGHT * 0.22, LEFT)
            d = cn_text(desc_s, font_size=14, color=TEXT_PRIMARY, max_width=5.55).move_to(c.get_center() + DOWN * 0.22).align_to(c.get_left() + RIGHT * 0.22, LEFT)
            self.play_synced(FadeIn(Group(c, h, d), shift=LEFT * 0.16), run_time=0.8)

        self.finish_sync()


# =============================================================================
# Scene 06: Original Figure 3 Convergence Speedup & Table 2 / Table 5 Results
# =============================================================================
class S06ExperimentsRoformer(SyncedScene):
    seg_id = "s06_experiments_roformer"
    chapter_tag = "06 / 07"
    section_title = "原文精读 · Figure 3 收敛加速与 Table 5 长文档突破"
    category_label = "原文图表 · 实证检验"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Top: Original Figure 3 (Left: RoFormer vs BERT MLM Loss; Right: PerFormer w/ vs w/o RoPE)
        fig3_frame = make_paper_frame(
            self.assets_dir / "fig3_loss_curves.png",
            caption="原论文 Figure 3：(左) RoFormer 预训练收敛快于 BERT；(右) 显著提升 O(N) 线性注意力 PerFormer",
            max_width=11.2,
            max_height=2.15,
            border_color=ACCENT_BLUE,
        )
        fig3_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)

        self.play_synced(FadeIn(fig3_frame, shift=DOWN * 0.12), run_time=0.85)

        # Bottom Left: Table 2 GLUE comparison
        self.wait_until_line(4)
        t2_frame = make_paper_frame(
            self.assets_dir / "table2_glue.png",
            caption="原论文 Table 2：GLUE 下游微调（QQP 71.2 → 86.4，STS-B 85.8 → 87.0）",
            max_width=6.55,
            max_height=1.65,
            border_color=ACCENT_PURPLE,
        ).move_to([-2.75, -1.32, 0])

        # Bottom Right: Table 5 CAIL2019-SCM Long Document 512 -> 1024 leap
        t5_frame = make_paper_frame(
            self.assets_dir / "table5_cail_long.png",
            caption="Table 5：长度扩至 1024 时准确率跃升至 69.79%",
            max_width=4.55,
            max_height=1.65,
            border_color=ACCENT_GREEN,
        ).move_to([3.75, -1.32, 0])

        self.play_synced(FadeIn(t2_frame, shift=UP * 0.14), FadeIn(t5_frame, shift=UP * 0.14), run_time=0.9)

        self.finish_sync()


# =============================================================================
# Scene 07: Long-Context OOD Phase Mystery & NTK-Aware / YaRN 1M Context Scaling
# =============================================================================
class S07LongContextExtrapolation(SyncedScene):
    seg_id = "s07_long_context_extrapolation"
    chapter_tag = "07 / 07"
    section_title = "现代长文本演进 · 直接外推崩溃之谜与 NTK / YaRN 扩频几何"
    category_label = "现代演进 · 百万上下文"
    style_color = ACCENT_GREEN

    def construct(self):
        self.add_header()

        # Left Panel: Multi-hand clock geometry of OOD Phase Failure!
        l_card = make_card(5.85, 4.78, stroke_color=ACCENT_CORAL).move_to([-3.25, 0.24, 0])
        l_head = cn_text(r"为何 $4\mathrm{K}$ 训练模型直接推理 $16\mathrm{K}$ 会崩溃？", font_size=18, color=ACCENT_CORAL, weight="BOLD", max_width=5.45)
        l_head.move_to(l_card.get_top() + DOWN * 0.38)

        # Two mini clocks side-by-side: High-Freq Second Hand (full 360 seen) vs Low-Freq Hour Hand (only green arc seen, red OOD arc unseen!)
        c_fast = np.array([-4.55, 0.62, 0.0])
        c_slow = np.array([-1.95, 0.62, 0.0])
        circ_fast = Circle(radius=0.72, stroke_color=ACCENT_GREEN, stroke_width=2.8).move_to(c_fast)
        lbl_fast = cn_text("低维高频（秒针）\n训练期已转数百圈", font_size=13, color=ACCENT_GREEN, align="center").next_to(circ_fast, DOWN, buff=0.14)

        circ_slow_bg = Circle(radius=0.72, stroke_color=PANEL_BORDER, stroke_width=1.5).move_to(c_slow)
        arc_seen = Arc(radius=0.72, start_angle=0, angle=1.45, color=ACCENT_GREEN, stroke_width=3.6).move_arc_center_to(c_slow)
        arc_ood = Arc(radius=0.72, start_angle=1.45, angle=2.2, color=ACCENT_CORAL, stroke_width=3.6).move_arc_center_to(c_slow)
        ood_arr = Arrow(c_slow, c_slow + 0.72 * np.array([math.cos(2.6), math.sin(2.6), 0]), buff=0, color=ACCENT_CORAL, stroke_width=2.8)
        lbl_slow = cn_text("高维低频（时针）\n越界进入红色未见死角！", font_size=13, color=ACCENT_CORAL, align="center").next_to(circ_slow_bg, DOWN, buff=0.14)

        pi_warn = cn_text(
            r"线性内插 PI（$m \to m/s$）的副作用：" + "\n虽把低频时针拉回绿区，却把高频秒针刻度挤扁 $s$ 倍，损失局部相邻分辨力！",
            font_size=14, color=TEXT_SECONDARY, max_width=5.35,
        ).move_to([-3.25, -1.48, 0])

        self.play_synced(FadeIn(l_card, l_head), run_time=0.6)
        self.wait_until_line(2)
        self.play_synced(
            Create(circ_fast), FadeIn(lbl_fast),
            Create(circ_slow_bg), Create(arc_seen), Create(arc_ood), GrowArrow(ood_arr), FadeIn(lbl_slow),
            run_time=1.1,
        )
        self.wait_until_line(4)
        self.play_synced(FadeIn(pi_warn), run_time=0.75)

        # Right Panel: NTK-Aware Base Scaling & YaRN Frequency-Band Partition
        r_card = make_card(6.00, 4.78, stroke_color=ACCENT_GREEN).move_to([3.20, 0.24, 0])
        r_head = cn_text("现代破局：NTK-Aware 扩频与 YaRN 分频缩放", font_size=18, color=ACCENT_GREEN, weight="BOLD", max_width=5.55)
        r_head.move_to(r_card.get_top() + DOWN * 0.38)

        ntk_eq = self.math_img(
            r"\theta_i' = (b \cdot \alpha)^{-2(i-1)/d} \qquad \left(\text{Base } b:\ 10^4 \;\longrightarrow\; 5\times 10^5 \sim 10^6\right)",
            height=0.46, color=ACCENT_GOLD, max_width=5.55,
        ).move_to([3.20, 1.25, 0])

        bands = Group(
            make_badge("高频子空间：不插值（100% 保留相邻词语法锐度）", color=ACCENT_BLUE, font_size=14, max_width=5.5),
            make_badge("中频子空间：平滑斜坡过渡（NTK-by-parts / YaRN）", color=ACCENT_GOLD, font_size=14, max_width=5.5),
            make_badge("低频子空间：线性内插 + 注意力温度修正（容纳百万全局）", color=ACCENT_GREEN, font_size=14, max_width=5.5),
        ).arrange(DOWN, buff=0.22).move_to([3.20, -0.22, 0])

        era_note = cn_text(
            r"支撑 Llama-3 / Qwen2.5 / DeepSeek 实现 $128\mathrm{K}\sim 1\mathrm{M}$ 超长上下文！",
            font_size=15, color=ACCENT_GOLD, weight="BOLD", max_width=5.5,
        ).move_to([3.20, -1.68, 0])

        self.wait_until_line(5)
        self.play_synced(FadeIn(r_card, r_head, ntk_eq), run_time=0.8)
        self.wait_until_line(6)
        self.play_synced(LaggedStart(*[FadeIn(b, shift=LEFT * 0.14) for b in bands], lag_ratio=0.22), FadeIn(era_note), run_time=1.0)

        self.finish_sync()
