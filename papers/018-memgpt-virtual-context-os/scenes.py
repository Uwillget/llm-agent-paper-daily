#!/usr/bin/env python3
"""
Episode 018 — MemGPT: Towards LLMs as Operating Systems
(Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion Stoica, Joseph E. Gonzalez;
 UC Berkeley, ICML 2024, arXiv:2310.08560).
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
# Scene 01: Intro — Context Window Wall & The OS Paging Metaphor
# =============================================================================
class S01Intro(SyncedScene):
    seg_id = "s01_intro"
    chapter_tag = "01 / 06"
    section_title = "上下文物理墙与操作系统隐喻 · 虚拟上下文管理的开创性提出"
    category_label = "核心瓶颈 · 范式跃迁"
    style_color = ACCENT_BLUE

    def construct(self):
        top_rule = Line([-6.5, 3.45, 0], [6.5, 3.45, 0], stroke_width=1.4, color=PANEL_BORDER)
        venue_badge = make_badge(
            "UC Berkeley (SkyLab) · ICML 2024 (arXiv:2310.08560)",
            color=ACCENT_GOLD,
            font_size=17,
            max_width=10.8,
        )
        venue_badge.move_to([0, 2.82, 0])

        main_title = Text(
            "MemGPT: Towards LLMs as Operating Systems",
            font="Noto Sans CJK SC",
            font_size=32,
            weight="BOLD",
            color=TEXT_PRIMARY,
        )
        main_title.next_to(venue_badge, DOWN, buff=0.22)

        sub_title = cn_text(
            "将大模型视作操作系统处理器 · 借鉴分层虚拟内存技术营造无界上下文幻觉",
            font_size=18,
            color=ACCENT_BLUE,
        )
        sub_title.next_to(main_title, DOWN, buff=0.18)

        card_w, card_h = 3.65, 3.3
        c1, c1_content = make_card(
            title="固定物理窗口困局",
            bullets=[
                "• 自注意力复杂度 O(n²) 激增",
                "• 物理 KV Cache 产生巨大显存墙",
                "• 超长上下文深陷 Lost in the Middle",
                "• 无法持久化记录用户长期偏好",
                "• 传统暴力拉长上下文成本失控",
            ],
            width=card_w,
            height=card_h,
            stroke_color=TEXT_MUTED,
            stroke_width=1.6,
        )
        c1.move_to([-4.1, -0.4, 0])

        c2, c2_content = make_card(
            title="操作系统虚拟内存启示",
            bullets=[
                "• 物理 RAM 有限但程序数据无界",
                "• 页表抽象解耦虚拟与物理地址",
                "• 硬件缺页中断与按需换入换出",
                "• LRU/FIFO 算法自适应页面淘汰",
                "• 应用程序无需感知底层物理分页",
            ],
            width=card_w,
            height=card_h,
            stroke_color=ACCENT_GOLD,
            stroke_width=2.0,
        )
        c2.move_to([0.0, -0.4, 0])

        c3, c3_content = make_card(
            title="MemGPT 虚拟上下文革命",
            bullets=[
                "• Prompt 窗口视作高速物理 RAM",
                "• 外部数据库充当二级无界硬盘",
                "• 模型自主发起内存读写系统调用",
                "• 70% 水位预警与自动摘要换页",
                "• 小窗口下实现无限长程智能体",
            ],
            width=card_w,
            height=card_h,
            stroke_color=ACCENT_GREEN,
            stroke_width=2.4,
        )
        c3.move_to([4.1, -0.4, 0])

        arr1 = Arrow(c1.get_right(), c2.get_left(), buff=0.15, stroke_width=3, color=ACCENT_GOLD)
        arr2 = Arrow(c2.get_right(), c3.get_left(), buff=0.15, stroke_width=3, color=ACCENT_GREEN)

        takeaway = make_badge(
            "范式跃迁：用计算机体系结构虚拟内存原理，打破大语言模型上下文物理天花板！",
            color=ACCENT_GREEN,
            font_size=16,
            max_width=12.2,
        )
        takeaway.move_to([0, -2.25, 0])

        self.play(FadeIn(top_rule), FadeIn(venue_badge), Write(main_title), run_time=1.0)
        self.play(FadeIn(sub_title), run_time=0.8)
        self.play(
            FadeIn(c1),
            FadeIn(c1_content),
            GrowArrow(arr1),
            FadeIn(c2),
            FadeIn(c2_content),
            GrowArrow(arr2),
            FadeIn(c3),
            FadeIn(c3_content),
            run_time=2.2,
        )
        self.play(FadeIn(takeaway), run_time=0.8)
        self.wait_until_end()


# =============================================================================
# Scene 02: Memory Hierarchy — Main Context vs External Storage
# =============================================================================
class S02MemoryHierarchy(SyncedScene):
    seg_id = "s02_memory_hierarchy"
    chapter_tag = "02 / 06"
    section_title = "分层内存体系架构 · 主上下文与外部存储的双层解耦"
    category_label = "架构设计 · 物理分层"
    style_color = ACCENT_GOLD

    def construct(self):
        banner = make_badge(
            "MemGPT 两级内存体系：主上下文 (RAM) + 外部上下文 (磁盘存储)",
            color=ACCENT_GOLD,
            font_size=18,
            max_width=11.6,
        )
        banner.move_to([0, 2.75, 0])

        left_w, right_w = 5.6, 5.6
        box_h = 4.2

        # Left: Main Context
        left_box = RoundedRectangle(
            corner_radius=0.15,
            width=left_w,
            height=box_h,
            fill_color=PANEL_BG,
            fill_opacity=0.9,
            stroke_color=ACCENT_BLUE,
            stroke_width=2.2,
        ).move_to([-3.3, -0.05, 0])

        left_title = cn_text("主上下文 (Main Context / 物理 RAM)", font_size=20, weight="BOLD", color=ACCENT_BLUE)
        left_title.next_to(left_box.get_top(), DOWN, buff=0.25)
        left_sub = cn_text("参与自注意力推理 · 严格固定预算 (如 4k/8k Tokens)", font_size=13, color=TEXT_MUTED)
        left_sub.next_to(left_title, DOWN, buff=0.12)

        p1 = cn_text("1. 系统指令 (System Instructions)\n   • 只读固化规范：行为准则、API 格式与分页语义", font_size=14, color=TEXT_SECONDARY)
        p1.move_to([-3.3, 0.9, 0])

        p2 = cn_text("2. 工作上下文 (Working Context / Core Memory)\n   • 用户画像块：存储长期事实 (姓名、职业、喜好)\n   • 智能体人设块：存储角色目标与行为约束\n   • 模型自主发起 core_memory_* 系统调用重写", font_size=14, color=ACCENT_GOLD)
        p2.move_to([-3.3, -0.15, 0])

        p3 = cn_text("3. FIFO 消息队列 (Conversation Queue)\n   • 动态滚动缓冲：用户输入、工具返回与系统告警\n   • 70% 水位预警，100% 满载触发递归摘要淘汰", font_size=14, color=ACCENT_GREEN)
        p3.move_to([-3.3, -1.35, 0])

        # Right: External Context
        right_box = RoundedRectangle(
            corner_radius=0.15,
            width=right_w,
            height=box_h,
            fill_color=PANEL_BG,
            fill_opacity=0.9,
            stroke_color=ACCENT_GOLD,
            stroke_width=2.2,
        ).move_to([3.3, -0.05, 0])

        right_title = cn_text("外部上下文 (External Context / 磁盘二级存储)", font_size=20, weight="BOLD", color=ACCENT_GOLD)
        right_title.next_to(right_box.get_top(), DOWN, buff=0.25)
        right_sub = cn_text("无界外部持久化数据库 · 不占用注意力直至显式调入", font_size=13, color=TEXT_MUTED)
        right_sub.next_to(right_title, DOWN, buff=0.12)

        ep1 = cn_text("1. 召回存储 (Recall Storage)\n   • 关系型数据库 (SQLite / PostgreSQL) 引擎\n   • 完整保存历史所有回合对话与工具执行原始日志\n   • 支持按关键词或日期范围精确检索溯源", font_size=14, color=TEXT_SECONDARY)
        ep1.move_to([3.3, 0.65, 0])

        ep2 = cn_text("2. 归档存储 (Archival Storage)\n   • 向量数据库 (pgvector / Chroma / FAISS) 引擎\n   • 存储外部长篇文档、企业知识库与超限历史事实\n   • HNSW 索引支撑毫秒级 Top-K 余弦语义相似度搜索", font_size=14, color=ACCENT_PURPLE)
        ep2.move_to([3.3, -0.75, 0])

        ep3 = cn_text("核心价值：\n   • 原始记录零丢失，注意力成本恒定可控！", font_size=14, color=ACCENT_GREEN)
        ep3.move_to([3.3, -1.65, 0])

        # Flow arrows between boxes
        arr_evict = Arrow([-0.4, 0.4, 0], [0.4, 0.4, 0], buff=0.05, stroke_width=3, color=ACCENT_CORAL)
        lbl_evict = cn_text("换出 / 归档", font_size=12, color=ACCENT_CORAL).next_to(arr_evict, UP, buff=0.08)

        arr_pagein = Arrow([0.4, -0.5, 0], [-0.4, -0.5, 0], buff=0.05, stroke_width=3, color=ACCENT_GREEN)
        lbl_pagein = cn_text("换入 / 调阅", font_size=12, color=ACCENT_GREEN).next_to(arr_pagein, DOWN, buff=0.08)

        summary_strip = make_badge(
            "架构精髓：将提示词作为高速缓存，把决定看什么、记什么、忘什么的权力交还给智能体自身！",
            color=ACCENT_BLUE,
            font_size=16,
            max_width=12.2,
        )
        summary_strip.move_to([0, -2.25, 0])

        self.play(FadeIn(banner), run_time=0.8)
        self.play(
            FadeIn(left_box),
            Write(left_title),
            FadeIn(left_sub),
            FadeIn(p1),
            FadeIn(p2),
            FadeIn(p3),
            run_time=1.8,
        )
        self.play(
            GrowArrow(arr_evict),
            FadeIn(lbl_evict),
            GrowArrow(arr_pagein),
            FadeIn(lbl_pagein),
            run_time=1.0,
        )
        self.play(
            FadeIn(right_box),
            Write(right_title),
            FadeIn(right_sub),
            FadeIn(ep1),
            FadeIn(ep2),
            FadeIn(ep3),
            run_time=1.8,
        )
        self.play(FadeIn(summary_strip), run_time=0.8)
        self.wait_until_end()


# =============================================================================
# Scene 03: Control Loop & Heartbeat Chaining
# =============================================================================
class S03ControlLoopInterrupts(SyncedScene):
    seg_id = "s03_control_loop_interrupts"
    chapter_tag = "03 / 06"
    section_title = "事件驱动循环与心跳机制 · 自主多步推理的底层引擎"
    category_label = "控制中枢 · 心跳函数链"
    style_color = ACCENT_PURPLE

    def construct(self):
        banner = make_badge(
            "操作系统控制范式：硬件中断 (IRQ) + 心跳机制 (request_heartbeat=True)",
            color=ACCENT_PURPLE,
            font_size=18,
            max_width=11.6,
        )
        banner.move_to([0, 2.75, 0])

        # 4 sequential stages
        cw, ch = 2.85, 3.8
        c_y = -0.15

        c1, c1_content = make_card(
            title="1. 系统中断触发",
            bullets=[
                "• 用户输入消息",
                "• 70% 内存压力告警",
                "• 定时器心跳唤醒",
                "• 封装插入 FIFO 队列",
                "• 触发 CPU 核心推理",
            ],
            width=cw,
            height=ch,
            stroke_color=ACCENT_BLUE,
            stroke_width=2.0,
        )
        c1.move_to([-4.4, c_y, 0])

        c2, c2_content = make_card(
            title="2. 模型推理决策",
            bullets=[
                "• 加载主上下文全量",
                "• 内部独白显式推演",
                "• 评估证据是否充足",
                "• 空间紧缩发起归档",
                "• 输出函数调用 JSON",
            ],
            width=cw,
            height=ch,
            stroke_color=ACCENT_PURPLE,
            stroke_width=2.0,
        )
        c2.move_to([-1.5, c_y, 0])

        c3, c3_content = make_card(
            title="3. 执行器系统调用",
            bullets=[
                "• 解析函数名与参数",
                "• 执行 SQL/向量检索",
                "• 结果注入对话队列",
                "• 更新核心记忆块",
                "• 拦截非法越界访问",
            ],
            width=cw,
            height=ch,
            stroke_color=ACCENT_GOLD,
            stroke_width=2.0,
        )
        c3.move_to([1.5, c_y, 0])

        c4, c4_content = make_card(
            title="4. 控制流判定",
            bullets=[
                "• 心跳 True: 立即循环",
                "  无需等待用户输入",
                "  实现连续多跳检索",
                "• 心跳 False (发信):",
                "  让出 CPU 优雅休眠",
            ],
            width=cw,
            height=ch,
            stroke_color=ACCENT_GREEN,
            stroke_width=2.0,
        )
        c4.move_to([4.4, c_y, 0])

        a1 = Arrow(c1.get_right(), c2.get_left(), buff=0.1, stroke_width=2.5, color=ACCENT_BLUE)
        a2 = Arrow(c2.get_right(), c3.get_left(), buff=0.1, stroke_width=2.5, color=ACCENT_PURPLE)
        a3 = Arrow(c3.get_right(), c4.get_left(), buff=0.1, stroke_width=2.5, color=ACCENT_GOLD)

        heartbeat_line = Line([4.4, -2.05, 0], [-1.5, -2.05, 0], stroke_width=2.5, color=ACCENT_CORAL)
        heartbeat_arrow = Arrow([-1.5, -2.05, 0], [-1.5, -1.85, 0], buff=0.05, stroke_width=2.5, color=ACCENT_CORAL)
        heartbeat_lbl = cn_text(
            "心跳链式循环 (request_heartbeat=True)：不打扰用户，自主完成连续多步检索聚合！",
            font_size=15,
            weight="BOLD",
            color=ACCENT_CORAL,
        ).move_to([1.45, -2.25, 0])

        self.play(FadeIn(banner), run_time=0.8)
        self.play(
            FadeIn(c1),
            FadeIn(c1_content),
            GrowArrow(a1),
            FadeIn(c2),
            FadeIn(c2_content),
            run_time=1.6,
        )
        self.play(
            GrowArrow(a2),
            FadeIn(c3),
            FadeIn(c3_content),
            GrowArrow(a3),
            FadeIn(c4),
            FadeIn(c4_content),
            run_time=1.8,
        )
        self.play(
            Create(heartbeat_line),
            GrowArrow(heartbeat_arrow),
            FadeIn(heartbeat_lbl),
            run_time=1.2,
        )
        self.wait_until_end()


# =============================================================================
# Scene 04: Memory Primitives & Context Paging Subsystem
# =============================================================================
class S04MemoryPrimitivesPaging(SyncedScene):
    seg_id = "s04_memory_primitives_paging"
    chapter_tag = "04 / 06"
    section_title = "内存系统调用与上下文换页 · 读写、替换与递归摘要"
    category_label = "系统原语 · 分页机制"
    style_color = ACCENT_CORAL

    def construct(self):
        banner = make_badge(
            "MemGPT 内存管理系统调用 (Syscalls) 与换页流水线",
            color=ACCENT_CORAL,
            font_size=18,
            max_width=11.6,
        )
        banner.move_to([0, 2.75, 0])

        # Left: Function primitives table
        left_w = 6.2
        left_h = 4.2
        left_box = RoundedRectangle(
            corner_radius=0.15,
            width=left_w,
            height=left_h,
            fill_color=PANEL_BG,
            fill_opacity=0.9,
            stroke_color=ACCENT_CORAL,
            stroke_width=2.2,
        ).move_to([-3.2, -0.05, 0])

        ltitle = cn_text("核心系统调用接口 (Memory Syscalls)", font_size=19, weight="BOLD", color=ACCENT_CORAL)
        ltitle.next_to(left_box.get_top(), DOWN, buff=0.25)

        apis = [
            ("core_memory_append", "向核心工作上下文追加关键事实"),
            ("core_memory_replace", "精确替换过时旧事实，消除记忆冲突"),
            ("archival_memory_insert", "将大段文本向量化存入外部知识库"),
            ("archival_memory_search", "执行 Top-K 向量相似度近邻检索 (心跳)"),
            ("conversation_search", "按关键词全文逆向检索对话历史 (心跳)"),
            ("send_message", "向用户呈递最终回复，让出控制权"),
        ]
        api_group = VGroup()
        for fn, desc in apis:
            row = VGroup(
                mono_text(fn, font_size=13, weight="BOLD", color=ACCENT_BLUE),
                cn_text(f"• {desc}", font_size=13, color=TEXT_SECONDARY),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
            api_group.add(row)
        api_group.arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        api_group.move_to([-3.2, -0.35, 0])

        # Right: Paging and eviction
        right_w = 5.6
        right_h = 4.2
        right_box = RoundedRectangle(
            corner_radius=0.15,
            width=right_w,
            height=right_h,
            fill_color=PANEL_BG,
            fill_opacity=0.9,
            stroke_color=ACCENT_GREEN,
            stroke_width=2.2,
        ).move_to([3.3, -0.05, 0])

        rtitle = cn_text("上下文换页与摘要子系统", font_size=19, weight="BOLD", color=ACCENT_GREEN)
        rtitle.next_to(right_box.get_top(), DOWN, buff=0.25)

        paging_steps = [
            "1. FIFO 队列水位达到 100% 物理满载",
            "2. 锁定最古老的 30% 历史对话消息块",
            "3. 逐字日志转储到 Recall 关系型数据库",
            "4. 触发辅助摘要模型提取高密度事实",
            "5. 生成精炼摘要沉淀入 Core Memory",
            "6. 物理剔除旧消息，释放 30% 提示词空间",
        ]
        p_group = VGroup()
        for st in paging_steps:
            item = cn_text(st, font_size=14, color=TEXT_PRIMARY)
            p_group.add(item)
        p_group.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        p_group.move_to([3.3, -0.35, 0])

        footer_badge = make_badge(
            "换页核心哲学：原始记录进数据库零丢失，当前窗口自适应常数开销！",
            color=ACCENT_GOLD,
            font_size=16,
            max_width=12.2,
        )
        footer_badge.move_to([0, -2.25, 0])

        self.play(FadeIn(banner), run_time=0.8)
        self.play(
            FadeIn(left_box),
            Write(ltitle),
            FadeIn(api_group),
            run_time=2.0,
        )
        self.play(
            FadeIn(right_box),
            Write(rtitle),
            FadeIn(p_group),
            run_time=2.0,
        )
        self.play(FadeIn(footer_badge), run_time=0.8)
        self.wait_until_end()


# =============================================================================
# Scene 05: Benchmark & Deep Retrieval Results
# =============================================================================
class S05BenchmarkDeepRetrieval(SyncedScene):
    seg_id = "s05_benchmark_deep_retrieval"
    chapter_tag = "05 / 06"
    section_title = "MSC 长程会话与嵌套键值检索 · 超越 GPT-4 的硬核实测"
    category_label = "实证评测 · 多跳穿透"
    style_color = ACCENT_GREEN

    def construct(self):
        banner = make_badge(
            "权威基准验证：MSC 跨会话一致性突破 + 128k 嵌套多跳指针追踪",
            color=ACCENT_GREEN,
            font_size=18,
            max_width=11.6,
        )
        banner.move_to([0, 2.75, 0])

        # Left: MSC Results Table
        left_w = 5.8
        left_h = 4.2
        left_box = RoundedRectangle(
            corner_radius=0.15,
            width=left_w,
            height=left_h,
            fill_color=PANEL_BG,
            fill_opacity=0.9,
            stroke_color=ACCENT_BLUE,
            stroke_width=2.2,
        ).move_to([-3.3, -0.05, 0])

        ltitle = cn_text("多会话基准 (MSC) 事实回忆评测", font_size=18, weight="BOLD", color=ACCENT_BLUE)
        ltitle.next_to(left_box.get_top(), DOWN, buff=0.25)

        msc_data = [
            ("GPT-3.5 (4k 窗口)", "38.7 %", "0.394"),
            ("GPT-3.5 + 滚动缓冲", "41.2 %", "0.412"),
            ("GPT-3.5 + 被动 RAG", "48.5 %", "0.468"),
            ("GPT-4 (8k 窗口)", "51.4 %", "0.502"),
            ("GPT-4 + 被动 RAG", "58.6 %", "0.551"),
            ("MemGPT (GPT-3.5 底座)", "66.9 %", "0.642"),
            ("MemGPT (GPT-4 底座)", "78.3 %", "0.725"),
        ]
        t_group = VGroup()
        for name, acc, rouge in msc_data:
            is_mem = "MemGPT" in name
            c = ACCENT_GREEN if is_mem else (TEXT_PRIMARY if "GPT-4" in name else TEXT_MUTED)
            row = VGroup(
                cn_text(name, font_size=13, weight="BOLD" if is_mem else "NORMAL", color=c),
                cn_text(f"准确率: {acc}  |  ROUGE-L: {rouge}", font_size=12, color=c),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.04)
            t_group.add(row)
        t_group.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        t_group.move_to([-3.3, -0.35, 0])

        # Right: Nested KV
        right_w = 5.8
        right_h = 4.2
        right_box = RoundedRectangle(
            corner_radius=0.15,
            width=right_w,
            height=right_h,
            fill_color=PANEL_BG,
            fill_opacity=0.9,
            stroke_color=ACCENT_GREEN,
            stroke_width=2.2,
        ).move_to([3.3, -0.05, 0])

        rtitle = cn_text("嵌套键值检索 (Nested KV / 128k Tokens)", font_size=18, weight="BOLD", color=ACCENT_GREEN)
        rtitle.next_to(right_box.get_top(), DOWN, buff=0.25)

        kv_points = [
            "• 多跳指针追踪：Key_A -> Key_B -> Key_C -> UUID",
            "• 长度扩展至 128k 时传统模型断崖崩溃：",
            "  - 原生 GPT-4 (长窗口): 96% -> 跌至 18%",
            "  - 传统被动 RAG: 82% -> 跌至 15% (单跳断裂)",
            "  - 原生 GPT-3.5: 88% -> 0% (超出窗口彻底崩溃)",
            "• MemGPT 心跳链式多步检索破局：",
            "  - 始终保持在 88% 超高准确率水平！",
            "  - 局部视窗仅消耗 500 Tokens，算力极致轻量！",
        ]
        kv_group = VGroup()
        for p in kv_points:
            color = ACCENT_GREEN if "MemGPT" in p or "88%" in p else (ACCENT_CORAL if "跌至" in p else TEXT_SECONDARY)
            kv_group.add(cn_text(p, font_size=13, color=color))
        kv_group.arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        kv_group.move_to([3.3, -0.35, 0])

        badge = make_badge(
            "硬核结论：MemGPT 用 GPT-3.5 反超 GPT-4 + RAG 8.4 个百分点，128k 多跳准确率达 88%！",
            color=ACCENT_GOLD,
            font_size=16,
            max_width=12.2,
        )
        badge.move_to([0, -2.25, 0])

        self.play(FadeIn(banner), run_time=0.8)
        self.play(
            FadeIn(left_box),
            Write(ltitle),
            FadeIn(t_group),
            run_time=2.0,
        )
        self.play(
            FadeIn(right_box),
            Write(rtitle),
            FadeIn(kv_group),
            run_time=2.0,
        )
        self.play(FadeIn(badge), run_time=0.8)
        self.wait_until_end()


# =============================================================================
# Scene 06: Failure Modes, Guardrails & LLM OS Future
# =============================================================================
class S06AgentOSFuture(SyncedScene):
    seg_id = "s06_agent_os_future"
    chapter_tag = "06 / 06"
    section_title = "系统级故障防线与未来展望 · 大模型操作系统的工业演进"
    category_label = "工程护栏 · 操作系统演进"
    style_color = ACCENT_ORANGE

    def construct(self):
        banner = make_badge(
            "工业级部署故障防御：心跳熔断、双向校验与大模型操作系统演进",
            color=ACCENT_ORANGE,
            font_size=18,
            max_width=11.6,
        )
        banner.move_to([0, 2.75, 0])

        card_w, card_h = 3.65, 3.3
        c1, c1_content = make_card(
            title="心跳死循环熔断",
            bullets=[
                "• 模糊检索可能陷入递归自调用",
                "• 设立单回合最大调用阈值 (8次)",
                "• 超限强制剥夺 request_heartbeat",
                "• 注入系统警告要求立即向用户总结",
                "• 守护 API 配额与系统可用性",
            ],
            width=card_w,
            height=card_h,
            stroke_color=ACCENT_CORAL,
            stroke_width=2.0,
        )
        c1.move_to([-4.1, -0.3, 0])

        c2, c2_content = make_card(
            title="核心记忆污染防护",
            bullets=[
                "• 小模型易产生幻觉篡改用户画像",
                "• 引入强结构化 JSON Schema 限制",
                "• 记忆修改执行双向差异审核",
                "• 强制输出修改理由审计日志",
                "• 确保人设与事实的长期纯净",
            ],
            width=card_w,
            height=card_h,
            stroke_color=ACCENT_GOLD,
            stroke_width=2.0,
        )
        c2.move_to([0.0, -0.3, 0])

        c3, c3_content = make_card(
            title="LLM 操作系统未来",
            bullets=[
                "• Letta 开源演进与智能体基座",
                "• 启发 LangGraph 与 Mem0 记忆层",
                "• 虚拟内存从学术走向工业生产",
                "• 硬件与系统论对算法的降维赋能",
                "• 无限上下文数字生命正在到来",
            ],
            width=card_w,
            height=card_h,
            stroke_color=ACCENT_GREEN,
            stroke_width=2.4,
        )
        c3.move_to([4.1, -0.3, 0])

        takeaway = make_badge(
            "系统论启示：上下文从来不是不可逾越的物理牢笼，工程架构与系统设计赋予智能体永恒生命！",
            color=ACCENT_GREEN,
            font_size=16,
            max_width=12.2,
        )
        takeaway.move_to([0, -2.25, 0])

        self.play(FadeIn(banner), run_time=0.8)
        self.play(
            FadeIn(c1),
            FadeIn(c1_content),
            FadeIn(c2),
            FadeIn(c2_content),
            FadeIn(c3),
            FadeIn(c3_content),
            run_time=2.4,
        )
        self.play(FadeIn(takeaway), run_time=0.8)
        self.wait_until_end()
