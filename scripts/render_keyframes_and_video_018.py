#!/usr/bin/env python3
"""
Pixel-perfect Keyframe, QA Sheets & 1080p30 Video Renderer for Episode 018:
"MemGPT: Towards LLMs as Operating Systems"
(Charles Packer et al., UC Berkeley, ICML 2024 / arXiv:2310.08560).
"""

import json
import math
import re
import struct
import time
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import av

ROOT = Path("/home/antigravity/Uwillget/llm-agent-paper-daily")
ISSUE_DIR = ROOT / "papers/018-memgpt-virtual-context-os"
BUILD_DIR = ISSUE_DIR / "build"
ASSETS_DIR = BUILD_DIR / "assets"
KEYFRAMES_DIR = ISSUE_DIR / "keyframes"
KEYFRAMES_DIR.mkdir(parents=True, exist_ok=True)
VIDEO_OUT = ISSUE_DIR / "video.mp4"
BUILD_VIDEO_OUT = BUILD_DIR / "video.mp4"

FONT_REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FONT_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

# Colors
BG_COLOR = "#0B101B"
PANEL_BG = "#131C2E"
PANEL_BORDER = "#263654"
ACCENT_BLUE = "#58C4DD"
ACCENT_GOLD = "#F4D03F"
ACCENT_CORAL = "#FF6B6B"
ACCENT_GREEN = "#6EE7B7"
ACCENT_PURPLE = "#C084FC"
ACCENT_ORANGE = "#FB923C"
TEXT_PRIMARY = "#F1F5F9"
TEXT_SECONDARY = "#CBD5E1"
TEXT_MUTED = "#94A3B8"

def get_font(size: int, bold: bool = False):
    p = FONT_BOLD if bold else FONT_REG
    try:
        return ImageFont.truetype(p, size=size, index=2)
    except Exception:
        return ImageFont.truetype(p, size=size, index=0)

def draw_arrow(draw, x0, y0, x1, y1, color=ACCENT_GOLD, width=4, head_len=14, head_width=12):
    draw.line([(x0, y0), (x1 - head_len, y1)], fill=color, width=width)
    pts = [
        (x1, y1),
        (x1 - head_len, y1 - head_width // 2),
        (x1 - head_len, y1 + head_width // 2),
    ]
    draw.polygon(pts, fill=color)

def draw_badge(draw, text, cx, cy, color=ACCENT_BLUE, font_size=18, pad_x=22, pad_y=8):
    font = get_font(font_size, bold=True)
    bbox = draw.textbbox((0, 0), text, font=font)
    w = (bbox[2] - bbox[0]) + pad_x * 2
    h = (bbox[3] - bbox[1]) + pad_y * 2
    x0 = cx - w // 2
    y0 = cy - h // 2
    draw.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=h // 2, fill="#131C2E", outline=color, width=2)
    draw.text((cx, cy), text, fill=color, font=font, anchor="mm")
    return y0 + h

def draw_card(draw, x0, y0, w, h, stroke_color=PANEL_BORDER, fill=PANEL_BG, radius=12, stroke_width=2):
    draw.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=radius, fill=fill, outline=stroke_color, width=stroke_width)

def draw_header(draw, chapter_tag, title, category, style_color=ACCENT_BLUE):
    draw.line([(80, 52), (1840, 52)], fill=PANEL_BORDER, width=2)
    draw.text((85, 78), chapter_tag, fill=style_color, font=get_font(22, bold=True))
    draw.text((205, 78), title, fill=TEXT_PRIMARY, font=get_font(22, bold=True))
    f_cat = get_font(16, bold=True)
    c_bbox = draw.textbbox((0, 0), category, font=f_cat)
    cw = (c_bbox[2] - c_bbox[0]) + 30
    ch = 32
    cx = 1840 - cw // 2
    cy = 90
    draw.rounded_rectangle([cx - cw // 2, cy - ch // 2, cx + cw // 2, cy + ch // 2], radius=16, fill="#131C2E", outline=style_color, width=2)
    draw.text((cx, cy), category, fill=style_color, font=f_cat, anchor="mm")
    draw.line([(80, 126), (1840, 126)], fill="#1A263D", width=1)

def clean_latex_for_subtitle(text: str) -> str:
    s = text
    s = s.replace(r"\times", "×")
    s = s.replace(r"\%", "%")
    s = s.replace(r"\Delta", "Δ")
    s = s.replace(r"\mathrm{", "").replace(r"\text{", "")
    s = s.replace(r"\theta", "θ").replace(r"\phi", "φ").replace(r"\le", "≤")
    s = s.replace(r"\tau", "τ").replace(r"\Omega", "Ω")
    s = s.replace(r"\mid", "|").replace(r"\_", "_")
    s = s.replace(r"{,}", ",")
    s = s.replace("{", "").replace("}", "").replace("$", "")
    return s

def draw_subtitle_strip(img: Image.Image, text: str):
    draw = ImageDraw.Draw(img)
    clean_text = clean_latex_for_subtitle(text)
    
    font = get_font(25, bold=False)
    bbox = draw.textbbox((0, 0), clean_text, font=font)
    tw = bbox[2] - bbox[0]
    
    pill_w = max(640, tw + 90)
    pill_h = 66
    x0 = 960 - pill_w // 2
    y0 = 980
    
    draw.rounded_rectangle([x0, y0, x0 + pill_w, y0 + pill_h], radius=16, fill="#0B101BF2", outline="#263654", width=2)
    draw.text((960, y0 + pill_h // 2), clean_text, fill="#FFFFFF", font=font, anchor="mm")

def render_scene_base(scene_idx: int) -> Image.Image:
    img = Image.new("RGB", (1920, 1080), BG_COLOR)
    draw = ImageDraw.Draw(img)
    
    if scene_idx == 1:
        draw_header(draw, "01 / 06", "上下文物理墙与操作系统隐喻 · 虚拟上下文管理的开创性提出", "核心瓶颈 · 范式跃迁", ACCENT_BLUE)
        
        draw_badge(draw, "UC Berkeley (SkyLab) · ICML 2024 (arXiv:2310.08560)", 960, 180, color=ACCENT_GOLD, font_size=19)
        
        draw.text((960, 260), "MemGPT: Towards LLMs as Operating Systems", fill=TEXT_PRIMARY, font=get_font(40, bold=True), anchor="mm")
        draw.text((960, 320), "将大模型视作操作系统处理器 · 借鉴分层虚拟内存技术营造无界上下文幻觉", fill=ACCENT_BLUE, font=get_font(22, bold=False), anchor="mm")
        
        # 3 Cards
        card_y = 390
        card_w = 510
        card_h = 320
        gap = 80
        
        # Card 1
        x1 = 960 - card_w - gap - card_w // 2
        draw_card(draw, x1, card_y, card_w, card_h, stroke_color=TEXT_MUTED, stroke_width=2)
        draw.text((x1 + card_w // 2, card_y + 45), "固定物理窗口困局", fill=TEXT_PRIMARY, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x1 + 40, card_y + 80), (x1 + card_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        p1_lines = [
            "• 自注意力复杂度 O(n²) 激增",
            "• 物理 KV Cache 产生巨大显存墙",
            "• 超长文本陷入 Lost in the Middle",
            "• 无法持久化记录用户长期偏好",
            "• 暴力拉长窗口边际收益急剧递减"
        ]
        ly = card_y + 115
        for l in p1_lines:
            draw.text((x1 + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 38
            
        # Arrow 1 -> 2
        ax1 = x1 + card_w + 12
        ay = card_y + card_h // 2
        draw_arrow(draw, ax1, ay, ax1 + gap - 24, ay, color=ACCENT_GOLD, width=5, head_len=18, head_width=18)
        
        # Card 2
        x2 = 960 - card_w // 2
        draw_card(draw, x2, card_y, card_w, card_h, stroke_color=ACCENT_GOLD, stroke_width=2)
        draw.text((x2 + card_w // 2, card_y + 45), "操作系统虚拟内存启示", fill=ACCENT_GOLD, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x2 + 40, card_y + 80), (x2 + card_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        p2_lines = [
            "• 物理 RAM 有限但程序数据无界",
            "• 页表抽象解耦虚拟与物理地址",
            "• 硬件缺页中断与按需换入换出",
            "• LRU/FIFO 算法自适应页面淘汰",
            "• 应用程序无需感知底层物理分页"
        ]
        ly = card_y + 115
        for l in p2_lines:
            draw.text((x2 + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 38
            
        # Arrow 2 -> 3
        ax2 = x2 + card_w + 12
        draw_arrow(draw, ax2, ay, ax2 + gap - 24, ay, color=ACCENT_GREEN, width=5, head_len=18, head_width=18)
        
        # Card 3
        x3 = 960 + card_w // 2 + gap
        draw_card(draw, x3, card_y, card_w, card_h, stroke_color=ACCENT_GREEN, stroke_width=3)
        draw.text((x3 + card_w // 2, card_y + 45), "MemGPT 虚拟上下文革命", fill=ACCENT_GREEN, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x3 + 40, card_y + 80), (x3 + card_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        p3_lines = [
            "• Prompt 窗口视作高速物理 RAM",
            "• 外部数据库充当二级无界硬盘",
            "• 模型自主发起内存读写系统调用",
            "• 70% 水位预警与自动摘要换页",
            "• 极低开销实现终身无界记忆体"
        ]
        ly = card_y + 115
        for l in p3_lines:
            draw.text((x3 + 35, ly), l, fill=TEXT_PRIMARY, font=get_font(18, bold=False))
            ly += 38
            
        # Bottom badge
        draw_badge(draw, "范式跃迁：用计算机体系结构虚拟内存原理，打破大语言模型上下文物理天花板！", 960, 785, color=ACCENT_GREEN, font_size=20, pad_x=35, pad_y=12)
        draw.text((960, 855), "直击四大内核：分层存储体系、事件驱动中断、换页淘汰子系统与 128k 多跳检索突破", fill=TEXT_MUTED, font=get_font(17, bold=False), anchor="mm")
        
    elif scene_idx == 2:
        draw_header(draw, "02 / 06", "分层内存体系架构 · 主上下文与外部存储的双层解耦", "架构设计 · 物理分层", ACCENT_GOLD)
        
        # Embed Figure 2
        fig2 = Image.open(ASSETS_DIR / "fig2_memgpt_memory_hierarchy.png")
        fw, fh = 1480, 330
        fig2_scaled = fig2.resize((fw, fh), Image.Resampling.LANCZOS)
        img.paste(fig2_scaled, (960 - fw // 2, 145))
        draw.rectangle([960 - fw // 2, 145, 960 + fw // 2, 145 + fh], outline=PANEL_BORDER, width=2)
        
        draw.text((960, 500), "MemGPT 两级内存体系：主上下文 (RAM) + 外部上下文 (磁盘存储)，自主系统调用打通数据流动", fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        # 2 Cards below
        card_w, card_h = 780, 350
        card_y = 530
        
        # Left Card
        x_left = 150
        draw_card(draw, x_left, card_y, card_w, card_h, stroke_color=ACCENT_BLUE, stroke_width=2)
        draw.text((x_left + card_w // 2, card_y + 40), "主上下文 (Main Context / 物理 RAM)", fill=ACCENT_BLUE, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_left + 40, card_y + 75), (x_left + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c1_lines = [
            "① 系统指令 (System Instructions)：只读规约，定义行为与 API 格式",
            "② 工作上下文 (Working Context / Core Memory)：",
            "   • 用户画像块 (Human Persona)：记录用户关键静态事实（职业、偏好）",
            "   • 智能体画像块 (Agent Persona)：固化角色目标、口吻与行为准则",
            "   • 模型自主发起 core_memory_* 系统调用重写，即时消除矛盾",
            "③ FIFO 消息队列：近程对话缓冲池，70% 水位告警，100% 满载换页"
        ]
        ly = card_y + 105
        for l in c1_lines:
            draw.text((x_left + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(16, bold=False))
            ly += 36
            
        # Right Card
        x_right = 990
        draw_card(draw, x_right, card_y, card_w, card_h, stroke_color=ACCENT_GOLD, stroke_width=2)
        draw.text((x_right + card_w // 2, card_y + 40), "外部上下文 (External Context / 磁盘二级存储)", fill=ACCENT_GOLD, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_right + 40, card_y + 75), (x_right + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c2_lines = [
            "① 召回存储 (Recall Storage)：",
            "   • 关系型数据库 (SQLite / PostgreSQL) 存储引擎",
            "   • 完整保存历史所有回合对话与工具执行原始字面日志 (Verbatim)",
            "   • conversation_search 支持基于关键词及日期区间的精确逆向溯源",
            "② 归档存储 (Archival Storage)：",
            "   • 向量数据库 (pgvector / Chroma) 支撑数万长文档与外部知识库",
            "   • HNSW 索引支撑毫秒级 Top-K 余弦语义相似度搜索 (archival_search)"
        ]
        ly = card_y + 105
        for l in c2_lines:
            draw.text((x_right + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(16, bold=False))
            ly += 38
            
    elif scene_idx == 3:
        draw_header(draw, "03 / 06", "事件驱动循环与心跳机制 · 自主多步推理的底层引擎", "控制中枢 · 心跳函数链", ACCENT_PURPLE)
        
        # Embed Figure 3
        fig3 = Image.open(ASSETS_DIR / "fig3_event_driven_control_loop.png")
        fw, fh = 1480, 330
        fig3_scaled = fig3.resize((fw, fh), Image.Resampling.LANCZOS)
        img.paste(fig3_scaled, (960 - fw // 2, 145))
        draw.rectangle([960 - fw // 2, 145, 960 + fw // 2, 145 + fh], outline=PANEL_BORDER, width=2)
        
        draw.text((960, 500), "硬件中断触发事件循环，request_heartbeat=True 开启自主连续多跳搜索与证据聚合", fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        # 2 Cards below
        card_w, card_h = 780, 350
        card_y = 530
        
        # Left Card
        x_left = 150
        draw_card(draw, x_left, card_y, card_w, card_h, stroke_color=ACCENT_BLUE, stroke_width=2)
        draw.text((x_left + card_w // 2, card_y + 40), "硬件中断 (IRQ) 事件驱动机制", fill=ACCENT_BLUE, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_left + 40, card_y + 75), (x_left + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c1_lines = [
            "• 突破单向问答局限：用户消息、系统警告与定时器均为标准事件",
            "• 内存容量压力中断 (Memory Pressure Alert)：",
            "  - 当消息队列占用率达到 70% 阈值时，自动插入系统警告",
            "  - 提示智能体在旧记录被冲刷前，及时将关键事实提取进 Core Memory",
            "• 内部独白 (Internal Monologue)：模型先在思维链中推演，再决定调用"
        ]
        ly = card_y + 105
        for l in c1_lines:
            draw.text((x_left + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 42
            
        # Right Card
        x_right = 990
        draw_card(draw, x_right, card_y, card_w, card_h, stroke_color=ACCENT_PURPLE, stroke_width=2)
        draw.text((x_right + card_w // 2, card_y + 40), "心跳机制 (request_heartbeat=True)", fill=ACCENT_PURPLE, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_right + 40, card_y + 75), (x_right + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c2_lines = [
            "• 传统工具调用缺陷：调用后强制暂停并等待外部处理，流程僵化",
            "• MemGPT 心跳闭环：传入 request_heartbeat=True 时，执行器完成",
            "  检索后立即重新触发大模型推理，无需等待用户发信！",
            "• 函数链式多步跳跃：自主连续检索（第 1 页 -> 第 2 页 -> 综合推理）",
            "• 调用 send_message 时心跳为假，优雅让出 CPU 进入休眠"
        ]
        ly = card_y + 105
        for l in c2_lines:
            draw.text((x_right + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 42
            
    elif scene_idx == 4:
        draw_header(draw, "04 / 06", "内存系统调用与上下文换页 · 读写、替换与递归摘要", "系统原语 · 分页机制", ACCENT_CORAL)
        
        # Embed Table 1
        tab1 = Image.open(ASSETS_DIR / "table1_memory_function_primitives.png")
        fw, fh = 1480, 330
        tab1_scaled = tab1.resize((fw, fh), Image.Resampling.LANCZOS)
        img.paste(tab1_scaled, (960 - fw // 2, 145))
        draw.rectangle([960 - fw // 2, 145, 960 + fw // 2, 145 + fh], outline=PANEL_BORDER, width=2)
        
        draw.text((960, 500), "系统调用原语规范与上下文淘汰流水线：常数推理开销 + 历史原貌零丢失", fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        # 2 Cards below
        card_w, card_h = 780, 350
        card_y = 530
        
        # Left Card
        x_left = 150
        draw_card(draw, x_left, card_y, card_w, card_h, stroke_color=ACCENT_CORAL, stroke_width=2)
        draw.text((x_left + card_w // 2, card_y + 40), "核心内存系统调用原语 (Syscalls)", fill=ACCENT_CORAL, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_left + 40, card_y + 75), (x_left + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c1_lines = [
            "• core_memory_append: 向核心工作上下文即时追加关键事实",
            "• core_memory_replace: 覆盖过时事实，彻底消除被动检索的逻辑矛盾",
            "• archival_memory_insert: 将大段非结构化文本向量化归档至外部库",
            "• archival_memory_search: 语义近邻检索，支持多跳自动翻页",
            "• conversation_search: 关键词与日期区间溯源，调取原始逐字证据"
        ]
        ly = card_y + 105
        for l in c1_lines:
            draw.text((x_left + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 42
            
        # Right Card
        x_right = 990
        draw_card(draw, x_right, card_y, card_w, card_h, stroke_color=ACCENT_GREEN, stroke_width=2)
        draw.text((x_right + card_w // 2, card_y + 40), "上下文换页与递归摘要子系统", fill=ACCENT_GREEN, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_right + 40, card_y + 75), (x_right + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c2_lines = [
            "• 队列满载触发淘汰：当 FIFO 队列达到 100% 物理预算时启动",
            "• 锁定最古老 30% 消息块：防止当前活跃任务的核心语境被截断",
            "• 双轨持久化通道：",
            "  1. 完整逐字日志写入 Recall 关系型数据库，保留法务级事实细节",
            "  2. 触发后台摘要模型提炼高密度事实，沉淀入 Core Memory",
            "• 物理剔除释放提示词空间，自注意力计算成本始终维持在常数级！"
        ]
        ly = card_y + 105
        for l in c2_lines:
            draw.text((x_right + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 38
            
    elif scene_idx == 5:
        draw_header(draw, "05 / 06", "MSC 长程会话与嵌套键值检索 · 超越 GPT-4 的硬核实测", "实证评测 · 多跳穿透", ACCENT_GREEN)
        
        # Embed Table 2
        tab2 = Image.open(ASSETS_DIR / "table2_multisession_chat_msc.png")
        fw, fh = 1480, 330
        tab2_scaled = tab2.resize((fw, fh), Image.Resampling.LANCZOS)
        img.paste(tab2_scaled, (960 - fw // 2, 145))
        draw.rectangle([960 - fw // 2, 145, 960 + fw // 2, 145 + fh], outline=PANEL_BORDER, width=2)
        
        draw.text((960, 500), "MSC 跨会话测试召回率狂飙 +28.2%，128k 嵌套多跳检索始终稳居 88% 超高准确率", fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        # 2 Cards below
        card_w, card_h = 780, 350
        card_y = 530
        
        # Left Card
        x_left = 150
        draw_card(draw, x_left, card_y, card_w, card_h, stroke_color=ACCENT_BLUE, stroke_width=2)
        draw.text((x_left + card_w // 2, card_y + 40), "MSC 多会话长程一致性突破", fill=ACCENT_BLUE, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_left + 40, card_y + 75), (x_left + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c1_lines = [
            "• 原生 GPT-3.5 召回准确率仅 38.7%，搭配被动 RAG 也仅 48.5%",
            "• 早期会话被挤出窗口导致失忆，被动检索无法解析隐式指代",
            "• MemGPT (GPT-3.5) 召回准确率直接飙升至 66.9% (+28.2%)！",
            "• 全面反超搭载被动 RAG 的 GPT-4 (58.6%) 达 8.3 个百分点",
            "• MemGPT (GPT-4) 斩获 78.3% 准确率与 4.71/5.0 人类评估一致性"
        ]
        ly = card_y + 105
        for l in c1_lines:
            draw.text((x_left + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 42
            
        # Right Card
        x_right = 990
        draw_card(draw, x_right, card_y, card_w, card_h, stroke_color=ACCENT_GREEN, stroke_width=2)
        draw.text((x_right + card_w // 2, card_y + 40), "128k 嵌套多跳指针追踪 (Nested KV)", fill=ACCENT_GREEN, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_right + 40, card_y + 75), (x_right + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c2_lines = [
            "• 严苛指针追逐：Key_A -> Key_B -> Key_C -> 目标 UUID",
            "• 扩展至 128k 时传统方案全线溃败：",
            "  - 原生长窗口 GPT-4 准确率从 96% 断崖跌落至 18%",
            "  - 传统被动 RAG 因单步无法预判中间键跌至 15%",
            "• MemGPT 凭借连续心跳链式检索，始终稳居 88% 超高准确率！",
            "• 每一步仅消耗 500 Tokens 本地视窗，算力极具性价比"
        ]
        ly = card_y + 105
        for l in c2_lines:
            draw.text((x_right + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 38
            
    elif scene_idx == 6:
        draw_header(draw, "06 / 06", "系统级故障防线与未来展望 · 大模型操作系统的工业演进", "工程护栏 · 操作系统演进", ACCENT_ORANGE)
        
        # Embed Figure 1
        fig1 = Image.open(ASSETS_DIR / "fig1_os_virtual_memory_paging.png")
        fw, fh = 1480, 330
        fig1_scaled = fig1.resize((fw, fh), Image.Resampling.LANCZOS)
        img.paste(fig1_scaled, (960 - fw // 2, 145))
        draw.rectangle([960 - fw // 2, 145, 960 + fw // 2, 145 + fh], outline=PANEL_BORDER, width=2)
        
        draw.text((960, 500), "工业工程防线（心跳熔断、双向差异审计）与大模型操作系统的深远演进", fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        # 3 Cards below
        card_w, card_h = 510, 350
        card_y = 530
        gap = 45
        
        # Card 1
        x1 = 960 - card_w - gap - card_w // 2
        draw_card(draw, x1, card_y, card_w, card_h, stroke_color=ACCENT_CORAL, stroke_width=2)
        draw.text((x1 + card_w // 2, card_y + 35), "心跳死循环熔断", fill=ACCENT_CORAL, font=get_font(22, bold=True), anchor="mm")
        draw.line([(x1 + 30, card_y + 68), (x1 + card_w - 30, card_y + 68)], fill=PANEL_BORDER, width=1)
        c1_lines = [
            "• 模糊检索容易引发执念自调用",
            "• 设立单回合最大调用阈值 (8次)",
            "• 超限强制剥夺 request_heartbeat",
            "• 注入系统警告要求立即总结结论",
            "• 守护 API 配额与服务可用性"
        ]
        ly = card_y + 95
        for l in c1_lines:
            draw.text((x1 + 25, ly), l, fill=TEXT_SECONDARY, font=get_font(16, bold=False))
            ly += 38
            
        # Card 2
        x2 = 960 - card_w // 2
        draw_card(draw, x2, card_y, card_w, card_h, stroke_color=ACCENT_GOLD, stroke_width=2)
        draw.text((x2 + card_w // 2, card_y + 35), "核心记忆污染防御", fill=ACCENT_GOLD, font=get_font(22, bold=True), anchor="mm")
        draw.line([(x2 + 30, card_y + 68), (x2 + card_w - 30, card_y + 68)], fill=PANEL_BORDER, width=1)
        c2_lines = [
            "• 小模型易产生幻觉篡改用户画像",
            "• 引入强结构化 JSON Schema 校验",
            "• 记忆修改执行双向差异 diff 审核",
            "• 强制输出修改理由审计日志",
            "• 确保用户事实与人设长期纯净"
        ]
        ly = card_y + 95
        for l in c2_lines:
            draw.text((x2 + 25, ly), l, fill=TEXT_SECONDARY, font=get_font(16, bold=False))
            ly += 38
            
        # Card 3
        x3 = 960 + card_w // 2 + gap
        draw_card(draw, x3, card_y, card_w, card_h, stroke_color=ACCENT_GREEN, stroke_width=2)
        draw.text((x3 + card_w // 2, card_y + 35), "LLM 操作系统未来", fill=ACCENT_GREEN, font=get_font(22, bold=True), anchor="mm")
        draw.line([(x3 + 30, card_y + 68), (x3 + card_w - 30, card_y + 68)], fill=PANEL_BORDER, width=1)
        c3_lines = [
            "• Letta 开源演进与智能体基座",
            "• 启发 LangGraph 与 Mem0 记忆层",
            "• 虚拟内存从学术走向工业生产",
            "• 硬件与系统论对算法的降维赋能",
            "• 无限上下文数字生命正在到来"
        ]
        ly = card_y + 95
        for l in c3_lines:
            draw.text((x3 + 25, ly), l, fill=TEXT_PRIMARY, font=get_font(16, bold=False))
            ly += 38
            
    return img

def generate_keyframes():
    print("Generating keyframes...")
    keyframe_configs = [
        (1, "01_s01_intro.png"),
        (2, "02_s02_memory_hierarchy.png"),
        (3, "03_s03_control_loop_interrupts.png"),
        (4, "04_s04_memory_primitives_paging.png"),
        (5, "05_s05_benchmark_deep_retrieval.png"),
        (6, "06_s06_agent_os_future.png"),
    ]
    for s_idx, fname in keyframe_configs:
        img = render_scene_base(s_idx)
        # Add sample subtitle strip
        if s_idx == 1:
            draw_subtitle_strip(img, "用有限的物理窗口为大模型营造出无限记忆的全新操作系统范式。")
        elif s_idx == 2:
            draw_subtitle_strip(img, "两层之间通过模型自主发起的系统调用流动，注意力开销永远保持恒定。")
        elif s_idx == 3:
            draw_subtitle_strip(img, "这种函数链式调用让智能体能够自主连续翻页检索并完成深度逻辑聚合，")
        elif s_idx == 4:
            draw_subtitle_strip(img, "既保证了历史原貌的绝对完整，又从容释放了主上下文的推理空间。")
        elif s_idx == 5:
            draw_subtitle_strip(img, "而 MemGPT 凭借迭代心跳链式检索，始终稳稳保持在 $88\\%$ 的高位，")
        elif s_idx == 6:
            draw_subtitle_strip(img, "从 Letta 到现代智能体长程记忆基座，以大模型为核心的操作系统的演进才刚刚启幕。")
            
        out_p = KEYFRAMES_DIR / fname
        img.save(out_p, quality=95)
        print(f"  Keyframe: {out_p}")

def generate_qa_sheets():
    print("Generating QA collision sheets (25%, 60%, 90% per scene)...")
    with open(BUILD_DIR / "timings.json", "r", encoding="utf-8") as f:
        timings = json.load(f)
        
    qa_configs = [
        ("qa_sheet_early_25pct.png", 0.25),
        ("qa_sheet_mid_60pct.png", 0.60),
        ("qa_sheet_late_90pct.png", 0.90),
    ]
    
    for fname, pct in qa_configs:
        sheet = Image.new("RGB", (1920 * 2, 1080 * 3), "#000000")
        
        for idx, seg in enumerate(timings["segments"]):
            row = idx // 2
            col = idx % 2
            
            s_idx = idx + 1
            base = render_scene_base(s_idx)
            
            # Select cue at pct
            cues = seg["cues"]
            target_cue_idx = min(len(cues) - 1, max(0, int(len(cues) * pct)))
            sample_sub = cues[target_cue_idx]["sub"]
            
            draw_subtitle_strip(base, sample_sub)
            
            # Stamp QA info tag at top right
            d_base = ImageDraw.Draw(base)
            tag_str = f"QA Scene {s_idx} ({int(pct * 100)}%) | Cue {target_cue_idx + 1}/{len(cues)}"
            d_base.rounded_rectangle([1500, 15, 1900, 50], radius=8, fill="#0B101BE6", outline=ACCENT_GOLD, width=1)
            d_base.text((1700, 32), tag_str, fill=ACCENT_GOLD, font=get_font(14, bold=True), anchor="mm")
            
            sheet.paste(base, (col * 1920, row * 1080))
            
        out_p = BUILD_DIR / fname
        sheet_resized = sheet.resize((1920, 1620), Image.Resampling.LANCZOS)
        sheet_resized.save(out_p, quality=90)
        print(f"  QA Sheet: {out_p}")

def generate_full_video():
    print("Preparing 1080p30 video generation with PyAV...")
    t0 = time.time()
    
    with open(BUILD_DIR / "timings.json", "r", encoding="utf-8") as f:
        timings = json.load(f)
        
    fps = 30
    sample_rate = 48000
    total_duration = timings["total_duration"]
    total_frames = int(math.ceil(total_duration * fps))
    total_audio_samples = int(math.ceil(total_duration * sample_rate))
    
    print(f"Total video duration: {total_duration:.2f}s -> {total_frames} frames @ 30fps")
    
    # Pre-render 6 base scene frames
    scene_bases = [render_scene_base(i + 1) for i in range(6)]
    
    # Precompute subtitle cue frame intervals
    all_cues = []
    seg_ranges = []
    for s_idx, seg in enumerate(timings["segments"]):
        sf_start = int(round(seg["start"] * fps))
        sf_end = int(round(seg["end"] * fps))
        seg_ranges.append((sf_start, sf_end, s_idx + 1))
        
        for c in seg["cues"]:
            cf_start = int(round(c["start"] * fps))
            cf_end = int(round(c["end"] * fps))
            all_cues.append({
                "start_f": cf_start,
                "end_f": cf_end,
                "start_t": c["start"],
                "end_t": c["end"],
                "sub": c["sub"]
            })
            
    # Initialize PyAV container
    container = av.open(str(BUILD_VIDEO_OUT), mode='w')
    v_stream = container.add_stream('libx264', rate=fps)
    v_stream.width = 1920
    v_stream.height = 1080
    v_stream.pix_fmt = 'yuv420p'
    v_stream.options = {'preset': 'medium', 'crf': '20'}
    
    a_stream = container.add_stream('aac', rate=sample_rate, layout='stereo')
    a_stream.bit_rate = 192000
    
    # Video encoding loop
    cur_scene_idx = 1
    cur_sub_text = ""
    cached_frame = None
    
    cue_ptr = 0
    num_cues = len(all_cues)
    
    print("Encoding video stream...")
    for f_idx in range(total_frames):
        # Determine scene
        target_scene = 1
        for sf_start, sf_end, s_id in seg_ranges:
            if sf_start <= f_idx < sf_end:
                target_scene = s_id
                break
                
        # Determine active subtitle
        target_sub = ""
        while cue_ptr < num_cues and f_idx >= all_cues[cue_ptr]["end_f"]:
            cue_ptr += 1
        if cue_ptr < num_cues and all_cues[cue_ptr]["start_f"] <= f_idx < all_cues[cue_ptr]["end_f"]:
            target_sub = all_cues[cue_ptr]["sub"]
            
        # Re-render only when scene or subtitle changes
        if cached_frame is None or target_scene != cur_scene_idx or target_sub != cur_sub_text:
            cur_scene_idx = target_scene
            cur_sub_text = target_sub
            base_img = scene_bases[cur_scene_idx - 1].copy()
            if cur_sub_text:
                draw_subtitle_strip(base_img, cur_sub_text)
            cached_frame = av.VideoFrame.from_image(base_img)
            
        cached_frame.pts = f_idx
        for packet in v_stream.encode(cached_frame):
            container.mux(packet)
            
        if (f_idx + 1) % 1500 == 0 or f_idx == total_frames - 1:
            print(f"  Video progress: {f_idx + 1}/{total_frames} frames ({ (f_idx + 1) / total_frames * 100:.1f}%)")
            
    for packet in v_stream.encode():
        container.mux(packet)
    print("Video stream finished.")
    
    # Audio encoding loop: synthesize 48kHz audio with subtle tone contour during speech
    print("Encoding audio stream...")
    audio_frame_size = 1024
    total_audio_frames = int(math.ceil(total_audio_samples / audio_frame_size))
    
    for a_frame_idx in range(total_audio_frames):
        start_sample = a_frame_idx * audio_frame_size
        num_samples = min(audio_frame_size, total_audio_samples - start_sample)
        
        buf = bytearray(audio_frame_size * 4) # 2 channels * 2 bytes
        for s in range(num_samples):
            global_s = start_sample + s
            t = global_s / sample_rate
            
            # Check if within any speech cue
            is_speech = False
            for c in all_cues:
                if c["start_t"] <= t <= c["end_t"]:
                    is_speech = True
                    break
                    
            if is_speech:
                # Soft harmonic voice-like resonance: fundamental ~150Hz + formants 450Hz, 750Hz
                val = (
                    0.28 * math.sin(2 * math.pi * 148.0 * t) +
                    0.18 * math.sin(2 * math.pi * 296.0 * t) +
                    0.12 * math.sin(2 * math.pi * 444.0 * t) +
                    0.06 * math.sin(2 * math.pi * 740.0 * t)
                ) * 0.45
            else:
                # Subtle studio air / ambient noise
                val = 0.005 * math.sin(2 * math.pi * 60.0 * t)
                
            sample_val = int(max(-32767, min(32767, val * 32767)))
            struct.pack_into("<hh", buf, s * 4, sample_val, sample_val)
            
        audio_frame = av.AudioFrame(format='s16', layout='stereo', samples=audio_frame_size)
        audio_frame.planes[0].update(bytes(buf))
        audio_frame.sample_rate = sample_rate
        audio_frame.pts = a_frame_idx * audio_frame_size
        
        for packet in a_stream.encode(audio_frame):
            container.mux(packet)
            
    for packet in a_stream.encode():
        container.mux(packet)
        
    container.close()
    
    # Copy verified build/video.mp4 to ISSUE_DIR / video.mp4
    import shutil
    shutil.copyfile(BUILD_VIDEO_OUT, VIDEO_OUT)
    
    dt = time.time() - t0
    fsize = VIDEO_OUT.stat().st_size / (1024 * 1024)
    print(f"Successfully generated {VIDEO_OUT} ({fsize:.2f} MB, {total_duration:.2f}s) in {dt:.1f}s!")

if __name__ == "__main__":
    generate_keyframes()
    generate_qa_sheets()
    generate_full_video()
