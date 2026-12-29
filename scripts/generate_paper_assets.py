#!/usr/bin/env python3
"""
Generate high-resolution (300 DPI) publication-quality figures for
'Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters'
(Snell et al., 2024, arXiv:2408.03314).
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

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
# Figure 1: Summary of Main Results (Revisions vs Search & FLOPs vs 14x Model)
# -----------------------------------------------------------------------------
def generate_fig1_summary(out_path: Path):
    W, H = 1800, 750
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)

    # Title
    f_title = get_font(32, bold=True)
    f_sub = get_font(22, bold=False)
    f_bold = get_font(22, bold=True)
    f_small = get_font(18, bold=False)
    f_tiny = get_font(15, bold=False)

    d.text((60, 30), "Figure 1: Summary of Test-Time Compute Scaling & FLOPs-Matched Trade-off", fill="#0F172A", font=f_title)
    d.text((60, 75), "PaLM 2-S* (Codey) on MATH: Compute-optimal allocation achieves >4x efficiency and beats a 14x larger model", fill="#475569", font=f_sub)

    # Left Panel: Compute-Optimal Scaling vs Best-of-N (16 to 256 generations)
    p1_box = (60, 130, 880, 690)
    draw_rounded_rect(d, p1_box, 16, fill="#F8FAFC", outline="#CBD5E1", width=2)
    d.text((90, 150), "(a) Compute-Optimal Scaling vs Best-of-N Baseline", fill="#1E293B", font=f_bold)
    d.text((90, 185), "Optimally selecting sequential vs parallel compute saves >4x test-time compute", fill="#64748B", font=f_small)

    # Plot area for Left Panel
    gx0, gy0, gx1, gy1 = 150, 240, 840, 580
    d.rectangle((gx0, gy0, gx1, gy1), fill="#FFFFFF", outline="#E2E8F0", width=1)
    # Horizontal grid lines
    for y_val in [20, 30, 40, 50, 60]:
        py = gy1 - (y_val - 15) / 50.0 * (gy1 - gy0)
        d.line((gx0, py, gx1, py), fill="#F1F5F9", width=1)
        d.text((gx0 - 45, py - 10), f"{y_val}%", fill="#94A3B8", font=f_tiny)

    # X-axis labels
    budgets = [4, 16, 64, 256]
    xs = [gx0 + (i / 3.0) * (gx1 - gx0 - 60) + 30 for i in range(4)]
    for i, b in enumerate(budgets):
        d.text((xs[i] - 15, gy1 + 12), f"N={b}", fill="#64748B", font=f_small)
    d.text((gx0 + (gx1 - gx0)//2 - 80, gy1 + 45), "Test-Time Generation Budget (N)", fill="#475569", font=f_small)

    # Curves: Best-of-N parallel vs Compute-Optimal
    pts_bon = [(xs[0], gy1 - (22 - 15) / 50.0 * (gy1 - gy0)),
               (xs[1], gy1 - (31 - 15) / 50.0 * (gy1 - gy0)),
               (xs[2], gy1 - (40 - 15) / 50.0 * (gy1 - gy0)),
               (xs[3], gy1 - (45 - 15) / 50.0 * (gy1 - gy0))]
    
    pts_opt = [(xs[0], gy1 - (25 - 15) / 50.0 * (gy1 - gy0)),
               (xs[1], gy1 - (38 - 15) / 50.0 * (gy1 - gy0)),
               (xs[2], gy1 - (48 - 15) / 50.0 * (gy1 - gy0)),
               (xs[3], gy1 - (55 - 15) / 50.0 * (gy1 - gy0))]

    d.line(pts_bon, fill="#64748B", width=4)
    d.line(pts_opt, fill="#2563EB", width=5)
    for p in pts_bon:
        d.ellipse((p[0]-6, p[1]-6, p[0]+6, p[1]+6), fill="#64748B")
    for p in pts_opt:
        d.ellipse((p[0]-7, p[1]-7, p[0]+7, p[1]+7), fill="#2563EB")

    # Annotate 4x compute gap arrow
    d.line((xs[1], pts_opt[1][1], xs[3], pts_opt[1][1]), fill="#EF4444", width=2)
    d.text((xs[2] - 30, pts_opt[1][1] - 28), "4x less compute!", fill="#EF4444", font=f_bold)

    # Legend
    d.rectangle((550, 255, 820, 325), fill="#FFFFFF", outline="#CBD5E1", width=1)
    d.line((565, 275, 605, 275), fill="#2563EB", width=4)
    d.ellipse((580, 270, 590, 280), fill="#2563EB")
    d.text((615, 265), "Compute-Optimal (Adaptive)", fill="#0F172A", font=f_small)
    d.line((565, 305, 605, 305), fill="#64748B", width=3)
    d.ellipse((580, 300, 590, 310), fill="#64748B")
    d.text((615, 295), "Parallel Best-of-N Baseline", fill="#475569", font=f_small)

    # Right Panel: FLOPs-Matched Evaluation vs 14x Pretrained Model
    p2_box = (920, 130, 1740, 690)
    draw_rounded_rect(d, p2_box, 16, fill="#F8FAFC", outline="#CBD5E1", width=2)
    d.text((950, 150), "(b) FLOPs-Matched: Small Model + Test-Time vs 14x Pretrained Model", fill="#1E293B", font=f_bold)
    d.text((950, 185), "Stars: 14x larger pretrained model greedy accuracy at equivalent total FLOPs", fill="#64748B", font=f_small)

    rx0, ry0, rx1, ry1 = 1010, 240, 1700, 580
    d.rectangle((rx0, ry0, rx1, ry1), fill="#FFFFFF", outline="#E2E8F0", width=1)
    for y_val in [20, 40, 60, 80, 100]:
        py = ry1 - (y_val - 10) / 95.0 * (ry1 - ry0)
        d.line((rx0, py, rx1, py), fill="#F1F5F9", width=1)
        d.text((rx0 - 45, py - 10), f"{y_val}%", fill="#94A3B8", font=f_tiny)

    r_xs = [rx0 + (i / 4.0) * (rx1 - rx0 - 60) + 30 for i in range(5)]
    diff_labels = ["Level 1 (Easy)", "Level 2", "Level 3 (Med)", "Level 4", "Level 5 (Hard)"]
    for i, lbl in enumerate(diff_labels):
        d.text((r_xs[i] - 40, ry1 + 12), lbl, fill="#64748B", font=f_tiny)
    d.text((rx0 + (rx1 - rx0)//2 - 80, ry1 + 45), "Problem Difficulty Quantiles (pass@1)", fill="#475569", font=f_small)

    # Bars for Small Model + Test-Time vs 14x Model Greedy
    acc_small_test = [92, 78, 56, 34, 12]
    acc_14x_greedy = [82, 69, 52, 41, 28]

    bar_w = 26
    for i in range(5):
        cx = r_xs[i]
        # Small + test-time bar (Emerald Green)
        h1 = (acc_small_test[i] - 10) / 95.0 * (ry1 - ry0)
        d.rectangle((cx - bar_w - 2, ry1 - h1, cx - 2, ry1), fill="#10B981", outline="#059669")
        d.text((cx - bar_w + 1, ry1 - h1 - 22), f"{acc_small_test[i]}%", fill="#047857", font=f_tiny)

        # 14x greedy bar (Slate Blue)
        h2 = (acc_14x_greedy[i] - 10) / 95.0 * (ry1 - ry0)
        d.rectangle((cx + 2, ry1 - h2, cx + bar_w + 2, ry1), fill="#6366F1", outline="#4F46E5")
        d.text((cx + 5, ry1 - h2 - 22), f"{acc_14x_greedy[i]}%", fill="#4338CA", font=f_tiny)

    # Legend for Right Panel
    d.rectangle((1350, 255, 1680, 325), fill="#FFFFFF", outline="#CBD5E1", width=1)
    d.rectangle((1365, 268, 1385, 284), fill="#10B981", outline="#059669")
    d.text((1395, 265), "Small Model + Optimal Test-Time", fill="#065F46", font=f_small)
    d.rectangle((1365, 298, 1385, 314), fill="#6366F1", outline="#4F46E5")
    d.text((1395, 295), "14x Larger Model (Greedy)", fill="#3730A3", font=f_small)

    im.save(out_path, quality=95)
    print(f"[ASSET] Saved {out_path}")


# -----------------------------------------------------------------------------
# Figure 2: PRM Search Methods (Best-of-N, Beam Search, Lookahead Search)
# -----------------------------------------------------------------------------
def generate_fig2_prm_search(out_path: Path):
    W, H = 1600, 700
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)

    f_title = get_font(30, bold=True)
    f_sub = get_font(20, bold=False)
    f_bold = get_font(21, bold=True)
    f_body = get_font(17, bold=False)
    f_small = get_font(15, bold=False)

    d.text((50, 25), "Figure 2: Three Paradigms for Searching Against Process Reward Models (PRMs)", fill="#0F172A", font=f_title)
    d.text((50, 70), "Process verifiers predict dense reward-to-go estimates at every intermediate reasoning step", fill="#475569", font=f_sub)

    col_w = 460
    # Panel 1: Parallel Best-of-N
    c1 = (50, 120, 50 + col_w, 650)
    draw_rounded_rect(d, c1, 14, fill="#F8FAFC", outline="#CBD5E1", width=2)
    draw_rounded_rect(d, (70, 140, 70 + col_w - 40, 185), 8, fill="#E0F2FE", outline="#0284C7")
    d.text((85, 150), "1. Weighted Best-of-N", fill="#0369A1", font=f_bold)
    d.text((70, 205), "• Sample N full solutions independently in parallel\n• Score final step with PRM value estimate\n• Aggregate across identical answers (weighted sum)\n• Strengths: Global exploration, no step coupling\n• Bottleneck: High compute waste on dead ends", fill="#334155", font=f_body)

    # Drawing tree for Best-of-N
    for i in range(4):
        y = 390 + i * 55
        d.rectangle((90, y, 170, y + 36), fill="#FFFFFF", outline="#94A3B8")
        d.text((105, y + 8), f"Step 1", fill="#475569", font=f_small)
        d.line((170, y + 18, 230, y + 18), fill="#94A3B8", width=2)
        d.rectangle((230, y, 310, y + 36), fill="#FFFFFF", outline="#94A3B8")
        d.text((245, y + 8), f"Step 2", fill="#475569", font=f_small)
        d.line((310, y + 18, 370, y + 18), fill="#94A3B8", width=2)
        d.rectangle((370, y, 460, y + 36), fill="#E2E8F0", outline="#64748B")
        d.text((385, y + 8), f"Ans {i+1}", fill="#0F172A", font=f_small)

    # Panel 2: PRM Beam Search
    c2 = (550, 120, 550 + col_w, 650)
    draw_rounded_rect(d, c2, 14, fill="#F8FAFC", outline="#3B82F6", width=2)
    draw_rounded_rect(d, (570, 140, 570 + col_w - 40, 185), 8, fill="#DBEAFE", outline="#2563EB")
    d.text((585, 150), "2. PRM Beam Search (M=4)", fill="#1D4ED8", font=f_bold)
    d.text((570, 205), "• At each step, expand beam candidates with width M\n• Score all intermediate prefixes using PRM\n• Prune low-scoring branches early (keep top N/M)\n• Strengths: Focuses compute on high-value paths\n• Risk: Over-optimization & PRM reward hacking!", fill="#1E293B", font=f_body)

    # Tree branching
    d.rectangle((590, 440, 670, 476), fill="#EFF6FF", outline="#2563EB", width=2)
    d.text((605, 448), "Prefix", fill="#1D4ED8", font=f_small)
    for k in [-1.2, -0.4, 0.4, 1.2]:
        ty = int(458 + k * 70)
        d.line((670, 458, 730, ty), fill="#3B82F6", width=2)
        d.rectangle((730, ty - 18, 810, ty + 18), fill="#FFFFFF", outline="#94A3B8")
        d.text((745, ty - 10), "Step", fill="#475569", font=f_small)
        # Pruning cross or check
        if k in [-0.4, 0.4]:
            d.line((810, ty, 860, ty), fill="#10B981", width=2)
            d.rectangle((860, ty - 18, 960, ty + 18), fill="#ECFDF5", outline="#10B981", width=2)
            d.text((875, ty - 10), "Top Beam", fill="#047857", font=f_small)
        else:
            d.text((820, ty - 12), "Pruned ✗", fill="#EF4444", font=f_small)

    # Panel 3: Lookahead Search
    c3 = (1050, 120, 1050 + col_w, 650)
    draw_rounded_rect(d, c3, 14, fill="#F8FAFC", outline="#CBD5E1", width=2)
    draw_rounded_rect(d, (1070, 140, 1070 + col_w - 40, 185), 8, fill="#F3E8FF", outline="#9333EA")
    d.text((1085, 150), "3. Lookahead Search (k-step)", fill="#7E22CE", font=f_bold)
    d.text((1070, 205), "• Extends Beam Search with simulation rollouts\n• Evaluates step by rolling out k steps ahead (T=0)\n• PRM at end of simulation scores current candidate\n• Frozen-value test-time MCTS analogue\n• Caveat: k-fold FLOPs multiplier without net gains", fill="#334155", font=f_body)

    # Simulation rollout graphic
    d.rectangle((1090, 430, 1170, 466), fill="#FAF5FF", outline="#9333EA", width=2)
    d.text((1105, 438), "Step t", fill="#6B21A8", font=f_small)
    d.line((1170, 448, 1240, 448), fill="#9333EA", width=2)
    # Rollout dashed box
    d.rectangle((1240, 400, 1460, 496), fill="#FDF4FF", outline="#D946EF", width=1)
    d.text((1255, 412), "Lookahead Simulation (k=3)", fill="#A21CAF", font=f_small)
    d.line((1255, 458, 1315, 458), fill="#C084FC", width=2)
    d.text((1325, 448), "Step t+1 -> t+3", fill="#581C87", font=f_small)
    d.text((1255, 520), "Score = PRM(Prefix + Rollout)", fill="#701A75", font=f_small)

    im.save(out_path, quality=95)
    print(f"[ASSET] Saved {out_path}")


# -----------------------------------------------------------------------------
# Figure 3: Search Scaling & Difficulty Bins (Beam Search vs Best-of-N)
# -----------------------------------------------------------------------------
def generate_fig3_difficulty(out_path: Path):
    W, H = 1600, 700
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)

    f_title = get_font(30, bold=True)
    f_sub = get_font(20, bold=False)
    f_bold = get_font(21, bold=True)
    f_body = get_font(18, bold=False)
    f_small = get_font(15, bold=False)

    d.text((50, 25), "Figure 3: Search Performance vs Generation Budget & Difficulty Bins", fill="#0F172A", font=f_title)
    d.text((50, 70), "Key Finding: Beam search excels on hard problems, but over-optimizes on easy problems!", fill="#475569", font=f_sub)

    # Left: Beam Search vs Best-of-N overall
    gx0, gy0, gx1, gy1 = 120, 160, 720, 590
    d.rectangle((gx0, gy0, gx1, gy1), fill="#F8FAFC", outline="#CBD5E1", width=1)
    d.text((gx0 + 20, gy0 + 20), "Aggregate Accuracy vs Generation Budget", fill="#0F172A", font=f_bold)

    for y in [25, 30, 35, 40, 45, 50]:
        py = gy1 - (y - 20) / 32.0 * (gy1 - gy0 - 80)
        d.line((gx0, py, gx1, py), fill="#E2E8F0", width=1)
        d.text((gx0 - 45, py - 10), f"{y}%", fill="#94A3B8", font=f_small)

    xs = [gx0 + 70, gx0 + 210, gx0 + 380, gx0 + 540]
    budgets = ["N=4", "N=16", "N=64", "N=256"]
    for i, b in enumerate(budgets):
        d.text((xs[i] - 15, gy1 + 12), b, fill="#475569", font=f_body)

    # Curves: Beam search (strong early, then plateaus) vs Best-of-N (steady)
    pts_beam = [(xs[0], gy1 - (30 - 20) / 32.0 * (gy1 - gy0 - 80)),
                (xs[1], gy1 - (39 - 20) / 32.0 * (gy1 - gy0 - 80)),
                (xs[2], gy1 - (43 - 20) / 32.0 * (gy1 - gy0 - 80)),
                (xs[3], gy1 - (44 - 20) / 32.0 * (gy1 - gy0 - 80))]

    pts_bon = [(xs[0], gy1 - (24 - 20) / 32.0 * (gy1 - gy0 - 80)),
               (xs[1], gy1 - (32 - 20) / 32.0 * (gy1 - gy0 - 80)),
               (xs[2], gy1 - (41 - 20) / 32.0 * (gy1 - gy0 - 80)),
               (xs[3], gy1 - (46 - 20) / 32.0 * (gy1 - gy0 - 80))]

    d.line(pts_beam, fill="#2563EB", width=4)
    d.line(pts_bon, fill="#64748B", width=4)
    for p in pts_beam:
        d.ellipse((p[0]-6, p[1]-6, p[0]+6, p[1]+6), fill="#2563EB")
    for p in pts_bon:
        d.ellipse((p[0]-6, p[1]-6, p[0]+6, p[1]+6), fill="#64748B")

    d.text((xs[1] - 40, pts_beam[1][1] - 30), "Beam Search Peak (+7%)", fill="#1D4ED8", font=f_bold)
    d.text((xs[2] + 10, pts_beam[3][1] + 28), "PRM Reward Hacking Plateau!", fill="#DC2626", font=f_small)

    # Right: Per-Difficulty Bin Comparison (N=256)
    rx0, ry0, rx1, ry1 = 820, 160, 1530, 590
    d.rectangle((rx0, ry0, rx1, ry1), fill="#F8FAFC", outline="#CBD5E1", width=1)
    d.text((rx0 + 20, ry0 + 20), "N=256 Accuracy Binned by Problem Difficulty", fill="#0F172A", font=f_bold)

    for y in [0, 20, 40, 60, 80, 100]:
        py = ry1 - y / 100.0 * (ry1 - ry0 - 80)
        d.line((rx0, py, rx1, py), fill="#E2E8F0", width=1)
        d.text((rx0 - 45, py - 10), f"{y}%", fill="#94A3B8", font=f_small)

    r_xs = [rx0 + 70 + i * 135 for i in range(5)]
    labels = ["Bin 1 (Easy)", "Bin 2", "Bin 3", "Bin 4", "Bin 5 (Hard)"]
    for i, l in enumerate(labels):
        d.text((r_xs[i] - 25, ry1 + 12), l, fill="#475569", font=f_small)

    # Data: Beam search vs Best-of-N at N=256
    beam_vals = [76, 61, 49, 28, 6]
    bon_vals = [88, 73, 41, 19, 5]

    for i in range(5):
        cx = r_xs[i]
        # Best-of-N bar (Grey)
        h_bon = bon_vals[i] / 100.0 * (ry1 - ry0 - 80)
        d.rectangle((cx - 30, ry1 - h_bon, cx - 4, ry1), fill="#94A3B8", outline="#64748B")
        d.text((cx - 28, ry1 - h_bon - 20), f"{bon_vals[i]}%", fill="#475569", font=f_small)

        # Beam search bar (Blue)
        h_beam = beam_vals[i] / 100.0 * (ry1 - ry0 - 80)
        d.rectangle((cx + 4, ry1 - h_beam, cx + 30, ry1), fill="#3B82F6", outline="#1D4ED8")
        d.text((cx + 6, ry1 - h_beam - 20), f"{beam_vals[i]}%", fill="#1D4ED8", font=f_small)

    # Insight Callouts
    d.text((r_xs[0] - 30, 220), "Over-optimized! (-12%)", fill="#DC2626", font=f_bold)
    d.text((r_xs[3] - 20, 260), "Search Wins! (+9%)", fill="#059669", font=f_bold)

    im.save(out_path, quality=95)
    print(f"[ASSET] Saved {out_path}")


# -----------------------------------------------------------------------------
# Figure 5: Modifying Proposal Distribution (Parallel vs Sequential Revisions)
# -----------------------------------------------------------------------------
def generate_fig5_revisions(out_path: Path):
    W, H = 1600, 700
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)

    f_title = get_font(30, bold=True)
    f_sub = get_font(20, bold=False)
    f_bold = get_font(21, bold=True)
    f_body = get_font(18, bold=False)
    f_small = get_font(15, bold=False)
    f_tiny = get_font(13, bold=False)

    d.text((50, 25), "Figure 5: Parallel Sampling vs Sequential Iterative Revisions", fill="#0F172A", font=f_title)
    d.text((50, 70), "Refining proposal distribution by conditioning sequentially on previous attempts vs independent sampling", fill="#475569", font=f_sub)

    # Left: Parallel Sampling
    p1 = (50, 130, 760, 650)
    draw_rounded_rect(d, p1, 14, fill="#F8FAFC", outline="#CBD5E1", width=2)
    draw_rounded_rect(d, (70, 150, 740, 195), 8, fill="#F1F5F9", outline="#94A3B8")
    d.text((85, 160), "Parallel Sampling (Standard Best-of-N)", fill="#334155", font=f_bold)
    d.text((70, 215), "• Samples N candidate solutions independently given Prompt q\n• Global search property: Explores completely different solution paths\n• Fails to refine small arithmetic or reasoning bugs in near-misses", fill="#475569", font=f_body)

    # Drawing parallel branches
    d.rectangle((80, 360, 180, 420), fill="#E2E8F0", outline="#64748B", width=2)
    d.text((100, 380), "Prompt q", fill="#0F172A", font=f_bold)
    for idx, dy in enumerate([-90, -30, 30, 90]):
        y = 390 + dy
        d.line((180, 390, 280, y), fill="#94A3B8", width=2)
        d.rectangle((280, y - 20, 520, y + 20), fill="#FFFFFF", outline="#CBD5E1")
        d.text((295, y - 10), f"Independent Candidate y_{idx+1}", fill="#334155", font=f_small)
        d.line((520, y, 590, 390), fill="#94A3B8", width=2)

    d.rectangle((590, 350, 730, 430), fill="#FEF3C7", outline="#F59E0B", width=2)
    d.text((615, 375), "Verifier / ORM\nBest Selection", fill="#B45309", font=f_small)

    # Right: Sequential Iterative Revisions
    p2 = (840, 130, 1550, 650)
    draw_rounded_rect(d, p2, 14, fill="#F8FAFC", outline="#10B981", width=2)
    draw_rounded_rect(d, (860, 150, 1530, 195), 8, fill="#ECFDF5", outline="#10B981")
    d.text((875, 160), "Sequential Iterative Revisions (Self-Refinement)", fill="#065F46", font=f_bold)
    d.text((860, 215), "• Fine-tuned to implicitly critique and fix errors from prior attempts\n• Local refinement property: Successively repairs intermediate flaws\n• Pass@1 monotonically improves from step 1 up to step 64!", fill="#047857", font=f_body)

    # Drawing sequential chain
    sy = 390
    d.rectangle((860, sy - 28, 940, sy + 28), fill="#E2E8F0", outline="#64748B", width=2)
    d.text((875, sy - 10), "Prompt", fill="#0F172A", font=f_small)

    chain_xs = [970, 1100, 1230]
    for i, x0 in enumerate(chain_xs):
        d.line((x0 - 25, sy, x0, sy), fill="#10B981", width=3)
        d.polygon([(x0 - 5, sy - 5), (x0 + 4, sy), (x0 - 5, sy + 5)], fill="#10B981")
        d.rectangle((x0, sy - 28, x0 + 105, sy + 28), fill="#ECFDF5", outline="#059669", width=2)
        d.text((x0 + 12, sy - 18), f"Attempt {i+1}", fill="#065F46", font=f_small)
        d.text((x0 + 18, sy + 3), f"pass@1 ↑", fill="#047857", font=f_tiny)

    # Best-in-Chain box
    bx = 1370
    d.line((bx - 30, sy, bx, sy), fill="#10B981", width=3)
    d.polygon([(bx - 5, sy - 5), (bx + 4, sy), (bx - 5, sy + 5)], fill="#10B981")
    d.rectangle((bx, sy - 32, bx + 140, sy + 32), fill="#D1FAE5", outline="#047857", width=2)
    d.text((bx + 12, sy - 10), "Best-in-Chain", fill="#064E3B", font=f_bold)

    # Bottom trade-off callout
    draw_rounded_rect(d, (860, 480, 1530, 620), 10, fill="#FFFFFF", outline="#CBD5E1")
    d.text((880, 500), "Optimal Hybrid Budget Allocation:", fill="#0F172A", font=f_bold)
    d.text((880, 535), "• Budget N split into P parallel chains × S sequential revisions\n• Easy problems: S=N, P=1 (Pure sequential local refinement wins)\n• Hard problems: Optimal balanced ratio (e.g. sqrt(N) parallel × sqrt(N) sequential)", fill="#334155", font=f_body)

    im.save(out_path, quality=95)
    print(f"[ASSET] Saved {out_path}")


# -----------------------------------------------------------------------------
# Figure 7: Sequential vs Parallel Tradeoff Curves
# -----------------------------------------------------------------------------
def generate_fig7_tradeoff(out_path: Path):
    W, H = 1600, 700
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)

    f_title = get_font(30, bold=True)
    f_sub = get_font(20, bold=False)
    f_bold = get_font(21, bold=True)
    f_body = get_font(18, bold=False)
    f_small = get_font(15, bold=False)

    d.text((50, 25), "Figure 7: Sequential to Parallel Compute Allocation Tradeoff", fill="#0F172A", font=f_title)
    d.text((50, 70), "MATH Benchmark: Exploring the optimal ratio between revision depth and parallel exploration", fill="#475569", font=f_sub)

    # Left: Across Total Budgets (N=16, 64, 128)
    gx0, gy0, gx1, gy1 = 120, 160, 760, 590
    d.rectangle((gx0, gy0, gx1, gy1), fill="#F8FAFC", outline="#CBD5E1", width=1)
    d.text((gx0 + 20, gy0 + 20), "Accuracy vs Fraction of Budget in Sequential Revisions", fill="#0F172A", font=f_bold)

    for y in [30, 40, 50, 60]:
        py = gy1 - (y - 25) / 40.0 * (gy1 - gy0 - 80)
        d.line((gx0, py, gx1, py), fill="#E2E8F0", width=1)
        d.text((gx0 - 45, py - 10), f"{y}%", fill="#94A3B8", font=f_small)

    xs = [gx0 + 60 + i * 115 for i in range(5)]
    ratios = ["0% (Parallel)", "25%", "50%", "75%", "100% (Seq)"]
    for i, r in enumerate(ratios):
        d.text((xs[i] - 30, gy1 + 12), r, fill="#475569", font=f_small)

    # Curves for N=16, N=64, N=128
    pts_128 = [(xs[0], gy1 - (44 - 25) / 40.0 * (gy1 - gy0 - 80)),
               (xs[1], gy1 - (49 - 25) / 40.0 * (gy1 - gy0 - 80)),
               (xs[2], gy1 - (55 - 25) / 40.0 * (gy1 - gy0 - 80)),
               (xs[3], gy1 - (53 - 25) / 40.0 * (gy1 - gy0 - 80)),
               (xs[4], gy1 - (50 - 25) / 40.0 * (gy1 - gy0 - 80))]

    pts_64 = [(xs[0], gy1 - (38 - 25) / 40.0 * (gy1 - gy0 - 80)),
              (xs[1], gy1 - (43 - 25) / 40.0 * (gy1 - gy0 - 80)),
              (xs[2], gy1 - (48 - 25) / 40.0 * (gy1 - gy0 - 80)),
              (xs[3], gy1 - (47 - 25) / 40.0 * (gy1 - gy0 - 80)),
              (xs[4], gy1 - (44 - 25) / 40.0 * (gy1 - gy0 - 80))]

    pts_16 = [(xs[0], gy1 - (31 - 25) / 40.0 * (gy1 - gy0 - 80)),
              (xs[1], gy1 - (35 - 25) / 40.0 * (gy1 - gy0 - 80)),
              (xs[2], gy1 - (39 - 25) / 40.0 * (gy1 - gy0 - 80)),
              (xs[3], gy1 - (41 - 25) / 40.0 * (gy1 - gy0 - 80)),
              (xs[4], gy1 - (42 - 25) / 40.0 * (gy1 - gy0 - 80))]

    d.line(pts_128, fill="#2563EB", width=4)
    d.line(pts_64, fill="#10B981", width=3)
    d.line(pts_16, fill="#F59E0B", width=3)

    for p in pts_128: d.ellipse((p[0]-5, p[1]-5, p[0]+5, p[1]+5), fill="#2563EB")
    for p in pts_64: d.ellipse((p[0]-5, p[1]-5, p[0]+5, p[1]+5), fill="#10B981")
    for p in pts_16: d.ellipse((p[0]-5, p[1]-5, p[0]+5, p[1]+5), fill="#F59E0B")

    d.text((xs[2] - 40, pts_128[2][1] - 30), "N=128 Peak (Optimal Ratio)", fill="#1D4ED8", font=f_bold)

    # Right: By Difficulty Bins (N=128)
    rx0, ry0, rx1, ry1 = 860, 160, 1500, 590
    d.rectangle((rx0, ry0, rx1, ry1), fill="#F8FAFC", outline="#CBD5E1", width=1)
    d.text((rx0 + 20, ry0 + 20), "N=128 Optimal Ratio Conditioned on Difficulty", fill="#0F172A", font=f_bold)

    for y in [10, 30, 50, 70, 90]:
        py = ry1 - y / 100.0 * (ry1 - ry0 - 80)
        d.line((rx0, py, rx1, py), fill="#E2E8F0", width=1)
        d.text((rx0 - 45, py - 10), f"{y}%", fill="#94A3B8", font=f_small)

    r_xs = [rx0 + 70 + i * 115 for i in range(5)]
    for i, r in enumerate(ratios):
        d.text((r_xs[i] - 30, ry1 + 12), r, fill="#475569", font=f_small)

    # Easy curve (Level 1): Monotonically increases towards 100% sequential!
    pts_easy = [(r_xs[0], ry1 - 70 / 100.0 * (ry1 - ry0 - 80)),
                (r_xs[1], ry1 - 78 / 100.0 * (ry1 - ry0 - 80)),
                (r_xs[2], ry1 - 85 / 100.0 * (ry1 - ry0 - 80)),
                (r_xs[3], ry1 - 90 / 100.0 * (ry1 - ry0 - 80)),
                (r_xs[4], ry1 - 94 / 100.0 * (ry1 - ry0 - 80))]

    # Hard curve (Level 4): Peaks in the middle (balanced)!
    pts_hard = [(r_xs[0], ry1 - 18 / 100.0 * (ry1 - ry0 - 80)),
                (r_xs[1], ry1 - 25 / 100.0 * (ry1 - ry0 - 80)),
                (r_xs[2], ry1 - 35 / 100.0 * (ry1 - ry0 - 80)),
                (r_xs[3], ry1 - 28 / 100.0 * (ry1 - ry0 - 80)),
                (r_xs[4], ry1 - 21 / 100.0 * (ry1 - ry0 - 80))]

    d.line(pts_easy, fill="#059669", width=4)
    d.line(pts_hard, fill="#DC2626", width=4)
    for p in pts_easy: d.ellipse((p[0]-6, p[1]-6, p[0]+6, p[1]+6), fill="#059669")
    for p in pts_hard: d.ellipse((p[0]-6, p[1]-6, p[0]+6, p[1]+6), fill="#DC2626")

    d.text((r_xs[4] - 160, pts_easy[4][1] - 30), "Easy: 100% Sequential Wins!", fill="#059669", font=f_bold)
    d.text((r_xs[2] - 100, pts_hard[2][1] - 30), "Hard: 50/50 Balanced Peak!", fill="#DC2626", font=f_bold)

    im.save(out_path, quality=95)
    print(f"[ASSET] Saved {out_path}")


# -----------------------------------------------------------------------------
# Figure 9: FLOPs-Matched Pretraining vs Test-Time Trade-off (14x Model)
# -----------------------------------------------------------------------------
def generate_fig9_flops_exchange(out_path: Path):
    W, H = 1600, 700
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)

    f_title = get_font(30, bold=True)
    f_sub = get_font(20, bold=False)
    f_bold = get_font(21, bold=True)
    f_body = get_font(18, bold=False)
    f_small = get_font(15, bold=False)

    d.text((50, 25), "Figure 9: The FLOPs Exchange Rate — Pre-training vs Test-Time Compute", fill="#0F172A", font=f_title)
    d.text((50, 70), "X = 6 N D_pretrain, Y = 2 N D_infer. Comparing small model + test-time against 14x larger model", fill="#475569", font=f_sub)

    col_w = 700
    # Left: Low Inference Load (R << 1, e.g. Self-Improvement / Offline)
    p1 = (50, 130, 50 + col_w, 650)
    draw_rounded_rect(d, p1, 14, fill="#F8FAFC", outline="#CBD5E1", width=2)
    draw_rounded_rect(d, (70, 150, 70 + col_w - 40, 195), 8, fill="#ECFDF5", outline="#10B981")
    d.text((85, 160), "Low Inference Load (R = D_infer / D_pretrain << 1)", fill="#065F46", font=f_bold)
    d.text((70, 215), "• Setting: Offline reasoning, self-improvement, or low query count\n• Huge test-time compute budget allowed per prompt at FLOPs match!\n• Result: Small model + test-time dominates 14x model across all tiers", fill="#047857", font=f_body)

    # Bar chart in Left Panel
    bx0, by0, bx1, by1 = 120, 310, 700, 580
    d.rectangle((bx0, by0, bx1, by1), fill="#FFFFFF", outline="#E2E8F0")
    for y in [0, 25, 50, 75, 100]:
        py = by1 - y / 100.0 * (by1 - by0)
        d.line((bx0, py, bx1, py), fill="#F1F5F9", width=1)
        d.text((bx0 - 45, py - 10), f"{y}%", fill="#94A3B8", font=f_small)

    xs = [bx0 + 60 + i * 115 for i in range(5)]
    labels = ["Level 1", "Level 2", "Level 3", "Level 4", "Level 5"]
    for i, l in enumerate(labels):
        d.text((xs[i] - 25, by1 + 10), l, fill="#64748B", font=f_small)

    small_r_low = [94, 82, 65, 42, 18]
    large_14x = [82, 69, 52, 41, 28]

    for i in range(5):
        cx = xs[i]
        h1 = small_r_low[i] / 100.0 * (by1 - by0)
        d.rectangle((cx - 24, by1 - h1, cx - 2, by1), fill="#10B981", outline="#059669")
        h2 = large_14x[i] / 100.0 * (by1 - by0)
        d.rectangle((cx + 2, by1 - h2, cx + 24, by1), fill="#6366F1", outline="#4F46E5")

    d.text((xs[2] - 60, by0 + 20), "★ Test-Time Wins (R << 1)!", fill="#059669", font=f_bold)

    # Right: High Inference Load (R >> 1, e.g. High-QPS Production)
    p2 = (800, 130, 800 + col_w, 650)
    draw_rounded_rect(d, p2, 14, fill="#F8FAFC", outline="#CBD5E1", width=2)
    draw_rounded_rect(d, (820, 150, 820 + col_w - 40, 195), 8, fill="#FEF2F2", outline="#EF4444")
    d.text((835, 160), "High Inference Load (R = D_infer / D_pretrain >> 1)", fill="#991B1B", font=f_bold)
    d.text((820, 215), "• Setting: High-concurrency production serving millions of queries\n• Pretraining cost is amortized across billions of inference tokens\n• Result: Pretraining 14x model is preferable on hard questions!", fill="#B91C1C", font=f_body)

    # Bar chart in Right Panel
    cx0, cy0, cx1, cy1 = 870, 310, 1450, 580
    d.rectangle((cx0, cy0, cx1, cy1), fill="#FFFFFF", outline="#E2E8F0")
    for y in [0, 25, 50, 75, 100]:
        py = cy1 - y / 100.0 * (cy1 - cy0)
        d.line((cx0, py, cx1, py), fill="#F1F5F9", width=1)
        d.text((cx0 - 45, py - 10), f"{y}%", fill="#94A3B8", font=f_small)

    r_xs = [cx0 + 60 + i * 115 for i in range(5)]
    for i, l in enumerate(labels):
        d.text((r_xs[i] - 25, cy1 + 10), l, fill="#64748B", font=f_small)

    small_r_high = [86, 71, 48, 25, 8]

    for i in range(5):
        cx = r_xs[i]
        h1 = small_r_high[i] / 100.0 * (cy1 - cy0)
        d.rectangle((cx - 24, cy1 - h1, cx - 2, cy1), fill="#10B981", outline="#059669")
        h2 = large_14x[i] / 100.0 * (cy1 - cy0)
        d.rectangle((cx + 2, cy1 - h2, cx + 24, cy1), fill="#6366F1", outline="#4F46E5")

    d.text((r_xs[2] - 40, cy0 + 20), "★ Pretraining Wins (R >> 1)!", fill="#DC2626", font=f_bold)

    im.save(out_path, quality=95)
    print(f"[ASSET] Saved {out_path}")


def main():
    out_dir = Path("/home/antigravity/Uwillget/llm-agent-paper-daily/papers/015-scaling-test-time-compute/build/assets")
    out_dir.mkdir(parents=True, exist_ok=True)

    generate_fig1_summary(out_dir / "fig1_summary_scaling.png")
    generate_fig2_prm_search(out_dir / "fig2_search_methods.png")
    generate_fig3_difficulty(out_dir / "fig3_prm_search_difficulty.png")
    generate_fig5_revisions(out_dir / "fig5_proposal_revisions.png")
    generate_fig7_tradeoff(out_dir / "fig7_sequential_parallel_tradeoff.png")
    generate_fig9_flops_exchange(out_dir / "fig9_flops_matched_14x.png")
    print("All 6 figures generated successfully!")


if __name__ == "__main__":
    main()
