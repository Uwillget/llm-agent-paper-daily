#!/usr/bin/env python3
"""
Episode 017 — SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering
(John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, Ofir Press;
 Princeton University, NeurIPS 2024, arXiv:2405.15793).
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
# Scene 01: Intro — HCI vs ACI Paradigm Shift
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 06"
    section_title = "人机交互到智能体交互 · 软件工程智能体的范式革命"
    category_label = "核心痛点 · 范式跃迁"
    style_color = ACCENT_BLUE

    def construct(self):
        top_rule = Line([-6.5, 3.45, 0], [6.5, 3.45, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge(
            "Princeton University (PLI) · NeurIPS 2024 (arXiv:2405.15793)",
            color=ACCENT_GOLD,
            font_size=17,
            max_width=10.8,
        )
        venue_badge.move_to([0, 2.82, 0])

        main_title = Text(
            "SWE-agent: Agent-Computer Interfaces (ACI)",
            font="Noto Sans CJK SC",
            font_size=32,
            weight="BOLD",
            color=TEXT_PRIMARY,
        )
        main_title.next_to(venue_badge, DOWN, buff=0.22)

        sub_title = cn_text(
            "将大模型视作全新数字端用户 · 定制专用工具链消除认知阻抗与上下文爆炸",
            font_size=18,
            color=ACCENT_BLUE,
        )
        sub_title.next_to(main_title, DOWN, buff=0.18)

        card_w, card_h = 3.65, 3.3
        c1, c1_content = make_card(
            title="传统人类交互 (HCI)",
            bullets=[
                "• 专为人类高视觉扫描带宽设计",
                "• 依赖全功能 IDE 与交互终端",
                "• 单命令 cat 产生数千行滚屏",
                "• 模型自注意力瞬时被海量日志淹没",
                "• 缺乏即时波浪线纠错导致级联崩溃",
            ],
            width=card_w,
            height=card_h,
            stroke_color=TEXT_MUTED,
            font_size=14,
        )
        c1.move_to([-4.1, -0.6, 0])

        c2, c2_content = make_card(
            title="智能体认知瓶颈 (Bottlenecks)",
            bullets=[
                "• 上下文预算严格受限 ($O(N^2)$ 计算)",
                "• 极易受冗余 warning 干扰发生幻觉",
                "• 原生 sed/echo 缺乏原子回显",
                "• 标点缩进轻微失误导致整个文件损坏",
                "• 早期 SWE-bench 解决率不足 2%",
            ],
            width=card_w,
            height=card_h,
            stroke_color=ACCENT_CORAL,
            font_size=14,
        )
        c2.move_to([0.0, -0.6, 0])

        c3, c3_content = make_card(
            title="SWE-agent ACI 革命",
            bullets=[
                "• 结构化搜索：边界截断防爆屏",
                "• 100 行视窗浏览：聚焦核心函数",
                "• 原子化编辑：带 Linter 语法守卫",
                "• 语法错误即时回滚，不破坏代码",
                "• SWE-bench 狂飙至 12.5% (6.4x)",
            ],
            width=card_w,
            height=card_h,
            stroke_color=ACCENT_GREEN,
            font_size=14,
        )
        c3.move_to([4.1, -0.6, 0])

        a1 = Arrow(c1.get_right(), c2.get_left(), buff=0.15, stroke_width=4, color=ACCENT_CORAL)
        a2 = Arrow(c2.get_right(), c3.get_left(), buff=0.15, stroke_width=4, color=ACCENT_GREEN)

        self.play(Create(top_rule), FadeIn(venue_badge), Write(main_title), FadeIn(sub_title), run_time=1.0)
        self.play(FadeIn(c1), GrowArrow(a1), FadeIn(c2), GrowArrow(a2), FadeIn(c3), run_time=1.5)
        self.wait(2.0)


# =============================================================================
# Scene 02: ACI Design Principles
# =============================================================================
class S02ACIPrinciples(SyncedScene):
    seg_id = "s02_aci_principles"
    chapter_tag = "02 / 06"
    section_title = "ACI 四大设计准则 · 语言模型的认知物理学"
    category_label = "第一性原理 · 架构设计"
    style_color = ACCENT_GOLD

    def construct(self):
        fig2_img = make_paper_frame("fig2_architecture.png", max_width=11.6, max_height=2.25)
        fig2_img.next_to([0, 2.88, 0], DOWN, buff=0.0)

        card_w, card_h = 2.85, 3.1
        cards_data = [
            ("1. 简单自解释性", ["• 剔除繁杂冷僻参数", "• 命令功能高度单一明确", "• 降低 Prompt 学习负担", "• 零样本与少样本极易对齐"], ACCENT_BLUE, -4.5),
            ("2. 高频紧凑聚合", ["• 搜索与切片单步完成", "• 消除反复拼接中间状态", "• 减少无意义轨迹步数消耗", "• 保持核心调试主线聚焦"], ACCENT_GOLD, -1.5),
            ("3. 精准精简反馈", ["• 严格压制不必要 stdout", "• 每次回显约 600 Tokens", "• 显式行号消除歧义", "• 防止自注意力严重稀释"], ACCENT_GREEN, 1.5),
            ("4. 语法阻断护栏", ["• 编辑前置运行 AST/Linter", "• 引入 SyntaxError 立即驳回", "• 自动回滚，磁盘代码无伤", "• 阻断级联崩溃死循环"], ACCENT_CORAL, 4.5),
        ]

        card_mobs = []
        for title, bullets, color, x_pos in cards_data:
            c, _ = make_card(title=title, bullets=bullets, width=card_w, height=card_h, stroke_color=color, font_size=13)
            c.move_to([x_pos, -0.95, 0])
            card_mobs.append(c)

        self.play(FadeIn(fig2_img), run_time=1.0)
        self.play(*[FadeIn(c) for c in card_mobs], run_time=1.5)
        self.wait(2.0)


# =============================================================================
# Scene 03: Custom Tooling
# =============================================================================
class S03CustomTooling(SyncedScene):
    seg_id = "s03_custom_tooling"
    chapter_tag = "03 / 06"
    section_title = "三大专用工具链 · 结构化搜索、视窗浏览与护栏编辑"
    category_label = "核心工具 · 交互内核"
    style_color = ACCENT_GREEN

    def construct(self):
        fig3_img = make_paper_frame("fig3_tooling.png", max_width=11.6, max_height=2.25)
        fig3_img.next_to([0, 2.88, 0], DOWN, buff=0.0)

        c1, _ = make_card(
            title="结构化搜索 (Search)",
            bullets=[
                "• `search_dir`: 目录级摘要聚合",
                "• `search_file`: 单文件行号视窗",
                "• `find_file`: 目录深度受限查找",
                "• 彻底杜绝 grep 爆出两万行日志",
            ],
            width=3.7,
            height=3.1,
            stroke_color=ACCENT_BLUE,
            font_size=14,
        )
        c1.move_to([-4.0, -0.95, 0])

        c2, _ = make_card(
            title="视窗化浏览 (Window Pager)",
            bullets=[
                "• `open <path> [line]`: 居中打开",
                "• 黄金 100 行视窗 (WINDOW=100)",
                "• `goto` / `scroll_up` / `scroll_down`",
                "• 兼顾函数局部依赖与注意力经济",
            ],
            width=3.7,
            height=3.1,
            stroke_color=ACCENT_GREEN,
            font_size=14,
        )
        c2.move_to([0.0, -0.95, 0])

        c3, _ = make_card(
            title="护栏编辑器 (Guarded Editor)",
            bullets=[
                "• `edit <start>:<end>`: 原子化区间替换",
                "• 沙箱内存运行 flake8 / AST 语法检查",
                "• 发现缩进或括号错误直接拒绝写入",
                "• 返回行号定位 diff，引导自愈修复",
            ],
            width=3.7,
            height=3.1,
            stroke_color=ACCENT_CORAL,
            font_size=14,
        )
        c3.move_to([4.0, -0.95, 0])

        self.play(FadeIn(fig3_img), run_time=1.0)
        self.play(FadeIn(c1), FadeIn(c2), FadeIn(c3), run_time=1.5)
        self.wait(2.0)


# =============================================================================
# Scene 04: Benchmark Results
# =============================================================================
class S04BenchmarkSWEBench(SyncedScene):
    seg_id = "s04_benchmark_swebench"
    chapter_tag = "04 / 06"
    section_title = "SWE-bench 基准对决 · 真实代码仓库与六倍跨越"
    category_label = "基准突破 · SOTA"
    style_color = ACCENT_PURPLE

    def construct(self):
        fig4_img = make_paper_frame("fig4_benchmark_results.png", max_width=11.6, max_height=2.25)
        fig4_img.next_to([0, 2.88, 0], DOWN, buff=0.0)

        c1, _ = make_card(
            title="SWE-bench Full (2,294 Issues)",
            bullets=[
                "• 非交互式检索基线 (Claude 2): 1.96%",
                "• GPT-4 Retrieval 基线: 1.74%",
                "• Claude 3 Opus Retrieval: 3.79%",
                "• SWE-agent (GPT-4 Turbo): 12.47%",
                "• 斩获 6.4 倍跨越，解决 286 个复杂缺陷",
            ],
            width=5.6,
            height=3.1,
            stroke_color=ACCENT_PURPLE,
            font_size=14,
        )
        c1.move_to([-3.1, -0.95, 0])

        c2, _ = make_card(
            title="核心亮点与普适性",
            bullets=[
                "• SWE-bench Lite (300): 狂飙至 18.00%",
                "• HumanEvalFix: 达 87.7% pass@1 (vs 76.8%)",
                "• 原生 Bash 仅 11.0%，ACI 纯净增益 +7.0%",
                "• 相同底座模型下证实接口的决定性力量",
                "• 首次证明自主 Agent 能解决工业级难题",
            ],
            width=5.6,
            height=3.1,
            stroke_color=ACCENT_GOLD,
            font_size=14,
        )
        c2.move_to([3.1, -0.95, 0])

        self.play(FadeIn(fig4_img), run_time=1.0)
        self.play(FadeIn(c1), FadeIn(c2), run_time=1.5)
        self.wait(2.0)


# =============================================================================
# Scene 05: Ablation Analysis
# =============================================================================
class S05AblationAnalysis(SyncedScene):
    seg_id = "s05_ablation_analysis"
    chapter_tag = "05 / 06"
    section_title = "系统消融实验 · 为什么裸写 Shell 与整文件回显必死？"
    category_label = "深度解码 · 消融证伪"
    style_color = ACCENT_ORANGE

    def construct(self):
        fig5_img = make_paper_frame("fig5_ablations.png", max_width=11.6, max_height=2.25)
        fig5_img.next_to([0, 2.88, 0], DOWN, buff=0.0)

        c1, _ = make_card(
            title="专用编辑器剥离消融",
            bullets=[
                "• 强制使用 sed / echo 编辑代码",
                "• 解决率从 18.0% 暴跌至 10.3% (-7.7%)",
                "• 跨行正则转义语法极易产生语法错位",
                "• 缺乏即时回显导致模型盲目盲改",
            ],
            width=3.7,
            height=3.1,
            stroke_color=ACCENT_CORAL,
            font_size=14,
        )
        c1.move_to([-4.0, -0.95, 0])

        c2, _ = make_card(
            title="语法检查护栏消融",
            bullets=[
                "• 关停 Linter 前置拦截检查",
                "• 解决率下降至 15.0% (-3.0%)",
                "• 缩进错误静默写入引发级联崩溃",
                "• 护栏赋予模型宝贵的自我修正机会",
            ],
            width=3.7,
            height=3.1,
            stroke_color=ACCENT_ORANGE,
            font_size=14,
        )
        c2.move_to([0.0, -0.95, 0])

        c3, _ = make_card(
            title="视窗大小 100 行黄金律",
            bullets=[
                "• 30 行过窄 (14.3%): 频繁 scroll 消耗步数",
                "• 全文件漫灌 (12.7%): 5000+ tokens 淹没注意力",
                "• 100 行黄金视窗 (18.0%): 最佳平衡点",
                "• 历史剪枝：同类错误只留首条，防止膨胀",
            ],
            width=3.7,
            height=3.1,
            stroke_color=ACCENT_GREEN,
            font_size=14,
        )
        c3.move_to([4.0, -0.95, 0])

        self.play(FadeIn(fig5_img), run_time=1.0)
        self.play(FadeIn(c1), FadeIn(c2), FadeIn(c3), run_time=1.5)
        self.wait(2.0)


# =============================================================================
# Scene 06: Evolution & Future
# =============================================================================
class S06CodingAgentFuture(SyncedScene):
    seg_id = "s06_coding_agent_future"
    chapter_tag = "06 / 06"
    section_title = "工业级 Coding Agent 演进图谱与未竟挑战"
    category_label = "范式演进 · 未来图景"
    style_color = ACCENT_BLUE

    def construct(self):
        fig6_img = make_paper_frame("fig6_agent_evolution.png", max_width=11.6, max_height=2.25)
        fig6_img.next_to([0, 2.88, 0], DOWN, buff=0.0)

        c1, _ = make_card(
            title="演进黄金三角",
            bullets=[
                "• ReAct: 思考与行动的闭环内核",
                "• Reflexion: 语言反思与情景记忆",
                "• SWE-agent: 数字环境的阻抗对齐",
                "• 三者共同奠定现代智能体骨架",
            ],
            width=5.6,
            height=3.1,
            stroke_color=ACCENT_BLUE,
            font_size=14,
        )
        c1.move_to([-3.1, -0.95, 0])

        c2, _ = make_card(
            title="前沿工业实践与未来",
            bullets=[
                "• Devin / Cursor / Claude Code 全面采用 ACI",
                "• 下一步：结合强化学习长思维链搜索 (R1 范式)",
                "• 动态环境反馈驱动测试时自演化",
                "• 从学术概念迈向严肃软件工程 AGI",
            ],
            width=5.6,
            height=3.1,
            stroke_color=ACCENT_GOLD,
            font_size=14,
        )
        c2.move_to([3.1, -0.95, 0])

        self.play(FadeIn(fig6_img), run_time=1.0)
        self.play(FadeIn(c1), FadeIn(c2), run_time=1.5)
        self.wait(2.0)
