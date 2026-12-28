#!/usr/bin/env python3
"""
Episode 002 — BERT: Pre-training of Deep Bidirectional Transformers (Devlin et al., 2018)
8-Scene Public-Shareable Explainer Video with True LaTeX Subtitles/UI and Zero-Overlap Layouts.
"""

import numpy as np
from manim import (
    VGroup,
    Group,
    Text,
    Line,
    Arrow,
    Circle,
    Dot,
    Rectangle,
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
# Scene 01: Intro — From Transformer Encoder to Deep Bidirectional Pre-training
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 08"
    section_title = "双向表征革命 · 为什么深度双向曾是未解死结？"
    category_label = "核心直觉 · 编码器分支"
    style_color = ACCENT_PURPLE

    def construct(self):
        top_rule = Line([-6.5, 3.45, 0], [6.5, 3.45, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge("NAACL 2019 Best Long Paper · 双向编码器奠基", color=ACCENT_PURPLE, font_size=18)
        venue_badge.move_to([0, 2.82, 0])

        main_title = Text(
            "BERT: Deep Bidirectional Transformers",
            font="Noto Sans CJK SC",
            font_size=46,
            weight="BOLD",
            color=TEXT_PRIMARY,
        ).move_to([0, 1.94, 0])

        sub_meta = cn_text(
            "Devlin, Chang, Lee & Toutanova  ·  Google AI Language  ·  arXiv:1810.04805",
            font_size=19,
            color=ACCENT_BLUE,
        ).next_to(main_title, DOWN, buff=0.20)

        self.play_synced(FadeIn(top_rule), FadeIn(venue_badge, shift=DOWN * 0.15), run_time=0.6)
        self.play_synced(Write(main_title), FadeIn(sub_meta, shift=UP * 0.12), run_time=1.1)

        # Mini architectural extraction diagram: Transformer -> Keep Left Bidirectional Encoder!
        self.wait_until_line(2)
        enc_box = make_card(3.6, 0.95, stroke_color=ACCENT_PURPLE, stroke_width=2.6).move_to([-2.35, 0.35, 0])
        enc_txt = cn_text("保留左侧 Encoder 堆叠\n全局双向 Self-Attention", font_size=17, color=ACCENT_PURPLE, weight="BOLD", align="center").move_to(enc_box)

        dec_box = make_card(3.6, 0.95, stroke_color= PANEL_BORDER, fill_opacity=0.35).move_to([2.35, 0.35, 0])
        dec_txt = cn_text("舍弃右侧 Decoder 堆叠\n（移除单向因果掩码）", font_size=16, color=TEXT_MUTED, align="center").move_to(dec_box)
        cross_x = Line(dec_box.get_corner( UP + LEFT ) + [0.2, -0.15, 0], dec_box.get_corner( DOWN + RIGHT ) + [-0.2, 0.15, 0], color=ACCENT_CORAL, stroke_width=2.5)

        arch_grp = Group(enc_box, enc_txt, dec_box, dec_txt, cross_x)
        self.play_synced(FadeIn(arch_grp, shift=UP * 0.12), run_time=0.9)

        # Dock title & arch bar upward and reveal 3 core questions
        self.wait_until_line(3)
        title_grp = Group(venue_badge, main_title, sub_meta)
        self.play_synced(
            FadeOut(top_rule),
            title_grp.animate.scale(0.68).move_to([0, 3.05, 0]),
            arch_grp.animate.scale(0.82).move_to([0, 1.50, 0]),
            run_time=0.85,
        )

        q_specs = [
            ("01", "双向信息泄漏悖论", "为什么多层双向注意力\n会让词元跨层“偷看自己”？", ACCENT_CORAL, 4),
            ("02", "MLM 与三态掩码博弈", r"$15\%$ 掩码为何还要细分" + "\n" + r"$80\%\text{--}10\%\text{--}10\%$ 随机扰动？", ACCENT_GOLD, 5),
            ("03", "理解霸主与现代生态位", r"横扫 $11$ 项榜单后为何让出生成主干" + "\n却统治 RAG 检索与多模态？", ACCENT_GREEN, 6),
        ]
        xs = [-4.22, 0.0, 4.22]
        for x_pos, (num, qt, qd, col, trig) in zip(xs, q_specs):
            self.wait_until_line(trig)
            c = make_card(3.92, 2.42, stroke_color=col).move_to([x_pos, -0.78, 0])
            n_m = mono_text(num, font_size=25, color=col).move_to(c.get_top() + DOWN * 0.38 + LEFT * 1.42)
            qt_m = cn_text(qt, font_size=20, color=TEXT_PRIMARY, weight="BOLD", max_width=3.52).move_to(c.get_center() + UP * 0.22)
            qd_m = cn_text(qd, font_size=16, color=TEXT_SECONDARY, max_width=3.52, align="center").move_to(c.get_center() + DOWN * 0.56)
            self.play_synced(FadeIn(Group(c, n_m, qt_m, qd_m), shift=UP * 0.20), run_time=0.75)

        self.finish_sync()


# =============================================================================
# Scene 02: The See-Itself Leakage Paradox + Original Figure 3
# =============================================================================
class S02LeakageParadox(SyncedScene):
    seg_id = "s02_leakage_paradox"
    chapter_tag = "02 / 08"
    section_title = "双向信息泄漏悖论 · 为什么多层网络会“看见自己”？"
    category_label = "核心直觉 · 第一性原理"
    style_color = ACCENT_PURPLE

    def construct(self):
        self.add_header()

        # Left Panel: 3-level animated graph proving 2-hop self-leakage
        l_card = make_card(5.95, 4.88, stroke_color=ACCENT_CORAL).move_to([-3.22, 0.24, 0])
        l_head = cn_text("多层双向语言模型 · 跨层回流悖论", font_size=21, color=ACCENT_CORAL, weight="BOLD")
        l_head.move_to(l_card.get_top() + DOWN * 0.38)

        # Right Panel: Polysemy intuition -> Original Figure 3 (BERT vs GPT vs ELMo)
        r_card = make_card(5.95, 4.88, stroke_color=ACCENT_PURPLE).move_to([3.22, 0.24, 0])
        r_head = cn_text("双向上下文的必要性与早期妥协", font_size=21, color=ACCENT_PURPLE, weight="BOLD")
        r_head.move_to(r_card.get_top() + DOWN * 0.38)

        self.play_synced(FadeIn(l_card, l_head, r_card, r_head), run_time=0.8)

        # Show polysemy example ("bank") on right first (lines 0..2)
        ex1 = make_card(5.2, 0.92, stroke_color=ACCENT_BLUE, corner_radius=0.12).move_to([3.22, 1.05, 0])
        ex1_t = cn_text("语境 A：漫步在清澈的 [bank] 河岸边 ← 需看右侧", font_size=16, color=ACCENT_BLUE, max_width=4.85).move_to(ex1)
        ex2 = make_card(5.2, 0.92, stroke_color=ACCENT_GOLD, corner_radius=0.12).move_to([3.22, -0.08, 0])
        ex2_t = cn_text("语境 B：去街角的 [bank] 办理存款利率 ← 需看右侧", font_size=16, color=ACCENT_GOLD, max_width=4.85).move_to(ex2)
        gpt_lim = cn_text("单向模型 (GPT-1)：位置 bank 只能看左侧，错失后文消歧线索！", font_size=15, color=ACCENT_CORAL, max_width=5.2).move_to([3.22, -1.15, 0])

        self.wait_until_line(1)
        self.play_synced(FadeIn(ex1, ex1_t, ex2, ex2_t, shift=UP * 0.12), run_time=0.85)
        self.wait_until_line(2)
        self.play_synced(FadeIn(gpt_lim), run_time=0.6)

        # Build 3x3 layer nodes on left panel (L0 inputs, L1 hidden, L2 output)
        self.wait_until_line(4)
        xs = [-4.90, -3.22, -1.54]
        ys = [-1.18, 0.12, 1.42]  # L0, L1, L2
        grid_nodes = {}
        nodes_grp = Group()
        bg_edges = VGroup()

        labels_map = {
            (0, 0): r"x_1", (0, 1): r"x_2", (0, 2): r"x_3",
            (1, 0): r"h_1^{(1)}", (1, 1): r"h_2^{(1)}", (1, 2): r"h_3^{(1)}",
            (2, 0): r"h_1^{(2)}", (2, 1): r"h_2^{(2)}", (2, 2): r"h_3^{(2)}",
        }
        for lv in range(3):
            for col in range(3):
                is_target = (col == 1 and lv in (0, 2))
                c_col = ACCENT_GOLD if is_target else PANEL_BORDER
                box = RoundedRectangle(
                    corner_radius=0.10, width=0.92, height=0.58,
                    fill_color="#1D283A", fill_opacity=1.0,
                    stroke_color=c_col, stroke_width=2.4 if is_target else 1.6,
                ).move_to([xs[col], ys[lv], 0])
                tex = self.math_img(labels_map[(lv, col)], height=0.30 if lv > 0 else 0.23, color=ACCENT_GOLD if is_target else TEXT_PRIMARY).move_to(box)
                grid_nodes[(lv, col)] = box
                nodes_grp.add(Group(box, tex))

        for lv in range(2):
            for c1 in range(3):
                for c2 in range(3):
                    bg_edges.add(
                        Line(
                            grid_nodes[(lv, c1)].get_top(),
                            grid_nodes[(lv + 1, c2)].get_bottom(),
                            stroke_width=1.1, color=PANEL_BORDER, stroke_opacity=0.45,
                        )
                    )

        self.play_synced(Create(bg_edges), FadeIn(nodes_grp), run_time=0.9)

        # Hop 1: x_2 -> h_1^(1) and h_3^(1)
        self.wait_until_line(5)
        hop1_l = Arrow(grid_nodes[(0, 1)].get_top(), grid_nodes[(1, 0)].get_bottom(), buff=0.05, color=ACCENT_ORANGE, stroke_width=3.4, max_tip_length_to_length_ratio=0.2)
        hop1_r = Arrow(grid_nodes[(0, 1)].get_top(), grid_nodes[(1, 2)].get_bottom(), buff=0.05, color=ACCENT_ORANGE, stroke_width=3.4, max_tip_length_to_length_ratio=0.2)
        self.play_synced(
            GrowArrow(hop1_l), GrowArrow(hop1_r),
            grid_nodes[(1, 0)].animate.set_stroke(ACCENT_ORANGE, width=2.8),
            grid_nodes[(1, 2)].animate.set_stroke(ACCENT_ORANGE, width=2.8),
            run_time=0.85,
        )

        # Hop 2: h_1^(1) -> h_2^(2) and h_3^(1) -> h_2^(2) (Self-leakage!)
        self.wait_until_line(6)
        hop2_l = Arrow(grid_nodes[(1, 0)].get_top(), grid_nodes[(2, 1)].get_bottom(), buff=0.05, color=ACCENT_CORAL, stroke_width=3.8, max_tip_length_to_length_ratio=0.2)
        hop2_r = Arrow(grid_nodes[(1, 2)].get_top(), grid_nodes[(2, 1)].get_bottom(), buff=0.05, color=ACCENT_CORAL, stroke_width=3.8, max_tip_length_to_length_ratio=0.2)
        leak_badge = make_badge(r"$x_2$ 跨两层直接回流至 $h_2^{(2)}$ ⇒ 恒等作弊，损失 $\to 0$！", color=ACCENT_CORAL, font_size=15, max_width=5.55)
        leak_badge.move_to([-3.22, -1.85, 0])

        self.play_synced(
            GrowArrow(hop2_l), GrowArrow(hop2_r),
            grid_nodes[(2, 1)].animate.set_stroke(ACCENT_CORAL, width=3.6).set_fill("#3B1922", opacity=1.0),
            run_time=0.9,
        )
        self.wait_until_line(8)
        self.play_synced(FadeIn(leak_badge, shift=UP * 0.1), run_time=0.65)

        # Transition right panel to Original BERT Figure 3 (BERT vs GPT vs ELMo)
        self.wait_until_line(9)
        fig3_frame = make_paper_frame(
            self.assets_dir / "fig3_arch_comparison.png",
            caption="原论文 Figure 3：深度双向 BERT vs 单向 GPT vs 浅层双单向拼接 ELMo",
            max_width=5.55,
            max_height=2.35,
            border_color=ACCENT_PURPLE,
        ).move_to([3.22, 0.58, 0])
        elmo_note = cn_text(
            r"ELMo 仅在顶层浅层拼接 $[\overrightarrow{h}_t;\, \overleftarrow{h}_t]$，中间层左右从未交叉；" + "\n唯有 BERT 在每一层内部实现左右上下文深度融合！",
            font_size=15, color=ACCENT_GREEN, max_width=5.35, align="center",
        ).move_to([3.22, -1.48, 0])

        self.play_synced(
            FadeOut(ex1, ex1_t, ex2, ex2_t, gpt_lim),
            FadeIn(fig3_frame, scale=0.96),
            FadeIn(elmo_note),
            run_time=0.95,
        )

        self.finish_sync()


# =============================================================================
# Scene 03: MLM & The 80-10-10 Game-Theoretic Masking Strategy
# =============================================================================
class S03MlmMechanism(SyncedScene):
    seg_id = "s03_mlm_80_10_10"
    chapter_tag = "03 / 08"
    section_title = r"MLM 与 $80\text{--}10\text{--}10$ 策略 · 消除预训练与微调鸿沟"
    category_label = "核心直觉 · 第一性原理"
    style_color = ACCENT_PURPLE

    def construct(self):
        self.add_header()

        mlm_eq = self.math_img(
            r"\mathcal{L}_{\mathrm{MLM}}(\theta) = -\sum_{i \in \mathcal{M}} \log P_\theta\!\left(x_i \;\middle|\; \tilde{\mathbf{x}}\right) \qquad (|\mathcal{M}| = 15\%\ \text{tokens})",
            height=0.68, color=TEXT_PRIMARY, max_width=11.5,
        ).move_to([0, 2.38, 0])
        self.play_synced(FadeIn(mlm_eq), run_time=0.8)

        # Cloze token strip at y = 1.25
        words = ["[CLS]", "the", "man", "went", "to", "store", "[SEP]"]
        tok_xs = np.linspace(-5.1, 5.1, len(words))
        tok_cards = Group()
        for idx, (wx, w) in enumerate(zip(tok_xs, words)):
            is_masked = (idx == 5)
            col = ACCENT_GOLD if is_masked else ACCENT_BLUE
            b = make_card(1.42, 0.66, stroke_color=col, stroke_width=2.4 if is_masked else 1.5, corner_radius=0.10).move_to([wx, 1.25, 0])
            t = mono_text(w, font_size=17, color=col if is_masked else TEXT_PRIMARY).move_to(b)
            tok_cards.add(Group(b, t))

        self.wait_until_line(1)
        self.play_synced(FadeIn(tok_cards, shift=UP * 0.12), run_time=0.8)

        # Physically replace "store" with "[MASK]" + target prediction badge
        mask_b = make_card(1.42, 0.66, fill_color="#33260D", stroke_color=ACCENT_GOLD, stroke_width=2.8, corner_radius=0.10).move_to([tok_xs[5], 1.25, 0])
        mask_t = mono_text("[MASK]", font_size=16, color=ACCENT_GOLD).move_to(mask_b)
        mask_rep = Group(mask_b, mask_t)
        self.wait_until_line(2)
        self.play_synced(FadeOut(tok_cards[5]), FadeIn(mask_rep, scale=1.06), run_time=0.7)

        # Bottom Left Card: The 100% [MASK] Mismatch Trap
        self.wait_until_line(3)
        mismatch_card = make_card(5.55, 2.95, stroke_color=ACCENT_CORAL).move_to([-3.40, -0.82, 0])
        m_head = cn_text("陷阱：若 100% 替换为 [MASK]", font_size=19, color=ACCENT_CORAL, weight="BOLD")
        m_head.move_to(mismatch_card.get_top() + DOWN * 0.36)
        m_bullets = Group(
            cn_text("• 预训练阶段：只对 [MASK] 位置计算预测损失", font_size=16, color=TEXT_PRIMARY, max_width=5.0),
            cn_text("• 下游微调阶段：真实句子里出现 0 个 [MASK]！", font_size=16, color=ACCENT_CORAL, max_width=5.0),
            cn_text("• 严重后果：预训练与微调输入分布割裂，\n  非掩码词元的深层表征产生惰性退化", font_size=15, color=TEXT_SECONDARY, max_width=5.0),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([-3.40, -0.98, 0])

        self.play_synced(FadeIn(mismatch_card, m_head), run_time=0.5)
        self.wait_until_line(4)
        self.play_synced(LaggedStart(*[FadeIn(b, shift=RIGHT * 0.12) for b in m_bullets], lag_ratio=0.25), run_time=1.0)

        # Bottom Right Card: The 80-10-10 Three-State Game
        self.wait_until_line(6)
        strat_card = make_card(6.55, 2.95, stroke_color=ACCENT_GREEN).move_to([2.92, -0.82, 0])
        s_head = cn_text(r"破局：对 $15\%$ 选中词元的 $80\text{--}10\text{--}10$ 混合扰动", font_size=19, color=ACCENT_GREEN, weight="BOLD", max_width=6.1)
        s_head.move_to(strat_card.get_top() + DOWN * 0.36)
        self.play_synced(FadeIn(strat_card, s_head), run_time=0.55)

        bars_data = [
            (r"$80\% \to$ [MASK]", "went to [MASK] · 核心上下文完形推理", 1.35, ACCENT_BLUE, -0.22, 7),
            (r"$10\% \to$ 随机假词", "went to apple  · 强迫上下文纠错校验", 0.45, ACCENT_ORANGE, -0.88, 8),
            (r"$10\% \to$ 保持原词", "went to store  · 对齐真实无掩码输入", 0.45, ACCENT_GREEN, -1.54, 9),
        ]
        for tag_s, desc_s, bar_w, col, ry, trig in bars_data:
            self.wait_until_line(trig)
            t_lbl = cn_text(tag_s, font_size=15, color=col, weight="BOLD").move_to([0.65, ry, 0]).align_to([-0.12, 0, 0], LEFT)
            bar = RoundedRectangle(corner_radius=0.06, width=bar_w, height=0.26, fill_color=col, fill_opacity=0.35, stroke_color=col, stroke_width=1.6)
            bar.move_to([2.05, ry, 0]).align_to([1.68, 0, 0], LEFT)
            d_lbl = cn_text(desc_s, font_size=14, color=TEXT_PRIMARY, max_width=3.85).move_to([4.15, ry, 0])
            d_lbl.align_to([1.68 + bar_w + 0.14, 0, 0], LEFT)
            self.play_synced(FadeIn(t_lbl, bar, d_lbl, shift=UP * 0.08), run_time=0.65)

        self.wait_until_line(10)
        game_badge = make_badge("博弈奇效：模型不知哪个正常词是 10% 假词 ⇒ 被迫对全句每个词认真编码！", color=ACCENT_GOLD, font_size=14, max_width=6.25)
        game_badge.move_to([2.92, -2.04, 0])
        self.play_synced(FadeIn(game_badge), run_time=0.7)

        self.finish_sync()


# =============================================================================
# Scene 04: Original Figure 2 & Figure 1 — Unified Input & Fine-Tuning Interface
# =============================================================================
class S04InputAndUnifiedInterface(SyncedScene):
    seg_id = "s04_input_and_unified_finetune"
    chapter_tag = "04 / 08"
    section_title = "原文精读 · Figure 1 与 Figure 2 统一多任务接口"
    category_label = "原文图表 · 架构拆解"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Phase 1: Original Figure 2 (Tri-part Input Representation)
        fig2_frame = make_paper_frame(
            self.assets_dir / "fig2_input_embeddings.png",
            caption="原论文 Figure 2：词元嵌入 + 句段嵌入 + 位置嵌入 三合一逐元素相加",
            max_width=11.2,
            max_height=2.35,
            border_color=ACCENT_BLUE,
        ).move_to([0, 1.52, 0])

        in_eq = self.math_img(
            r"\mathbf{E}_{\mathrm{input}}(i) = \mathbf{E}_{\mathrm{token}}(i) + \mathbf{E}_{\mathrm{segment}}(A/B) + \mathbf{E}_{\mathrm{position}}(i)",
            height=0.46, color=ACCENT_GOLD, max_width=9.5,
        ).move_to([0, -0.25, 0])

        c_cls = make_card(5.85, 1.32, stroke_color=ACCENT_PURPLE).move_to([-3.15, -1.48, 0])
        t_cls = cn_text(
            "特殊聚合词元 [CLS]\n无特定词汇偏置，顶层隐向量 $C \\in \\mathbb{R}^H$ 无偏汇聚整句/句对全局语义",
            font_size=15, color=TEXT_PRIMARY, math_color=ACCENT_PURPLE, max_width=5.45, align="center",
        ).move_to(c_cls)

        c_sep = make_card(5.85, 1.32, stroke_color=ACCENT_GREEN).move_to([3.15, -1.48, 0])
        t_sep = cn_text(
            "分隔词元 [SEP] + 句段嵌入 $E_A / E_B$\n将“问题 + 段落”或“前提 + 假设”打包进单塔，自注意力天然跨句双向对齐",
            font_size=15, color=TEXT_PRIMARY, math_color=ACCENT_GREEN, max_width=5.45, align="center",
        ).move_to(c_sep)

        self.play_synced(FadeIn(fig2_frame, shift=DOWN * 0.12), run_time=0.85)
        self.wait_until_line(2)
        self.play_synced(FadeIn(in_eq), run_time=0.65)
        self.wait_until_line(3)
        self.play_synced(FadeIn(c_cls, t_cls), FadeIn(c_sep, t_sep), run_time=0.85)

        # Phase 2: Transition to Original Figure 1 (Unified Pre-training -> Fine-tuning)
        self.wait_until_line(5)
        fig1_frame = make_paper_frame(
            self.assets_dir / "fig1_pretrain_finetune.png",
            caption="原论文 Figure 1：同一套预训练编码器骨干，仅换顶层轻量线性头即可迁移全部下游任务",
            max_width=7.55,
            max_height=4.35,
            border_color=ACCENT_GOLD,
        ).move_to([-2.38, 0.22, 0])

        heads_specs = [
            ("① 单句 / 句对分类 (MNLI, SST-2)", r"取顶层 [CLS] 向量：$P = \mathrm{softmax}(C W^T)$", ACCENT_PURPLE),
            ("② 抽取式阅读理解 (SQuAD)", r"段落词元 $T_i$ 预测起止跨度：$P_{\mathrm{start}}(i),\, P_{\mathrm{end}}(j)$", ACCENT_BLUE),
            ("③ 序列标注 & 共享度 (NER)", r"逐词元 $T_i$ 线性分类 · 共享接近 $100\%$ 骨干参数", ACCENT_GREEN),
        ]
        h_cards = Group()
        for h_title, h_desc, col in heads_specs:
            hc = make_card(4.45, 1.32, stroke_color=col, corner_radius=0.14)
            ht = cn_text(h_title, font_size=17, color=col, weight="BOLD", max_width=4.1).move_to(hc.get_top() + DOWN * 0.34)
            hd = cn_text(h_desc, font_size=14, color=TEXT_PRIMARY, max_width=4.1, align="center").move_to(hc.get_center() + DOWN * 0.22)
            h_cards.add(Group(hc, ht, hd))
        h_cards.arrange(DOWN, buff=0.24).move_to([3.95, 0.24, 0])

        self.play_synced(
            FadeOut(fig2_frame, in_eq, c_cls, t_cls, c_sep, t_sep),
            FadeIn(fig1_frame, shift=RIGHT * 0.15),
            run_time=0.9,
        )
        self.wait_until_line(7)
        self.play_synced(LaggedStart(*[FadeIn(hc, shift=LEFT * 0.15) for hc in h_cards], lag_ratio=0.22), run_time=1.0)

        self.finish_sync()


# =============================================================================
# Scene 05: Original Table 1 GLUE Dominance & Small-Dataset Scaling Law
# =============================================================================
class S05ScaleAndGlue(SyncedScene):
    seg_id = "s05_model_scale_and_glue"
    chapter_tag = "05 / 08"
    section_title = "原文精读 · Table 1 横扫榜单与规模效应初现"
    category_label = "原文图表 · 实证统治力"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        t1_frame = make_paper_frame(
            self.assets_dir / "table1_glue.png",
            caption="原论文 Table 1：GLUE 权威评测集测试结果（单模型单任务对比）",
            max_width=11.8,
            max_height=2.45,
            border_color=ACCENT_GOLD,
        ).move_to([0, 1.56, 0])
        t1_img = t1_frame[1]

        self.play_synced(FadeIn(t1_frame, shift=DOWN * 0.12), run_time=0.85)

        # Highlight BERT_BASE and BERT_LARGE bottom rows on Table 1
        self.wait_until_line(3)
        bert_hl = RoundedRectangle(
            corner_radius=0.06, width=t1_img.width * 0.98, height=t1_img.height * 0.30,
            stroke_color=ACCENT_GOLD, stroke_width=2.8, fill_color=ACCENT_GOLD, fill_opacity=0.14,
        ).move_to([t1_img.get_center()[0], t1_img.get_bottom()[1] + t1_img.height * 0.17, 0])
        self.play_synced(Create(bert_hl), run_time=0.65)

        cards_specs = [
            (
                r"$\mathrm{BERT}_{\mathrm{BASE}}$ ($110\mathrm{M}$)",
                r"$L=12,\, H=768,\, A=12$",
                r"参数量严格对齐 GPT-1" + "\n" + r"GLUE 均分 $75.1 \to 79.6$ ($+4.5$)",
                ACCENT_BLUE,
                -4.20,
                3,
            ),
            (
                r"$\mathrm{BERT}_{\mathrm{LARGE}}$ ($340\mathrm{M}$)",
                r"$L=24,\, H=1024,\, A=16$",
                r"GLUE 均分冲上 $82.1$ ($+7.0$)" + "\nSQuAD 首次单模型超越人类水平",
                ACCENT_GOLD,
                0.0,
                4,
            ),
            (
                "5.2 节历史性规模法则",
                "打破“大模型小数据必过拟合”",
                r"只要预训练充分，仅 $3.5\mathrm{k}$ 样本的" + "\nMRPC 放大三倍参数依然稳步涨分",
                ACCENT_GREEN,
                4.20,
                6,
            ),
        ]
        for head_s, spec_s, body_s, col, xpos, trig in cards_specs:
            self.wait_until_line(trig)
            c = make_card(3.92, 2.25, stroke_color=col).move_to([xpos, -1.12, 0])
            h_m = cn_text(head_s, font_size=19, color=col, weight="BOLD", max_width=3.55).move_to(c.get_top() + DOWN * 0.36)
            s_m = cn_text(spec_s, font_size=14, color=TEXT_MUTED, max_width=3.55).next_to(h_m, DOWN, buff=0.14)
            b_m = cn_text(body_s, font_size=15, color=TEXT_PRIMARY, max_width=3.55, align="center").move_to(c.get_center() + DOWN * 0.44)
            self.play_synced(FadeIn(Group(c, h_m, s_m, b_m), shift=UP * 0.16), run_time=0.75)

        self.finish_sync()


# =============================================================================
# Scene 06: Original Table 5, Figure 5 & Table 8 Ablation Evidence
# =============================================================================
class S06AblationsDeepDive(SyncedScene):
    seg_id = "s06_ablations_deep_dive"
    chapter_tag = "06 / 08"
    section_title = "原文精读 · Table 5、Figure 5 与 Table 8 消融铁证"
    category_label = "原文图表 · 消融实验"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        # Phase 1: Table 5 (Bidirectional MLM vs Unidirectional LTR)
        t5_frame = make_paper_frame(
            self.assets_dir / "table5_ablation_tasks.png",
            caption="原论文 Table 5：相同算力与语料下，双向 MLM 对比单向 LTR 预训练消融",
            max_width=6.35,
            max_height=3.65,
            border_color=ACCENT_BLUE,
        ).move_to([-2.95, 0.35, 0])

        p1_card = make_card(5.85, 3.85, stroke_color=ACCENT_CORAL).move_to([3.25, 0.35, 0])
        p1_head = cn_text("铁证一：深度双向 vs 单向自回归", font_size=20, color=ACCENT_CORAL, weight="BOLD")
        p1_head.move_to(p1_card.get_top() + DOWN * 0.40)
        p1_items = Group(
            cn_text(r"• 对比 No NSP（双向）与 LTR & No NSP（单向）：", font_size=16, color=TEXT_PRIMARY, max_width=5.3),
            cn_text(r"• MRPC 句对匹配：$86.5 \to 77.5$（暴跌 $-9.0$ 分）", font_size=16, color=ACCENT_CORAL, max_width=5.3),
            cn_text(r"• SQuAD 阅读理解：$87.9 \to 77.8$（暴跌 $-10.1$ 分！）", font_size=16, color=ACCENT_GOLD, weight="BOLD", max_width=5.3),
            cn_text("• 微调时顶层强加 BiLSTM（84.9）仍远逊深度双向，\n  证明浅层拼接无法替代每一层的双向交叉注意力", font_size=15, color=TEXT_SECONDARY, max_width=5.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([3.25, 0.08, 0])

        self.play_synced(FadeIn(t5_frame), FadeIn(p1_card, p1_head), run_time=0.8)
        self.wait_until_line(2)
        self.play_synced(LaggedStart(*[FadeIn(it, shift=LEFT * 0.12) for it in p1_items], lag_ratio=0.22), run_time=1.1)

        # Phase 2: Appendix Figure 5 (Convergence Speed) + Table 8 (80-10-10 Masking Ablation)
        self.wait_until_line(5)
        fig5_frame = make_paper_frame(
            self.assets_dir / "fig5_steps_ablation.png",
            caption="附录 Figure 5：MLM (15% 监督) 极早期即反超单向 LTR (100% 监督)",
            max_width=5.55,
            max_height=3.65,
            border_color=ACCENT_PURPLE,
        ).move_to([-3.35, 0.35, 0])

        t8_frame = make_paper_frame(
            self.assets_dir / "table8_masking_ablation.png",
            caption="附录 Table 8：不同掩码比例在微调与冻结特征提取 (NER) 上的对比",
            max_width=6.25,
            max_height=2.65,
            border_color=ACCENT_GREEN,
        ).move_to([2.95, 0.85, 0])

        t8_badge = make_badge(
            r"$100\%$ [MASK] 在冻结特征 NER 上滑落至 $94.0$（$80\text{--}10\text{--}10$ 达 $94.9$）",
            color=ACCENT_GREEN, font_size=15, max_width=6.3,
        ).move_to([2.95, -1.45, 0])

        self.play_synced(
            FadeOut(t5_frame, p1_card, p1_head, p1_items),
            FadeIn(fig5_frame, shift=UP * 0.15),
            run_time=0.85,
        )
        self.wait_until_line(7)
        self.play_synced(FadeIn(t8_frame, shift=LEFT * 0.15), FadeIn(t8_badge), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 07: Critical Review — The NSP Illusion & Two Mathematical Limits of MLM
# =============================================================================
class S07CritiqueAndMathLimits(SyncedScene):
    seg_id = "s07_nsp_critique_and_math_limits"
    chapter_tag = "07 / 08"
    section_title = "批判性复盘 · NSP 的捷径幻觉与 MLM 的两大数学局限"
    category_label = "批判复盘 · 理论边界"
    style_color = ACCENT_CORAL

    def construct(self):
        self.add_header()

        # Left Card: NSP shortcut illusion exposed by RoBERTa
        nsp_card = make_card(5.85, 4.78, stroke_color=ACCENT_ORANGE).move_to([-3.25, 0.24, 0])
        nsp_head = cn_text("反思一：NSP 下一句预测为何后来被废弃？", font_size=19, color=ACCENT_ORANGE, weight="BOLD", max_width=5.4)
        nsp_head.move_to(nsp_card.get_top() + DOWN * 0.40)

        nsp_items = Group(
            cn_text(r"• 原版设计：$50\%$ 真实下一句 vs $50\%$ 跨文档随机负样本", font_size=16, color=TEXT_PRIMARY, max_width=5.3),
            cn_text("• 致命漏洞：跨文档抽出的负样本连主题领域都完全不同\n  （例如上半句讲金融市场，下半句突然变成企鹅生态）", font_size=15, color=TEXT_SECONDARY, max_width=5.3),
            cn_text("• 捷径学习：模型仅靠浅层“主题词重合度”即可轻松猜对，\n  并未真正学到深层句间因果与语篇逻辑推理", font_size=15, color=ACCENT_CORAL, max_width=5.3),
            make_badge("RoBERTa 改进：彻底移除 NSP + 动态掩码 → 下游全面涨分", color=ACCENT_GREEN, font_size=14, max_width=5.35),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to([-3.25, -0.08, 0])

        self.play_synced(FadeIn(nsp_card, nsp_head), run_time=0.65)
        self.wait_until_line(2)
        self.play_synced(LaggedStart(*[FadeIn(it, shift=UP * 0.1) for it in nsp_items[:3]], lag_ratio=0.25), run_time=1.0)
        self.wait_until_line(3)
        self.play_synced(FadeIn(nsp_items[3], scale=1.03), run_time=0.65)

        # Right Card: Mathematical Independence Assumption & Generation Limit
        math_card = make_card(6.00, 4.78, stroke_color=ACCENT_CORAL).move_to([3.20, 0.24, 0])
        math_head = cn_text("反思二：MLM 的条件独立假设与生成短板", font_size=19, color=ACCENT_CORAL, weight="BOLD", max_width=5.5)
        math_head.move_to(math_card.get_top() + DOWN * 0.40)

        ind_eq = self.math_img(
            r"P(x_{m_1},\, x_{m_2} \mid \tilde{\mathbf{x}}) \;\approx\; P(x_{m_1} \mid \tilde{\mathbf{x}})\cdot P(x_{m_2} \mid \tilde{\mathbf{x}})",
            height=0.46, color=ACCENT_CORAL, max_width=5.45,
        ).move_to([3.20, 1.15, 0])

        ar_eq = self.math_img(
            r"P(x_1,\dots,x_n) \;=\; \prod_{t=1}^{n} P(x_t \mid x_{<t}) \quad (\text{Exact Chain Rule})",
            height=0.48, color=ACCENT_BLUE, max_width=5.45,
        ).move_to([3.20, 0.15, 0])

        m_bullets = Group(
            cn_text("• 割裂联合分布：如 [MASK] [MASK] = New York，独立预测忽略词间强耦合", font_size=15, color=TEXT_PRIMARY, max_width=5.45),
            cn_text(r"• 样本效率差距：每步仅 $15\%$ 词元算梯度（自回归模型为 $100\%$）", font_size=15, color=TEXT_SECONDARY, max_width=5.45),
            cn_text("• 缺乏因果链式分解：无法利用 KV Cache 高效自回归生成开放长文本", font_size=15, color=ACCENT_GOLD, max_width=5.45),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.20).move_to([3.20, -1.25, 0])

        self.wait_until_line(4)
        self.play_synced(FadeIn(math_card, math_head), run_time=0.6)
        self.wait_until_line(5)
        self.play_synced(FadeIn(ind_eq), FadeIn(m_bullets[0]), run_time=0.8)
        self.wait_until_line(6)
        self.play_synced(FadeIn(m_bullets[1]), run_time=0.6)
        self.wait_until_line(7)
        self.play_synced(FadeIn(ar_eq), FadeIn(m_bullets[2]), run_time=0.8)

        self.finish_sync()


# =============================================================================
# Scene 08: Enduring Ecological Niche of Bidirectional Encoders Today
# =============================================================================
class S08ModernEcologicalNiche(SyncedScene):
    seg_id = "s08_modern_ecological_niche"
    chapter_tag = "08 / 08"
    section_title = "历史回响 · 双向编码器在现代 AI 系统中的三大支柱地位"
    category_label = "历史脉络 · 现代生态位"
    style_color = ACCENT_GREEN

    def construct(self):
        self.add_header()

        root_card = make_card(7.2, 0.88, stroke_color=ACCENT_PURPLE, stroke_width=2.5).move_to([0, 2.22, 0])
        root_txt = cn_text("BERT 深度双向编码器 · 无因果掩码的全局全连接表征", font_size=20, color=ACCENT_PURPLE, weight="BOLD")
        root_txt.move_to(root_card)
        self.play_synced(FadeIn(root_card, root_txt, scale=0.96), run_time=0.8)

        pillars = [
            (
                "RAG 检索与重排基石",
                "Dense Embedding & Reranker",
                "BGE / E5 / Cross-Encoder",
                "无掩码双向注意力无偏汇聚全文\n支撑现代大模型外部知识库精准检索",
                ACCENT_BLUE,
                -4.22,
                1,
            ),
            (
                "多模态与视觉编码器",
                "2D Patch Bidirectional Attention",
                "ViT / CLIP / SigLIP",
                "图像块与音频帧不存在单向时间偏序\n天然以 BERT 式双向编码器为标准骨架",
                ACCENT_GOLD,
                0.0,
                3,
            ),
            (
                "掩码扩散语言模型",
                "Iterative Parallel Denoising",
                "LLaDA / Dream / Diffusion LLM",
                "重拾 MLM 并行掩码去噪生成思想\n挑战自回归逐词解码的串行延迟上限",
                ACCENT_GREEN,
                4.22,
                4,
            ),
        ]

        for title_s, sub_s, fam_s, desc_s, col, xpos, trig in pillars:
            self.wait_until_line(trig)
            card = make_card(3.92, 2.85, stroke_color=col, stroke_width=2.2).move_to([xpos, 0.02, 0])
            arr = Arrow(
                root_card.get_bottom() + RIGHT * (xpos * 0.25),
                card.get_top(),
                buff=0.08, color=col, stroke_width=2.4, max_tip_length_to_length_ratio=0.18,
            )
            t1 = cn_text(title_s, font_size=19, color=col, weight="BOLD", max_width=3.6).move_to(card.get_top() + DOWN * 0.40)
            t2 = mono_text(sub_s, font_size=13, color=TEXT_MUTED, max_width=3.6).next_to(t1, DOWN, buff=0.16)
            t3 = cn_text(fam_s, font_size=17, color=TEXT_PRIMARY, weight="BOLD", max_width=3.6).next_to(t2, DOWN, buff=0.20)
            t4 = cn_text(desc_s, font_size=15, color=TEXT_SECONDARY, max_width=3.6, align="center").next_to(t3, DOWN, buff=0.20)
            self.play_synced(GrowArrow(arr), FadeIn(card, t1, t2, t3, t4, shift=UP * 0.16), run_time=0.85)

        self.wait_until_line(5)
        summary = make_badge(
            "核心洞见：自回归 Decoder 统治了开放生成，而 BERT 双向 Encoder 铸就了语义理解与检索的黄金标准",
            color=ACCENT_GREEN, font_size=16, max_width=12.4,
        ).move_to([0, -2.02, 0])
        self.play_synced(FadeIn(summary, shift=UP * 0.12), run_time=0.8)

        self.finish_sync()
