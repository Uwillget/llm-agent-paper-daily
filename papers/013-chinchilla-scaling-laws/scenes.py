#!/usr/bin/env python3
"""
Episode 013 — Training Compute-Optimal Large Language Models (Chinchilla)
(Hoffmann, Borgeaud, Mensch, Sifre et al., DeepMind, NeurIPS 2022, arXiv:2203.15556)
+ Post-Chinchilla Inference-Optimal Overtraining & Multi-Dimensional Scaling Frontiers.
6-Scene Public-Shareable Explainer Video with True LaTeX UI and Zero-Overlap Layouts.
"""

import math
from manim import (
    VGroup,
    Group,
    Text,
    Line,
    DashedLine,
    Rectangle,
    RoundedRectangle,
    FadeIn,
    FadeOut,
    Create,
    Write,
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
# Scene 01: The Billion-Dollar Pre-Training Bet & Undertrained Giants (Fig. 1)
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 06"
    section_title = "十亿美元预训练赌局 · 固定算力下做大模型还是喂多数据？"
    category_label = "核心直觉 · 缩放定律"
    style_color = ACCENT_BLUE

    def construct(self):
        # Phase 1: Hero Title & Constrained Compute Optimization Formulation
        top_rule = Line([-6.5, 3.45, 0], [6.5, 3.45, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge(
            "NeurIPS 2022 · DeepMind 里程碑 · 预训练缩放定律范式重构",
            color=ACCENT_GOLD,
            font_size=18,
            max_width=9.6,
        ).move_to([0, 2.86, 0])

        main_title = Text(
            "Training Compute-Optimal LLMs (Chinchilla)",
            font="Noto Sans CJK SC",
            font_size=40,
            weight="BOLD",
            color=TEXT_PRIMARY,
        ).move_to([0, 2.02, 0])
        if main_title.width > 12.2:
            main_title.scale(12.2 / main_title.width)

        sub_meta = cn_text(
            "Hoffmann, Borgeaud, Mensch, Sifre et al. (DeepMind)  ·  arXiv:2203.15556",
            font_size=18,
            color=ACCENT_BLUE,
            max_width=11.4,
        ).next_to(main_title, DOWN, buff=0.18)

        self.play_synced(FadeIn(top_rule), FadeIn(venue_badge, shift=DOWN * 0.14), run_time=0.65)
        self.play_synced(Write(main_title), FadeIn(sub_meta, shift=UP * 0.10), run_time=1.05)

        self.wait_until_line(1)
        prob_card = make_card(11.9, 1.92, stroke_color=ACCENT_BLUE).move_to([0, -0.22, 0])
        prob_eq = self.math_img(
            r"\min_{N,\, D}\; L(N, D) \qquad \text{s.t.}\quad \mathrm{FLOPs}(N, D) \approx 6 N D = C",
            height=0.68,
            color=ACCENT_GOLD,
            max_width=11.0,
        ).move_to([0, 0.08, 0])
        prob_note = cn_text(
            r"前向 $2$ FLOPs + 反向 $4$ FLOPs = 每参数每词元约 $6$ FLOPs  ·  固定预算 $C$ 下如何分配模型参数 $N$ 与词元数 $D$？",
            font_size=15,
            color=TEXT_SECONDARY,
            math_color=ACCENT_BLUE,
            max_width=11.3,
            align="center",
        ).move_to([0, -0.76, 0])

        self.play_synced(FadeIn(prob_card), FadeIn(prob_eq, shift=UP * 0.10), run_time=0.85)
        self.wait_until_line(2)
        self.play_synced(FadeIn(prob_note, shift=UP * 0.08), run_time=0.70)

        self.wait_until_line(3)
        tease_badge = make_badge(
            r"核心两难：把预算砸向千亿级参数量 $N$，还是喂入万亿级训练词元 $D$？",
            color=ACCENT_CORAL,
            font_size=16,
            max_width=11.4,
        ).move_to([0, -1.86, 0])
        self.play_synced(FadeIn(tease_badge, shift=UP * 0.12), run_time=0.70)

        # Phase 2: Transition to Original Figure 1 & Table 1 Undertraining Diagnosis
        self.wait_until_line(4)
        title_compact = Group(venue_badge, main_title)
        self.play_synced(
            FadeOut(top_rule, sub_meta, prob_card, prob_eq, prob_note, tease_badge),
            title_compact.animate.scale(0.62).move_to([0, 3.28, 0]),
            run_time=0.85,
        )

        self.wait_until_line(5)
        fig1_frame = make_paper_frame(
            self.assets_dir / "fig1_overlaid_predictions.png",
            caption="原论文 Figure 1：Chinchilla 三条前沿 vs Kaplan 虚线与旧巨模型",
            max_width=6.15,
            max_height=2.82,
            border_color=ACCENT_GOLD,
        ).move_to([-3.22, 0.50, 0])
        self.play_synced(FadeIn(fig1_frame, shift=RIGHT * 0.16), run_time=0.85)

        self.wait_until_line(6)
        tbl_card = make_card(6.15, 3.48, stroke_color=ACCENT_CORAL).move_to([3.18, 0.50, 0])
        tbl_head = cn_text(
            "原论文 Table 1：巨型模型集体“营养不良”",
            font_size=17,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=5.75,
        ).move_to(tbl_card.get_top() + DOWN * 0.34)

        col_hdr = cn_text(
            "模型名称            参数量 N       训练词元 D      D/N",
            font_size=13,
            color=TEXT_MUTED,
            weight="BOLD",
            max_width=5.75,
        ).move_to([3.18, 1.48, 0])
        hdr_line = Line([0.32, 1.28, 0], [6.04, 1.28, 0], stroke_width=1.1, color=PANEL_BORDER)

        rows_spec = [
            ("GPT-3 (2020)", "175B", "300B", "1.7", TEXT_PRIMARY, 0.96),
            ("Gopher (2021)", "280B", "300B", "1.1", ACCENT_ORANGE, 0.44),
            ("MT-NLG (2022)", "530B", "270B", "0.5", ACCENT_CORAL, -0.08),
        ]
        row_grp = Group()
        for name, n_str, d_str, r_str, col, ypos in rows_spec:
            r_name = cn_text(name, font_size=14, color=col, max_width=2.1).move_to([1.30, ypos, 0])
            r_n = mono_text(n_str, font_size=14, color=col, max_width=1.0).move_to([2.95, ypos, 0])
            r_d = mono_text(d_str, font_size=14, color=col, max_width=1.0).move_to([4.30, ypos, 0])
            r_r = mono_text(r_str, font_size=14, color=col, max_width=0.8).move_to([5.50, ypos, 0])
            row_grp.add(r_name, r_n, r_d, r_r)

        self.play_synced(FadeIn(tbl_card, tbl_head, col_hdr, hdr_line, row_grp, shift=LEFT * 0.14), run_time=0.9)

        self.wait_until_line(8)
        chin_sep = Line([0.32, -0.40, 0], [6.04, -0.40, 0], stroke_width=1.3, color=ACCENT_GREEN)
        chin_bg = RoundedRectangle(
            corner_radius=0.10,
            width=5.78,
            height=0.60,
            fill_color=ACCENT_GREEN,
            fill_opacity=0.15,
            stroke_color=ACCENT_GREEN,
            stroke_width=1.5,
        ).move_to([3.18, -0.78, 0])
        c_name = cn_text("Chinchilla (2022)", font_size=14, color=ACCENT_GREEN, weight="BOLD", max_width=2.1).move_to([1.30, -0.78, 0])
        c_n = mono_text("70B", font_size=14, color=ACCENT_GREEN, max_width=1.0).move_to([2.95, -0.78, 0])
        c_d = mono_text("1.4T", font_size=14, color=ACCENT_GREEN, max_width=1.0).move_to([4.30, -0.78, 0])
        c_r = mono_text("20.0", font_size=14, color=ACCENT_GOLD, max_width=0.8).move_to([5.50, -0.78, 0])
        self.play_synced(FadeIn(Group(chin_sep, chin_bg, c_name, c_n, c_d, c_r), shift=UP * 0.10), run_time=0.8)

        self.wait_until_line(9)
        bottom_pill = make_badge(
            r"DeepMind $400+$ 模型实证：千亿级旧模型全部严重欠训练，同等算力应配更小模型与海量数据！",
            color=ACCENT_GREEN,
            font_size=15,
            max_width=12.3,
        ).move_to([0, -1.96, 0])
        self.play_synced(FadeIn(bottom_pill, shift=UP * 0.12), run_time=0.8)

        self.finish_sync()


# =============================================================================
# Scene 02: Kaplan's Fixed Cosine LR Pitfall & First-Principles Lagrange Proof
# =============================================================================
class S02KaplanPitfallAndLagrange(SyncedScene):
    seg_id = "s02_kaplan_and_lagrange"
    chapter_tag = "02 / 06"
    section_title = "复盘 Kaplan 周期陷阱与拉格朗日第一性原理推导"
    category_label = "数学推导 · 陷阱剖析"
    style_color = ACCENT_CORAL

    def construct(self):
        self.add_header()

        # Top Original Appendix Figure A1: Cosine Cycle Length Grid
        fig_a1 = make_paper_frame(
            self.assets_dir / "figA1_cosine_schedule.png",
            caption="原论文 Appendix Figure A1：余弦学习率周期偏长 (>1.25× 实际步数) 会系统性抬高训练与验证损失",
            max_width=11.6,
            max_height=2.08,
            border_color=ACCENT_CORAL,
        )
        fig_a1.next_to([0, 2.88, 0], DOWN, buff=0.0)

        # Bottom Left Card: Diagnosing Kaplan et al. (2020)
        kap_card = make_card(5.88, 2.34, stroke_color=ACCENT_CORAL).move_to([-3.22, -1.19, 0])
        kap_head = cn_text(
            "Kaplan et al. (2020) 误判根源剖析",
            font_size=17,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=5.45,
        ).move_to(kap_card.get_top() + DOWN * 0.30)

        kap_eq = self.math_img(
            r"N_{\mathrm{opt}} \propto C^{0.73},\quad D_{\mathrm{opt}} \propto C^{0.27}",
            height=0.38,
            color=ACCENT_GOLD,
            max_width=5.35,
        ).move_to([-3.22, -0.74, 0])

        kap_b1 = cn_text(
            r"• 旧推论：算力 $10\times \implies$ 参数 $5.5\times$，数据仅 $1.8\times$",
            font_size=14,
            color=TEXT_PRIMARY,
            math_color=ACCENT_GOLD,
            max_width=5.45,
        ).move_to([-3.22, -1.26, 0])

        kap_b2 = cn_text(
            r"• 致命陷阱：固定 $130\mathrm{B}$ 余弦周期，中途截取 $D' \ll 130\mathrm{B}$" + "\n"
            + r"  学习率远未充分衰减 → 系统性高估短数据损失！",
            font_size=13,
            color=TEXT_SECONDARY,
            math_color=ACCENT_CORAL,
            max_width=5.45,
        ).move_to([-3.22, -1.88, 0])

        self.play_synced(FadeIn(kap_card, kap_head, kap_eq, shift=UP * 0.12), run_time=0.85)
        self.wait_until_line(2)
        self.play_synced(FadeIn(kap_b1, shift=UP * 0.08), run_time=0.65)
        self.wait_until_line(3)
        self.play_synced(FadeIn(fig_a1, shift=DOWN * 0.12), run_time=0.90)
        self.wait_until_line(5)
        self.play_synced(FadeIn(kap_b2, shift=UP * 0.08), run_time=0.75)

        # Bottom Right Card: First-Principles Lagrange Multiplier Derivation
        self.wait_until_line(7)
        lag_card = make_card(6.18, 2.34, stroke_color=ACCENT_BLUE).move_to([3.08, -1.19, 0])
        lag_head = cn_text(
            "第一性原理：拉格朗日乘数法闭式推导",
            font_size=17,
            color=ACCENT_BLUE,
            weight="BOLD",
            max_width=5.75,
        ).move_to(lag_card.get_top() + DOWN * 0.30)
        self.play_synced(FadeIn(lag_card, lag_head, shift=UP * 0.10), run_time=0.70)

        self.wait_until_line(8)
        eq_decomp = self.math_img(
            r"L(N,D) = E + \frac{A}{N^\alpha} + \frac{B}{D^\beta}\quad (E\approx 1.69,\; \alpha\approx 0.34,\; \beta\approx 0.28)",
            height=0.42,
            color=TEXT_PRIMARY,
            max_width=5.80,
        ).move_to([3.08, -0.72, 0])
        self.play_synced(FadeIn(eq_decomp, shift=UP * 0.08), run_time=0.80)

        self.wait_until_line(10)
        eq_grad = self.math_img(
            r"\mathcal{L} = L + \lambda(6ND - C) \;\Longrightarrow\; \alpha A N^{-\alpha} = \beta B D^{-\beta}",
            height=0.36,
            color=ACCENT_GOLD,
            max_width=5.80,
        ).move_to([3.08, -1.30, 0])
        self.play_synced(FadeIn(eq_grad, shift=UP * 0.08), run_time=0.80)

        self.wait_until_line(11)
        eq_opt = self.math_img(
            r"N_{\mathrm{opt}} \propto C^{a},\;\; D_{\mathrm{opt}} \propto C^{b}\;\;\Big(\, a = \frac{\beta}{\alpha+\beta} \approx 0.46,\;\; b = \frac{\alpha}{\alpha+\beta} \approx 0.54 \,\Big)",
            height=0.50,
            color=ACCENT_GREEN,
            max_width=5.82,
        ).move_to([3.08, -1.94, 0])
        self.play_synced(FadeIn(eq_opt, scale=0.96), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 03: Three Independent Methodologies Converge (Figures 2, 3, 4)
# =============================================================================
class S03ThreeIndependentMethods(SyncedScene):
    seg_id = "s03_three_methods"
    chapter_tag = "03 / 06"
    section_title = "原文精读 · 三大独立实证方法收敛于 20× 黄金法则"
    category_label = "原文图表 · 三路印证"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Prepare the 3 original high-DPI paper figures (swapped cleanly at top slot)
        fig2_frame = make_paper_frame(
            self.assets_dir / "fig2_envelope.png",
            caption="原论文 Figure 2 (方法一)：训练曲线最小包络 → Gopher 预算最优预测 67B 参数 · 1.5T 词元",
            max_width=11.6,
            max_height=2.08,
            border_color=ACCENT_BLUE,
        )
        fig2_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)

        fig3_frame = make_paper_frame(
            self.assets_dir / "fig3_isoflop.png",
            caption="原论文 Figure 3 (方法二)：9 档等算力 IsoFLOP 抛物线谷底 → 预测 63B 参数 · 1.4T 词元",
            max_width=11.6,
            max_height=2.08,
            border_color=ACCENT_GOLD,
        )
        fig3_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)

        fig4_frame = make_paper_frame(
            self.assets_dir / "fig4_parametric_fit.png",
            caption="原论文 Figure 4 (方法三)：Huber 损失参数化等损线与蓝色有效前沿 → 预测 40B 参数",
            max_width=11.6,
            max_height=2.08,
            border_color=ACCENT_PURPLE,
        )
        fig4_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)

        # Build the 3 convergence summary cards below (y in [-1.58, -0.02])
        def build_method_card(xpos, tag, title, exp_tex, pred_str, col):
            c = make_card(3.92, 1.54, stroke_color=col).move_to([xpos, -0.80, 0])
            hd = cn_text(f"{tag} · {title}", font_size=15, color=col, weight="BOLD", max_width=3.62).move_to(
                c.get_top() + DOWN * 0.28
            )
            eq = self.math_img(exp_tex, height=0.34, color=TEXT_PRIMARY, max_width=3.52).move_to([xpos, -0.78, 0])
            pr = cn_text(pred_str, font_size=13, color=TEXT_SECONDARY, math_color=col, max_width=3.62, align="center").move_to(
                [xpos, -1.28, 0]
            )
            return Group(c, hd, eq, pr)

        m1_grp = build_method_card(
            -4.22,
            "方法 1",
            "最小包络法",
            r"a = 0.50,\quad b = 0.50",
            r"Gopher 预算 → $67\mathrm{B}$ / $1.5\mathrm{T}$",
            ACCENT_BLUE,
        )
        m2_grp = build_method_card(
            0.0,
            "方法 2",
            "IsoFLOP 抛物线",
            r"a = 0.49,\quad b = 0.51",
            r"Gopher 预算 → $63\mathrm{B}$ / $1.4\mathrm{T}$",
            ACCENT_GOLD,
        )
        m3_grp = build_method_card(
            4.22,
            "方法 3",
            "参数化曲面拟合",
            r"a = 0.46,\quad b = 0.54",
            r"Gopher 预算 → $40\mathrm{B}$ / $2.4\mathrm{T}$",
            ACCENT_PURPLE,
        )

        # Approach 1 reveal (lines 1-3)
        self.wait_until_line(1)
        self.play_synced(FadeIn(fig2_frame, shift=DOWN * 0.10), run_time=0.85)
        self.wait_until_line(3)
        self.play_synced(FadeIn(m1_grp, shift=UP * 0.14), run_time=0.75)

        # Swap to Approach 2 (lines 4-6)
        self.wait_until_line(4)
        self.play_synced(FadeOut(fig2_frame), FadeIn(fig3_frame, shift=DOWN * 0.10), run_time=0.85)
        self.wait_until_line(6)
        self.play_synced(FadeIn(m2_grp, shift=UP * 0.14), run_time=0.75)

        # Swap to Approach 3 (lines 7-8)
        self.wait_until_line(7)
        self.play_synced(FadeOut(fig3_frame), FadeIn(fig4_frame, shift=DOWN * 0.10), run_time=0.85)
        self.wait_until_line(8)
        self.play_synced(FadeIn(m3_grp, shift=UP * 0.14), run_time=0.75)

        # Golden Chinchilla Law convergence banner (lines 9-10, y in [-2.35, -1.73])
        self.wait_until_line(9)
        law_badge = make_badge(
            r"Chinchilla 黄金法则：$N_{\mathrm{opt}} \propto C^{0.50},\; D_{\mathrm{opt}} \propto C^{0.50} \;\Longrightarrow\; D \approx 20 N$（每 $1$ 参数配约 $20$ 词元！）",
            color=ACCENT_GREEN,
            font_size=15,
            max_width=12.35,
        ).move_to([0, -2.04, 0])
        self.play_synced(FadeIn(law_badge, shift=UP * 0.14), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 04: Head-to-Head — Chinchilla 70B (1.4T) Crushes Gopher 280B (300B)
# =============================================================================
class S04ChinchillaVsGopher(SyncedScene):
    seg_id = "s04_chinchilla_vs_gopher"
    chapter_tag = "04 / 06"
    section_title = "同算力正面决战 · Chinchilla 70B 全面击溃 Gopher 280B"
    category_label = "实证决战 · 基准碾压"
    style_color = ACCENT_GREEN

    def construct(self):
        self.add_header()

        # Top Matchup Banner (y in [1.86, 2.86])
        goph_box = make_card(5.45, 0.98, stroke_color=ACCENT_CORAL).move_to([-3.40, 2.36, 0])
        goph_txt = cn_text(
            r"Gopher · $280\mathrm{B}$ 参数 · $300\mathrm{B}$ 词元" + "\n"
            + r"旧范式：$D/N \approx 1.1$（训练算力 $5.76\times 10^{23}$ FLOPs）",
            font_size=14,
            color=ACCENT_CORAL,
            max_width=5.10,
            align="center",
        ).move_to(goph_box)

        vs_badge = make_badge("同算力 VS", color=ACCENT_GOLD, font_size=14, max_width=1.45).move_to([0, 2.36, 0])

        chin_box = make_card(5.45, 0.98, stroke_color=ACCENT_GREEN).move_to([3.40, 2.36, 0])
        chin_txt = cn_text(
            r"Chinchilla · $70\mathrm{B}$ 参数 · $1.4\mathrm{T}$ 词元" + "\n"
            + r"计算最优：参数缩 $4\times$、数据扩 $4.67\times$（$D/N = 20$）",
            font_size=14,
            color=ACCENT_GREEN,
            max_width=5.10,
            align="center",
        ).move_to(chin_box)

        self.wait_until_line(1)
        self.play_synced(FadeIn(goph_box, goph_txt, shift=RIGHT * 0.14), run_time=0.75)
        self.wait_until_line(2)
        self.play_synced(FadeIn(vs_badge), FadeIn(chin_box, chin_txt, shift=LEFT * 0.14), run_time=0.80)

        # Middle Left: Original Paper Table 6 (MMLU 5-shot)
        self.wait_until_line(4)
        t6_frame = make_paper_frame(
            self.assets_dir / "table6_mmlu.png",
            caption="原论文 Table 6：MMLU 5-shot（胜 51/57 科，超 2023 专家预测）",
            max_width=5.45,
            max_height=2.62,
            border_color=ACCENT_GOLD,
        ).move_to([-3.40, 0.04, 0])
        self.play_synced(FadeIn(t6_frame, shift=RIGHT * 0.14), run_time=0.85)

        # Middle Right: Paired Benchmark Comparison Bars Card (y in [-1.58, 1.66])
        bar_card = make_card(6.35, 3.24, stroke_color=ACCENT_GREEN).move_to([2.96, 0.04, 0])
        bar_head = cn_text(
            "全线基准对比（绿: Chinchilla 70B  vs  红: Gopher 280B）",
            font_size=14,
            color=TEXT_PRIMARY,
            weight="BOLD",
            max_width=5.95,
        ).move_to(bar_card.get_top() + DOWN * 0.28)

        metrics = [
            ("MMLU 5-shot", 67.6, 60.0, "+7.6%"),
            ("BIG-bench 62项", 65.1, 54.4, "+10.7%"),
            ("RACE-m 阅读", 86.8, 75.1, "+11.7%"),
            ("RACE-h 阅读", 82.3, 71.6, "+10.7%"),
            ("LAMBADA 0-shot", 77.4, 74.5, "+2.9%"),
        ]

        x_bar_left = 1.68
        max_bar_w = 2.85
        y_positions = [0.94, 0.42, -0.10, -0.62, -1.14]

        bar_rows = []
        for (lbl, c_val, g_val, diff_s), yp in zip(metrics, y_positions):
            lbl_m = cn_text(lbl, font_size=13, color=TEXT_SECONDARY, max_width=1.60).align_to([0.02, yp, 0], LEFT).set_y(yp)
            cw = max_bar_w * (c_val / 100.0)
            gw = max_bar_w * (g_val / 100.0)
            c_rect = Rectangle(
                width=cw,
                height=0.16,
                fill_color=ACCENT_GREEN,
                fill_opacity=0.88,
                stroke_width=0,
            ).align_to([x_bar_left, 0, 0], LEFT).set_y(yp + 0.09)
            g_rect = Rectangle(
                width=gw,
                height=0.14,
                fill_color=ACCENT_CORAL,
                fill_opacity=0.72,
                stroke_width=0,
            ).align_to([x_bar_left, 0, 0], LEFT).set_y(yp - 0.09)
            val_m = mono_text(f"{c_val:.1f}% ({diff_s})", font_size=12, color=ACCENT_GREEN, max_width=1.62).align_to(
                [5.96, yp, 0], RIGHT
            ).set_y(yp)
            bar_rows.append(Group(lbl_m, c_rect, g_rect, val_m))

        self.wait_until_line(5)
        self.play_synced(FadeIn(bar_card, bar_head, bar_rows[0], shift=LEFT * 0.12), run_time=0.80)
        self.wait_until_line(7)
        self.play_synced(FadeIn(bar_rows[1], shift=LEFT * 0.12), run_time=0.65)
        self.wait_until_line(8)
        self.play_synced(FadeIn(bar_rows[2], bar_rows[3], shift=LEFT * 0.12), run_time=0.75)
        self.wait_until_line(9)
        self.play_synced(FadeIn(bar_rows[4], shift=LEFT * 0.12), run_time=0.65)

        # Bottom Inference Bonus Banner (y in [-2.35, -1.73])
        self.wait_until_line(10)
        bonus_badge = make_badge(
            r"工程双赢：同训练算力击败 $280\mathrm{B}$ / $530\mathrm{B}$ 巨兽 + 参数小 $4\times \implies$ 微调与推理开销直降 $4\times$！",
            color=ACCENT_GREEN,
            font_size=15,
            max_width=12.35,
        ).move_to([0, -2.04, 0])
        self.play_synced(FadeIn(bonus_badge, shift=UP * 0.12), run_time=0.80)

        self.finish_sync()


# =============================================================================
# Scene 05: Post-Chinchilla Twist — Inference-Optimal Overtraining (Llama-3)
# =============================================================================
class S05InferenceOptimalOvertraining(SyncedScene):
    seg_id = "s05_inference_optimal"
    chapter_tag = "05 / 06"
    section_title = "后 Chinchilla 时代反转 · 推理最优过训练与 Llama-3 奇迹"
    category_label = "产业演进 · 推理经济"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        # Top Full-Lifecycle Compute Cost Card (y in [1.18, 2.86])
        cost_card = make_card(12.3, 1.66, stroke_color=ACCENT_GOLD).move_to([0, 2.02, 0])
        cost_eq = self.math_img(
            r"C_{\mathrm{total}} \;=\; \underbrace{6 N D_{\mathrm{train}}}_{\text{One-Time Pre-Training (Chinchilla)}} \;+\; \underbrace{2 N D_{\mathrm{infer}}}_{\text{Billions of Serving Queries!}}",
            height=0.74,
            color=TEXT_PRIMARY,
            max_width=11.3,
        ).move_to([0, 2.24, 0])
        cost_note = cn_text(
            r"Chinchilla 仅最小化一次性训练算力；当线上总推理量 $D_{\mathrm{infer}} \gg D_{\mathrm{train}}$ 时，缩小参数 $N$ 可永久压缩推理延迟与单价！",
            font_size=14,
            color=ACCENT_GOLD,
            math_color=ACCENT_BLUE,
            max_width=11.7,
            align="center",
        ).move_to([0, 1.46, 0])

        self.wait_until_line(2)
        self.play_synced(FadeIn(cost_card, cost_eq, shift=DOWN * 0.12), run_time=0.85)
        self.wait_until_line(5)
        self.play_synced(FadeIn(cost_note, shift=UP * 0.08), run_time=0.75)

        # Bottom Log-Scale Overtraining Evolution Panel (y in [-2.30, 0.94])
        chart_card = make_card(12.3, 3.24, stroke_color=ACCENT_BLUE).move_to([0, -0.68, 0])
        chart_head = cn_text(
            r"从训练最优到推理最优过训练：每参数训练词元比 $D / N$（对数尺度演进）",
            font_size=16,
            color=ACCENT_BLUE,
            weight="BOLD",
            max_width=11.6,
        ).move_to(chart_card.get_top() + DOWN * 0.30)

        # 5 models with exact D/N ratios
        entries = [
            ("Gopher 280B (0.3T)", 1.07, "1.1 tok/p  · 严重欠训练", ACCENT_CORAL),
            ("Chinchilla 70B (1.4T)", 20.0, "20 tok/p  · 1× 训练最优基准", ACCENT_GOLD),
            ("LLaMA-1 7B (1.0T)", 143.0, "143 tok/p  · 7× 轻度过训练", ACCENT_BLUE),
            ("Llama-2 7B (2.0T)", 286.0, "286 tok/p  · 14× 深度过训练", ACCENT_BLUE),
            ("Llama-3 8B (15.0T)", 1875.0, "1875 tok/p · 94× 推理最优典范！", ACCENT_GREEN),
        ]

        x_zero = -2.40
        max_len = 4.95
        log_max = math.log10(2000.0)
        ys = [0.22, -0.28, -0.78, -1.28, -1.78]

        # Chinchilla 20x vertical reference dashed line
        x_20 = x_zero + 0.35 + max_len * (math.log10(20.0) / log_max)
        ref_line = DashedLine([x_20, 0.44, 0], [x_20, -2.02, 0], dash_length=0.09, stroke_width=1.6, color=ACCENT_GOLD)
        ref_lbl = mono_text("Chinchilla 20x", font_size=12, color=ACCENT_GOLD, max_width=1.5).move_to([x_20, -2.14, 0])

        bar_grps = []
        for (name, ratio, tag_s, col), yp in zip(entries, ys):
            nm = cn_text(name, font_size=14, color=TEXT_PRIMARY, max_width=3.20).align_to([-5.85, yp, 0], LEFT).set_y(yp)
            bw = 0.35 + max_len * (max(0.0, math.log10(ratio)) / log_max)
            rect = Rectangle(
                width=bw,
                height=0.28,
                fill_color=col,
                fill_opacity=0.84,
                stroke_color=col,
                stroke_width=1.2,
            ).align_to([x_zero, yp, 0], LEFT).set_y(yp)
            tag_m = cn_text(tag_s, font_size=13, color=col, weight="BOLD" if col == ACCENT_GREEN else "NORMAL", max_width=3.35)
            tag_m.next_to(rect, RIGHT, buff=0.16)
            # Clamp right edge strictly inside card (x <= 5.95)
            if tag_m.get_right()[0] > 5.95:
                tag_m.shift(LEFT * (tag_m.get_right()[0] - 5.95))
            bar_grps.append(Group(nm, rect, tag_m))

        self.wait_until_line(7)
        self.play_synced(FadeIn(chart_card, chart_head, ref_line, ref_lbl), FadeIn(bar_grps[0], bar_grps[1]), run_time=0.85)
        self.wait_until_line(8)
        self.play_synced(FadeIn(bar_grps[2], bar_grps[3], shift=RIGHT * 0.16), run_time=0.80)
        self.wait_until_line(9)
        self.play_synced(FadeIn(bar_grps[4], shift=RIGHT * 0.20), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 06: Beyond the Data Wall — Multi-Dimensional Scaling Frontiers
# =============================================================================
class S06NewScalingFrontiers(SyncedScene):
    seg_id = "s06_new_frontiers"
    chapter_tag = "06 / 06"
    section_title = "越过预训练数据墙 · 合成数据、MoE 与测试时计算新前沿"
    category_label = "前沿展望 · 多维缩放"
    style_color = ACCENT_GREEN

    def construct(self):
        self.add_header()

        # Top Data Wall Banner (y in [1.94, 2.86])
        wall_card = make_card(12.3, 0.92, stroke_color=ACCENT_CORAL).move_to([0, 2.40, 0])
        wall_txt = cn_text(
            r"预训练“数据墙”（Data Wall）：高质量公开人类互联网文本逼近枯竭，难以无限扩大纯预训练数据量 $D$！",
            font_size=16,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=11.7,
            align="center",
        ).move_to(wall_card)
        self.play_synced(FadeIn(wall_card, wall_txt, shift=DOWN * 0.10), run_time=0.80)

        # Three Multi-Dimensional Scaling Pillar Cards (y in [-1.58, 1.62])
        pillars = [
            (
                -4.22,
                "01",
                "合成数据与质量缩放",
                r"\text{Data Quality} \uparrow \;\Rightarrow\; \beta_{\mathrm{eff}} \uparrow",
                "• 精细数据清洗与课程配比\n• 强模型合成高质量推理轨迹\n• 提升单词元有效信息密度",
                ACCENT_BLUE,
                3,
            ),
            (
                0.0,
                "02",
                "MoE 稀疏参数缩放",
                r"N_{\mathrm{active}} \ll N_{\mathrm{total}}",
                "• 总知识容量与单步算力解耦\n• Mixtral / DeepSeek-V3 典范\n• 兼得万亿知识与低推理延迟",
                ACCENT_GOLD,
                5,
            ),
            (
                4.22,
                "03",
                "测试时计算缩放",
                r"C_{\mathrm{test}} \uparrow \;\Rightarrow\; \text{Reasoning} \uparrow",
                "• OpenAI o1 / DeepSeek-R1 范式\n• 推理期投入长思维链与验证搜索\n• 开辟独立第三条缩放新轴！",
                ACCENT_GREEN,
                7,
            ),
        ]

        for xpos, num, title, eq_tex, bullets, col, trig_line in pillars:
            self.wait_until_line(trig_line)
            c = make_card(3.92, 3.20, stroke_color=col).move_to([xpos, 0.02, 0])
            n_m = mono_text(num, font_size=22, color=col).move_to(c.get_top() + DOWN * 0.34 + LEFT * 1.48)
            t_m = cn_text(title, font_size=18, color=TEXT_PRIMARY, weight="BOLD", max_width=2.95).move_to(
                c.get_top() + DOWN * 0.34 + RIGHT * 0.25
            )
            sep = Line([xpos - 1.65, 1.00, 0], [xpos + 1.65, 1.00, 0], stroke_width=1.2, color=PANEL_BORDER)
            eq_m = self.math_img(eq_tex, height=0.36, color=col, max_width=3.50).move_to([xpos, 0.48, 0])
            b_m = cn_text(bullets, font_size=14, color=TEXT_SECONDARY, max_width=3.55, line_spacing=1.25).move_to(
                [xpos, -0.68, 0]
            )
            self.play_synced(FadeIn(Group(c, n_m, t_m, sep, eq_m, b_m), shift=UP * 0.16), run_time=0.80)

        # Bottom Grand Takeaway Strip (y in [-2.35, -1.73])
        self.wait_until_line(9)
        final_badge = make_badge(
            r"从 Chinchilla $(N, D)$ 等比例前沿，到推理过训练与多维缩放：算力分配的艺术，正持续定义智能上限！",
            color=ACCENT_GOLD,
            font_size=15,
            max_width=12.35,
        ).move_to([0, -2.04, 0])
        self.play_synced(FadeIn(final_badge, shift=UP * 0.12), run_time=0.85)

        self.finish_sync()
