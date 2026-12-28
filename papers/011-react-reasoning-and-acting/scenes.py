#!/usr/bin/env python3
"""
Episode 011 — ReAct: Synergizing Reasoning and Acting in Language Models
(Yao, Zhao, Yu, Du, Shafran, Narasimhan & Cao, ICLR 2023, arXiv:2210.03629).
6-Scene Public-Shareable Explainer Video with True LaTeX Subtitles/UI and Zero-Overlap Layouts.
"""

from manim import (
    VGroup,
    Group,
    Text,
    Line,
    Arrow,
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
    PANEL_BORDER,
    ACCENT_BLUE,
    ACCENT_GOLD,
    ACCENT_CORAL,
    ACCENT_GREEN,
    ACCENT_PURPLE,
    ACCENT_ORANGE,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    cn_text,
    mono_text,
    make_badge,
    make_card,
    make_paper_frame,
)


# =============================================================================
# Scene 01: Intro — Why Pure CoT Hallucinates & Pure Act Loses Track (Figure 1)
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 06"
    section_title = "从缸中之脑到闭环智能体 · 思考与行动的协同"
    category_label = "核心直觉 · 原文精读"
    style_color = ACCENT_BLUE

    def construct(self):
        top_rule = Line([-6.5, 3.45, 0], [6.5, 3.45, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge(
            "ICLR 2023 · Princeton & Google Research Brain Team",
            color=ACCENT_GOLD,
            font_size=18,
            max_width=9.2,
        ).move_to([0, 2.82, 0])

        main_title = Text(
            "ReAct: Synergizing Reasoning and Acting",
            font="Noto Sans CJK SC",
            font_size=42,
            weight="BOLD",
            color=TEXT_PRIMARY,
        )
        if main_title.width > 12.2:
            main_title.scale(12.2 / main_title.width)
        main_title.move_to([0, 1.92, 0])

        sub_meta = cn_text(
            "Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan & Yuan Cao",
            font_size=17,
            color=ACCENT_BLUE,
            max_width=12.2,
        ).next_to(main_title, DOWN, buff=0.22)

        self.play_synced(FadeIn(top_rule), FadeIn(venue_badge, shift=DOWN * 0.14), run_time=0.6)
        self.play_synced(Write(main_title), FadeIn(sub_meta, shift=UP * 0.12), run_time=1.0)

        # Split paradigm diagnosis cards (lines 1-2)
        self.wait_until_line(1)
        cot_intro = make_card(5.85, 1.85, stroke_color=ACCENT_CORAL).move_to([-3.22, -0.45, 0])
        cot_intro_h = cn_text(
            "路线一 · 纯推理 CoT（Reason Only）",
            font_size=18,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=5.4,
        ).move_to(cot_intro.get_top() + DOWN * 0.36)
        cot_intro_b = cn_text(
            "封闭黑箱“缸中之脑”：只靠静态参数记忆推演\n无法向外部世界查证 → 极易事实幻觉与错误传导",
            font_size=15,
            color=TEXT_PRIMARY,
            max_width=5.4,
            align="center",
        ).move_to(cot_intro.get_center() + DOWN * 0.22)

        act_intro = make_card(5.85, 1.85, stroke_color=ACCENT_ORANGE).move_to([3.22, -0.45, 0])
        act_intro_h = cn_text(
            "路线二 · 纯行动 Act-Only",
            font_size=18,
            color=ACCENT_ORANGE,
            weight="BOLD",
            max_width=5.4,
        ).move_to(act_intro.get_top() + DOWN * 0.36)
        act_intro_b = cn_text(
            "盲目点击“无头苍蝇”：只预测动作而无显式思考\n缺乏高层目标分解与工作记忆 → 易迷失或死锁",
            font_size=15,
            color=TEXT_PRIMARY,
            max_width=5.4,
            align="center",
        ).move_to(act_intro.get_center() + DOWN * 0.22)

        self.play_synced(
            FadeIn(Group(cot_intro, cot_intro_h, cot_intro_b), shift=UP * 0.15),
            FadeIn(Group(act_intro, act_intro_h, act_intro_b), shift=UP * 0.15),
            run_time=0.85,
        )

        # Line 3: Transition cleanly to Header + Original Figure 1 (HotpotQA)
        self.wait_until_line(3)
        intro_grp = Group(
            top_rule,
            venue_badge,
            main_title,
            sub_meta,
            cot_intro,
            cot_intro_h,
            cot_intro_b,
            act_intro,
            act_intro_h,
            act_intro_b,
        )
        self.play_synced(FadeOut(intro_grp), run_time=0.55)
        self.add_header()

        fig1_frame = make_paper_frame(
            self.assets_dir / "fig1_hotpotqa.png",
            caption="原论文 Figure 1(1)：HotpotQA 上 Standard / CoT / Act-Only / ReAct 四种范式轨迹对比",
            max_width=11.4,
            max_height=2.16,
            border_color=ACCENT_BLUE,
        )
        fig1_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(fig1_frame, shift=DOWN * 0.12), run_time=0.85)

        # Bottom 3 compact comparison cards (y = -1.20, height = 2.02 -> top -0.19, bottom -2.21 >= -2.40)
        specs = [
            (
                -4.22,
                "1b · CoT 纯思维链",
                "凭空编造 Apple TV 前提\n错误沿推理链一路传导\n自信输出幻觉答案",
                ACCENT_CORAL,
                4,
            ),
            (
                0.0,
                "1c · Act-Only 纯行动",
                "虽查到 Front Row 词条\n却缺乏思考整合上下文\n胡乱输出 Finish[yes]",
                ACCENT_ORANGE,
                5,
            ),
            (
                4.22,
                "1d · ReAct 思行协同",
                "边检索边修正词条名称\n结合观测定位关键事实\n精准输出键盘功能键！",
                ACCENT_GREEN,
                7,
            ),
        ]
        for xpos, head, body, col, trig in specs:
            self.wait_until_line(trig)
            c = make_card(3.92, 2.02, stroke_color=col).move_to([xpos, -1.20, 0])
            h = cn_text(head, font_size=17, color=col, weight="BOLD", max_width=3.55).move_to(
                c.get_top() + DOWN * 0.34
            )
            b = cn_text(body, font_size=15, color=TEXT_PRIMARY, max_width=3.55, align="center").move_to(
                c.get_center() + DOWN * 0.24
            )
            self.play_synced(FadeIn(Group(c, h, b), shift=UP * 0.16), run_time=0.75)

        self.finish_sync()


# =============================================================================
# Scene 02: First-Principles POMDP Formalism — Augmented Action Space A_hat = A U L
# =============================================================================
class S02AugmentedActionSpace(SyncedScene):
    seg_id = "s02_augmented_action_space"
    chapter_tag = "02 / 06"
    section_title = r"第一性原理 · 扩张动作空间 $\hat{\mathcal{A}} = \mathcal{A} \cup \mathcal{L}$ 与闭环记忆"
    category_label = "数学形式化 · POMDP"
    style_color = ACCENT_PURPLE

    def construct(self):
        self.add_header()

        # Top row: Classic POMDP vs ReAct Augmented Action Space (y = 2.16, h = 1.18 -> top 2.75, bottom 1.57)
        self.wait_until_line(1)
        pomdp_card = make_card(5.95, 1.18, stroke_color=ACCENT_BLUE).move_to([-3.20, 2.16, 0])
        pomdp_h = cn_text("经典 POMDP 策略映射", font_size=16, color=ACCENT_BLUE, weight="BOLD", max_width=5.5).move_to(
            pomdp_card.get_top() + DOWN * 0.26
        )
        pomdp_eq = self.math_img(
            r"c_t = (o_1, a_1, \dots, o_t),\quad a_t \sim \pi(a_t \mid c_t)",
            height=0.38,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to(pomdp_card.get_center() + DOWN * 0.18)
        self.play_synced(FadeIn(Group(pomdp_card, pomdp_h, pomdp_eq), shift=DOWN * 0.12), run_time=0.8)

        self.wait_until_line(3)
        aug_card = make_card(5.95, 1.18, stroke_color=ACCENT_GOLD).move_to([3.20, 2.16, 0])
        aug_h = cn_text("ReAct 核心重构：扩张动作空间", font_size=16, color=ACCENT_GOLD, weight="BOLD", max_width=5.5).move_to(
            aug_card.get_top() + DOWN * 0.26
        )
        aug_eq = self.math_img(
            r"\hat{\mathcal{A}} = \mathcal{A} \cup \mathcal{L} \quad\Longrightarrow\quad \hat{a}_t \sim \pi(\hat{a}_t \mid c_t)",
            height=0.40,
            color=ACCENT_GOLD,
            max_width=5.55,
        ).move_to(aug_card.get_center() + DOWN * 0.18)
        self.play_synced(FadeIn(Group(aug_card, aug_h, aug_eq), shift=DOWN * 0.12), run_time=0.85)

        # Center Closed-Loop Architecture: Thought <-> Action <-> Observation
        # Left Node: Thought (x = -4.25, y = 0.42, w = 3.78, h = 1.56 -> top 1.20, bottom -0.36, right -2.36)
        self.wait_until_line(5)
        th_card = make_card(3.78, 1.56, stroke_color=ACCENT_PURPLE).move_to([-4.25, 0.42, 0])
        th_h = cn_text(
            r"Thought · 内部思考 $\hat{a}_t \in \mathcal{L}$",
            font_size=16,
            color=ACCENT_PURPLE,
            weight="BOLD",
            max_width=3.45,
        ).move_to(th_card.get_top() + DOWN * 0.28)
        th_eq = self.math_img(
            r"c_{t+1} = (c_t,\; \hat{a}_t)",
            height=0.36,
            color=ACCENT_PURPLE,
            max_width=3.35,
        ).move_to(th_card.get_center() + UP * 0.02)
        th_sub = cn_text(
            "不改变外部世界，无观测反馈\n仅提炼轨迹并写回工作记忆",
            font_size=13,
            color=TEXT_SECONDARY,
            max_width=3.45,
            align="center",
        ).move_to(th_card.get_bottom() + UP * 0.34)
        self.play_synced(FadeIn(Group(th_card, th_h, th_eq, th_sub), shift=RIGHT * 0.14), run_time=0.85)

        # Right Node: Action (x = +4.25, y = 0.42, w = 3.78, h = 1.56 -> left +2.36)
        self.wait_until_line(7)
        ac_card = make_card(3.78, 1.56, stroke_color=ACCENT_BLUE).move_to([4.25, 0.42, 0])
        ac_h = cn_text(
            r"Action · 外部行动 $a_t \in \mathcal{A}$",
            font_size=16,
            color=ACCENT_BLUE,
            weight="BOLD",
            max_width=3.45,
        ).move_to(ac_card.get_top() + DOWN * 0.28)
        ac_eq = self.math_img(
            r"\text{Env}(a_t) \;\longrightarrow\; o_{t+1} \in \mathcal{O}",
            height=0.35,
            color=ACCENT_BLUE,
            max_width=3.35,
        ).move_to(ac_card.get_center() + UP * 0.02)
        ac_sub = cn_text(
            "真正调用工具或交互环境\n获取来自外部世界的真实反馈",
            font_size=13,
            color=TEXT_SECONDARY,
            max_width=3.45,
            align="center",
        ).move_to(ac_card.get_bottom() + UP * 0.34)

        # Bottom-center Observation Node (x = 0.0, y = -0.88, w = 4.60, h = 0.96 -> top -0.40, bottom -1.36)
        ob_card = make_card(4.60, 0.96, stroke_color=ACCENT_GREEN).move_to([0.0, -0.88, 0])
        ob_h = cn_text(
            r"Observation · 外部观测 $o_{t+1} \in \mathcal{O}$",
            font_size=15,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=4.25,
        ).move_to(ob_card.get_top() + DOWN * 0.24)
        ob_eq = self.math_img(
            r"c_{t+1} = (c_t,\; a_t,\; o_{t+1})",
            height=0.34,
            color=TEXT_PRIMARY,
            max_width=4.20,
        ).move_to(ob_card.get_bottom() + UP * 0.27)

        self.play_synced(
            FadeIn(Group(ac_card, ac_h, ac_eq, ac_sub), shift=LEFT * 0.14),
            FadeIn(Group(ob_card, ob_h, ob_eq), shift=UP * 0.14),
            run_time=0.85,
        )

        # Line 8: Connect the feedback loop arrows & synergy labels
        self.wait_until_line(8)
        arr_top = Arrow([-2.32, 0.56, 0], [2.32, 0.56, 0], buff=0.04, color=ACCENT_GOLD, stroke_width=3.0)
        lbl_top = cn_text(
            "以思导行 · Reason to Act",
            font_size=16,
            color=ACCENT_GOLD,
            weight="BOLD",
            max_width=4.2,
        ).move_to([0.0, 0.94, 0])

        arr_r = Arrow([3.40, -0.38, 0], [2.32, -0.84, 0], buff=0.04, color=ACCENT_BLUE, stroke_width=2.8)
        arr_l = Arrow([-2.32, -0.84, 0], [-3.40, -0.38, 0], buff=0.04, color=ACCENT_GREEN, stroke_width=2.8)
        lbl_mid = cn_text(
            "以行证思 · Act to Reason",
            font_size=15,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=4.0,
        ).move_to([0.0, 0.02, 0])

        self.play_synced(
            GrowArrow(arr_top),
            FadeIn(lbl_top),
            GrowArrow(arr_r),
            GrowArrow(arr_l),
            FadeIn(lbl_mid),
            run_time=0.9,
        )

        # Line 10: Bottom Dual-Mode Cadence Strip (y = -1.96 -> top -1.62, bottom -2.30 >= -2.40)
        self.wait_until_line(10)
        dense_b = make_badge(
            "密集交替（Dense）：问答任务每步 Thought → Act → Obs",
            color=ACCENT_BLUE,
            font_size=15,
            max_width=5.95,
        ).move_to([-3.20, -1.96, 0])
        sparse_b = make_badge(
            "稀疏异步（Sparse）：长程决策按需自主插入 Think[...]",
            color=ACCENT_GOLD,
            font_size=15,
            max_width=5.95,
        ).move_to([3.20, -1.96, 0])
        self.play_synced(FadeIn(dense_b, shift=UP * 0.12), FadeIn(sparse_b, shift=UP * 0.12), run_time=0.8)

        self.finish_sync()


# =============================================================================
# Scene 03: Original HotpotQA & FEVER — 56% vs 0% Hallucination & Hybrid Routing
# =============================================================================
class S03FactualGroundingQa(SyncedScene):
    seg_id = "s03_factual_grounding_qa"
    chapter_tag = "03 / 06"
    section_title = "原文精读 · HotpotQA 与 FEVER 幻觉清零及混合路由"
    category_label = "原文图表 · 事实锚定"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Phase 1: Table 2 Human Autopsy of 200 HotpotQA Trajectories
        t2_frame = make_paper_frame(
            self.assets_dir / "table2_hallucination.png",
            caption="原论文 Table 2：HotpotQA 200 条随机轨迹人工归因（ReAct 将失败中的事实幻觉从 56% 清零至 0%）",
            max_width=11.6,
            max_height=1.95,
            border_color=ACCENT_GOLD,
        )
        t2_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(t2_frame, shift=DOWN * 0.12), run_time=0.85)

        # Line 1: Minimal Wikipedia 3-Action Interface Pill (y = -0.02, height ~0.46)
        self.wait_until_line(1)
        wiki_pill = make_badge(
            "极简 Wikipedia 三动作：Search[entity] 查词条  |  Lookup[string] 搜句子  |  Finish[answer] 交答案",
            color=ACCENT_BLUE,
            font_size=15,
            max_width=12.2,
        ).move_to([0.0, -0.04, 0])
        self.play_synced(FadeIn(wiki_pill, shift=UP * 0.10), run_time=0.75)

        # Three diagnostic cards (y = -1.36, height = 1.86 -> top -0.43, bottom -2.29 >= -2.40)
        diag_cards = []
        d_specs = [
            (
                -4.22,
                "CoT 幻觉重灾区",
                r"• 失败案例中 $56\%$ 源于事实幻觉" + "\n" + r"• 即使答对也有 $14\%$ 假阳性",
                ACCENT_CORAL,
                3,
            ),
            (
                0.0,
                "ReAct 幻觉直接清零",
                r"• 外部百科将失败幻觉压至 $0\%$" + "\n" + r"• 成功轨迹真阳性高达 $94\%$",
                ACCENT_GREEN,
                5,
            ),
            (
                4.22,
                "诚实暴露结构代价",
                r"• 推理/重复死循环错误占 $47\%$" + "\n" + r"• 空检索干扰占 $23\%$（灵活度权衡）",
                ACCENT_ORANGE,
                6,
            ),
        ]
        for xpos, head, body, col, trig in d_specs:
            self.wait_until_line(trig)
            c = make_card(3.92, 1.86, stroke_color=col).move_to([xpos, -1.36, 0])
            h = cn_text(head, font_size=17, color=col, weight="BOLD", max_width=3.55).move_to(
                c.get_top() + DOWN * 0.34
            )
            b = cn_text(body, font_size=14, color=TEXT_PRIMARY, max_width=3.55, align="left").move_to(
                c.get_center() + DOWN * 0.22
            )
            grp = Group(c, h, b)
            diag_cards.append(grp)
            self.play_synced(FadeIn(grp, shift=UP * 0.14), run_time=0.75)

        # Phase 2 (Line 8): FadeOut Table 2 & cards -> FadeIn Table 1 + Figure 2 Hybrid Synergy!
        self.wait_until_line(8)
        self.play_synced(FadeOut(Group(t2_frame, wiki_pill, *diag_cards)), run_time=0.55)

        t1f2_frame = make_paper_frame(
            self.assets_dir / "table1_fig2_qa.png",
            caption="原论文 Table 1 & Figure 2：PaLM-540B 在 HotpotQA / FEVER 上的精度与 CoT-SC 采样效率曲线",
            max_width=11.6,
            max_height=2.20,
            border_color=ACCENT_GOLD,
        )
        t1f2_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(t1f2_frame, shift=DOWN * 0.12), run_time=0.85)

        # Line 9: Left hybrid card (ReAct -> CoT-SC) (y = -0.96, h = 1.62 -> top -0.15, bottom -1.77)
        self.wait_until_line(9)
        h1_c = make_card(5.95, 1.62, stroke_color=ACCENT_GOLD).move_to([-3.20, -0.96, 0])
        h1_h = cn_text(
            r"混合策略 A：$\mathrm{ReAct} \to \mathrm{CoT\text{-}SC}$（HotpotQA 冠军）",
            font_size=16,
            color=ACCENT_GOLD,
            weight="BOLD",
            max_width=5.55,
        ).move_to(h1_c.get_top() + DOWN * 0.32)
        h1_b = cn_text(
            r"• ReAct 超过 $7$ 步无解时自动回退至内部自洽投票" + "\n"
            + r"• HotpotQA EM 飙升至 $35.1\%$（全面领先纯 CoT $29.4\%$）",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to(h1_c.get_center() + DOWN * 0.22)
        self.play_synced(FadeIn(Group(h1_c, h1_h, h1_b), shift=UP * 0.14), run_time=0.8)

        # Line 10: Right hybrid card (CoT-SC -> ReAct)
        self.wait_until_line(10)
        h2_c = make_card(5.95, 1.62, stroke_color=ACCENT_GREEN).move_to([3.20, -0.96, 0])
        h2_h = cn_text(
            r"混合策略 B：$\mathrm{CoT\text{-}SC} \to \mathrm{ReAct}$（FEVER 冠军）",
            font_size=16,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=5.55,
        ).move_to(h2_c.get_top() + DOWN * 0.32)
        h2_b = cn_text(
            r"• 多数票不足 $n/2$ 时触发 ReAct 外部百科求证" + "\n"
            + r"• FEVER Acc 达 $64.6\%$，仅用 $3\sim 5$ 次采样追平 $21$ 次纯投票！",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to(h2_c.get_center() + DOWN * 0.22)
        self.play_synced(FadeIn(Group(h2_c, h2_h, h2_b), shift=UP * 0.14), run_time=0.8)

        # Line 11: Bottom bonus insight badge (y = -2.10, bottom ~ -2.32 >= -2.40)
        self.wait_until_line(11)
        fig4_badge = make_badge(
            "附录 Figure 4 亮点：联网交互让 ReAct 甚至查出比过时数据集标签更准确的实时事实！",
            color=ACCENT_BLUE,
            font_size=15,
            max_width=12.2,
        ).move_to([0.0, -2.10, 0])
        self.play_synced(FadeIn(fig4_badge, shift=UP * 0.10), run_time=0.75)

        self.finish_sync()


# =============================================================================
# Scene 04: Decision-Making Agents — ALFWorld (+34%) & WebShop (+10%)
# =============================================================================
class S04DecisionMakingAgents(SyncedScene):
    seg_id = "s04_decision_making_agents"
    chapter_tag = "04 / 06"
    section_title = "原文精读 · ALFWorld 与 WebShop 长程决策跃升"
    category_label = "原文图表 · 决策智能体"
    style_color = ACCENT_GREEN

    def construct(self):
        self.add_header()

        # Phase 1: Figure 1(2) ALFWorld Trajectory Comparison (lines 0-3)
        alf_frame = make_paper_frame(
            self.assets_dir / "fig1_alfworld.png",
            caption="原论文 Figure 1(2)：ALFWorld 家庭文本游戏中 Act-Only 死锁 vs ReAct 稀疏思考检查点",
            max_width=11.4,
            max_height=2.20,
            border_color=ACCENT_GREEN,
        )
        alf_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(alf_frame, shift=DOWN * 0.12), run_time=0.85)

        # Line 2: Left card (Act-Only deadlock) (y = -1.16, h = 1.98 -> top -0.17, bottom -2.15 >= -2.40)
        self.wait_until_line(2)
        a_c = make_card(5.95, 1.98, stroke_color=ACCENT_CORAL).move_to([-3.20, -1.16, 0])
        a_h = cn_text("2a · Act-Only：缺乏状态记忆而彻底死锁", font_size=17, color=ACCENT_CORAL, weight="BOLD", max_width=5.55).move_to(
            a_c.get_top() + DOWN * 0.34
        )
        a_b = cn_text(
            r"• $50+$ 房间位置、$50+$ 步稀疏奖励长程挑战" + "\n"
            + "• 面对空水槽反复抓取胡椒瓶，陷于 Nothing happens 死循环",
            font_size=15,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to(a_c.get_center() + DOWN * 0.22)
        self.play_synced(FadeIn(Group(a_c, a_h, a_b), shift=UP * 0.14), run_time=0.8)

        # Line 3: Right card (ReAct sparse thought checkpoints)
        self.wait_until_line(3)
        r_c = make_card(5.95, 1.98, stroke_color=ACCENT_GREEN).move_to([3.20, -1.16, 0])
        r_h = cn_text("2b · ReAct：两处稀疏思考检查点破局", font_size=17, color=ACCENT_GREEN, weight="BOLD", max_width=5.55).move_to(
            r_c.get_top() + DOWN * 0.34
        )
        r_b = cn_text(
            "• Act 1 思考：用常识优先排查橱柜与台面定位胡椒瓶\n"
            "• Act 8 思考：确认拿到物体后立刻切换子目标放回抽屉",
            font_size=15,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to(r_c.get_center() + DOWN * 0.22)
        self.play_synced(FadeIn(Group(r_c, r_h, r_b), shift=UP * 0.14), run_time=0.8)

        # Phase 2 (Line 4): FadeOut Phase 1 -> FadeIn Table 3 & Table 4 side-by-side!
        self.wait_until_line(4)
        self.play_synced(FadeOut(Group(alf_frame, a_c, a_h, a_b, r_c, r_h, r_b)), run_time=0.55)

        t34_frame = make_paper_frame(
            self.assets_dir / "tables3_4_decision.png",
            caption="原论文 Table 3 (ALFWorld 6 类任务成功率 %) 与 Table 4 (WebShop 评分与成功率 SR)",
            max_width=11.6,
            max_height=2.16,
            border_color=ACCENT_GREEN,
        )
        t34_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(t34_frame, shift=DOWN * 0.12), run_time=0.85)

        # Line 5: Left Result Card — ALFWorld (+34% over BUTLER!) (y = -0.96, h = 1.66 -> bottom -1.79)
        self.wait_until_line(5)
        alf_res_c = make_card(5.95, 1.66, stroke_color=ACCENT_GREEN).move_to([-3.20, -0.96, 0])
        alf_res_h = cn_text(
            r"ALFWorld（仅 $2$ 条示例）：绝对领先 $+34\%$！",
            font_size=16,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=5.55,
        ).move_to(alf_res_c.get_top() + DOWN * 0.30)
        alf_res_b = cn_text(
            r"• ReAct 最优 $71\%$（平均 $57\%$），大幅领先 Act ($45\%$)" + "\n"
            + r"• 暴打 $10^5$ 轨迹模仿学习 BUTLER ($37\%$)，且远胜 ReAct-IM ($53\%$)",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to(alf_res_c.get_center() + DOWN * 0.22)
        self.play_synced(FadeIn(Group(alf_res_c, alf_res_h, alf_res_b), shift=UP * 0.14), run_time=0.8)

        # Line 8: Right Result Card — WebShop (+10% over IL/RL!)
        self.wait_until_line(8)
        web_res_c = make_card(5.95, 1.66, stroke_color=ACCENT_GOLD).move_to([3.20, -0.96, 0])
        web_res_h = cn_text(
            r"WebShop（仅 $1$ 条示例）：绝对领先 $+10\%$！",
            font_size=16,
            color=ACCENT_GOLD,
            weight="BOLD",
            max_width=5.55,
        ).move_to(web_res_c.get_top() + DOWN * 0.30)
        web_res_b = cn_text(
            r"• $118$ 万真实亚马逊商品中，ReAct 获 $66.6$ 分 / $40.0\%$ 成功率" + "\n"
            + r"• 全面超越纯 Act ($30.1\%$) 及上千数据训练的 IL ($29.1\%$) / IL+RL ($28.7\%$)",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to(web_res_c.get_center() + DOWN * 0.22)
        self.play_synced(FadeIn(Group(web_res_c, web_res_h, web_res_b), shift=UP * 0.14), run_time=0.8)

        # Line 10: Bottom GPT-3 & Human-in-the-loop badge (y = -2.10, bottom ~ -2.32 >= -2.40)
        self.wait_until_line(10)
        app_badge = make_badge(
            r"附录 Table 5 & Fig 5：GPT-3 上 ALFWorld 跃升至 $78.4\%$，人类改两句 Thought 即可在线纠偏！",
            color=ACCENT_BLUE,
            font_size=15,
            max_width=12.2,
        ).move_to([0.0, -2.10, 0])
        self.play_synced(FadeIn(app_badge, shift=UP * 0.10), run_time=0.75)

        self.finish_sync()


# =============================================================================
# Scene 05: Scaling & Fine-Tuning Reversal — Teaching Tool Skills (Figure 3)
# =============================================================================
class S05FinetuningAndScaling(SyncedScene):
    seg_id = "s05_finetuning_and_scaling"
    chapter_tag = "05 / 06"
    section_title = "原文精读 · Figure 3 小模型微调逆转与技能泛化本质"
    category_label = "原文图表 · 缩放微调"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        fig3_frame = make_paper_frame(
            self.assets_dir / "fig3_scaling_finetune.png",
            caption="原论文 Figure 3：HotpotQA 上 PaLM-8B / 62B / 540B 的提示学习（左）与 3,000 条轨迹微调（右）对比",
            max_width=11.0,
            max_height=2.22,
            border_color=ACCENT_BLUE,
        )
        fig3_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(fig3_frame, shift=DOWN * 0.12), run_time=0.85)

        # Line 1: Left card — Few-Shot Prompting Bottleneck on Small Models (y = -0.94, h = 1.66 -> bottom -1.77)
        self.wait_until_line(1)
        pr_c = make_card(5.95, 1.66, stroke_color=ACCENT_CORAL).move_to([-3.20, -0.94, 0])
        pr_h = cn_text("左图 · Few-Shot 提示学习困境", font_size=17, color=ACCENT_CORAL, weight="BOLD", max_width=5.55).move_to(
            pr_c.get_top() + DOWN * 0.30
        )
        pr_b = cn_text(
            "• 在 PaLM-8B 与 62B 上，ReAct 提示在四方法中垫底\n"
            "• 仅凭少量示例，中小模型很难兼顾自由推理与工具格式",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to(pr_c.get_center() + DOWN * 0.22)
        self.play_synced(FadeIn(Group(pr_c, pr_h, pr_b), shift=UP * 0.14), run_time=0.8)

        # Line 4: Right card — 3,000-Trace Fine-Tuning Reversal
        self.wait_until_line(4)
        ft_c = make_card(5.95, 1.66, stroke_color=ACCENT_GREEN).move_to([3.20, -0.94, 0])
        ft_h = cn_text(r"右图 · $3000$ 条自举轨迹微调大逆转", font_size=17, color=ACCENT_GREEN, weight="BOLD", max_width=5.55).move_to(
            ft_c.get_top() + DOWN * 0.30
        )
        ft_b = cn_text(
            r"• PaLM-8B ReAct 微调反超所有 62B 提示方法（越级 $8\times$！）" + "\n"
            + "• PaLM-62B ReAct 微调全面超越所有 540B 超大模型提示！",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to(ft_c.get_center() + DOWN * 0.22)
        self.play_synced(FadeIn(Group(ft_c, ft_h, ft_b), shift=UP * 0.14), run_time=0.85)

        # Line 8: Bottom Core Takeaway Badge (y = -2.10, bottom ~ -2.32 >= -2.40)
        self.wait_until_line(8)
        skill_badge = make_badge(
            "核心启示：微调 CoT = 死背易过拟合的静态题库；微调 ReAct = 习得可泛化的“查资料与用工具”技能！",
            color=ACCENT_GOLD,
            font_size=15,
            max_width=12.2,
        ).move_to([0.0, -2.10, 0])
        self.play_synced(FadeIn(skill_badge, shift=UP * 0.12), run_time=0.8)

        self.finish_sync()


# =============================================================================
# Scene 06: Critique & Evolution — Architectural DNA of Modern AI Agents
# =============================================================================
class S06CritiqueToModernAgents(SyncedScene):
    seg_id = "s06_critique_to_modern_agents"
    chapter_tag = "06 / 06"
    section_title = "局限反思与演进全景 · 从 ReAct 生长出的现代 Agent 生态"
    category_label = "现代演进 · 智能体全景"
    style_color = ACCENT_GREEN

    def construct(self):
        self.add_header()

        # Top row: 3 Original ReAct Limitations (y = 2.02, h = 1.38 -> top 2.71, bottom 1.33)
        lim_specs = [
            (
                -4.22,
                "瓶颈 ① · 上下文爆炸",
                r"冗长观测全量堆入历史 $c_t$" + "\n长任务迅速撑爆窗口",
                1,
            ),
            (
                0.0,
                "瓶颈 ② · 重复死循环",
                "贪心解码原地复读同类动作\n缺乏跳出僵局的自省机制",
                2,
            ),
            (
                4.22,
                "瓶颈 ③ · 异常恢复脆弱",
                "检索为空或工具报错时\n单向轨迹极易被噪声带偏",
                3,
            ),
        ]
        for xpos, head, body, trig in lim_specs:
            self.wait_until_line(trig)
            c = make_card(3.92, 1.38, stroke_color=ACCENT_CORAL).move_to([xpos, 2.02, 0])
            h = cn_text(head, font_size=16, color=ACCENT_CORAL, weight="BOLD", max_width=3.55).move_to(
                c.get_top() + DOWN * 0.30
            )
            b = cn_text(body, font_size=14, color=TEXT_PRIMARY, max_width=3.55, align="center").move_to(
                c.get_center() + DOWN * 0.22
            )
            self.play_synced(FadeIn(Group(c, h, b), shift=DOWN * 0.12), run_time=0.72)

        # Bridge Banner (line 4, y = 0.90)
        self.wait_until_line(4)
        bridge = make_badge(
            "演进主线：现代 AI Agent 全家桶均在同一条 Thought → Action → Observation 闭环基因上迭代补强",
            color=ACCENT_GOLD,
            font_size=15,
            max_width=12.2,
        ).move_to([0.0, 0.90, 0])
        self.play_synced(FadeIn(bridge, scale=0.96), run_time=0.75)

        # Bottom 4 Modern Agent Pillars (y = -0.64, h = 2.10 -> top +0.41, bottom -1.69)
        pillars = [
            (
                -4.68,
                "01",
                "Function Calling\n& MCP 协议",
                "将脆弱纯文本正则\n升级为强类型 Schema\n与标准化工具生态",
                ACCENT_BLUE,
                5,
            ),
            (
                -1.56,
                "02",
                "Reflexion 反思\n& 记忆压缩",
                "跨步自我反思纠偏\n摘要折叠外部记忆\n根治死循环与窗口墙",
                ACCENT_PURPLE,
                6,
            ),
            (
                1.56,
                "03",
                "Coding &\nComputer-Use",
                "终端 Bash 代码库\n与浏览器高频运转\n思行观测执行闭环",
                ACCENT_GOLD,
                7,
            ),
            (
                4.68,
                "04",
                "Agentic RL\n智能体强化学习",
                "兑现论文结语预言\n多轮环境结果奖励\n端到端优化思行策略",
                ACCENT_GREEN,
                8,
            ),
        ]
        for xpos, num, head, body, col, trig in pillars:
            self.wait_until_line(trig)
            c = make_card(2.94, 2.10, stroke_color=col).move_to([xpos, -0.64, 0])
            n_m = mono_text(num, font_size=18, color=col, max_width=0.8).move_to(
                c.get_top() + DOWN * 0.24 + LEFT * 1.12
            )
            h_m = cn_text(head, font_size=15, color=col, weight="BOLD", max_width=2.65, align="center").move_to(
                c.get_top() + DOWN * 0.62
            )
            b_m = cn_text(body, font_size=13, color=TEXT_PRIMARY, max_width=2.65, align="center").move_to(
                c.get_bottom() + UP * 0.62
            )
            self.play_synced(FadeIn(Group(c, n_m, h_m, b_m), shift=UP * 0.16), run_time=0.75)

        # Line 9: Final Closing Badge (y = -2.08, bottom ~ -2.31 >= -2.40)
        self.wait_until_line(9)
        close_badge = make_badge(
            r"从静态语言生成器到自主智能体：$\hat{\mathcal{A}} = \mathcal{A} \cup \mathcal{L}$ 写下了 Agent 时代的架构原点！",
            color=ACCENT_GREEN,
            font_size=15,
            max_width=12.2,
        ).move_to([0.0, -2.08, 0])
        self.play_synced(FadeIn(close_badge, shift=UP * 0.12), run_time=0.8)

        self.finish_sync()
