#!/usr/bin/env python3
"""
Generate high-resolution (300 DPI) publication-quality figures for
'SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering'
(Yang et al., NeurIPS 2024 / arXiv:2405.15793).
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/antigravity/Uwillget/llm-agent-paper-daily")
ISSUE_DIR = ROOT / "papers/017-swe-agent-computer-interfaces"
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
# Figure 1: Paradigm Shift: HCI vs ACI
# -----------------------------------------------------------------------------
def generate_fig1_hci_vs_aci(out_path: Path):
    W, H = 1800, 750
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)

    f_title = get_font(30, bold=True)
    f_sub = get_font(20, bold=False)
    f_bold = get_font(21, bold=True)
    f_small = get_font(17, bold=False)
    f_code = get_font(15, bold=False)

    d.text((60, 28), "Figure 1: Paradigm Shift: Human-Computer Interaction (HCI) vs. Agent-Computer Interface (ACI)", fill="#0F172A", font=f_title)
    d.text((60, 70), "Yang et al. (NeurIPS 2024): Language models represent a fundamentally new user class with unique affordances and limitations", fill="#475569", font=f_sub)

    # Left Panel: Human-Computer Interaction (HCI)
    p1_box = (60, 120, 880, 690)
    draw_rounded_rect(d, p1_box, 16, fill="#F8FAFC", outline="#CBD5E1", width=2)
    d.text((90, 145), "(a) Human-Computer Interaction (IDE / Traditional Shell)", fill="#1E293B", font=f_bold)
    d.text((90, 180), "Designed for human visual cognitive bandwidth and exploratory intuition", fill="#64748B", font=f_small)

    # Human characteristics box
    draw_rounded_rect(d, (90, 225, 460, 480), 12, fill="#EFF6FF", outline="#93C5FD", width=2)
    d.text((275, 255), "Human Developer", fill="#1D4ED8", font=f_bold, anchor="mm")
    human_traits = [
        "• High visual parallel scanning",
        "• Glances over 1,000+ line outputs",
        "• Easily ignores non-relevant text",
        "• Struggles remembering token syntax",
        "• Relies heavily on GUI & live linters"
    ]
    hy = 295
    for t in human_traits:
        d.text((110, hy), t, fill="#1E3A8A", font=f_small)
        hy += 34

    # Human interface box
    draw_rounded_rect(d, (500, 225, 850, 480), 12, fill="#F1F5F9", outline="#94A3B8", width=2)
    d.text((675, 255), "Traditional Interfaces", fill="#334155", font=f_bold, anchor="mm")
    hci_tools = [
        "• Raw Bash Shell (find, grep, cat)",
        "• Full IDEs (VSCode, JetBrains)",
        "• Unbounded stdout/stderr scrollback",
        "• Complex flags (-exec, -name, -E)",
        "• Silent file modification (sed, echo)"
    ]
    ty = 295
    for t in hci_tools:
        d.text((520, ty), t, fill="#475569", font=f_small)
        ty += 34

    # Result / Failure Mode for LLM on HCI
    draw_rounded_rect(d, (90, 510, 850, 660), 12, fill="#FEF2F2", outline="#FCA5A5", width=2)
    d.text((110, 530), "Failure Mode when LLM Uses Human Interfaces:", fill="#991B1B", font=f_bold)
    d.text((110, 565), "1. Catastrophic Context Overflow: A single 'cat file.py' dumps 3,000 tokens into prompt.", fill="#7F1D1D", font=f_small)
    d.text((110, 600), "2. Attention Distraction: Irrelevant logs & compiler dumps drown out critical bug clues.", fill="#7F1D1D", font=f_small)
    d.text((110, 632), "3. Silent Syntax Propagation: Typo in 'sed' breaks code without instant compiler feedback.", fill="#7F1D1D", font=f_small)

    # Right Panel: Agent-Computer Interface (ACI)
    p2_box = (920, 120, 1740, 690)
    draw_rounded_rect(d, p2_box, 16, fill="#F0FDF4", outline="#86EFAC", width=2)
    d.text((950, 145), "(b) Agent-Computer Interface (SWE-agent Custom ACI)", fill="#065F46", font=f_bold)
    d.text((950, 180), "Co-designed around LLM token limits, sequential parsing, and error recovery", fill="#047857", font=f_small)

    # LM Agent characteristics box
    draw_rounded_rect(d, (950, 225, 1320, 480), 12, fill="#ECFDF5", outline="#6EE7B7", width=2)
    d.text((1135, 255), "LM Agent (End-User)", fill="#065F46", font=f_bold, anchor="mm")
    agent_traits = [
        "• Strict context window budget",
        "• High quadratic attention compute",
        "• Vulnerable to verbose distraction",
        "• Precise at structured commands",
        "• Needs prompt feedback on errors"
    ]
    ay = 295
    for t in agent_traits:
        d.text((970, ay), t, fill="#064E3B", font=f_small)
        ay += 34

    # ACI Design Features box
    draw_rounded_rect(d, (1360, 225, 1710, 480), 12, fill="#FEFCE8", outline="#FDE047", width=2)
    d.text((1535, 255), "SWE-agent Custom ACI", fill="#854D0E", font=f_bold, anchor="mm")
    aci_feats = [
        "• Windowed File Viewer (100 lines)",
        "• Structured Code Search (Snippet)",
        "• Atomic Edit with Line Numbers",
        "• Automated Pre-Commit Linter",
        "• History Pruning & State Tracking"
    ]
    fy = 295
    for t in aci_feats:
        d.text((1380, fy), t, fill="#713F12", font=f_small)
        fy += 34

    # Result / Success with ACI
    draw_rounded_rect(d, (950, 510, 1710, 660), 12, fill="#F0FDF4", outline="#86EFAC", width=2)
    d.text((970, 530), "Emergent Benefits of Co-Designed ACI:", fill="#166534", font=f_bold)
    d.text((970, 565), "1. Guaranteed Token Economy: Every view is strictly bounded to 100 lines (~600 tokens).", fill="#14532D", font=f_small)
    d.text((970, 600), "2. Zero-Syntax Corruption: Edits with syntax errors are REJECTED before persisting to disk.", fill="#14532D", font=f_small)
    d.text((970, 632), "3. High-Order Velocity: Complex grep+sort+slice merged into single 'search_file' turn.", fill="#14532D", font=f_small)

    im.save(out_path, quality=95)
    print(f"Generated Figure 1: {out_path}")

# -----------------------------------------------------------------------------
# Figure 2: SWE-agent Architecture & Execution Loop
# -----------------------------------------------------------------------------
def generate_fig2_architecture(out_path: Path):
    W, H = 1800, 750
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)

    f_title = get_font(30, bold=True)
    f_sub = get_font(20, bold=False)
    f_bold = get_font(21, bold=True)
    f_small = get_font(17, bold=False)
    f_code = get_font(15, bold=False)

    d.text((60, 28), "Figure 2: The SWE-agent Closed-Loop Architecture & ACI Command Dispatcher", fill="#0F172A", font=f_title)
    d.text((60, 70), "Interactive Thought-Action-Observation cycle mediated by environment sandboxing, guardrails, and history compression", fill="#475569", font=f_sub)

    # Outer border
    draw_rounded_rect(d, (60, 120, 1740, 690), 16, fill="#F8FAFC", outline="#CBD5E1", width=2)

    # Step 1: LM Agent Policy (Left)
    b_agent = (100, 170, 480, 640)
    draw_rounded_rect(d, b_agent, 14, fill="#EFF6FF", outline="#3B82F6", width=2)
    d.text((290, 205), "LM Agent Policy (π)", fill="#1D4ED8", font=f_bold, anchor="mm")
    d.text((290, 240), "GPT-4 / Claude / CodeLlama", fill="#3B82F6", font=f_small, anchor="mm")
    draw_rounded_rect(d, (130, 280, 450, 440), 10, fill="#FFFFFF", outline="#BFDBFE", width=1)
    d.text((150, 300), "Prompt State h_t:", fill="#1E3A8A", font=get_font(16, bold=True))
    d.text((150, 335), "• Task Description (GitHub Issue)", fill="#475569", font=f_code)
    d.text((150, 365), "• ACI System Instructions", fill="#475569", font=f_code)
    d.text((150, 395), "• Compressed History [(a_i, o_i)]", fill="#475569", font=f_code)

    draw_rounded_rect(d, (130, 460, 450, 610), 10, fill="#FEFCE8", outline="#FDE047", width=1)
    d.text((150, 480), "Agent Generation:", fill="#854D0E", font=get_font(16, bold=True))
    d.text((150, 515), "THOUGHT: Analyze bug traceback", fill="#713F12", font=f_code)
    d.text((150, 545), "and locate parser function.", fill="#713F12", font=f_code)
    d.text((150, 575), "ACTION: search_file parse_ast", fill="#B45309", font=get_font(15, bold=True))

    # Arrow Agent -> ACI
    d.line([(480, 400), (580, 400)], fill="#3B82F6", width=4)
    d.polygon([(580, 400), (565, 392), (565, 408)], fill="#3B82F6")
    d.text((530, 375), "Action a_t", fill="#1D4ED8", font=f_small, anchor="mm")

    # Step 2: Agent-Computer Interface (Middle Core)
    b_aci = (580, 170, 1220, 640)
    draw_rounded_rect(d, b_aci, 14, fill="#F0FDF4", outline="#10B981", width=2)
    d.text((900, 205), "SWE-agent ACI (Abstraction & Guardrail Layer)", fill="#065F46", font=f_bold, anchor="mm")
    d.text((900, 240), "Translates high-level actions, validates syntax, and filters system feedback", fill="#047857", font=f_small, anchor="mm")

    # Sub-modules in ACI
    # 1. Action Parser
    draw_rounded_rect(d, (610, 280, 880, 430), 10, fill="#FFFFFF", outline="#A7F3D0", width=1)
    d.text((745, 305), "1. Command Parser", fill="#065F46", font=get_font(17, bold=True), anchor="mm")
    d.text((630, 335), "• Validates format syntax", fill="#475569", font=f_code)
    d.text((630, 365), "• Strips invalid multiline args", fill="#475569", font=f_code)
    d.text((630, 395), "• Maps to bash helper script", fill="#475569", font=f_code)

    # 2. Guardrails & Linter
    draw_rounded_rect(d, (920, 280, 1190, 430), 10, fill="#FEF2F2", outline="#FCA5A5", width=1)
    d.text((1055, 305), "2. Linter Guardrail", fill="#991B1B", font=get_font(17, bold=True), anchor="mm")
    d.text((940, 335), "• Runs flake8 / pylint in sandbox", fill="#7F1D1D", font=f_code)
    d.text((940, 365), "• Rejects syntax-breaking edit", fill="#7F1D1D", font=f_code)
    d.text((940, 395), "• Immediate error rollback", fill="#991B1B", font=get_font(15, bold=True))

    # 3. Code Navigator & Pager
    draw_rounded_rect(d, (610, 460, 880, 610), 10, fill="#FFFFFF", outline="#A7F3D0", width=1)
    d.text((745, 485), "3. Windowed Pager", fill="#065F46", font=get_font(17, bold=True), anchor="mm")
    d.text((630, 515), "• 100-line sliding view window", fill="#475569", font=f_code)
    d.text((630, 545), "• Prepends line numbers (L:)", fill="#475569", font=f_code)
    d.text((630, 575), "• goto, scroll_up, scroll_down", fill="#475569", font=f_code)

    # 4. Context & History Manager
    draw_rounded_rect(d, (920, 460, 1190, 610), 10, fill="#FFFFFF", outline="#A7F3D0", width=1)
    d.text((1055, 485), "4. History Pruner", fill="#065F46", font=get_font(17, bold=True), anchor="mm")
    d.text((940, 515), "• Suppresses stale command logs", fill="#475569", font=f_code)
    d.text((940, 545), "• Keeps first error message only", fill="#475569", font=f_code)
    d.text((940, 575), "• Prevents quadratic explosion", fill="#475569", font=f_code)

    # Arrow ACI -> Sandbox
    d.line([(1220, 400), (1320, 400)], fill="#10B981", width=4)
    d.polygon([(1320, 400), (1305, 392), (1305, 408)], fill="#10B981")
    d.text((1270, 375), "Safe Exec", fill="#047857", font=f_small, anchor="mm")

    # Step 3: Software Environment (Right)
    b_env = (1320, 170, 1700, 640)
    draw_rounded_rect(d, b_env, 14, fill="#F8FAFC", outline="#64748B", width=2)
    d.text((1510, 205), "Docker Sandbox / Codebase", fill="#1E293B", font=f_bold, anchor="mm")
    d.text((1510, 240), "Real GitHub Repository (SWE-bench)", fill="#64748B", font=f_small, anchor="mm")

    draw_rounded_rect(d, (1350, 280, 1670, 430), 10, fill="#FFFFFF", outline="#CBD5E1", width=1)
    d.text((1370, 305), "Target Repositories:", fill="#334155", font=get_font(16, bold=True))
    d.text((1370, 335), "• Django, SymPy, scikit-learn", fill="#475569", font=f_code)
    d.text((1370, 365), "• Sphinx, pytest, astropy, matplotlib", fill="#475569", font=f_code)
    d.text((1370, 395), "• 100K+ lines of real code", fill="#475569", font=f_code)

    draw_rounded_rect(d, (1350, 460, 1670, 610), 10, fill="#FFFFFF", outline="#CBD5E1", width=1)
    d.text((1370, 485), "Execution Subsystem:", fill="#334155", font=get_font(16, bold=True))
    d.text((1370, 515), "• Python Runtime & Virtualenv", fill="#475569", font=f_code)
    d.text((1370, 545), "• Pytest / Unit Test Runner", fill="#475569", font=f_code)
    d.text((1370, 575), "• Git patch export on exit", fill="#475569", font=f_code)

    # Feedback loop arrow (bottom back to Agent)
    d.line([(1510, 640), (1510, 665), (290, 665), (290, 640)], fill="#F59E0B", width=3)
    d.polygon([(290, 640), (282, 655), (298, 655)], fill="#F59E0B")
    d.text((900, 650), "Filtered & Concise Observation o_t (~600 tokens max) -> Feeds back to Agent", fill="#B45309", font=f_small, anchor="mm")

    im.save(out_path, quality=95)
    print(f"Generated Figure 2: {out_path}")

# -----------------------------------------------------------------------------
# Figure 3: Specialized ACI Tooling: Search, View, Edit
# -----------------------------------------------------------------------------
def generate_fig3_tooling(out_path: Path):
    W, H = 1800, 750
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)

    f_title = get_font(30, bold=True)
    f_sub = get_font(20, bold=False)
    f_bold = get_font(21, bold=True)
    f_small = get_font(17, bold=False)
    f_code = get_font(15, bold=False)
    f_tiny = get_font(13, bold=False)

    d.text((60, 28), "Figure 3: The Three Specialized Toolsets of SWE-agent ACI", fill="#0F172A", font=f_title)
    d.text((60, 70), "Eliminating human terminal impedance: structured search, windowed navigation, and linter-guarded atomic editing", fill="#475569", font=f_sub)

    # 3 Column Cards
    col_w = 530
    col_h = 570
    gap = 45
    card_y = 120

    # Column 1: Search & Navigation
    c1_x = 60
    draw_rounded_rect(d, (c1_x, card_y, c1_x + col_w, card_y + col_h), 14, fill="#EFF6FF", outline="#3B82F6", width=2)
    d.text((c1_x + col_w // 2, card_y + 35), "1. Structured Search Interface", fill="#1D4ED8", font=f_bold, anchor="mm")
    d.text((c1_x + col_w // 2, card_y + 65), "Replaces raw grep & find with snippet bounds", fill="#3B82F6", font=f_small, anchor="mm")
    draw_rounded_rect(d, (c1_x + 20, card_y + 90, c1_x + col_w - 20, card_y + col_h - 20), 10, fill="#FFFFFF", outline="#BFDBFE", width=1)
    
    c1_content = [
        ("search_dir <query> [dir]", "Searches query across directory files;"),
        ("", "returns matching file paths and hit counts."),
        ("search_file <query> [file]", "Searches within currently open file;"),
        ("", "returns line number + snippet window."),
        ("find_file <pattern>", "Locates filenames matching glob pattern;"),
        ("", "avoids recursive dumps by max-depth cap."),
        ("", ""),
        ("Why it beats raw Bash grep:", ""),
        ("• Raw grep often outputs 20,000 matches,", ""),
        ("  instantly exhausting context window.", ""),
        ("• ACI caps output to top relevant results", ""),
        ("  with surrounding line numbers.", "")
    ]
    cy = card_y + 110
    for cmd, desc in c1_content:
        if cmd.startswith("search") or cmd.startswith("find"):
            d.text((c1_x + 35, cy), cmd, fill="#1D4ED8", font=get_font(15, bold=True))
            cy += 22
        elif cmd.startswith("Why"):
            d.text((c1_x + 35, cy), cmd, fill="#B91C1C", font=get_font(16, bold=True))
            cy += 24
        else:
            text = desc if desc else cmd
            d.text((c1_x + 35, cy), text, fill="#475569", font=f_tiny)
            cy += 24

    # Column 2: Windowed File Viewer
    c2_x = c1_x + col_w + gap
    draw_rounded_rect(d, (c2_x, card_y, c2_x + col_w, card_y + col_h), 14, fill="#F0FDF4", outline="#10B981", width=2)
    d.text((c2_x + col_w // 2, card_y + 35), "2. Windowed File Viewer", fill="#065F46", font=f_bold, anchor="mm")
    d.text((c2_x + col_w // 2, card_y + 65), "Bounded 100-line observation paging", fill="#047857", font=f_small, anchor="mm")
    draw_rounded_rect(d, (c2_x + 20, card_y + 90, c2_x + col_w - 20, card_y + col_h - 20), 10, fill="#FFFFFF", outline="#A7F3D0", width=1)

    c2_content = [
        ("open <path> [line_num]", "Opens file centered at line_num;"),
        ("", "displays exactly 100 lines (WINDOW=100)."),
        ("goto <line_num>", "Jumps file cursor to specified line;"),
        ("", "centers 100 lines around target."),
        ("scroll_down / scroll_up", "Scrolls window up or down by 100 lines;"),
        ("", "maintains continuous reading state."),
        ("", ""),
        ("Why 100 lines is optimal (Ablation):", ""),
        ("• 30 lines (14.3%): too narrow, loses context,", ""),
        ("  forces excessive multi-turn scrolling.", ""),
        ("• Full file (12.7%): floods context with", ""),
        ("  irrelevant code, causes hallucinations.", ""),
        ("• 100 lines (18.0%): Goldilocks sweet spot!", "")
    ]
    cy = card_y + 110
    for cmd, desc in c2_content:
        if cmd.startswith("open") or cmd.startswith("goto") or cmd.startswith("scroll"):
            d.text((c2_x + 35, cy), cmd, fill="#065F46", font=get_font(15, bold=True))
            cy += 22
        elif cmd.startswith("Why"):
            d.text((c2_x + 35, cy), cmd, fill="#B91C1C", font=get_font(16, bold=True))
            cy += 24
        else:
            text = desc if desc else cmd
            d.text((c2_x + 35, cy), text, fill="#475569", font=f_tiny)
            cy += 24

    # Column 3: Guardrailed File Editor
    c3_x = c2_x + col_w + gap
    draw_rounded_rect(d, (c3_x, card_y, c3_x + col_w, card_y + col_h), 14, fill="#FEF2F2", outline="#EF4444", width=2)
    d.text((c3_x + col_w // 2, card_y + 35), "3. Guardrailed File Editor", fill="#991B1B", font=f_bold, anchor="mm")
    d.text((c3_x + col_w // 2, card_y + 65), "Atomic line replacement + syntax rollback", fill="#DC2626", font=f_small, anchor="mm")
    draw_rounded_rect(d, (c3_x + 20, card_y + 90, c3_x + col_w - 20, card_y + col_h - 20), 10, fill="#FFFFFF", outline="#FCA5A5", width=1)

    c3_content = [
        ("edit <start_line>:<end_line>", "Replaces lines [start, end] with new code,"),
        ("... new code snippet ...", "terminated by 'end_of_edit' sentinel."),
        ("end_of_edit", ""),
        ("", ""),
        ("Pre-Commit Syntax Guardrail:", ""),
        ("• Runs AST parser & linter on edit result.", ""),
        ("• If IndentationError or SyntaxError found:", ""),
        ("  -> REJECTS change immediately;", ""),
        ("  -> Preserves original file content;", ""),
        ("  -> Returns line-specific error traceback.", ""),
        ("• Eliminates fatal cascading syntax bugs", ""),
        ("  (Ablation: without linter drops from 18% to 15%).", "")
    ]
    cy = card_y + 110
    for cmd, desc in c3_content:
        if cmd.startswith("edit") or cmd.startswith("end_of") or cmd.startswith("..."):
            d.text((c3_x + 35, cy), cmd, fill="#991B1B", font=get_font(15, bold=True))
            cy += 22
        elif cmd.startswith("Pre-Commit"):
            d.text((c3_x + 35, cy), cmd, fill="#1E3A8A", font=get_font(16, bold=True))
            cy += 24
        else:
            text = desc if desc else cmd
            d.text((c3_x + 35, cy), text, fill="#475569", font=f_tiny)
            cy += 24

    im.save(out_path, quality=95)
    print(f"Generated Figure 3: {out_path}")

# -----------------------------------------------------------------------------
# Figure 4: SWE-bench Main Results Comparison
# -----------------------------------------------------------------------------
def generate_fig4_benchmark_results(out_path: Path):
    W, H = 1800, 750
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)

    f_title = get_font(30, bold=True)
    f_sub = get_font(20, bold=False)
    f_bold = get_font(21, bold=True)
    f_small = get_font(17, bold=False)
    f_data = get_font(18, bold=True)
    f_label = get_font(15, bold=False)

    d.text((60, 28), "Figure 4: SWE-bench Benchmark Evaluation Across 2,294 Real-World GitHub Issues", fill="#0F172A", font=f_title)
    d.text((60, 70), "Yang et al. (NeurIPS 2024): SWE-agent solves 12.47% on SWE-bench Full and 18.00% on SWE-bench Lite", fill="#475569", font=f_sub)

    # Left: SWE-bench Full Bar Chart
    draw_rounded_rect(d, (60, 120, 880, 690), 16, fill="#F8FAFC", outline="#CBD5E1", width=2)
    d.text((470, 155), "SWE-bench Full (2,294 Issues) - % Resolved", fill="#1E293B", font=f_bold, anchor="mm")

    # Bar chart coordinates
    bx0, by0 = 120, 620
    bw = 140
    gap = 50
    max_pct = 15.0
    chart_h = 380

    # Gridlines
    for pct in [0, 3, 6, 9, 12, 15]:
        gy = by0 - int(pct / max_pct * chart_h)
        d.line([(bx0, gy), (bx0 + 680, gy)], fill="#E2E8F0", width=1)
        d.text((bx0 - 15, gy), f"{pct}%", fill="#64748B", font=f_label, anchor="rm")

    bars_full = [
        ("Claude 2\n(Retrieval)", 1.96, "#94A3B8"),
        ("GPT-4\n(Retrieval)", 1.74, "#94A3B8"),
        ("Claude 3 Opus\n(Retrieval)", 3.79, "#64748B"),
        ("SWE-agent\n(GPT-4 1106)", 12.47, "#3B82F6"),
    ]

    cx = bx0 + 60
    for name, val, color in bars_full:
        bh = int(val / max_pct * chart_h)
        draw_rounded_rect(d, (cx, by0 - bh, cx + bw, by0), 8, fill=color)
        d.text((cx + bw // 2, by0 - bh - 20), f"{val:.2f}%", fill="#0F172A", font=f_data, anchor="mm")
        
        # Multiline label
        lines = name.split("\n")
        ly = by0 + 20
        for l in lines:
            d.text((cx + bw // 2, ly), l, fill="#334155", font=f_label, anchor="mm")
            ly += 20
        cx += bw + gap

    # Right: SWE-bench Lite & HumanEvalFix Table Card
    draw_rounded_rect(d, (920, 120, 1740, 690), 16, fill="#F8FAFC", outline="#CBD5E1", width=2)
    d.text((1330, 155), "Comprehensive Benchmark Comparison & Pass Rates", fill="#1E293B", font=f_bold, anchor="mm")

    # Table Header
    tx0, ty0 = 950, 190
    tw = 750
    th_h = 38
    draw_rounded_rect(d, (tx0, ty0, tx0 + tw, ty0 + th_h), 8, fill="#1E293B")
    d.text((tx0 + 160, ty0 + 19), "Method / System", fill="#FFFFFF", font=get_font(16, bold=True), anchor="mm")
    d.text((tx0 + 360, ty0 + 19), "Base Model", fill="#FFFFFF", font=get_font(16, bold=True), anchor="mm")
    d.text((tx0 + 510, ty0 + 19), "SWE-bench Lite", fill="#FFFFFF", font=get_font(16, bold=True), anchor="mm")
    d.text((tx0 + 660, ty0 + 19), "SWE-bench Full", fill="#FFFFFF", font=get_font(16, bold=True), anchor="mm")

    rows = [
        ("Non-interactive RAG", "Claude 2", "3.00%", "1.96%", "#FFFFFF"),
        ("Non-interactive RAG", "GPT-4", "2.67%", "1.74%", "#F8FAFC"),
        ("Non-interactive RAG", "Claude 3 Opus", "4.33%", "3.79%", "#FFFFFF"),
        ("Raw Shell (No Demo)", "GPT-4 Turbo", "7.33%", "4.80%", "#F8FAFC"),
        ("Raw Shell (With Demo)", "GPT-4 Turbo", "11.00%", "7.20%", "#FFFFFF"),
        ("SWE-agent (ACI)", "Claude 3 Opus", "14.67%", "10.20%", "#EFF6FF"),
        ("SWE-agent (ACI)", "GPT-4 Turbo", "18.00%", "12.47%", "#ECFDF5"),
    ]

    ry = ty0 + th_h + 6
    for method, model, lite, full, bg in rows:
        draw_rounded_rect(d, (tx0, ry, tx0 + tw, ry + 36), 6, fill=bg, outline="#E2E8F0", width=1)
        is_highlight = "SWE-agent" in method and "GPT-4" in model
        f_row = get_font(15, bold=is_highlight)
        c_text = "#047857" if is_highlight else "#1E293B"
        
        d.text((tx0 + 160, ry + 18), method, fill=c_text, font=f_row, anchor="mm")
        d.text((tx0 + 360, ry + 18), model, fill="#475569", font=get_font(14, bold=False), anchor="mm")
        d.text((tx0 + 510, ry + 18), lite, fill=c_text, font=f_row, anchor="mm")
        d.text((tx0 + 660, ry + 18), full, fill=c_text, font=f_row, anchor="mm")
        ry += 42

    # Bottom summary box
    draw_rounded_rect(d, (tx0, 545, tx0 + tw, 665), 10, fill="#FEFCE8", outline="#FDE047", width=1)
    d.text((tx0 + 20, 568), "Key Insight from Benchmark:", fill="#854D0E", font=get_font(16, bold=True))
    d.text((tx0 + 20, 598), "• SWE-agent achieves a 6.4x lift (12.47% vs 1.96%) over previous published SOTA.", fill="#713F12", font=f_label)
    d.text((tx0 + 20, 628), "• On HumanEvalFix, SWE-agent scores 87.7% pass@1 (vs 76.8% for non-interactive LMs).", fill="#713F12", font=f_label)

    im.save(out_path, quality=95)
    print(f"Generated Figure 4: {out_path}")

# -----------------------------------------------------------------------------
# Figure 5: ACI Component Ablation Studies
# -----------------------------------------------------------------------------
def generate_fig5_ablations(out_path: Path):
    W, H = 1800, 750
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)

    f_title = get_font(30, bold=True)
    f_sub = get_font(20, bold=False)
    f_bold = get_font(21, bold=True)
    f_small = get_font(17, bold=False)
    f_data = get_font(18, bold=True)
    f_label = get_font(15, bold=False)
    f_tiny = get_font(13, bold=False)

    d.text((60, 28), "Figure 5: Systematic Ablation of ACI Design Components on SWE-bench Lite", fill="#0F172A", font=f_title)
    d.text((60, 70), "Measuring the exact performance drop when stripping file editor, linter guardrail, and window paging", fill="#475569", font=f_sub)

    # Left: Tool & Guardrail Ablations
    draw_rounded_rect(d, (60, 120, 880, 690), 16, fill="#F8FAFC", outline="#CBD5E1", width=2)
    d.text((470, 155), "Component Removal Impact (SWE-bench Lite %)", fill="#1E293B", font=f_bold, anchor="mm")

    bx0, by0 = 120, 620
    bw = 140
    gap = 45
    max_pct = 22.0
    chart_h = 380

    for pct in [0, 5, 10, 15, 20]:
        gy = by0 - int(pct / max_pct * chart_h)
        d.line([(bx0, gy), (bx0 + 680, gy)], fill="#E2E8F0", width=1)
        d.text((bx0 - 15, gy), f"{pct}%", fill="#64748B", font=f_label, anchor="rm")

    bars_abl = [
        ("Full SWE-agent\nACI", 18.00, "#10B981"),
        ("w/o Linter\nGuardrail", 15.00, "#F59E0B"),
        ("w/o Custom\nFile Editor", 10.33, "#EF4444"),
        ("Shell-Only\n(Raw Bash)", 7.33, "#94A3B8"),
    ]

    cx = bx0 + 40
    for name, val, color in bars_abl:
        bh = int(val / max_pct * chart_h)
        draw_rounded_rect(d, (cx, by0 - bh, cx + bw, by0), 8, fill=color)
        d.text((cx + bw // 2, by0 - bh - 20), f"{val:.1f}%", fill="#0F172A", font=f_data, anchor="mm")
        
        lines = name.split("\n")
        ly = by0 + 20
        for l in lines:
            d.text((cx + bw // 2, ly), l, fill="#334155", font=f_label, anchor="mm")
            ly += 20
        cx += bw + gap

    # Right: Window Size Sensitivity Curve & Analysis
    draw_rounded_rect(d, (920, 120, 1740, 690), 16, fill="#F8FAFC", outline="#CBD5E1", width=2)
    d.text((1330, 155), "File Viewer Window Size Sensitivity (Ablation)", fill="#1E293B", font=f_bold, anchor="mm")

    # Window sizes
    wx0, wy0 = 980, 420
    ww = 180
    w_gap = 50

    windows = [
        ("30 Lines\n(Too Narrow)", 14.33, "#F59E0B", "Loses local context;\nforces 3x more scrolling turns."),
        ("100 Lines\n(SWE-agent Default)", 18.00, "#10B981", "Optimal Goldilocks balance:\n~600 tokens, full function view."),
        ("Entire File\n(Too Verbose)", 12.67, "#EF4444", "Drowns attention in 5,000+ tokens;\ntriggers severe hallucinations.")
    ]

    w_cx = wx0 + 40
    for label, val, color, desc in windows:
        w_bh = int(val / max_pct * 230)
        draw_rounded_rect(d, (w_cx, wy0 - w_bh, w_cx + ww, wy0), 8, fill=color)
        d.text((w_cx + ww // 2, wy0 - w_bh - 20), f"{val:.1f}%", fill="#0F172A", font=f_data, anchor="mm")

        # Label below bar
        lines = label.split("\n")
        ly = wy0 + 12
        for l in lines:
            d.text((w_cx + ww // 2, ly), l, fill="#1E293B", font=get_font(15, bold=True), anchor="mm")
            ly += 18

        # Description box below
        draw_rounded_rect(d, (w_cx - 15, ly + 8, w_cx + ww + 15, ly + 82), 8, fill="#FFFFFF", outline="#E2E8F0", width=1)
        d_lines = desc.split("\n")
        d_ly = ly + 22
        for dl in d_lines:
            d.text((w_cx + ww // 2, d_ly), dl, fill="#475569", font=f_tiny, anchor="mm")
            d_ly += 20

        w_cx += ww + w_gap + 30

    # Summary box
    draw_rounded_rect(d, (950, 580, 1710, 675), 10, fill="#EFF6FF", outline="#93C5FD", width=1)
    d.text((970, 602), "Key Takeaways from Ablation Experiments:", fill="#1D4ED8", font=get_font(16, bold=True))
    d.text((970, 628), "• Guardrailed Editor (+7.7%) & Linter (+3.0%) prevent cascading syntax regressions.", fill="#1E40AF", font=f_label)
    d.text((970, 648), "• 100-line observation window outperforms full-file view by +5.3% by preserving attention focus.", fill="#1E40AF", font=f_tiny)

    im.save(out_path, quality=95)
    print(f"Generated Figure 5: {out_path}")

# -----------------------------------------------------------------------------
# Figure 6: Modern Coding Agent Evolution Tree
# -----------------------------------------------------------------------------
def generate_fig6_agent_evolution(out_path: Path):
    W, H = 1800, 750
    im = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(im)

    f_title = get_font(30, bold=True)
    f_sub = get_font(20, bold=False)
    f_bold = get_font(21, bold=True)
    f_small = get_font(17, bold=False)
    f_code = get_font(15, bold=False)

    d.text((60, 28), "Figure 6: The Evolution of Autonomous Software Engineering Agents", fill="#0F172A", font=f_title)
    d.text((60, 70), "From ReAct prompt loops to SWE-agent ACI and today's industrial coding agents", fill="#475569", font=f_sub)

    draw_rounded_rect(d, (60, 120, 1740, 690), 16, fill="#F8FAFC", outline="#CBD5E1", width=2)

    # 4 Chronological Stages
    stages = [
        ("Stage 1: Foundation (2022-2023)", [
            ("ReAct (Yao et al., 2022)", "Thought-Action-Observation loop"),
            ("Reflexion (Shinn et al., 2023)", "Verbal self-reflection & episodic memory"),
            ("HumanEval / MBPP", "Isolated single-function synthesis (<50 LOC)"),
            ("Bottleneck:", "Unaware of repo structure; failure rate >98%")
        ], "#64748B", "#F1F5F9"),

        ("Stage 2: Benchmark Shock (Late 2023)", [
            ("SWE-bench (Jimenez et al., 2023)", "2,294 real-world GitHub issues"),
            ("Reality Check: 1.96% SOTA", "Top LLMs failed completely on real repos"),
            ("The Impedance Gap:", "Raw bash terminal overflows token context"),
            ("Core Challenge:", "How to build an agent interface for real repos?")
        ], "#D97706", "#FEFCE8"),

        ("Stage 3: ACI Revolution (Mid 2024)", [
            ("SWE-agent (Yang et al., 2024)", "Introduction of Agent-Computer Interface"),
            ("12.47% Full / 18.0% Lite", "6.4x leap over non-interactive SOTA"),
            ("Key Inventions:", "Windowed paging, search bounds, linter guard"),
            ("Philosophical Leap:", "Treating LM as distinct cognitive end-user")
        ], "#059669", "#ECFDF5"),

        ("Stage 4: Industrial Era (2024-2026)", [
            ("Devin / Cognition", "Autonomous software engineer with browser"),
            ("Claude Code / Cursor Agent", "Integrated repo indexing, ACI tools & subagents"),
            ("OpenHands (OpenDevin)", "Open source modular agent runtime"),
            ("Next Frontier:", "Agentic RL (R1 style) + Test-time Search on ACI")
        ], "#2563EB", "#EFF6FF")
    ]

    col_w = 380
    gap = 35
    x = 90
    card_y = 160
    card_h = 490

    for idx, (title, items, border_c, fill_c) in enumerate(stages):
        draw_rounded_rect(d, (x, card_y, x + col_w, card_y + card_h), 12, fill=fill_c, outline=border_c, width=2)
        d.text((x + col_w // 2, card_y + 30), title, fill=border_c, font=get_font(18, bold=True), anchor="mm")
        d.line([(x + 20, card_y + 60), (x + col_w - 20, card_y + 60)], fill="#CBD5E1", width=1)

        iy = card_y + 80
        for header, detail in items:
            is_warn = "Bottleneck" in header or "Reality Check" in header or "Impedance" in header
            d.text((x + 25, iy), header, fill="#991B1B" if is_warn else "#0F172A", font=get_font(16, bold=True))
            iy += 26
            d.text((x + 25, iy), detail, fill="#475569", font=f_code)
            iy += 40

        # Arrow to next stage
        if idx < 3:
            ax = x + col_w + 5
            ay = card_y + card_h // 2
            d.line([(ax, ay), (ax + gap - 10, ay)], fill="#94A3B8", width=3)
            d.polygon([(ax + gap - 10, ay), (ax + gap - 22, ay - 7), (ax + gap - 22, ay + 7)], fill="#94A3B8")

        x += col_w + gap

    im.save(out_path, quality=95)
    print(f"Generated Figure 6: {out_path}")

if __name__ == "__main__":
    generate_fig1_hci_vs_aci(ASSETS_DIR / "fig1_hci_vs_aci.png")
    generate_fig2_architecture(ASSETS_DIR / "fig2_architecture.png")
    generate_fig3_tooling(ASSETS_DIR / "fig3_tooling.png")
    generate_fig4_benchmark_results(ASSETS_DIR / "fig4_benchmark_results.png")
    generate_fig5_ablations(ASSETS_DIR / "fig5_ablations.png")
    generate_fig6_agent_evolution(ASSETS_DIR / "fig6_agent_evolution.png")
