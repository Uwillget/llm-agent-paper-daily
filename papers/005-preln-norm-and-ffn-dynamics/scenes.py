#!/usr/bin/env python3
"""
Episode 005 — On Layer Normalization in the Transformer Architecture (Xiong et al., ICML 2020)
+ Modern Block Anatomy: RMSNorm & SwiGLU Key-Value Memory.
6-Scene Public-Shareable Explainer Video with True LaTeX Subtitles/UI and Zero-Overlap Layouts.
"""

import numpy as np
from manim import (
    VGroup,
    Group,
    Text,
    Line,
    Arrow,
    Circle,
    RoundedRectangle,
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
# Scene 01: Intro — Why Post-LN Exploded Without Warmup & Modern Block Evolution
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 06"
    section_title = "百层深网的隐形基石 · 残差归一化动力学与前馈层进化"
    category_label = "核心直觉 · 梯度动力学"
    style_color = ACCENT_BLUE

    def construct(self):
        top_rule = Line([-6.5, 3.45, 0], [6.5, 3.45, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge("ICML 2020 · 揭开 Warmup 悬案与现代标准积木定型", color=ACCENT_BLUE, font_size=18)
        venue_badge.move_to([0, 2.82, 0])

        main_title = Text(
            "On Layer Normalization in the Transformer",
            font="Noto Sans CJK SC",
            font_size=42,
            weight="BOLD",
            color=TEXT_PRIMARY,
        ).move_to([0, 1.95, 0])

        sub_meta = cn_text(
            "Xiong et al. (ICML 2020)  ·  延伸整合 RMSNorm (2019) & SwiGLU FFN (Shazeer, 2020)",
            font_size=18,
            color=ACCENT_GOLD,
        ).next_to(main_title, DOWN, buff=0.20)

        self.play_synced(FadeIn(top_rule), FadeIn(venue_badge, shift=DOWN * 0.15), run_time=0.6)
        self.play_synced(Write(main_title), FadeIn(sub_meta, shift=UP * 0.12), run_time=1.1)

        self.wait_until_line(1)
        shift_eq = self.math_img(
            r"\text{Post-LN:}\ \mathrm{LN}(x + \mathrm{Sub}(x)) \quad\Longrightarrow\quad \text{Modern Block:}\ x + \mathrm{SwiGLU}\!\left(\mathrm{RMSNorm}(x)\right)",
            height=0.50, color=ACCENT_GREEN, max_width=11.4,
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
            ("01", "Post-LN → Pre-LN", "为什么挪动一行归一化位置\n就能消灭梯度失衡与预热依赖？", ACCENT_CORAL, 4),
            ("02", "LayerNorm → RMSNorm", r"为什么减去均值 $\mu$ 纯属多余" + "\n" + r"砍掉后立省 $10\%\sim 40\%$ 耗时？", ACCENT_BLUE, 5),
            ("03", "ReLU → SwiGLU 门控", r"FFN 为何是静态键值记忆库" + "\n" + r"中间维 $\frac{8}{3}d$ 的参数守恒密码", ACCENT_GOLD, 6),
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
# Scene 02: Original Figure 1 & Figure 2 — Disproving the "Adam Blame" Hypothesis
# =============================================================================
class S02WarmupMystery(SyncedScene):
    seg_id = "s02_warmup_mystery_and_sgd"
    chapter_tag = "02 / 06"
    section_title = "原文精读 · Figure 1 与 Figure 2 揭穿“Adam 优化器背锅论”"
    category_label = "原文图表 · 现象与证伪"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Left: Original Figure 1 (a) Post-LN vs (b) Pre-LN
        fig1_frame = make_paper_frame(
            self.assets_dir / "fig1_post_vs_pre_ln.png",
            caption="原论文 Figure 1：(a) Post-LN 归一化卡主干 vs (b) Pre-LN 主干恒等直通",
            max_width=4.15,
            max_height=4.45,
            border_color=ACCENT_BLUE,
        ).move_to([-4.15, 0.22, 0])

        self.play_synced(FadeIn(fig1_frame, shift=RIGHT * 0.15), run_time=0.85)

        # Right Top: Original Figure 2 (Adam AND Vanilla SGD both collapse without Warmup!)
        self.wait_until_line(2)
        fig2_frame = make_paper_frame(
            self.assets_dir / "fig2_warmup_collapse.png",
            caption="原论文 Figure 2：无 Warmup 时，不仅 (a) Adam 崩溃，连 (b) 朴素 SGD 同样彻底归零！",
            max_width=7.75,
            max_height=2.75,
            border_color=ACCENT_CORAL,
        ).move_to([2.25, 0.92, 0])

        self.play_synced(FadeIn(fig2_frame, shift=LEFT * 0.15), run_time=0.85)

        # Right Bottom: Falsification insight card
        self.wait_until_line(5)
        verdict = make_card(7.75, 1.35, stroke_color=ACCENT_GOLD).move_to([2.25, -1.52, 0])
        v_txt = cn_text(
            r"关键证伪：有预热时达 $34+$ BLEU，无预热时 Adam 跌至 $8.45$、朴素 SGD 跌至 $\approx 0$！" + "\n"
            + "⇒ 推翻“仅因 Adam 早期动量方差失稳”的流行假说：病根就在 Post-LN 初始化的梯度结构本身！",
            font_size=15, color=TEXT_PRIMARY, max_width=7.35, align="center",
        ).move_to(verdict)
        self.play_synced(FadeIn(verdict, v_txt, shift=UP * 0.14), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 03: Mean-Field First-Principles — Rescaling Curse & Theorem 1
# =============================================================================
class S03GradientHighwayProof(SyncedScene):
    seg_id = "s03_gradient_highway_proof"
    chapter_tag = "03 / 06"
    section_title = "均值场第一性原理 · 主干重缩放诅咒与 Theorem 1 梯度定理"
    category_label = "核心直觉 · 数学证明"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        # Left Card: Post-LN Main-Branch Rescaling Curse
        l_card = make_card(5.90, 4.80, stroke_color=ACCENT_CORAL).move_to([-3.22, 0.24, 0])
        l_head = cn_text("Post-LN · 主干层层打折与梯度头重脚轻", font_size=19, color=ACCENT_CORAL, weight="BOLD", max_width=5.45)
        l_head.move_to(l_card.get_top() + DOWN * 0.38)

        post_eq1 = self.math_img(
            r"x_{l+1} = \mathrm{LN}\!\left(x_l + \mathrm{Sub}(x_l)\right) \;\approx\; \frac{x_l + \mathrm{Sub}(x_l)}{\sqrt{1 + \sigma^2}}",
            height=0.58, color=TEXT_PRIMARY, max_width=5.4,
        ).move_to([-3.22, 1.18, 0])

        post_notes = Group(
            cn_text(r"• 前向稀释：底层信号每过一层被打折 $(1+\sigma^2)^{-1/2}$", font_size=15, color=TEXT_SECONDARY, max_width=5.4),
            cn_text(r"• 反向衰减：梯度向底层传播被一连串 $\mathbf{J}_{\mathrm{LN}}$ 指数级削弱", font_size=15, color=ACCENT_CORAL, max_width=5.4),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([-3.22, 0.08, 0])

        thm_post = self.math_img(
            r"\text{Theorem 1 (Post-LN):}\quad \left\|\frac{\partial \tilde{\mathcal{L}}}{\partial W^{2,L}}\right\|_F \le \mathcal{O}\!\left(d\sqrt{\ln d}\right)",
            height=0.62, color=ACCENT_CORAL, max_width=5.4,
        ).move_to([-3.22, -1.08, 0])
        post_tag = make_badge(r"顶层梯度巨大且不随总层数 $L$ 减小 ⇒ 大步长必炸！", color=ACCENT_CORAL, font_size=14, max_width=5.45).move_to([-3.22, -1.86, 0])

        self.play_synced(FadeIn(l_card, l_head), run_time=0.6)
        self.wait_until_line(1)
        self.play_synced(FadeIn(post_eq1), run_time=0.8)
        self.wait_until_line(2)
        self.play_synced(FadeIn(post_notes[0]), run_time=0.65)
        self.wait_until_line(3)
        self.play_synced(FadeIn(post_notes[1]), run_time=0.65)

        # Right Card: Pre-LN Identity Gradient Superhighway!
        r_card = make_card(5.95, 4.80, stroke_color=ACCENT_GREEN).move_to([3.22, 0.24, 0])
        r_head = cn_text("Pre-LN · 恒等梯度高速公路与自动缩放", font_size=19, color=ACCENT_GREEN, weight="BOLD", max_width=5.5)
        r_head.move_to(r_card.get_top() + DOWN * 0.38)

        pre_eq1 = self.math_img(
            r"x_L = x_l + \sum_{k=l}^{L-1}\mathrm{Sub}_k(\mathrm{LN}(x_k)) \implies \frac{\partial x_L}{\partial x_l} = \mathbf{I} + \cdots",
            height=0.58, color=TEXT_PRIMARY, max_width=5.45,
        ).move_to([3.22, 1.18, 0])

        pre_notes = Group(
            cn_text(r"• 主干方差线性增长 $\mathrm{Var}(x_L) = \mathcal{O}(L)$，顶层 Final LN 自带 $\frac{1}{\sqrt{L}}$", font_size=15, color=TEXT_SECONDARY, max_width=5.45),
            cn_text(r"• 恒等矩阵 $\mathbf{I}$ 让反向梯度无损直达第 $1$ 层，全网各层梯度均衡！", font_size=15, color=ACCENT_GREEN, max_width=5.45),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([3.22, 0.08, 0])

        thm_pre = self.math_img(
            r"\text{Theorem 1 (Pre-LN):}\quad \left\|\frac{\partial \tilde{\mathcal{L}}}{\partial W^{2,L}}\right\|_F \le \mathcal{O}\!\left(d\sqrt{\frac{\ln d}{L}}\right)",
            height=0.70, color=ACCENT_GREEN, max_width=5.45,
        ).move_to([3.22, -1.08, 0])
        pre_tag = make_badge(r"随深度按 $1/\sqrt{L}$ 自动温和收敛 ⇒ 彻底告别 Warmup！", color=ACCENT_GREEN, font_size=14, max_width=5.5).move_to([3.22, -1.86, 0])

        self.wait_until_line(4)
        self.play_synced(FadeIn(r_card, r_head, pre_eq1), run_time=0.85)
        self.wait_until_line(5)
        self.play_synced(FadeIn(pre_notes), run_time=0.8)
        self.wait_until_line(6)
        self.play_synced(FadeIn(thm_post, post_tag), FadeIn(thm_pre, pre_tag), run_time=0.95)

        self.finish_sync()


# =============================================================================
# Scene 04: Original Figure 3 Gradient Norms & Figure 5 40% BERT Training Speedup
# =============================================================================
class S04GradNormsAndSpeedup(SyncedScene):
    seg_id = "s04_grad_norms_and_speedup"
    chapter_tag = "04 / 06"
    section_title = "原文精读 · Figure 3 梯度分布实测与 Figure 5 零预热提速 40%"
    category_label = "原文图表 · 实证验证"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        fig3_frame = make_paper_frame(
            self.assets_dir / "fig3_grad_norms.png",
            caption="原论文 Figure 3：(a,b) Post-LN 橙柱顶层爆炸底层萎缩，Pre-LN 蓝柱全层平坦；(c,d) 随层数 L 缩放对比",
            max_width=11.6,
            max_height=1.95,
            border_color=ACCENT_BLUE,
        )
        fig3_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)

        self.play_synced(FadeIn(fig3_frame, shift=DOWN * 0.12), run_time=0.85)

        self.wait_until_line(4)
        fig5_frame = make_paper_frame(
            self.assets_dir / "fig5_bert_speedup.png",
            caption="原论文 Figure 5：无预热 Pre-LN 在 BERT 预训练 (a) 与下游微调 (b,c) 上全面领先",
            max_width=7.35,
            max_height=2.05,
            border_color=ACCENT_GREEN,
        ).move_to([-2.35, -1.18, 0])

        gain_card = make_card(4.35, 2.15, stroke_color=ACCENT_GOLD).move_to([4.02, -1.12, 0])
        gain_txt = cn_text(
            "零预热工程红利\n\n"
            + r"• 初始学习率直接提高 $3\times$" + "\n"
            + r"• $500\mathrm{k}$ 步追平原版 $700\mathrm{k}$ 步" + "\n"
            + r"• 预训练总耗时直降 $\mathbf{40\%}$！",
            font_size=16, color=TEXT_PRIMARY, math_color=ACCENT_GOLD, max_width=4.0,
        ).move_to(gain_card)

        self.play_synced(FadeIn(fig5_frame, shift=UP * 0.14), FadeIn(gain_card, gain_txt, shift=LEFT * 0.14), run_time=0.95)

        self.finish_sync()


# =============================================================================
# Scene 05: From LayerNorm to RMSNorm & Ultra-Deep 100-Layer Nuance
# =============================================================================
class S05RmsNormAndDeepNuance(SyncedScene):
    seg_id = "s05_rmsnorm_and_deep_nuance"
    chapter_tag = "05 / 06"
    section_title = "现代进化一 · 从 LayerNorm 到 RMSNorm 与百层超深网微调"
    category_label = "现代演进 · 算子瘦身"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        # Left vs Right formula cards: Standard LayerNorm vs RMSNorm
        ln_card = make_card(5.85, 3.10, stroke_color=PANEL_BORDER).move_to([-3.22, 0.95, 0])
        ln_head = cn_text("传统 LayerNorm（两次跨维归约）", font_size=19, color=TEXT_SECONDARY, weight="BOLD").move_to(ln_card.get_top() + DOWN * 0.36)
        ln_eq = self.math_img(
            r"\mathrm{LN}(\mathbf{x}) = \frac{\mathbf{x} - \mu}{\sqrt{\sigma^2 + \epsilon}} \odot \boldsymbol{\gamma} + \boldsymbol{\beta}, \quad \mu = \frac{1}{d}\sum_{i=1}^d x_i",
            height=0.62, color=TEXT_SECONDARY, max_width=5.35,
        ).move_to([-3.22, 0.85, 0])
        ln_sub = cn_text(r"需先遍历全维求均值 $\mu$，再遍历求方差 $\sigma^2$（显存带宽受限）", font_size=14, color=TEXT_MUTED, max_width=5.35).move_to([-3.22, -0.15, 0])

        rms_card = make_card(5.95, 3.10, stroke_color=ACCENT_GREEN, stroke_width=2.4).move_to([3.22, 0.95, 0])
        rms_head = cn_text("现代标配 RMSNorm（单次均方根归约）", font_size=19, color=ACCENT_GREEN, weight="BOLD").move_to(rms_card.get_top() + DOWN * 0.36)
        rms_eq = self.math_img(
            r"\mathrm{RMSNorm}(\mathbf{x}) = \frac{\mathbf{x}}{\sqrt{\frac{1}{d}\sum_{i=1}^d x_i^2 + \epsilon}} \odot \boldsymbol{\gamma}",
            height=0.72, color=ACCENT_GREEN, max_width=5.35,
        ).move_to([3.22, 0.85, 0])
        rms_sub = cn_text(r"砍掉冗余均值平移 $\mu$ 与偏置 $\beta$ → 节省 $10\%\sim 40\%$ 耗时，精度无损！", font_size=14, color=ACCENT_GOLD, max_width=5.45).move_to([3.22, -0.15, 0])

        self.wait_until_line(1)
        self.play_synced(FadeIn(ln_card, ln_head, ln_eq, ln_sub), run_time=0.85)
        self.wait_until_line(3)
        self.play_synced(FadeIn(rms_card, rms_head, rms_eq, rms_sub, shift=LEFT * 0.14), run_time=0.9)

        # Bottom Critical Nuance Card for 100+ layer frontier models
        self.wait_until_line(5)
        crit_card = make_card(12.35, 1.35, stroke_color=ACCENT_PURPLE).move_to([0, -1.58, 0])
        crit_txt = cn_text(
            r"批判性视角（百层超深网）：纯 Pre-LN 主干方差 $\mathcal{O}(L)$ 在极深层过大时，可能稀释单个新支路的相对贡献（有效深度退化）；" + "\n"
            + "现代前沿大模型常在 Pre-RMSNorm 基础上配合 QK-Norm、注意力 Logits 软上限或深度残差缩放因子进一步稳固百层训练。",
            font_size=15, color=TEXT_PRIMARY, max_width=11.8, align="center",
        ).move_to(crit_card)
        self.play_synced(FadeIn(crit_card, crit_txt, shift=UP * 0.12), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 06: FFN as Key-Value Fact Memory & SwiGLU 8/3d Parameter Conservation
# =============================================================================
class S06FfnKvMemoryAndSwiglu(SyncedScene):
    seg_id = "s06_ffn_kv_memory_and_swiglu"
    chapter_tag = "06 / 06"
    section_title = r"现代进化二 · FFN 键值记忆本质与 SwiGLU 的 $\frac{8}{3}d$ 参数密码"
    category_label = "现代演进 · 门控记忆"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Left Panel: FFN = Static Key-Value Fact Memory (Geva et al., 2021)
        l_card = make_card(5.75, 4.78, stroke_color=ACCENT_BLUE).move_to([-3.30, 0.24, 0])
        l_head = cn_text("机理本质：FFN = 静态事实键值记忆库", font_size=19, color=ACCENT_BLUE, weight="BOLD", max_width=5.35)
        l_head.move_to(l_card.get_top() + DOWN * 0.38)

        kv_eq = self.math_img(
            r"\mathrm{FFN}(\mathbf{x}) = \sigma(\mathbf{x}\mathbf{K}^\top)\mathbf{V} = \sum_{j=1}^{d_{\mathrm{ff}}} \underbrace{\sigma(\mathbf{x}\cdot \mathbf{k}_j)}_{\text{pattern match}}\, \underbrace{\mathbf{v}_j}_{\text{fact value}}",
            height=0.72, color=ACCENT_BLUE, max_width=5.3,
        ).move_to([-3.30, 1.05, 0])

        kv_bullets = Group(
            cn_text(r"• 占据稠密大模型约 $2/3$ 的总参数预算", font_size=15, color=TEXT_PRIMARY, max_width=5.25),
            cn_text(r"• 第一层键向量 $\mathbf{k}_j$：检测上下文中的语法/实体模式", font_size=15, color=TEXT_SECONDARY, max_width=5.25),
            cn_text(r"• 第二层值向量 $\mathbf{v}_j$：将激活的事实知识注入残差流", font_size=15, color=ACCENT_GREEN, max_width=5.25),
            cn_text(r"• 原版 $\mathrm{ReLU}$ 负轴硬截断易致死神经元，特征筛选粗糙", font_size=15, color=ACCENT_CORAL, max_width=5.25),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([-3.30, -0.78, 0])

        self.play_synced(FadeIn(l_card, l_head), run_time=0.6)
        self.wait_until_line(1)
        self.play_synced(FadeIn(kv_eq), FadeIn(kv_bullets[0]), run_time=0.8)
        self.wait_until_line(2)
        self.play_synced(FadeIn(kv_bullets[1]), FadeIn(kv_bullets[2]), run_time=0.8)
        self.wait_until_line(3)
        self.play_synced(FadeIn(kv_bullets[3]), run_time=0.65)

        # Right Panel: SwiGLU Dual-Branch Gated Architecture + 8/3 d Parameter Proof!
        r_card = make_card(6.10, 4.78, stroke_color=ACCENT_GOLD).move_to([3.12, 0.24, 0])
        r_head = cn_text(r"现代标配：SwiGLU 双路门控与 $\frac{8}{3}d$ 密码", font_size=19, color=ACCENT_GOLD, weight="BOLD", max_width=5.65)
        r_head.move_to(r_card.get_top() + DOWN * 0.38)

        swiglu_eq = self.math_img(
            r"\mathrm{SwiGLU}(\mathbf{x}) = \Big(\mathrm{Swish}_1(\mathbf{x}\mathbf{W}_{\mathrm{gate}}) \odot (\mathbf{x}\mathbf{W}_{\mathrm{up}})\Big)\mathbf{W}_{\mathrm{down}}",
            height=0.46, color=ACCENT_GOLD, max_width=5.65,
        ).move_to([3.12, 1.32, 0])

        # Crisp visual dual-branch gate flow diagram
        b_in = make_card(0.95, 0.50, stroke_color=TEXT_SECONDARY, corner_radius=0.08).move_to([0.82, 0.22, 0])
        t_in = self.math_img(r"\mathbf{x}", height=0.20, color=TEXT_PRIMARY).move_to(b_in)

        b_gate = make_card(1.75, 0.52, stroke_color=ACCENT_PURPLE, corner_radius=0.08).move_to([2.65, 0.62, 0])
        t_gate = cn_text(r"Swish($x W_g$)", font_size=13, color=ACCENT_PURPLE).move_to(b_gate)

        b_up = make_card(1.75, 0.52, stroke_color=ACCENT_BLUE, corner_radius=0.08).move_to([2.65, -0.18, 0])
        t_up = cn_text(r"Linear($x W_u$)", font_size=13, color=ACCENT_BLUE).move_to(b_up)

        mul_c = Circle(radius=0.22, stroke_color=ACCENT_GOLD, stroke_width=2.2, fill_color="#2A2110", fill_opacity=1.0).move_to([4.12, 0.22, 0])
        mul_t = self.math_img(r"\odot", height=0.22, color=ACCENT_GOLD).move_to(mul_c)

        b_down = make_card(1.15, 0.52, stroke_color=ACCENT_GREEN, corner_radius=0.08).move_to([5.32, 0.22, 0])
        t_down = self.math_img(r"\mathbf{W}_{\mathrm{down}}", height=0.24, color=ACCENT_GREEN).move_to(b_down)

        flow_arrows = VGroup(
            Arrow(b_in.get_right(), b_gate.get_left(), buff=0.05, color=ACCENT_PURPLE, stroke_width=2.0),
            Arrow(b_in.get_right(), b_up.get_left(), buff=0.05, color=ACCENT_BLUE, stroke_width=2.0),
            Arrow(b_gate.get_right(), mul_c.get_left() + UP * 0.08, buff=0.05, color=ACCENT_PURPLE, stroke_width=2.0),
            Arrow(b_up.get_right(), mul_c.get_left() + DOWN * 0.08, buff=0.05, color=ACCENT_BLUE, stroke_width=2.0),
            Arrow(mul_c.get_right(), b_down.get_left(), buff=0.05, color=ACCENT_GOLD, stroke_width=2.2),
        )
        flow_grp = Group(b_in, t_in, b_gate, t_gate, b_up, t_up, mul_c, mul_t, b_down, t_down, flow_arrows)

        param_box = make_card(5.60, 1.18, stroke_color=ACCENT_GREEN, corner_radius=0.12).move_to([3.12, -1.32, 0])
        param_eq = cn_text(
            r"参数量守恒定律：传统双矩阵 $2 \times (d \times 4d) = 8d^2$" + "\n"
            + r"SwiGLU 三矩阵令 $d_{\mathrm{ff}} = \frac{8}{3}d \implies 3 \times \left(d \times \frac{8}{3}d\right) = \mathbf{8d^2}$！",
            font_size=14, color=ACCENT_GREEN, max_width=5.3, align="center",
        ).move_to(param_box)

        self.wait_until_line(4)
        self.play_synced(FadeIn(r_card, r_head, swiglu_eq), FadeIn(flow_grp, shift=UP * 0.1), run_time=0.95)
        self.wait_until_line(5)
        self.play_synced(FadeIn(param_box, param_eq, scale=0.97), run_time=0.85)

        self.finish_sync()
