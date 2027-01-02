#!/usr/bin/env python3
"""
Pixel-perfect Keyframe, QA Sheets & 1080p30 Video Renderer for Episode 019:
"Voyager: An Open-Ended Embodied Agent with Large Language Models"
(Guanzhi Wang et al., MineDojo / NVIDIA / Caltech / Stanford / UT Austin, NeurIPS 2023 Spotlight / arXiv:2305.16291).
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
ISSUE_DIR = ROOT / "papers/019-voyager-embodied-lifelong-learning"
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
        draw_header(draw, "01 / 06", "开放世界具身探索与电机控制诅咒 · 终身学习智能体的开创性破局", "核心瓶颈 · 范式跃迁", ACCENT_BLUE)
        
        draw_badge(draw, "NeurIPS 2023 Spotlight · NVIDIA / Caltech / Stanford / UT Austin (arXiv:2305.16291)", 960, 180, color=ACCENT_GOLD, font_size=19)
        
        draw.text((960, 260), "Voyager: An Open-Ended Embodied Agent with Large Language Models", fill=TEXT_PRIMARY, font=get_font(38, bold=True), anchor="mm")
        draw.text((960, 320), "以代码为动作表征 · 突破传统强化学习电机诅咒与灾难遗忘的具身终身进化系统", fill=ACCENT_BLUE, font=get_font(22, bold=False), anchor="mm")
        
        # 3 Cards
        card_y = 390
        card_w = 510
        card_h = 320
        gap = 80
        
        # Card 1
        x1 = 960 - card_w - gap - card_w // 2
        draw_card(draw, x1, card_y, card_w, card_h, stroke_color=TEXT_MUTED, stroke_width=2)
        draw.text((x1 + card_w // 2, card_y + 45), "传统强化学习困局", fill=TEXT_PRIMARY, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x1 + 40, card_y + 80), (x1 + card_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        p1_lines = [
            "• 电机控制动作空间诅咒（键盘/鼠标）",
            "• 长程稀疏奖励导致样本效率极低",
            "• 缺乏内在动机，陷入局部盲目游荡",
            "• 策略网络参数更新遭遇灾难性遗忘",
            "• 无法持久化沉淀与复用高阶复合技能"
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
        draw_card(draw, x2, card_y, card_w, card_h, stroke_color=ACCENT_CORAL, stroke_width=2)
        draw.text((x2 + card_w // 2, card_y + 45), "纯文本 Agent 局限", fill=ACCENT_CORAL, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x2 + 40, card_y + 80), (x2 + card_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        p2_lines = [
            "• 纯自然语言难以直接映射 3D 空间坐标",
            "• 单次长程交互面临上下文窗口硬墙溢出",
            "• 缺乏真实执行报错堆栈闭环反馈",
            "• 经常臆想任务完成，产生严重认知幻觉",
            "• 无法胜任跨越数十分钟的长程时序操作"
        ]
        ly = card_y + 115
        for l in p2_lines:
            draw.text((x2 + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 38
            
        # Arrow 2 -> 3
        ax2 = x2 + card_w + 12
        draw_arrow(draw, ax2, ay, ax2 + gap - 24, ay, color=ACCENT_GOLD, width=5, head_len=18, head_width=18)
        
        # Card 3
        x3 = 960 + card_w // 2 + gap
        draw_card(draw, x3, card_y, card_w, card_h, stroke_color=ACCENT_GREEN, stroke_width=2)
        draw.text((x3 + card_w // 2, card_y + 45), "Voyager 范式跃迁", fill=ACCENT_GREEN, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x3 + 40, card_y + 80), (x3 + card_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        p3_lines = [
            "• 代码即动作表征（Mineflayer JS API）",
            "• 自动课程驱动近侧发展区好奇心探索",
            "• 迭代式三重环境闭环实时捕获报错自纠错",
            "• 向量检索技能库持久沉淀程序性长程记忆",
            "• 零参数更新实现无界开放世界自主终身进化"
        ]
        ly = card_y + 115
        for l in p3_lines:
            draw.text((x3 + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 38
            
        # Bottom takeaway banner
        draw_card(draw, 180, 770, 1560, 80, stroke_color=ACCENT_BLUE, fill="#131C2E", radius=12, stroke_width=1)
        draw.text((960, 810), "核心命题：在开放世界中，终身学习无需梯度反传，代码程序库就是最强大的长程具身动作记忆。", fill=ACCENT_BLUE, font=get_font(20, bold=True), anchor="mm")
        
    elif scene_idx == 2:
        draw_header(draw, "02 / 06", "三位一体架构总览 · 自动课程、迭代式代码生成与终身技能库", "系统蓝图 · 闭环动力学", ACCENT_GOLD)
        
        # Embed Figure 1
        fig1_p = ASSETS_DIR / "fig1_voyager_architecture.png"
        if fig1_p.exists():
            fig1 = Image.open(fig1_p)
            f_w = 1760
            f_h = 320
            fig1_res = fig1.resize((f_w, f_h), Image.Resampling.LANCZOS)
            img.paste(fig1_res, (80, 150))
            draw.rounded_rectangle([80, 150, 80 + f_w, 150 + f_h], radius=10, outline=PANEL_BORDER, width=2)
            
        # 3 Panels below
        card_y = 500
        card_w = 560
        card_h = 340
        gap = 40
        
        # Panel 1
        x1 = 80
        draw_card(draw, x1, card_y, card_w, card_h, stroke_color=ACCENT_BLUE)
        draw.text((x1 + card_w // 2, card_y + 45), "1. 自动课程驱动器", fill=ACCENT_BLUE, font=get_font(22, bold=True), anchor="mm")
        draw.line([(x1 + 30, card_y + 75), (x1 + card_w - 30, card_y + 75)], fill=PANEL_BORDER, width=1)
        p1_lines = [
            "• 输入：当前状态 S_t = (I_t, H_t, B_t, T_t)",
            "• 综合背包差量、生命饥饿、地貌与昼夜",
            "• 心理学近侧发展区（ZPD）任务提议",
            "• 保证任务既具探索性又在能力范围内可行",
            "• 失败时自适应回退补齐前置工艺依赖"
        ]
        ly = card_y + 105
        for l in p1_lines:
            draw.text((x1 + 30, ly), l, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 42
            
        # Panel 2
        x2 = x1 + card_w + gap
        draw_card(draw, x2, card_y, card_w, card_h, stroke_color=ACCENT_GOLD)
        draw.text((x2 + card_w // 2, card_y + 45), "2. 迭代式代码 Prompt 机制", fill=ACCENT_GOLD, font=get_font(22, bold=True), anchor="mm")
        draw.line([(x2 + 30, card_y + 75), (x2 + card_w - 30, card_y + 75)], fill=PANEL_BORDER, width=1)
        p2_lines = [
            "• 结合任务目标与检索到的历史代码范例",
            "• 驱动 GPT-4 合成异步 JS 控制流程序",
            "• 实时截获 Node.js 编译器语法报错与行号",
            "• 捕获 Mineflayer 运行时异常与寻路超时",
            "• 独立 Critic 裁判比对背包快照核验成功"
        ]
        ly = card_y + 105
        for l in p2_lines:
            draw.text((x2 + 30, ly), l, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 42
            
        # Panel 3
        x3 = x2 + card_w + gap
        draw_card(draw, x3, card_y, card_w, card_h, stroke_color=ACCENT_GREEN)
        draw.text((x3 + card_w // 2, card_y + 45), "3. 向量索引技能库", fill=ACCENT_GREEN, font=get_font(22, bold=True), anchor="mm")
        draw.line([(x3 + 30, card_y + 75), (x3 + card_w - 30, card_y + 75)], fill=PANEL_BORDER, width=1)
        p3_lines = [
            "• 验证通过的代码固化为可调用的具身技能",
            "• Key: JSDoc 任务描述嵌入向量 e_s (1536维)",
            "• Value: 完整可执行 JavaScript 函数体",
            "• Top-K 余弦相似度召回最匹配技能代码",
            "• 形成有向无环图 (DAG)，层级复合重用"
        ]
        ly = card_y + 105
        for l in p3_lines:
            draw.text((x3 + 30, ly), l, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 42
            
        # Sub-banner
        draw.text((960, 875), "三大支柱形成闭环：提出目标 -> 迭代纠错 -> 固化技能 -> 解锁更深层工艺科技树", fill=TEXT_MUTED, font=get_font(18, bold=False), anchor="mm")
        
    elif scene_idx == 3:
        draw_header(draw, "03 / 06", "自动课程驱动机制 · 近侧发展区、好奇心最大化与任务先决分解", "探索内驱力 · 目标演化", ACCENT_CORAL)
        
        draw_badge(draw, "心理学近侧发展区 (ZPD) 与开放好奇心最大化", 960, 180, color=ACCENT_CORAL, font_size=19)
        
        # 2 Main Columns
        c_w = 840
        c_h = 480
        gap = 60
        card_y = 240
        
        # Left: State Formulation & ZPD
        x_left = 960 - c_w - gap // 2
        draw_card(draw, x_left, card_y, c_w, c_h, stroke_color=ACCENT_CORAL)
        draw.text((x_left + c_w // 2, card_y + 45), "状态建模与近侧发展区 (ZPD) 哲学", fill=ACCENT_CORAL, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x_left + 40, card_y + 80), (x_left + c_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        
        zpd_points = [
            "• 观测状态空间元组：o_t = < I_t, H_t, B_t, T_t, V_t >",
            "  - I_t: 背包物品数量（如原木 4、工作台 1、木镐 1）",
            "  - H_t: 当前生命健康度与饱食饥饿度",
            "  - B_t: 地理生物群系（森林、平原、沙漠、矿洞）",
            "  - T_t: 游戏时间刻（昼夜交替、光照强度）",
            "• 好奇心最大化目标提议：g_t = argmax U_curiosity(g | o_t)",
            "• 近侧发展区准则：任务必须位于智能体现有能力的边缘",
            "• 既要有探索挑战性，又必须具备当前的物理可行性"
        ]
        ly = card_y + 115
        for p in zpd_points:
            draw.text((x_left + 35, ly), p, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 42
            
        # Right: Dependency Backtracking & Anti-Trap
        x_right = 960 + gap // 2
        draw_card(draw, x_right, card_y, c_w, c_h, stroke_color=ACCENT_GOLD)
        draw.text((x_right + c_w // 2, card_y + 45), "前置依赖断裂回溯与避坑准则", fill=ACCENT_GOLD, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x_right + 40, card_y + 80), (x_right + c_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        
        dep_points = [
            "• 强化学习经典陷阱一：局部过度探索（探索饥饿）",
            "  - 智能体因缺乏内驱力，在安全平原持续盲目砍树",
            "• 强化学习经典陷阱二：好高骛远（超前死锁）",
            "  - 智能体一开局便设定'挑战末影龙'，连续惨死后崩溃",
            "• 依赖断裂自适应修复：",
            "  - 案例：尝试挖掘铁矿 -> 报错提示'需石镐先决工具'",
            "  - 课程自适应回退：提议'采集圆石并制造石镐'",
            "• 顺次点亮科技树工艺节点，系统性补齐动作依赖链条"
        ]
        ly = card_y + 115
        for p in dep_points:
            draw.text((x_right + 35, ly), p, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 42
            
        # Bottom Summary Card
        draw_card(draw, 100, 755, 1720, 95, stroke_color=ACCENT_BLUE, fill="#131C2E", radius=12, stroke_width=2)
        draw.text((960, 788), "自动课程将开放世界的探索转化为无监督自适应任务流，无需任何人为预设稀疏奖励函数即可自主升级。", fill=ACCENT_BLUE, font=get_font(20, bold=True), anchor="mm")
        draw.text((960, 825), "消融实验证实：去除自动课程驱动后，智能体发现道具总数暴跌 59.7%，彻底停滞在石器时代。", fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")

    elif scene_idx == 4:
        draw_header(draw, "04 / 06", "迭代式代码 Prompt 与三重闭环 · 编译器纠错、运行时异常与自验证裁判", "鲁棒执行 · 防伪裁判", ACCENT_PURPLE)
        
        draw_badge(draw, "从代码报错到真实环境物理差量的四级闭环漏斗", 960, 180, color=ACCENT_PURPLE, font_size=19)
        
        # 3 Top Columns
        c_w = 560
        c_h = 320
        gap = 40
        card_y = 230
        
        # 1. Compiler
        x1 = 80
        draw_card(draw, x1, card_y, c_w, c_h, stroke_color=ACCENT_BLUE)
        draw.text((x1 + c_w // 2, card_y + 40), "1. 编译器静态语法反馈", fill=ACCENT_BLUE, font=get_font(22, bold=True), anchor="mm")
        draw.line([(x1 + 30, card_y + 70), (x1 + c_w - 30, card_y + 70)], fill=PANEL_BORDER, width=1)
        c1_pts = [
            "• 截获 Node.js SyntaxError",
            "• 精确定位错误代码行号与语法 token",
            "• 快速纠正未闭合括号、拼写失误",
            "• 避免语法低级错误污染沙箱执行环境"
        ]
        ly = card_y + 98
        for p in c1_pts:
            draw.text((x1 + 30, ly), p, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 42
            
        # 2. Runtime
        x2 = x1 + c_w + gap
        draw_card(draw, x2, card_y, c_w, c_h, stroke_color=ACCENT_PURPLE)
        draw.text((x2 + c_w // 2, card_y + 40), "2. 运行时执行异常反馈", fill=ACCENT_PURPLE, font=get_font(22, bold=True), anchor="mm")
        draw.line([(x2 + 30, card_y + 70), (x2 + c_w - 30, card_y + 70)], fill=PANEL_BORDER, width=1)
        c2_pts = [
            "• 捕获 Mineflayer API 运行时异常堆栈",
            "• 识别寻路超时、实体丢失、视线阻挡",
            "• 动态感知怪物仇恨与受到攻击警报",
            "• 指导模型调整控制参数与异步等待逻辑"
        ]
        ly = card_y + 98
        for p in c2_pts:
            draw.text((x2 + 30, ly), p, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 42
            
        # 3. Env Delta
        x3 = x2 + c_w + gap
        draw_card(draw, x3, card_y, c_w, c_h, stroke_color=ACCENT_CORAL)
        draw.text((x3 + c_w // 2, card_y + 40), "3. 环境物理差量反馈", fill=ACCENT_CORAL, font=get_font(22, bold=True), anchor="mm")
        draw.line([(x3 + 30, card_y + 70), (x3 + c_w - 30, card_y + 70)], fill=PANEL_BORDER, width=1)
        c3_pts = [
            "• 对比执行前后背包物品差量 ΔI_t",
            "• 检验是否真实获取目标（如原石 +3）",
            "• 监控生命值损耗与饱食度消耗",
            "• 防止代码空跑成功但物理无增量的假死"
        ]
        ly = card_y + 98
        for p in c3_pts:
            draw.text((x3 + 30, ly), p, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 42
            
        # Bottom Critic Card
        draw_card(draw, 80, 580, 1760, 270, stroke_color=ACCENT_GOLD, fill="#131C2E", radius=12, stroke_width=2)
        draw.text((960, 620), "独立自验证裁判 (Self-Verification Critic Agent)：斩断任务虚假宣称完成的坚固防线", fill=ACCENT_GOLD, font=get_font(22, bold=True), anchor="mm")
        draw.line([(120, 650), (1800, 650)], fill=PANEL_BORDER, width=1)
        
        critic_pts = [
            "• 核心痛点：LLM Agent 普遍存在'口头宣称任务完成'的严重幻觉，如果盲目信任将导致错误代码污染长期技能库；",
            "• 裁判机制：独立调用 GPT-4 实例，将任务目标、执行前背包、执行后背包快照与方块状态作为确凿证据进行交叉审阅；",
            "• 判定准则：唯有满足判定条件输出 Task Success: YES 时，代码才获准写入终身技能库，彻底根绝伪劣技能沉淀。"
        ]
        ly = card_y + 440
        for p in critic_pts:
            draw.text((120, ly), p, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 42

    elif scene_idx == 5:
        draw_header(draw, "05 / 06", "向量索引技能库与层级组合 · 代码作为长期程序化记忆的有向无环图", "程序记忆 · 递归复合", ACCENT_GREEN)
        
        # Embed Figure 4
        fig4_p = ASSETS_DIR / "fig4_lifelong_generalization.png"
        if fig4_p.exists():
            fig4 = Image.open(fig4_p)
            f_w = 1760
            f_h = 320
            fig4_res = fig4.resize((f_w, f_h), Image.Resampling.LANCZOS)
            img.paste(fig4_res, (80, 150))
            draw.rounded_rectangle([80, 150, 80 + f_w, 150 + f_h], radius=10, outline=PANEL_BORDER, width=2)
            
        # 2 Columns below
        c_w = 860
        c_h = 340
        gap = 40
        card_y = 500
        
        # Left
        x_left = 80
        draw_card(draw, x_left, card_y, c_w, c_h, stroke_color=ACCENT_BLUE)
        draw.text((x_left + c_w // 2, card_y + 45), "代码作为动作空间的决定性优势", fill=ACCENT_BLUE, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x_left + 40, card_y + 80), (x_left + c_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        code_adv = [
            "• 克服低层电机控制（键盘按键/鼠标位移）的维数灾难",
            "• 代码天然封装循环逻辑、三维空间矢量运算与条件分支",
            "• 单次代码执行可覆盖数秒至数分钟的长时间跨度",
            "• 极大压缩了强化学习轨迹步长，解决了长程信用分配难题",
            "• 使得大模型的先验代码编程能力转化为具身世界操作能力"
        ]
        ly = card_y + 110
        for p in code_adv:
            draw.text((x_left + 35, ly), p, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 42
            
        # Right
        x_right = x_left + c_w + gap
        draw_card(draw, x_right, card_y, c_w, c_h, stroke_color=ACCENT_GREEN)
        draw.text((x_right + c_w // 2, card_y + 45), "向量检索与有向无环图 (DAG) 递归复合", fill=ACCENT_GREEN, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x_right + 40, card_y + 80), (x_right + c_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        dag_adv = [
            "• Key: 由 text-embedding-ada-002 编码的 JSDoc 描述向量 (1536维)",
            "• Value: 经过沙箱实测验证的完整 JavaScript 异步函数体",
            "• 余弦相似度 Top-5 技能自动注入新任务的 Prompt 上下文中",
            "• 高级技能直接嵌套调用低级函数（如合成石镐调用采石与做棒）",
            "• 随游戏推进滚雪球式累积，形成坚不可摧的长期程序性记忆"
        ]
        ly = card_y + 110
        for p in dag_adv:
            draw.text((x_right + 35, ly), p, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 42
            
        draw.text((960, 875), "终生学习的本质：记忆的沉淀不再依靠易受遗忘破坏的参数权重，而是结构化可调用的外部代码图谱。", fill=TEXT_MUTED, font=get_font(18, bold=False), anchor="mm")

    elif scene_idx == 6:
        draw_header(draw, "06 / 06", "科技树解锁 15 倍加速、跨世界零样本泛化与具身演进展望", "硬核实测 · 具身未来", ACCENT_GOLD)
        
        # Embed Figure 3
        fig3_p = ASSETS_DIR / "fig3_exploration_curves.png"
        if fig3_p.exists():
            fig3 = Image.open(fig3_p)
            f_w = 1760
            f_h = 320
            fig3_res = fig3.resize((f_w, f_h), Image.Resampling.LANCZOS)
            img.paste(fig3_res, (80, 150))
            draw.rounded_rectangle([80, 150, 80 + f_w, 150 + f_h], radius=10, outline=PANEL_BORDER, width=2)
            
        # 2 Main Columns below
        c_w = 860
        c_h = 340
        gap = 40
        card_y = 500
        
        # Left
        x_left = 80
        draw_card(draw, x_left, card_y, c_w, c_h, stroke_color=ACCENT_GOLD)
        draw.text((x_left + c_w // 2, card_y + 45), "长程生存基准评测：全方位性能碾压", fill=ACCENT_GOLD, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x_left + 40, card_y + 80), (x_left + c_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        res_pts = [
            "• 发现独特物品：63 种（ReAct 18 / AutoGPT 19，提升 3.3 倍）",
            "• 跨地形探索位移：2,297 米（达先验基线 2.3 倍）",
            "• 科技树解锁速度：135 轮达成钻石工具（全行业唯一自主登顶者）",
            "• 比最接近的强化学习方案解锁钻石提速整整 15.3 倍",
            "• 消融证实：环境反馈至关重要，移除后道具发现数暴跌 64.9%"
        ]
        ly = card_y + 110
        for p in res_pts:
            draw.text((x_left + 35, ly), p, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 42
            
        # Right
        x_right = x_left + c_w + gap
        draw_card(draw, x_right, card_y, c_w, c_h, stroke_color=ACCENT_GREEN)
        draw.text((x_right + c_w // 2, card_y + 45), "跨世界零样本泛化与具身演进展望", fill=ACCENT_GREEN, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x_right + 40, card_y + 80), (x_right + c_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        fut_pts = [
            "• 零样本跨世界迁移：冻结已有技能库空降全新地图，任务成功率 85%",
            "• 解决复杂复合任务（驯狼、搭建下界传送门）耗时仅从零学习的 1/5",
            "• 演进脉络：从 ReAct 到 MemGPT 再到 Voyager，奠定程序化具身范式",
            "• 局限与未来：符号感知向多模态 VLM 跨越（VoyagerVision / Odyssey）",
            "• 成为实体机器人 ROS 代码控制与通用自主智能体的核心工业支柱"
        ]
        ly = card_y + 110
        for p in fut_pts:
            draw.text((x_right + 35, ly), p, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 42
            
        draw.text((960, 875), "Voyager 首次证明：大模型不仅能写代码与对话，更能作为无需参数更新的开放具身终身学习核心引擎。", fill=ACCENT_GOLD, font=get_font(18, bold=True), anchor="mm")

    return img

def generate_keyframes():
    print("Generating keyframes for Episode 019...")
    scenes_meta = [
        (1, "01_s01_intro.png"),
        (2, "02_s02_tripartite_architecture.png"),
        (3, "03_s03_automatic_curriculum.png"),
        (4, "04_s04_iterative_prompting_critic.png"),
        (5, "05_s05_skill_library_composition.png"),
        (6, "06_s06_benchmarks_and_future.png"),
    ]
    for s_idx, fname in scenes_meta:
        img = render_scene_base(s_idx)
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
            
        # Write packet
        packet = v_stream.encode(cached_frame)
        container.mux(packet)
        
        if (f_idx + 1) % 1500 == 0 or (f_idx + 1) == total_frames:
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
