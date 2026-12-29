#!/usr/bin/env python3
"""
Pixel-perfect Keyframe & 1080p30 Video Renderer for Episode 015:
"Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters"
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
ISSUE_DIR = ROOT / "papers/015-scaling-test-time-compute"
ASSETS_DIR = ISSUE_DIR / "build/assets"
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
    # Draw shaft
    draw.line([(x0, y0), (x1 - head_len, y1)], fill=color, width=width)
    # Draw triangle head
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
    s = s.replace(r"\Delta", "Δ")
    s = s.replace(r"\mathrm{", "").replace(r"\text{", "")
    s = s.replace(r"\theta", "θ").replace(r"\phi", "φ").replace(r"\le", "≤")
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
        draw_header(draw, "01 / 06", "预训练瓶颈与第二增长曲线 · 测试时算力能否以小博大？", "核心直觉 · 范式跃迁", ACCENT_BLUE)
        
        draw_badge(draw, "UC Berkeley & Google DeepMind · ICLR 2025 Spotlight (arXiv:2408.03314)", 960, 180, color=ACCENT_GOLD, font_size=19)
        
        draw.text((960, 260), "Scaling LLM Test-Time Compute Optimally", fill=TEXT_PRIMARY, font=get_font(44, bold=True), anchor="mm")
        draw.text((960, 320), "打破预训练数据墙，自适应测试时算力在难题上效率提升超过 4 倍，反超 14 倍大模型", fill=ACCENT_BLUE, font=get_font(22, bold=False), anchor="mm")
        
        # 3 Cards
        card_y = 390
        card_w = 510
        card_h = 320
        gap = 80
        
        # Card 1
        x1 = 960 - card_w - gap - card_w // 2
        draw_card(draw, x1, card_y, card_w, card_h, stroke_color=TEXT_MUTED, stroke_width=2)
        draw.text((x1 + card_w // 2, card_y + 45), "预训练单向扩参", fill=TEXT_PRIMARY, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x1 + 40, card_y + 80), (x1 + card_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        p1_lines = [
            "• 一次性灌注互联网人类文本",
            "• 智力在训练结束时被完全锁死",
            "• 高质量数据趋近枯竭 (Data Wall)",
            "• 边际递减严重：指数算力换微小增益"
        ]
        ly = card_y + 115
        for l in p1_lines:
            draw.text((x1 + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 42
            
        # Geometric Arrow 1 -> 2
        ax1 = x1 + card_w + 12
        ay = card_y + card_h // 2
        draw_arrow(draw, ax1, ay, ax1 + gap - 24, ay, color=ACCENT_GOLD, width=5, head_len=18, head_width=18)
        
        # Card 2
        x2 = 960 - card_w // 2
        draw_card(draw, x2, card_y, card_w, card_h, stroke_color=ACCENT_GOLD, stroke_width=2)
        draw.text((x2 + card_w // 2, card_y + 45), "传统推理局限", fill=ACCENT_GOLD, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x2 + 40, card_y + 80), (x2 + card_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        p2_lines = [
            "• 毫秒级单向贪婪自回归输出",
            "• 面对复杂竞赛题无法深思熟虑",
            "• 缺乏草稿验算、纠错与回溯机制",
            "• 一步错步步错，陷入幻觉深渊"
        ]
        ly = card_y + 115
        for l in p2_lines:
            draw.text((x2 + 35, ly), l, fill=TEXT_SECONDARY, font=get_font(18, bold=False))
            ly += 42
            
        # Geometric Arrow 2 -> 3
        ax2 = x2 + card_w + 12
        draw_arrow(draw, ax2, ay, ax2 + gap - 24, ay, color=ACCENT_GREEN, width=5, head_len=18, head_width=18)
        
        # Card 3
        x3 = 960 + card_w // 2 + gap
        draw_card(draw, x3, card_y, card_w, card_h, stroke_color=ACCENT_GREEN, stroke_width=3)
        draw.text((x3 + card_w // 2, card_y + 45), "测试时算力扩展", fill=ACCENT_GREEN, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x3 + 40, card_y + 80), (x3 + card_w - 40, card_y + 80)], fill=PANEL_BORDER, width=1)
        p3_lines = [
            "• 推理时按需自适应动态分配算力",
            "• 探索多个假设、验证关键推导",
            "• 识别错误路径并主动反思回溯",
            "• 成为超越预训练的第二增长曲线！"
        ]
        ly = card_y + 115
        for l in p3_lines:
            draw.text((x3 + 35, ly), l, fill=TEXT_PRIMARY, font=get_font(18, bold=False))
            ly += 42
            
        # Bottom pill badge
        draw_badge(draw, "震撼定量结论：难题提升效率超扩参 4 倍以上，FLOPs 等价下击败 14 倍巨型模型！", 960, 785, color=ACCENT_GREEN, font_size=20, pad_x=35, pad_y=12)
        draw.text((960, 855), "本期直击三大核心：过程奖励搜索机制、修正提议分布、与 FLOPs 综合算力等价换算比率", fill=TEXT_MUTED, font=get_font(17, bold=False), anchor="mm")
        
    elif scene_idx == 2:
        draw_header(draw, "02 / 06", "第一性原理框架 · 解耦 Proposer、Verifier 与五等分难度分桶", "系统架构 · 难度分桶", ACCENT_GOLD)
        
        # Embed Figure 2 (Search Methods)
        fig2 = Image.open(ASSETS_DIR / "fig2_search_methods.png")
        fw, fh = 1480, 330
        fig2_scaled = fig2.resize((fw, fh), Image.Resampling.LANCZOS)
        fx, fy = 960 - fw // 2, 145
        draw.rounded_rectangle([fx - 4, fy - 4, fx + fw + 4, fy + fh + 4], radius=10, fill="#FFFFFF", outline=PANEL_BORDER, width=2)
        img.paste(fig2_scaled, (fx, fy))
        
        cap2 = "图 2：测试时搜索三大算法：(a) Best-of-N 并行重排；(b) 束搜索 (Beam Search, M=4)；(c) 前瞻搜索 (Lookahead Search, k=3)"
        draw.text((960, fy + fh + 22), cap2, fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        card_y = 535
        card_w = 780
        card_h = 365
        
        # Left card
        cx1 = 960 - card_w - 30
        draw_card(draw, cx1, card_y, card_w, card_h, stroke_color=ACCENT_BLUE, stroke_width=2)
        draw.text((cx1 + card_w // 2, card_y + 40), "解耦两大核心组件：Proposer 与 Verifier", fill=ACCENT_BLUE, font=get_font(22, bold=True), anchor="mm")
        draw.line([(cx1 + 35, card_y + 70), (cx1 + card_w - 35, card_y + 70)], fill=PANEL_BORDER, width=1)
        c1_bullets = [
            "① 提议模型 (Proposer): P_θ(y | x) 自回归生成候选解答路径",
            "② 过程验证模型 (Verifier / PRM): V_φ(x, y_≤t) 对每步给出置信度",
            "③ 核心优势：解耦探索与评估，提议负责发散，验证负责收敛",
            "④ 算力调配范式：Oracle 理想先知分配 vs Model-Predicted 预测分配"
        ]
        ly = card_y + 105
        for b in c1_bullets:
            draw.text((cx1 + 35, ly), b, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 55
            
        # Right card
        cx2 = 960 + 30
        draw_card(draw, cx2, card_y, card_w, card_h, stroke_color=ACCENT_GOLD, stroke_width=2)
        draw.text((cx2 + card_w // 2, card_y + 40), "五等分难度分桶 (MATH pass@1 分布)", fill=ACCENT_GOLD, font=get_font(22, bold=True), anchor="mm")
        draw.line([(cx2 + 35, card_y + 70), (cx2 + card_w - 35, card_y + 70)], fill=PANEL_BORDER, width=1)
        c2_bullets = [
            "• 桶 1 (极易题): pass@1 ∈ [0.8, 1.0]，基础模型基本一眼答对",
            "• 桶 2-3 (中等题): pass@1 ∈ [0.4, 0.8)，搜索与验证收益显著发力",
            "• 桶 4-5 (极难题): pass@1 ∈ [0.0, 0.4)，单次采样几乎完全无法命中",
            "※ 颠覆性发现：测试时算力扩展规律与最优算法强烈依赖题目难度！"
        ]
        ly = card_y + 105
        for b in c2_bullets:
            draw.text((cx2 + 35, ly), b, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 55
            
    elif scene_idx == 3:
        draw_header(draw, "03 / 06", "机制一 · PRM 引导搜索的威力与奖励作弊陷阱", "验证搜索 · 收益与边界", ACCENT_CORAL)
        
        fig3 = Image.open(ASSETS_DIR / "fig3_prm_search_difficulty.png")
        fw, fh = 1480, 330
        fig3_scaled = fig3.resize((fw, fh), Image.Resampling.LANCZOS)
        fx, fy = 960 - fw // 2, 145
        draw.rounded_rectangle([fx - 4, fy - 4, fx + fw + 4, fy + fh + 4], radius=10, fill="#FFFFFF", outline=PANEL_BORDER, width=2)
        img.paste(fig3_scaled, (fx, fy))
        
        cap3 = "图 3：左图：真实验证器与理想神谕的算力扩展曲线；右图：各难度分桶下 PRM 搜索的真实表现与奖励作弊"
        draw.text((960, fy + fh + 22), cap3, fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        card_y = 535
        card_w = 780
        card_h = 365
        
        cx1 = 960 - card_w - 30
        draw_card(draw, cx1, card_y, card_w, card_h, stroke_color=ACCENT_CORAL, stroke_width=2)
        draw.text((cx1 + card_w // 2, card_y + 40), "PRM 奖励作弊陷阱 (Reward Hacking)", fill=ACCENT_CORAL, font=get_font(22, bold=True), anchor="mm")
        draw.line([(cx1 + 35, card_y + 70), (cx1 + card_w - 35, card_y + 70)], fill=PANEL_BORDER, width=1)
        c1_bullets = [
            "① 真实 PRM 存在评估偏置，并非绝对可靠的神谕 (Oracle)",
            "② 简单题目 (桶 1-2) 深度搜索易误选高分虚假解法",
            "③ 桶 1 准确率随搜索反而从 88.4% 跌落至 82.1%",
            "※ 过度优化不可靠奖励信号会造成严重的智力扭曲"
        ]
        ly = card_y + 105
        for b in c1_bullets:
            draw.text((cx1 + 35, ly), b, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 55
            
        cx2 = 960 + 30
        draw_card(draw, cx2, card_y, card_w, card_h, stroke_color=ACCENT_GREEN, stroke_width=2)
        draw.text((cx2 + card_w // 2, card_y + 40), "极难题上的不可替代破局力", fill=ACCENT_GREEN, font=get_font(22, bold=True), anchor="mm")
        draw.line([(cx2 + 35, card_y + 70), (cx2 + card_w - 35, card_y + 70)], fill=PANEL_BORDER, width=1)
        c2_bullets = [
            "① 极难桶 (桶 5) 单次命中率极低 (仅 3.2%)，原生先验接近盲区",
            "② PRM 剪枝与广度搜索有效把稀有正确解从海量空间中捞出",
            "③ 纯并行 Best-of-N 采样在不完美验证器下鲁棒性最强",
            "※ 启示：验证器质量是决定测试时树搜索上限的终极物理瓶颈"
        ]
        ly = card_y + 105
        for b in c2_bullets:
            draw.text((cx2 + 35, ly), b, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 55

    elif scene_idx == 4:
        draw_header(draw, "04 / 06", "机制二 · 修正提议分布与顺序并行博弈", "动态分布 · 顺序修正", ACCENT_GREEN)
        
        fig5 = Image.open(ASSETS_DIR / "fig5_proposal_revisions.png")
        fw, fh = 1480, 330
        fig5_scaled = fig5.resize((fw, fh), Image.Resampling.LANCZOS)
        fx, fy = 960 - fw // 2, 145
        draw.rounded_rectangle([fx - 4, fy - 4, fx + fw + 4, fy + fh + 4], radius=10, fill="#FFFFFF", outline=PANEL_BORDER, width=2)
        img.paste(fig5_scaled, (fx, fy))
        
        cap5 = "图 4：机制对比：上图为固定提议分布并行采样；下图为多轮上下文顺序修正 P(y_t | x, y_1, ..., y_{t-1})"
        draw.text((960, fy + fh + 22), cap5, fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        card_y = 535
        card_w = 780
        card_h = 365
        
        cx1 = 960 - card_w - 30
        draw_card(draw, cx1, card_y, card_w, card_h, stroke_color=ACCENT_GOLD, stroke_width=2)
        draw.text((cx1 + card_w // 2, card_y + 40), "并行采样的分布固化瓶颈", fill=ACCENT_GOLD, font=get_font(22, bold=True), anchor="mm")
        draw.line([(cx1 + 35, card_y + 70), (cx1 + card_w - 35, card_y + 70)], fill=PANEL_BORDER, width=1)
        c1_bullets = [
            "• 从固定分布 P(y|x) 独立并行抽取 N 条解答",
            "• 命中概率存在物理天花板 1 - (1 - p_corr)^N",
            "• 遭遇系统性逻辑盲区时，重复抽样只是在同一错误中打转",
            "※ 边际收益在 N=64 处过早发生饱和递减"
        ]
        ly = card_y + 105
        for b in c1_bullets:
            draw.text((cx1 + 35, ly), b, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 55
            
        cx2 = 960 + 30
        draw_card(draw, cx2, card_y, card_w, card_h, stroke_color=ACCENT_GREEN, stroke_width=2)
        draw.text((cx2 + card_w // 2, card_y + 40), "顺序修正与混合帕累托最优", fill=ACCENT_GREEN, font=get_font(22, bold=True), anchor="mm")
        draw.line([(cx2 + 35, card_y + 70), (cx2 + card_w - 35, card_y + 70)], fill=PANEL_BORDER, width=1)
        c2_bullets = [
            "• 历史解答压入上下文：P(y_t | x, y_1, ..., y_{t-1}) 发生条件平移",
            "• 模型学会识别死胡同、回溯并在长尾解空间中重新构思",
            "• 依靠构建包含错误诊断与回溯修补的微调数据强化反思",
            "※ 帕累托最优策略：适度并行采样 + 局部顺序修正深度混合！"
        ]
        ly = card_y + 105
        for b in c2_bullets:
            draw.text((cx2 + 35, ly), b, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 55

    elif scene_idx == 5:
        draw_header(draw, "05 / 06", "机制三 · FLOPs 算力等价兑换率与击败 14 倍大模型", "规模法则 · 算力兑换", ACCENT_PURPLE)
        
        fig9 = Image.open(ASSETS_DIR / "fig9_flops_matched_14x.png")
        fw, fh = 1480, 330
        fig9_scaled = fig9.resize((fw, fh), Image.Resampling.LANCZOS)
        fx, fy = 960 - fw // 2, 145
        draw.rounded_rectangle([fx - 4, fy - 4, fx + fw + 4, fy + fh + 4], radius=10, fill="#FFFFFF", outline=PANEL_BORDER, width=2)
        img.paste(fig9_scaled, (fx, fy))
        
        cap9 = "图 5：在综合 FLOPs 等价甚至更优的前提下，小基座模型 + 测试时自适应算力全面超越 14 倍大模型"
        draw.text((960, fy + fh + 22), cap9, fill=TEXT_MUTED, font=get_font(16, bold=False), anchor="mm")
        
        card_y = 535
        card_w = 780
        card_h = 365
        
        cx1 = 960 - card_w - 30
        draw_card(draw, cx1, card_y, card_w, card_h, stroke_color=ACCENT_PURPLE, stroke_width=2)
        draw.text((cx1 + card_w // 2, card_y + 40), "算力投资兑换公式 (FLOPs Exchange Rate)", fill=ACCENT_PURPLE, font=get_font(22, bold=True), anchor="mm")
        draw.line([(cx1 + 35, card_y + 70), (cx1 + card_w - 35, card_y + 70)], fill=PANEL_BORDER, width=1)
        c1_bullets = [
            "• 预训练扩参 FLOPs: ΔX = 6 × ΔN × D_pretrain",
            "• 测试端投入 FLOPs: ΔY = 2 × N_small × T_test × Q",
            "• 算力投资比率 R = ΔX / ΔY，强烈依赖推理查询总量 Q",
            "※ 在竞赛、复杂决策与科学攻坚中 (Q 适中)，测试端极其划算！"
        ]
        ly = card_y + 105
        for b in c1_bullets:
            draw.text((cx1 + 35, ly), b, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 55
            
        cx2 = 960 + 30
        draw_card(draw, cx2, card_y, card_w, card_h, stroke_color=ACCENT_GREEN, stroke_width=2)
        draw.text((cx2 + card_w // 2, card_y + 40), "越级击败 14x 巨型模型实证", fill=ACCENT_GREEN, font=get_font(22, bold=True), anchor="mm")
        draw.line([(cx2 + 35, card_y + 70), (cx2 + card_w - 35, card_y + 70)], fill=PANEL_BORDER, width=1)
        c2_bullets = [
            "• 14x 巨型基座 (pass@1): 整体 48.2% (极难题桶 5 仅 12.4%)",
            "• 1x 小模型 + 自适应测试算力: 整体 53.7% (极难桶 5 达到 24.1%)",
            "• 整体反超 5.5 个百分点，极难题目斩获翻倍的巨大优势！",
            "※ 结论：测试时算力能以小博大，在难题上比直接扩参更有效！"
        ]
        ly = card_y + 105
        for b in c2_bullets:
            draw.text((cx2 + 35, ly), b, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 55

    elif scene_idx == 6:
        draw_header(draw, "06 / 06", "前沿范式跃迁 · 从外部搜索到端到端强化学习", "总结升华 · 范式演进", ACCENT_ORANGE)
        
        card_y = 175
        card_w = 510
        card_h = 560
        gap = 80
        
        x1 = 960 - card_w - gap - card_w // 2
        draw_card(draw, x1, card_y, card_w, card_h, stroke_color=ACCENT_BLUE, stroke_width=2)
        draw.text((x1 + card_w // 2, card_y + 45), "外部搜索系统的局限", fill=ACCENT_BLUE, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x1 + 35, card_y + 80), (x1 + card_w - 35, card_y + 80)], fill=PANEL_BORDER, width=1)
        c1_bullets = [
            "① 束搜索外挂控制代码：",
            "   维护复杂树搜索分支与回溯",
            "② KV Cache 严重碎片化：",
            "   显存开销剧增，并发吞吐受挫",
            "③ 逐步 PRM 奖励作弊：",
            "   局部高分容易被模型攻破",
            "④ 缺乏长程语义连贯性与整体规划"
        ]
        ly = card_y + 120
        for b in c1_bullets:
            draw.text((x1 + 30, ly), b, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 55
            
        x2 = 960 - card_w // 2
        draw_card(draw, x2, card_y, card_w, card_h, stroke_color=ACCENT_GOLD, stroke_width=2)
        draw.text((x2 + card_w // 2, card_y + 45), "纯 RL 内化长思维链", fill=ACCENT_GOLD, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x2 + 35, card_y + 80), (x2 + card_w - 35, card_y + 80)], fill=PANEL_BORDER, width=1)
        c2_bullets = [
            "① o1/o3 与 DeepSeek-R1 演进：",
            "   将搜索与反思直接内化入权重",
            "② 纯结果奖励自发涌现顿悟：",
            "   模型自主学会规划、验算与回溯",
            "③ 自回归长思维链端到端生成：",
            "   摆脱外挂调度器，保持极高吞吐",
            "④ 扩展测试时思考词元长度"
        ]
        ly = card_y + 120
        for b in c2_bullets:
            draw.text((x2 + 30, ly), b, fill=TEXT_SECONDARY, font=get_font(17, bold=False))
            ly += 55
            
        x3 = 960 + card_w // 2 + gap
        draw_card(draw, x3, card_y, card_w, card_h, stroke_color=ACCENT_GREEN, stroke_width=3)
        draw.text((x3 + card_w // 2, card_y + 45), "真实环境验证闭环", fill=ACCENT_GREEN, font=get_font(24, bold=True), anchor="mm")
        draw.line([(x3 + 35, card_y + 80), (x3 + card_w - 35, card_y + 80)], fill=PANEL_BORDER, width=1)
        c3_bullets = [
            "① 编译器与沙箱提供确定性判分：",
            "   彻底堵死神经网络奖励作弊",
            "② 率先爆发于数学与编程领域：",
            "   具备可自动化验证的闭环真值",
            "③ 赋能长程智能体 (Agentic Tool Use)：",
            "   与浏览器、终端交互获取真实反馈",
            "④ 测试时算力成为通用智能引擎"
        ]
        ly = card_y + 120
        for b in c3_bullets:
            draw.text((x3 + 30, ly), b, fill=TEXT_PRIMARY, font=get_font(17, bold=False))
            ly += 55
            
        draw_badge(draw, "大模型新时代：从千亿静态参数军备竞赛，走向高质量自适应推理算力的动态分配！", 960, 790, color=ACCENT_GOLD, font_size=20, pad_x=35, pad_y=12)
        draw.text((960, 855), "测试时算力扩展（Test-Time Compute Scaling）正在重构人工智能的能力边界", fill=TEXT_MUTED, font=get_font(17, bold=False), anchor="mm")

    return img

def render_scene_frame(scene_idx: int, subtitle_text: str = "") -> Image.Image:
    img = render_scene_base(scene_idx)
    if subtitle_text:
        draw_subtitle_strip(img, subtitle_text)
    return img

def generate_keyframes():
    titles = [
        "01_s01_intro.png",
        "02_s02_framework_and_difficulty.png",
        "03_s03_prm_search_and_hacking.png",
        "04_s04_sequential_revisions.png",
        "05_s05_flops_exchange_14x.png",
        "06_s06_conclusion_and_roadmap.png"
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
    # Build list of cues with global start and end frame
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
    
    # Pre-generate audio buffer in chunks
    for a_frame_idx in range(total_audio_frames):
        start_sample = a_frame_idx * audio_frame_size
        num_samples = min(audio_frame_size, total_audio_samples - start_sample)
        
        # Build samples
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
    generate_full_video()
