#!/usr/bin/env python3
"""
Episode 012 — Direct Preference Optimization (DPO): Your Language Model is Secretly a Reward Model
(Rafailov, Sharma, Mitchell, Ermon, Manning & Finn, NeurIPS 2023).
6-Scene Public-Shareable Explainer Video with True LaTeX Formulas and Zero-Overlap Layouts.
"""

from manim import (
    Group,
    VGroup,
    Text,
    Line,
    Arrow,
    FadeIn,
    FadeOut,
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
    TEXT_MUTED,
    cn_text,
    mono_text,
    make_badge,
    make_card,
    make_paper_frame,
)


# =============================================================================
# Scene 01: Intro — Why RLHF-PPO is Fragile (4 Models in GPU) & Enter DPO
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 06"
    section_title = "打破 RLHF 脆弱魔咒 · 从四模型 PPO 到极简 DPO"
    category_label = "核心动机 · 范式演进"
    style_color = ACCENT_BLUE

    def construct(self):
        # Phase 1: Hero Title Card (Lines 0-2)
        top_rule = Line([-6.4, 3.45, 0], [6.4, 3.45, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge(
            "NeurIPS 2023 · 直接偏好优化与大模型对齐基石",
            color=ACCENT_GOLD,
            font_size=18,
            max_width=11.0,
        ).move_to([0, 2.75, 0])

        main_title = Text(
            "Direct Preference Optimization (DPO)",
            font="Noto Sans CJK SC",
            font_size=44,
            weight="BOLD",
            color=TEXT_PRIMARY,
        ).move_to([0, 1.80, 0])

        sub_title = cn_text(
            "Your Language Model is Secretly a Reward Model",
            font_size=22,
            color=ACCENT_GOLD,
            weight="BOLD",
            max_width=11.8,
        ).next_to(main_title, DOWN, buff=0.22)

        authors = cn_text(
            "Rafael Rafailov, Archit Sharma, Eric Mitchell, Stefano Ermon, Christopher D. Manning & Chelsea Finn  ·  Stanford",
            font_size=16,
            color=ACCENT_BLUE,
            max_width=12.0,
        ).next_to(sub_title, DOWN, buff=0.24)

        teaser_card = make_card(11.6, 1.48, stroke_color=ACCENT_BLUE).move_to([0, -0.82, 0])
        teaser_txt = cn_text(
            "核心问题：经典 RLHF-PPO 流程繁琐、四模型显存爆炸且极度脆弱，\n"
            + "能否彻底抛弃显式奖励模型与在线强化学习，直接用简单分类损失对齐人类偏好？",
            font_size=17,
            color=TEXT_PRIMARY,
            max_width=11.0,
            align="center",
        ).move_to(teaser_card)

        self.play_synced(FadeIn(top_rule), FadeIn(venue_badge, shift=DOWN * 0.12), run_time=0.6)
        self.play_synced(FadeIn(main_title, shift=UP * 0.12), FadeIn(sub_title), FadeIn(authors), run_time=0.9)
        self.wait_until_line(1)
        self.play_synced(FadeIn(teaser_card, teaser_txt, shift=UP * 0.14), run_time=0.8)

        hero_grp = Group(top_rule, venue_badge, main_title, sub_title, authors, teaser_card, teaser_txt)

        # Phase 2: Classic RLHF-PPO — 4 Full LLMs in GPU Memory (Lines 3-7)
        self.wait_until_line(3)
        self.play_synced(FadeOut(hero_grp), run_time=0.55)
        self.add_header()

        ppo_title = cn_text(
            "经典 RLHF-PPO 训练循环：显存同时塞入 4 个完整大模型！",
            font_size=20,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=12.0,
        ).move_to([0, 2.48, 0])
        self.play_synced(FadeIn(ppo_title, shift=DOWN * 0.10), run_time=0.6)

        model_specs = [
            ("Actor", r"$\pi_\theta$", "可训练策略模型", "持续更新参数与梯度\n在线采样整条回复", ACCENT_BLUE),
            ("Reference", r"$\pi_{\mathrm{ref}}$", "冻结参考模型", "计算 KL 散度惩罚\n限制策略过度漂移", TEXT_SECONDARY),
            ("Reward", r"$r_\phi$", "冻结奖励模型", "基于偏好数据预训练\n给采样回复打分", ACCENT_GOLD),
            ("Critic", r"$V_\psi$", "可训练价值网络", "估计状态基线降方差\n显存与策略同级", ACCENT_CORAL),
        ]
        xs = [-4.68, -1.56, 1.56, 4.68]
        ppo_cards = Group()
        for xpos, (role, sym, name_cn, desc, col) in zip(xs, model_specs):
            c = make_card(2.88, 2.42, stroke_color=col).move_to([xpos, 0.78, 0])
            r_tag = mono_text(role, font_size=15, color=col, max_width=2.5).move_to(c.get_top() + DOWN * 0.30)
            s_m = cn_text(sym, font_size=26, color=col, weight="BOLD", max_width=2.4).move_to([xpos, 1.15, 0])
            n_m = cn_text(name_cn, font_size=16, color=TEXT_PRIMARY, weight="BOLD", max_width=2.55).move_to([xpos, 0.48, 0])
            d_m = cn_text(desc, font_size=13, color=TEXT_SECONDARY, max_width=2.55, align="center").move_to([xpos, -0.06, 0])
            ppo_cards.add(Group(c, r_tag, s_m, n_m, d_m))

        self.wait_until_line(4)
        self.play_synced(FadeIn(ppo_cards, shift=UP * 0.14), run_time=0.9)

        self.wait_until_line(6)
        warn_card = make_card(12.25, 1.38, stroke_color=ACCENT_CORAL).move_to([0, -1.52, 0])
        warn_txt = cn_text(
            "工程与优化噩梦：每步需自回归在线采样 + Actor-Critic 梯度高方差 + 极度敏感超参\n"
            + "一旦 KL 约束稍弱，策略即刻钻奖励模型漏洞（Reward Hacking），引发灾难性语言崩溃！",
            font_size=15,
            color=TEXT_PRIMARY,
            max_width=11.7,
            align="center",
        ).move_to(warn_card)
        self.play_synced(FadeIn(warn_card, warn_txt, shift=UP * 0.12), run_time=0.8)

        ppo_phase = Group(ppo_title, ppo_cards, warn_card, warn_txt)

        # Phase 3: Enter DPO — Original Paper Figure 1 (Lines 8-11)
        self.wait_until_line(8)
        self.play_synced(FadeOut(ppo_phase), run_time=0.55)

        fig1_frame = make_paper_frame(
            self.assets_dir / "fig1_rlhf_vs_dpo.png",
            caption="原论文 Figure 1：(左) 传统 RLHF 先训奖励模型再跑强化学习；(右) DPO 一步极大似然直接对齐",
            max_width=11.6,
            max_height=2.20,
            border_color=ACCENT_GREEN,
        )
        fig1_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(fig1_frame, shift=DOWN * 0.12), run_time=0.85)

        self.wait_until_line(10)
        dpo_card = make_card(12.25, 1.98, stroke_color=ACCENT_GREEN).move_to([0, -1.26, 0])
        dpo_head = cn_text(
            "DPO 范式革命：无显式奖励模型 · 无在线 RL 采样 · 仅 2 模型纯监督训练",
            font_size=18,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=11.7,
        ).move_to(dpo_card.get_top() + DOWN * 0.36)
        dpo_body = cn_text(
            r"• 通过闭式变量替换，将 KL 约束 RLHF 目标精确转化为简单的二元交叉熵分类损失" + "\n"
            + r"• 仅需策略 $\pi_\theta$ 与冻结 $\pi_{\mathrm{ref}}$，省去奖励模型 $r_\phi$ 与价值网络 $V_\psi$，稳定高效！" + "\n"
            + r"• 接下来一步步从第一性原理推导配分函数消去魔法、梯度机制与现代演进！",
            font_size=15,
            color=TEXT_PRIMARY,
            max_width=11.6,
        ).move_to([0, -1.48, 0])
        self.play_synced(FadeIn(dpo_card, dpo_head, dpo_body, shift=UP * 0.14), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 02: First-Principles Derivation — Gibbs Closed-Form & Reward Inversion
# =============================================================================
class S02ClosedFormDerivation(SyncedScene):
    seg_id = "s02_closed_form_derivation"
    chapter_tag = "02 / 06"
    section_title = "第一性原理推导 · KL 约束闭式最优策略与奖励反解"
    category_label = "核心推导 · 闭式映射"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        # Step 1: KL-Constrained RLHF Objective (Eq. 3)
        s1_card = make_card(12.35, 1.50, stroke_color=ACCENT_BLUE).move_to([0, 2.06, 0])
        s1_tag = make_badge("Step 1 · RLHF 原始目标 (Eq. 3)", color=ACCENT_BLUE, font_size=14, max_width=4.0)
        s1_tag.move_to(s1_card.get_top() + DOWN * 0.28 + LEFT * 4.35)
        s1_eq = self.math_img(
            r"\max_{\pi}\;\mathbb{E}_{x\sim\mathcal{D},\,y\sim\pi(y\mid x)}\!\left[r(x,y)\right] - \beta\, D_{\mathrm{KL}}\!\left(\pi(y\mid x)\,\|\,\pi_{\mathrm{ref}}(y\mid x)\right)",
            height=0.46,
            color=TEXT_PRIMARY,
            max_width=11.4,
        ).move_to([0, 1.98, 0])
        s1_note = cn_text(
            r"$\beta$ 越大越保守贴近 $\pi_{\mathrm{ref}}$；$\beta$ 越小越激进追逐高奖励 $r(x,y)$",
            font_size=14,
            color=ACCENT_GOLD,
            max_width=11.6,
        ).move_to([0, 1.48, 0])

        self.wait_until_line(1)
        self.play_synced(FadeIn(s1_card, s1_tag, s1_eq), run_time=0.85)
        self.wait_until_line(3)
        self.play_synced(FadeIn(s1_note), run_time=0.65)

        # Step 2: Rewriting to KL(pi || pi*) & Gibbs Closed-Form Solution (Eq. 4)
        s2_card = make_card(12.35, 1.92, stroke_color=ACCENT_GOLD).move_to([0, 0.18, 0])
        s2_tag = make_badge("Step 2 · Gibbs 闭式最优解 (Eq. 4)", color=ACCENT_GOLD, font_size=13, max_width=4.2)
        s2_tag.move_to(s2_card.get_top() + DOWN * 0.24 + LEFT * 4.30)

        kl_rewrite = self.math_img(
            r"\min_{\pi}\;\mathbb{E}_{x\sim\mathcal{D}}\!\left[D_{\mathrm{KL}}\!\left(\pi(y\mid x)\,\|\,\pi^*(y\mid x)\right) - \log Z(x)\right],\quad Z(x)=\sum_{y}\pi_{\mathrm{ref}}(y\mid x)\exp\!\left(\tfrac{1}{\beta}r(x,y)\right)",
            height=0.45,
            color=TEXT_SECONDARY,
            max_width=11.7,
        ).move_to([0, 0.34, 0])

        gibbs_eq = self.math_img(
            r"\Longrightarrow\quad \pi^*(y\mid x) = \frac{1}{Z(x)}\,\pi_{\mathrm{ref}}(y\mid x)\exp\!\left(\frac{1}{\beta}\,r(x,y)\right)",
            height=0.56,
            color=ACCENT_GREEN,
            max_width=10.6,
        ).move_to([0, -0.36, 0])

        self.wait_until_line(4)
        self.play_synced(FadeIn(s2_card, s2_tag, kl_rewrite), run_time=0.85)
        self.wait_until_line(7)
        self.play_synced(FadeIn(gibbs_eq, shift=UP * 0.10), run_time=0.85)

        # Step 3: Intractable Z(x) Obstacle (Left) -> Genius Algebraic Inversion (Right)
        obs_card = make_card(5.48, 1.50, stroke_color=ACCENT_CORAL).move_to([-3.44, -1.62, 0])
        obs_head = cn_text(
            "拦路虎：配分函数 Z(x) 不可计算",
            font_size=16,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=5.1,
        ).move_to(obs_card.get_top() + DOWN * 0.30)
        obs_body = cn_text(
            r"需对词表空间所有可能序列 $y$ 求和：" + "\n"
            + r"$Z(x)=\sum_{y}\pi_{\mathrm{ref}}(y\mid x)e^{r/\beta}$ 指数级爆炸！",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.1,
            align="center",
        ).move_to([-3.44, -1.80, 0])

        inv_arrow = Arrow([-0.64, -1.62, 0], [-0.14, -1.62, 0], color=ACCENT_GOLD, stroke_width=3.2, buff=0.0)

        inv_card = make_card(6.32, 1.50, stroke_color=ACCENT_PURPLE).move_to([3.02, -1.62, 0])
        inv_head = cn_text(
            "神来之笔：两边取对数，反解奖励函数 (Eq. 5)",
            font_size=16,
            color=ACCENT_PURPLE,
            weight="BOLD",
            max_width=5.9,
        ).move_to(inv_card.get_top() + DOWN * 0.30)
        inv_eq = self.math_img(
            r"r(x,y) = \beta \log \frac{\pi^*(y\mid x)}{\pi_{\mathrm{ref}}(y\mid x)} + \beta \log Z(x)",
            height=0.56,
            color=ACCENT_GOLD,
            max_width=5.9,
        ).move_to([3.02, -1.80, 0])

        self.wait_until_line(9)
        self.play_synced(FadeIn(obs_card, obs_head, obs_body, shift=UP * 0.12), run_time=0.85)
        self.wait_until_line(11)
        self.play_synced(GrowArrow(inv_arrow), FadeIn(inv_card, inv_head), run_time=0.75)
        self.wait_until_line(12)
        self.play_synced(FadeIn(inv_eq, shift=UP * 0.08), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 03: Bradley-Terry Substitution — Z(x) Cancellation & DPO Loss
# =============================================================================
class S03PartitionCancellationAndLoss(SyncedScene):
    seg_id = "s03_partition_cancellation_and_loss"
    chapter_tag = "03 / 06"
    section_title = "配分函数奇迹消去 · Bradley-Terry 导出 DPO 损失"
    category_label = "数学奇迹 · 消去 Z(x)"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Top Card: Bradley-Terry Pairwise Preference Model (Eq. 1)
        bt_card = make_card(12.35, 1.28, stroke_color=ACCENT_BLUE).move_to([0, 2.18, 0])
        bt_head = cn_text(
            r"Bradley-Terry 偏好模型：同一提示 $x$ 下仅取决于两条回复的奖励之差！",
            font_size=16,
            color=ACCENT_BLUE,
            weight="BOLD",
            max_width=11.8,
        ).move_to(bt_card.get_top() + DOWN * 0.28)
        bt_eq = self.math_img(
            r"p^*(y_w \succ y_l \mid x) = \frac{\exp(r^*(x,y_w))}{\exp(r^*(x,y_w)) + \exp(r^*(x,y_l))} = \sigma\!\Big(r^*(x,y_w) - r^*(x,y_l)\Big)",
            height=0.50,
            color=TEXT_PRIMARY,
            max_width=11.7,
        ).move_to([0, 1.92, 0])

        self.wait_until_line(1)
        self.play_synced(FadeIn(bt_card, bt_head, bt_eq), run_time=0.85)

        # Middle Card: Substituting Eq. 5 & Miraculous Z(x) Cancellation!
        can_card = make_card(12.35, 1.92, stroke_color=ACCENT_GOLD).move_to([0, 0.40, 0])
        can_head = cn_text(
            r"代入反解公式：同提示词的未知项 $\beta\log Z(x)$ 一正一负精确抵消为零！",
            font_size=16,
            color=ACCENT_GOLD,
            weight="BOLD",
            max_width=11.8,
        ).move_to(can_card.get_top() + DOWN * 0.28)

        sub_eq = self.math_img(
            r"r^*(x,y_w) - r^*(x,y_l) = \left(\beta\log\frac{\pi^*(y_w\mid x)}{\pi_{\mathrm{ref}}(y_w\mid x)} + \beta\log Z(x)\right) - \left(\beta\log\frac{\pi^*(y_l\mid x)}{\pi_{\mathrm{ref}}(y_l\mid x)} + \beta\log Z(x)\right)",
            height=0.54,
            color=TEXT_SECONDARY,
            max_width=11.8,
        ).move_to([0, 0.50, 0])

        cancel_badge = make_badge(r"$Z(x)$ 彻底消去！", color=ACCENT_GREEN, font_size=15, max_width=2.6)
        cancel_badge.move_to([-2.85, -0.18, 0])
        clean_eq = self.math_img(
            r"=\; \beta\log\frac{\pi^*(y_w\mid x)}{\pi_{\mathrm{ref}}(y_w\mid x)} - \beta\log\frac{\pi^*(y_l\mid x)}{\pi_{\mathrm{ref}}(y_l\mid x)}",
            height=0.54,
            color=ACCENT_GREEN,
            max_width=8.2,
        ).move_to([1.25, -0.18, 0])

        self.wait_until_line(4)
        self.play_synced(FadeIn(can_card, can_head, sub_eq), run_time=0.85)
        self.wait_until_line(6)
        self.play_synced(FadeIn(cancel_badge, shift=RIGHT * 0.10), FadeIn(clean_eq, shift=UP * 0.08), run_time=0.85)

        # Bottom Row: Left = DPO Binary Cross-Entropy Loss (Eq. 7); Right = Theorem 1 Completeness
        loss_card = make_card(7.35, 1.66, stroke_color=ACCENT_GREEN).move_to([-2.50, -1.52, 0])
        loss_head = cn_text(
            "DPO 二元交叉熵目标 (Eq. 7 · PyTorch 仅 6 行代码)",
            font_size=15,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=6.95,
        ).move_to(loss_card.get_top() + DOWN * 0.28)
        loss_eq = self.math_img(
            r"\mathcal{L}_{\mathrm{DPO}}(\pi_\theta;\pi_{\mathrm{ref}}) = -\mathbb{E}_{(x,y_w,y_l)\sim\mathcal{D}}\!\left[\log\sigma\!\left(\beta\log\frac{\pi_\theta(y_w\mid x)}{\pi_{\mathrm{ref}}(y_w\mid x)} - \beta\log\frac{\pi_\theta(y_l\mid x)}{\pi_{\mathrm{ref}}(y_l\mid x)}\right)\right]",
            height=0.66,
            color=TEXT_PRIMARY,
            max_width=6.95,
        ).move_to([-2.50, -1.70, 0])

        thm_card = make_card(4.78, 1.66, stroke_color=ACCENT_PURPLE).move_to([3.78, -1.52, 0])
        thm_head = cn_text(
            "Theorem 1 · 零表达力损失",
            font_size=15,
            color=ACCENT_PURPLE,
            weight="BOLD",
            max_width=4.4,
        ).move_to(thm_card.get_top() + DOWN * 0.28)
        thm_body = cn_text(
            r"• $r'(x,y)=r(x,y)+f(x)$ 属同一等价类" + "\n"
            + r"• 导出完全相同的偏好与最优策略 $\pi^*$" + "\n"
            + r"• 语言模型本身暗地里就是奖励模型！",
            font_size=13,
            color=TEXT_PRIMARY,
            max_width=4.42,
        ).move_to([3.78, -1.70, 0])

        self.wait_until_line(8)
        self.play_synced(FadeIn(loss_card, loss_head, loss_eq, shift=UP * 0.12), run_time=0.85)
        self.wait_until_line(10)
        self.play_synced(FadeIn(thm_card, thm_head, thm_body, shift=UP * 0.12), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 04: Gradient Dynamics Intuition — Why Dynamic Sigmoid Weight is Vital
# =============================================================================
class S04GradientDynamicsIntuition(SyncedScene):
    seg_id = "s04_gradient_dynamics_intuition"
    chapter_tag = "04 / 06"
    section_title = "剖析 DPO 梯度动力学 · 动态错排权重为何生死攸关"
    category_label = "机制直觉 · 梯度剖析"
    style_color = ACCENT_PURPLE

    def construct(self):
        self.add_header()

        # Top Persistent Card: Implicit Reward & Full DPO Gradient Equation
        grad_card = make_card(12.35, 1.88, stroke_color=ACCENT_BLUE).move_to([0, 1.92, 0])
        rhat_txt = cn_text(
            r"隐式奖励定义：$\hat{r}_\theta(x,y) = \beta \log \frac{\pi_\theta(y\mid x)}{\pi_{\mathrm{ref}}(y\mid x)}$   （冻结的 $\pi_{\mathrm{ref}}$ 暗藏在动态权重中！）",
            font_size=15,
            color=ACCENT_GOLD,
            weight="BOLD",
            max_width=11.8,
        ).move_to([0, 2.54, 0])

        grad_eq = self.math_img(
            r"\nabla_\theta \mathcal{L}_{\mathrm{DPO}} = -\beta\,\mathbb{E}_{(x,y_w,y_l)}\!\Big[\underbrace{\sigma\!\big(\hat{r}_\theta(x,y_l)-\hat{r}_\theta(x,y_w)\big)}_{\text{dynamic misranking weight}}\,\Big(\underbrace{\nabla_\theta\log\pi_\theta(y_w\mid x)}_{\text{push up } y_w} - \underbrace{\nabla_\theta\log\pi_\theta(y_l\mid x)}_{\text{push down } y_l}\Big)\Big]",
            height=0.92,
            color=TEXT_PRIMARY,
            max_width=11.8,
        ).move_to([0, 1.62, 0])

        self.wait_until_line(1)
        self.play_synced(FadeIn(grad_card, rhat_txt), run_time=0.75)
        self.wait_until_line(2)
        self.play_synced(FadeIn(grad_eq, shift=UP * 0.08), run_time=0.9)

        # Phase A (Lines 3-9): 3-Card Gradient Dissection
        c1 = make_card(3.92, 2.75, stroke_color=ACCENT_GREEN).move_to([-4.22, -0.78, 0])
        c1_h = cn_text("① 推拉似然方向", font_size=17, color=ACCENT_GREEN, weight="BOLD", max_width=3.55).move_to(c1.get_top() + DOWN * 0.34)
        c1_b = cn_text(
            r"• $+\nabla_\theta\log\pi_\theta(y_w\mid x)$" + "\n"
            + "  拉高好回复生成概率\n"
            + r"• $-\nabla_\theta\log\pi_\theta(y_l\mid x)$" + "\n"
            + "  压低坏回复生成概率\n"
            + r"• $\pi_{\mathrm{ref}}$ 梯度为零却锚定权重",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=3.55,
        ).move_to([-4.22, -1.02, 0])
        g1 = Group(c1, c1_h, c1_b)

        c2 = make_card(3.92, 2.75, stroke_color=ACCENT_CORAL).move_to([0.0, -0.78, 0])
        c2_h = cn_text("② 严重错排：强力纠偏", font_size=17, color=ACCENT_CORAL, weight="BOLD", max_width=3.55).move_to(c2.get_top() + DOWN * 0.34)
        c2_eq = self.math_img(
            r"\hat{r}_\theta(y_l) \gg \hat{r}_\theta(y_w) \;\Rightarrow\; \sigma(\cdot) \to 1",
            height=0.34,
            color=ACCENT_CORAL,
            max_width=3.55,
        ).move_to([0.0, -0.45, 0])
        c2_b = cn_text(
            "模型把坏回复打分打得更高时，\n"
            + r"动态权重 $\sigma(\hat{r}_l-\hat{r}_w)$ 趋近 $1$，" + "\n"
            + "施加全额强梯度迅速纠偏！",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=3.55,
            align="center",
        ).move_to([0.0, -1.40, 0])
        g2 = Group(c2, c2_h, c2_eq, c2_b)

        c3 = make_card(3.92, 2.75, stroke_color=ACCENT_BLUE).move_to([4.22, -0.78, 0])
        c3_h = cn_text("③ 排序正确：自动刹车", font_size=17, color=ACCENT_BLUE, weight="BOLD", max_width=3.55).move_to(c3.get_top() + DOWN * 0.34)
        c3_eq = self.math_img(
            r"\hat{r}_\theta(y_w) \gg \hat{r}_\theta(y_l) \;\Rightarrow\; \sigma(\cdot) \to 0",
            height=0.34,
            color=ACCENT_GREEN,
            max_width=3.55,
        ).move_to([4.22, -0.45, 0])
        c3_b = cn_text(
            "一旦好回复隐式奖励大幅领先，\n"
            + r"动态权重 $\sigma(\hat{r}_l-\hat{r}_w)$ 趋近 $0$，" + "\n"
            + "梯度自动衰减停火，严防分布崩塌！",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=3.55,
            align="center",
        ).move_to([4.22, -1.40, 0])
        g3 = Group(c3, c3_h, c3_eq, c3_b)

        self.wait_until_line(3)
        self.play_synced(FadeIn(g1, shift=UP * 0.14), run_time=0.8)
        self.wait_until_line(7)
        self.play_synced(FadeIn(g2, shift=UP * 0.14), run_time=0.8)
        self.wait_until_line(9)
        self.play_synced(FadeIn(g3, shift=UP * 0.14), run_time=0.8)

        # Phase B (Lines 10-12): Original Appendix Table 3 — Unlikelihood Collapse!
        self.wait_until_line(10)
        self.play_synced(FadeOut(g1, g2, g3), run_time=0.55)

        t3_frame = make_paper_frame(
            self.assets_dir / "table3_unlikelihood_collapse.png",
            caption="原论文附录 Table 3：无权重 Unlikelihood 在 TL;DR 上彻底崩成重复乱码",
            max_width=5.7,
            max_height=2.22,
            border_color=ACCENT_CORAL,
        ).move_to([-3.20, -0.76, 0])

        diag_card = make_card(6.15, 2.72, stroke_color=ACCENT_CORAL).move_to([3.12, -0.78, 0])
        diag_head = cn_text(
            "反面铁证：去掉 Sigmoid 权重必然导致语言崩溃！",
            font_size=17,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=5.75,
        ).move_to(diag_card.get_top() + DOWN * 0.36)
        diag_body = cn_text(
            "• 朴素无权重对比（Unlikelihood）：把动态权重强行设为常数 1\n"
            + r"• 即使坏回复 $y_l$ 已被压低，仍持续施加无界负似然梯度" + "\n"
            + "• 模型为强行压零坏回复概率，彻底撕裂正常语言建模分布\n"
            + "• 左侧 Table 3 实拍：输出退化为满屏 “when when when...” 死循环！",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.75,
        ).move_to([3.12, -1.04, 0])

        self.play_synced(FadeIn(t3_frame, shift=RIGHT * 0.12), FadeIn(diag_card, diag_head, diag_body, shift=LEFT * 0.12), run_time=0.9)

        self.finish_sync()


# =============================================================================
# Scene 05: Original Paper Experiments — Figure 2, Figure 3 & Table 1
# =============================================================================
class S05PaperExperiments(SyncedScene):
    seg_id = "s05_paper_experiments"
    chapter_tag = "05 / 06"
    section_title = "原文实验精读 · IMDb 前沿、摘要对话与跨分布泛化"
    category_label = "原文图表 · 实证战绩"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Phase A (Lines 0-8): Figure 2 (IMDb Pareto Frontier & TL;DR Summarization)
        fig2_frame = make_paper_frame(
            self.assets_dir / "fig2_imdb_tldr.png",
            caption="原论文 Figure 2：(左) IMDb 情感生成 Reward–KL 帕累托前沿；(右) GPT-J 6B TL;DR 摘要跨温度胜率",
            max_width=11.4,
            max_height=2.22,
            border_color=ACCENT_GOLD,
        )
        fig2_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)

        self.wait_until_line(1)
        self.play_synced(FadeIn(fig2_frame, shift=DOWN * 0.12), run_time=0.85)

        imdb_card = make_card(5.92, 1.98, stroke_color=ACCENT_GOLD).move_to([-3.20, -1.30, 0])
        imdb_head = cn_text(
            "IMDb 情感可控生成 (GPT-2-large)",
            font_size=17,
            color=ACCENT_GOLD,
            weight="BOLD",
            max_width=5.55,
        ).move_to(imdb_card.get_top() + DOWN * 0.32)
        imdb_body = cn_text(
            r"• 横轴 $\mathrm{KL}(\pi_\theta\|\pi_{\mathrm{ref}})$，纵轴真实情感分类器奖励" + "\n"
            + "• 金色 DPO 在全部 KL 预算下划出绝对帕累托前沿\n"
            + "• 不仅完胜 PPO，甚至击败读取真实奖励的 Oracle PPO-GT！",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([-3.20, -1.52, 0])

        tldr_card = make_card(5.92, 1.98, stroke_color=ACCENT_GREEN).move_to([3.20, -1.30, 0])
        tldr_head = cn_text(
            "Reddit TL;DR 摘要 (GPT-J 6B · 含 Table 2)",
            font_size=17,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=5.55,
        ).move_to(tldr_card.get_top() + DOWN * 0.32)
        tldr_body = cn_text(
            r"• 温度 $T=0$：DPO 胜率 $61\%$ 稳超 PPO 的 $57\%$" + "\n"
            + r"• 高温 $T=1.0$：PPO 胜率断崖暴跌，DPO 仍高度稳健" + "\n"
            + r"• 真人盲测 Table 2：人类 $58\%$ 偏爱 DPO 胜过 PPO！",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([3.20, -1.52, 0])

        self.wait_until_line(2)
        self.play_synced(FadeIn(imdb_card, imdb_head, imdb_body, shift=UP * 0.12), run_time=0.8)
        self.wait_until_line(5)
        self.play_synced(FadeIn(tldr_card, tldr_head, tldr_body, shift=UP * 0.12), run_time=0.8)

        phase_a = Group(fig2_frame, imdb_card, imdb_head, imdb_body, tldr_card, tldr_head, tldr_body)

        # Phase B (Lines 9-13): Figure 3 (Anthropic HH Dialogue) & Table 1 (OOD CNN/DailyMail)
        self.wait_until_line(9)
        self.play_synced(FadeOut(phase_a), run_time=0.55)

        fig3_frame = make_paper_frame(
            self.assets_dir / "fig3_hh_dialogue.png",
            caption="原论文 Figure 3：Anthropic HH 单轮对话胜率与步进收敛曲线",
            max_width=6.6,
            max_height=2.22,
            border_color=ACCENT_BLUE,
        )
        fig3_frame.next_to([-2.78, 2.88, 0], DOWN, buff=0.0)

        t1_frame = make_paper_frame(
            self.assets_dir / "table1_ood_cnn.png",
            caption="原论文 Table 1：跨分布 CNN DailyMail 泛化",
            max_width=4.65,
            max_height=1.95,
            border_color=ACCENT_GREEN,
        )
        t1_frame.next_to([3.58, 2.88, 0], DOWN, buff=0.14)

        hh_card = make_card(5.92, 1.94, stroke_color=ACCENT_BLUE).move_to([-3.20, -1.34, 0])
        hh_head = cn_text(
            "Anthropic HH 单轮对话 (Pythia-2.8B)",
            font_size=17,
            color=ACCENT_BLUE,
            weight="BOLD",
            max_width=5.55,
        ).move_to(hh_card.get_top() + DOWN * 0.32)
        hh_body = cn_text(
            r"• 唯一突破 $50\%$ 胜率、超越测试集标注好回复的高效方法" + "\n"
            + "• 表现追平甚至略超极耗算力的 Best of 128 基线\n"
            + "• 训练仅几百步即迅速稳定站上 50% 胜率线！",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([-3.20, -1.56, 0])

        ood_card = make_card(5.92, 1.94, stroke_color=ACCENT_GREEN).move_to([3.20, -1.34, 0])
        ood_head = cn_text(
            "跨分布零样本泛化 (Reddit → CNN DailyMail)",
            font_size=17,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=5.55,
        ).move_to(ood_card.get_top() + DOWN * 0.32)
        ood_body = cn_text(
            r"• 温度 $T=0$：DPO $0.36$ 完胜 PPO $0.26$（领先 $+10$ 个百分点）" + "\n"
            + r"• 温度 $T=0.25$：DPO $0.31$ 领先 PPO $0.23$（$+8$ 个百分点）" + "\n"
            + "• 无需 PPO 使用的额外无标注提示词，泛化仍大幅胜出！",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([3.20, -1.56, 0])

        self.play_synced(FadeIn(fig3_frame, shift=RIGHT * 0.12), FadeIn(hh_card, hh_head, hh_body, shift=UP * 0.12), run_time=0.85)
        self.wait_until_line(12)
        self.play_synced(FadeIn(t1_frame, shift=LEFT * 0.12), FadeIn(ood_card, ood_head, ood_body, shift=UP * 0.12), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 06: Critique of Offline DPO & Evolution to Online DPO / SimPO / GRPO
# =============================================================================
class S06CritiqueAndOnlineShift(SyncedScene):
    seg_id = "s06_critique_and_online_shift"
    chapter_tag = "06 / 06"
    section_title = "离线 DPO 的三大局限与演进 · Online DPO / SimPO / GRPO"
    category_label = "批判反思 · 现代演进"
    style_color = ACCENT_GREEN

    def construct(self):
        self.add_header()

        # Top Half (Lines 1-6): 3 Critical Limitations of Offline DPO
        lim_specs = [
            (
                "局限 ① · 离线分布偏移",
                r"• 仅在静态 $(x,y_w,y_l)$ 上算梯度" + "\n"
                + r"• 从不在线采样当前策略 $\pi_\theta$" + "\n"
                + "• 对数据外新型错误完全盲视！",
                ACCENT_CORAL,
                1,
            ),
            (
                "局限 ② · 长度冗长偏置",
                r"• $\log\pi_\theta(y\mid x)=\sum_{t=1}^{|y|}\log\pi_\theta(y_t\mid\cdot)$" + "\n"
                + r"• 隐式奖励随序列长度 $|y|$ 线性放大" + "\n"
                + "• 叠加长回复偏好，诱导模型啰嗦",
                ACCENT_ORANGE,
                3,
            ),
            (
                "局限 ③ · 似然同步下坠",
                r"• 只拉大相对差 $\hat{r}(y_w)-\hat{r}(y_l)$" + "\n"
                + r"• $\pi_\theta(y_w)$ 与 $\pi_\theta(y_l)$ 常同步暴跌！" + "\n"
                + "• 概率泄漏，损害数学推理准确率",
                ACCENT_PURPLE,
                4,
            ),
        ]
        xs = [-4.22, 0.0, 4.22]
        for xpos, (title, body, col, trig) in zip(xs, lim_specs):
            self.wait_until_line(trig)
            c = make_card(3.92, 2.30, stroke_color=col).move_to([xpos, 1.66, 0])
            h = cn_text(title, font_size=17, color=col, weight="BOLD", max_width=3.56).move_to(c.get_top() + DOWN * 0.34)
            b = cn_text(body, font_size=14, color=TEXT_PRIMARY, max_width=3.56).move_to([xpos, 1.42, 0])
            self.play_synced(FadeIn(Group(c, h, b), shift=DOWN * 0.14), run_time=0.8)

        # Transition Divider (Line 7)
        self.wait_until_line(7)
        trans_badge = make_badge(
            "现代后训练对齐的三条破局路线  ↓  从静态偏好迈向在线探索",
            color=ACCENT_GOLD,
            font_size=15,
            max_width=11.6,
        ).move_to([0, 0.18, 0])
        self.play_synced(FadeIn(trans_badge, shift=DOWN * 0.08), run_time=0.65)

        # Bottom Half (Lines 8-13): Iterative/Online DPO, SimPO, GRPO
        evo_specs = [
            (
                "迭代在线 DPO",
                r"• 定期用当前 $\pi_\theta$ 在线采样回复对" + "\n"
                + "• 结合裁判 / 奖励模型即时重标" + "\n"
                + "• 形成闭环，显著弥合分布偏移",
                ACCENT_BLUE,
                8,
            ),
            (
                "SimPO (2024)",
                r"• 隐式奖励改为 $\frac{\beta}{|y|}\log\pi_\theta(y\mid x)$" + "\n"
                + r"• 引入目标间隔 $\gamma$ 并去掉 $\pi_{\mathrm{ref}}$" + "\n"
                + "• 根除长度偏置，显存再降一半",
                ACCENT_GOLD,
                9,
            ),
            (
                "GRPO · 可验证在线 RL",
                "• 面向数学/代码客观可验证奖励\n"
                + "• 组内相对优势替代昂贵 Critic\n"
                + "• 兼具轻量显存与长思维链探索！",
                ACCENT_GREEN,
                10,
            ),
        ]
        for xpos, (title, body, col, trig) in zip(xs, evo_specs):
            self.wait_until_line(trig)
            c = make_card(3.92, 2.20, stroke_color=col).move_to([xpos, -1.26, 0])
            h = cn_text(title, font_size=17, color=col, weight="BOLD", max_width=3.56).move_to(c.get_top() + DOWN * 0.34)
            b = cn_text(body, font_size=14, color=TEXT_PRIMARY, max_width=3.56).move_to([xpos, -1.48, 0])
            self.play_synced(FadeIn(Group(c, h, b), shift=UP * 0.14), run_time=0.8)

        self.finish_sync()
