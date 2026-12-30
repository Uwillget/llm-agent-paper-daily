#!/usr/bin/env python3
"""
Generate high-resolution (300 DPI) publication-quality figures for
'Reflexion: Language Agents with Verbal Reinforcement Learning'
(Shinn et al., NeurIPS 2023, arXiv:2303.11366).
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/antigravity/Uwillget/llm-agent-paper-daily")
ISSUE_DIR = ROOT / "papers/016-reflexion-verbal-reinforcement-learning"
ASSETS_DIR = ISSUE_DIR / "build/assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

FONT_PATH = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FONT_BOLD_PATH = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

def get_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    p = FONT_BOLD_PATH if bold else FONT_PATH
    try:
        return ImageFont.truetype(p, size=size, index=2)
    except Exception:
        return ImageFont.truetype(p, size=size, index=0)

def draw_rounded_rect(draw: ImageDraw.ImageDraw, xy, radius: int, fill=None, outline=None, width=1):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)

# -----------------------------------------------------------------------------
# Figure 1: Paradigm Shift: Traditional RL vs Verbal RL (Reflexion)
# -----------------------------------------------------------------------------
def generate_fig1_overview(out_path: Path):
    W, H = 1800, 750
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)

    f_title = get_font(30, bold=True)
    f_sub = get_font(20, bold=False)
    f_bold = get_font(21, bold=True)
    f_small = get_font(17, bold=False)
    f_tiny = get_font(15, bold=False)

    d.text((60, 28), "Figure 1: Paradigm Shift: Traditional Reinforcement Learning vs. Verbal RL (Reflexion)", fill="#0F172A", font=f_title)
    d.text((60, 70), "Shinn et al. (NeurIPS 2023): Parameterizing policy through episodic verbal memory instead of model weight updates", fill="#475569", font=f_sub)

    # Left Panel: Traditional RL (Scalar Reward -> Gradient Updates)
    p1_box = (60, 120, 880, 690)
    draw_rounded_rect(d, p1_box, 16, fill="#F8FAFC", outline="#CBD5E1", width=2)
    d.text((90, 145), "(a) Traditional Policy-Gradient RL (Weight Updates)", fill="#1E293B", font=f_bold)
    d.text((90, 180), "Scalar/vector rewards update billions of weights via backprop Δθ", fill="#64748B", font=f_small)

    # Boxes for traditional RL
    b1_x0, b1_y0 = 100, 230
    # Env
    draw_rounded_rect(d, (b1_x0, b1_y0, b1_x0 + 180, b1_y0 + 85), 12, fill="#E2E8F0", outline="#94A3B8", width=2)
    d.text((b1_x0 + 90, b1_y0 + 28), "Environment", fill="#0F172A", font=f_bold, anchor="mm")
    d.text((b1_x0 + 90, b1_y0 + 58), "State s_t", fill="#475569", font=f_small, anchor="mm")

    # Arrow to Agent
    d.line([(b1_x0 + 180, b1_y0 + 42), (b1_x0 + 270, b1_y0 + 42)], fill="#64748B", width=3)
    d.polygon([(b1_x0 + 270, b1_y0 + 42), (b1_x0 + 255, b1_y0 + 35), (b1_x0 + 255, b1_y0 + 49)], fill="#64748B")

    # Agent
    draw_rounded_rect(d, (b1_x0 + 270, b1_y0, b1_x0 + 500, b1_y0 + 85), 12, fill="#FEF3C7", outline="#F59E0B", width=2)
    d.text((b1_x0 + 385, b1_y0 + 28), "LLM Policy π_θ", fill="#B45309", font=f_bold, anchor="mm")
    d.text((b1_x0 + 385, b1_y0 + 58), "Weights θ (Billions)", fill="#78350F", font=f_small, anchor="mm")

    # Action arrow to Env
    d.line([(b1_x0 + 385, b1_y0 + 85), (b1_x0 + 385, b1_y0 + 145), (b1_x0 + 90, b1_y0 + 145), (b1_x0 + 90, b1_y0 + 85)], fill="#64748B", width=3)
    d.text((b1_x0 + 235, b1_y0 + 125), "Action a_t", fill="#475569", font=f_small)

    # Scalar reward
    draw_rounded_rect(d, (b1_x0 + 550, b1_y0 + 5, b1_x0 + 720, b1_y0 + 80), 12, fill="#FEE2E2", outline="#EF4444", width=2)
    d.text((b1_x0 + 635, b1_y0 + 30), "Scalar Reward", fill="#991B1B", font=f_bold, anchor="mm")
    d.text((b1_x0 + 635, b1_y0 + 58), "r_t ∈ {0, 1} or Real", fill="#B91C1C", font=f_small, anchor="mm")

    # Pain points card
    draw_rounded_rect(d, (90, 420, 850, 660), 12, fill="#FFFFFF", outline="#E2E8F0", width=1)
    d.text((120, 445), "传统 RL 痛点与约束：", fill="#991B1B", font=f_bold)
    pts1 = [
        "• 样本效率极低：需要成千上万轮环境交互才能收敛",
        "• 信用分配难题：标量奖励无法告知智能体具体哪一步出错",
        "• 算力极其昂贵：大规模微调需要庞大显存与分布式集群",
        "• 黑盒不可控：容易出现对齐税衰退与灾难性遗忘"
    ]
    cur_y = 485
    for p in pts1:
        d.text((120, cur_y), p, fill="#475569", font=f_small)
        cur_y += 36

    # Right Panel: Verbal RL (Reflexion)
    p2_box = (920, 120, 1740, 690)
    draw_rounded_rect(d, p2_box, 16, fill="#EFF6FF", outline="#93C5FD", width=2)
    d.text((950, 145), "(b) Verbal RL: Reflexion via Self-Reflection", fill="#1E3A8A", font=f_bold)
    d.text((950, 180), "语义梯度 (Semantic Gradient)：将标量反馈放大为自然语言经验存入情景记忆", fill="#1D4ED8", font=f_small)

    # Actor, Evaluator, Self-Reflection cycle
    ax0, ay0 = 960, 230
    # Actor
    draw_rounded_rect(d, (ax0, ay0, ax0 + 205, ay0 + 75), 12, fill="#DBEAFE", outline="#3B82F6", width=2)
    d.text((ax0 + 102, ay0 + 25), "Actor M_a", fill="#1E40AF", font=f_bold, anchor="mm")
    d.text((ax0 + 102, ay0 + 52), "π_θ(a_t | s_t, mem)", fill="#2563EB", font=f_small, anchor="mm")

    # Trajectory Arrow
    d.line([(ax0 + 205, ay0 + 37), (ax0 + 295, ay0 + 37)], fill="#3B82F6", width=3)
    d.polygon([(ax0 + 295, ay0 + 37), (ax0 + 280, ay0 + 30), (ax0 + 280, ay0 + 44)], fill="#3B82F6")
    d.text((ax0 + 250, ay0 + 18), "τ_t", fill="#1E40AF", font=f_bold, anchor="mm")

    # Evaluator
    draw_rounded_rect(d, (ax0 + 295, ay0, ax0 + 495, ay0 + 75), 12, fill="#FEF3C7", outline="#F59E0B", width=2)
    d.text((ax0 + 395, ay0 + 25), "Evaluator M_e", fill="#92400E", font=f_bold, anchor="mm")
    d.text((ax0 + 395, ay0 + 52), "Score r_t = M_e(τ_t)", fill="#B45309", font=f_small, anchor="mm")

    # Arrow to Self-Reflection
    d.line([(ax0 + 395, ay0 + 75), (ax0 + 395, ay0 + 115)], fill="#F59E0B", width=3)
    d.polygon([(ax0 + 395, ay0 + 115), (ax0 + 388, ay0 + 102), (ax0 + 402, ay0 + 102)], fill="#F59E0B")

    # Self-Reflection
    draw_rounded_rect(d, (ax0 + 270, ay0 + 115, ax0 + 520, ay0 + 185), 12, fill="#F3E8FF", outline="#A855F7", width=2)
    d.text((ax0 + 395, ay0 + 138), "Self-Reflection M_sr", fill="#6B21A8", font=f_bold, anchor="mm")
    d.text((ax0 + 395, ay0 + 165), "Feedback sr_t = M_sr(τ_t, r_t)", fill="#7E22CE", font=f_small, anchor="mm")

    # Arrow to Memory
    d.line([(ax0 + 270, ay0 + 150), (ax0 + 195, ay0 + 150)], fill="#A855F7", width=3)
    d.polygon([(ax0 + 195, ay0 + 150), (ax0 + 210, ay0 + 143), (ax0 + 210, ay0 + 157)], fill="#A855F7")

    # Episodic Memory
    draw_rounded_rect(d, (ax0, ay0 + 115, ax0 + 195, ay0 + 185), 12, fill="#DCFCE7", outline="#22C55E", width=2)
    d.text((ax0 + 97, ay0 + 138), "Memory mem", fill="#166534", font=f_bold, anchor="mm")
    d.text((ax0 + 97, ay0 + 165), "mem ← [sr_0, .. sr_t]", fill="#15803D", font=f_tiny, anchor="mm")

    # Memory loops back to Actor
    d.line([(ax0 + 97, ay0 + 115), (ax0 + 97, ay0 + 75)], fill="#22C55E", width=3)
    d.polygon([(ax0 + 97, ay0 + 75), (ax0 + 90, ay0 + 88), (ax0 + 104, ay0 + 88)], fill="#22C55E")

    # Advantages card
    draw_rounded_rect(d, (950, 420, 1710, 660), 12, fill="#FFFFFF", outline="#BFDBFE", width=1)
    d.text((980, 445), "Reflexion 颠覆性优势：", fill="#1E40AF", font=f_bold)
    pts2 = [
        "• 零微调零开销：冻结基座权重 θ，仅通过更新提示词上下文 mem 实现策略迭代",
        "• 精确语义信用分配：反思直接指出具体错误动作并给出替代改进动作 a'_i",
        "• 极致样本效率：通常仅需 2~12 轮试错反思即可攻克复杂环境与长思维链",
        "• 完全白盒可解释：情景记忆中的每一条反思人类均可审查、监控与介入干预"
    ]
    cur_y = 485
    for p in pts2:
        d.text((980, cur_y), p, fill="#1E3A8A", font=f_small)
        cur_y += 36

    im.save(str(out_path), quality=95)
    print(f"Generated Figure 1: {out_path}")

# -----------------------------------------------------------------------------
# Figure 2: Algorithm 1 Flowchart & Policy Parameterization
# -----------------------------------------------------------------------------
def generate_fig2_algorithm(out_path: Path):
    W, H = 1800, 750
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)

    f_title = get_font(30, bold=True)
    f_sub = get_font(20, bold=False)
    f_bold = get_font(21, bold=True)
    f_code = get_font(16, bold=False)
    f_small = get_font(17, bold=False)

    d.text((60, 28), "Figure 2: Formal Algorithm & Tripartite Architecture of Reflexion", fill="#0F172A", font=f_title)
    d.text((60, 70), "Algorithm 1: Reinforcement via Self-Reflection with Parameterized Policy θ = {M_a, mem}", fill="#475569", font=f_sub)

    # Left: Algorithm Box (LaTeX / Pseudo-code style)
    p1 = (60, 120, 940, 690)
    draw_rounded_rect(d, p1, 14, fill="#1E293B", outline="#0F172A", width=2)
    d.text((90, 145), "Algorithm 1: Reinforcement via Self-Reflection", fill="#F8FAFC", font=f_bold)
    d.line([(90, 180), (910, 180)], fill="#475569", width=1)

    code_lines = [
        ("Require: ", "#94A3B8"),
        ("  Actor M_a, Evaluator M_e, Self-Reflection model M_sr", "#38BDF8"),
        ("  Max trials T, Memory capacity Ω (typically 1 to 3)", "#CBD5E1"),
        ("1: Initialize policy π_θ(a_i | s_i) where θ = {M_a, mem = []}", "#FCD34D"),
        ("2: Generate initial trajectory τ_0 ~ π_θ", "#E2E8F0"),
        ("3: Compute initial reward r_0 = M_e(τ_0)", "#E2E8F0"),
        ("4: Generate initial reflection sr_0 = M_sr(τ_0, r_0)", "#E2E8F0"),
        ("5: Set mem ← [sr_0], trial t = 0", "#34D399"),
        ("6: while (M_e does not pass) and (t < T) do", "#FCD34D"),
        ("7:     Generate rollout τ_t = [a_0, o_0, ... a_i, o_i] ~ π_θ(· | mem)", "#E2E8F0"),
        ("8:     Compute reward r_t = M_e(τ_t)", "#E2E8F0"),
        ("9:     if r_t is PASS then break (Success!)", "#34D399"),
        ("10:    Generate reflection sr_t = M_sr(τ_t, r_t, mem)", "#38BDF8"),
        ("11:    Append sr_t to mem; if |mem| > Ω then drop oldest sr", "#F472B6"),
        ("12:    Increment trial t ← t + 1", "#E2E8F0"),
        ("13: end while", "#FCD34D"),
        ("14: return τ_t and final status", "#94A3B8")
    ]
    cy = 200
    for cl, col in code_lines:
        d.text((90, cy), cl, fill=col, font=f_code)
        cy += 28

    # Right: Architecture and Memory Structure
    p2 = (980, 120, 1740, 690)
    draw_rounded_rect(d, p2, 14, fill="#F8FAFC", outline="#CBD5E1", width=2)
    d.text((1010, 145), "核心机制拆解：双层记忆系统与参数化表达", fill="#0F172A", font=f_bold)

    cards = [
        ("① 短期记忆 (Short-Term Memory): τ_t",
         "记录当前 Trial 内部细粒度的状态、动作与环境观测序列：\nτ_t = (s_0, a_0, o_0, s_1, a_1, o_1, ...)。提供即时任务执行上下文。",
         "#EFF6FF", "#3B82F6"),
        ("② 长期情景记忆 (Long-Term Episodic Memory): mem",
         "跨 Trial 存储提炼后的高阶反思：mem = [sr_0, sr_1, ..., sr_t]。\n受限于上下文长度，采用容量为 Ω 的滑动窗口（FIFO）截断。",
         "#F0FDF4", "#22C55E"),
        ("③ 策略参数化：θ = {M_a, mem}",
         "传统强化学习中策略由静态神经网络权重 θ 决定；\nReflexion 将 θ 解耦为固定基座权重 M_a 与动态记忆上下文 mem 的笛卡尔积！",
         "#FEF3C7", "#D97706")
    ]
    cur_cy = 200
    for h, b, fcol, ocol in cards:
        draw_rounded_rect(d, (1010, cur_cy, 1710, cur_cy + 135), 10, fill=fcol, outline=ocol, width=2)
        d.text((1030, cur_cy + 18), h, fill="#0F172A", font=f_bold)
        lines = b.split("\n")
        d.text((1030, cur_cy + 52), lines[0], fill="#475569", font=f_small)
        if len(lines) > 1:
            d.text((1030, cur_cy + 82), lines[1], fill="#64748B", font=f_small)
        cur_cy += 160

    im.save(str(out_path), quality=95)
    print(f"Generated Figure 2: {out_path}")

# -----------------------------------------------------------------------------
# Figure 3: AlfWorld Embodied Decision-Making Results
# -----------------------------------------------------------------------------
def generate_fig3_alfworld(out_path: Path):
    W, H = 1800, 750
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)

    f_title = get_font(30, bold=True)
    f_sub = get_font(20, bold=False)
    f_bold = get_font(21, bold=True)
    f_small = get_font(17, bold=False)
    f_tiny = get_font(15, bold=False)

    d.text((60, 28), "Figure 3: ALFWorld Embodied Decision-Making Performance & Hallucination Elimination", fill="#0F172A", font=f_title)
    d.text((60, 70), "Evaluation across 134 tasks in 6 household categories: ReAct halts at 73% vs Reflexion reaches 97% (130/134 solved)", fill="#475569", font=f_sub)

    # Left: Cumulative success curves across 12 trials
    p1 = (60, 120, 880, 690)
    draw_rounded_rect(d, p1, 14, fill="#F8FAFC", outline="#CBD5E1", width=2)
    d.text((90, 145), "(a) Cumulative Tasks Solved across 12 Learning Trials", fill="#1E293B", font=f_bold)
    d.text((90, 175), "Reflexion continues learning up to 12 trials, while ReAct plateaus at trial 6", fill="#64748B", font=f_small)

    gx0, gy0, gx1, gy1 = 150, 240, 840, 580
    d.rectangle((gx0, gy0, gx1, gy1), fill="#FFFFFF", outline="#E2E8F0", width=1)
    for y_val in [50, 60, 70, 80, 90, 100]:
        py = gy1 - (y_val - 50) / 50.0 * (gy1 - gy0)
        d.line((gx0, py, gx1, py), fill="#F1F5F9", width=1)
        d.text((gx0 - 45, py - 10), f"{y_val}%", fill="#94A3B8", font=f_tiny)

    trials = list(range(1, 13))
    xs = [gx0 + (i / 11.0) * (gx1 - gx0 - 50) + 25 for i in range(12)]
    for i in [0, 2, 5, 8, 11]:
        d.text((xs[i] - 10, gy1 + 10), f"T={trials[i]}", fill="#64748B", font=f_small)
    d.text((gx0 + (gx1 - gx0)//2 - 60, gy1 + 42), "Learning Iteration (Trials)", fill="#475569", font=f_small)

    # ReAct baseline: starts 58, 65, 68, 71, 73, 73, 73, 73, 73, 73, 73, 73
    y_react = [58, 65, 68, 71, 73, 73, 73, 73, 73, 73, 73, 73]
    # ReAct + Reflexion (Heuristic): 58, 85, 88, 90, 92, 94, 94, 95, 96, 96, 97, 97
    y_reflx = [58, 85, 88, 90, 92, 94, 94, 95, 96, 96, 97, 97]

    pts_react = [(xs[i], gy1 - (y_react[i] - 50) / 50.0 * (gy1 - gy0)) for i in range(12)]
    pts_reflx = [(xs[i], gy1 - (y_reflx[i] - 50) / 50.0 * (gy1 - gy0)) for i in range(12)]

    d.line(pts_react, fill="#94A3B8", width=4)
    d.line(pts_reflx, fill="#2563EB", width=5)
    for p in pts_react:
        d.ellipse((p[0]-5, p[1]-5, p[0]+5, p[1]+5), fill="#94A3B8")
    for p in pts_reflx:
        d.ellipse((p[0]-6, p[1]-6, p[0]+6, p[1]+6), fill="#2563EB")

    # Legend for Figure 3 Left (Top-Left)
    d.rectangle((gx0 + 20, gy0 + 20, gx0 + 290, gy0 + 90), fill="#FFFFFF", outline="#CBD5E1", width=1)
    d.line((gx0 + 35, gy0 + 40, gx0 + 75, gy0 + 40), fill="#2563EB", width=4)
    d.ellipse((gx0 + 50, gy0 + 35, gx0 + 60, gy0 + 45), fill="#2563EB")
    d.text((gx0 + 85, gy0 + 30), "ReAct + Reflexion (97%)", fill="#0F172A", font=f_small)
    d.line((gx0 + 35, gy0 + 70, gx0 + 75, gy0 + 70), fill="#94A3B8", width=3)
    d.ellipse((gx0 + 50, gy0 + 65, gx0 + 60, gy0 + 75), fill="#94A3B8")
    d.text((gx0 + 85, gy0 + 60), "ReAct Baseline (73%)", fill="#475569", font=f_small)

    # Annotate +24% gap
    d.line((xs[11], pts_react[11][1], xs[11], pts_reflx[11][1]), fill="#EF4444", width=2)
    d.text((xs[11] - 120, pts_reflx[11][1] + 45), "+24% Lift (130/134)", fill="#EF4444", font=f_bold)

    # Right: Failure reason classification (Hallucination elimination)
    p2 = (920, 120, 1740, 690)
    draw_rounded_rect(d, p2, 14, fill="#F8FAFC", outline="#CBD5E1", width=2)
    d.text((950, 145), "(b) Failure Mode Classification: ReAct vs. Reflexion", fill="#1E293B", font=f_bold)
    d.text((950, 175), "Reflexion completely eliminates repetitive hallucination dead loops (22% -> 0%)", fill="#64748B", font=f_small)

    bx0, by0, bx1, by1 = 1000, 240, 1680, 580
    d.rectangle((bx0, by0, bx1, by1), fill="#FFFFFF", outline="#E2E8F0", width=1)
    for y_val in [0, 5, 10, 15, 20, 25]:
        py = by1 - (y_val / 25.0) * (by1 - by0)
        d.line((bx0, py, bx1, py), fill="#F1F5F9", width=1)
        d.text((bx0 - 35, py - 10), f"{y_val}%", fill="#94A3B8", font=f_tiny)

    modes = ["动作死循环幻觉", "规划冗长低效", "未解环境极限"]
    m_xs = [bx0 + 130 + i * 210 for i in range(3)]
    for i, m in enumerate(modes):
        d.text((m_xs[i] - 10, by1 + 12), m, fill="#475569", font=f_small, anchor="mt")

    bar_w = 45
    r_vals = [22, 15, 5]
    f_vals = [0, 3, 3]

    for i in range(3):
        # ReAct bar
        h_r = (r_vals[i] / 25.0) * (by1 - by0)
        d.rectangle((m_xs[i] - bar_w - 5, by1 - h_r, m_xs[i] - 5, by1), fill="#94A3B8")
        d.text((m_xs[i] - bar_w // 2 - 5, by1 - h_r - 20), f"{r_vals[i]}%", fill="#64748B", font=f_tiny, anchor="mm")
        # Reflexion bar
        h_f = (f_vals[i] / 25.0) * (by1 - by0)
        d.rectangle((m_xs[i] + 5, by1 - h_f, m_xs[i] + bar_w + 5, by1), fill="#2563EB")
        d.text((m_xs[i] + bar_w // 2 + 5, by1 - h_f - 20), f"{f_vals[i]}%", fill="#1E40AF", font=f_tiny, anchor="mm")

    # Legend for right
    d.rectangle((1390, 255, 1660, 325), fill="#FFFFFF", outline="#CBD5E1", width=1)
    d.rectangle((1410, 270, 1435, 285), fill="#94A3B8")
    d.text((1445, 270), "ReAct Baseline", fill="#475569", font=f_small)
    d.rectangle((1410, 300, 1435, 315), fill="#2563EB")
    d.text((1445, 300), "ReAct + Reflexion", fill="#0F172A", font=f_small)

    im.save(str(out_path), quality=95)
    print(f"Generated Figure 3: {out_path}")

# -----------------------------------------------------------------------------
# Figure 4: HotpotQA Multi-hop Reasoning & Episodic Memory Ablation
# -----------------------------------------------------------------------------
def generate_fig4_hotpotqa(out_path: Path):
    W, H = 1800, 750
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)

    f_title = get_font(30, bold=True)
    f_sub = get_font(20, bold=False)
    f_bold = get_font(21, bold=True)
    f_small = get_font(17, bold=False)
    f_tiny = get_font(15, bold=False)

    d.text((60, 28), "Figure 4: HotpotQA Multi-Hop Reasoning & Episodic Memory (EPM) Ablation", fill="#0F172A", font=f_title)
    d.text((60, 70), "Reflexion lifts ReAct from 34% to 54% (+20%); Self-reflection adds +8% over raw trajectory memory", fill="#475569", font=f_sub)

    # Left: Model performance comparison (CoT vs ReAct)
    p1 = (60, 120, 880, 690)
    draw_rounded_rect(d, p1, 14, fill="#F8FAFC", outline="#CBD5E1", width=2)
    d.text((90, 145), "(a) HotpotQA Exact Match Accuracy across Strategies", fill="#1E293B", font=f_bold)
    d.text((90, 175), "Comparison on 100 multi-hop reasoning questions", fill="#64748B", font=f_small)

    gx0, gy0, gx1, gy1 = 150, 240, 840, 580
    d.rectangle((gx0, gy0, gx1, gy1), fill="#FFFFFF", outline="#E2E8F0", width=1)
    for y_val in [0, 20, 40, 60, 80]:
        py = gy1 - (y_val / 80.0) * (gy1 - gy0)
        d.line((gx0, py, gx1, py), fill="#F1F5F9", width=1)
        d.text((gx0 - 35, py - 10), f"{y_val}%", fill="#94A3B8", font=f_tiny)

    strats = ["ReAct (Search)", "CoT (Reasoning)", "CoT (GT Context)"]
    xs = [gx0 + 110, gx0 + 340, gx0 + 570]
    for i, s in enumerate(strats):
        d.text((xs[i], gy1 + 12), s, fill="#475569", font=f_small, anchor="mt")

    base_vals = [34, 39, 61]
    refl_vals = [54, 51, 74]
    bw = 38

    for i in range(3):
        hb = (base_vals[i] / 80.0) * (gy1 - gy0)
        d.rectangle((xs[i] - bw - 4, gy1 - hb, xs[i] - 4, gy1), fill="#94A3B8")
        d.text((xs[i] - bw//2 - 4, gy1 - hb - 18), f"{base_vals[i]}%", fill="#64748B", font=f_tiny, anchor="mm")

        hr = (refl_vals[i] / 80.0) * (gy1 - gy0)
        d.rectangle((xs[i] + 4, gy1 - hr, xs[i] + bw + 4, gy1), fill="#2563EB")
        d.text((xs[i] + bw//2 + 4, gy1 - hr - 18), f"{refl_vals[i]}%", fill="#1E40AF", font=f_tiny, anchor="mm")

    # Legend for Figure 4 Left (Center-Top between Bar 1 and Bar 2)
    d.rectangle((gx0 + 170, gy0 + 18, gx0 + 380, gy0 + 82), fill="#FFFFFF", outline="#CBD5E1", width=1)
    d.rectangle((gx0 + 185, gy0 + 30, gx0 + 208, gy0 + 44), fill="#94A3B8")
    d.text((gx0 + 218, gy0 + 30), "Baseline (Trial 0)", fill="#475569", font=f_small)
    d.rectangle((gx0 + 185, gy0 + 56, gx0 + 208, gy0 + 70), fill="#2563EB")
    d.text((gx0 + 218, gy0 + 56), "+ Reflexion", fill="#0F172A", font=f_small)

    # Right: Episodic Memory Ablation (The +8% Proof)
    p2 = (920, 120, 1740, 690)
    draw_rounded_rect(d, p2, 14, fill="#F8FAFC", outline="#CBD5E1", width=2)
    d.text((950, 145), "(b) Episodic Memory Ablation: Raw Trajectory vs. Reflection", fill="#1E293B", font=f_bold)
    d.text((950, 175), "Isolating the contribution of the verbal reflection step on CoT (GT)", fill="#64748B", font=f_small)

    # Plot area adjusted to y: 240 to 520, card from 550 to 660
    bx0, by0, bx1, by1 = 1000, 240, 1680, 520
    d.rectangle((bx0, by0, bx1, by1), fill="#FFFFFF", outline="#E2E8F0", width=1)
    for y_val in [40, 50, 60, 70, 80]:
        py = by1 - (y_val - 40) / 40.0 * (by1 - by0)
        d.line((bx0, py, bx1, py), fill="#F1F5F9", width=1)
        d.text((bx0 - 35, py - 10), f"{y_val}%", fill="#94A3B8", font=f_tiny)

    ab_names = ["Baseline (CoT GT)", "+ Raw Trajectory EPM", "+ Full Reflexion"]
    ab_xs = [bx0 + 130 + i * 210 for i in range(3)]
    for i, a in enumerate(ab_names):
        d.text((ab_xs[i], by1 + 12), a, fill="#475569", font=f_small, anchor="mt")

    ab_vals = [61, 66, 74]
    cols = ["#94A3B8", "#F59E0B", "#10B981"]
    ab_bw = 70

    for i in range(3):
        h = (ab_vals[i] - 40) / 40.0 * (by1 - by0)
        d.rectangle((ab_xs[i] - ab_bw//2, by1 - h, ab_xs[i] + ab_bw//2, by1), fill=cols[i])
        d.text((ab_xs[i], by1 - h - 22), f"{ab_vals[i]}%", fill=cols[i], font=f_bold, anchor="mm")

    # Annotate the +8% lift
    d.line((ab_xs[1], by1 - (66 - 40)/40.0*(by1-by0), ab_xs[2], by1 - (74 - 40)/40.0*(by1-by0)), fill="#EF4444", width=3)
    d.text((ab_xs[1] + 115, by1 - (70 - 40)/40.0*(by1-by0) - 25), "+8% Semantic Gain", fill="#EF4444", font=f_bold, anchor="mm")

    # Takeaway card placed comfortably below the plot
    draw_rounded_rect(d, (980, 560, 1700, 660), 10, fill="#EFF6FF", outline="#BFDBFE", width=1)
    d.text((1000, 580), "消融结论：仅将上一次错误轨迹放进上下文 (+5%) 远不如反思提炼 (+13%)！", fill="#1E40AF", font=f_small)
    d.text((1000, 615), "第一人称自然语言反思提供了可泛化的搜索修剪提示，而非死记硬背历史。", fill="#3B82F6", font=f_tiny)

    im.save(str(out_path), quality=95)
    print(f"Generated Figure 4: {out_path}")

# -----------------------------------------------------------------------------
# Figure 5: Programming Benchmarks & False Positive Trap Diagnostic
# -----------------------------------------------------------------------------
def generate_fig5_programming(out_path: Path):
    W, H = 1800, 750
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)

    f_title = get_font(30, bold=True)
    f_sub = get_font(20, bold=False)
    f_bold = get_font(21, bold=True)
    f_small = get_font(17, bold=False)
    f_tiny = get_font(15, bold=False)

    d.text((60, 28), "Figure 5: Code Generation SOTA & The False Positive Test Generation Trap", fill="#0F172A", font=f_title)
    d.text((60, 70), "HumanEval Pass@1 reaches 91.0%; Deep diagnostic on why Reflexion regressed on MBPP Python (16.3% FP rate)", fill="#475569", font=f_sub)

    # Left: Pass@1 on benchmarks
    p1 = (60, 120, 880, 690)
    draw_rounded_rect(d, p1, 14, fill="#F8FAFC", outline="#CBD5E1", width=2)
    d.text((90, 145), "(a) Code Generation Pass@1 Accuracy Comparison", fill="#1E293B", font=f_bold)
    d.text((90, 175), "GPT-4 Baseline vs. Reflexion across Python & Rust", fill="#64748B", font=f_small)

    gx0, gy0, gx1, gy1 = 150, 240, 840, 580
    d.rectangle((gx0, gy0, gx1, gy1), fill="#FFFFFF", outline="#E2E8F0", width=1)
    for y_val in [0, 20, 40, 60, 80, 100]:
        py = gy1 - (y_val / 100.0) * (gy1 - gy0)
        d.line((gx0, py, gx1, py), fill="#F1F5F9", width=1)
        d.text((gx0 - 45, py - 10), f"{y_val}%", fill="#94A3B8", font=f_tiny)

    benchs = ["HumanEval (PY)", "HumanEval (RS)", "LeetcodeHard", "MBPP (PY)"]
    xs = [gx0 + 90 + i * 165 for i in range(4)]
    for i, b in enumerate(benchs):
        d.text((xs[i], gy1 + 12), b, fill="#475569", font=f_tiny, anchor="mt")

    b_vals = [80.1, 60.0, 7.5, 80.1]
    r_vals = [91.0, 68.0, 15.0, 77.1]
    bw = 32

    for i in range(4):
        hb = (b_vals[i] / 100.0) * (gy1 - gy0)
        d.rectangle((xs[i] - bw - 4, gy1 - hb, xs[i] - 4, gy1), fill="#94A3B8")
        d.text((xs[i] - bw//2 - 4, gy1 - hb - 18), f"{b_vals[i]:.1f}%", fill="#64748B", font=f_tiny, anchor="mm")

        hr = (r_vals[i] / 100.0) * (gy1 - gy0)
        bar_col = "#2563EB" if r_vals[i] >= b_vals[i] else "#EF4444"
        d.rectangle((xs[i] + 4, gy1 - hr, xs[i] + bw + 4, gy1), fill=bar_col)
        d.text((xs[i] + bw//2 + 4, gy1 - hr - 18), f"{r_vals[i]:.1f}%", fill=bar_col, font=f_tiny, anchor="mm")

    # Legend for Figure 5 Left (Top-Left)
    d.rectangle((gx0 + 20, gy0 + 20, gx0 + 240, gy0 + 90), fill="#FFFFFF", outline="#CBD5E1", width=1)
    d.rectangle((gx0 + 35, gy0 + 35, gx0 + 60, gy0 + 50), fill="#94A3B8")
    d.text((gx0 + 70, gy0 + 35), "GPT-4 Baseline", fill="#475569", font=f_small)
    d.rectangle((gx0 + 35, gy0 + 65, gx0 + 60, gy0 + 80), fill="#2563EB")
    d.text((gx0 + 70, gy0 + 65), "Reflexion", fill="#0F172A", font=f_small)

    # Right: False Positive Test Diagnostic (Table 2 Analysis)
    p2 = (920, 120, 1740, 690)
    draw_rounded_rect(d, p2, 14, fill="#F8FAFC", outline="#CBD5E1", width=2)
    d.text((950, 145), "(b) The False Positive Trap: Why MBPP Regressed (Table 2 Analysis)", fill="#1E293B", font=f_bold)
    d.text((950, 175), "Self-generated tests act as an imperfect evaluator; Flaky tests mislead the agent", fill="#64748B", font=f_small)

    c_w = 370
    c_h = 240
    # HumanEval
    draw_rounded_rect(d, (950, 230, 950 + c_w, 230 + c_h), 10, fill="#F0FDF4", outline="#22C55E", width=2)
    d.text((970, 255), "HumanEval Python (成功案例)", fill="#166534", font=f_bold)
    d.text((970, 295), "• 假阳性率 (FP Rate): 仅 1.4%", fill="#15803D", font=f_small)
    d.text((970, 330), "• 测试生成准确率极高", fill="#475569", font=f_small)
    d.text((970, 365), "• 错误代码很难侥幸通过单测", fill="#475569", font=f_small)
    d.text((970, 400), "• 最终 Pass@1: 80.1% -> 91.0% (+11%)", fill="#166534", font=f_bold)

    # MBPP Python
    draw_rounded_rect(d, (1350, 230, 1350 + c_w, 230 + c_h), 10, fill="#FEF2F2", outline="#EF4444", width=2)
    d.text((1370, 255), "MBPP Python (假阳性反噬)", fill="#991B1B", font=f_bold)
    d.text((1370, 295), "• 假阳性率 (FP Rate): 高达 16.3%!", fill="#DC2626", font=f_bold)
    d.text((1370, 330), "• 自编单测过于宽松/脆弱 (Flaky)", fill="#475569", font=f_small)
    d.text((1370, 365), "• 错误代码通过单测，智能体过早退出", fill="#475569", font=f_small)
    d.text((1370, 400), "• 最终 Pass@1: 80.1% -> 77.1% (倒退 3%)", fill="#991B1B", font=f_bold)

    # Summary box
    draw_rounded_rect(d, (950, 495, 1710, 660), 10, fill="#FFFFFF", outline="#CBD5E1", width=1)
    d.text((970, 520), "核心第一性原理启示：", fill="#0F172A", font=f_bold)
    d.text((970, 555), "1. 假阴性 (FN) 优于假阳性 (FP)：测试未过但代码实际正确，智能体仍可利用反思保全代码；", fill="#475569", font=f_small)
    d.text((970, 590), "2. 假阳性是反思死敌：一旦错误代码意外通过单测，系统便误以为达标而提前终止；", fill="#475569", font=f_small)
    d.text((970, 625), "3. 结论：评估器 (Evaluator) 的准确度，直接决定了语言强化学习的理论天花板！", fill="#1E40AF", font=f_bold)

    im.save(str(out_path), quality=95)
    print(f"Generated Figure 5: {out_path}")

# -----------------------------------------------------------------------------
# Figure 6: Ablation on HumanEval Rust & Evolution to Modern Agentic RL
# -----------------------------------------------------------------------------
def generate_fig6_ablation_and_evolution(out_path: Path):
    W, H = 1800, 750
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)

    f_title = get_font(30, bold=True)
    f_sub = get_font(20, bold=False)
    f_bold = get_font(21, bold=True)
    f_small = get_font(17, bold=False)
    f_tiny = get_font(15, bold=False)

    d.text((60, 28), "Figure 6: HumanEval Rust Ablation & The Evolution from Reflexion to Agentic RL", fill="#0F172A", font=f_title)
    d.text((60, 70), "Both test generation and self-reflection are strictly load-bearing; Roadmap to modern autonomous agents", fill="#475569", font=f_sub)

    # Left: HumanEval Rust 50 hardest problems ablation
    p1 = (60, 120, 880, 690)
    draw_rounded_rect(d, p1, 14, fill="#F8FAFC", outline="#CBD5E1", width=2)
    d.text((90, 145), "(a) HumanEval Rust (50 Hardest) Component Ablation", fill="#1E293B", font=f_bold)
    d.text((90, 175), "Table 3: Validating why test generation & reflection must coexist", fill="#64748B", font=f_small)

    gx0, gy0, gx1, gy1 = 150, 240, 840, 580
    d.rectangle((gx0, gy0, gx1, gy1), fill="#FFFFFF", outline="#E2E8F0", width=1)
    for y_val in [40, 50, 60, 70]:
        py = gy1 - (y_val - 40) / 30.0 * (gy1 - gy0)
        d.line((gx0, py, gx1, py), fill="#F1F5F9", width=1)
        d.text((gx0 - 35, py - 10), f"{y_val}%", fill="#94A3B8", font=f_tiny)

    cases = ["Base Model", "- Test Gen", "- Reflection", "Full Reflexion"]
    c_xs = [gx0 + 80 + i * 170 for i in range(4)]
    for i, c in enumerate(cases):
        d.text((c_xs[i], gy1 + 12), c, fill="#475569", font=f_small, anchor="mt")

    vals = [60, 52, 60, 68]
    cols = ["#94A3B8", "#EF4444", "#F59E0B", "#10B981"]
    bw = 65

    for i in range(4):
        h = (vals[i] - 40) / 30.0 * (gy1 - gy0)
        d.rectangle((c_xs[i] - bw//2, gy1 - h, c_xs[i] + bw//2, gy1), fill=cols[i])
        d.text((c_xs[i], gy1 - h - 22), f"{vals[i]}%", fill=cols[i], font=f_bold, anchor="mm")

    # Annotate drops with clear pill badges
    draw_rounded_rect(d, (c_xs[1] - 65, gy1 - 130, c_xs[1] + 65, gy1 - 70), 8, fill="#FEF2F2", outline="#EF4444", width=1)
    d.text((c_xs[1], gy1 - 115), "盲目修改", fill="#991B1B", font=f_tiny, anchor="mm")
    d.text((c_xs[1], gy1 - 88), "劣化为 52%", fill="#DC2626", font=f_tiny, anchor="mm")

    draw_rounded_rect(d, (c_xs[2] - 65, gy1 - 130, c_xs[2] + 65, gy1 - 70), 8, fill="#FFFBEB", outline="#F59E0B", width=1)
    d.text((c_xs[2], gy1 - 115), "缺乏反思", fill="#92400E", font=f_tiny, anchor="mm")
    d.text((c_xs[2], gy1 - 88), "停留在 60%", fill="#B45309", font=f_tiny, anchor="mm")

    # Right: The Evolution Map: From Reflexion to DeepSeek-R1 & Agentic RL
    p2 = (920, 120, 1740, 690)
    draw_rounded_rect(d, p2, 14, fill="#F8FAFC", outline="#CBD5E1", width=2)
    d.text((950, 145), "(b) The Evolution to Modern Agentic RL (2023 -> 2026)", fill="#1E293B", font=f_bold)
    d.text((950, 175), "From prompt-level verbal memory to end-to-end self-evolving reasoning policies", fill="#64748B", font=f_small)

    evo_steps = [
        ("2023 · 开山之作: Reflexion (NeurIPS 2023)",
         "开创语言强化学习 (Verbal RL)，以滑动窗口 mem 存储语义反思，无需更新参数。",
         "#EFF6FF", "#3B82F6"),
        ("2024 · 检索与长程记忆: MemGPT & Agentic Memory",
         "打破 FIFO 窗口限制，引入向量数据库分层检索 (Hierarchical Memory) 与自进化工具库。",
         "#F0FDF4", "#22C55E"),
        ("2025 · 纯强化学习内化: DeepSeek-R1 & GRPO (RLVR)",
         "将显式反思机制通过强化学习内化进模型权重，长思维链自发涌现顿悟与回溯。",
         "#FEF3C7", "#D97706"),
        ("2026 · 测试时自进化智能体: Test-Time Scaling for Agents",
         "测试时自适应调配采样与反思算力，构建感知-工具-验证-反思的大规模闭环系统。",
         "#F3E8FF", "#9333EA")
    ]
    cur_ey = 210
    for title, desc, fcol, ocol in evo_steps:
        draw_rounded_rect(d, (950, cur_ey, 1710, cur_ey + 95), 10, fill=fcol, outline=ocol, width=2)
        d.text((970, cur_ey + 16), title, fill="#0F172A", font=f_bold)
        d.text((970, cur_ey + 52), desc, fill="#475569", font=f_small)
        cur_ey += 115

    im.save(str(out_path), quality=95)
    print(f"Generated Figure 6: {out_path}")

if __name__ == "__main__":
    generate_fig1_overview(ASSETS_DIR / "fig1_reflexion_overview.png")
    generate_fig2_algorithm(ASSETS_DIR / "fig2_tripartite_architecture.png")
    generate_fig3_alfworld(ASSETS_DIR / "fig3_alfworld_benchmark.png")
    generate_fig4_hotpotqa(ASSETS_DIR / "fig4_hotpotqa_ablation.png")
    generate_fig5_programming(ASSETS_DIR / "fig5_programming_benchmarks.png")
    generate_fig6_ablation_and_evolution(ASSETS_DIR / "fig6_ablation_and_evolution.png")
    print("All 6 publication figures generated successfully in build/assets/!")
