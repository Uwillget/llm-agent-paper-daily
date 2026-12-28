#!/usr/bin/env python3
"""
Episode 009 — Chain-of-Thought Prompting Elicits Reasoning in Large Language Models
(Wei et al., NeurIPS 2022, arXiv:2201.11903)
+ Serial Computation Depth (TC^0 vs O(T*L)) & Modern Test-Time Scaling Evolution.
6-Scene Public-Shareable Explainer Video with True LaTeX Subtitles/UI and Zero-Overlap Layouts.
"""

from manim import (
    VGroup,
    Group,
    Text,
    Line,
    Arrow,
    RoundedRectangle,
    FadeIn,
    FadeOut,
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
# Scene 01: Intro — Why 540B LLMs Fail Elementary Math & Figure 1 Paradigm Shift
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 06"
    section_title = "反直觉悬念 · 几行草稿纸解锁千亿大模型推理潜能"
    category_label = "核心直觉 · 思维链"
    style_color = ACCENT_BLUE

    def construct(self):
        # Phase A: Hero Title Card (Lines 0-3)
        top_rule = Line([-6.5, 3.45, 0], [6.5, 3.45, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge(
            "NeurIPS 2022 · Google Research · 思维链与测试时推理范式起源",
            color=ACCENT_GOLD,
            font_size=17,
            max_width=11.2,
        ).move_to([0, 2.86, 0])

        main_title = cn_text(
            "Chain-of-Thought Prompting Elicits Reasoning",
            font_size=40,
            color=TEXT_PRIMARY,
            weight="BOLD",
            max_width=12.2,
        ).move_to([0, 1.98, 0])

        sub_meta = cn_text(
            "Jason Wei, Xuezhi Wang, Dale Schuurmans, Quoc V. Le, Denny Zhou et al. (arXiv:2201.11903)",
            font_size=17,
            color=ACCENT_BLUE,
            max_width=11.8,
        ).next_to(main_title, DOWN, buff=0.22)

        self.play_synced(FadeIn(top_rule), FadeIn(venue_badge, shift=DOWN * 0.15), run_time=0.6)
        self.play_synced(FadeIn(main_title, shift=UP * 0.10), FadeIn(sub_meta, shift=UP * 0.10), run_time=0.95)

        self.wait_until_line(1)
        hero_eq = self.math_img(
            r"\text{PaLM 540B (GSM8K):}\quad 17.9\%\ (\text{Standard}) \;\xrightarrow{\;\text{8 CoT Exemplars}\;}\; 56.9\%\ (\text{New SOTA!})",
            height=0.58,
            color=ACCENT_GREEN,
            max_width=11.8,
        ).move_to([0, 0.35, 0])
        self.play_synced(FadeIn(hero_eq, shift=UP * 0.12), run_time=0.9)

        self.wait_until_line(2)
        pillars = [
            ("01", "零梯度更新", "完全冻结 540B 参数\n不微调任何模型权重", ACCENT_BLUE),
            ("02", "仅 8 个示例", "在答案前补上几行\n自然语言推导步骤", ACCENT_GOLD),
            ("03", "正面击败 SOTA", r"超越微调 GPT-3 + Verifier" + "\n" + r"此前创下的 $55\%$ 纪录", ACCENT_GREEN),
        ]
        pillar_grp = Group()
        for xpos, (num, pt, pd, col) in zip([-4.22, 0.0, 4.22], pillars):
            c = make_card(3.90, 1.85, stroke_color=col).move_to([xpos, -1.25, 0])
            n_m = mono_text(num, font_size=22, color=col, max_width=0.9).move_to(c.get_top() + DOWN * 0.34 + LEFT * 1.42)
            t_m = cn_text(pt, font_size=19, color=TEXT_PRIMARY, weight="BOLD", max_width=2.8).move_to(c.get_top() + DOWN * 0.34 + RIGHT * 0.25)
            d_m = cn_text(pd, font_size=15, color=TEXT_SECONDARY, max_width=3.5, align="center").move_to(c.get_center() + DOWN * 0.32)
            pillar_grp.add(Group(c, n_m, t_m, d_m))
        self.play_synced(FadeIn(pillar_grp, shift=UP * 0.16), run_time=0.85)

        # Phase B: Original Figure 1 Showcase (Lines 4-10)
        self.wait_until_line(4)
        hero_all = Group(top_rule, venue_badge, main_title, sub_meta, hero_eq, pillar_grp)
        self.play_synced(FadeOut(hero_all), run_time=0.55)

        self.add_header()
        fig1_frame = make_paper_frame(
            self.assets_dir / "fig1_standard_vs_cot.png",
            caption="原论文 Figure 1：标准 Few-Shot 提示直接猜错 (27) vs 思维链逐步拆解算对 (9)",
            max_width=11.6,
            max_height=2.25,
            border_color=ACCENT_GOLD,
        )
        fig1_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(fig1_frame, shift=DOWN * 0.12), run_time=0.85)

        self.wait_until_line(6)
        std_card = make_card(5.95, 1.98, stroke_color=ACCENT_CORAL).move_to([-3.22, -1.24, 0])
        std_head = cn_text(
            "标准提示：直接映射问题到最终数字",
            font_size=17,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=5.55,
        ).move_to(std_card.get_top() + DOWN * 0.34)
        std_body = cn_text(
            "• 提示示例仅含“问题 → 最终答案”，缺少中间演算过程\n"
            + r"• 苹果题直接错答 $27$；PaLM 540B 在 GSM8K 仅 $17.9\%$",
            font_size=15,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([-3.22, -1.46, 0])
        self.play_synced(FadeIn(Group(std_card, std_head, std_body), shift=UP * 0.12), run_time=0.8)

        self.wait_until_line(8)
        cot_card = make_card(5.95, 1.98, stroke_color=ACCENT_GREEN).move_to([3.22, -1.24, 0])
        cot_head = cn_text(
            "思维链提示：先写出自然语言推导步骤",
            font_size=17,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=5.55,
        ).move_to(cot_card.get_top() + DOWN * 0.34)
        cot_body = cn_text(
            r"• 两步拆解：$23 - 20 = 3$，再算 $3 + 6 = 9$，稳准命中！" + "\n"
            + r"• 零微调飙升至 $56.9\%$，击败微调 GPT-3 + Verifier ($55\%$)",
            font_size=15,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([3.22, -1.46, 0])
        self.play_synced(FadeIn(Group(cot_card, cot_head, cot_body), shift=UP * 0.12), run_time=0.8)

        self.finish_sync()


# =============================================================================
# Scene 02: First-Principles Theory — Fixed-Depth TC^0 vs Dynamic Serial Compute
# =============================================================================
class S02ComputationalDepthTheory(SyncedScene):
    seg_id = "s02_computational_depth_theory"
    chapter_tag = "02 / 06"
    section_title = "第一性原理 · 固定电路深度 $\\mathrm{TC}^0$ 与动态串行算力"
    category_label = "理论机理 · 计算深度"
    style_color = ACCENT_PURPLE

    def construct(self):
        self.add_header()

        # Left Top Card: Fixed-Depth Single Forward Pass (TC^0 Bottleneck)
        l_card = make_card(5.95, 2.38, stroke_color=ACCENT_CORAL).move_to([-3.22, 1.66, 0])
        l_head = cn_text(
            r"标准单步预测：固定 $L$ 层电路（$\mathrm{TC}^0$ 瓶颈）",
            font_size=17,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=5.55,
        ).move_to(l_card.get_top() + DOWN * 0.34)

        b_x = make_card(1.15, 0.56, stroke_color=ACCENT_BLUE, corner_radius=0.10).move_to([-5.25, 1.66, 0])
        b_x_t = cn_text(r"$x$", font_size=17, color=ACCENT_BLUE, max_width=0.9).move_to(b_x)
        b_l = make_card(2.10, 0.62, stroke_color=ACCENT_CORAL, corner_radius=0.10).move_to([-3.22, 1.66, 0])
        b_l_t = cn_text(r"固定 $L$ 层", font_size=15, color=ACCENT_CORAL, weight="BOLD", max_width=1.9).move_to(b_l)
        b_y = make_card(1.15, 0.56, stroke_color=ACCENT_CORAL, corner_radius=0.10).move_to([-1.19, 1.66, 0])
        b_y_t = cn_text(r"$y$ ?", font_size=17, color=ACCENT_CORAL, max_width=0.9).move_to(b_y)
        arr1 = Arrow(b_x.get_right(), b_l.get_left(), buff=0.06, stroke_width=2.2, color=TEXT_MUTED, max_tip_length_to_length_ratio=0.25)
        arr2 = Arrow(b_l.get_right(), b_y.get_left(), buff=0.06, stroke_width=2.2, color=ACCENT_CORAL, max_tip_length_to_length_ratio=0.25)

        l_foot = cn_text(
            r"深度恒为常数 $O(L)$：擅长并行检索，难以一步压缩多步串行推导",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.55,
            align="center",
        ).move_to([-3.22, 0.86, 0])

        self.wait_until_line(2)
        self.play_synced(
            FadeIn(Group(l_card, l_head, b_x, b_x_t, b_l, b_l_t, b_y, b_y_t, l_foot)),
            GrowArrow(arr1),
            GrowArrow(arr2),
            run_time=0.9,
        )

        # Right Top Card: CoT Autoregressive Unrolling (Dynamic O(T * L) Depth)
        r_card = make_card(5.95, 2.38, stroke_color=ACCENT_GREEN).move_to([3.22, 1.66, 0])
        r_head = cn_text(
            r"思维链自回归展开：动态深度 $O(T \cdot L)$",
            font_size=17,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=5.55,
        ).move_to(r_card.get_top() + DOWN * 0.34)

        node_specs = [
            (r"$x$", ACCENT_BLUE, 0.90),
            (r"$z_1$", ACCENT_GOLD, 2.04),
            (r"$z_2$", ACCENT_GOLD, 3.18),
            (r"$z_T$", ACCENT_GOLD, 4.32),
            (r"$y$", ACCENT_GREEN, 5.46),
        ]
        chain_nodes = []
        chain_grp = Group()
        for lbl, col, xpos in node_specs:
            box = make_card(0.76, 0.54, stroke_color=col, corner_radius=0.10).move_to([xpos, 1.66, 0])
            txt = cn_text(lbl, font_size=16, color=col, weight="BOLD", max_width=0.65).move_to(box)
            chain_nodes.append(box)
            chain_grp.add(Group(box, txt))
        chain_arrows = VGroup(
            *[
                Arrow(
                    chain_nodes[i].get_right(),
                    chain_nodes[i + 1].get_left(),
                    buff=0.04,
                    stroke_width=2.0,
                    color=ACCENT_GREEN,
                    max_tip_length_to_length_ratio=0.30,
                )
                for i in range(len(chain_nodes) - 1)
            ]
        )
        r_foot = cn_text(
            r"每步将 $z_t$ 写入 KV Cache 草稿再送入 $L$ 层，动态突破 $\mathrm{TC}^0$！",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.55,
            align="center",
        ).move_to([3.22, 0.86, 0])

        self.wait_until_line(6)
        self.play_synced(
            FadeIn(Group(r_card, r_head, chain_grp, r_foot)),
            FadeIn(chain_arrows),
            run_time=0.9,
        )

        # Center Display Equation: Latent Reasoning Marginalization
        self.wait_until_line(7)
        eq_card = make_card(12.38, 1.24, stroke_color=ACCENT_GOLD).move_to([0, -0.36, 0])
        eq_img = self.math_img(
            r"P(y \mid x) \;=\; \sum_{z=(z_1,\dots,z_T)} P(y \mid z, x)\, P(z \mid x) \;=\; \sum_{z} P(y \mid z_{1:T}, x) \prod_{t=1}^{T} P(z_t \mid z_{<t}, x)",
            height=0.72,
            color=ACCENT_GOLD,
            max_width=11.8,
        ).move_to(eq_card)
        self.play_synced(FadeIn(Group(eq_card, eq_img), shift=UP * 0.12), run_time=0.85)

        # Bottom Adaptive Test-Time Compute Badges
        self.wait_until_line(10)
        b_left = make_card(5.95, 1.12, stroke_color=ACCENT_BLUE).move_to([-3.22, -1.72, 0])
        b_left_t = cn_text(
            r"自适应测试时算力：难题生成更长 $z_{1:T}$，按需扩张串行深度 $T \cdot L$",
            font_size=15,
            color=TEXT_PRIMARY,
            max_width=5.55,
            align="center",
        ).move_to(b_left)
        self.play_synced(FadeIn(Group(b_left, b_left_t), shift=UP * 0.12), run_time=0.75)

        self.wait_until_line(11)
        b_right = make_card(5.95, 1.12, stroke_color=ACCENT_GREEN).move_to([3.22, -1.72, 0])
        b_right_t = cn_text(
            r"Table 3 实证：一步题 SingleOp $94.1\% \to 94.1\%$；多步题 MultiArith $42.2\% \to \mathbf{94.7\%}$！",
            font_size=14,
            color=ACCENT_GREEN,
            max_width=5.55,
            align="center",
        ).move_to(b_right)
        self.play_synced(FadeIn(Group(b_right, b_right_t), shift=UP * 0.12), run_time=0.75)

        self.finish_sync()


# =============================================================================
# Scene 03: Original Figure 4 & Figure 2 — Emergent Threshold around ~62B-100B+
# =============================================================================
class S03EmergentScaleThreshold(SyncedScene):
    seg_id = "s03_emergent_scale_threshold"
    chapter_tag = "03 / 06"
    section_title = "原文精读 · Figure 4 规模涌现相变与 GSM8K 破纪录"
    category_label = "原文图表 · 规模涌现"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Left Column: Tall Figure 4 (3x3 Scaling Grid)
        fig4_frame = make_paper_frame(
            self.assets_dir / "fig4_arithmetic_scaling.png",
            caption="原论文 Figure 4：算术推理规模涌现曲线",
            max_width=4.60,
            max_height=4.42,
            border_color=ACCENT_BLUE,
        )
        fig4_frame.next_to([-3.85, 2.88, 0], DOWN, buff=0.0)

        self.wait_until_line(1)
        self.play_synced(FadeIn(fig4_frame, shift=RIGHT * 0.14), run_time=0.9)

        # Right Bottom Card 1: Small Model Degradation (<= 8B)
        self.wait_until_line(3)
        sm_card = make_card(7.20, 1.16, stroke_color=ACCENT_CORAL).move_to([2.65, -0.58, 0])
        sm_head = cn_text(
            r"小模型反效应（$\le 8\mathrm{B}$）：思维链反而掉点！",
            font_size=16,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=6.80,
        ).move_to(sm_card.get_top() + DOWN * 0.28)
        sm_body = cn_text(
            r"PaLM 8B ($4.9\% \to 4.1\%$)、GPT-3 6.7B ($4.0\% \to 2.4\%$)：语句流畅但逻辑错乱带偏答案",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=6.80,
        ).move_to([2.65, -0.78, 0])
        self.play_synced(FadeIn(Group(sm_card, sm_head, sm_body), shift=UP * 0.12), run_time=0.8)

        # Right Bottom Card 2: Emergent Phase Transition (62B - 540B)
        self.wait_until_line(6)
        em_card = make_card(7.20, 1.14, stroke_color=ACCENT_GREEN).move_to([2.65, -1.80, 0])
        em_head = cn_text(
            r"$62\mathrm{B}\sim 100\mathrm{B}+$ 尖锐相变：蓝色曲线陡峭跃升！",
            font_size=16,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=6.80,
        ).move_to(em_card.get_top() + DOWN * 0.28)
        em_body = cn_text(
            r"GSM8K：PaLM 62B $29.9\%$、GPT-3 175B $46.9\%$、PaLM 540B $\mathbf{56.9\%}$（外接计算器 $58.6\%$）",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=6.80,
        ).move_to([2.65, -2.00, 0])
        self.play_synced(FadeIn(Group(em_card, em_head, em_body), shift=UP * 0.12), run_time=0.8)

        # Right Top: Original Figure 2 GSM8K SOTA Comparison
        self.wait_until_line(9)
        fig2_frame = make_paper_frame(
            self.assets_dir / "fig2_gsm8k_sota.png",
            caption="原论文 Figure 2：8 示例 CoT 击败微调 + 验证器 (55%)",
            max_width=6.20,
            max_height=2.06,
            border_color=ACCENT_GOLD,
        )
        fig2_frame.next_to([2.65, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(fig2_frame, shift=DOWN * 0.12), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 04: Original Figure 5 — Ablation Controls & Robustness Verdict
# =============================================================================
class S04AblationControls(SyncedScene):
    seg_id = "s04_ablation_controls"
    chapter_tag = "04 / 06"
    section_title = "原文精读 · Figure 5 三组对照消融实验的终极裁决"
    category_label = "原文图表 · 消融验证"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Left Column: Original Figure 5 Bar Chart
        fig5_frame = make_paper_frame(
            self.assets_dir / "fig5_ablations.png",
            caption="原论文 Figure 5：LaMDA 137B 与 PaLM 540B 消融对比",
            max_width=4.60,
            max_height=4.35,
            border_color=ACCENT_GOLD,
        )
        fig5_frame.next_to([-3.75, 2.88, 0], DOWN, buff=0.0)

        self.wait_until_line(1)
        self.play_synced(FadeIn(fig5_frame, shift=RIGHT * 0.14), run_time=0.85)

        # Right Column: 3 Stacked Ablation Cards + Verdict Card
        ab_specs = [
            (
                2,
                2.18,
                ACCENT_ORANGE,
                "消融 1 · Equation Only（仅输出数学算式）",
                r"LaMDA $5.4\%$（反降）/ PaLM $\approx 21\%$：复杂题含干扰项，难跳过文字直译方程",
            ),
            (
                5,
                0.82,
                ACCENT_CORAL,
                "消融 2 · Variable Compute Only（仅输出等长省略号）",
                r"LaMDA $6.4\%$ / PaLM $\approx 18\%$（躺平基线）：空转额外前向算力毫无增益！",
            ),
            (
                7,
                -0.54,
                ACCENT_PURPLE,
                "消融 3 · Reasoning After Answer（先答后解）",
                r"LaMDA $6.1\%$ / PaLM $\approx 18\%$（打回原形）：驳斥“仅激活知识”，因果前置关键！",
            ),
        ]
        for trig, ypos, col, title, body in ab_specs:
            self.wait_until_line(trig)
            c = make_card(7.35, 1.20, stroke_color=col).move_to([2.55, ypos, 0])
            t = cn_text(title, font_size=16, color=col, weight="BOLD", max_width=6.95).move_to(c.get_top() + DOWN * 0.30)
            b = cn_text(body, font_size=14, color=TEXT_PRIMARY, max_width=6.95).move_to([2.55, ypos - 0.22, 0])
            self.play_synced(FadeIn(Group(c, t, b), shift=LEFT * 0.14), run_time=0.8)

        self.wait_until_line(10)
        verdict = make_card(7.35, 1.02, stroke_color=ACCENT_GREEN).move_to([2.55, -1.80, 0])
        v_txt = cn_text(
            r"终极结论（$56.9\%$）：自然语言语义拆解 + 因果前置状态传递（且跨标注者鲁棒，Fig. 6）",
            font_size=15,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=6.95,
            align="center",
        ).move_to(verdict)
        self.play_synced(FadeIn(Group(verdict, v_txt), shift=UP * 0.12), run_time=0.8)

        self.finish_sync()


# =============================================================================
# Scene 05: Original Figure 7 Commonsense & Figure 8 Symbolic OOD Generalization
# =============================================================================
class S05CommonsenseAndOod(SyncedScene):
    seg_id = "s05_commonsense_and_ood"
    chapter_tag = "05 / 06"
    section_title = "原文精读 · Figure 7 常识跨界与 Figure 8 符号长度外推"
    category_label = "原文图表 · 跨界与 OOD"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        # Phase A: Figure 7 Commonsense Benchmarks (Lines 0-4)
        fig7_frame = make_paper_frame(
            self.assets_dir / "fig7_commonsense.png",
            caption="原论文 Figure 7：PaLM 跨五项常识与具身规划基准的表现 (CSQA / StrategyQA / Date / Sports / SayCan)",
            max_width=11.8,
            max_height=2.22,
            border_color=ACCENT_BLUE,
        )
        fig7_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)

        self.wait_until_line(1)
        self.play_synced(FadeIn(fig7_frame, shift=DOWN * 0.12), run_time=0.85)

        cs_specs = [
            (2, -4.22, ACCENT_GREEN, "StrategyQA 多跳问答", r"PaLM 540B 冲上 $\mathbf{77.8\%}$" + "\n" + r"超越旧监督 SOTA ($69.4\%$)"),
            (3, 0.0, ACCENT_GOLD, "Sports 体育常识", r"飙升至 $\mathbf{95.4\%}$" + "\n" + r"大幅击败人类爱好者 ($84\%$)"),
            (4, 4.22, ACCENT_BLUE, "Date / SayCan vs CSQA", r"日期 $65.3\%$、机器人 $91.7\%$" + "\n" + r"单跳检索 CSQA 增幅甚微"),
        ]
        cs_grp = Group()
        for trig, xpos, col, qt, qd in cs_specs:
            self.wait_until_line(trig)
            c = make_card(3.92, 1.98, stroke_color=col).move_to([xpos, -1.18, 0])
            t = cn_text(qt, font_size=17, color=col, weight="BOLD", max_width=3.55).move_to(c.get_top() + DOWN * 0.36)
            d = cn_text(qd, font_size=15, color=TEXT_PRIMARY, max_width=3.55, align="center").move_to(c.get_center() + DOWN * 0.24)
            card_item = Group(c, t, d)
            cs_grp.add(card_item)
            self.play_synced(FadeIn(card_item, shift=UP * 0.14), run_time=0.75)

        # Phase B: Transition to Figure 8 Symbolic OOD Length Generalization (Lines 5-10)
        self.wait_until_line(5)
        self.play_synced(FadeOut(Group(fig7_frame, cs_grp)), run_time=0.55)

        fig8_frame = make_paper_frame(
            self.assets_dir / "fig8_symbolic_ood.png",
            caption="原论文 Figure 8：2 步示教 → 4 步 OOD 外推",
            max_width=4.60,
            max_height=4.42,
            border_color=ACCENT_GREEN,
        )
        fig8_frame.next_to([-3.75, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(fig8_frame, shift=RIGHT * 0.14), run_time=0.85)

        self.wait_until_line(6)
        ood_pill = make_badge(
            "严苛分布外设定：提示示例仅含 2 步，测试时拉长至从未见过的 4 步！",
            color=ACCENT_GOLD,
            font_size=15,
            max_width=7.35,
        ).move_to([2.55, 2.40, 0])
        self.play_synced(FadeIn(ood_pill, shift=DOWN * 0.10), run_time=0.7)

        self.wait_until_line(7)
        lc_card = make_card(7.35, 1.66, stroke_color=ACCENT_BLUE).move_to([2.55, 0.94, 0])
        lc_head = cn_text(
            "任务一 · 末字母拼接（Last Letter Concatenation）",
            font_size=17,
            color=ACCENT_BLUE,
            weight="BOLD",
            max_width=6.95,
        ).move_to(lc_card.get_top() + DOWN * 0.32)
        lc_body = cn_text(
            r"• 域内 2 词：标准提示 $7.6\%$ → CoT $\mathbf{99.4\%}$" + "\n"
            + r"• 分布外 4 词（OOD）：标准彻底归零 $\mathbf{0.0\%}$ → CoT 飙升至 $\mathbf{63.0\%}$！",
            font_size=15,
            color=TEXT_PRIMARY,
            max_width=6.95,
        ).move_to([2.55, 0.72, 0])
        self.play_synced(FadeIn(Group(lc_card, lc_head, lc_body), shift=LEFT * 0.14), run_time=0.8)

        self.wait_until_line(8)
        cf_card = make_card(7.35, 1.98, stroke_color=ACCENT_GREEN).move_to([2.55, -1.16, 0])
        cf_head = cn_text(
            "任务二 · 硬币翻转状态追踪（Coin Flip State Tracking）",
            font_size=17,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=6.95,
        ).move_to(cf_card.get_top() + DOWN * 0.34)
        cf_body = cn_text(
            r"• 域内 2 步：PaLM 540B CoT 达 $\mathbf{100.0\%}$（LaMDA $49.0\% \to 99.6\%$）" + "\n"
            + r"• 分布外 4 步（OOD）：标准退化为瞎猜 $54.8\%$ → CoT 稳居 $\mathbf{90.2\%}$！",
            font_size=15,
            color=TEXT_PRIMARY,
            max_width=6.95,
        ).move_to([2.55, -1.38, 0])
        self.play_synced(FadeIn(Group(cf_card, cf_head, cf_body), shift=LEFT * 0.14), run_time=0.8)

        self.finish_sync()


# =============================================================================
# Scene 06: Critical Critique & Modern Evolution to Test-Time Scaling Era
# =============================================================================
class S06CritiqueAndTestTimeEra(SyncedScene):
    seg_id = "s06_critique_and_test_time_era"
    chapter_tag = "06 / 06"
    section_title = "批判反思与演进 · 从单链提示迈向测试时扩展新时代"
    category_label = "前沿演进 · 推理时代"
    style_color = ACCENT_GREEN

    def construct(self):
        self.add_header()

        # Top Section Label + 3 Critique Cards
        crit_lbl = cn_text(
            "冷静审视 · 原始思维链的三大核心局限",
            font_size=16,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=8.0,
        ).move_to([0, 2.70, 0])
        self.play_synced(FadeIn(crit_lbl), run_time=0.5)

        crit_specs = [
            (
                1,
                -4.22,
                ACCENT_CORAL,
                "01 非忠实推理",
                "文字链条未必反映真实计算\n选择题易先定选项再事后找补",
            ),
            (
                3,
                0.0,
                ACCENT_ORANGE,
                "02 单链误差雪球",
                r"贪心单链错一步全盘崩塌" + "\n" + r"原论文 $46\%$ 错例毁于单步小错",
            ),
            (
                5,
                4.22,
                ACCENT_PURPLE,
                "03 规模与排序敏感",
                r"依赖 $\sim 100\mathrm{B}$ 以上预训练规模" + "\n" + "状态任务受示例排序方差影响",
            ),
        ]
        for trig, xpos, col, title, body in crit_specs:
            self.wait_until_line(trig)
            c = make_card(3.92, 1.98, stroke_color=col).move_to([xpos, 1.42, 0])
            t = cn_text(title, font_size=17, color=col, weight="BOLD", max_width=3.55).move_to(c.get_top() + DOWN * 0.36)
            b = cn_text(body, font_size=14, color=TEXT_PRIMARY, max_width=3.55, align="center").move_to(c.get_center() + DOWN * 0.24)
            self.play_synced(FadeIn(Group(c, t, b), shift=UP * 0.14), run_time=0.75)

        # Bottom Section Label + 3 Evolution Nodes Connected by Arrows
        self.wait_until_line(6)
        evo_lbl = cn_text(
            "破局演进 · 从单链 Prompting 迈向 Test-Time Scaling Law",
            font_size=16,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=10.0,
        ).move_to([0, 0.08, 0])
        self.play_synced(FadeIn(evo_lbl), run_time=0.55)

        evo_specs = [
            (
                7,
                -4.36,
                ACCENT_BLUE,
                "Self-Consistency (2022)",
                r"采样多条 $z^{(k)}$ 多数投票" + "\n"
                + r"近似 $\sum_z P(y\mid z,x)P(z\mid x)$" + "\n"
                + r"GSM8K 跃至 $\mathbf{74.4\%}$！",
            ),
            (
                9,
                0.0,
                ACCENT_GOLD,
                "Tree of Thoughts (2023)",
                "打破单向线性文本束缚\n分支展开与状态价值评估\n支持失败回溯的显式搜索",
            ),
            (
                10,
                4.36,
                ACCENT_GREEN,
                "RL 长思维链 (o1 / R1)",
                "可验证结果奖励强化学习\n自主涌现反思与自我验证\n开启 Test-Time Scaling 定律",
            ),
        ]
        evo_boxes = []
        for idx, (trig, xpos, col, title, body) in enumerate(evo_specs):
            self.wait_until_line(trig)
            c = make_card(3.68, 2.04, stroke_color=col).move_to([xpos, -1.26, 0])
            t = cn_text(title, font_size=16, color=col, weight="BOLD", max_width=3.35).move_to(c.get_top() + DOWN * 0.34)
            b = cn_text(body, font_size=14, color=TEXT_PRIMARY, max_width=3.35, align="center").move_to(c.get_center() + DOWN * 0.24)
            evo_boxes.append(c)
            anims = [FadeIn(Group(c, t, b), shift=UP * 0.14)]
            if idx > 0:
                arr = Arrow(
                    evo_boxes[idx - 1].get_right(),
                    c.get_left(),
                    buff=0.06,
                    stroke_width=2.6,
                    color=ACCENT_GREEN,
                    max_tip_length_to_length_ratio=0.28,
                )
                anims.append(GrowArrow(arr))
            self.play_synced(*anims, run_time=0.8)

        self.finish_sync()
