#!/usr/bin/env python3
"""
Episode 014 — DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning
(DeepSeek-AI, 2025, arXiv:2501.12948).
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
# Scene 01: Intro — From CoT & ToT to Pure-RL Self-Evolving Reasoning
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 06"
    section_title = "从思维链到纯强化学习 · 模型能否自己学会思考？"
    category_label = "核心直觉 · 范式跃迁"
    style_color = ACCENT_BLUE

    def construct(self):
        top_rule = Line([-6.5, 3.45, 0], [6.5, 3.45, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge(
            "DeepSeek-AI 2025 · 纯强化学习推理涌现里程碑 (arXiv:2501.12948)",
            color=ACCENT_GOLD,
            font_size=17,
            max_width=10.8,
        )
        venue_badge.move_to([0, 2.82, 0])

        main_title = Text(
            "DeepSeek-R1: Pure RL Reasoning",
            font="Noto Sans CJK SC",
            font_size=44,
            weight="BOLD",
            color=TEXT_PRIMARY,
        ).move_to([0, 1.96, 0])

        sub_meta = cn_text(
            "从人工思维链模仿，跃迁至 GRPO 群组相对策略优化与自主反思演化",
            font_size=18,
            color=ACCENT_BLUE,
            max_width=11.6,
        ).next_to(main_title, DOWN, buff=0.20)

        self.play_synced(FadeIn(top_rule), FadeIn(venue_badge, shift=DOWN * 0.14), run_time=0.6)
        self.play_synced(Write(main_title), FadeIn(sub_meta, shift=UP * 0.12), run_time=1.0)

        # Paradigm progression strip: CoT -> ToT -> DeepSeek-R1 Pure RL
        p1_box = make_card(3.55, 1.52, stroke_color=TEXT_MUTED).move_to([-4.35, -0.35, 0])
        p1_h = cn_text("CoT 思维链", font_size=20, color=TEXT_PRIMARY, weight="BOLD", max_width=3.2).move_to(p1_box.get_top() + DOWN * 0.40)
        p1_d = cn_text("靠人工提示词或示范\n诱导模型分步写出过程", font_size=15, color=TEXT_SECONDARY, max_width=3.2, align="center").move_to(p1_box.get_center() + DOWN * 0.25)
        p1 = Group(p1_box, p1_h, p1_d)

        p2_box = make_card(3.55, 1.52, stroke_color=ACCENT_GOLD).move_to([0.0, -0.35, 0])
        p2_h = cn_text("ToT 思维树", font_size=20, color=ACCENT_GOLD, weight="BOLD", max_width=3.2).move_to(p2_box.get_top() + DOWN * 0.40)
        p2_d = cn_text("靠外部搜索脚本强行\n驱动前瞻评估与回溯", font_size=15, color=TEXT_SECONDARY, max_width=3.2, align="center").move_to(p2_box.get_center() + DOWN * 0.25)
        p2 = Group(p2_box, p2_h, p2_d)

        arr12 = Arrow(p1_box.get_right() + RIGHT * 0.06, p2_box.get_left() + LEFT * 0.06, buff=0.0, stroke_width=3, color=ACCENT_GOLD)

        p3_box = make_card(3.65, 1.52, stroke_color=ACCENT_GREEN, stroke_width=2.4).move_to([4.40, -0.35, 0])
        p3_h = cn_text("DeepSeek-R1 (Pure RL)", font_size=19, color=ACCENT_GREEN, weight="BOLD", max_width=3.35).move_to(p3_box.get_top() + DOWN * 0.40)
        p3_d = cn_text("零人类思维链示范\n纯结果激励自发涌现反思！", font_size=15, color=TEXT_PRIMARY, max_width=3.35, align="center").move_to(p3_box.get_center() + DOWN * 0.25)
        p3 = Group(p3_box, p3_h, p3_d)

        arr23 = Arrow(p2_box.get_right() + RIGHT * 0.06, p3_box.get_left() + LEFT * 0.06, buff=0.0, stroke_width=3, color=ACCENT_GREEN)

        self.play_synced(FadeIn(p1, shift=UP * 0.14), run_time=0.65)
        self.wait_until_line(1)
        self.play_synced(GrowArrow(arr12), FadeIn(p2, shift=UP * 0.14), run_time=0.75)

        cap_pill = make_badge(
            "核心瓶颈：人类先验难以规模化标注，且锁死了模型推理探索上限",
            color=ACCENT_CORAL,
            font_size=16,
            max_width=10.8,
        ).move_to([0, -1.82, 0])
        self.wait_until_line(2)
        self.play_synced(FadeIn(cap_pill, shift=UP * 0.10), run_time=0.7)

        self.wait_until_line(4)
        self.play_synced(
            FadeOut(cap_pill),
            GrowArrow(arr23),
            FadeIn(p3, shift=UP * 0.16),
            run_time=0.85,
        )

        # Headline benchmark parity banner + 3 core pillars
        self.wait_until_line(6)
        title_grp = Group(venue_badge, main_title, sub_meta)
        parity_pill = make_badge(
            r"开源旗舰全面追平 OpenAI-o1：AIME $79.8\%$ · MATH-500 $97.3\%$ · Codeforces $96.3\%$",
            color=ACCENT_GREEN,
            font_size=17,
            max_width=12.1,
        ).move_to([0, 1.56, 0])

        self.play_synced(
            FadeOut(top_rule, p1, p2, p3, arr12, arr23),
            title_grp.animate.scale(0.66).move_to([0, 3.04, 0]),
            FadeIn(parity_pill, shift=UP * 0.12),
            run_time=0.9,
        )

        self.wait_until_line(7)
        q_specs = [
            ("01", "无 Critic 的 GRPO", "群组相对优势斩掉价值网络\n规则验证杜绝神经奖励作弊", ACCENT_BLUE),
            ("02", "纯 RL 顿悟时刻", r"AIME 从 $15.6\%$ 飙至 $77.9\%$" + "\n自发涌现反思与万词长思考", ACCENT_GOLD),
            ("03", "蒸馏法则与失败清单", r"$32\mathrm{B}$ 蒸馏碾压直接 RL" + "\n复盘 PRM 与 MCTS 折戟真相", ACCENT_GREEN),
        ]
        xs = [-4.22, 0.0, 4.22]
        cards = Group()
        for xpos, (num, qt, qd, col) in zip(xs, q_specs):
            c = make_card(3.92, 2.38, stroke_color=col).move_to([xpos, -0.72, 0])
            n_m = mono_text(num, font_size=24, color=col).move_to(c.get_top() + DOWN * 0.36 + LEFT * 1.42)
            qt_m = cn_text(qt, font_size=20, color=TEXT_PRIMARY, weight="BOLD", max_width=3.52).move_to(c.get_center() + UP * 0.24)
            qd_m = cn_text(qd, font_size=15, color=TEXT_SECONDARY, max_width=3.52, align="center").move_to(c.get_center() + DOWN * 0.56)
            cards.add(Group(c, n_m, qt_m, qd_m))
        self.play_synced(FadeIn(cards, shift=UP * 0.18), run_time=0.9)

        self.finish_sync()


# =============================================================================
# Scene 02: First-Principles GRPO — Eliminating PPO's Giant Critic Network
# =============================================================================
class S02GrpoMathNoCritic(SyncedScene):
    seg_id = "s02_grpo_math_no_critic"
    chapter_tag = "02 / 06"
    section_title = "第一性原理 · GRPO 如何斩掉庞大的 PPO 价值网络？"
    category_label = "数学核心 · 群组优势"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        fig3_frame = make_paper_frame(
            self.assets_dir / "fig3_ppo_vs_grpo.png",
            caption="原论文 Figure 3：(上) PPO 需额外训练同等规模 Value Model + GAE；(下) GRPO 直接用群组采样得分估计相对优势",
            max_width=11.0,
            max_height=2.18,
            border_color=ACCENT_BLUE,
        )
        fig3_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(fig3_frame, shift=DOWN * 0.12), run_time=0.85)

        # Bottom Left Card: PPO's 3 Structural Bottlenecks on Long CoT
        ppo_card = make_card(5.95, 2.28, stroke_color=ACCENT_CORAL).move_to([-3.22, -1.20, 0])
        ppo_head = cn_text(
            "传统 PPO 在长思维链 RL 的三重死结",
            font_size=17,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=5.55,
        ).move_to(ppo_card.get_top() + DOWN * 0.34)

        b1 = cn_text(
            r"① 额外养 $671\mathrm{B}$ Critic 价值网络 → 显存算力翻倍",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([-3.22, -0.96, 0])
        b2 = cn_text(
            "② 中途随时反思推翻前文 → 局部前缀猜不准最终奖惩",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([-3.22, -1.44, 0])
        b3 = cn_text(
            r"③ 逐词 $\mathrm{KL}$ 写入稠密奖励 → 隐式惩罚长输出",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([-3.22, -1.92, 0])

        self.wait_until_line(1)
        self.play_synced(FadeIn(ppo_card, ppo_head, shift=UP * 0.10), run_time=0.7)
        self.wait_until_line(2)
        self.play_synced(FadeIn(b1, shift=RIGHT * 0.10), run_time=0.65)
        self.wait_until_line(3)
        self.play_synced(FadeIn(b2, shift=RIGHT * 0.10), run_time=0.65)
        self.wait_until_line(4)
        self.play_synced(FadeIn(b3, shift=RIGHT * 0.10), run_time=0.65)

        # Bottom Right Card: GRPO Exact Equations & Verifiable Rule Rewards
        grpo_card = make_card(6.00, 2.28, stroke_color=ACCENT_GREEN).move_to([3.22, -1.20, 0])
        grpo_head = cn_text(
            r"GRPO：采样 $G$ 条轨迹，零 Critic 群组归一化",
            font_size=17,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=5.60,
        ).move_to(grpo_card.get_top() + DOWN * 0.34)

        eq_adv = self.math_img(
            r"A_i = \frac{r_i - \mathrm{mean}(\{r_1,\dots,r_G\})}{\mathrm{std}(\{r_1,\dots,r_G\})}",
            height=0.56,
            color=ACCENT_GOLD,
            max_width=5.30,
        ).move_to([3.22, -0.88, 0])

        eq_obj = self.math_img(
            r"\mathcal{J}_{\mathrm{GRPO}} = \frac{1}{G}\!\sum_{i=1}^{G}\min\!\left(\rho_i A_i,\;\mathrm{clip}(\rho_i,1\!\pm\!\varepsilon)A_i\right) - \beta\,\mathbb{D}_{\mathrm{KL}}",
            height=0.45,
            color=ACCENT_BLUE,
            max_width=5.60,
        ).move_to([3.22, -1.48, 0])

        rule_note = cn_text(
            r"纯规则验证 $R_{\mathrm{rule}} = R_{\mathrm{acc}} + R_{\mathrm{format}}$（数学校验 + 编译器）→ 杜绝作弊！",
            font_size=13,
            color=ACCENT_GREEN,
            max_width=5.60,
            align="center",
        ).move_to([3.22, -2.02, 0])

        self.wait_until_line(6)
        self.play_synced(FadeIn(grpo_card, grpo_head, shift=UP * 0.10), run_time=0.7)
        self.wait_until_line(7)
        self.play_synced(FadeIn(eq_adv, scale=0.96), run_time=0.8)
        self.wait_until_line(8)
        self.play_synced(FadeIn(eq_obj, shift=UP * 0.08), run_time=0.8)
        self.wait_until_line(9)
        self.play_synced(FadeIn(rule_note, shift=UP * 0.08), run_time=0.75)

        self.finish_sync()


# =============================================================================
# Scene 03: Original Figure 1 (R1-Zero Curves) & Table 2 ("Aha Moment")
# =============================================================================
class S03R1ZeroAndAhaMoment(SyncedScene):
    seg_id = "s03_r1_zero_and_aha_moment"
    chapter_tag = "03 / 06"
    section_title = "原文精读 · DeepSeek-R1-Zero 纯 RL 曲线与“顿悟时刻”"
    category_label = "原文图表 · 自主涌现"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Phase 1: Figure 1 (AIME 2024 Accuracy Curve + Response Length Organic Growth)
        fig1_frame = make_paper_frame(
            self.assets_dir / "fig1_r1zero_curves.png",
            caption="原论文 Figure 1：(左) DeepSeek-R1-Zero AIME 2024 准确率曲线；(右) 平均回复长度自发增长至上万词元",
            max_width=11.4,
            max_height=2.22,
            border_color=ACCENT_GOLD,
        )
        fig1_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(fig1_frame, shift=DOWN * 0.12), run_time=0.85)

        c_left = make_card(5.95, 2.22, stroke_color=ACCENT_BLUE).move_to([-3.22, -1.20, 0])
        cl_h = cn_text(
            "零 SFT 纯 RL 跃迁：AIME 2024 碾压人类均值",
            font_size=17,
            color=ACCENT_BLUE,
            weight="BOLD",
            max_width=5.55,
        ).move_to(c_left.get_top() + DOWN * 0.34)
        cl_b = cn_text(
            r"• 仅给 <think> / <answer> 格式模板，全程零微调" + "\n"
            + r"• pass@1 从 $15.6\%$ → $71.0\%$（$8\mathrm{K}$步）→ $\mathbf{77.9\%}$（$65\mathrm{K}$窗）" + "\n"
            + r"• 16 次多数投票高达 $\mathbf{86.7\%}$，远超人类均值 $37.8\%$",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([-3.22, -1.42, 0])

        c_right = make_card(5.95, 2.22, stroke_color=ACCENT_GOLD).move_to([3.22, -1.20, 0])
        cr_h = cn_text(
            "自发测试时算力缩放：越难越肯多想",
            font_size=17,
            color=ACCENT_GOLD,
            weight="BOLD",
            max_width=5.55,
        ).move_to(c_right.get_top() + DOWN * 0.34)
        cr_b = cn_text(
            "• 训练中没有任何“鼓励写长”的显式奖励项\n"
            + r"• 平均思考长度仍自发从数百词元涨至 $10\mathrm{K}\sim 15\mathrm{K}$" + "\n"
            + "• 模型自主学会分配更多思考时间反复校验与探索",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([3.22, -1.42, 0])

        self.wait_until_line(2)
        self.play_synced(FadeIn(c_left, cl_h, cl_b, shift=UP * 0.12), run_time=0.85)
        self.wait_until_line(5)
        self.play_synced(FadeIn(c_right, cr_h, cr_b, shift=UP * 0.12), run_time=0.85)

        # Phase 2: Transition cleanly to Table 2 "Aha Moment" spotlight!
        self.wait_until_line(7)
        t2_frame = make_paper_frame(
            self.assets_dir / "table2_aha_moment.png",
            caption="原论文 Table 2：DeepSeek-R1-Zero 中间版本的著名“Aha Moment”自我纠错实录",
            max_width=7.15,
            max_height=3.65,
            border_color=ACCENT_CORAL,
        ).move_to([-2.48, 0.56, 0])

        aha_card = make_card(4.85, 3.85, stroke_color=ACCENT_GOLD).move_to([3.88, 0.56, 0])
        aha_h = cn_text(
            "顿悟时刻 · 自我反思涌现",
            font_size=19,
            color=ACCENT_GOLD,
            weight="BOLD",
            max_width=4.45,
        ).move_to(aha_card.get_top() + DOWN * 0.38)

        quote_box = make_badge(
            "Wait, wait. Wait.\nThat's an aha moment!",
            color=ACCENT_CORAL,
            font_size=16,
            max_width=4.35,
        ).move_to([3.88, 1.05, 0])

        aha_b = cn_text(
            "• 算嵌套根号方程中途主动喊停重查\n"
            + r"• 反思词 wait 在 $0\sim 4\mathrm{K}$ 步几近为零" + "\n"
            + r"• 训练过 $8\mathrm{K}$ 步后呈现爆发式尖峰" + "\n"
            + "• 零人类反思示范，纯激励自然涌现！",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=4.45,
        ).move_to([3.88, -0.35, 0])

        self.play_synced(
            FadeOut(fig1_frame, c_left, cl_h, cl_b, c_right, cr_h, cr_b),
            FadeIn(t2_frame, shift=RIGHT * 0.14),
            FadeIn(aha_card, aha_h, quote_box, shift=LEFT * 0.14),
            run_time=0.95,
        )

        self.wait_until_line(8)
        self.play_synced(FadeIn(aha_b, shift=UP * 0.10), run_time=0.75)

        self.wait_until_line(9)
        takeaway = make_badge(
            "核心洞见：无需手把手教如何思考，给对可验证激励，检验与回溯便会自然涌现！",
            color=ACCENT_GREEN,
            font_size=16,
            max_width=12.2,
        ).move_to([0, -2.02, 0])
        self.play_synced(FadeIn(takeaway, shift=UP * 0.12), run_time=0.8)

        self.finish_sync()


# =============================================================================
# Scene 04: DeepSeek-R1 4-Stage Pipeline (Figure 2) & Main Results (Table 8)
# =============================================================================
class S04FourStageR1Pipeline(SyncedScene):
    seg_id = "s04_four_stage_r1_pipeline"
    chapter_tag = "04 / 06"
    section_title = "原文精读 · DeepSeek-R1 四阶段流水线与追平 OpenAI-o1"
    category_label = "系统工程 · 旗舰榜单"
    style_color = ACCENT_GREEN

    def construct(self):
        self.add_header()

        # Phase 1: R1-Zero Flaw Banner -> Figure 2 Pipeline + 4 Stage Cards
        flaw_card = make_card(11.6, 1.55, stroke_color=ACCENT_CORAL).move_to([0, 1.75, 0])
        flaw_h = cn_text(
            "为什么 R1-Zero 还不是最终旗舰？纯 RL 放飞的三大现实短板",
            font_size=19,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=11.0,
        ).move_to(flaw_card.get_top() + DOWN * 0.38)
        flaw_b = cn_text(
            r"① 思维链中英文混杂（Language Mixing）    ② 排版冗长可读性差    ③ 通用写作与指令遵循偏科（IF-Eval 仅 $46.6\%$）",
            font_size=15,
            color=TEXT_PRIMARY,
            max_width=11.1,
            align="center",
        ).move_to(flaw_card.get_center() + DOWN * 0.28)
        self.play_synced(FadeIn(flaw_card, flaw_h, flaw_b, shift=DOWN * 0.12), run_time=0.85)

        self.wait_until_line(2)
        fig2_frame = make_paper_frame(
            self.assets_dir / "fig2_r1_pipeline.png",
            caption="原论文 Figure 2：DeepSeek-R1 四阶段冷启动微调 + 双轮强化学习完整训练流水线",
            max_width=10.8,
            max_height=2.22,
            border_color=ACCENT_BLUE,
        )
        fig2_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(
            FadeOut(flaw_card, flaw_h, flaw_b),
            FadeIn(fig2_frame, shift=DOWN * 0.12),
            run_time=0.85,
        )

        # 4 Stage Cards along bottom row (y = -1.20, h = 2.16 -> bottom = -2.28 >= -2.40)
        stage_specs = [
            ("① 冷启动 SFT", "数千条清晰长思维链\n确立友好表达起点\n产出 R1-Dev1", ACCENT_BLUE, 3),
            ("② 推理 RL", "大规模 GRPO 规则奖\n+ 语言一致性奖励\n根治中英混杂", ACCENT_GOLD, 4),
            ("③ 拒绝采样 SFT", r"精选推理 + 通用写作" + "\n" + r"汇成 $80$ 万样本" + "\n重训 V3 基座", ACCENT_PURPLE, 5),
            ("④ 全场景对齐 RL", "推理守住规则验证\n通用/安全接偏好模型\n产出 DeepSeek-R1", ACCENT_GREEN, 6),
        ]
        xs = [-4.68, -1.56, 1.56, 4.68]
        stage_group = Group()
        for xpos, (st_h, st_b, col, trig) in zip(xs, stage_specs):
            self.wait_until_line(trig)
            sc = make_card(2.94, 2.16, stroke_color=col).move_to([xpos, -1.20, 0])
            sh = cn_text(st_h, font_size=17, color=col, weight="BOLD", max_width=2.68).move_to(sc.get_top() + DOWN * 0.36)
            sb = cn_text(st_b, font_size=14, color=TEXT_PRIMARY, max_width=2.68, align="center").move_to(sc.get_center() + DOWN * 0.24)
            sg = Group(sc, sh, sb)
            stage_group.add(sg)
            self.play_synced(FadeIn(sg, shift=UP * 0.14), run_time=0.65)

        # Phase 2: Transition to Table 8 Main Benchmark Results + Training Cost Card
        self.wait_until_line(7)
        t8_frame = make_paper_frame(
            self.assets_dir / "table8_main_results.png",
            caption="原论文 Table 8：DeepSeek-R1 与 OpenAI-o1-1217 等旗舰全面对比",
            max_width=6.05,
            max_height=4.35,
            border_color=ACCENT_GREEN,
        ).move_to([-3.12, 0.28, 0])

        score_card = make_card(5.95, 2.42, stroke_color=ACCENT_GREEN).move_to([3.22, 1.24, 0])
        score_h = cn_text(
            "数学与代码全面追平甚至微超 OpenAI-o1",
            font_size=17,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=5.55,
        ).move_to(score_card.get_top() + DOWN * 0.34)
        score_b = cn_text(
            r"• AIME 2024：$\mathbf{79.8\%}$ vs o1-1217 $79.2\%$（V3 仅 $39.2\%$）" + "\n"
            + r"• MATH-500：$\mathbf{97.3\%}$ vs o1-1217 $96.4\%$" + "\n"
            + r"• LiveCodeBench：$\mathbf{65.9\%}$ vs o1-1217 $63.4\%$" + "\n"
            + r"• Codeforces：$\mathbf{96.3\%}$ 百分位（Rating $2029$）",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([3.22, 1.00, 0])

        cost_card = make_card(5.95, 2.04, stroke_color=ACCENT_GOLD).move_to([3.22, -1.26, 0])
        cost_h = cn_text(
            "惊人的低成本账本（原论文 Table 7）",
            font_size=17,
            color=ACCENT_GOLD,
            weight="BOLD",
            max_width=5.55,
        ).move_to(cost_card.get_top() + DOWN * 0.34)
        cost_b = cn_text(
            r"• 全部后训练仅耗 $14.7$ 万 H800 GPU 小时" + "\n"
            + r"• 按 $2$ 美元/卡时估算，总成本不到 $\mathbf{30}$ 万美元！" + "\n"
            + "• 完整开源权重，打破闭源推理模型垄断",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([3.22, -1.48, 0])

        self.play_synced(
            FadeOut(fig2_frame, stage_group),
            FadeIn(t8_frame, shift=RIGHT * 0.14),
            FadeIn(score_card, score_h, score_b, shift=LEFT * 0.14),
            run_time=0.95,
        )
        self.wait_until_line(9)
        self.play_synced(FadeIn(cost_card, cost_h, cost_b, shift=UP * 0.14), run_time=0.8)

        self.finish_sync()


# =============================================================================
# Scene 05: Shocking Discovery — Distillation Crushes Direct RL on Small Models
# =============================================================================
class S05DistillationBeatsSmallRl(SyncedScene):
    seg_id = "s05_distillation_beats_small_rl"
    chapter_tag = "05 / 06"
    section_title = "原文精读 · 为什么大模型蒸馏全面碾压小模型直接 RL？"
    category_label = "颠覆直觉 · 蒸馏定律"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Phase 1 Top Panel (Cues 0-3): Table 15 Distilled Scaling Bar Chart on AIME 2024
        bar_panel = make_card(12.2, 2.74, stroke_color=ACCENT_BLUE).move_to([0, 1.44, 0])
        bar_title = cn_text(
            "原论文 Table 15：仅用 80 万条 R1 轨迹纯 SFT 蒸馏，小模型在 AIME 2024 集体跨代起飞",
            font_size=16,
            color=ACCENT_BLUE,
            weight="BOLD",
            max_width=11.6,
        ).move_to(bar_panel.get_top() + DOWN * 0.30)

        bar_data = [
            ("GPT-4o-0513", 9.3, TEXT_MUTED),
            ("Claude-3.5-Sonnet", 16.0, TEXT_MUTED),
            ("R1-Distill-Qwen-1.5B", 28.9, ACCENT_BLUE),
            ("R1-Distill-Qwen-7B", 55.5, ACCENT_BLUE),
            ("R1-Distill-Qwen-14B", 69.7, ACCENT_GOLD),
            ("R1-Distill-Qwen-32B", 72.6, ACCENT_GREEN),
        ]
        bars_grp = Group()
        max_bar_w = 7.2
        y_start = 2.06
        for idx, (name, pct, col) in enumerate(bar_data):
            yy = y_start - idx * 0.34
            lbl = mono_text(name, font_size=14, color=TEXT_PRIMARY if col != TEXT_MUTED else TEXT_MUTED, max_width=3.1)
            lbl.move_to([-2.65, yy, 0], aligned_edge=RIGHT)
            bw = max(0.35, max_bar_w * (pct / 80.0))
            rect = RoundedRectangle(
                corner_radius=0.05,
                width=bw,
                height=0.22,
                fill_color=col,
                fill_opacity=0.82,
                stroke_color=col,
                stroke_width=1.0,
            ).move_to([-2.45 + bw / 2.0, yy, 0])
            val = mono_text(f"{pct:.1f}%", font_size=14, color=col)
            val.next_to(rect, RIGHT, buff=0.14)
            bars_grp.add(Group(lbl, rect, val))

        self.play_synced(FadeIn(bar_panel, bar_title, shift=DOWN * 0.10), run_time=0.7)
        self.wait_until_line(1)
        self.play_synced(FadeIn(bars_grp[0], bars_grp[1], bars_grp[2], shift=RIGHT * 0.12), run_time=0.8)
        self.wait_until_line(2)
        self.play_synced(FadeIn(bars_grp[3], bars_grp[4], bars_grp[5], shift=RIGHT * 0.12), run_time=0.8)

        # Phase 2 Top Panel (Cue 4): Swap bar chart cleanly for Original Table 16 Head-to-Head!
        self.wait_until_line(4)
        t16_frame = make_paper_frame(
            self.assets_dir / "table16_distill_vs_rl.png",
            caption="原论文 Table 16 正面对决：万步直接 RL (Qwen2.5-32B-Zero) vs 纯蒸馏 (DeepSeek-R1-Distill-Qwen-32B)",
            max_width=11.4,
            max_height=2.18,
            border_color=ACCENT_GOLD,
        )
        t16_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(
            FadeOut(bar_panel, bar_title, bars_grp),
            FadeIn(t16_frame, shift=DOWN * 0.12),
            run_time=0.85,
        )

        # Bottom Left Card: Head-to-head margin breakdown
        left_c = make_card(5.95, 2.22, stroke_color=ACCENT_GREEN).move_to([-3.22, -1.20, 0])
        lh = cn_text(
            r"$32\mathrm{B}$ 硬刚实测：纯蒸馏全面碾压直接 RL",
            font_size=17,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=5.55,
        ).move_to(left_c.get_top() + DOWN * 0.34)
        lb = cn_text(
            r"• AIME 2024 pass@1：$\mathbf{72.6\%}$ vs $47.0\%$（暴涨 $\mathbf{+25.6\%}$）" + "\n"
            + r"• AIME 2024 cons@64：$\mathbf{83.3\%}$ vs $60.0\%$（领先 $+23.3\%$）" + "\n"
            + r"• LiveCodeBench：$\mathbf{57.2\%}$ vs $40.2\%$（领先 $\mathbf{+17.0\%}$）",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([-3.22, -1.42, 0])

        # Bottom Right Card: Two Strategic Laws
        right_c = make_card(5.95, 2.22, stroke_color=ACCENT_GOLD).move_to([3.22, -1.20, 0])
        rh = cn_text(
            "背后的两条底层战略定律（Section F.1 & G.1）",
            font_size=17,
            color=ACCENT_GOLD,
            weight="BOLD",
            max_width=5.55,
        ).move_to(right_c.get_top() + DOWN * 0.34)
        rb = cn_text(
            "① 基座容量门槛：小模型自己跑 RL 易陷入复读死循环\n"
            + "② 普惠落地最优选：蒸馏强教师模式既省算力又高分\n"
            + "③ 突破智能天花板：仍须依赖超大基座 + 更大规模 RL！",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([3.22, -1.42, 0])

        self.wait_until_line(5)
        self.play_synced(FadeIn(left_c, lh, lb, shift=UP * 0.14), run_time=0.85)
        self.wait_until_line(7)
        self.play_synced(FadeIn(right_c, rh, rb, shift=UP * 0.14), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 06: Honest Negative Results (PRM & MCTS) & The Agentic RL Horizon
# =============================================================================
class S06UnsuccessfulAttemptsAndFuture(SyncedScene):
    seg_id = "s06_unsuccessful_attempts_and_future"
    chapter_tag = "06 / 06"
    section_title = "珍贵的失败清单 · 为何 PRM 与 MCTS 折戟及 Agentic RL 未来"
    category_label = "失败复盘 · 前沿展望"
    style_color = ACCENT_CORAL

    def construct(self):
        self.add_header()

        # Top Left Card: PRM Failure Anatomy
        prm_card = make_card(5.98, 2.86, stroke_color=ACCENT_CORAL).move_to([-3.22, 1.32, 0])
        prm_h = cn_text(
            "折戟路线一 · PRM 过程奖励模型",
            font_size=18,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=5.55,
        ).move_to(prm_card.get_top() + DOWN * 0.36)
        prm_sub = make_badge(
            "仅适合推理期重排，难以规模化在线 RL",
            color=ACCENT_CORAL,
            font_size=13,
            max_width=5.30,
        ).move_to([-3.22, 1.76, 0])
        prm_b = cn_text(
            "① 步骤边界模糊：通用推理极难客观切分细粒度步骤\n"
            + "② 中间真伪难判：自动标注噪声大，人工标不动\n"
            + "③ 必发 Reward Hacking：刷高过程分却拉垮实测",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([-3.22, 0.72, 0])

        # Top Right Card: MCTS Failure Anatomy
        mcts_card = make_card(5.98, 2.86, stroke_color=ACCENT_ORANGE).move_to([3.22, 1.32, 0])
        mcts_h = cn_text(
            "折戟路线二 · MCTS 蒙特卡洛树搜索",
            font_size=18,
            color=ACCENT_ORANGE,
            weight="BOLD",
            max_width=5.55,
        ).move_to(mcts_card.get_top() + DOWN * 0.36)
        mcts_sub = make_badge(
            "围棋 AlphaZero 奇迹难以照搬至语言词元生成",
            color=ACCENT_ORANGE,
            font_size=13,
            max_width=5.30,
        ).move_to([3.22, 1.76, 0])
        mcts_b = cn_text(
            "① 搜索空间爆炸：词元动作空间比棋盘大出指数级\n"
            + "② 节点截断陷阱：强限展开深度极易锁死局部最优\n"
            + "③ 细粒度价值网络难训：开放文本中难以稳定自举",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([3.22, 0.72, 0])

        self.wait_until_line(1)
        self.play_synced(FadeIn(prm_card, prm_h, prm_sub, shift=UP * 0.12), run_time=0.75)
        self.wait_until_line(2)
        self.play_synced(FadeIn(prm_b, shift=UP * 0.10), run_time=0.8)

        self.wait_until_line(4)
        self.play_synced(FadeIn(mcts_card, mcts_h, mcts_sub, shift=UP * 0.12), run_time=0.75)
        self.wait_until_line(5)
        self.play_synced(FadeIn(mcts_b, shift=UP * 0.10), run_time=0.8)

        # Bottom Horizon Panel: From Verifiable RLVR to Agentic RL
        fut_panel = make_card(12.42, 1.94, stroke_color=ACCENT_GREEN).move_to([0, -1.35, 0])
        fut_h = cn_text(
            "大道至简 · 从可验证结果奖励（RLVR）迈向自主演化 Agentic RL",
            font_size=17,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=11.8,
        ).move_to(fut_panel.get_top() + DOWN * 0.34)

        n1 = make_card(3.55, 1.02, stroke_color=ACCENT_BLUE, corner_radius=0.12).move_to([-4.15, -1.62, 0])
        n1_t = cn_text(
            "GRPO + 可验证结果奖\n搜索与回溯内化为长思考",
            font_size=14,
            color=ACCENT_BLUE,
            max_width=3.30,
            align="center",
        ).move_to(n1)

        n2 = make_card(3.55, 1.02, stroke_color=ACCENT_GOLD, corner_radius=0.12).move_to([0.0, -1.62, 0])
        n2_t = cn_text(
            "扩展确定性环境验证器\n代码沙盒 · 终端 · 搜索引擎",
            font_size=14,
            color=ACCENT_GOLD,
            max_width=3.30,
            align="center",
        ).move_to(n2)

        n3 = make_card(3.55, 1.02, stroke_color=ACCENT_GREEN, corner_radius=0.12).move_to([4.15, -1.62, 0])
        n3_t = cn_text(
            "Agentic RL 智能体时代\n环境真实反馈驱动自主演化",
            font_size=14,
            color=ACCENT_GREEN,
            max_width=3.30,
            align="center",
        ).move_to(n3)

        a12 = Arrow(n1.get_right() + RIGHT * 0.05, n2.get_left() + LEFT * 0.05, buff=0.0, stroke_width=2.8, color=ACCENT_GOLD)
        a23 = Arrow(n2.get_right() + RIGHT * 0.05, n3.get_left() + LEFT * 0.05, buff=0.0, stroke_width=2.8, color=ACCENT_GREEN)

        self.wait_until_line(7)
        self.play_synced(FadeIn(fut_panel, fut_h, n1, n1_t, shift=UP * 0.12), run_time=0.8)
        self.wait_until_line(8)
        self.play_synced(
            GrowArrow(a12),
            FadeIn(n2, n2_t, shift=RIGHT * 0.10),
            GrowArrow(a23),
            FadeIn(n3, n3_t, shift=RIGHT * 0.10),
            run_time=0.95,
        )

        self.finish_sync()
