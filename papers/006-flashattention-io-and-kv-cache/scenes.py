#!/usr/bin/env python3
"""
Episode 006 — FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness (Dao et al., NeurIPS 2022)
+ Autoregressive Decoding KV Cache Wall & Grouped-Query Attention (GQA).
6-Scene Public-Shareable Explainer Video with True LaTeX Subtitles/UI and Zero-Overlap Layouts.
"""

import numpy as np
from manim import (
    VGroup,
    Group,
    Text,
    Line,
    Arrow,
    Square,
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
# Scene 01: Intro — From Paper Complexity O(N^2) to Hardware IO Reality
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 06"
    section_title = "打破二次方显存墙 · 从纸面复杂度到 GPU 硬件物理真相"
    category_label = "核心直觉 · 硬件感知"
    style_color = ACCENT_BLUE

    def construct(self):
        top_rule = Line([-6.5, 3.45, 0], [6.5, 3.45, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge("NeurIPS 2022 · 硬件感知精确注意力与现代推理加速基石", color=ACCENT_GOLD, font_size=18)
        venue_badge.move_to([0, 2.82, 0])

        main_title = Text(
            "FlashAttention: IO-Aware Exact Attention",
            font="Noto Sans CJK SC",
            font_size=43,
            weight="BOLD",
            color=TEXT_PRIMARY,
        ).move_to([0, 1.95, 0])

        sub_meta = cn_text(
            "Tri Dao, Daniel Y. Fu, Stefano Ermon, Atri Rudra & Christopher Ré  ·  延伸整合 KV Cache & GQA",
            font_size=18,
            color=ACCENT_BLUE,
        ).next_to(main_title, DOWN, buff=0.20)

        self.play_synced(FadeIn(top_rule), FadeIn(venue_badge, shift=DOWN * 0.15), run_time=0.6)
        self.play_synced(Write(main_title), FadeIn(sub_meta, shift=UP * 0.12), run_time=1.1)

        self.wait_until_line(1)
        paradox_eq = self.math_img(
            r"\text{Standard HBM IO:}\ \Theta(Nd + N^2) \quad\Longrightarrow\quad \text{FlashAttention IO:}\ \Theta\!\left(\frac{N^2 d^2}{M}\right)\ \text{(Exact, } O(N) \text{ Memory!)}",
            height=0.56, color=ACCENT_GREEN, max_width=11.6,
        ).move_to([0, 0.36, 0])
        self.play_synced(FadeIn(paradox_eq, shift=UP * 0.12), run_time=0.9)

        self.wait_until_line(3)
        title_grp = Group(venue_badge, main_title, sub_meta)
        self.play_synced(
            FadeOut(top_rule),
            title_grp.animate.scale(0.68).move_to([0, 3.05, 0]),
            paradox_eq.animate.scale(0.84).move_to([0, 1.50, 0]),
            run_time=0.85,
        )

        q_specs = [
            ("01", "HBM vs SRAM 鸿沟", r"$1.5\ \mathrm{TB/s}$ 显存对比 $19\ \mathrm{TB/s}$ 缓存" + "\n为何标准注意力卡死在搬运上？", ACCENT_CORAL, 4),
            ("02", "Online Softmax 魔术", "不知整行最大值如何流式分块\n算出零近似误差的精确注意力？", ACCENT_GOLD, 5),
            ("03", "推理 KV 墙与 GQA", "逐词解码为何又撞上显存带宽墙\n分组共享 KV 如何直降 8 倍开销？", ACCENT_GREEN, 6),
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
# Scene 02: Original Figure 1 GPU Memory Hierarchy & Standard HBM Disaster
# =============================================================================
class S02GpuMemoryHierarchy(SyncedScene):
    seg_id = "s02_gpu_memory_hierarchy"
    chapter_tag = "02 / 06"
    section_title = "原文精读 · Figure 1 存储金字塔与标准注意力的访存灾难"
    category_label = "原文图表 · 硬件瓶颈"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        fig1_frame = make_paper_frame(
            self.assets_dir / "fig1_sram_tiling.png",
            caption="原论文 Figure 1：(左) GPU 存储金字塔；(中) 片上 SRAM 分块流式计算；(右) GPT-2 算子融合提速 7.6×",
            max_width=11.4,
            max_height=2.35,
            border_color=ACCENT_GOLD,
        )
        fig1_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)

        self.play_synced(FadeIn(fig1_frame, shift=DOWN * 0.12), run_time=0.9)

        # Bottom Left vs Right Comparison: Standard PyTorch HBM Ping-Pong vs FlashAttention Fused SRAM Kernel
        self.wait_until_line(3)
        std_card = make_card(5.90, 1.95, stroke_color=ACCENT_CORAL).move_to([-3.22, -1.42, 0])
        std_head = cn_text("标准实现：反复向慢速 HBM 读写 N×N 大矩阵", font_size=17, color=ACCENT_CORAL, weight="BOLD", max_width=5.5).move_to(std_card.get_top() + DOWN * 0.32)
        std_body = cn_text(
            r"① 算 $S = QK^\top$ 写回 HBM  →  ② 读 $S$ 算 $\mathrm{Softmax}$ 写回 $P$" + "\n"
            + r"③ 读 $P$ 做 Mask/Dropout 写回  →  ④ 再读 $P$ 乘 $V$（访存 $\Theta(Nd+N^2)$）",
            font_size=14, color=TEXT_PRIMARY, max_width=5.5,
        ).move_to([-3.22, -1.62, 0])
        self.play_synced(FadeIn(std_card, std_head, std_body, shift=UP * 0.12), run_time=0.85)

        self.wait_until_line(6)
        fa_card = make_card(5.90, 1.95, stroke_color=ACCENT_GREEN).move_to([3.22, -1.42, 0])
        fa_head = cn_text(r"FlashAttention：分块驻留 $19\ \mathrm{TB/s}$ 片上 SRAM", font_size=17, color=ACCENT_GREEN, weight="BOLD", max_width=5.5).move_to(fa_card.get_top() + DOWN * 0.32)
        fa_body = cn_text(
            r"• 将 $Q, K, V$ 切成小块载入 $20\ \mathrm{MB}$ SRAM 单核融合一气呵成" + "\n"
            + r"• 全程永不在 HBM 实例化 $N\times N$ 矩阵，额外显存降至 $O(N)$！",
            font_size=14, color=TEXT_PRIMARY, max_width=5.5,
        ).move_to([3.22, -1.62, 0])
        self.play_synced(FadeIn(fa_card, fa_head, fa_body, shift=UP * 0.12), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 03: First-Principles Math — Online Softmax Exact Block Rescaling
# =============================================================================
class S03OnlineSoftmaxMath(SyncedScene):
    seg_id = "s03_online_softmax_math"
    chapter_tag = "03 / 06"
    section_title = "数学核心 · Online Softmax 分块重缩放精确恒等式"
    category_label = "核心直觉 · 在线递推"
    style_color = ACCENT_BLUE

    def construct(self):
        self.add_header()

        # Top Obstacle: Global Softmax couples all N columns
        obs_card = make_card(12.3, 1.35, stroke_color=ACCENT_CORAL).move_to([0, 2.12, 0])
        obs_txt = cn_text(
            r"分块拦路虎：安全 $\mathrm{Softmax}(s_j) = \frac{e^{s_j - m}}{\sum_{k=1}^N e^{s_k - m}}$ 依赖整行全局最大值 $m = \max_{1\le k \le N} s_k$！" + "\n"
            + r"当片上 SRAM 只读入第 1 块 $K^{(1)}$ 时，尚不知道后续第 2 块 $K^{(2)}$ 是否包含更大的最大值！",
            font_size=15, color=TEXT_PRIMARY, math_color=ACCENT_CORAL, max_width=11.7, align="center",
        ).move_to(obs_card)
        self.play_synced(FadeIn(obs_card, obs_txt), run_time=0.85)

        # Bottom Left: Animated 2-Block Stream Visualization
        self.wait_until_line(3)
        blk_card = make_card(5.45, 3.45, stroke_color=ACCENT_BLUE).move_to([-3.42, -0.55, 0])
        blk_head = cn_text("流式分块状态更新示意", font_size=18, color=ACCENT_BLUE, weight="BOLD").move_to(blk_card.get_top() + DOWN * 0.34)

        b1 = make_card(2.15, 0.85, stroke_color=ACCENT_BLUE, corner_radius=0.10).move_to([-4.62, -0.15, 0])
        b1_t = cn_text("Block 1\n" + r"$m^{(1)}, \ell^{(1)}, O^{(1)}$", font_size=14, color=ACCENT_BLUE, align="center").move_to(b1)

        b2 = make_card(2.15, 0.85, stroke_color=ACCENT_GOLD, corner_radius=0.10).move_to([-2.22, -0.15, 0])
        b2_t = cn_text("Block 2\n" + r"$m^{(2)} > m^{(1)}$！", font_size=14, color=ACCENT_GOLD, align="center").move_to(b2)

        rescale_pill = make_badge(
            r"无需重算 Block 1！旧项直接乘修正因子 $e^{m^{(1)} - m_{\mathrm{new}}}$",
            color=ACCENT_GREEN, font_size=14, max_width=5.1,
        ).move_to([-3.42, -1.55, 0])

        self.play_synced(FadeIn(blk_card, blk_head, b1, b1_t), run_time=0.8)
        self.wait_until_line(4)
        self.play_synced(FadeIn(b2, b2_t, shift=LEFT * 0.14), run_time=0.75)

        # Bottom Right: Exact Three-Step Online Rescaling Equations!
        r_card = make_card(6.55, 3.45, stroke_color=ACCENT_GOLD).move_to([2.88, -0.55, 0])
        r_head = cn_text("Online Softmax 精确重缩放三步递推", font_size=18, color=ACCENT_GOLD, weight="BOLD").move_to(r_card.get_top() + DOWN * 0.34)

        eq_m = self.math_img(r"1)\quad m_{\mathrm{new}} = \max\!\left(m^{(1)},\; m^{(2)}\right)", height=0.40, color=TEXT_PRIMARY, max_width=6.0).move_to([2.88, 0.25, 0])
        eq_l = self.math_img(r"2)\quad \ell_{\mathrm{new}} = e^{m^{(1)} - m_{\mathrm{new}}}\,\ell^{(1)} + e^{m^{(2)} - m_{\mathrm{new}}}\,\ell^{(2)}", height=0.44, color=ACCENT_BLUE, max_width=6.0).move_to([2.88, -0.52, 0])
        eq_o = self.math_img(
            r"3)\quad \mathbf{O}_{\mathrm{new}} = \frac{\ell^{(1)} e^{m^{(1)}-m_{\mathrm{new}}} \mathbf{O}^{(1)} + e^{m^{(2)}-m_{\mathrm{new}}} \tilde{\mathbf{P}}^{(2)}\mathbf{V}^{(2)}}{\ell_{\mathrm{new}}}",
            height=0.82, color=ACCENT_GREEN, max_width=6.05,
        ).move_to([2.88, -1.52, 0])

        self.play_synced(FadeIn(r_card, r_head, eq_m), run_time=0.75)
        self.wait_until_line(5)
        self.play_synced(FadeIn(rescale_pill), FadeIn(eq_l), run_time=0.85)
        self.wait_until_line(6)
        self.play_synced(FadeIn(eq_o, scale=0.96), run_time=0.9)

        self.finish_sync()


# =============================================================================
# Scene 04: Original Figure 2 — More FLOPs Yet 5.7x Faster & Theorem 2 IO Bound
# =============================================================================
class S04RecomputationAndIoTheorem(SyncedScene):
    seg_id = "s04_recomputation_and_io_theorem"
    chapter_tag = "04 / 06"
    section_title = "原文精读 · Figure 2“算得更多却快 5.7 倍”与 Theorem 2 最优下界"
    category_label = "原文图表 · 反直觉加速"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        fig2_frame = make_paper_frame(
            self.assets_dir / "fig2_flops_vs_io.png",
            caption="原论文 Figure 2：(左) GPT-2 实测 FLOPs 增加但读写少 9 倍、速度快 5.7 倍；(中) 分块大小效应",
            max_width=11.4,
            max_height=2.10,
            border_color=ACCENT_GOLD,
        )
        fig2_frame.next_to([0, 2.88, 0], DOWN, buff=0.0)

        self.play_synced(FadeIn(fig2_frame, shift=DOWN * 0.12), run_time=0.85)

        # Left Bottom: Selective On-Chip Recomputation
        rec_card = make_card(5.85, 2.25, stroke_color=ACCENT_BLUE).move_to([-3.22, -1.25, 0])
        rec_head = cn_text("反向传播：片上重计算以算力换带宽", font_size=18, color=ACCENT_BLUE, weight="BOLD").move_to(rec_card.get_top() + DOWN * 0.36)
        rec_body = cn_text(
            r"• 前向仅存 $O(N)$ 统计量 $(m, \ell)$，省去保存 $N\times N$ 概率矩阵 $P$" + "\n"
            + r"• 反向在 $19\ \mathrm{TB/s}$ SRAM 内极速重算 $S_{ij}, P_{ij}$（计算升至 $75.2$ GFLOPs）" + "\n"
            + r"• HBM 读写从 $40.3\ \mathrm{GB} \to \mathbf{4.4\ \mathrm{GB}}$，耗时 $41.7\ \mathrm{ms} \to \mathbf{7.3\ \mathrm{ms}}$！",
            font_size=14, color=TEXT_PRIMARY, max_width=5.45,
        ).move_to([-3.22, -1.45, 0])

        # Right Bottom: Theorem 2 IO Complexity Optimality
        thm_card = make_card(5.95, 2.25, stroke_color=ACCENT_GREEN).move_to([3.22, -1.25, 0])
        thm_head = cn_text("Theorem 2 · 渐近最优 HBM 访存下界", font_size=18, color=ACCENT_GREEN, weight="BOLD").move_to(thm_card.get_top() + DOWN * 0.36)
        thm_eq = self.math_img(
            r"\text{HBM Accesses:}\quad \Theta(Nd + N^2) \;\longrightarrow\; \Theta\!\left(\frac{N^2 d^2}{M}\right)",
            height=0.58, color=ACCENT_GREEN, max_width=5.45,
        ).move_to([3.22, -1.15, 0])
        thm_sub = cn_text(
            r"其中 $M \approx 100\ \mathrm{KB}$ 为单核 SRAM 容量，$d^2 \ll M$ ⇒ 严格达到物理理论下界！",
            font_size=14, color=ACCENT_GOLD, max_width=5.5,
        ).move_to([3.22, -1.94, 0])

        self.wait_until_line(1)
        self.play_synced(FadeIn(rec_card, rec_head, rec_body, shift=UP * 0.14), run_time=0.9)
        self.wait_until_line(5)
        self.play_synced(FadeIn(thm_card, thm_head, thm_eq, thm_sub, shift=UP * 0.14), run_time=0.9)

        self.finish_sync()


# =============================================================================
# Scene 05: Original Figure 3 (20x Memory Saving) & Table 6 (Solving 64K Path-256)
# =============================================================================
class S05LinearMemoryAndLongArena(SyncedScene):
    seg_id = "s05_linear_memory_and_long_arena"
    chapter_tag = "05 / 06"
    section_title = "原文精读 · Figure 3 显存直降 20 倍与首次攻克 64K Path-256"
    category_label = "原文图表 · 极限长上下文"
    style_color = ACCENT_GOLD

    def construct(self):
        self.add_header()

        fig3_frame = make_paper_frame(
            self.assets_dir / "fig3_runtime_memory.png",
            caption="原论文 Figure 3：(左) 前反向总耗时显著领先；(右) 线性显存占用较传统实现节省高达 20×",
            max_width=7.35,
            max_height=3.45,
            border_color=ACCENT_BLUE,
        ).move_to([-2.45, 0.55, 0])

        t6_frame = make_paper_frame(
            self.assets_dir / "table6_pathx.png",
            caption="原论文 Table 6：Path-X (16K) 与 Path-256 (64K) 战绩",
            max_width=4.45,
            max_height=3.45,
            border_color=ACCENT_GREEN,
        ).move_to([3.95, 0.55, 0])

        self.play_synced(FadeIn(fig3_frame, shift=RIGHT * 0.15), run_time=0.85)
        self.wait_until_line(2)
        self.play_synced(FadeIn(t6_frame, shift=LEFT * 0.15), run_time=0.85)

        self.wait_until_line(4)
        win_badge = make_badge(
            r"历史性突破：所有近似注意力在 $16\mathrm{K}/64\mathrm{K}$ 迷宫追踪上全部失败（$\times$），唯有零近似 FlashAttention 首次成功破局！",
            color=ACCENT_GREEN, font_size=15, max_width=12.3,
        ).move_to([0, -1.92, 0])
        self.play_synced(FadeIn(win_badge, shift=UP * 0.12), run_time=0.85)

        self.finish_sync()


# =============================================================================
# Scene 06: Completing the Puzzle — Autoregressive KV Cache Wall & MQA / GQA
# =============================================================================
class S06DecodingKvCacheAndGqa(SyncedScene):
    seg_id = "s06_decoding_kv_cache_and_gqa"
    chapter_tag = "06 / 06"
    section_title = "现代效率全景图 · 自回归解码的 KV Cache 带宽墙与 GQA / MLA"
    category_label = "现代演进 · 推理架构"
    style_color = ACCENT_GREEN

    def construct(self):
        self.add_header()

        # Top Two-Phase Inference Banner: Prefill vs Autoregressive Decoding
        p_card = make_card(5.90, 1.38, stroke_color=ACCENT_BLUE).move_to([-3.22, 2.02, 0])
        p_txt = cn_text(
            "阶段一 · Prefill 提示词预填充（计算密集）\n"
            + r"整段 $N$ 词并行输入 → 由 FlashAttention-2/3 片上分块彻底攻克",
            font_size=15, color=ACCENT_BLUE, max_width=5.5, align="center",
        ).move_to(p_card)

        d_card = make_card(5.95, 1.38, stroke_color=ACCENT_CORAL).move_to([3.22, 2.02, 0])
        d_txt = cn_text(
            r"阶段二 · Decoding 逐词解码（极端访存受限！）" + "\n"
            + r"每步仅 $1$ 个 $q_t$，却要从 HBM 搬运数万历史词的全部 KV Cache！",
            font_size=15, color=ACCENT_CORAL, max_width=5.55, align="center",
        ).move_to(d_card)

        self.wait_until_line(1)
        self.play_synced(FadeIn(p_card, p_txt), run_time=0.75)
        self.wait_until_line(2)
        self.play_synced(FadeIn(d_card, d_txt), run_time=0.8)

        # Bottom Visual Comparison: MHA (8 KV heads) vs GQA (2 shared KV groups) vs MQA/MLA
        self.wait_until_line(4)
        gqa_panel = make_card(12.35, 3.35, stroke_color=ACCENT_GOLD).move_to([0, -0.62, 0])
        gqa_head = cn_text("给 KV Cache 瘦身：从标准多头 MHA 到现代标配 GQA（分组查询注意力）", font_size=18, color=ACCENT_GOLD, weight="BOLD")
        gqa_head.move_to(gqa_panel.get_top() + DOWN * 0.34)

        # Left sub-diagram: Standard MHA (8 Q heads <-> 8 KV heads, 1:1)
        mha_q = VGroup(*[Square(0.32, fill_color=ACCENT_BLUE, fill_opacity=0.6, stroke_color=ACCENT_BLUE, stroke_width=1.4) for _ in range(8)]).arrange(RIGHT, buff=0.10).move_to([-3.35, -0.15, 0])
        mha_kv = VGroup(*[Square(0.32, fill_color=ACCENT_CORAL, fill_opacity=0.6, stroke_color=ACCENT_CORAL, stroke_width=1.4) for _ in range(8)]).arrange(RIGHT, buff=0.10).move_to([-3.35, -1.05, 0])
        mha_lines = VGroup(*[Line(mha_q[i].get_bottom(), mha_kv[i].get_top(), stroke_width=1.6, color=TEXT_MUTED) for i in range(8)])
        mha_lbl = cn_text("标准 MHA：8 个 Q 头对应 8 份独立 KV（显存开销 100%）", font_size=14, color=ACCENT_CORAL).move_to([-3.35, -1.56, 0])

        # Right sub-diagram: GQA (8 Q heads grouped into 2 shared KV heads -> 4x reduction!)
        gqa_q = VGroup(*[Square(0.32, fill_color=ACCENT_BLUE, fill_opacity=0.7, stroke_color=ACCENT_BLUE, stroke_width=1.4) for _ in range(8)]).arrange(RIGHT, buff=0.10).move_to([3.25, -0.15, 0])
        kv_g1 = RoundedRectangle(corner_radius=0.06, width=0.92, height=0.34, fill_color=ACCENT_GREEN, fill_opacity=0.65, stroke_color=ACCENT_GREEN, stroke_width=1.8).move_to([2.40, -1.05, 0])
        kv_g2 = RoundedRectangle(corner_radius=0.06, width=0.92, height=0.34, fill_color=ACCENT_GREEN, fill_opacity=0.65, stroke_color=ACCENT_GREEN, stroke_width=1.8).move_to([4.10, -1.05, 0])
        gqa_lines = VGroup(
            *[Line(gqa_q[i].get_bottom(), kv_g1.get_top(), stroke_width=1.8, color=ACCENT_GREEN) for i in range(4)],
            *[Line(gqa_q[i].get_bottom(), kv_g2.get_top(), stroke_width=1.8, color=ACCENT_GREEN) for i in range(4, 8)],
        )
        gqa_lbl = cn_text(r"现代 GQA：$g$ 组共享 KV → 显存与 HBM 读取直降 $4\times\sim 8\times$（进而启发低秩压缩 MLA）", font_size=14, color=ACCENT_GREEN, max_width=6.0).move_to([3.25, -1.56, 0])

        self.play_synced(
            FadeIn(gqa_panel, gqa_head),
            FadeIn(mha_q, mha_kv), Create(mha_lines), FadeIn(mha_lbl),
            run_time=0.9,
        )
        self.wait_until_line(5)
        self.play_synced(
            FadeIn(gqa_q, kv_g1, kv_g2), Create(gqa_lines), FadeIn(gqa_lbl),
            run_time=0.95,
        )

        self.finish_sync()
