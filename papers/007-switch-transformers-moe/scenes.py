#!/usr/bin/env python3
"""
Episode 007 — Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity
(Fedus, Zoph & Shazeer, JMLR 2022) + Modern MoE Evolution (Mixtral & DeepSeekMoE).
6-Scene Public-Shareable Explainer Video with True LaTeX Subtitles/UI and Zero-Overlap Layouts.
"""

from manim import (
    VGroup,
    Group,
    Text,
    Line,
    Rectangle,
    RoundedRectangle,
    FadeIn,
    FadeOut,
    Write,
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
# Scene 01: Intro — Decoupling Parameter Capacity from Per-Token FLOPs
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 06"
    section_title = "打破算力与参数死锁 · 稀疏混合专家 MoE 的第四扩展维度"
    category_label = "核心直觉 · 稀疏扩展"
    style_color = ACCENT_BLUE

    def construct(self):
        top_rule = Line([-6.5, 3.45, 0], [6.5, 3.45, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge(
            "JMLR 2022 · 稀疏混合专家 MoE 与万亿参数扩展里程碑",
            color=ACCENT_GOLD,
            font_size=18,
            max_width=9.6,
        ).move_to([0, 2.82, 0])

        main_title = Text(
            "Switch Transformers: Simple & Efficient Sparsity",
            font="Noto Sans CJK SC",
            font_size=39,
            weight="BOLD",
            color=TEXT_PRIMARY,
        )
        if main_title.width > 12.2:
            main_title.scale(12.2 / main_title.width)
        main_title.move_to([0, 1.95, 0])

        sub_meta = cn_text(
            "William Fedus, Barret Zoph & Noam Shazeer  ·  延伸演进至 Mixtral & DeepSeekMoE",
            font_size=18,
            color=ACCENT_BLUE,
            max_width=11.6,
        ).next_to(main_title, DOWN, buff=0.20)

        self.play_synced(FadeIn(top_rule), FadeIn(venue_badge, shift=DOWN * 0.15), run_time=0.6)
        self.play_synced(Write(main_title), FadeIn(sub_meta, shift=UP * 0.12), run_time=1.0)

        self.wait_until_line(1)
        decouple_eq = self.math_img(
            r"\text{Dense FFN:}\ \mathrm{Params}\propto \mathrm{FLOPs} \quad\Longrightarrow\quad \text{Switch MoE:}\ \mathrm{Params}\uparrow N\times,\;\; \mathrm{FLOPs/token}=\mathrm{Const!}",
            height=0.52,
            color=ACCENT_GREEN,
            max_width=11.8,
        ).move_to([0, 0.36, 0])
        self.play_synced(FadeIn(decouple_eq, shift=UP * 0.12), run_time=0.85)

        self.wait_until_line(3)
        title_grp = Group(venue_badge, main_title, sub_meta)
        self.play_synced(
            FadeOut(top_rule),
            title_grp.animate.scale(0.68).move_to([0, 3.05, 0]),
            decouple_eq.animate.scale(0.84).move_to([0, 1.50, 0]),
            run_time=0.85,
        )

        q_specs = [
            (
                "01",
                "Top-1 极简路由",
                r"每个词元仅激活 $1$ 个 FFN 专家" + "\n为何反直觉地完胜 Top-2 MoE？",
                ACCENT_CORAL,
                4,
            ),
            (
                "02",
                "均衡损失与稳定工程",
                r"$\mathcal{L}_{\text{aux}}$ 破解路由坍缩与容量权衡" + "\n选择性 FP32、$0.1\times$ 初始化与蒸馏",
                ACCENT_GOLD,
                5,
            ),
            (
                "03",
                r"$7\times$ 提速与现代演进",
                r"$1.6\mathrm{T}$ 万亿模型实证扩展律" + "\n迈向 Mixtral 与 DeepSeekMoE",
                ACCENT_GREEN,
                6,
            ),
        ]
        xs = [-4.22, 0.0, 4.22]
        for xpos, (num, qt, qd, col, trig) in zip(xs, q_specs):
            self.wait_until_line(trig)
            c = make_card(3.92, 2.42, stroke_color=col).move_to([xpos, -0.78, 0])
            n_m = mono_text(num, font_size=25, color=col, max_width=1.0).move_to(
                c.get_top() + DOWN * 0.38 + LEFT * 1.42
            )
            qt_m = cn_text(qt, font_size=20, color=TEXT_PRIMARY, weight="BOLD", max_width=3.52).move_to(
                c.get_center() + UP * 0.22
            )
            qd_m = cn_text(
                qd, font_size=15, color=TEXT_SECONDARY, max_width=3.52, align="center"
            ).move_to(c.get_center() + DOWN * 0.56)
            self.play_synced(FadeIn(Group(c, n_m, qt_m, qd_m), shift=UP * 0.18), run_time=0.75)

        self.finish_sync()


# =============================================================================
# Scene 02: Top-1 Switch Routing Math, Figure 2 & Table 1 Head-to-Head
# =============================================================================
class S02SwitchRoutingMath(SyncedScene):
    seg_id = "s02_switch_routing_math"
    chapter_tag = "02 / 06"
    section_title = "数学核心 · Top-1 Switch 路由如何反直觉地击败 Top-2 MoE"
    category_label = "原文图表 · 路由数学"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        fig2_frame = make_paper_frame(
            self.assets_dir / "fig2_switch_block.png",
            caption="原论文 Figure 2：Switch FFN 替代稠密 FFN，词元 More (p=0.65) 与 Parameters (p=0.8) 独立路由至单专家",
            max_width=11.0,
            max_height=2.15,
            border_color=ACCENT_GOLD,
        )
        fig2_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeIn(fig2_frame, shift=DOWN * 0.12), run_time=0.85)

        # Bottom Left Card: Switch Routing Equations (Eq. 1 & 2)
        self.wait_until_line(2)
        eq_card = make_card(6.00, 2.22, stroke_color=ACCENT_BLUE).move_to([-3.18, -1.24, 0])
        eq_head = cn_text(
            "稀疏门控路由公式（原论文 Eq. 1–2）",
            font_size=17,
            color=ACCENT_BLUE,
            weight="BOLD",
            max_width=5.6,
        ).move_to(eq_card.get_top() + DOWN * 0.30)

        eq1 = self.math_img(
            r"h(x) = W_r \cdot x,\qquad p_i(x) = \frac{e^{h(x)_i}}{\sum_{j=1}^N e^{h(x)_j}}",
            height=0.56,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([-3.18, -1.06, 0])
        self.play_synced(FadeIn(Group(eq_card, eq_head, eq1), shift=UP * 0.12), run_time=0.8)

        self.wait_until_line(3)
        eq2 = self.math_img(
            r"y = \sum_{i\in\mathcal{T}} p_i(x)\,E_i(x) \;\;\xrightarrow{\;k=1\;}\;\; y = p_{i^*}(x)\,E_{i^*}(x)",
            height=0.54,
            color=ACCENT_GOLD,
            max_width=5.55,
        ).move_to([-3.18, -1.86, 0])
        self.play_synced(FadeIn(eq2, shift=UP * 0.10), run_time=0.75)

        # Bottom Right Card: Why k=1 beats k=2
        self.wait_until_line(4)
        k1_card = make_card(6.00, 2.22, stroke_color=ACCENT_GREEN).move_to([3.18, -1.24, 0])
        k1_head = cn_text(
            r"颠覆 $k\ge 2$ 猜想：Top-1 为何依然可微且全面胜出？",
            font_size=17,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=5.6,
        ).move_to(k1_card.get_top() + DOWN * 0.30)
        k1_myth = cn_text(
            r"• 旧猜想（Shazeer 2017）：须对比 $\ge 2$ 个专家才有梯度" + "\n"
            + r"• 可微秘诀：输出乘以连续概率 $p_{i^*}(x)$，梯度直通 $W_r$！",
            font_size=14,
            color=TEXT_SECONDARY,
            max_width=5.55,
        ).move_to([3.18, -1.04, 0])
        self.play_synced(FadeIn(Group(k1_card, k1_head, k1_myth), shift=UP * 0.12), run_time=0.8)

        self.wait_until_line(5)
        k1_win = make_badge(
            r"三大红利：路由算力降低 · 单专家容量减半 · All-to-All 通信减半！",
            color=ACCENT_GREEN,
            font_size=14,
            max_width=5.65,
        ).move_to([3.18, -1.90, 0])
        self.play_synced(FadeIn(k1_win, shift=UP * 0.10), run_time=0.75)

        # Line 6: Swap top Figure 2 cleanly to Table 1 head-to-head benchmark
        self.wait_until_line(6)
        t1_frame = make_paper_frame(
            self.assets_dir / "table1_switch_vs_moe.png",
            caption="原论文 Table 1：CF=1.0 时 Switch-Base (Top-1) 以 62.8h / 1000 ex/s 完胜 MoE-Base (Top-2) 80.1h！",
            max_width=10.8,
            max_height=2.15,
            border_color=ACCENT_GREEN,
        )
        t1_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.play_synced(FadeOut(fig2_frame), FadeIn(t1_frame, shift=DOWN * 0.10), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 03: Routing Collapse, Differentiable Auxiliary Loss & Capacity Factor
# =============================================================================
class S03LoadBalancingAndCapacity(SyncedScene):
    seg_id = "s03_load_balancing_and_capacity"
    chapter_tag = "03 / 06"
    section_title = "路由坍缩危机 · 可微负载均衡损失与专家容量因子"
    category_label = "数学推导 · 负载均衡"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        # ── ACT 1 (Lines 0..4): Routing Collapse Bar Chart + Differentiable Aux Loss ──
        col_card = make_card(5.20, 2.48, stroke_color=ACCENT_CORAL).move_to([-3.65, 1.56, 0])
        col_head = cn_text(
            "马太效应：无正则化触发路由坍缩",
            font_size=17,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=4.8,
        ).move_to(col_card.get_top() + DOWN * 0.30)

        # Simple visual bar chart inside col_card (y base = 0.72)
        base_y = 0.76
        bar_xs = [-5.05, -4.12, -3.18, -2.25]
        bar_hs = [1.32, 0.16, 0.10, 0.08]
        bar_cols = [ACCENT_CORAL, TEXT_MUTED, TEXT_MUTED, TEXT_MUTED]
        bar_lbls = ["E1 (86%)", "E2 (6%)", "E3 (4%)", "E4 (4%)"]
        bars = Group()
        for bx, bh, bc, bl in zip(bar_xs, bar_hs, bar_cols, bar_lbls):
            rect = Rectangle(
                width=0.62,
                height=bh,
                fill_color=bc,
                fill_opacity=0.80,
                stroke_color=bc,
                stroke_width=1.4,
            ).move_to([bx, base_y + bh / 2.0, 0])
            lbl = mono_text(bl, font_size=12, color=bc, max_width=0.92).move_to([bx, base_y - 0.18, 0])
            bars.add(rect, lbl)
        axis_line = Line([-5.65, base_y, 0], [-1.65, base_y, 0], stroke_width=1.4, color=PANEL_BORDER)
        act1_left = Group(col_card, col_head, axis_line, bars)
        self.play_synced(FadeIn(act1_left, shift=UP * 0.12), run_time=0.85)

        # Top Right: Differentiable Load-Balancing Loss (Eq. 4)
        self.wait_until_line(2)
        loss_card = make_card(6.95, 2.48, stroke_color=ACCENT_GOLD).move_to([2.75, 1.56, 0])
        loss_head = cn_text(
            "可微负载均衡辅助损失（原论文 Eq. 4–6）",
            font_size=17,
            color=ACCENT_GOLD,
            weight="BOLD",
            max_width=6.5,
        ).move_to(loss_card.get_top() + DOWN * 0.30)

        aux_eq = self.math_img(
            r"\mathcal{L}_{\text{aux}} = \alpha \cdot N \sum_{i=1}^{N} f_i \cdot P_i \qquad (\alpha = 10^{-2})",
            height=0.62,
            color=ACCENT_GOLD,
            max_width=6.35,
        ).move_to([2.75, 1.72, 0])

        fp_eq = self.math_img(
            r"f_i = \frac{1}{T}\sum_{x\in\mathcal{B}} \mathbf{1}\{\arg\max p(x)=i\},\quad P_i = \frac{1}{T}\sum_{x\in\mathcal{B}} p_i(x)",
            height=0.56,
            color=TEXT_PRIMARY,
            max_width=6.45,
        ).move_to([2.75, 0.88, 0])

        act1_right = Group(loss_card, loss_head, aux_eq, fp_eq)
        self.play_synced(FadeIn(Group(loss_card, loss_head, aux_eq), shift=UP * 0.12), run_time=0.8)

        self.wait_until_line(3)
        self.play_synced(FadeIn(fp_eq, shift=UP * 0.10), run_time=0.75)

        # Bottom Explanation Card for Gradient Mechanism (Line 4)
        self.wait_until_line(4)
        grad_card = make_card(12.45, 2.02, stroke_color=ACCENT_GREEN).move_to([0.0, -1.16, 0])
        grad_eq = self.math_img(
            r"\frac{\partial \mathcal{L}_{\text{aux}}}{\partial P_i} = \alpha N f_i \quad\Longrightarrow\quad \text{Uniform Minimum:}\;\; f_i = P_i = \frac{1}{N}\;\;(\mathcal{L}_{\text{aux}}=\alpha)",
            height=0.54,
            color=ACCENT_GREEN,
            max_width=11.6,
        ).move_to([0.0, -0.78, 0])
        grad_txt = cn_text(
            r"巧妙之处：$f_i$ 不可微但作为权重系数，接收词元越多的过载专家，梯度越猛烈地压低其路由概率 $P_i$；乘子 $N$ 保证损失尺度与专家数无关！",
            font_size=15,
            color=TEXT_PRIMARY,
            max_width=11.8,
            align="center",
        ).move_to([0.0, -1.66, 0])
        act1_bot = Group(grad_card, grad_eq, grad_txt)
        self.play_synced(FadeIn(act1_bot, shift=UP * 0.12), run_time=0.85)

        # ── ACT 2 (Lines 5..6): Original Figure 3 + Expert Capacity Formula & Trade-off ──
        self.wait_until_line(5)
        fig3_frame = make_paper_frame(
            self.assets_dir / "fig3_capacity_factor.png",
            caption="原论文 Figure 3：(中) CF=1.0 过载触发红虚线词元丢弃；(右) CF=1.5 消除丢弃但增加白色填充空槽",
            max_width=11.4,
            max_height=2.16,
            border_color=ACCENT_BLUE,
        )
        fig3_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)

        cap_card = make_card(6.05, 2.15, stroke_color=ACCENT_BLUE).move_to([-3.18, -1.24, 0])
        cap_head = cn_text(
            "静态芯片批大小：专家容量公式（Eq. 3）",
            font_size=17,
            color=ACCENT_BLUE,
            weight="BOLD",
            max_width=5.6,
        ).move_to(cap_card.get_top() + DOWN * 0.30)
        cap_eq = self.math_img(
            r"\text{Expert Capacity} = \left(\frac{\text{tokens per batch}}{N}\right) \times \text{CF}",
            height=0.64,
            color=TEXT_PRIMARY,
            max_width=5.55,
        ).move_to([-3.18, -1.42, 0])

        self.play_synced(
            FadeOut(act1_left),
            FadeOut(act1_right),
            FadeOut(act1_bot),
            FadeIn(fig3_frame, shift=DOWN * 0.10),
            FadeIn(Group(cap_card, cap_head, cap_eq), shift=UP * 0.12),
            run_time=0.9,
        )

        self.wait_until_line(6)
        cf_card = make_card(6.05, 2.15, stroke_color=ACCENT_CORAL).move_to([3.18, -1.24, 0])
        cf_head = cn_text(
            "容量因子权衡：丢弃 vs 填充浪费",
            font_size=17,
            color=ACCENT_CORAL,
            weight="BOLD",
            max_width=5.6,
        ).move_to(cf_card.get_top() + DOWN * 0.30)
        cf_body = cn_text(
            r"• $\mathrm{CF}=1.0$：显存最紧，但超载词元被丢弃（直通残差跳过 FFN）" + "\n"
            + r"• $\mathrm{CF}=1.25\sim 1.5$：丢弃率压至 $<1\%$，但白格空槽耗费算力与通信",
            font_size=14,
            color=TEXT_PRIMARY,
            max_width=5.6,
        ).move_to([3.18, -1.42, 0])
        self.play_synced(FadeIn(Group(cf_card, cf_head, cf_body), shift=UP * 0.12), run_time=0.8)

        self.finish_sync()


# =============================================================================
# Scene 04: Stability & Precision — Selective FP32, 0.1x Init, Dropout & Distill
# =============================================================================
class S04StabilityAndPrecision(SyncedScene):
    seg_id = "s04_stability_and_precision"
    chapter_tag = "04 / 06"
    section_title = "稳定性工程 · 选择性 FP32、小初始化、专家 Dropout 与蒸馏"
    category_label = "原文表格 · 训练稳定"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        t2_frame = make_paper_frame(
            self.assets_dir / "table2_selective_precision.png",
            caption="原论文 Table 2：纯 bfloat16 发散 (-3.780)，选择性局部 fp32 路由实现全精度稳定 (-1.716) 与满速 1390 ex/s！",
            max_width=10.2,
            max_height=1.92,
            border_color=ACCENT_GOLD,
        )
        t2_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)
        self.wait_until_line(1)
        self.play_synced(FadeIn(t2_frame, shift=DOWN * 0.10), run_time=0.85)

        # Three bottom engineering cards: y centered at -1.08, height 2.50 -> [-2.33 .. +0.17]
        # Card 1: Selective FP32 + Router Z-loss
        self.wait_until_line(2)
        c1 = make_card(3.96, 2.48, stroke_color=ACCENT_BLUE).move_to([-4.24, -1.10, 0])
        c1_h = cn_text(
            "① 选择性 FP32 与 Z-loss",
            font_size=17,
            color=ACCENT_BLUE,
            weight="BOLD",
            max_width=3.6,
        ).move_to(c1.get_top() + DOWN * 0.30)
        c1_b = cn_text(
            r"• 仅在单卡局部路由内转 fp32 算 $\mathrm{Softmax}$" + "\n"
            + "• 跨卡通信前立刻转回 bf16，零带宽损失\n"
            + r"• 启发 ST-MoE 的 Router Z-loss 抑制大 logit",
            font_size=13,
            color=TEXT_PRIMARY,
            max_width=3.56,
        ).move_to([-4.24, -1.28, 0])
        self.play_synced(FadeIn(Group(c1, c1_h, c1_b), shift=UP * 0.14), run_time=0.8)

        # Card 2: Smaller Initialization (s = 0.1, Table 3)
        self.wait_until_line(4)
        c2 = make_card(3.96, 2.48, stroke_color=ACCENT_GOLD).move_to([0.0, -1.10, 0])
        c2_h = cn_text(
            r"② 缩小 $10\times$ 初始化（Table 3）",
            font_size=17,
            color=ACCENT_GOLD,
            weight="BOLD",
            max_width=3.6,
        ).move_to(c2.get_top() + DOWN * 0.30)
        c2_eq = self.math_img(
            r"\sigma = \sqrt{s / n},\quad s:\; 1.0 \to 0.1",
            height=0.40,
            color=ACCENT_GOLD,
            max_width=3.45,
        ).move_to([0.0, -0.84, 0])
        c2_b = cn_text(
            r"• 早期质量：$-3.60 \to \mathbf{-2.72}$" + "\n"
            + r"• 跨种子方差：$0.68 \to \mathbf{0.01}$（降 $68\times$）" + "\n"
            + r"• 从 $223\mathrm{M}$ 贯通至 $1.6\mathrm{T}$ 万亿模型",
            font_size=13,
            color=TEXT_PRIMARY,
            max_width=3.56,
        ).move_to([0.0, -1.64, 0])
        self.play_synced(FadeIn(Group(c2, c2_h, c2_eq, c2_b), shift=UP * 0.14), run_time=0.8)

        # Card 3: Expert Dropout (Table 4) & Distillation (Table 7)
        self.wait_until_line(5)
        c3 = make_card(3.96, 2.48, stroke_color=ACCENT_GREEN).move_to([4.24, -1.10, 0])
        c3_h = cn_text(
            r"③ 专家 Dropout 与 $99\%$ 蒸馏",
            font_size=17,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=3.6,
        ).move_to(c3.get_top() + DOWN * 0.30)
        c3_top = cn_text(
            r"• 差异正则：非专家 $d=0.1$，专家 $ed=0.4$" + "\n"
            + r"• 防止小数据微调过拟合（GLUE 达 $85.2$）",
            font_size=13,
            color=TEXT_PRIMARY,
            max_width=3.56,
        ).move_to([4.24, -0.92, 0])
        self.play_synced(FadeIn(Group(c3, c3_h, c3_top), shift=UP * 0.14), run_time=0.75)

        self.wait_until_line(6)
        c3_distill = make_badge(
            r"蒸馏：$14.7\mathrm{B}\to 223\mathrm{M}$ 压缩 $99\%$ 保 $30\%$ 增益",
            color=ACCENT_GREEN,
            font_size=13,
            max_width=3.68,
        ).move_to([4.24, -1.86, 0])
        self.play_synced(FadeIn(c3_distill, shift=UP * 0.10), run_time=0.75)

        self.finish_sync()


# =============================================================================
# Scene 05: Scaling Experiments — 7x Wall-Clock Speedup & 1.6T Switch-C
# =============================================================================
class S05ScalingExperiments(SyncedScene):
    seg_id = "s05_scaling_experiments"
    chapter_tag = "05 / 06"
    section_title = "原文实证 · 7× 预训练提速与 1.6 万亿参数 Switch-C"
    category_label = "原文图表 · 扩展实证"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Left Frame: Figure 6 Right (7.0x vs T5-Base & 2.5x vs T5-Large)
        fig6_frame = make_paper_frame(
            self.assets_dir / "fig6_speedup_wallclock.png",
            caption="原论文 Figure 6（右）：32 核 TPUv3 真实墙钟提速曲线",
            max_width=4.65,
            max_height=3.10,
            border_color=ACCENT_BLUE,
        ).move_to([-4.02, 0.78, 0])

        # Right Frame: Table 9 (7B / 26B / 395B Switch-XXL / 1.6T Switch-C)
        t9_frame = make_paper_frame(
            self.assets_dir / "table9_trillion_scale.png",
            caption="原论文 Table 9：从 T5 基线迈向 395B Switch-XXL 与 1.6T 2048 专家 Switch-C",
            max_width=7.55,
            max_height=3.10,
            border_color=ACCENT_GOLD,
        ).move_to([2.42, 0.78, 0])

        self.wait_until_line(2)
        self.play_synced(FadeIn(fig6_frame, shift=RIGHT * 0.14), run_time=0.85)

        # Bottom 3 compact metric cards: y = -1.84, height = 1.04 -> [-2.36 .. -1.32]
        self.wait_until_line(3)
        m1 = make_card(3.96, 1.04, stroke_color=ACCENT_BLUE).move_to([-4.24, -1.84, 0])
        m1_t = cn_text(
            r"$7.0\times$ vs T5-Base · $2.5\times$ vs T5-Large" + "\n"
            + r"以 $1/3.5$ 单词元算力反超更大稠密模型",
            font_size=14,
            color=ACCENT_BLUE,
            max_width=3.65,
            align="center",
        ).move_to(m1)
        self.play_synced(FadeIn(Group(m1, m1_t), shift=UP * 0.12), run_time=0.75)

        self.wait_until_line(5)
        m2 = make_card(3.96, 1.04, stroke_color=ACCENT_GREEN).move_to([0.0, -1.84, 0])
        m2_t = cn_text(
            r"$101 / 101$ 全语种正收益" + "\n"
            + r"多语种平均提速 $5\times$，$91\%$ 语种 $\ge 4\times$",
            font_size=14,
            color=ACCENT_GREEN,
            max_width=3.65,
            align="center",
        ).move_to(m2)
        self.play_synced(FadeIn(Group(m2, m2_t), shift=UP * 0.12), run_time=0.75)

        self.wait_until_line(6)
        m3 = make_card(3.96, 1.04, stroke_color=ACCENT_GOLD).move_to([4.24, -1.84, 0])
        m3_t = cn_text(
            r"$1.6\mathrm{T}$ Switch-C · $2048$ 专家" + "\n"
            + r"仅 $1/7$ FLOPs、零发散提速 $4\times$ 胜 T5-XXL",
            font_size=14,
            color=ACCENT_GOLD,
            max_width=3.65,
            align="center",
        ).move_to(m3)
        self.play_synced(
            FadeIn(t9_frame, shift=LEFT * 0.14),
            FadeIn(Group(m3, m3_t), shift=UP * 0.12),
            run_time=0.9,
        )

        self.finish_sync()


# =============================================================================
# Scene 06: Modern MoE Evolution — Switch Top-1 -> Mixtral -> DeepSeekMoE / V3
# =============================================================================
class S06ModernMoeEvolution(SyncedScene):
    seg_id = "s06_modern_moe_evolution"
    chapter_tag = "06 / 06"
    section_title = "现代演进 · 从 Switch Top-1 到 Mixtral 与 DeepSeekMoE"
    category_label = "前沿演进 · 细粒度 MoE"
    style_color = ACCENT_GREEN

    def construct(self):
        self.add_header()

        # Top Bottleneck Strip: y = 2.18, height = 1.14 -> [1.61 .. 2.75]
        b1_card = make_card(5.96, 1.14, stroke_color=ACCENT_CORAL).move_to([-3.22, 2.18, 0])
        b1_txt = cn_text(
            "初代 MoE 瓶颈 ① · 粗粒度知识冗余\n"
            "大专家被迫重复存储语法与常识，组合专业化空间有限",
            font_size=14,
            color=ACCENT_CORAL,
            max_width=5.6,
            align="center",
        ).move_to(b1_card)

        b2_card = make_card(5.96, 1.14, stroke_color=ACCENT_ORANGE).move_to([3.22, 2.18, 0])
        b2_txt = cn_text(
            "初代 MoE 瓶颈 ② · 辅助损失梯度拔河\n"
            + r"强均衡损失 $\mathcal{L}_{\text{aux}}$ 与主交叉熵语言建模损失互相干扰",
            font_size=14,
            color=ACCENT_ORANGE,
            max_width=5.6,
            align="center",
        ).move_to(b2_card)

        self.wait_until_line(1)
        self.play_synced(FadeIn(Group(b1_card, b1_txt, b2_card, b2_txt), shift=DOWN * 0.10), run_time=0.85)

        # Bottom 3 Generation Columns: y = -0.58, height = 3.48 -> [-2.32 .. +1.16]
        # ── Col 1: Switch Transformer (2021) ──
        e1 = make_card(3.96, 3.48, stroke_color=ACCENT_BLUE).move_to([-4.24, -0.58, 0])
        e1_h = cn_text(
            "第 1 代 · Switch (2021)",
            font_size=17,
            color=ACCENT_BLUE,
            weight="BOLD",
            max_width=3.6,
        ).move_to([-4.24, 0.84, 0])
        e1_boxes = VGroup(
            *[
                RoundedRectangle(
                    corner_radius=0.06,
                    width=0.72,
                    height=0.52,
                    fill_color=ACCENT_BLUE if i == 1 else "#1E293B",
                    fill_opacity=0.80 if i == 1 else 0.55,
                    stroke_color=ACCENT_BLUE if i == 1 else PANEL_BORDER,
                    stroke_width=1.8 if i == 1 else 1.2,
                )
                for i in range(4)
            ]
        ).arrange(RIGHT, buff=0.14).move_to([-4.24, 0.16, 0])
        e1_sub = mono_text("Coarse Top-1 Active", font_size=12, color=ACCENT_BLUE, max_width=3.4).move_to(
            [-4.24, -0.32, 0]
        )
        e1_b = cn_text(
            "• 粗粒度单专家激活，通信减半\n"
            + r"• 固定容量因子 + $\mathcal{L}_{\text{aux}}$ 均衡" + "\n"
            + r"• 确立万亿稀疏基石（$1.6\mathrm{T}$）",
            font_size=13,
            color=TEXT_PRIMARY,
            max_width=3.56,
        ).move_to([-4.24, -1.36, 0])
        self.play_synced(FadeIn(Group(e1, e1_h, e1_boxes, e1_sub, e1_b), shift=UP * 0.12), run_time=0.8)

        # ── Col 2: Mixtral 8x7B (2023) ──
        self.wait_until_line(2)
        e2 = make_card(3.96, 3.48, stroke_color=ACCENT_GOLD).move_to([0.0, -0.58, 0])
        e2_h = cn_text(
            r"第 2 代 · Mixtral $8\times 7\mathrm{B}$ (2023)",
            font_size=17,
            color=ACCENT_GOLD,
            weight="BOLD",
            max_width=3.6,
        ).move_to([0.0, 0.84, 0])
        e2_boxes = VGroup(
            *[
                RoundedRectangle(
                    corner_radius=0.05,
                    width=0.36,
                    height=0.52,
                    fill_color=ACCENT_GOLD if i in (1, 5) else "#1E293B",
                    fill_opacity=0.82 if i in (1, 5) else 0.55,
                    stroke_color=ACCENT_GOLD if i in (1, 5) else PANEL_BORDER,
                    stroke_width=1.8 if i in (1, 5) else 1.2,
                )
                for i in range(8)
            ]
        ).arrange(RIGHT, buff=0.07).move_to([0.0, 0.16, 0])
        e2_sub = mono_text("8 Experts · Top-2 Active", font_size=12, color=ACCENT_GOLD, max_width=3.4).move_to(
            [0.0, -0.32, 0]
        )
        e2_b = cn_text(
            r"• 总参 $46.7\mathrm{B}$，每词仅激活 $12.9\mathrm{B}$" + "\n"
            + "• Dropless 块稀疏算子零词元丢弃\n"
            + r"• 低推理成本正面对标 $70\mathrm{B}$ 稠密模型",
            font_size=13,
            color=TEXT_PRIMARY,
            max_width=3.56,
        ).move_to([0.0, -1.36, 0])
        self.play_synced(FadeIn(Group(e2, e2_h, e2_boxes, e2_sub, e2_b), shift=UP * 0.12), run_time=0.85)

        # ── Col 3: DeepSeekMoE / DeepSeek-V3 (2024–2025) ──
        self.wait_until_line(4)
        e3 = make_card(3.96, 3.48, stroke_color=ACCENT_GREEN).move_to([4.24, -0.58, 0])
        e3_h = cn_text(
            "第 3 代 · DeepSeekMoE / V3",
            font_size=17,
            color=ACCENT_GREEN,
            weight="BOLD",
            max_width=3.6,
        ).move_to([4.24, 0.84, 0])

        shared_box = RoundedRectangle(
            corner_radius=0.06,
            width=0.58,
            height=0.52,
            fill_color=ACCENT_PURPLE,
            fill_opacity=0.85,
            stroke_color=ACCENT_PURPLE,
            stroke_width=2.0,
        )
        fine_boxes = VGroup(
            *[
                RoundedRectangle(
                    corner_radius=0.04,
                    width=0.22,
                    height=0.52,
                    fill_color=ACCENT_GREEN if i in (0, 2, 5, 7) else "#1E293B",
                    fill_opacity=0.85 if i in (0, 2, 5, 7) else 0.55,
                    stroke_color=ACCENT_GREEN if i in (0, 2, 5, 7) else PANEL_BORDER,
                    stroke_width=1.6 if i in (0, 2, 5, 7) else 1.0,
                )
                for i in range(8)
            ]
        ).arrange(RIGHT, buff=0.05)
        e3_diag = VGroup(shared_box, fine_boxes).arrange(RIGHT, buff=0.16).move_to([4.24, 0.16, 0])
        e3_sub = mono_text("Shared (Purple) + Fine-Grained Top-k", font_size=11, color=ACCENT_GREEN, max_width=3.55).move_to(
            [4.24, -0.32, 0]
        )

        self.play_synced(FadeIn(Group(e3, e3_h, e3_diag, e3_sub), shift=UP * 0.12), run_time=0.8)

        self.wait_until_line(5)
        b_fine = cn_text(
            r"① 细粒度切分：$256$ 专家 Top-8 组合爆炸",
            font_size=13,
            color=TEXT_PRIMARY,
            max_width=3.58,
        ).move_to([4.24, -0.82, 0])
        self.play_synced(FadeIn(b_fine, shift=UP * 0.08), run_time=0.65)

        self.wait_until_line(6)
        b_shared = cn_text(
            "② 常驻共享专家吸收常识，彻底去冗余",
            font_size=13,
            color=ACCENT_PURPLE,
            max_width=3.58,
        ).move_to([4.24, -1.30, 0])
        self.play_synced(FadeIn(b_shared, shift=UP * 0.08), run_time=0.65)

        self.wait_until_line(7)
        b_bias = make_badge(
            r"③ 无辅助损失：$s'_i = s_i + b_i$ 零冲突均衡！",
            color=ACCENT_GREEN,
            font_size=13,
            max_width=3.68,
        ).move_to([4.24, -1.92, 0])
        self.play_synced(FadeIn(b_bias, shift=UP * 0.10), run_time=0.75)

        self.finish_sync()
