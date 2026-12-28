#!/usr/bin/env python3
"""
Episode 003 — Language Models are Unsupervised Multitask Learners (GPT-2, Radford et al., 2019)
8-Scene Public-Shareable Explainer Video with True LaTeX Subtitles/UI and Zero-Overlap Layouts.
"""

import numpy as np
from manim import (
    VGroup,
    Group,
    Text,
    Line,
    Arrow,
    Square,
    RoundedRectangle,
    FadeIn,
    FadeOut,
    Create,
    Write,
    GrowArrow,
    LaggedStart,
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
# Scene 01: Intro — Why Pure Autoregressive Decoder-Only Won the Scale Race
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 08"
    section_title = "另一条分岔路 · 为什么单向 Decoder 最终统治了大模型？"
    category_label = "核心直觉 · 解码器分支"
    style_color = ACCENT_GOLD

    def construct(self):
        top_rule = Line([-6.5, 3.45, 0], [6.5, 3.45, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge("OpenAI 2019 · 自回归通用多任务范式奠基", color=ACCENT_GOLD, font_size=18)
        venue_badge.move_to([0, 2.82, 0])

        main_title = Text(
            "Language Models are Unsupervised Multitask Learners",
            font="Noto Sans CJK SC",
            font_size=36,
            weight="BOLD",
            color=TEXT_PRIMARY,
        ).move_to([0, 1.95, 0])

        sub_meta = cn_text(
            "Radford, Wu, Child, Luan, Amodei & Sutskever  ·  GPT-2 (1.5B)  ·  OpenAI",
            font_size=19,
            color=ACCENT_BLUE,
        ).next_to(main_title, DOWN, buff=0.20)

        self.play_synced(FadeIn(top_rule), FadeIn(venue_badge, shift=DOWN * 0.15), run_time=0.6)
        self.play_synced(Write(main_title), FadeIn(sub_meta, shift=UP * 0.12), run_time=1.1)

        # Mini architectural extraction diagram: Drop Left Encoder + Drop Cross-Attn -> Keep Causal Decoder!
        self.wait_until_line(1)
        enc_box = make_card(3.6, 0.95, stroke_color=PANEL_BORDER, fill_opacity=0.35).move_to([-2.35, 0.35, 0])
        enc_txt = cn_text("舍弃左侧 Encoder 与跨注意力\n（剥离双塔冗余结构）", font_size=16, color=TEXT_MUTED, align="center").move_to(enc_box)
        cross_x = Line(enc_box.get_corner(UP + LEFT) + [0.2, -0.15, 0], enc_box.get_corner(DOWN + RIGHT) + [-0.2, 0.15, 0], color=ACCENT_CORAL, stroke_width=2.5)

        dec_box = make_card(3.8, 0.95, stroke_color=ACCENT_GOLD, stroke_width=2.6).move_to([2.35, 0.35, 0])
        dec_txt = cn_text("只留右侧 Causal Decoder 堆叠\n纯粹预测下一个词元", font_size=17, color=ACCENT_GOLD, weight="BOLD", align="center").move_to(dec_box)

        arch_grp = Group(enc_box, enc_txt, cross_x, dec_box, dec_txt)
        self.play_synced(FadeIn(arch_grp, shift=UP * 0.12), run_time=0.9)

        self.wait_until_line(3)
        title_grp = Group(venue_badge, main_title, sub_meta)
        self.play_synced(
            FadeOut(top_rule),
            title_grp.animate.scale(0.68).move_to([0, 3.05, 0]),
            arch_grp.animate.scale(0.82).move_to([0, 1.50, 0]),
            run_time=0.85,
        )

        q_specs = [
            ("01", "万物皆条件概率", r"为何预测下一词元能统一" + "\n" + r"$p(\mathrm{output} \mid \mathrm{input},\, \mathrm{task})$？", ACCENT_BLUE, 4),
            ("02", "Decoder-only 三重红利", r"$100\%$ 监督密度 · 全参数复用" + "\n" + "因果时序不变与 KV Cache", ACCENT_GOLD, 5),
            ("03", "定型现代大模型规范", r"Byte-BPE · Pre-LN · $\frac{1}{\sqrt{N}}$ 缩放" + "\n与对数线性规模法则前夜", ACCENT_GREEN, 6),
        ]
        xs = [-4.22, 0.0, 4.22]
        for xpos, (num, qt, qd, col, trig) in zip(xs, q_specs):
            self.wait_until_line(trig)
            c = make_card(3.92, 2.42, stroke_color=col).move_to([xpos, -0.78, 0])
            n_m = mono_text(num, font_size=25, color=col).move_to(c.get_top() + DOWN * 0.38 + LEFT * 1.42)
            qt_m = cn_text(qt, font_size=20, color=TEXT_PRIMARY, weight="BOLD", max_width=3.52).move_to(c.get_center() + UP * 0.22)
            qd_m = cn_text(qd, font_size=16, color=TEXT_SECONDARY, max_width=3.52, align="center").move_to(c.get_center() + DOWN * 0.56)
            self.play_synced(FadeIn(Group(c, n_m, qt_m, qd_m), shift=UP * 0.20), run_time=0.75)

        self.finish_sync()


# =============================================================================
# Scene 02: From Single-Task p(y|x) to Universal p(output | input, task) + Table 1
# =============================================================================
class S02MultitaskConditionalProb(SyncedScene):
    seg_id = "s02_multitask_as_conditional_prob"
    chapter_tag = "02 / 08"
    section_title = r"范式跃迁 · 从单任务 $p(y\mid x)$ 到通用 $p(\mathrm{output}\mid\mathrm{input},\,\mathrm{task})$"
    category_label = "核心直觉 · 第一性原理"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Left Panel: Mathematical unification of all tasks into autoregressive chain rule
        l_card = make_card(6.25, 4.88, stroke_color=ACCENT_BLUE).move_to([-3.05, 0.24, 0])
        l_head = cn_text("从任务专属头到统一自然语言序列", font_size=20, color=ACCENT_BLUE, weight="BOLD")
        l_head.move_to(l_card.get_top() + DOWN * 0.38)

        old_eq = self.math_img(r"\text{Single Task:}\quad p(\mathrm{output} \mid \mathrm{input})", height=0.38, color=TEXT_MUTED, max_width=5.6).move_to([-3.05, 1.48, 0])
        new_eq = self.math_img(r"\text{Multitask:}\quad p(\mathrm{output} \mid \mathrm{input},\, \mathrm{task})", height=0.44, color=ACCENT_GOLD, max_width=5.7).move_to([-3.05, 0.72, 0])
        chain_eq = self.math_img(r"P(s_1,\dots,s_n) = \prod_{t=1}^{n} P(s_t \mid s_1,\dots,s_{t-1})", height=0.58, color=ACCENT_BLUE, max_width=5.7).move_to([-3.05, -0.25, 0])

        equiv_badge = make_badge(
            "全局自回归最优解 = 所有自然语言子任务最优解！",
            color=ACCENT_GREEN, font_size=15, max_width=5.85,
        ).move_to([-3.05, -1.55, 0])

        self.play_synced(FadeIn(l_card, l_head), FadeIn(old_eq), run_time=0.8)
        self.wait_until_line(2)
        self.play_synced(FadeIn(new_eq, shift=UP * 0.12), run_time=0.75)

        # Right Panel Phase 1: Natural language serialization examples -> Phase 2: Original Table 1
        r_card = make_card(5.65, 4.88, stroke_color=ACCENT_GOLD).move_to([3.35, 0.24, 0])
        r_head = cn_text("自然语言即通用任务接口", font_size=20, color=ACCENT_GOLD, weight="BOLD")
        r_head.move_to(r_card.get_top() + DOWN * 0.38)

        seq_demos = Group(
            make_card(5.1, 1.05, stroke_color=ACCENT_PURPLE, corner_radius=0.12),
            make_card(5.1, 1.05, stroke_color=ACCENT_GREEN, corner_radius=0.12),
        ).arrange(DOWN, buff=0.32).move_to([3.35, 0.35, 0])
        d1_t = cn_text("翻译序列：\n(translate to french,  english text,  french text)", font_size=15, color=TEXT_PRIMARY, max_width=4.75, align="center").move_to(seq_demos[0])
        d2_t = cn_text("问答序列：\n(reading passage,  question,  answer)", font_size=15, color=TEXT_PRIMARY, max_width=4.75, align="center").move_to(seq_demos[1])

        self.wait_until_line(3)
        self.play_synced(FadeIn(r_card, r_head), run_time=0.5)
        self.wait_until_line(4)
        self.play_synced(FadeIn(seq_demos[0], d1_t, seq_demos[1], d2_t, shift=UP * 0.12), run_time=0.9)

        self.wait_until_line(5)
        self.play_synced(FadeIn(chain_eq), run_time=0.75)
        self.wait_until_line(7)
        self.play_synced(FadeIn(equiv_badge), run_time=0.7)

        # Reveal Original Table 1 (Naturally occurring WebText translation demonstrations)
        self.wait_until_line(8)
        t1_frame = make_paper_frame(
            self.assets_dir / "table1_webtext_demos.png",
            caption="原论文 Table 1：WebText 真实网页中天然蕴含的双语互译示范",
            max_width=5.35,
            max_height=3.65,
            border_color=ACCENT_GOLD,
        ).move_to([3.35, 0.18, 0])

        self.play_synced(
            FadeOut(r_card, r_head, seq_demos, d1_t, d2_t),
            FadeIn(t1_frame, scale=0.96),
            run_time=0.9,
        )

        self.finish_sync()


# =============================================================================
# Scene 03: Why Causal Decoder-Only Beat Encoder-Only & Encoder-Decoder
# =============================================================================
class S03WhyDecoderOnlyWins(SyncedScene):
    seg_id = "s03_why_decoder_only_wins"
    chapter_tag = "03 / 08"
    section_title = "架构对决 · 单向 Decoder-only 胜出的三重结构红利"
    category_label = "核心直觉 · 架构对比"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Three side-by-side structural advantage pillars
        # Card 1: 100% Supervision Density (4x4 lower triangular causal mask + 100% targets)
        c1 = make_card(3.95, 4.78, stroke_color=ACCENT_BLUE).move_to([-4.22, 0.24, 0])
        h1 = cn_text("① 100% 词元监督密度", font_size=19, color=ACCENT_BLUE, weight="BOLD").move_to(c1.get_top() + DOWN * 0.38)

        grid = Group()
        sz = 0.36
        for r in range(4):
            for c in range(4):
                ok = c <= r
                sq = Square(
                    side_length=sz,
                    fill_color=ACCENT_BLUE if ok else "#1E293B",
                    fill_opacity=0.35 if ok else 0.25,
                    stroke_color=ACCENT_BLUE if ok else PANEL_BORDER,
                    stroke_width=1.3,
                ).move_to([c * sz, -r * sz, 0])
                grid.add(sq)
        grid.move_to([-4.22, 0.72, 0])
        b1_desc = cn_text(
            r"• 下三角掩码一次矩阵并行前向" + "\n" + r"• 每个位置同时预测下一词 ($100\%$)" + "\n" + r"• 远超 MLM 每步仅 $15\%$ 梯度效率",
            font_size=15, color=TEXT_PRIMARY, max_width=3.55,
        ).move_to([-4.22, -1.08, 0])

        # Card 2: 100% Unified Parameter Capacity
        c2 = make_card(3.95, 4.78, stroke_color=ACCENT_GOLD).move_to([0.0, 0.24, 0])
        h2 = cn_text("② 100% 参数满载复用", font_size=19, color=ACCENT_GOLD, weight="BOLD").move_to(c2.get_top() + DOWN * 0.38)

        split_bar = Group(
            make_card(1.55, 0.65, stroke_color=TEXT_MUTED, corner_radius=0.08),
            make_card(1.55, 0.65, stroke_color=TEXT_MUTED, corner_radius=0.08),
        ).arrange(RIGHT, buff=0.14).move_to([0.0, 1.12, 0])
        sb_t1 = cn_text("Enc 50%", font_size=14, color=TEXT_MUTED).move_to(split_bar[0])
        sb_t2 = cn_text("Dec 50%", font_size=14, color=TEXT_MUTED).move_to(split_bar[1])

        full_bar = make_card(3.24, 0.72, stroke_color=ACCENT_GOLD, stroke_width=2.4, corner_radius=0.08).move_to([0.0, 0.22, 0])
        fb_t = cn_text("Decoder-Only 100% 全参数共享", font_size=15, color=ACCENT_GOLD, weight="BOLD").move_to(full_bar)

        b2_desc = cn_text(
            "• 双塔架构将总参数预算一分为二\n• 单塔架构所有层权重同时处理\n  输入提示词与生成序列，容量最大",
            font_size=15, color=TEXT_PRIMARY, max_width=3.55,
        ).move_to([0.0, -1.08, 0])

        # Card 3: Causal Temporal Invariance & KV Cache Zero Recompute
        c3 = make_card(3.95, 4.78, stroke_color=ACCENT_GREEN).move_to([4.22, 0.24, 0])
        h3 = cn_text("③ 因果不变与 KV 缓存", font_size=19, color=ACCENT_GREEN, weight="BOLD").move_to(c3.get_top() + DOWN * 0.38)

        kv_eq = self.math_img(r"(k_t,\, v_t) = f(x_1,\dots,x_t)", height=0.38, color=ACCENT_GREEN, max_width=3.45).move_to([4.22, 1.12, 0])
        kv_slots = Group()
        for idx, (lbl_s, is_new) in enumerate([("KV₁", False), ("KV₂", False), ("KV₃", False), ("KV₄★", True)]):
            col = ACCENT_GOLD if is_new else ACCENT_GREEN
            bx = make_card(0.74, 0.62, stroke_color=col, stroke_width=2.2 if is_new else 1.5, corner_radius=0.08)
            tx = mono_text(lbl_s, font_size=13, color=col).move_to(bx)
            kv_slots.add(Group(bx, tx))
        kv_slots.arrange(RIGHT, buff=0.08).move_to([4.22, 0.22, 0])

        b3_desc = cn_text(
            r"• 历史 $k_t, v_t$ 不随未来新词而改变" + "\n• 长 Prompt 预填充一次永久缓存\n• 多轮对话与 Agent 循环零重算！",
            font_size=15, color=TEXT_PRIMARY, max_width=3.55,
        ).move_to([4.22, -1.08, 0])

        self.wait_until_line(2)
        self.play_synced(FadeIn(c1, h1, grid, b1_desc, shift=UP * 0.16), run_time=0.95)
        self.wait_until_line(4)
        self.play_synced(FadeIn(c2, h2, split_bar, sb_t1, sb_t2, full_bar, fb_t, b2_desc, shift=UP * 0.16), run_time=0.95)
        self.wait_until_line(6)
        self.play_synced(FadeIn(c3, h3, kv_eq, kv_slots, b3_desc, shift=UP * 0.16), run_time=0.95)

        self.finish_sync()


# =============================================================================
# Scene 04: Three Engineering Pillars — Byte-Level BPE, Pre-LN, and 1/sqrt(N)
# =============================================================================
class S04ByteBpeAndPreLn(SyncedScene):
    seg_id = "s04_byte_bpe_and_preln"
    chapter_tag = "04 / 08"
    section_title = r"定型现代大模型规范 · Byte-BPE、Pre-LN 与 $\frac{1}{\sqrt{N}}$ 残差缩放"
    category_label = "核心直觉 · 工程规范"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        # Left side: Original Table 2 (4 log-spaced model sizes up to 48 layers, 1542M) + 3 stacked engineering rows on right
        t2_frame = make_paper_frame(
            self.assets_dir / "table2_model_sizes.png",
            caption="原论文 Table 2：四个对数等距模型尺寸（最大 48 层、1542M 参数）",
            max_width=4.35,
            max_height=3.20,
            border_color=ACCENT_BLUE,
        ).move_to([-4.05, 0.82, 0])

        ctx_badge = make_badge(r"上下文窗口翻倍：$512 \to 1024$  |  词表：$50,257$", color=ACCENT_BLUE, font_size=15, max_width=4.45)
        ctx_badge.move_to([-4.05, -1.35, 0])

        self.play_synced(FadeIn(t2_frame), FadeIn(ctx_badge), run_time=0.85)

        rows = [
            (
                "① Byte-Level BPE（UTF-8 字节级子词切分）",
                r"退回 $256$ 个基础字节建表 + 禁止跨字符类别盲目合并 → 彻底消灭 `<UNK>`，无损覆盖多语言与代码",
                ACCENT_BLUE,
                1.72,
                1,
            ),
            (
                "② Pre-LN 前置层归一化（打通 48 层梯度主干）",
                r"$x_{l+1} = x_l + \mathrm{Sublayer}(\mathrm{LN}(x_l))$，并在顶层末尾补加全局 LayerNorm，消除深层训练崩溃",
                ACCENT_GOLD,
                0.22,
                4,
            ),
            (
                r"③ 残差深度缩放初始化 $\times \frac{1}{\sqrt{N}}$（抑制方差线性膨胀）",
                r"$N$ 层独立残差累加使方差膨胀 $N$ 倍；初始化时将残差出口矩阵乘以 $\frac{1}{\sqrt{N}}$，保持深层前向方差守恒",
                ACCENT_GREEN,
                -1.28,
                5,
            ),
        ]
        for head_s, desc_s, col, ry, trig in rows:
            self.wait_until_line(trig)
            rc = make_card(7.45, 1.28, stroke_color=col, corner_radius=0.14).move_to([2.42, ry, 0])
            rh = cn_text(head_s, font_size=18, color=col, weight="BOLD", max_width=7.0).move_to(rc.get_top() + DOWN * 0.34).align_to(rc.get_left() + RIGHT * 0.24, LEFT)
            rd = cn_text(desc_s, font_size=14, color=TEXT_PRIMARY, max_width=7.0).move_to(rc.get_center() + DOWN * 0.24).align_to(rc.get_left() + RIGHT * 0.24, LEFT)
            self.play_synced(FadeIn(Group(rc, rh, rd), shift=LEFT * 0.16), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 05: Original Table 3 Zero-Shot SOTA & Table 4 `TL;DR:` Prompt Discovery
# =============================================================================
class S05ZeroshotAndPromptTrigger(SyncedScene):
    seg_id = "s05_zeroshot_and_prompt_trigger"
    chapter_tag = "05 / 08"
    section_title = "原文精读 · Table 3 零样本突破与 Table 4 提示词激活实验"
    category_label = "原文图表 · 零样本涌现"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Top: Original Table 3 (Zero-shot SOTA on 7 of 8 LM benchmarks)
        t3_frame = make_paper_frame(
            self.assets_dir / "table3_zeroshot.png",
            caption="原论文 Table 3：零微调、零样本接触下，1542M 模型在 8 大基准中刷新 7 项 SOTA",
            max_width=11.5,
            max_height=1.75,
            border_color=ACCENT_BLUE,
        )
        t3_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)

        self.play_synced(FadeIn(t3_frame, shift=DOWN * 0.12), run_time=0.85)

        # Bottom Left: LAMBADA highlight card
        self.wait_until_line(2)
        lam_card = make_card(5.45, 2.08, stroke_color=ACCENT_BLUE).move_to([-3.35, -0.64, 0])
        lam_head = cn_text("LAMBADA 长程依赖推理突破", font_size=19, color=ACCENT_BLUE, weight="BOLD").move_to(lam_card.get_top() + DOWN * 0.34)
        lam_body = cn_text(
            r"• 需跨越 $\ge 50$ 词上下文预测句末关键实词" + "\n"
            + r"• 困惑度 PPL：$99.8 \to \mathbf{8.63}$（断崖式下降）" + "\n"
            + r"• 零样本准确率：$19.0\% \to \mathbf{63.24\%}$",
            font_size=15, color=TEXT_PRIMARY, max_width=5.0,
        ).move_to([-3.35, -0.82, 0])
        self.play_synced(FadeIn(lam_card, lam_head, lam_body, shift=UP * 0.15), run_time=0.85)

        # Bottom Right: Original Table 4 (`TL;DR:` Prompt Engineering origin!)
        self.wait_until_line(3)
        t4_frame = make_paper_frame(
            self.assets_dir / "table4_tldr_rouge.png",
            caption="原论文 Table 4：末尾追加 `TL;DR:` 提示词前后对比",
            max_width=4.65,
            max_height=1.50,
            border_color=ACCENT_GOLD,
        ).move_to([3.10, -0.64, 0])

        tldr_badge = make_badge(
            r"删去 `TL;DR:` 四个字符 → ROUGE 均分瞬间暴跌 $-6.4$ 分（Prompt 激活的定量铁证！）",
            color=ACCENT_GOLD, font_size=15, max_width=11.4,
        ).move_to([0.0, -2.18, 0])

        self.play_synced(FadeIn(t4_frame, shift=LEFT * 0.15), run_time=0.8)
        self.wait_until_line(5)
        self.play_synced(FadeIn(tldr_badge, scale=1.03), run_time=0.75)

        self.finish_sync()


# =============================================================================
# Scene 06: Original Figure 3 & Figure 4 — Log-Linear Scaling & Scaling Laws Eve
# =============================================================================
class S06LogLinearScaling(SyncedScene):
    seg_id = "s06_log_linear_scaling"
    chapter_tag = "06 / 08"
    section_title = "原文精读 · Figure 3–4 对数线性缩放与 Scaling Laws 前夜"
    category_label = "原文图表 · 规模效应"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        fig3_frame = make_paper_frame(
            self.assets_dir / "fig3_winograd.png",
            caption="原论文 Figure 3：Winograd 常识消歧随参数规模陡然跃升至 70.7%",
            max_width=5.45,
            max_height=3.65,
            border_color=ACCENT_BLUE,
        ).move_to([-3.35, 0.52, 0])

        fig4_frame = make_paper_frame(
            self.assets_dir / "fig4_webtext_scaling.png",
            caption="原论文 Figure 4：WebText 困惑度在对数参数坐标下呈笔直下降直线",
            max_width=5.45,
            max_height=3.65,
            border_color=ACCENT_GOLD,
        ).move_to([3.35, 0.52, 0])

        self.wait_until_line(1)
        self.play_synced(FadeIn(fig3_frame, shift=UP * 0.15), run_time=0.85)

        self.wait_until_line(3)
        self.play_synced(FadeIn(fig4_frame, shift=UP * 0.15), run_time=0.85)

        self.wait_until_line(5)
        underfit_badge = make_badge(
            r"历史性论断：$1.5\mathrm{B}$ 最大模型依然欠拟合 $40\mathrm{GB}$ WebText · 对数直线毫无饱和 → 直接点燃 Scaling Laws 与 $175\mathrm{B}$ GPT-3",
            color=ACCENT_GREEN, font_size=15, max_width=12.3,
        ).move_to([0, -1.96, 0])
        self.play_synced(FadeIn(underfit_badge, shift=UP * 0.12), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 07: Critical Review — Zero-Shot Emergence Threshold & The Alignment Gap
# =============================================================================
class S07CritiqueAndAlignmentGap(SyncedScene):
    seg_id = "s07_critique_and_alignment_gap"
    chapter_tag = "07 / 08"
    section_title = "批判性复盘 · 规模涌现门槛与“只会续写”的意图对齐鸿沟"
    category_label = "批判复盘 · 关键瓶颈"
    style_color = ACCENT_CORAL

    def construct(self):
        self.add_header()

        # Left Card: Scale threshold before Few-Shot Emergence
        l_card = make_card(5.85, 4.75, stroke_color=ACCENT_ORANGE).move_to([-3.25, 0.24, 0])
        l_head = cn_text("短板一：1.5B 尚未跨过复杂任务涌现阈值", font_size=19, color=ACCENT_ORANGE, weight="BOLD", max_width=5.4)
        l_head.move_to(l_card.get_top() + DOWN * 0.40)

        l_items = Group(
            cn_text(r"• Natural Questions 开放问答：零样本准确率仅 $4.1\%$", font_size=16, color=TEXT_PRIMARY, max_width=5.3),
            cn_text(r"• WMT-14 英法零样本翻译：仅 $5$ BLEU（不及词典基线）", font_size=16, color=ACCENT_CORAL, max_width=5.3),
            cn_text("• 根本原因：复杂上下文学习（In-Context Learning）具有\n  显著的规模相变门槛，直到百亿至千亿参数才全面爆发", font_size=15, color=TEXT_SECONDARY, max_width=5.3),
            make_badge(r"次年 GPT-3 ($175\mathrm{B}$)：放大 $100\times$ 后正式解锁 Few-Shot 涌现", color=ACCENT_BLUE, font_size=14, max_width=5.35),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to([-3.25, -0.10, 0])

        self.play_synced(FadeIn(l_card, l_head), run_time=0.6)
        self.wait_until_line(1)
        self.play_synced(LaggedStart(*[FadeIn(it, shift=UP * 0.1) for it in l_items], lag_ratio=0.22), run_time=1.1)

        # Right Card: Next-Token Continuation != Following Human Intent + Snowball Error
        r_card = make_card(6.00, 4.75, stroke_color=ACCENT_CORAL).move_to([3.20, 0.24, 0])
        r_head = cn_text("短板二：分布续写 ≠ 遵循人类指令意图", font_size=19, color=ACCENT_CORAL, weight="BOLD", max_width=5.5)
        r_head.move_to(r_card.get_top() + DOWN * 0.40)

        box_in = make_card(5.3, 0.72, stroke_color=ACCENT_BLUE, corner_radius=0.10).move_to([3.20, 1.22, 0])
        txt_in = cn_text("用户输入：“问题 1：请解释什么是注意力机制？”", font_size=15, color=ACCENT_BLUE, max_width=5.0).move_to(box_in)

        box_raw = make_card(5.3, 0.88, stroke_color=ACCENT_CORAL, corner_radius=0.10).move_to([3.20, 0.20, 0])
        txt_raw = cn_text("纯预训练基座续写：“问题 2：请解释什么是残差连接？\n问题 3：请推导反向传播……”（模仿网页试卷而非作答！）", font_size=14, color=ACCENT_CORAL, max_width=5.0).move_to(box_raw)

        err_note = cn_text(
            r"• 自回归累积误差：一旦某步采样偏航，错误即锁定进前缀 $x_{<t}$" + "\n"
            + "• 破局方向：必须引入 SFT 指令微调 + RLHF / DPO 偏好对齐！",
            font_size=15, color=ACCENT_GREEN, max_width=5.4,
        ).move_to([3.20, -1.25, 0])

        self.wait_until_line(3)
        self.play_synced(FadeIn(r_card, r_head, box_in, txt_in), run_time=0.75)
        self.wait_until_line(4)
        self.play_synced(FadeIn(box_raw, txt_raw, shift=DOWN * 0.12), run_time=0.8)
        self.wait_until_line(5)
        self.play_synced(FadeIn(err_note), run_time=0.7)

        self.finish_sync()


# =============================================================================
# Scene 08: Causal Evolution Chain — Base LLM -> Alignment -> Reasoning Agents
# =============================================================================
class S08FromGpt2ToModernAgents(SyncedScene):
    seg_id = "s08_from_gpt2_to_modern_agents"
    chapter_tag = "08 / 08"
    section_title = "历史脉络 · 从自回归基座到指令对齐、长思维链与智能体"
    category_label = "历史脉络 · 统一智能基座"
    style_color = ACCENT_GREEN

    def construct(self):
        self.add_header()

        eq_top = self.math_img(
            r"\text{Universal Engine:}\quad x_{t} \sim P_\theta\!\left(x_t \;\middle|\; x_1, x_2, \dots, x_{t-1}\right)",
            height=0.58, color=ACCENT_GOLD, max_width=9.5,
        ).move_to([0, 2.24, 0])
        self.play_synced(FadeIn(eq_top), run_time=0.8)

        stages = [
            (
                "Stage 1 · 预训练基座扩张",
                "GPT-2 → GPT-3 / Llama / DeepSeek",
                "万亿词元自回归预训练\n习得世界知识、语法逻辑\n与少样本上下文学习能力",
                ACCENT_BLUE,
                -4.25,
                1,
            ),
            (
                "Stage 2 · 后训练意图对齐",
                "SFT + RLHF / DPO",
                "从“盲目续写网页分布”\n塑造成遵循复杂人类指令、\n诚实可靠的交互助手",
                ACCENT_PURPLE,
                0.0,
                2,
            ),
            (
                "Stage 3 · 推理与智能体闭环",
                "CoT / RL Reasoning / ReAct Agent",
                "将预测词元拓展为思维链、\n代码工具调用与环境观察\n跃迁为自主解决问题的 Agent",
                ACCENT_GREEN,
                4.25,
                3,
            ),
        ]

        cards = []
        for idx, (st_title, st_sub, st_desc, col, xpos, trig) in enumerate(stages):
            self.wait_until_line(trig)
            c = make_card(3.88, 2.82, stroke_color=col, stroke_width=2.3).move_to([xpos, -0.02, 0])
            t1 = cn_text(st_title, font_size=18, color=col, weight="BOLD", max_width=3.55).move_to(c.get_top() + DOWN * 0.40)
            t2 = mono_text(st_sub, font_size=13, color=TEXT_MUTED, max_width=3.55).next_to(t1, DOWN, buff=0.16)
            t3 = cn_text(st_desc, font_size=15, color=TEXT_PRIMARY, max_width=3.55, align="center").next_to(t2, DOWN, buff=0.22)
            anims = [FadeIn(c, t1, t2, t3, shift=UP * 0.16)]
            if idx > 0:
                arr = Arrow(cards[-1].get_right(), c.get_left(), buff=0.06, color=ACCENT_GOLD, stroke_width=2.8, max_tip_length_to_length_ratio=0.35)
                anims.append(GrowArrow(arr))
            cards.append(c)
            self.play_synced(*anims, run_time=0.85)

        self.wait_until_line(5)
        closing = make_badge(
            "大道至简：剥离繁复的任务定制外壳，让纯粹的因果自回归与规模法则去涌现通用智能",
            color=ACCENT_GOLD, font_size=16, max_width=12.3,
        ).move_to([0, -2.02, 0])
        self.play_synced(FadeIn(closing, shift=UP * 0.12), run_time=0.8)

        self.finish_sync()
