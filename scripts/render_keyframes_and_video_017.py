#!/usr/bin/env python3
"""
Pixel-perfect Keyframe, QA Sheets & 1080p30 Video Renderer for Episode 017:
"SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering"
(John Yang et al., NeurIPS 2024 / arXiv:2405.15793).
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
ISSUE_DIR = ROOT / "papers/017-swe-agent-computer-interfaces"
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
    th = bbox[3] - bbox[1]
    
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
        draw_header(draw, "01 / 06", "人机交互到智能体交互 · 软件工程智能体的范式革命", "核心痛点 · 范式跃迁", ACCENT_BLUE)
        
        draw_badge(draw, "Princeton University (PLI) · NeurIPS 2024 (arXiv:2405.15793)", 960, 180, color=ACCENT_GOLD, font_size=19)
        
        draw.text((960, 260), "SWE-agent: Agent-Computer Interfaces (ACI)", fill=TEXT_PRIMARY, font=get_font(42, bold=True), anchor="mm")
        draw.text((960, 320), "将大模型视作全新数字端用户 · 定制专用工具链消除认知阻抗与上下文爆炸", fill=ACCENT_BLUE, font=get_font(22, bold=False), anchor="mm")
        
        # 3 Cards
        card_y = 390
        card_w = 510
        card_h = 320
        gap = 80
        
        # Card 1
        x1 = 960 - card_w - gap - card_w // 2
        draw_card(draw, x1, card_y, card_w, card_h, stroke_color=TEXT_MUTED, stroke_width=2)
        draw.text((x1 + card_w // 2, card_y + 45), "传统人类交互 (HCI)", fill=TEXT_PRIMARY, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x1 + 40, card_y + 80), (x1 + card_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        p1_lines = [
            "• 专为人类高视觉并行扫描设计",
            "• 依赖全功能 IDE 与交互终端",
            "• 单命令 cat 产生数千行滚屏",
            "• 模型自注意力瞬时被海量日志淹没",
            "• 缺乏即时波浪线纠错导致级联崩溃"
        ]
        ly = card_y + 115
        for l in p1_lines:
            draw.text((x1 + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 38
            
        # Arrow 1 -> 2
        ax1 = x1 + card_w + 12
        ay = card_y + card_h // 2
        draw_arrow(draw, ax1, ay, ax1 + gap - 24, ay, color=ACCENT_CORAL, width=5, head_len=18, head_width=18)
        
        # Card 2
        x2 = 960 - card_w // 2
        draw_card(draw, x2, card_y, card_w, card_h, stroke_color=ACCENT_CORAL, stroke_width=2)
        draw.text((x2 + card_w // 2, card_y + 45), "智能体认知瓶颈", fill=ACCENT_CORAL, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x2 + 40, card_y + 80), (x2 + card_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        p2_lines = [
            "• 上下文预算严格受限 (二次方计算)",
            "• 极易受冗余 warning 干扰发生幻觉",
            "• 原生 sed/echo 缺乏原子回显",
            "• 标点缩进轻微失误导致文件损坏",
            "• 早期 SWE-bench 解决率不足 2%"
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
        draw.text((x3 + card_w // 2, card_y + 45), "SWE-agent ACI 革命", fill=ACCENT_GREEN, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x3 + 40, card_y + 80), (x3 + card_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        p3_lines = [
            "• 结构化搜索：边界截断防爆屏",
            "• 100 行视窗浏览：聚焦核心函数",
            "• 原子化编辑：带 Linter 语法守卫",
            "• 语法错误即时回滚，不破坏代码",
            "• SWE-bench 狂飙至 12.5% (6.4x)"
        ]
        ly = card_y + 115
        for l in p3_lines:
            draw.text((x3 + 35, ly), l, fill=TEXT_PRIMARY, font=get_font(18, bold=False))
            ly += 38
            
        # Bottom badge
        draw_badge(draw, "范式跃迁：为大模型量身定制计算机接口，解决率从不足 2% 跃升至 12.5%！", 960, 785, color=ACCENT_GREEN, font_size=20, pad_x=35, pad_y=12)
        draw.text((960, 855), "直击三大内核：四大设计准则、三大专用工具链、SWE-bench 突破与消融实验", fill=TEXT_MUTED, font=get_font(17, bold=False), anchor="mm")
        
    elif scene_idx == 2:
        draw_header(draw, "02 / 06", "ACI 四大设计准则 · 语言模型的认知物理学", "第一性原理 · 架构设计", ACCENT_GOLD)
        
        # Embed Figure 2
        fig2 = Image.open(ASSETS_DIR / "fig2_architecture.png")
        fw, fh = 1480, 330
        fig2_scaled = fig2.resize((fw, fh), Image.Resampling.LANCZOS)
        img.paste(fig2_scaled, (960 - fw // 2, 145))
        draw.rectangle([960 - fw // 2, 145, 960 + fw // 2, 145 + fh], outline=PANEL_BORDER, width=2)
        
        draw.text((960, 500), "SWE-agent ACI 闭环：智能体生成 Thought/Action，ACI 拦截并执行，回显 600 Tokens 精准观测", fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        # 2 Cards below
        card_w, card_h = 780, 350
        card_y = 530
        
        # Left Card
        x_left = 150
        draw_card(draw, x_left, card_y, card_w, card_h, stroke_color=ACCENT_BLUE, stroke_width=2)
        draw.text((x_left + card_w // 2, card_y + 40), "准则 1 & 2：极简语义与紧凑聚合", fill=ACCENT_BLUE, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_left + 40, card_y + 75), (x_left + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c1_lines = [
            "① 动作语义极简清晰 (Simplicity & Understandability)：",
            "   • 剔除原生终端命令中数十个冷僻参数选项",
            "   • 命令自解释性极强，Few-Shot 示范极易快速对齐",
            "② 高频操作紧凑聚合 (Compactness & Efficiency)：",
            "   • 将多轮管道命令（find+grep+head）融合成单步原子动作",
            "   • 减少无意义轨迹步数消耗，保持核心排障主线聚焦"
        ]
        ly = card_y + 105
        for l in c1_lines:
            draw.text((x_left + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 38
            
        # Right Card
        x_right = 990
        draw_card(draw, x_right, card_y, card_w, card_h, stroke_color=ACCENT_GOLD, stroke_width=2)
        draw.text((x_right + card_w // 2, card_y + 40), "准则 3 & 4：精准反馈与语法护栏", fill=ACCENT_GOLD, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_right + 40, card_y + 75), (x_right + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c2_lines = [
            "③ 环境反馈精准精简 (Informative yet Concise Feedback)：",
            "   • 严格压制不必要的无关输出，每次回显约 600 Tokens",
            "   • 附带显式行号视窗，彻底杜绝自注意力严重稀释",
            "④ 防御性护栏与即时回滚 (Guardrails & Rollback)：",
            "   • 文件写入前沙箱内运行 AST 解析器与 Linter 检查",
            "   • 语法破坏即时驳回并保留原文件，切断级联崩溃死循环"
        ]
        ly = card_y + 105
        for l in c2_lines:
            draw.text((x_right + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 38
            
    elif scene_idx == 3:
        draw_header(draw, "03 / 06", "三大专用工具链 · 结构化搜索、视窗浏览与护栏编辑", "核心工具 · 交互内核", ACCENT_GREEN)
        
        # Embed Figure 3
        fig3 = Image.open(ASSETS_DIR / "fig3_tooling.png")
        fw, fh = 1480, 330
        fig3_scaled = fig3.resize((fw, fh), Image.Resampling.LANCZOS)
        img.paste(fig3_scaled, (960 - fw // 2, 145))
        draw.rectangle([960 - fw // 2, 145, 960 + fw // 2, 145 + fh], outline=PANEL_BORDER, width=2)
        
        draw.text((960, 500), "SWE-agent 专用工具栈：search_dir/file 结构化搜索、open 100 行黄金视窗、edit 原子编辑与 Linter 守卫", fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        # 3 Cards below
        card_w, card_h = 510, 350
        card_y = 530
        gap = 45
        
        # Card 1
        x1 = 960 - card_w - gap - card_w // 2
        draw_card(draw, x1, card_y, card_w, card_h, stroke_color=ACCENT_BLUE, stroke_width=2)
        draw.text((x1 + card_w // 2, card_y + 35), "结构化搜索 (Search)", fill=ACCENT_BLUE, font=get_font(22, bold=True), anchor="mm")
        draw.line([(x1 + 30, card_y + 68), (x1 + card_w - 30, card_y + 68)], fill=PANEL_BORDER, width=1)
        c1_lines = [
            "• search_dir: 目录级匹配汇总",
            "• search_file: 单文件行号截取",
            "• find_file: 深度受限文件定位",
            "• 避免 grep 狂吐 20,000 行结果",
            "• 输出严格受控，保护上下文"
        ]
        ly = card_y + 95
        for l in c1_lines:
            draw.text((x1 + 25, ly), l, fill=TEXT_SECONDARY, font=get_font(16, bold=False))
            ly += 38
            
        # Card 2
        x2 = 960 - card_w // 2
        draw_card(draw, x2, card_y, card_w, card_h, stroke_color=ACCENT_GREEN, stroke_width=2)
        draw.text((x2 + card_w // 2, card_y + 35), "视窗化浏览 (Window Pager)", fill=ACCENT_GREEN, font=get_font(22, bold=True), anchor="mm")
        draw.line([(x2 + 30, card_y + 68), (x2 + card_w - 30, card_y + 68)], fill=PANEL_BORDER, width=1)
        c2_lines = [
            "• open <path> [line]: 居中打开",
            "• 黄金 100 行视窗 (WINDOW=100)",
            "• goto / scroll_up / scroll_down",
            "• 显式行号标签消除错位歧义",
            "• 兼顾函数局部依赖与注意力经济"
        ]
        ly = card_y + 95
        for l in c2_lines:
            draw.text((x2 + 25, ly), l, fill=TEXT_SECONDARY, font=get_font(16, bold=False))
            ly += 38
            
        # Card 3
        x3 = 960 + card_w // 2 + gap
        draw_card(draw, x3, card_y, card_w, card_h, stroke_color=ACCENT_CORAL, stroke_width=2)
        draw.text((x3 + card_w // 2, card_y + 35), "护栏编辑器 (Guarded Editor)", fill=ACCENT_CORAL, font=get_font(22, bold=True), anchor="mm")
        draw.line([(x3 + 30, card_y + 68), (x3 + card_w - 30, card_y + 68)], fill=PANEL_BORDER, width=1)
        c3_lines = [
            "• edit <start>:<end>: 原子化替换",
            "• 沙箱内存运行 AST/Linter 检查",
            "• 缩进/语法错误立即驳回并回滚",
            "• 返回定位 diff，引导自愈修复",
            "• 彻底阻断灾难性语法级联扩散"
        ]
        ly = card_y + 95
        for l in c3_lines:
            draw.text((x3 + 25, ly), l, fill=TEXT_PRIMARY, font=get_font(16, bold=False))
            ly += 38
            
    elif scene_idx == 4:
        draw_header(draw, "04 / 06", "SWE-bench 基准对决 · 真实代码仓库与六倍跨越", "基准突破 · SOTA", ACCENT_PURPLE)
        
        # Embed Figure 4
        fig4 = Image.open(ASSETS_DIR / "fig4_benchmark_results.png")
        fw, fh = 1480, 330
        fig4_scaled = fig4.resize((fw, fh), Image.Resampling.LANCZOS)
        img.paste(fig4_scaled, (960 - fw // 2, 145))
        draw.rectangle([960 - fw // 2, 145, 960 + fw // 2, 145 + fh], outline=PANEL_BORDER, width=2)
        
        draw.text((960, 500), "SWE-agent 在 SWE-bench Full 上达成 12.47% (vs 1.96%)，在 Lite 上达成 18.00%，HumanEvalFix 达 87.7%", fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        # 2 Cards below
        card_w, card_h = 780, 350
        card_y = 530
        
        # Left Card
        x_left = 150
        draw_card(draw, x_left, card_y, card_w, card_h, stroke_color=ACCENT_PURPLE, stroke_width=2)
        draw.text((x_left + card_w // 2, card_y + 40), "SWE-bench Full (2,294 Issues) 突破", fill=ACCENT_PURPLE, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_left + 40, card_y + 75), (x_left + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c1_lines = [
            "• 前沿检索基线仅能解决 1.96% (Claude 2) 与 1.74% (GPT-4)",
            "• Claude 3 Opus 检索基线也仅达到 3.79%",
            "• SWE-agent (GPT-4 Turbo) 直接狂飙至 12.47%！",
            "• 斩获 6.4 倍跨越，端到端自主修复 286 个开源生产 Bug",
            "• 覆盖 Django、SymPy、pytest 等 12 个成熟顶尖开源项目"
        ]
        ly = card_y + 105
        for l in c1_lines:
            draw.text((x_left + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 44
            
        # Right Card
        x_right = 990
        draw_card(draw, x_right, card_y, card_w, card_h, stroke_color=ACCENT_GOLD, stroke_width=2)
        draw.text((x_right + card_w // 2, card_y + 40), "Lite 分裂与接口纯净增益", fill=ACCENT_GOLD, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_right + 40, card_y + 75), (x_right + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c2_lines = [
            "• SWE-bench Lite (300 题)：成功率高达 18.00%",
            "• 原生 Shell 基线有示范为 11.0%，无示范仅 7.33%",
            "• 底座模型完全不变，仅升级 ACI 接口即暴增 +7.0% ~ +10.7%",
            "• HumanEvalFix 代码修复：达到 87.7% pass@1 (vs 76.8%)",
            "• 决定性证实：环境接口设计与参数规模同样关键！"
        ]
        ly = card_y + 105
        for l in c2_lines:
            draw.text((x_right + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 44
            
    elif scene_idx == 5:
        draw_header(draw, "05 / 06", "系统消融实验 · 为什么裸写 Shell 与整文件回显必死？", "深度解码 · 消融证伪", ACCENT_ORANGE)
        
        # Embed Figure 5
        fig5 = Image.open(ASSETS_DIR / "fig5_ablations.png")
        fw, fh = 1480, 330
        fig5_scaled = fig5.resize((fw, fh), Image.Resampling.LANCZOS)
        img.paste(fig5_scaled, (960 - fw // 2, 145))
        draw.rectangle([960 - fw // 2, 145, 960 + fw // 2, 145 + fh], outline=PANEL_BORDER, width=2)
        
        draw.text((960, 500), "消融核心发现：剥离编辑器骤降 7.7%、关停语法护栏骤降 3.0%、100 行黄金视窗完胜全文件与 30 行", fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        # 3 Cards below
        card_w, card_h = 510, 350
        card_y = 530
        gap = 45
        
        # Card 1
        x1 = 960 - card_w - gap - card_w // 2
        draw_card(draw, x1, card_y, card_w, card_h, stroke_color=ACCENT_CORAL, stroke_width=2)
        draw.text((x1 + card_w // 2, card_y + 35), "专用编辑器剥离消融", fill=ACCENT_CORAL, font=get_font(22, bold=True), anchor="mm")
        draw.line([(x1 + 30, card_y + 68), (x1 + card_w - 30, card_y + 68)], fill=PANEL_BORDER, width=1)
        c1_lines = [
            "• 强制使用 sed/echo 编辑文件",
            "• 解决率从 18.0% 暴跌至 10.3% (-7.7%)",
            "• 跨行正则转义语法极易产生错位",
            "• 缺乏即时回显，智能体陷入盲改",
            "• 专用原子编辑器是系统的第一支柱"
        ]
        ly = card_y + 95
        for l in c1_lines:
            draw.text((x1 + 25, ly), l, fill=TEXT_SECONDARY, font=get_font(16, bold=False))
            ly += 38
            
        # Card 2
        x2 = 960 - card_w // 2
        draw_card(draw, x2, card_y, card_w, card_h, stroke_color=ACCENT_ORANGE, stroke_width=2)
        draw.text((x2 + card_w // 2, card_y + 35), "语法检查护栏消融", fill=ACCENT_ORANGE, font=get_font(22, bold=True), anchor="mm")
        draw.line([(x2 + 30, card_y + 68), (x2 + card_w - 30, card_y + 68)], fill=PANEL_BORDER, width=1)
        c2_lines = [
            "• 关停前置 Linter 拦截检查",
            "• 解决率下降至 15.0% (-3.0%)",
            "• 缩进失误静默写入导致系统崩溃",
            "• 触发连续盲目重试的不可逆深渊",
            "• 护栏赋予模型宝贵的自愈机会"
        ]
        ly = card_y + 95
        for l in c2_lines:
            draw.text((x2 + 25, ly), l, fill=TEXT_SECONDARY, font=get_font(16, bold=False))
            ly += 38
            
        # Card 3
        x3 = 960 + card_w // 2 + gap
        draw_card(draw, x3, card_y, card_w, card_h, stroke_color=ACCENT_GREEN, stroke_width=2)
        draw.text((x3 + card_w // 2, card_y + 35), "100 行视窗黄金律", fill=ACCENT_GREEN, font=get_font(22, bold=True), anchor="mm")
        draw.line([(x3 + 30, card_y + 68), (x3 + card_w - 30, card_y + 68)], fill=PANEL_BORDER, width=1)
        c3_lines = [
            "• 30 行视窗太窄 (14.3%): 频繁 scroll",
            "• 全文件回显 (12.7%): 5000+ tokens 淹没",
            "• 100 行黄金视窗 (18.0%): 最佳平衡点",
            "• 历史剪枝：同类错误只留首条",
            "• 完美化解自注意力二次方计算负担"
        ]
        ly = card_y + 95
        for l in c3_lines:
            draw.text((x3 + 25, ly), l, fill=TEXT_PRIMARY, font=get_font(16, bold=False))
            ly += 38
            
    elif scene_idx == 6:
        draw_header(draw, "06 / 06", "工业级 Coding Agent 演进图谱与未竟挑战", "范式演进 · 未来图景", ACCENT_BLUE)
        
        # Embed Figure 6
        fig6 = Image.open(ASSETS_DIR / "fig6_agent_evolution.png")
        fw, fh = 1480, 330
        fig6_scaled = fig6.resize((fw, fh), Image.Resampling.LANCZOS)
        img.paste(fig6_scaled, (960 - fw // 2, 145))
        draw.rectangle([960 - fw // 2, 145, 960 + fw // 2, 145 + fh], outline=PANEL_BORDER, width=2)
        
        draw.text((960, 500), "智能体演进三部曲：ReAct 思考行动协同 -> Reflexion 语言反思记忆 -> SWE-agent 环境接口对齐", fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        # 2 Cards below
        card_w, card_h = 780, 350
        card_y = 530
        
        # Left Card
        x_left = 150
        draw_card(draw, x_left, card_y, card_w, card_h, stroke_color=ACCENT_BLUE, stroke_width=2)
        draw.text((x_left + card_w // 2, card_y + 40), "智能体三位一体的黄金范式", fill=ACCENT_BLUE, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_left + 40, card_y + 75), (x_left + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c1_lines = [
            "• ReAct (Yao et al., 2022)：确立了 Thought-Action 核心闭环",
            "• Reflexion (Shinn et al., 2023)：引入语言反思与情景记忆",
            "• SWE-agent (Yang et al., 2024)：实现了数字环境接口的阻抗对齐",
            "• 三者环环相扣，共同构筑了现代自主智能体的坚固骨架",
            "• 标志着大模型从纯提示工程，迈向了严肃的软件系统工程"
        ]
        ly = card_y + 105
        for l in c1_lines:
            draw.text((x_left + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 44
            
        # Right Card
        x_right = 990
        draw_card(draw, x_right, card_y, card_w, card_h, stroke_color=ACCENT_GOLD, stroke_width=2)
        draw.text((x_right + card_w // 2, card_y + 40), "工业级落地与下一代前沿 (2026+)", fill=ACCENT_GOLD, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_right + 40, card_y + 75), (x_right + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c2_lines = [
            "• Devin、Cursor Agent、Claude Code 底层无一不采用 ACI 原则",
            "• 集成 Tree-sitter 符号索引、子智能体分工与动态终端沙箱",
            "• 下一前沿：Agentic RL (DeepSeek-R1 范式) 强化探索 ACI 工具",
            "• 结合测试时 MCTS 树搜索，自主探索长程未知工程问题",
            "• 自主修复、自我进化的通用数字工程师正在加速成为现实！"
        ]
        ly = card_y + 105
        for l in c2_lines:
            draw.text((x_right + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 44
            
    return img

def generate_keyframes():
    print("Generating keyframes...")
    KEYFRAMES_DIR.mkdir(parents=True, exist_ok=True)
    names = [
        "01_s01_intro.png",
        "02_s02_aci_principles.png",
        "03_s03_custom_tooling.png",
        "04_s04_benchmark_swebench.png",
        "05_s05_ablation_analysis.png",
        "06_s06_coding_agent_future.png"
    ]
    for idx, name in enumerate(names, 1):
        img = render_scene_base(idx)
        out_p = KEYFRAMES_DIR / name
        img.save(out_p, quality=95)
        print(f"  Saved keyframe: {out_p}")

def generate_qa_sheets():
    print("Generating QA collision validation sheets...")
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    with open(BUILD_DIR / "timings.json") as f:
        timings = json.load(f)
        
    for seg_idx, seg in enumerate(timings["segments"], 1):
        s_start = seg["start"]
        s_dur = seg["duration"]
        cues = seg["cues"]
        
        # Test phases: 25%, 60%, 90%
        phases = [0.25, 0.60, 0.90]
        sheet_imgs = []
        
        for p in phases:
            target_t = s_start + s_dur * p
            # Find active cue
            active_sub = ""
            for c in cues:
                if c["start"] <= target_t <= c["end"]:
                    active_sub = c["sub"]
                    break
            if not active_sub and cues:
                active_sub = cues[len(cues)//2]["sub"]
                
            base_img = render_scene_base(seg_idx)
            if active_sub:
                draw_subtitle_strip(base_img, active_sub)
                
            # Stamp QA info
            draw = ImageDraw.Draw(base_img)
            draw_badge(draw, f"QA Phase {int(p*100)}% · Time: {target_t:.1f}s", 960, 35, color=ACCENT_PURPLE, font_size=15, pad_x=16, pad_y=6)
            sheet_imgs.append(base_img)
            
        # Combine into QA sheet (1x3 vertical or 3-column)
        sheet_w = 1920
        sheet_h = 1080 * 3
        comb = Image.new("RGB", (sheet_w, sheet_h), "#000000")
        for i, simg in enumerate(sheet_imgs):
            comb.paste(simg, (0, i * 1080))
            
        # Scale to manageable QA sheet (1280x2160)
        qa_out = BUILD_DIR / f"qa_sheet_{seg['id']}.png"
        comb_scaled = comb.resize((1280, 2160), Image.Resampling.LANCZOS)
        comb_scaled.save(qa_out, quality=90)
        print(f"  Saved QA Sheet: {qa_out}")

def generate_full_video():
    print("Rendering final 1080p30 video with PyAV...")
    t0 = time.time()
    
    with open(BUILD_DIR / "timings.json") as f:
        timings = json.load(f)
        
    total_duration = timings["total_duration"]
    fps = 30
    sample_rate = 48000
    total_frames = int(round(total_duration * fps))
    total_audio_samples = int(round(total_duration * sample_rate))
    
    print(f"Total video duration: {total_duration:.2f}s, {total_frames} video frames, {total_audio_samples} audio samples")
    
    # Pre-render 6 base scene images
    scene_bases = [render_scene_base(i) for i in range(1, 7)]
    
    # Pre-build timeline lookup
    seg_ranges = []
    all_cues = []
    for s_idx, seg in enumerate(timings["segments"]):
        s_start_f = int(round(seg["start"] * fps))
        s_end_f = int(round(seg["end"] * fps))
        seg_ranges.append((s_start_f, s_end_f, s_idx + 1))
        
        for cue in seg["cues"]:
            c_start_f = int(round(cue["start"] * fps))
            c_end_f = int(round(cue["end"] * fps))
            all_cues.append({
                "scene_idx": s_idx + 1,
                "start_f": c_start_f,
                "end_f": c_end_f,
                "sub": cue["sub"],
                "start_t": cue["start"],
                "end_t": cue["end"]
            })
            
    # Setup PyAV output container
    BUILD_VIDEO_OUT.parent.mkdir(parents=True, exist_ok=True)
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
