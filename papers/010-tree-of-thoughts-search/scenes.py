#!/usr/bin/env python3
"""
Episode 010 — Tree of Thoughts: Deliberate Problem Solving with Large Language Models
(Yao, Yu, Zhao, Shafran, Griffiths, Cao & Narasimhan, NeurIPS 2023, arXiv:2305.10601).
6-Scene Public-Shareable Explainer Video with True LaTeX Subtitles/UI and Zero-Overlap Layouts.
"""

from manim import (
    Group,
    Line,
    Arrow,
    FadeIn,
    FadeOut,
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
# Scene 01: Intro — System 1 Autoregressive Dead Ends vs System 2 ToT (Figure 1)
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 06"
    section_title = "打破单向生成死胡同 · 从思维链到思维树"
    category_label = "核心直觉 · System 2"
    style_color = ACCENT_BLUE

    def construct(self):
        # ── Act 1 (Lines 0–5): Hero Title & System 1 vs System 2 Dichotomy ──
        top_rule = Line([-6.5, 3.45, 0], [6.5, 3.45, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge(
            "NeurIPS 2023 · Princeton & Google DeepMind · System 2 刻意搜索基石",
            color=ACCENT_GOLD,
            font_size=17,
            max_width=11.4,
        ).move_to([0, 2.86, 0])

        main_title = cn_text(
            "Tree of Thoughts: Deliberate Problem Solving",
            font_size=40,
            color=TEXT_PRIMARY,
            weight="BOLD",
            max_width=12.0,
        ).move_to([0, 2.02, 0])

        sub_meta = cn_text(
            "Shunyu Yao, Dian Yu, Jeffrey Zhao, Izhak Shafran, Thomas L. Griffiths, Yuan Cao & Karthik Narasimhan",
            font_size=15,
            color=ACCENT_BLUE,
            max_width=12.2,
        ).next_to(main_title, DOWN, buff=0.18)

        self.play_synced(FadeIn(top_rule), FadeIn(venue_badge, shift=DOWN * 0.14), run_time=0.65)
        self.play_synced(FadeIn(main_title, shift=UP * 0.10), FadeIn(sub_meta, shift=UP * 0.10), run_time=0.90)

        self.wait_until_line(1)
        ar_eq = self.math_img(
            r"p_\theta(x) = \prod_{i=1}^{n} p_\theta\bigl(x[i] \mid x[1\dots i-1]\bigr)",
            height=0.56,
            color=ACCENT_CORAL,
            max_width=10.5,
        ).move_to([0, 0.72, 0])
        self.play_synced(FadeIn(ar_eq, shift=UP * 0.10), run_time=0.80)

        self.wait_until_line(2)
        s1_card = make_card(5.95, 2.12, stroke_color=ACCENT_CORAL).move_to([-3.22, -1.08, 0])
        s1_head = cn_text(
            "System 1 · 单向自回归快思考（IO / CoT）",
            font_size=17,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=5.55,
        ).move_to(s1_card.get_top() + DOWN * 0.36)
        s1_body = cn_text(
            "• 逐词从左到右直觉联想，单条思维链内无法分叉\n"
            "• 缺乏全局前瞻（Lookahead）与回溯（Backtracking）\n"
            "• 一旦前几步走错，后续算力全部困死在死胡同里",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([-3.22, -1.32, 0])
        s1_grp = Group(s1_card, s1_head, s1_body)
        self.play_synced(FadeIn(s1_grp, shift=UP * 0.15), run_time=0.85)

        self.wait_until_line(4)
        s2_card = make_card(5.95, 2.12, stroke_color=ACCENT_GREEN).move_to([3.22, -1.08, 0])
        s2_head = cn_text(
            "System 2 · 思维树刻意规划（Tree of Thoughts）",
            font_size=17,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=5.55,
        ).move_to(s2_card.get_top() + DOWN * 0.36)
        s2_body = cn_text(
            "• 回归 Newell & Simon 经典启发式树搜索范式\n"
            "• 在高层次语义节点（Thoughts）展开多条候选路径\n"
            "• 由大模型语言化前瞻评估、剪枝死路并回溯重来",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([3.22, -1.32, 0])
        s2_grp = Group(s2_card, s2_head, s2_body)
        self.play_synced(FadeIn(s2_grp, shift=UP * 0.15), run_time=0.85)

        # ── Act 2 (Lines 6–9): Original Figure 1 Four-Paradigm Evolution ──
        self.wait_until_line(6)
        self.play_synced(
            FadeOut(top_rule),
            FadeOut(venue_badge),
            FadeOut(main_title),
            FadeOut(sub_meta),
            FadeOut(ar_eq),
            FadeOut(s1_grp),
            FadeOut(s2_grp),
            run_time=0.55,
        )

        self.add_header()
        fig1_frame = make_paper_frame(
            self.assets_dir / "fig1_tot_schematic.png",
            caption="原论文 Figure 1：从 IO、CoT、CoT-SC 到 Tree of Thoughts（ToT）的求解范式演进",
            max_width=10.8,
            max_height=2.22,
            border_color=ACCENT_BLUE,
        )
        fig1_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(fig1_frame, shift=DOWN * 0.12), run_time=0.80)

        paradigm_specs = [
            ("IO 提示", "一步直出最终答案\n无中间推理分解", TEXT_MUTED, 7),
            ("CoT 思维链", "单条链式逐步展开\n链内无分叉无回溯", ACCENT_ORANGE, 7),
            ("CoT-SC 自洽", "并行采样多条独立链\n仅靠末端多数表决", ACCENT_GOLD, 8),
            ("ToT 思维树", "任意节点分叉与自评\n前瞻剪枝 + 回溯重来", ACCENT_GREEN, 9),
        ]
        xs = [-4.72, -1.58, 1.58, 4.72]
        last_trig = -1
        batch_mobs = []
        for idx, (xpos, (title_s, desc_s, col, trig)) in enumerate(zip(xs, paradigm_specs)):
            card = make_card(2.94, 1.88, stroke_color=col).move_to([xpos, -1.24, 0])
            head = cn_text(title_s, font_size=17, color=col, weight="BOLD", max_width=2.66).move_to(
                card.get_top() + DOWN * 0.38
            )
            desc = cn_text(
                desc_s,
                font_size=14,
                color=TEXT_PRIMARY,
                max_width=2.66,
                align="center",
            ).move_to([xpos, -1.46, 0])
            item = Group(card, head, desc)
            if trig == last_trig:
                batch_mobs.append(item)
            else:
                if batch_mobs:
                    self.play_synced(*[FadeIn(m, shift=UP * 0.14) for m in batch_mobs], run_time=0.75)
                    batch_mobs = []
                self.wait_until_line(trig)
                batch_mobs.append(item)
                last_trig = trig
            if idx == len(paradigm_specs) - 1 and batch_mobs:
                self.play_synced(*[FadeIn(m, shift=UP * 0.14) for m in batch_mobs], run_time=0.75)

        self.finish_sync()


# =============================================================================
# Scene 02: The 4-Axis ToT Mathematical Framework
# =============================================================================
class S02FourPillarsFramework(SyncedScene):
    seg_id = "s02_four_pillars_framework"
    chapter_tag = "02 / 06"
    section_title = "思维树四轴数学框架 · 分解、生成、评估与搜索"
    category_label = "数学架构 · 四大支柱"
    style_color = ACCENT_PURPLE

    def construct(self):
        self.add_header()

        # Top State Definition Card: s = [x, z_{1...i}]
        state_card = make_card(12.30, 1.06, stroke_color=ACCENT_PURPLE).move_to([0, 2.30, 0])
        state_lbl = cn_text(
            "搜索树节点状态定义",
            font_size=18,
            color=ACCENT_PURPLE,
            weight="BOLD",
            max_width=3.0,
        ).move_to([-4.35, 2.30, 0])
        state_eq = self.math_img(
            r"s = \bigl[\,x,\; z_{1\dots i}\,\bigr] \qquad \text{(Input } x \text{ + Partial Thoughts } z_1,\dots,z_i\text{)}",
            height=0.44,
            color=TEXT_PRIMARY,
            max_width=8.6,
        ).move_to([1.35, 2.30, 0])

        self.play_synced(FadeIn(state_card, state_lbl, shift=DOWN * 0.10), run_time=0.75)
        self.wait_until_line(1)
        self.play_synced(FadeIn(state_eq, shift=LEFT * 0.10), run_time=0.80)

        # Pillar 1 (Top-Left): Thought Decomposition
        self.wait_until_line(2)
        c1 = make_card(6.00, 1.84, stroke_color=ACCENT_BLUE).move_to([-3.16, 0.58, 0])
        h1 = cn_text(
            "① 思维分解 · Thought Decomposition",
            font_size=17,
            color=ACCENT_BLUE,
            weight="BOLD",
            max_width=5.60,
        ).move_to(c1.get_top() + DOWN * 0.34)
        b1 = cn_text(
            "• 双向粒度原则：足够小→衍生多样候选；足够大→易于评估前景\n"
            "• 24 点：一行中间等式 ｜ 创意写作：一段大纲 ｜ 填字：一个单词",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.60,
        ).move_to([-3.16, 0.30, 0])
        self.play_synced(FadeIn(Group(c1, h1, b1), shift=UP * 0.14), run_time=0.85)

        # Pillar 2 (Top-Right): Thought Generator G(p_theta, s, k)
        self.wait_until_line(4)
        c2 = make_card(6.00, 1.84, stroke_color=ACCENT_GOLD).move_to([3.16, 0.58, 0])
        h2 = cn_text(
            r"② 思维生成器 · $G(p_\theta, s, k)$",
            font_size=17,
            color=ACCENT_GOLD,
            weight="BOLD",
            math_color=ACCENT_GOLD,
            max_width=5.60,
        ).move_to(c2.get_top() + DOWN * 0.34)
        b2_a = cn_text(
            r"• Sample（开放空间）：$z^{(j)} \sim p_\theta^{\mathrm{CoT}}(z_{i+1}\mid s)$，独立采样保多样",
            font_size=13,
            color=TEXT_PRIMARY,
            math_color=ACCENT_BLUE,
            max_width=5.60,
        ).move_to([3.16, 0.52, 0])
        b2_b = cn_text(
            r"• Propose（受限空间）：$[z^{(1)},\dots,z^{(k)}] \sim p_\theta^{\mathrm{propose}}(\cdot\mid s)$，去重枚举",
            font_size=13,
            color=TEXT_PRIMARY,
            math_color=ACCENT_GOLD,
            max_width=5.60,
        ).move_to([3.16, 0.00, 0])
        self.play_synced(FadeIn(Group(c2, h2), shift=UP * 0.12), run_time=0.70)
        self.wait_until_line(5)
        self.play_synced(FadeIn(b2_a, shift=LEFT * 0.10), run_time=0.65)
        self.wait_until_line(6)
        self.play_synced(FadeIn(b2_b, shift=LEFT * 0.10), run_time=0.65)

        # Pillar 3 (Bottom-Left): State Evaluator V(p_theta, S)
        self.wait_until_line(7)
        c3 = make_card(6.00, 1.84, stroke_color=ACCENT_GREEN).move_to([-3.16, -1.42, 0])
        h3 = cn_text(
            r"③ 状态评估器 · $V(p_\theta, S)$（语言化启发式）",
            font_size=17,
            color=ACCENT_GREEN,
            weight="BOLD",
            math_color=ACCENT_GREEN,
            max_width=5.60,
        ).move_to(c3.get_top() + DOWN * 0.34)
        b3_a = cn_text(
            r"• Value（独立打分）：$p_\theta^{\mathrm{value}}(v\mid s)$，输出 sure / maybe / impossible",
            font_size=13,
            color=TEXT_PRIMARY,
            math_color=ACCENT_GREEN,
            max_width=5.60,
        ).move_to([-3.16, -1.48, 0])
        b3_b = cn_text(
            r"• Vote（集体投票）：$V(s)=\mathbb{1}[s=s^*]$，跨候选两两对比择优",
            font_size=13,
            color=TEXT_PRIMARY,
            math_color=ACCENT_GOLD,
            max_width=5.60,
        ).move_to([-3.16, -2.00, 0])
        self.play_synced(FadeIn(Group(c3, h3), shift=UP * 0.12), run_time=0.70)
        self.wait_until_line(8)
        self.play_synced(FadeIn(b3_a, shift=LEFT * 0.10), run_time=0.65)
        self.wait_until_line(9)
        self.play_synced(FadeIn(b3_b, shift=LEFT * 0.10), run_time=0.65)

        # Pillar 4 (Bottom-Right): Search Algorithm (BFS vs DFS)
        self.wait_until_line(10)
        c4 = make_card(6.00, 1.84, stroke_color=ACCENT_CORAL).move_to([3.16, -1.42, 0])
        h4 = cn_text(
            "④ 搜索算法 · Algorithm 1 (BFS) & Algorithm 2 (DFS)",
            font_size=17,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=5.60,
        ).move_to(c4.get_top() + DOWN * 0.34)
        b4 = cn_text(
            r"• ToT-BFS（浅树 $T\le 3$）：每层保留估值最高的前 $b$ 个分支（束搜索）" + "\n"
            + r"• ToT-DFS（深树强约束）：估值 $\le v_{\mathrm{th}}$ 即剪枝整棵子树并回溯！",
            font_size=13,
            color=TEXT_PRIMARY,
            math_color=ACCENT_CORAL,
            max_width=5.60,
        ).move_to([3.16, -1.70, 0])
        self.play_synced(FadeIn(Group(c4, h4, b4), shift=UP * 0.14), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 03: Original Figure 2 & Table 2 + Figure 3 — Game of 24 BFS (4% -> 74%)
# =============================================================================
class S03GameOf24Bfs(SyncedScene):
    seg_id = "s03_game_of_24_bfs"
    chapter_tag = "03 / 06"
    section_title = "原文精读 · 24 点 BFS 束搜索如何从 4% 飙升至 74%"
    category_label = "原文图表 · BFS 束搜索"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # ── Part A (Lines 0–6): Figure 2 BFS Tree + Propose & Value Prompts ──
        fig2_frame = make_paper_frame(
            self.assets_dir / "fig2_game24_tree.png",
            caption="原论文 Figure 2：24 点（4 9 10 13）思维树——(a) Propose 提议候选；(b) Value 前瞻评估与剪枝",
            max_width=11.8,
            max_height=2.16,
            border_color=ACCENT_GOLD,
        )
        fig2_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(fig2_frame, shift=DOWN * 0.12), run_time=0.85)

        self.wait_until_line(3)
        left_card = make_card(5.95, 2.12, stroke_color=ACCENT_BLUE).move_to([-3.22, -1.20, 0])
        left_head = cn_text(
            "① Propose 提议：3 步消元展开候选",
            font_size=17,
            color=ACCENT_BLUE,
            weight="BOLD",
            max_width=5.55,
        ).move_to(left_card.get_top() + DOWN * 0.34)
        left_body = cn_text(
            "• 测试集：4nums.com 人类最难 100 题（编号 901–1000）\n"
            + r"• 节点状态 4 9 10 13 → 同上下文顺序枚举合法算式去重" + "\n"
            + r"• 生成 $4+9=13$（余 $10,13,13$）、$10-4=6$（余 $6,9,13$）",
            font_size=14,
            color=TEXT_PRIMARY,
            math_color=ACCENT_BLUE,
            max_width=5.55,
        ).move_to([-3.22, -1.42, 0])
        left_grp = Group(left_card, left_head, left_body)
        self.play_synced(FadeIn(left_grp, shift=UP * 0.14), run_time=0.80)

        self.wait_until_line(4)
        right_card = make_card(5.95, 2.12, stroke_color=ACCENT_GREEN).move_to([3.22, -1.20, 0])
        right_head = cn_text(
            r"② Value 评估剪枝 + BFS 束宽 $b=5$",
            font_size=17,
            color=ACCENT_GREEN,
            weight="BOLD",
            math_color=ACCENT_GREEN,
            max_width=5.55,
        ).move_to(right_card.get_top() + DOWN * 0.34)
        right_body = cn_text(
            "• 每候选采样 3 次评估 sure / maybe / impossible\n"
            + r"• 余数 $10,13,13$ 过大无法凑 24 → 判 impossible 即刻剪枝" + "\n"
            + r"• 保留最优 $b=5$ 分支：$10-4=6 \to 13-9=4 \to 4\times 6=24$",
            font_size=14,
            color=TEXT_PRIMARY,
            math_color=ACCENT_GREEN,
            max_width=5.55,
        ).move_to([3.22, -1.42, 0])
        right_grp = Group(right_card, right_head, right_body)
        self.play_synced(FadeIn(right_grp, shift=UP * 0.14), run_time=0.80)

        # ── Part B (Lines 7–10): Table 2 Results + Figure 3 Scaling & Error Analysis ──
        self.wait_until_line(7)
        self.play_synced(FadeOut(fig2_frame), FadeOut(left_grp), FadeOut(right_grp), run_time=0.55)

        t2_frame = make_paper_frame(
            self.assets_dir / "table2_fig3_game24.png",
            caption="原论文 Table 2 & Figure 3：24 点战绩对比、(a) 节点扩展效率曲线、(b) CoT 逐步骤失败率分布",
            max_width=11.8,
            max_height=2.22,
            border_color=ACCENT_GREEN,
        )
        t2_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(t2_frame, shift=DOWN * 0.12), run_time=0.80)

        metric_specs = [
            (
                r"$4.0\% \to 9.0\%$",
                "CoT 与 CoT-SC 惨败",
                r"IO 仅 $7.3\%$，百次投票 CoT-SC 仅 $9.0\%$" + "\n单向生成难以自我纠错",
                ACCENT_CORAL,
                8,
            ),
            (
                r"$45\% \to 74\%$",
                r"ToT BFS ($b=1 \to b=5$)",
                r"仅 $b=1$ 即达 $45\%$，$b=5$ 飙升至 $74\%$" + "\n" + r"碾压百次采样神谕 CoT ($49\%$)",
                ACCENT_GREEN,
                9,
            ),
            (
                r"$\sim 60\%$ 败在第一步",
                "Figure 3(b) 误差真相",
                r"CoT 约 $60\%$ 样本在前三个词就已走死" + "\n印证前瞻评估与剪枝的决定性价值",
                ACCENT_GOLD,
                10,
            ),
        ]
        xs = [-4.22, 0.0, 4.22]
        for xpos, (big_s, sub_h, body_s, col, trig) in zip(xs, metric_specs):
            self.wait_until_line(trig)
            mc = make_card(3.92, 1.98, stroke_color=col).move_to([xpos, -1.24, 0])
            mbig = cn_text(big_s, font_size=22, color=col, weight="BOLD", math_color=col, max_width=3.56).move_to(
                mc.get_top() + DOWN * 0.38
            )
            msub = cn_text(sub_h, font_size=15, color=TEXT_PRIMARY, weight="BOLD", math_color=col, max_width=3.56).move_to(
                [xpos, -1.10, 0]
            )
            mbody = cn_text(
                body_s,
                font_size=13,
                color=TEXT_SECONDARY,
                math_color=col,
                max_width=3.56,
                align="center",
            ).move_to([xpos, -1.72, 0])
            self.play_synced(FadeIn(Group(mc, mbig, msub, mbody), shift=UP * 0.14), run_time=0.75)

        self.finish_sync()


# =============================================================================
# Scene 04: Creative Writing — Sample & Collective Vote Evaluation (Figure 5)
# =============================================================================
class S04CreativeWritingVote(SyncedScene):
    seg_id = "s04_creative_writing_vote"
    chapter_tag = "04 / 06"
    section_title = "原文精读 · 创意写作中的集体投票与全局构思"
    category_label = "原文图表 · Vote 投票"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        # ── Act 1 (Lines 0–6): Open-Ended Task & 2-Step Sample-then-Vote Diagram ──
        task_card = make_card(12.30, 1.06, stroke_color=ACCENT_BLUE).move_to([0, 2.30, 0])
        task_txt = cn_text(
            "开放式创意写作（100 题）：给定 4 句毫无关联的随机句 → 生成 4 段连贯短文，每段末句恰好对应这 4 句话！\n"
            "难点：文章连贯性没有唯一标准答案，难以直接打绝对分，但多个方案横向对比投票却清晰直观。",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=11.80,
            align="center",
        ).move_to(task_card)
        task_grp = Group(task_card, task_txt)
        self.play_synced(FadeIn(task_grp, shift=DOWN * 0.10), run_time=0.80)

        # Left Panel: Depth 1 Sample k=5 Plans + Vote 5 times
        self.wait_until_line(4)
        l_panel = make_card(5.45, 3.66, stroke_color=ACCENT_GOLD).move_to([-3.42, -0.46, 0])
        l_head = cn_text(
            r"深度 1 · 独立采样 $k=5$ 份大纲 + 投票 5 次",
            font_size=16,
            color=ACCENT_GOLD,
            weight="BOLD",
            math_color=ACCENT_GOLD,
            max_width=5.10,
        ).move_to(l_panel.get_top() + DOWN * 0.34)

        p1_box = make_card(4.95, 0.80, stroke_color=ACCENT_CORAL, corner_radius=0.10).move_to([-3.42, 0.30, 0])
        p1_txt = cn_text(
            r"Plan 1：生硬拼凑 4 个独立场景  →  $0/5$ 票（淘汰）",
            font_size=13,
            color=ACCENT_CORAL,
            math_color=ACCENT_CORAL,
            max_width=4.65,
        ).move_to(p1_box)

        p2_box = make_card(4.95, 0.92, stroke_color=ACCENT_GREEN, corner_radius=0.10).move_to([-3.42, -0.72, 0])
        p2_txt = cn_text(
            r"Plan 2：以“另类成长指南”隐喻统领全篇" + "\n"
            + r"自然串起 4 句随机结尾  →  $3/5$ 票（胜出！）",
            font_size=13,
            color=ACCENT_GREEN,
            math_color=ACCENT_GREEN,
            max_width=4.65,
            align="center",
        ).move_to(p2_box)

        p3_box = make_card(4.95, 0.64, stroke_color=PANEL_BORDER, corner_radius=0.10).move_to([-3.42, -1.68, 0])
        p3_txt = cn_text(
            r"Plan 3–5：其余候选构思大纲  →  合计 $2/5$ 票",
            font_size=13,
            color=TEXT_MUTED,
            math_color=TEXT_MUTED,
            max_width=4.65,
        ).move_to(p3_box)

        l_head_grp = Group(l_panel, l_head)
        p1_grp = Group(p1_box, p1_txt)
        p2_grp = Group(p2_box, p2_txt)
        p3_grp = Group(p3_box, p3_txt)
        self.play_synced(FadeIn(l_head_grp, shift=UP * 0.12), run_time=0.70)
        self.wait_until_line(5)
        self.play_synced(
            FadeIn(p1_grp, shift=RIGHT * 0.12),
            FadeIn(p2_grp, shift=RIGHT * 0.12),
            FadeIn(p3_grp, shift=RIGHT * 0.12),
            run_time=0.85,
        )

        # Connector Arrow + Right Panel: Depth 2 Passage Generation & Vote Formulation
        self.wait_until_line(6)
        conn_arr = Arrow([-0.62, -0.46, 0], [0.22, -0.46, 0], stroke_width=3.2, color=ACCENT_GREEN, buff=0.04)
        conn_lbl = cn_text(
            "保留最优\nPlan 2",
            font_size=13,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=0.90,
            align="center",
        ).next_to(conn_arr, UP, buff=0.10)

        r_panel = make_card(5.85, 3.66, stroke_color=ACCENT_GREEN).move_to([3.22, -0.46, 0])
        r_head = cn_text(
            r"深度 2 · 采样 $k=5$ 篇正文再集体投票",
            font_size=16,
            color=ACCENT_GREEN,
            weight="BOLD",
            math_color=ACCENT_GREEN,
            max_width=5.45,
        ).move_to(r_panel.get_top() + DOWN * 0.34)
        vote_eq = self.math_img(
            r"V(p_\theta, S)(s) = \mathbb{1}\bigl[s = s^*\bigr], \quad s^* \sim p_\theta^{\mathrm{vote}}(s^* \mid S)",
            height=0.45,
            color=ACCENT_GOLD,
            max_width=5.40,
        ).move_to([3.22, 0.24, 0])
        r_body = cn_text(
            r"• 树深 2 层、每层束宽 $b=1$：先选最优大纲，再选最优成文" + "\n"
            "• 实质是步骤级自洽性（Step-wise Self-Consistency）\n"
            "• 把开放任务的连贯性评估转化为多选比较，无需外部裁判！",
            font_size=14,
            color=TEXT_PRIMARY,
            math_color=ACCENT_GREEN,
            max_width=5.45,
        ).move_to([3.22, -1.16, 0])
        r_grp = Group(conn_arr, conn_lbl, r_panel, r_head, vote_eq, r_body)
        self.play_synced(FadeIn(r_grp, shift=LEFT * 0.14), run_time=0.85)

        # ── Act 2 (Lines 7–9): Original Figure 5 GPT-4 & Human Coherency Results ──
        self.wait_until_line(7)
        self.play_synced(
            FadeOut(task_grp),
            FadeOut(l_head_grp),
            FadeOut(p1_grp),
            FadeOut(p2_grp),
            FadeOut(p3_grp),
            FadeOut(r_grp),
            run_time=0.55,
        )

        fig5_frame = make_paper_frame(
            self.assets_dir / "fig5_creative_results.png",
            caption="原论文 Figure 5：(a) GPT-4 连贯性均分对比箱线图；(b) 100 组双盲人类连贯性偏好对比",
            max_width=10.6,
            max_height=2.22,
            border_color=ACCENT_GREEN,
        )
        fig5_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(fig5_frame, shift=DOWN * 0.12), run_time=0.80)

        gpt_card = make_card(5.95, 2.02, stroke_color=ACCENT_BLUE).move_to([-3.22, -1.24, 0])
        gpt_head = cn_text(
            "左图 · GPT-4 连贯性均分（1–10 分）",
            font_size=17,
            color=ACCENT_BLUE,
            weight="BOLD",
            max_width=5.55,
        ).move_to(gpt_card.get_top() + DOWN * 0.34)
        gpt_body = cn_text(
            r"• IO：$6.19$  →  CoT：$6.93$  →  ToT：$7.56$" + "\n"
            + r"• 叠加迭代润色 ToT + refine 进一步攀升至 $7.91$！",
            font_size=15,
            color=TEXT_PRIMARY,
            math_color=ACCENT_GOLD,
            max_width=5.55,
        ).move_to([-3.22, -1.46, 0])
        self.play_synced(FadeIn(Group(gpt_card, gpt_head, gpt_body), shift=UP * 0.14), run_time=0.80)

        self.wait_until_line(9)
        hum_card = make_card(5.95, 2.02, stroke_color=ACCENT_GREEN).move_to([3.22, -1.24, 0])
        hum_head = cn_text(
            "右图 · 100 组双盲人类连贯性偏好",
            font_size=17,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=5.55,
        ).move_to(hum_card.get_top() + DOWN * 0.34)
        hum_body = cn_text(
            r"• 人类偏好 ToT 胜出：41 组  vs  CoT 胜出：21 组（38 组相近）" + "\n"
            "• 集体 Vote 评估在开放创作领域同样显著超越线性思维链！",
            font_size=15,
            color=TEXT_PRIMARY,
            math_color=ACCENT_GREEN,
            max_width=5.55,
        ).move_to([3.22, -1.46, 0])
        self.play_synced(FadeIn(Group(hum_card, hum_head, hum_body), shift=UP * 0.14), run_time=0.80)

        self.finish_sync()


# =============================================================================
# Scene 05: Original Figure 6 & Table 3 — 5x5 Mini Crosswords DFS + Backtracking
# =============================================================================
class S05MiniCrosswordsDfs(SyncedScene):
    seg_id = "s05_mini_crosswords_dfs"
    chapter_tag = "05 / 06"
    section_title = "原文精读 · 5×5 迷你填字中的 DFS 剪枝与回溯"
    category_label = "原文图表 · DFS 回溯"
    style_color = ACCENT_CORAL

    def construct(self):
        self.add_header()

        # ── Act 1 (Lines 0–7): Original Figure 6 DFS Priority Queue, Pruning & Backtracking ──
        fig6_frame = make_paper_frame(
            self.assets_dir / "fig6_crosswords_dfs.png",
            caption="原论文 Figure 6：5×5 迷你填字——(a) 置信度聚合 DFS 优先队列；(b) 逐线索约束剪枝与回溯",
            max_width=11.4,
            max_height=2.20,
            border_color=ACCENT_CORAL,
        )
        fig6_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(fig6_frame, shift=DOWN * 0.12), run_time=0.85)

        dfs_steps = [
            (
                "① 聚合 DFS 优先队列",
                r"5 横 5 纵强耦合、深度 $5\sim 10$ 步" + "\n5 次 Propose 聚合置信度排序\nh4.salon → h3.grand → v3.string",
                ACCENT_BLUE,
                4,
            ),
            (
                "② 逐线索字母约束剪枝",
                "已填单词转译为剩余字母通配符\n若任一线索（如 v1: tm_s_）被判\nimpossible → 立即剪枝整棵子树",
                ACCENT_GOLD,
                5,
            ),
            (
                "③ 果断回溯切换分支",
                "放弃引发死锁的 h4.salon\n回溯至父节点 h1.tasks\n改探优先队列次优候选 h3.grand",
                ACCENT_GREEN,
                7,
            ),
        ]
        xs = [-4.22, 0.0, 4.22]
        step_grps = []
        for xpos, (head_s, body_s, col, trig) in zip(xs, dfs_steps):
            self.wait_until_line(trig)
            sc = make_card(3.92, 2.02, stroke_color=col).move_to([xpos, -1.24, 0])
            sh = cn_text(head_s, font_size=16, color=col, weight="BOLD", max_width=3.60).move_to(
                sc.get_top() + DOWN * 0.34
            )
            sb = cn_text(
                body_s,
                font_size=13,
                color=TEXT_PRIMARY,
                math_color=col,
                max_width=3.60,
                align="center",
            ).move_to([xpos, -1.46, 0])
            grp = Group(sc, sh, sb)
            step_grps.append(grp)
            self.play_synced(FadeIn(grp, shift=UP * 0.14), run_time=0.75)

        # ── Act 2 (Lines 8–10): Original Table 3 Results & Ablations ──
        self.wait_until_line(8)
        self.play_synced(FadeOut(fig6_frame), *[FadeOut(g) for g in step_grps], run_time=0.55)

        t3_frame = make_paper_frame(
            self.assets_dir / "table3_crosswords_results.png",
            caption="原论文 Table 3：5×5 迷你填字（20 盘测试）字母 / 单词 / 整盘成功率与关键消融结果",
            max_width=8.6,
            max_height=2.22,
            border_color=ACCENT_GREEN,
        )
        t3_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(t3_frame, shift=DOWN * 0.12), run_time=0.80)

        ablation_specs = [
            (
                "IO & CoT 几乎归零",
                r"IO：单词 $14\%$ ｜ 整盘 $0\%$" + "\n"
                + r"CoT：单词 $15.6\%$ ｜ 整盘 $1\%$" + "\n单向填词锁死交叉字母约束",
                ACCENT_CORAL,
                8,
            ),
            (
                "ToT-DFS 跨越式突破",
                r"字母 $78\%$ ｜ 单词 $60\%$ ｜ 整盘 $20\%$" + "\n"
                + r"取树最优状态 (+best state)" + "\n"
                + r"单词 $67.5\%$ ｜ 整盘高达 $35\%$！",
                ACCENT_GREEN,
                9,
            ),
            (
                "消融铁证：剪枝 + 回溯",
                r"去掉剪枝 (-prune)：整盘跌至 $5\%$" + "\n"
                + r"去掉回溯 (-backtrack)：" + "\n"
                + r"单词从 $60\%$ 暴跌至 $20\%$！",
                ACCENT_GOLD,
                10,
            ),
        ]
        for idx, (xpos, (ah, ab, col, trig)) in enumerate(zip(xs, ablation_specs)):
            if idx > 0:
                self.wait_until_line(trig)
            ac = make_card(3.92, 2.00, stroke_color=col).move_to([xpos, -1.24, 0])
            ah_m = cn_text(ah, font_size=16, color=col, weight="BOLD", max_width=3.60).move_to(
                ac.get_top() + DOWN * 0.34
            )
            ab_m = cn_text(
                ab,
                font_size=13,
                color=TEXT_PRIMARY,
                math_color=col,
                max_width=3.60,
                align="center",
            ).move_to([xpos, -1.46, 0])
            self.play_synced(FadeIn(Group(ac, ah_m, ab_m), shift=UP * 0.14), run_time=0.75)

        self.finish_sync()


# =============================================================================
# Scene 06: Critique & Bridge to MCTS, PRMs, and Internalized RL Backtracking
# =============================================================================
class S06CritiqueAndTestTimeSearch(SyncedScene):
    seg_id = "s06_critique_and_test_time_search"
    chapter_tag = "06 / 06"
    section_title = "批判审视与时代演进 · 从外挂思维树到内化慢思考"
    category_label = "批判演进 · Test-Time Compute"
    style_color = ACCENT_GREEN

    def construct(self):
        self.add_header()

        # ── Top Half: Two Core Bottlenecks (Lines 1–4) ──
        self.wait_until_line(1)
        b1_card = make_card(5.95, 2.18, stroke_color=ACCENT_CORAL).move_to([-3.22, 1.66, 0])
        b1_head = cn_text(
            "瓶颈一 · 高昂的词元与算力开销（Table 7 & 8）",
            font_size=16,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=5.55,
        ).move_to(b1_card.get_top() + DOWN * 0.34)
        b1_body = cn_text(
            r"• 树搜索消耗词元常为单条 CoT 的 $5\times \sim 100\times$" + "\n"
            + r"• 24 点每题消耗 $5.5\mathrm{k}$ 生成词元（约 0.74 美元）" + "\n"
            + r"• 在常规强项任务上边际收益小（GSM8K $86\%\to 90\%$）",
            font_size=14,
            color=TEXT_PRIMARY,
            math_color=ACCENT_CORAL,
            max_width=5.55,
        ).move_to([-3.22, 1.42, 0])
        self.play_synced(FadeIn(Group(b1_card, b1_head, b1_body), shift=DOWN * 0.12), run_time=0.80)

        self.wait_until_line(3)
        b2_card = make_card(5.95, 2.18, stroke_color=ACCENT_ORANGE).move_to([3.22, 1.66, 0])
        b2_head = cn_text(
            "瓶颈二 · 自我评估幻觉（Generator = Verifier）",
            font_size=16,
            color=ACCENT_ORANGE,
            weight="BOLD",
            max_width=5.55,
        ).move_to(b2_card.get_top() + DOWN * 0.34)
        b2_body = cn_text(
            "• 通用模型兼任验证器易产生误判与错杀（False Pruning）\n"
            "• 填字中将罕见古词 agend 误判为拼写错误，剪掉正确解\n"
            + r"• 解耦潜力：GPT-4 生成 + GPT-3.5 评估仍可达 $64\%$",
            font_size=14,
            color=TEXT_PRIMARY,
            math_color=ACCENT_ORANGE,
            max_width=5.55,
        ).move_to([3.22, 1.42, 0])
        self.play_synced(FadeIn(Group(b2_card, b2_head, b2_body), shift=DOWN * 0.12), run_time=0.80)

        # ── Bottom Half: Three Modern Evolution Routes (Lines 5–10) ──
        self.wait_until_line(5)
        evo_badge = make_badge(
            "测试时算力扩展（Test-Time Compute）三条现代演进主线",
            color=ACCENT_GOLD,
            font_size=16,
            max_width=9.6,
        ).move_to([0, 0.06, 0])
        self.play_synced(FadeIn(evo_badge, shift=UP * 0.10), run_time=0.70)

        evo_specs = [
            (
                "01",
                "更强树搜索 · MCTS",
                "引入蒙特卡洛树搜索与 UCB\n在探索与利用间动态分配预算\n（RAP、AlphaProof、rStar）",
                ACCENT_BLUE,
                6,
            ),
            (
                "02",
                "专用过程验证 · PRM",
                "训练步级过程奖励模型（PRM）\n替代脆弱的零样本自评提示\n打破生成器自评幻觉天花板",
                ACCENT_PURPLE,
                7,
            ),
            (
                "03",
                "搜索内化 · RL 长思维链",
                "大规模强化学习（o1 / R1）\n在单条长思维链中自发回溯\n外挂思维树 → 内生 System 2！",
                ACCENT_GREEN,
                8,
            ),
        ]
        xs = [-4.22, 0.0, 4.22]
        for xpos, (num_s, title_s, body_s, col, trig) in zip(xs, evo_specs):
            self.wait_until_line(trig)
            ec = make_card(3.92, 2.02, stroke_color=col).move_to([xpos, -1.32, 0])
            en = mono_text(num_s, font_size=21, color=col, max_width=0.60).move_to(
                ec.get_top() + DOWN * 0.34 + LEFT * 1.50
            )
            et = cn_text(title_s, font_size=16, color=col, weight="BOLD", max_width=2.95).move_to(
                ec.get_top() + DOWN * 0.34 + RIGHT * 0.28
            )
            eb = cn_text(
                body_s,
                font_size=13,
                color=TEXT_PRIMARY,
                max_width=3.58,
                align="center",
            ).move_to([xpos, -1.56, 0])
            self.play_synced(FadeIn(Group(ec, en, et, eb), shift=UP * 0.14), run_time=0.80)

        self.finish_sync()
