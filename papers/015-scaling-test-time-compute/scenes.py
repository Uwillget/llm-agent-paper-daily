#!/usr/bin/env python3
"""
Episode 015 — Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters
(Charlie Snell, Jaehoon Lee, Kelvin Xu, Aviral Kumar; UC Berkeley & Google DeepMind, 2024, arXiv:2408.03314 / ICLR 2025 Spotlight).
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
# Scene 01: Intro — Pretraining Bottleneck vs Test-Time Compute Scaling
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 06"
    section_title = "预训练瓶颈与第二增长曲线 · 测试时算力能否以小博大？"
    category_label = "核心直觉 · 范式跃迁"
    style_color = ACCENT_BLUE

    def construct(self):
        top_rule = Line([-6.5, 3.45, 0], [6.5, 3.45, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge(
            "UC Berkeley & Google DeepMind · ICLR 2025 Spotlight (arXiv:2408.03314)",
            color=ACCENT_GOLD,
            font_size=17,
            max_width=10.8,
        )
        venue_badge.move_to([0, 2.82, 0])

        main_title = Text(
            "Scaling LLM Test-Time Compute Optimally",
            font="Noto Sans CJK SC",
            font_size=40,
            weight="BOLD",
            color=TEXT_PRIMARY,
        ).move_to([0, 1.96, 0])

        sub_meta = cn_text(
            "打破预训练数据墙，自适应测试时算力在难题上效率提升超过 4 倍，反超 14 倍大模型",
            font_size=18,
            color=ACCENT_BLUE,
            max_width=11.6,
        ).next_to(main_title, DOWN, buff=0.20)

        self.play_synced(FadeIn(top_rule), FadeIn(venue_badge, shift=DOWN * 0.14), run_time=0.6)
        self.play_synced(Write(main_title), FadeIn(sub_meta, shift=UP * 0.12), run_time=1.0)

        # Paradigm progression cards
        p1_box = make_card(3.55, 1.52, stroke_color=TEXT_MUTED).move_to([-4.35, -0.35, 0])
        p1_h = cn_text("预训练单向扩参", font_size=20, color=TEXT_PRIMARY, weight="BOLD", max_width=3.2).move_to(p1_box.get_top() + DOWN * 0.40)
        p1_d = cn_text("一次性灌注人类文本\n万亿参数遭遇数据边际递减", font_size=15, color=TEXT_SECONDARY, max_width=3.2, align="center").move_to(p1_box.get_center() + DOWN * 0.25)
        p1 = Group(p1_box, p1_h, p1_d)

        p2_box = make_card(3.55, 1.52, stroke_color=ACCENT_GOLD).move_to([0.0, -0.35, 0])
        p2_h = cn_text("传统推理局限", font_size=20, color=ACCENT_GOLD, weight="BOLD", max_width=3.2).move_to(p2_box.get_top() + DOWN * 0.40)
        p2_d = cn_text("单向毫秒贪婪输出\n难题缺乏验算与反复草算", font_size=15, color=TEXT_SECONDARY, max_width=3.2, align="center").move_to(p2_box.get_center() + DOWN * 0.25)
        p2 = Group(p2_box, p2_h, p2_d)

        arr12 = Arrow(p1_box.get_right() + RIGHT * 0.06, p2_box.get_left() + LEFT * 0.06, buff=0.0, stroke_width=3, color=ACCENT_GOLD)

        p3_box = make_card(3.65, 1.52, stroke_color=ACCENT_GREEN, stroke_width=2.4).move_to([4.40, -0.35, 0])
        p3_h = cn_text("测试时算力扩展", font_size=19, color=ACCENT_GREEN, weight="BOLD", max_width=3.35).move_to(p3_box.get_top() + DOWN * 0.40)
        p3_d = cn_text("推理时自适应分配算力\n深思熟虑、探索与纠错！", font_size=15, color=TEXT_PRIMARY, max_width=3.35, align="center").move_to(p3_box.get_center() + DOWN * 0.25)
        p3 = Group(p3_box, p3_h, p3_d)

        arr23 = Arrow(p2_box.get_right() + RIGHT * 0.06, p3_box.get_left() + LEFT * 0.06, buff=0.0, stroke_width=3, color=ACCENT_GREEN)

        self.play_synced(FadeIn(p1, shift=UP * 0.14), run_time=0.65)
        self.wait_until_line(2)
        self.play_synced(GrowArrow(arr12), FadeIn(p2, shift=UP * 0.14), run_time=0.75)

        cap_pill = make_badge(
            "第一性原理启示：与其在预训练一次性锁死算力，不如在测试时按题自适应动态分配",
            color=ACCENT_CORAL,
            font_size=16,
            max_width=10.8,
        ).move_to([0, -1.82, 0])
        self.wait_until_line(4)
        self.play_synced(FadeIn(cap_pill, shift=UP * 0.10), run_time=0.7)

        self.wait_until_line(6)
        self.play_synced(
            FadeOut(cap_pill),
            GrowArrow(arr23),
            FadeIn(p3, shift=UP * 0.14),
            run_time=0.85,
        )

        gain_badge = make_badge(
            "震撼定量结论：难题提升效率超扩参 4 倍以上，FLOPs 等价下击败 14 倍巨型模型！",
            color=ACCENT_GREEN,
            font_size=16,
            max_width=11.2,
        ).move_to([0, -1.82, 0])
        self.play_synced(FadeIn(gain_badge, shift=UP * 0.12), run_time=0.8)
        self.wait_until_line(8)


# =============================================================================
# Scene 02: Framework & Difficulty Bins
# =============================================================================
class S02FrameworkAndDifficulty(SyncedScene):
    seg_id = "s02_framework_and_difficulty"
    chapter_tag = "02 / 06"
    section_title = "第一性原理框架 · 解耦 Proposer、Verifier 与五等分难度分桶"
    category_label = "系统架构 · 难度分桶"
    style_color = ACCENT_GOLD

    def construct(self):
        fig_frame, fig_img = make_paper_frame("fig2_search_methods.png", max_width=10.4, max_height=2.20)
        fig_group = Group(fig_frame, fig_img).next_to([0, 2.88, 0], DOWN, buff=0.0)

        caption = cn_text(
            "测试时系统两大概率角色：Proposer P(y|x) 提议解答，Verifier V(x,y) 评估单步或全局正确性",
            font_size=15,
            color=TEXT_MUTED,
            max_width=11.2,
        ).next_to(fig_group, DOWN, buff=0.10)

        left_card = make_card(5.6, 2.10, stroke_color=ACCENT_BLUE).move_to([-3.0, -1.25, 0])
        left_title = cn_text("系统解耦：Proposer 与 Verifier", font_size=18, color=ACCENT_BLUE, weight="BOLD").move_to(left_card.get_top() + DOWN * 0.35)
        left_body = cn_text(
            "① 提议模型：P(y|x) 自回归生成候选解答路径\n"
            "② 过程验证器：PRM 对每步给出置信度 V(x, y<=t)\n"
            "③ 核心优势：解耦探索与评估，各司其职互不干扰",
            font_size=15,
            color=TEXT_SECONDARY,
            max_width=5.1,
            line_spacing=0.25,
        ).move_to(left_card.get_center() + DOWN * 0.20)
        left_g = Group(left_card, left_title, left_body)

        right_card = make_card(5.6, 2.10, stroke_color=ACCENT_GOLD).move_to([3.0, -1.25, 0])
        right_title = cn_text("五等分难度分桶 (MATH pass@1)", font_size=18, color=ACCENT_GOLD, weight="BOLD").move_to(right_card.get_top() + DOWN * 0.35)
        right_body = cn_text(
            "• Bin 1 (极易): pass@1 in [0.8, 1.0]，一眼答对\n"
            "• Bin 2-3 (中等): pass@1 in [0.4, 0.8)，搜索发力\n"
            "• Bin 4-5 (极难): pass@1 in [0.0, 0.4)，单次命中极低\n"
            "※ 关键洞见：算力扩展收益与算法优劣强烈依赖题目难度！",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.1,
            line_spacing=0.22,
        ).move_to(right_card.get_center() + DOWN * 0.20)
        right_g = Group(right_card, right_title, right_body)

        self.play_synced(FadeIn(fig_group), FadeIn(caption), run_time=0.85)
        self.wait_until_line(2)
        self.play_synced(FadeIn(left_g, shift=UP * 0.15), run_time=0.8)
        self.wait_until_line(4)
        self.play_synced(FadeIn(right_g, shift=UP * 0.15), run_time=0.8)
        self.wait_until_line(7)


# =============================================================================
# Scene 03: PRM Search & Reward Hacking
# =============================================================================
class S03PrmSearchAndHacking(SyncedScene):
    seg_id = "s03_prm_search_and_hacking"
    chapter_tag = "03 / 06"
    section_title = "机制一 · PRM 引导搜索的威力与奖励作弊陷阱"
    category_label = "验证搜索 · 收益与边界"
    style_color = ACCENT_CORAL

    def construct(self):
        fig_frame, fig_img = make_paper_frame("fig3_prm_search_difficulty.png", max_width=10.4, max_height=2.20)
        fig_group = Group(fig_frame, fig_img).next_to([0, 2.88, 0], DOWN, buff=0.0)

        caption = cn_text(
            "原论文 Figure 3: PRM 搜索在简单桶上遭遇奖励作弊饱和，而在难题桶上展现强劲收益",
            font_size=15,
            color=TEXT_MUTED,
            max_width=11.2,
        ).next_to(fig_group, DOWN, buff=0.10)

        c1 = make_card(5.6, 2.10, stroke_color=ACCENT_CORAL).move_to([-3.0, -1.25, 0])
        t1 = cn_text("PRM 奖励作弊陷阱 (Reward Hacking)", font_size=18, color=ACCENT_CORAL, weight="BOLD").move_to(c1.get_top() + DOWN * 0.35)
        b1 = cn_text(
            "① 验证器非完美神谕，在深层搜索中累积误差\n"
            "② 简单题目上深度搜索误选高分虚假路径\n"
            "③ Bin 1 准确率随搜索反而下降 (88.4% -> 82.1%)\n"
            "※ 结论：过度优化 PRM 分数会诱导模型钻空子",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.1,
            line_spacing=0.22,
        ).move_to(c1.get_center() + DOWN * 0.20)
        g1 = Group(c1, t1, b1)

        c2 = make_card(5.6, 2.10, stroke_color=ACCENT_GREEN).move_to([3.0, -1.25, 0])
        t2 = cn_text("极难题上的不可替代破局力", font_size=18, color=ACCENT_GREEN, weight="BOLD").move_to(c2.get_top() + DOWN * 0.35)
        b2 = cn_text(
            "① 极难题 (Bin 5) 单次命中率极低 (仅 3.2%)\n"
            "② PRM 剪枝与搜索将稀有正确解捞取出来\n"
            "③ 并行 BoN 搜索在无完美验证器时鲁棒性最强\n"
            "※ 启示：验证器质量是测试时搜索的终极物理天花板",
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
        self.wait_until_line(7)


# =============================================================================
# Scene 04: Sequential Revisions & Tradeoff
# =============================================================================
class S04SequentialRevisions(SyncedScene):
    seg_id = "s04_sequential_revisions"
    chapter_tag = "04 / 06"
    section_title = "机制二 · 修正提议分布与顺序并行博弈"
    category_label = "动态分布 · 顺序修正"
    style_color = ACCENT_GREEN

    def construct(self):
        fig_frame, fig_img = make_paper_frame("fig5_proposal_revisions.png", max_width=10.4, max_height=2.20)
        fig_group = Group(fig_frame, fig_img).next_to([0, 2.88, 0], DOWN, buff=0.0)

        caption = cn_text(
            "原论文 Figure 4 & 5: 并行采样从固定分布抽样 vs 顺序修正多轮上下文动态平移分布",
            font_size=15,
            color=TEXT_MUTED,
            max_width=11.2,
        ).next_to(fig_group, DOWN, buff=0.10)

        c1 = make_card(5.6, 2.10, stroke_color=ACCENT_GOLD).move_to([-3.0, -1.25, 0])
        t1 = cn_text("并行采样的分布固化瓶颈", font_size=18, color=ACCENT_GOLD, weight="BOLD").move_to(c1.get_top() + DOWN * 0.35)
        b1 = cn_text(
            "• 从固定分布 P(y|x) 独立采样 N 条候选\n"
            "• 命中概率存在天花板 1 - (1 - p_corr)^N\n"
            "• 遭遇系统性思维偏置时，重复采样同一类错误\n"
            "※ 边际收益在 N=64 处过早发生饱和",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.1,
            line_spacing=0.22,
        ).move_to(c1.get_center() + DOWN * 0.20)
        g1 = Group(c1, t1, b1)

        c2 = make_card(5.6, 2.10, stroke_color=ACCENT_GREEN).move_to([3.0, -1.25, 0])
        t2 = cn_text("顺序修正与混合帕累托最优", font_size=18, color=ACCENT_GREEN, weight="BOLD").move_to(c2.get_top() + DOWN * 0.35)
        b2 = cn_text(
            "• 将历史失败压入上下文：P(y_t | x, y_1, ..., y_{t-1})\n"
            "• 模型学会识别死胡同并回溯，探索全新解空间\n"
            "• SFT 构造错误诊断与纠错链路引导反思\n"
            "※ 最优解：适度并行采样 + 局部顺序修正深度混合！",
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
        self.wait_until_line(7)


# =============================================================================
# Scene 05: FLOPs Exchange Rate vs 14x Model
# =============================================================================
class S05FlopsExchange14x(SyncedScene):
    seg_id = "s05_flops_exchange_14x"
    chapter_tag = "05 / 06"
    section_title = "机制三 · FLOPs 算力等价兑换率与击败 14 倍大模型"
    category_label = "规模法则 · 算力兑换"
    style_color = ACCENT_PURPLE

    def construct(self):
        fig_frame, fig_img = make_paper_frame("fig9_flops_matched_14x.png", max_width=10.4, max_height=2.20)
        fig_group = Group(fig_frame, fig_img).next_to([0, 2.88, 0], DOWN, buff=0.0)

        caption = cn_text(
            "原论文 Figure 9: 在综合 FLOPs 等价下，小模型 + 测试时自适应算力全面超越 14 倍大模型",
            font_size=15,
            color=TEXT_MUTED,
            max_width=11.2,
        ).next_to(fig_group, DOWN, buff=0.10)

        c1 = make_card(5.6, 2.10, stroke_color=ACCENT_PURPLE).move_to([-3.0, -1.25, 0])
        t1 = cn_text("算力投资兑换公式", font_size=18, color=ACCENT_PURPLE, weight="BOLD").move_to(c1.get_top() + DOWN * 0.35)
        b1 = cn_text(
            "• 预训练扩参 FLOPs: 6 * Delta_N * D_pretrain\n"
            "• 测试端投入 FLOPs: 2 * N_small * T_test * Q\n"
            "• 兑换比率 R = 预训练增量 / 测试端总耗费\n"
            "※ 在科研竞赛与复杂决策中 (Q 较小)，测试端极其划算！",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.1,
            line_spacing=0.22,
        ).move_to(c1.get_center() + DOWN * 0.20)
        g1 = Group(c1, t1, b1)

        c2 = make_card(5.6, 2.10, stroke_color=ACCENT_GREEN).move_to([3.0, -1.25, 0])
        t2 = cn_text("越级击败 14x 巨型模型实证", font_size=18, color=ACCENT_GREEN, weight="BOLD").move_to(c2.get_top() + DOWN * 0.35)
        b2 = cn_text(
            "• 14x 巨型基座 (pass@1): 48.2% (难题 12.4%)\n"
            "• 1x 小模型 + 自适应测试算力: 53.7% (难题 24.1%)\n"
            "• 整体反超 5.5 个百分点，极难题目斩获翻倍优势！\n"
            "※ 结论：以小博大在理论与工程上完全可行！",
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
        self.wait_until_line(7)


# =============================================================================
# Scene 06: Conclusion & Roadmap
# =============================================================================
class S06ConclusionAndRoadmap(SyncedScene):
    seg_id = "s06_conclusion_and_roadmap"
    chapter_tag = "06 / 06"
    section_title = "前沿范式跃迁 · 从外部搜索到端到端强化学习"
    category_label = "总结升华 · 范式演进"
    style_color = ACCENT_ORANGE

    def construct(self):
        c1 = make_card(3.8, 2.85, stroke_color=ACCENT_BLUE).move_to([-4.25, 0.35, 0])
        t1 = cn_text("外部搜索系统的痛点", font_size=18, color=ACCENT_BLUE, weight="BOLD").move_to(c1.get_top() + DOWN * 0.35)
        b1 = cn_text(
            "① 束搜索外挂 Python 调度\n"
            "② KV Cache 严重碎片化\n"
            "③ 推理并发与吞吐暴跌\n"
            "④ PRM 逐步打分缺乏长程连贯",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=3.5,
            line_spacing=0.26,
        ).move_to(c1.get_center() + DOWN * 0.15)
        g1 = Group(c1, t1, b1)

        c2 = make_card(3.8, 2.85, stroke_color=ACCENT_GOLD).move_to([0.0, 0.35, 0])
        t2 = cn_text("纯 RL 内化思维链", font_size=18, color=ACCENT_GOLD, weight="BOLD").move_to(c2.get_top() + DOWN * 0.35)
        b2 = cn_text(
            "① o1/o3 与 DeepSeek-R1 演进\n"
            "② 纯结果奖励自发涌现反思\n"
            "③ 自回归长思维链内化搜索\n"
            "④ 彻底抛弃外挂调度器",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=3.5,
            line_spacing=0.26,
        ).move_to(c2.get_center() + DOWN * 0.15)
        g2 = Group(c2, t2, b2)

        c3 = make_card(3.8, 2.85, stroke_color=ACCENT_GREEN).move_to([4.25, 0.35, 0])
        t3 = cn_text("真实环境验证闭环", font_size=18, color=ACCENT_GREEN, weight="BOLD").move_to(c3.get_top() + DOWN * 0.35)
        b3 = cn_text(
            "① 编译器与沙箱提供确定性判分\n"
            "② 规避神经网络奖励作弊\n"
            "③ 赋能代码、数学与智能体\n"
            "④ 测试时算力成为核心增长引擎",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=3.5,
            line_spacing=0.26,
        ).move_to(c3.get_center() + DOWN * 0.15)
        g3 = Group(c3, t3, b3)

        self.play_synced(FadeIn(g1, shift=UP * 0.15), run_time=0.8)
        self.wait_until_line(2)
        self.play_synced(FadeIn(g2, shift=UP * 0.15), run_time=0.8)
        self.wait_until_line(4)
        self.play_synced(FadeIn(g3, shift=UP * 0.15), run_time=0.8)

        final_badge = make_badge(
            "大模型新时代：从千亿静态参数军备竞赛，走向高质量自适应推理算力的动态分配！",
            color=ACCENT_GOLD,
            font_size=16,
            max_width=11.2,
        ).move_to([0, -1.82, 0])
        self.wait_until_line(5)
        self.play_synced(FadeIn(final_badge, shift=UP * 0.12), run_time=0.8)
        self.wait_until_line(6)
