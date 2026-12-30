#!/usr/bin/env python3
"""
Episode 016 — Reflexion: Language Agents with Verbal Reinforcement Learning
(Noah Shinn, Federico Cassano, Edward Berman, Ashwin Gopinath, Karthik Narasimhan, Shunyu Yao;
 Northeastern & Princeton, NeurIPS 2023, arXiv:2303.11366).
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
# Scene 01: Intro — Agent Dilemma & Verbal Reinforcement Learning
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 06"
    section_title = "智能体试错困境 · 从开环执行到语言强化学习"
    category_label = "核心痛点 · 范式跃迁"
    style_color = ACCENT_BLUE

    def construct(self):
        top_rule = Line([-6.5, 3.45, 0], [6.5, 3.45, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge(
            "Northeastern & Princeton · NeurIPS 2023 (arXiv:2303.11366)",
            color=ACCENT_GOLD,
            font_size=17,
            max_width=10.8,
        )
        venue_badge.move_to([0, 2.82, 0])

        main_title = Text(
            "Reflexion: Verbal Reinforcement Learning",
            font="Noto Sans CJK SC",
            font_size=38,
            weight="BOLD",
            color=TEXT_PRIMARY,
        ).move_to([0, 1.96, 0])

        sub_meta = cn_text(
            "冻结基座参数，将试错教训转化为文本反思与语义梯度，驱动智能体持续自主纠偏",
            font_size=18,
            color=ACCENT_BLUE,
            max_width=11.6,
        ).next_to(main_title, DOWN, buff=0.20)

        self.play_synced(FadeIn(top_rule), FadeIn(venue_badge, shift=DOWN * 0.14), run_time=0.6)
        self.play_synced(Write(main_title), FadeIn(sub_meta, shift=UP * 0.12), run_time=1.0)

        # Paradigm progression cards
        p1_box = make_card(3.55, 1.52, stroke_color=TEXT_MUTED).move_to([-4.35, -0.35, 0])
        p1_h = cn_text("开环单向执行", font_size=20, color=TEXT_PRIMARY, weight="BOLD", max_width=3.2).move_to(p1_box.get_top() + DOWN * 0.40)
        p1_d = cn_text("缺乏试错重试机制\n单步微小偏差导致全盘崩溃", font_size=15, color=TEXT_SECONDARY, max_width=3.2, align="center").move_to(p1_box.get_center() + DOWN * 0.25)
        p1 = Group(p1_box, p1_h, p1_d)

        p2_box = make_card(3.55, 1.52, stroke_color=ACCENT_CORAL).move_to([0.0, -0.35, 0])
        p2_h = cn_text("传统标量 RL 瓶颈", font_size=20, color=ACCENT_CORAL, weight="BOLD", max_width=3.2).move_to(p2_box.get_top() + DOWN * 0.40)
        p2_d = cn_text("参数梯度微调极度昂贵\n-1 标量打分丢失丰富因果细节", font_size=15, color=TEXT_SECONDARY, max_width=3.2, align="center").move_to(p2_box.get_center() + DOWN * 0.25)
        p2 = Group(p2_box, p2_h, p2_d)

        arr12 = Arrow(p1_box.get_right() + RIGHT * 0.06, p2_box.get_left() + LEFT * 0.06, buff=0.0, stroke_width=3, color=ACCENT_CORAL)

        p3_box = make_card(3.65, 1.52, stroke_color=ACCENT_GREEN, stroke_width=2.4).move_to([4.40, -0.35, 0])
        p3_h = cn_text("语言强化学习 Reflexion", font_size=19, color=ACCENT_GREEN, weight="BOLD", max_width=3.35).move_to(p3_box.get_top() + DOWN * 0.40)
        p3_d = cn_text("冻结参数 + 文本反思情景记忆\n以高维语义梯度驱动策略纠偏！", font_size=15, color=TEXT_PRIMARY, max_width=3.35, align="center").move_to(p3_box.get_center() + DOWN * 0.25)
        p3 = Group(p3_box, p3_h, p3_d)

        arr23 = Arrow(p2_box.get_right() + RIGHT * 0.06, p3_box.get_left() + LEFT * 0.06, buff=0.0, stroke_width=3, color=ACCENT_GREEN)

        self.play_synced(FadeIn(p1, shift=UP * 0.14), run_time=0.65)
        self.wait_until_line(2)
        self.play_synced(GrowArrow(arr12), FadeIn(p2, shift=UP * 0.14), run_time=0.75)

        cap_pill = make_badge(
            "痛点直击：大模型频繁微调代价高昂，标量奖励无法解释错误诱因",
            color=ACCENT_CORAL,
            font_size=16,
            max_width=10.8,
        ).move_to([0, -1.82, 0])
        self.wait_until_line(4)
        self.play_synced(FadeIn(cap_pill, shift=UP * 0.10), run_time=0.7)

        self.wait_until_line(5)
        self.play_synced(
            FadeOut(cap_pill),
            GrowArrow(arr23),
            FadeIn(p3, shift=UP * 0.14),
            run_time=0.85,
        )

        gain_badge = make_badge(
            "范式跃迁：无需参数反向传播，自然语言反思即高维语义梯度！",
            color=ACCENT_GREEN,
            font_size=16,
            max_width=11.2,
        ).move_to([0, -1.82, 0])
        self.play_synced(FadeIn(gain_badge, shift=UP * 0.12), run_time=0.8)
        self.wait_until_line(7)


# =============================================================================
# Scene 02: Tripartite Architecture & Algorithm 1
# =============================================================================
class S02TripartiteArchitecture(SyncedScene):
    seg_id = "s02_tripartite_architecture"
    chapter_tag = "02 / 06"
    section_title = "三位一体架构 · Actor、Evaluator 与 Self-Reflection"
    category_label = "系统架构 · 算法流程"
    style_color = ACCENT_GOLD

    def construct(self):
        fig_frame, fig_img = make_paper_frame("fig2_tripartite_architecture.png", max_width=10.4, max_height=2.20)
        fig_group = Group(fig_frame, fig_img).next_to([0, 2.88, 0], DOWN, buff=0.0)

        caption = cn_text(
            "Reflexion 三角色协同：Actor 执行采样，Evaluator 判定成败，Self-Reflection 提取因果反思",
            font_size=15,
            color=TEXT_MUTED,
            max_width=11.2,
        ).next_to(fig_group, DOWN, buff=0.10)

        left_card = make_card(5.6, 2.10, stroke_color=ACCENT_BLUE).move_to([-3.0, -1.25, 0])
        left_title = cn_text("三位一体角色解耦", font_size=18, color=ACCENT_BLUE, weight="BOLD").move_to(left_card.get_top() + DOWN * 0.35)
        left_body = cn_text(
            "① Actor (M_a)：根据任务目标与记忆采样动作轨迹\n"
            "② Evaluator (M_e)：验证执行结果给出成败信号 r_t\n"
            "③ Self-Reflection (M_sr)：失败时触发，生成归因批评\n"
            "※ 解答错在哪里、诱因是什么、下次如何改进",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.1,
            line_spacing=0.22,
        ).move_to(left_card.get_center() + DOWN * 0.20)
        left_g = Group(left_card, left_title, left_body)

        right_card = make_card(5.6, 2.10, stroke_color=ACCENT_GOLD).move_to([3.0, -1.25, 0])
        right_title = cn_text(r"策略参数化与情景记忆 ($\theta = \{M_a, \text{mem}\}$)", font_size=18, color=ACCENT_GOLD, weight="BOLD").move_to(right_card.get_top() + DOWN * 0.35)
        right_body = cn_text(
            "• 策略参数升维：模型权重冻结，记忆动态扩展\n"
            "• 滑动窗口约束：FIFO 维持最新 1~3 条核心反思\n"
            "• 上下文注入：Prompt = [目标, 少样本, 反思记忆]\n"
            "※ 在下一轮尝试中直接规避旧错，实现行为平移",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.1,
            line_spacing=0.22,
        ).move_to(right_card.get_center() + DOWN * 0.20)
        right_g = Group(right_card, right_title, right_body)

        self.play_synced(FadeIn(fig_group), FadeIn(caption), run_time=0.85)
        self.wait_until_line(2)
        self.play_synced(FadeIn(left_g, shift=UP * 0.15), run_time=0.8)
        self.wait_until_line(5)
        self.play_synced(FadeIn(right_g, shift=UP * 0.15), run_time=0.8)
        self.wait_until_line(7)


# =============================================================================
# Scene 03: ALFWorld Breakthrough
# =============================================================================
class S03AlfworldBreakthrough(SyncedScene):
    seg_id = "s03_alfworld_breakthrough"
    chapter_tag = "03 / 06"
    section_title = "具身决策破局 · ALFWorld 任务突破 95% 与幻觉死循环粉碎"
    category_label = "具身决策 · 消除幻觉"
    style_color = ACCENT_GREEN

    def construct(self):
        fig_frame, fig_img = make_paper_frame("fig3_alfworld_benchmark.png", max_width=10.4, max_height=2.20)
        fig_group = Group(fig_frame, fig_img).next_to([0, 2.88, 0], DOWN, buff=0.0)

        caption = cn_text(
            "原论文 Figure 3: ALFWorld 134 个长程任务成功率随试验轮次阶梯式上升，最终收敛至 97%",
            font_size=15,
            color=TEXT_MUTED,
            max_width=11.2,
        ).next_to(fig_group, DOWN, buff=0.10)

        c1 = make_card(5.6, 2.10, stroke_color=ACCENT_CORAL).move_to([-3.0, -1.25, 0])
        t1 = cn_text("行为幻觉死循环 (Hallucination Trap)", font_size=18, color=ACCENT_CORAL, weight="BOLD").move_to(c1.get_top() + DOWN * 0.35)
        b1 = cn_text(
            "① 基线智能体一旦误判目标位置即陷入行为打转\n"
            "② 柜子反复开合直到最大动作步数耗尽\n"
            "③ 单轮首次尝试成功率仅有 73.1%\n"
            "④ 无反思的机械重试 12 轮后仅停滞在 75.4%",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.1,
            line_spacing=0.22,
        ).move_to(c1.get_center() + DOWN * 0.20)
        g1 = Group(c1, t1, b1)

        c2 = make_card(5.6, 2.10, stroke_color=ACCENT_GREEN).move_to([3.0, -1.25, 0])
        t2 = cn_text("反思驱动阶梯进化 (73% -> 97%)", font_size=18, color=ACCENT_GREEN, weight="BOLD").move_to(c2.get_top() + DOWN * 0.35)
        b2 = cn_text(
            "• Trial 1 初始探索：73.1% 成功率\n"
            "• Trial 2 首轮反思：瞬间飙升至 87.3%\n"
            "• Trial 12 最终收敛：达到惊人的 97.0% (解决 130 题)\n"
            "※ 语义批评明确指示避开无效区域，彻底粉碎死锁！",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.1,
            line_spacing=0.22,
        ).move_to(c2.get_center() + DOWN * 0.20)
        g2 = Group(c2, t2, b2)

        self.play_synced(FadeIn(fig_group), FadeIn(caption), run_time=0.85)
        self.wait_until_line(2)
        self.play_synced(FadeIn(g1, shift=UP * 0.15), run_time=0.8)
        self.wait_until_line(4)
        self.play_synced(FadeIn(g2, shift=UP * 0.15), run_time=0.8)
        self.wait_until_line(7)


# =============================================================================
# Scene 04: HotpotQA Multi-Hop Reasoning & Ablation
# =============================================================================
class S04HotpotqaAblation(SyncedScene):
    seg_id = "s04_hotpotqa_ablation"
    chapter_tag = "04 / 06"
    section_title = "多跳推理与消融验证 · 语言反思为何碾压单纯历史堆叠"
    category_label = "多跳推理 · 记忆消融"
    style_color = ACCENT_PURPLE

    def construct(self):
        fig_frame, fig_img = make_paper_frame("fig4_hotpotqa_ablation.png", max_width=10.4, max_height=2.20)
        fig_group = Group(fig_frame, fig_img).next_to([0, 2.88, 0], DOWN, buff=0.0)

        caption = cn_text(
            "原论文 Table 1 & Figure 4: 精炼反思相比单纯堆叠历史轨迹带来 +8% 纯净语义增益",
            font_size=15,
            color=TEXT_MUTED,
            max_width=11.2,
        ).next_to(fig_group, DOWN, buff=0.10)

        c1 = make_card(5.6, 2.10, stroke_color=TEXT_MUTED).move_to([-3.0, -1.25, 0])
        t1 = cn_text("原始历史全量堆叠的瓶颈 (46%)", font_size=18, color=TEXT_PRIMARY, weight="BOLD").move_to(c1.get_top() + DOWN * 0.35)
        b1 = cn_text(
            "① 简单拼接上一轮执行轨迹仅达到 46.0% 准确率\n"
            "② 原始轨迹包含大量无效搜索与网页噪音\n"
            "③ 注意力被稀释，甚至诱导模型模仿历史错误语法\n"
            "※ 结论：无损堆叠上下文不等于有效记忆！",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.1,
            line_spacing=0.22,
        ).move_to(c1.get_center() + DOWN * 0.20)
        g1 = Group(c1, t1, b1)

        c2 = make_card(5.6, 2.10, stroke_color=ACCENT_PURPLE).move_to([3.0, -1.25, 0])
        t2 = cn_text("情景记忆有损提炼的威力 (54%)", font_size=18, color=ACCENT_PURPLE, weight="BOLD").move_to(c2.get_top() + DOWN * 0.35)
        b2 = cn_text(
            "• Reflexion 浓缩反思直冲 54.0% 确切匹配率\n"
            "• 相比原始轨迹堆叠斩获 +8.0% 净胜增益\n"
            "• 将复杂冗余失败压缩为 2~3 句高阶因果诊断\n"
            "※ 证明：语义反思的本质是错误归因与注意力聚焦",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.1,
            line_spacing=0.22,
        ).move_to(c2.get_center() + DOWN * 0.20)
        g2 = Group(c2, t2, b2)

        self.play_synced(FadeIn(fig_group), FadeIn(caption), run_time=0.85)
        self.wait_until_line(3)
        self.play_synced(FadeIn(g1, shift=UP * 0.15), run_time=0.8)
        self.wait_until_line(5)
        self.play_synced(FadeIn(g2, shift=UP * 0.15), run_time=0.8)
        self.wait_until_line(6)


# =============================================================================
# Scene 05: Code Synthesis & False Positive Diagnostic
# =============================================================================
class S05CodeSynthesisAndPitfall(SyncedScene):
    seg_id = "s05_code_synthesis_and_pitfall"
    chapter_tag = "05 / 06"
    section_title = "代码生成与真实陷阱 · 从 HumanEval 91% 到假阳性反噬深度复盘"
    category_label = "代码合成 · 假阳性陷阱"
    style_color = ACCENT_CORAL

    def construct(self):
        fig_frame, fig_img = make_paper_frame("fig5_programming_benchmarks.png", max_width=10.4, max_height=2.20)
        fig_group = Group(fig_frame, fig_img).next_to([0, 2.88, 0], DOWN, buff=0.0)

        caption = cn_text(
            "代码自修复在 HumanEval 斩获 91%，但自生成测试 16.3% 假阳性率在 MBPP 造成反噬",
            font_size=15,
            color=TEXT_MUTED,
            max_width=11.2,
        ).next_to(fig_group, DOWN, buff=0.10)

        c1 = make_card(5.6, 2.10, stroke_color=ACCENT_BLUE).move_to([-3.0, -1.25, 0])
        t1 = cn_text("单元测试闭环突破 (80.1% -> 91.0%)", font_size=18, color=ACCENT_BLUE, weight="BOLD").move_to(c1.get_top() + DOWN * 0.35)
        b1 = cn_text(
            "① HumanEval pass@1 从 80.1% 狂飙至 91.0%\n"
            "② LeetCodeHardGym 难题通过率翻倍 (7.5% -> 15.0%)\n"
            "③ 利用编译器与单测输出精准定位语法及边界漏洞\n"
            "※ 展现了代码环境交互自我修复的强大潜力",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.1,
            line_spacing=0.22,
        ).move_to(c1.get_center() + DOWN * 0.20)
        g1 = Group(c1, t1, b1)

        c2 = make_card(5.6, 2.10, stroke_color=ACCENT_CORAL).move_to([3.0, -1.25, 0])
        t2 = cn_text("自测假阳性陷阱 (False Positive Trap)", font_size=18, color=ACCENT_CORAL, weight="BOLD").move_to(c2.get_top() + DOWN * 0.35)
        b2 = cn_text(
            "• MBPP 负增长警钟：无监督自生成测试漏洞多\n"
            "• 内部单元测试假阳性率高达 16.3%\n"
            "• 简陋测试误判错误代码，Evaluator 过早终止迭代\n"
            "※ 核心洞见：Evaluator 的可靠性是语言强化学习的天花板！",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.1,
            line_spacing=0.22,
        ).move_to(c2.get_center() + DOWN * 0.20)
        g2 = Group(c2, t2, b2)

        self.play_synced(FadeIn(fig_group), FadeIn(caption), run_time=0.85)
        self.wait_until_line(3)
        self.play_synced(FadeIn(g1, shift=UP * 0.15), run_time=0.8)
        self.wait_until_line(5)
        self.play_synced(FadeIn(g2, shift=UP * 0.15), run_time=0.8)
        self.wait_until_line(6)


# =============================================================================
# Scene 06: Limits & Modern Agentic RL
# =============================================================================
class S06LimitsAndModernAgenticRl(SyncedScene):
    seg_id = "s06_limits_and_modern_agentic_rl"
    chapter_tag = "06 / 06"
    section_title = "范式边界与演进启示 · 从外部循环反射到现代内置强化学习"
    category_label = "总结升华 · 范式演进"
    style_color = ACCENT_ORANGE

    def construct(self):
        fig_frame, fig_img = make_paper_frame("fig6_ablation_and_evolution.png", max_width=10.4, max_height=2.20)
        fig_group = Group(fig_frame, fig_img).next_to([0, 2.88, 0], DOWN, buff=0.0)

        caption = cn_text(
            "HumanEval Rust 50 全要素消融验证反思价值，思想演进深刻启发 o1 与 DeepSeek-R1",
            font_size=15,
            color=TEXT_MUTED,
            max_width=11.2,
        ).next_to(fig_group, DOWN, buff=0.10)

        c1 = make_card(5.6, 2.10, stroke_color=ACCENT_BLUE).move_to([-3.0, -1.25, 0])
        t1 = cn_text("Reflexion 的历史局限", font_size=18, color=ACCENT_BLUE, weight="BOLD").move_to(c1.get_top() + DOWN * 0.35)
        b1 = cn_text(
            "① 依赖外部 Python 框架轮询，工程延迟与显存开销大\n"
            "② 上下文窗口容量受限，滑动窗口面临遗忘与冲突\n"
            "③ 缺乏参数内化固化：任务结束清空记忆，模型未进化\n"
            "※ 本质上仍属于外部提示工程控制流包装器",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.1,
            line_spacing=0.22,
        ).move_to(c1.get_center() + DOWN * 0.20)
        g1 = Group(c1, t1, b1)

        c2 = make_card(5.6, 2.10, stroke_color=ACCENT_ORANGE).move_to([3.0, -1.25, 0])
        t2 = cn_text("现代推理大模型演进 (o1 / DeepSeek-R1)", font_size=18, color=ACCENT_ORANGE, weight="BOLD").move_to(c2.get_top() + DOWN * 0.35)
        b2 = cn_text(
            "• 从外部调度走向端到端纯强化学习 (RL 奖励驱动)\n"
            "• 模型自回归长思维链自发涌现验算、反思与回溯\n"
            "• 语言反思内化为深层权重参数，终身保留进化成果\n"
            "※ Reflexion 确立了语义梯度的第一性原理基石！",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.1,
            line_spacing=0.22,
        ).move_to(c2.get_center() + DOWN * 0.20)
        g2 = Group(c2, t2, b2)

        self.play_synced(FadeIn(fig_group), FadeIn(caption), run_time=0.85)
        self.wait_until_line(2)
        self.play_synced(FadeIn(g1, shift=UP * 0.15), run_time=0.8)
        self.wait_until_line(4)
        self.play_synced(FadeIn(g2, shift=UP * 0.15), run_time=0.8)
        self.wait_until_line(6)
