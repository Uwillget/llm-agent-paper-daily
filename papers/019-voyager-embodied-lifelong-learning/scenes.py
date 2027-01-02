#!/usr/bin/env python3
"""
Episode 019 — Voyager: An Open-Ended Embodied Agent with Large Language Models
(Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, Anima Anandkumar;
 NVIDIA / Caltech / Stanford / UT Austin, NeurIPS 2023 Spotlight / arXiv:2305.16291).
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
# Scene 01: Intro — The Embodied Open-World Lifelong Learning Challenge
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 06"
    section_title = "开放世界具身探索与电机控制诅咒 · 终身学习智能体的开创性破局"
    category_label = "核心瓶颈 · 范式跃迁"
    style_color = ACCENT_BLUE

    def construct(self):
        top_rule = Line([-6.5, 3.45, 0], [6.5, 3.45, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge(
            "NeurIPS 2023 Spotlight · NVIDIA / Caltech / Stanford / UT Austin (arXiv:2305.16291)",
            ACCENT_GOLD,
            font_size=17,
        ).move_to([0, 2.50, 0])

        paper_title = cn_text(
            "Voyager: An Open-Ended Embodied Agent with Large Language Models",
            font_size=27,
            weight="BOLD",
            color=TEXT_PRIMARY,
        ).move_to([0, 1.80, 0])

        sub_claim = cn_text(
            r"以代码为动作表征 · 突破传统强化学习电机诅咒与灾难遗忘的具身终身进化系统",
            font_size=18,
            color=ACCENT_BLUE,
        ).move_to([0, 1.25, 0])

        # 3 Pillar Comparison Cards
        c1 = make_card(
            "传统强化学习困局",
            [
                r"• 电机控制动作空间诅咒（键盘/鼠标）",
                r"• 长程稀疏奖励导致样本效率极低",
                r"• 策略网络参数更新遭遇灾难性遗忘",
                r"• 难以沉淀复合分层高级技能",
            ],
            width=3.9,
            height=2.8,
            stroke_color=TEXT_MUTED,
        ).move_to([-4.3, -0.65, 0])

        arrow1 = Arrow([-2.2, -0.65, 0], [-1.8, -0.65, 0], buff=0.1, color=ACCENT_GOLD, stroke_width=4)

        c2 = make_card(
            "纯文本 Agent 局限",
            [
                r"• 纯自然语言难以直接映射 3D 几何控制",
                r"• 单次长程交互上下文物理窗口溢出",
                r"• 缺乏真实执行报错堆栈闭环反馈",
                r"• 存在虚假宣称完成的任务幻觉",
            ],
            width=3.9,
            height=2.8,
            stroke_color=ACCENT_CORAL,
        ).move_to([0, -0.65, 0])

        arrow2 = Arrow([2.1, -0.65, 0], [2.5, -0.65, 0], buff=0.1, color=ACCENT_GOLD, stroke_width=4)

        c3 = make_card(
            "Voyager 范式跃迁",
            [
                r"• 代码即动作空间（Mineflayer API）",
                r"• 自动课程驱动近侧发展区好奇心探索",
                r"• 向量检索技能库持久沉淀程序记忆",
                r"• 零参数微调实现开放世界终身学习",
            ],
            width=3.9,
            height=2.8,
            stroke_color=ACCENT_GREEN,
        ).move_to([4.3, -0.65, 0])

        self.play(Create(top_rule), FadeIn(venue_badge), Write(paper_title), FadeIn(sub_claim))
        self.wait(1.5)
        self.play(FadeIn(c1), GrowArrow(arrow1))
        self.play(FadeIn(c2), GrowArrow(arrow2))
        self.play(FadeIn(c3))
        self.wait_until_end()


# =============================================================================
# Scene 02: Tripartite Architecture Overview
# =============================================================================
class S02TripartiteArchitecture(SyncedScene):
    seg_id = "s02_tripartite_architecture"
    chapter_tag = "02 / 06"
    section_title = "三位一体架构总览 · 自动课程、迭代式代码生成与终身技能库"
    category_label = "系统蓝图 · 闭环动力学"
    style_color = ACCENT_GOLD

    def construct(self):
        top_fig = make_paper_frame("fig1_voyager_architecture.png", max_width=11.6, max_height=2.25)
        top_fig.next_to([0, 2.88, 0], DOWN, buff=0.0)

        # Bottom 3 explanatory panels
        b1 = make_card(
            "1. 自动课程驱动器",
            [
                r"• 输入：$S_t = (I_t, H_t, B_t, T_t)$",
                r"• 结合当前背包与地理生物群系",
                r"• 提出近侧发展区难度递进目标 $g_t$",
                r"• 保持好奇心最大化与系统性探索",
            ],
            width=3.8,
            height=2.45,
            stroke_color=ACCENT_BLUE,
        ).move_to([-4.1, -1.05, 0])

        b2 = make_card(
            "2. 迭代式代码 Prompt 机制",
            [
                r"• 综合任务、检索技能与控制 API",
                r"• 驱动 GPT-4 合成异步 JS 控制代码",
                r"• 捕获编译器语法错误与运行时堆栈",
                r"• 独立 Critic 裁判对比背包差量 $\Delta I_t$",
            ],
            width=4.0,
            height=2.45,
            stroke_color=ACCENT_GOLD,
        ).move_to([0.1, -1.05, 0])

        b3 = make_card(
            "3. 向量索引技能库",
            [
                r"• 验证通过的代码固化为具身动作技能",
                r"• Key: 任务语义嵌入 $e_s \in \mathbb{R}^{1536}$",
                r"• Value: 完整可执行 JavaScript 函数体",
                r"• 复杂技能自动嵌套调用底层技能",
            ],
            width=3.8,
            height=2.45,
            stroke_color=ACCENT_GREEN,
        ).move_to([4.2, -1.05, 0])

        self.play(FadeIn(top_fig))
        self.wait(1.5)
        self.play(FadeIn(b1))
        self.play(FadeIn(b2))
        self.play(FadeIn(b3))
        self.wait_until_end()


# =============================================================================
# Scene 03: Automatic Curriculum Mechanics
# =============================================================================
class S03AutomaticCurriculum(SyncedScene):
    seg_id = "s03_automatic_curriculum"
    chapter_tag = "03 / 06"
    section_title = "自动课程驱动机制 · 近侧发展区、好奇心最大化与任务先决分解"
    category_label = "探索内驱力 · 目标演化"
    style_color = ACCENT_CORAL

    def construct(self):
        c_left = make_card(
            "近侧发展区 (ZPD) 与状态建模",
            [
                r"• 观测元组：$o_t = \langle I_t, H_t, B_t, T_t, V_t \rangle$",
                r"• 背包清单 $I_t$、生命值 $H_t$、生物群系 $B_t$",
                r"• 历史成功队列 $\mathcal{H}_{\mathrm{success}}$ 与失败记录 $\mathcal{H}_{\mathrm{fail}}$",
                r"• 目标提议：$g_t = \arg\max_g \mathcal{U}_{\mathrm{curiosity}}(g \mid o_t)$",
                r"• 既具有探索挑战性，又在当前能力范围内可行",
            ],
            width=5.8,
            height=3.4,
            stroke_color=ACCENT_CORAL,
        ).move_to([-3.2, 0.45, 0])

        c_right = make_card(
            "先决依赖断裂与自适应回溯",
            [
                r"• 常见强化学习陷阱一：局部过度探索（盲目砍树）",
                r"• 常见强化学习陷阱二：目标好高骛远（徒手打龙）",
                r"• 案例：挖掘铁矿失败（缺少石镐支持）",
                r"• 课程自适应回退：提议'采集圆石并制造石镐'",
                r"• 顺次点亮科技树工艺节点，修补动作依赖链",
            ],
            width=5.8,
            height=3.4,
            stroke_color=ACCENT_GOLD,
        ).move_to([3.2, 0.45, 0])

        bot_summary = make_card(
            "核心认知洞察",
            [
                r"自动课程将全局开放式探索分解为无监督的自适应子目标序列，无需任何人工设计的外在稀疏奖励函数",
            ],
            width=12.2,
            height=1.4,
            stroke_color=ACCENT_BLUE,
        ).move_to([0, -1.60, 0])

        self.play(FadeIn(c_left), FadeIn(c_right))
        self.wait(2.0)
        self.play(FadeIn(bot_summary))
        self.wait_until_end()


# =============================================================================
# Scene 04: Iterative Prompting with Tripartite Feedback & Critic
# =============================================================================
class S04IterativePromptingCritic(SyncedScene):
    seg_id = "s04_iterative_prompting_critic"
    chapter_tag = "04 / 06"
    section_title = "迭代式代码 Prompt 与三重闭环 · 编译器纠错、运行时异常与自验证裁判"
    category_label = "鲁棒执行 · 防伪裁判"
    style_color = ACCENT_PURPLE

    def construct(self):
        c1 = make_card(
            "1. 编译器静态语法反馈",
            [
                r"• 截获 Node.js SyntaxError",
                r"• 精确解析代码行号与语法错误位置",
                r"• 指导模型修正未闭合括号或未声明变量",
            ],
            width=3.9,
            height=2.3,
            stroke_color=ACCENT_BLUE,
        ).move_to([-4.1, 1.25, 0])

        c2 = make_card(
            "2. 运行时执行异常反馈",
            [
                r"• 捕获 Mineflayer API 异常堆栈",
                r"• 识别超时、实体丢失、寻路阻挡",
                r"• 动态调整动作执行参数与等待逻辑",
            ],
            width=3.9,
            height=2.3,
            stroke_color=ACCENT_PURPLE,
        ).move_to([0.1, 1.25, 0])

        c3 = make_card(
            "3. 环境物理差量反馈",
            [
                r"• 对比执行前后背包物品向量差量 $\Delta I_t$",
                r"• 验证是否真实采集目标资源（如原石 +3）",
                r"• 监控生命值损耗与环境状态变化",
            ],
            width=3.9,
            height=2.3,
            stroke_color=ACCENT_CORAL,
        ).move_to([4.2, 1.25, 0])

        c_bot = make_card(
            "独立自验证裁判 (Self-Verification Critic Agent)",
            [
                r"• 大模型普遍存在'口头宣称任务完成'的严重幻觉，若直接保存将严重毒化技能库",
                r"• 独立 Critic 实例审阅前后背包快照与物理空间证据：$\text{Task Success: YES / NO}$",
                r"• 唯有核验通过的代码才获准写入终身技能库，实现坚固的代码质量过滤屏障",
            ],
            width=12.2,
            height=2.2,
            stroke_color=ACCENT_GOLD,
        ).move_to([0, -1.15, 0])

        self.play(FadeIn(c1), FadeIn(c2), FadeIn(c3))
        self.wait(1.5)
        self.play(FadeIn(c_bot))
        self.wait_until_end()


# =============================================================================
# Scene 05: Skill Library & Hierarchical Composition
# =============================================================================
class S05SkillLibraryComposition(SyncedScene):
    seg_id = "s05_skill_library_composition"
    chapter_tag = "05 / 06"
    section_title = "向量索引技能库与层级组合 · 代码作为长期程序化记忆的有向无环图"
    category_label = "程序记忆 · 递归复合"
    style_color = ACCENT_GREEN

    def construct(self):
        top_fig = make_paper_frame("fig4_lifelong_generalization.png", max_width=11.6, max_height=2.25)
        top_fig.next_to([0, 2.88, 0], DOWN, buff=0.0)

        c1 = make_card(
            "代码作为动作表征的优势",
            [
                r"• 天然支持循环、空间运算、条件分支",
                r"• 克服低层连续力矩/电机控制维数灾难",
                r"• 单个函数执行可覆盖数秒至数分钟时域",
            ],
            width=5.8,
            height=2.45,
            stroke_color=ACCENT_BLUE,
        ).move_to([-3.2, -1.05, 0])

        c2 = make_card(
            "向量检索与有向无环图 (DAG)",
            [
                r"• Key: JSDoc 嵌入 $e_s \in \mathbb{R}^{1536}$，Value: JS 函数",
                r"• Top-K 余弦相似度召回最相关已有代码",
                r"• 高级技能直接嵌套调用底层已验证函数",
                r"• 技能库滚雪球式累积，实现终身程序性记忆",
            ],
            width=5.8,
            height=2.45,
            stroke_color=ACCENT_GREEN,
        ).move_to([3.2, -1.05, 0])

        self.play(FadeIn(top_fig))
        self.wait(1.5)
        self.play(FadeIn(c1), FadeIn(c2))
        self.wait_until_end()


# =============================================================================
# Scene 06: Benchmarks, Zero-Shot Transfer & Future Horizons
# =============================================================================
class S06BenchmarksAndFuture(SyncedScene):
    seg_id = "s06_benchmarks_and_future"
    chapter_tag = "06 / 06"
    section_title = "科技树解锁 15 倍加速、跨世界零样本泛化与具身演进展望"
    category_label = "硬核实测 · 具身未来"
    style_color = ACCENT_GOLD

    def construct(self):
        top_fig = make_paper_frame("fig3_exploration_curves.png", max_width=11.6, max_height=2.25)
        top_fig.next_to([0, 2.88, 0], DOWN, buff=0.0)

        c1 = make_card(
            "长程生存实测指标",
            [
                r"• 发现独特物品：63 种（ReAct 18 / AutoGPT 19，达 3.3x）",
                r"• 跨生物群系位移：2,297 米（达基线 2.3x）",
                r"• 科技树解锁：135 轮达成钻石全套（15.3x 提速）",
                r"• 消融：去掉环境反馈道具发现暴跌 64.9%",
            ],
            width=5.8,
            height=2.45,
            stroke_color=ACCENT_GOLD,
        ).move_to([-3.2, -1.05, 0])

        c2 = make_card(
            "零样本泛化与未来演进",
            [
                r"• 跨全新未知世界：冻结技能库直接解锁 85% 复杂任务",
                r"• 从符号感知到多模态 VLM（VoyagerVision / Odyssey）",
                r"• 为实体机器人与真实代码操作系统确立标准范式",
                r"• 大模型具身智能正稳步迈向持续进化的终身通用智能",
            ],
            width=5.8,
            height=2.45,
            stroke_color=ACCENT_GREEN,
        ).move_to([3.2, -1.05, 0])

        self.play(FadeIn(top_fig))
        self.wait(1.5)
        self.play(FadeIn(c1), FadeIn(c2))
        self.wait_until_end()
