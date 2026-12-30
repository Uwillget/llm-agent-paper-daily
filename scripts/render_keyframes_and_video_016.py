#!/usr/bin/env python3
"""
Pixel-perfect Keyframe, QA Sheets & 1080p30 Video Renderer for Episode 016:
"Reflexion: Language Agents with Verbal Reinforcement Learning"
(Noah Shinn et al., NeurIPS 2023, arXiv:2303.11366).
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
ISSUE_DIR = ROOT / "papers/016-reflexion-verbal-reinforcement-learning"
BUILD_DIR = ISSUE_DIR / "build"
ASSETS_DIR = BUILD_DIR / "assets"
KEYFRAMES_DIR = ISSUE_DIR / "keyframes"
KEYFRAMES_DIR.mkdir(parents=True, exist_ok=True)
VIDEO_OUT = ISSUE_DIR / "video.mp4"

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
    return ImageFont.truetype(p, size)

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
    # Top divider
    draw.line([(80, 52), (1840, 52)], fill=PANEL_BORDER, width=2)
    # Chapter tag
    draw.text((85, 78), chapter_tag, fill=style_color, font=get_font(22, bold=True))
    # Section title
    draw.text((205, 78), title, fill=TEXT_PRIMARY, font=get_font(22, bold=True))
    # Category badge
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
    
    # Subtitle pill
    draw.rounded_rectangle([x0, y0, x0 + pill_w, y0 + pill_h], radius=16, fill="#0B101BF2", outline="#263654", width=2)
    draw.text((960, y0 + pill_h // 2), clean_text, fill="#FFFFFF", font=font, anchor="mm")

def render_scene_base(scene_idx: int) -> Image.Image:
    img = Image.new("RGB", (1920, 1080), BG_COLOR)
    draw = ImageDraw.Draw(img)
    
    if scene_idx == 1:
        draw_header(draw, "01 / 06", "智能体试错困境 · 从开环执行到语言强化学习", "核心痛点 · 范式跃迁", ACCENT_BLUE)
        
        draw_badge(draw, "Northeastern & Princeton · NeurIPS 2023 (arXiv:2303.11366)", 960, 180, color=ACCENT_GOLD, font_size=19)
        
        draw.text((960, 260), "Reflexion: Verbal Reinforcement Learning", fill=TEXT_PRIMARY, font=get_font(42, bold=True), anchor="mm")
        draw.text((960, 320), "冻结基座参数，将试错教训转化为文本反思与语义梯度，驱动智能体持续自主纠偏", fill=ACCENT_BLUE, font=get_font(22, bold=False), anchor="mm")
        
        # 3 Cards
        card_y = 390
        card_w = 510
        card_h = 320
        gap = 80
        
        # Card 1
        x1 = 960 - card_w - gap - card_w // 2
        draw_card(draw, x1, card_y, card_w, card_h, stroke_color=TEXT_MUTED, stroke_width=2)
        draw.text((x1 + card_w // 2, card_y + 45), "开环单向执行", fill=TEXT_PRIMARY, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x1 + 40, card_y + 80), (x1 + card_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        p1_lines = [
            "• 缺乏试错纠偏机制",
            "• 单步微小偏差导致全盘崩溃",
            "• 面对复杂任务容错率为零",
            "• 极易在未预料的意外中卡死"
        ]
        ly = card_y + 115
        for l in p1_lines:
            draw.text((x1 + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 42
            
        # Arrow 1 -> 2
        ax1 = x1 + card_w + 12
        ay = card_y + card_h // 2
        draw_arrow(draw, ax1, ay, ax1 + gap - 24, ay, color=ACCENT_CORAL, width=5, head_len=18, head_width=18)
        
        # Card 2
        x2 = 960 - card_w // 2
        draw_card(draw, x2, card_y, card_w, card_h, stroke_color=ACCENT_CORAL, stroke_width=2)
        draw.text((x2 + card_w // 2, card_y + 45), "传统标量 RL 瓶颈", fill=ACCENT_CORAL, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x2 + 40, card_y + 80), (x2 + card_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        p2_lines = [
            "• 参数梯度微调极度昂贵",
            "• 频繁小步更新破坏基座表征",
            "• -1 标量打分丢失丰富因果细节",
            "• 探索效率低下且难在线自适应"
        ]
        ly = card_y + 115
        for l in p2_lines:
            draw.text((x2 + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 42
            
        # Arrow 2 -> 3
        ax2 = x2 + card_w + 12
        draw_arrow(draw, ax2, ay, ax2 + gap - 24, ay, color=ACCENT_GREEN, width=5, head_len=18, head_width=18)
        
        # Card 3
        x3 = 960 + card_w // 2 + gap
        draw_card(draw, x3, card_y, card_w, card_h, stroke_color=ACCENT_GREEN, stroke_width=3)
        draw.text((x3 + card_w // 2, card_y + 45), "语言强化学习 Reflexion", fill=ACCENT_GREEN, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x3 + 40, card_y + 80), (x3 + card_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        p3_lines = [
            "• 冻结模型权重零参数更新",
            "• 策略升维为模型与情景记忆",
            "• 文本反思充当高维语义梯度",
            "• 引导智能体在多轮中自主纠偏！"
        ]
        ly = card_y + 115
        for l in p3_lines:
            draw.text((x3 + 35, ly), l, fill=TEXT_PRIMARY, font=get_font(18, bold=False))
            ly += 42
            
        # Bottom badge
        draw_badge(draw, "范式跃迁：无需参数反向传播，自然语言反思即高维语义梯度！", 960, 785, color=ACCENT_GREEN, font_size=20, pad_x=35, pad_y=12)
        draw.text((960, 855), "直击三大核心：三位一体架构、ALFWorld 具身破局、HotpotQA 记忆消融与代码假阳性陷阱", fill=TEXT_MUTED, font=get_font(17, bold=False), anchor="mm")
        
    elif scene_idx == 2:
        draw_header(draw, "02 / 06", "三位一体架构 · Actor、Evaluator 与 Self-Reflection", "系统架构 · 算法流程", ACCENT_GOLD)
        
        # Embed Figure 2
        fig2 = Image.open(ASSETS_DIR / "fig2_tripartite_architecture.png")
        fw, fh = 1480, 330
        fig2_scaled = fig2.resize((fw, fh), Image.Resampling.LANCZOS)
        img.paste(fig2_scaled, (960 - fw // 2, 145))
        draw.rectangle([960 - fw // 2, 145, 960 + fw // 2, 145 + fh], outline=PANEL_BORDER, width=2)
        
        draw.text((960, 500), "Reflexion 三角色协同：Actor 执行采样，Evaluator 判定成败，Self-Reflection 提取因果反思", fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        # 2 Cards below
        card_w, card_h = 780, 350
        card_y = 530
        
        # Left Card
        x_left = 150
        draw_card(draw, x_left, card_y, card_w, card_h, stroke_color=ACCENT_BLUE, stroke_width=2)
        draw.text((x_left + card_w // 2, card_y + 40), "三位一体角色解耦", fill=ACCENT_BLUE, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_left + 40, card_y + 75), (x_left + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c1_lines = [
            "① Actor (M_a)：根据任务目标与记忆采样动作轨迹",
            "② Evaluator (M_e)：验证执行结果给出成败信号 r_t",
            "③ Self-Reflection (M_sr)：失败时触发，生成归因批评",
            "※ 明确回答：错在哪里、核心诱因是什么、下次如何改进",
            "※ 各司其职互不干扰，形成自闭环试错反馈回路"
        ]
        ly = card_y + 105
        for l in c1_lines:
            draw.text((x_left + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 44
            
        # Right Card
        x_right = 990
        draw_card(draw, x_right, card_y, card_w, card_h, stroke_color=ACCENT_GOLD, stroke_width=2)
        draw.text((x_right + card_w // 2, card_y + 40), "策略参数化与情景记忆 (θ = {M_a, mem})", fill=ACCENT_GOLD, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_right + 40, card_y + 75), (x_right + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c2_lines = [
            "• 策略参数升维：模型权重冻结，策略定义为 θ = {M_a, mem}",
            "• 滑动窗口约束：FIFO 队列维持最新 Ω ∈ [1, 3] 条反思",
            "• 上下文注入：下一轮 Prompt = [任务目标, 少样本, 反思记忆]",
            "• 语义引导行为平移：直接规避已知错误陷阱，纠错重试",
            "• 轻量无损：无需反向传播梯度，实时完成在线策略调整"
        ]
        ly = card_y + 105
        for l in c2_lines:
            draw.text((x_right + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 44
            
    elif scene_idx == 3:
        draw_header(draw, "03 / 06", "具身决策破局 · ALFWorld 任务突破 95% 与幻觉死循环粉碎", "具身决策 · 消除幻觉", ACCENT_GREEN)
        
        # Embed Figure 3
        fig3 = Image.open(ASSETS_DIR / "fig3_alfworld_benchmark.png")
        fw, fh = 1480, 330
        fig3_scaled = fig3.resize((fw, fh), Image.Resampling.LANCZOS)
        img.paste(fig3_scaled, (960 - fw // 2, 145))
        draw.rectangle([960 - fw // 2, 145, 960 + fw // 2, 145 + fh], outline=PANEL_BORDER, width=2)
        
        draw.text((960, 500), "原论文 Figure 3: ALFWorld 134 个长程任务成功率随试验轮次阶梯式上升，最终收敛至 97%", fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        card_w, card_h = 780, 350
        card_y = 530
        
        # Left Card
        x_left = 150
        draw_card(draw, x_left, card_y, card_w, card_h, stroke_color=ACCENT_CORAL, stroke_width=2)
        draw.text((x_left + card_w // 2, card_y + 40), "行为幻觉死循环 (Hallucination Trap)", fill=ACCENT_CORAL, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_left + 40, card_y + 75), (x_left + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c1_lines = [
            "① 基线智能体一旦误判目标位置即陷入行为死锁打转",
            "② 在同一组柜门前反复开合直至耗尽最大步数",
            "③ 单轮首次尝试成功率仅有 73.1%",
            "④ 机械重试无反思基准在 12 轮后仅停滞在 75.4%",
            "※ 证明单纯堆砌尝试次数无法打破系统性探索盲区"
        ]
        ly = card_y + 105
        for l in c1_lines:
            draw.text((x_left + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 44
            
        # Right Card
        x_right = 990
        draw_card(draw, x_right, card_y, card_w, card_h, stroke_color=ACCENT_GREEN, stroke_width=2)
        draw.text((x_right + card_w // 2, card_y + 40), "反思驱动阶梯进化 (73% -> 97%)", fill=ACCENT_GREEN, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_right + 40, card_y + 75), (x_right + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c2_lines = [
            "• Trial 1 初始探索：73.1% 成功率",
            "• Trial 2 首轮反思：成功率瞬间飙升至 87.3%",
            "• Trial 4 三轮反思：成功率攀升至 94.0%",
            "• Trial 12 最终收敛：达到惊人的 97.0% (解决 130 题)",
            "※ 语义批评明确指示避开无效区域，彻底粉碎死循环！"
        ]
        ly = card_y + 105
        for l in c2_lines:
            draw.text((x_right + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 44
            
    elif scene_idx == 4:
        draw_header(draw, "04 / 06", "多跳推理与消融验证 · 语言反思为何碾压单纯历史堆叠", "多跳推理 · 记忆消融", ACCENT_PURPLE)
        
        # Embed Figure 4
        fig4 = Image.open(ASSETS_DIR / "fig4_hotpotqa_ablation.png")
        fw, fh = 1480, 330
        fig4_scaled = fig4.resize((fw, fh), Image.Resampling.LANCZOS)
        img.paste(fig4_scaled, (960 - fw // 2, 145))
        draw.rectangle([960 - fw // 2, 145, 960 + fw // 2, 145 + fh], outline=PANEL_BORDER, width=2)
        
        draw.text((960, 500), "原论文 Table 1 & Figure 4: 精炼反思相比单纯堆叠历史轨迹带来 +8% 纯净语义增益", fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        card_w, card_h = 780, 350
        card_y = 530
        
        # Left Card
        x_left = 150
        draw_card(draw, x_left, card_y, card_w, card_h, stroke_color=TEXT_MUTED, stroke_width=2)
        draw.text((x_left + card_w // 2, card_y + 40), "原始历史全量堆叠的瓶颈 (46%)", fill=TEXT_PRIMARY, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_left + 40, card_y + 75), (x_left + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c1_lines = [
            "① 简单拼接上一轮执行轨迹仅达到 46.0% 准确率",
            "② 原始轨迹充斥着大量无效搜索词与无关网页噪音",
            "③ 上下文被稀释，甚至诱导模型模仿历史错误语法",
            "④ 容易在长文本中迷失关键推理链条",
            "※ 结论：机械无损堆叠上下文并不等于有效记忆！"
        ]
        ly = card_y + 105
        for l in c1_lines:
            draw.text((x_left + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 44
            
        # Right Card
        x_right = 990
        draw_card(draw, x_right, card_y, card_w, card_h, stroke_color=ACCENT_PURPLE, stroke_width=2)
        draw.text((x_right + card_w // 2, card_y + 40), "情景记忆有损提炼的威力 (54%)", fill=ACCENT_PURPLE, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_right + 40, card_y + 75), (x_right + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c2_lines = [
            "• Reflexion 浓缩反思直冲 54.0% 确切匹配率 (EM)",
            "• 相比原始轨迹堆叠斩获 +8.0% 净胜增益 (54% vs 46%)",
            "• 将长篇失败经验精炼为 2~3 句高阶因果诊断",
            "• 引导模型精准聚焦遗漏实体与正确搜索语法",
            "※ 证明：语言反思的核心价值在于因果归因与注意力重聚焦"
        ]
        ly = card_y + 105
        for l in c2_lines:
            draw.text((x_right + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 44
            
    elif scene_idx == 5:
        draw_header(draw, "05 / 06", "代码生成与真实陷阱 · 从 HumanEval 91% 到假阳性反噬深度复盘", "代码合成 · 假阳性陷阱", ACCENT_CORAL)
        
        # Embed Figure 5
        fig5 = Image.open(ASSETS_DIR / "fig5_programming_benchmarks.png")
        fw, fh = 1480, 330
        fig5_scaled = fig5.resize((fw, fh), Image.Resampling.LANCZOS)
        img.paste(fig5_scaled, (960 - fw // 2, 145))
        draw.rectangle([960 - fw // 2, 145, 960 + fw // 2, 145 + fh], outline=PANEL_BORDER, width=2)
        
        draw.text((960, 500), "代码自修复在 HumanEval 斩获 91%，但自生成测试 16.3% 假阳性率在 MBPP 造成反噬", fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        card_w, card_h = 780, 350
        card_y = 530
        
        # Left Card
        x_left = 150
        draw_card(draw, x_left, card_y, card_w, card_h, stroke_color=ACCENT_BLUE, stroke_width=2)
        draw.text((x_left + card_w // 2, card_y + 40), "单元测试闭环突破 (80.1% -> 91.0%)", fill=ACCENT_BLUE, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_left + 40, card_y + 75), (x_left + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c1_lines = [
            "① HumanEval pass@1 从 80.1% 狂飙至 91.0% (当时 SOTA)",
            "② LeetCodeHardGym 难题通过率翻倍提升 (7.5% -> 15.0%)",
            "③ 编译器与单测报错提供高保真确定性反馈",
            "④ 针对测试失败精准修正语法错误与边界条件",
            "※ 展现了代码环境交互自我修复的强大威力"
        ]
        ly = card_y + 105
        for l in c1_lines:
            draw.text((x_left + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 44
            
        # Right Card
        x_right = 990
        draw_card(draw, x_right, card_y, card_w, card_h, stroke_color=ACCENT_CORAL, stroke_width=2)
        draw.text((x_right + card_w // 2, card_y + 40), "自测假阳性陷阱 (False Positive Trap)", fill=ACCENT_CORAL, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_right + 40, card_y + 75), (x_right + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c2_lines = [
            "• MBPP 反常负增长警钟：无监督自生成测试漏洞多",
            "• 内部自生成单元测试假阳性率高达 16.3%",
            "• 简陋测试误判错误代码，Evaluator 过早终止迭代",
            "• 不仅未能修复错误，反而巩固固化了错误实现",
            "※ 核心洞见：Evaluator 的可靠性是语言强化学习的天花板！"
        ]
        ly = card_y + 105
        for l in c2_lines:
            draw.text((x_right + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 44
            
    elif scene_idx == 6:
        draw_header(draw, "06 / 06", "范式边界与演进启示 · 从外部循环反射到现代内置强化学习", "总结升华 · 范式演进", ACCENT_ORANGE)
        
        # Embed Figure 6
        fig6 = Image.open(ASSETS_DIR / "fig6_ablation_and_evolution.png")
        fw, fh = 1480, 330
        fig6_scaled = fig6.resize((fw, fh), Image.Resampling.LANCZOS)
        img.paste(fig6_scaled, (960 - fw // 2, 145))
        draw.rectangle([960 - fw // 2, 145, 960 + fw // 2, 145 + fh], outline=PANEL_BORDER, width=2)
        
        draw.text((960, 500), "HumanEval Rust 50 全要素消融验证反思价值，思想演进深刻启发 o1 与 DeepSeek-R1", fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        card_w, card_h = 780, 350
        card_y = 530
        
        # Left Card
        x_left = 150
        draw_card(draw, x_left, card_y, card_w, card_h, stroke_color=ACCENT_BLUE, stroke_width=2)
        draw.text((x_left + card_w // 2, card_y + 40), "Reflexion 的历史局限", fill=ACCENT_BLUE, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_left + 40, card_y + 75), (x_left + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c1_lines = [
            "① 依赖外部 Python 框架轮询，调度延迟与 API 成本高",
            "② 上下文窗口容量有限，滑动窗口面临遗忘与记忆冲突",
            "③ 缺乏参数内化固化：任务结束清空记忆，基座未进化",
            "④ 下次面对同类问题依然需要从头走一遍试错流程",
            "※ 本质上仍属于外部提示工程与控制流包装器"
        ]
        ly = card_y + 105
        for l in c1_lines:
            draw.text((x_left + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 44
            
        # Right Card
        x_right = 990
        draw_card(draw, x_right, card_y, card_w, card_h, stroke_color=ACCENT_ORANGE, stroke_width=2)
        draw.text((x_right + card_w // 2, card_y + 40), "现代推理大模型演进 (o1 / DeepSeek-R1)", fill=ACCENT_ORANGE, font=get_font(23, bold=True), anchor="mm")
        draw.line([(x_right + 40, card_y + 75), (x_right + card_w - 40, card_y + 75)], fill=PANEL_BORDER, width=1)
        c2_lines = [
            "• 从外部调度走向端到端纯强化学习 (RL 奖励驱动)",
            "• 模型自回归长思维链自发涌现验算、反思与回溯顿悟",
            "• 反思能力深刻内化为深层网络权重参数，终身保留",
            "• 结合真实环境编译器沙箱，构筑防作弊坚固护城河",
            "※ Reflexion 奠定了语言反思作为语义梯度的理论基石！"
        ]
        ly = card_y + 105
        for l in c2_lines:
            draw.text((x_right + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 44
            
    return img

def render_scene_frame(scene_idx: int, subtitle_text: str = "") -> Image.Image:
    img = render_scene_base(scene_idx)
    if subtitle_text:
        draw_subtitle_strip(img, subtitle_text)
    return img

def generate_keyframes():
    titles = [
        "01_s01_intro.png",
        "02_s02_tripartite_architecture.png",
        "03_s03_alfworld_breakthrough.png",
        "04_s04_hotpotqa_ablation.png",
        "05_s05_code_synthesis_and_pitfall.png",
        "06_s06_limits_and_modern_agentic_rl.png"
    ]
    with open(ISSUE_DIR / "script.json", "r", encoding="utf-8") as f:
        script = json.load(f)
        
    for i in range(1, 7):
        seg = script["segments"][i - 1]
        sample_sub = seg["lines"][min(2, len(seg["lines"]) - 1)]["sub"]
        frame_img = render_scene_frame(i, sample_sub)
        kf_720 = frame_img.resize((1280, 720), Image.Resampling.LANCZOS)
        out_path = KEYFRAMES_DIR / titles[i - 1]
        kf_720.save(str(out_path), quality=95)
        print(f"Refined keyframe {i}/6: {out_path} ({out_path.stat().st_size / 1024:.1f} KB)")

def generate_qa_sheets():
    print("Generating QA inspection sheets (25%, 60%, 90% per scene)...")
    with open(ISSUE_DIR / "build/timings.json", "r", encoding="utf-8") as f:
        timings = json.load(f)
        
    for s_idx, seg in enumerate(timings["segments"]):
        scene_num = s_idx + 1
        num_cues = len(seg["cues"])
        if num_cues == 0:
            continue
        p25_idx = int(round(num_cues * 0.25))
        p60_idx = int(round(num_cues * 0.60))
        p90_idx = min(num_cues - 1, int(round(num_cues * 0.90)))
        
        for pct_label, idx in [("25", p25_idx), ("60", p60_idx), ("90", p90_idx)]:
            cue = seg["cues"][min(idx, num_cues - 1)]
            frame = render_scene_frame(scene_num, cue["sub"])
            out_sheet = BUILD_DIR / f"qa_sheet_s{scene_num:02d}_{pct_label}.png"
            frame.save(str(out_sheet), quality=95)
            print(f"  Saved QA sheet: {out_sheet.name}")

def generate_full_video():
    print("Starting 1080p30 video generation via PyAV...")
    t0 = time.time()
    
    with open(ISSUE_DIR / "build/timings.json", "r", encoding="utf-8") as f:
        timings = json.load(f)
        
    total_duration = timings["total_duration"]
    fps = 30
    total_frames = int(round(total_duration * fps))
    sample_rate = 48000
    total_audio_samples = int(round(total_duration * sample_rate))
    
    print(f"Target duration: {total_duration:.2f}s, Video frames: {total_frames}, Audio samples: {total_audio_samples}")
    
    # Pre-render base frames for all 6 scenes
    scene_bases = [render_scene_base(i) for i in range(1, 7)]
    
    # Pre-build timeline lookup for each frame
    all_cues = []
    seg_ranges = []
    for s_idx, seg in enumerate(timings["segments"]):
        seg_start_f = int(round(seg["start"] * fps))
        seg_end_f = int(round(seg["end"] * fps))
        seg_ranges.append((seg_start_f, seg_end_f, s_idx + 1))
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
    container = av.open(str(VIDEO_OUT), mode='w')
    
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
    dt = time.time() - t0
    fsize = VIDEO_OUT.stat().st_size / (1024 * 1024)
    print(f"Successfully generated {VIDEO_OUT} ({fsize:.2f} MB, {total_duration:.2f}s) in {dt:.1f}s!")

if __name__ == "__main__":
    generate_keyframes()
    generate_qa_sheets()
    generate_full_video()
