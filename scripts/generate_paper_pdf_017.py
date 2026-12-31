#!/usr/bin/env python3
"""
Generate an authentic academic preprint PDF for Episode 017:
"SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering"
(Yang et al., NeurIPS 2024 / arXiv:2405.15793).
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/antigravity/Uwillget/llm-agent-paper-daily")
ISSUE_DIR = ROOT / "papers/017-swe-agent-computer-interfaces"
ASSETS_DIR = ISSUE_DIR / "build/assets"
PDF_OUT = ISSUE_DIR / "paper.pdf"

FONT_REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FONT_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

PAGE_W = 1240
PAGE_H = 1754

def get_font(size: int, bold: bool = False):
    p = FONT_BOLD if bold else FONT_REG
    try:
        return ImageFont.truetype(p, size=size, index=2)
    except Exception:
        return ImageFont.truetype(p, size=size, index=0)

def create_page():
    img = Image.new("RGB", (PAGE_W, PAGE_H), "#FFFFFF")
    draw = ImageDraw.Draw(img)
    return img, draw

def draw_header_footer(draw, page_num, total_pages=6):
    f_meta = get_font(12, bold=False)
    draw.text((70, 45), "arXiv:2405.15793v3 [cs.SE] 11 Nov 2024", fill="#555555", font=f_meta)
    draw.text((PAGE_W - 220, 45), "NeurIPS 2024", fill="#555555", font=f_meta)
    draw.line([(70, 68), (PAGE_W - 70, 68)], fill="#CCCCCC", width=1)
    
    # footer
    draw.line([(70, PAGE_H - 60), (PAGE_W - 70, PAGE_H - 60)], fill="#E0E0E0", width=1)
    page_str = f"Page {page_num} of {total_pages}"
    draw.text((PAGE_W // 2 - 35, PAGE_H - 50), page_str, fill="#777777", font=f_meta)

def draw_wrapped_text(draw, text, x, y, max_w, font, fill="#111111", line_spacing=4):
    words = text.split(" ")
    cur_line = []
    lines = []
    for word in words:
        test_line = " ".join(cur_line + [word])
        bbox = draw.textbbox((0, 0), test_line, font=font)
        if bbox[2] - bbox[0] <= max_w:
            cur_line.append(word)
        else:
            if cur_line:
                lines.append(" ".join(cur_line))
            cur_line = [word]
    if cur_line:
        lines.append(" ".join(cur_line))
    
    cur_y = y
    for line in lines:
        draw.text((x, cur_y), line, fill=fill, font=font)
        bbox = draw.textbbox((0, 0), line, font=font)
        cur_y += (bbox[3] - bbox[1]) + line_spacing
    return cur_y

def render_all_pages():
    pages = []
    
    f_title = get_font(23, bold=True)
    f_author = get_font(12, bold=False)
    f_sec = get_font(15, bold=True)
    f_body = get_font(11, bold=False)
    f_body_bold = get_font(11, bold=True)
    f_caption = get_font(10, bold=False)
    
    # --- PAGE 1 ---
    p1, d1 = create_page()
    draw_header_footer(d1, 1)
    
    title_text = "SWE-agent: Agent-Computer Interfaces Enable\nAutomated Software Engineering"
    d1.text((PAGE_W // 2, 115), title_text, fill="#111111", font=f_title, anchor="mm", align="center")
    
    authors = "John Yang * 1     Carlos E. Jimenez * 1     Alexander Wettig 1     Kilian Lieret 1     Shunyu Yao 1     Karthik Narasimhan 1     Ofir Press 1\n1 Princeton Language and Intelligence (PLI), Department of Computer Science, Princeton University"
    d1.text((PAGE_W // 2, 175), authors, fill="#333333", font=f_author, anchor="mm", align="center")
    
    # Abstract box
    d1.rectangle([(110, 215), (PAGE_W - 110, 375)], fill="#F8F9FA", outline="#D0D7DE", width=1)
    d1.text((PAGE_W // 2, 235), "Abstract", fill="#111111", font=get_font(13, bold=True), anchor="mm")
    abstract_text = (
        "Language model (LM) agents are increasingly being used to automate complicated tasks in digital environments. "
        "Just as humans benefit from powerful software applications, such as integrated development environments, for complex tasks "
        "like software engineering, we posit that LM agents represent a new category of end users with their own needs and abilities, "
        "and would benefit from specially-built interfaces to the software they use. We investigate how interface design affects the performance "
        "of language model agents. As a result of this exploration, we introduce SWE-agent: a system that facilitates LM agents to autonomously "
        "use computers to solve software engineering tasks. SWE-agent's custom agent-computer interface (ACI) significantly enhances an agent's "
        "ability to create and edit code files, navigate entire repositories, and execute tests and other programs. We evaluate SWE-agent on "
        "SWE-bench and HumanEvalFix, achieving state-of-the-art performance on both with a pass@1 rate of 12.47% and 87.7%, respectively, "
        "far exceeding previous state-of-the-art non-interactive models. Finally, we provide insight on how the design of the ACI impacts agent behavior."
    )
    draw_wrapped_text(d1, abstract_text, 130, 255, PAGE_W - 260, f_body, line_spacing=4)
    
    # Section 1
    y_sec1 = 395
    d1.text((70, y_sec1), "1. Introduction", fill="#111111", font=f_sec)
    intro_p1 = (
        "Software engineering (SE) is a challenging domain requiring multifaceted reasoning: understanding large codebase architectures, "
        "localizing subtle bugs across hundreds of files, designing surgical patches, and verifying correctness via test suites. "
        "Recent benchmarks such as SWE-bench (Jimenez et al., 2023) established that modern LMs (such as GPT-4 and Claude 2) resolve fewer than 2% "
        "of real-world GitHub issues when using standard retrieval or naive execution strategies. Why do state-of-the-art models struggle so severely? "
        "We hypothesize that a critical bottleneck lies in the interface: standard human-computer interfaces (e.g. raw Bash shells, full IDEs) "
        "are tailored for human visual scanning and intuition, but flood LM agents with massive token scrollbacks and provide zero guardrails against cascading syntax slips."
    )
    y_cur = draw_wrapped_text(d1, intro_p1, 70, y_sec1 + 25, PAGE_W - 140, f_body, line_spacing=3)
    
    # Embed Fig 1
    fig1 = Image.open(ASSETS_DIR / "fig1_hci_vs_aci.png")
    w_target = PAGE_W - 160
    h_target = int(fig1.height * (w_target / fig1.width))
    fig1_resized = fig1.resize((w_target, h_target), Image.Resampling.LANCZOS)
    p1.paste(fig1_resized, (80, y_cur + 20))
    d1.text((80, y_cur + 25 + h_target), "Figure 1: Conceptual comparison between Human-Computer Interaction (HCI) and Agent-Computer Interfaces (ACI).", fill="#555555", font=f_caption)
    
    pages.append(p1)
    
    # --- PAGE 2 ---
    p2, d2 = create_page()
    draw_header_footer(d2, 2)
    
    d2.text((70, 85), "2. The Agent-Computer Interface (ACI) Paradigm", fill="#111111", font=f_sec)
    sec2_text = (
        "We conceptualize the interaction between an LM agent and a computer terminal through the lens of interface design. "
        "Rather than forcing an agent into raw bash shells where an inadvertent 'cat' command dumps thousands of lines into the prompt context, "
        "an ACI acts as an intermediary mediation layer that defines a curated action space A_ACI and an observation filter O_ACI. "
        "We formalize four core ACI design principles:\n\n"
        "1. Simplicity & Understandability: Commands must expose minimal, unambiguous arguments. Esoteric flags are eliminated so the agent "
        "can readily leverage in-context demonstrations without needing extensive reinforcement learning or fine-tuning.\n"
        "2. Compactness & Efficiency: High-frequency operational routines (e.g., locating symbol definitions across files) must be bundled into "
        "single-turn actions, enabling meaningful forward progress in each execution step.\n"
        "3. Informative yet Concise Feedback: Environment feedback must deliver state-critical observations (e.g., surrounding 100 lines of code) "
        "while aggressively filtering out noisy uninformative compiler scrollback.\n"
        "4. Guardrails & Immediate Error Rollback: Syntax checkers (e.g. flake8 / AST validation) inspect every proposed edit before it commits to disk. "
        "If a syntax error is introduced, the ACI aborts the modification and returns an informative error traceback."
    )
    y_cur2 = draw_wrapped_text(d2, sec2_text, 70, 115, PAGE_W - 140, f_body, line_spacing=3)
    
    # Embed Fig 2
    fig2 = Image.open(ASSETS_DIR / "fig2_architecture.png")
    h_target2 = int(fig2.height * (w_target / fig2.width))
    fig2_resized = fig2.resize((w_target, h_target2), Image.Resampling.LANCZOS)
    p2.paste(fig2_resized, (80, y_cur2 + 25))
    d2.text((80, y_cur2 + 30 + h_target2), "Figure 2: The SWE-agent closed-loop execution lifecycle and ACI command dispatcher architecture.", fill="#555555", font=f_caption)
    
    pages.append(p2)
    
    # --- PAGE 3 ---
    p3, d3 = create_page()
    draw_header_footer(d3, 3)
    
    d3.text((70, 85), "3. Specialized Tooling for Software Engineering", fill="#111111", font=f_sec)
    sec3_text = (
        "To operationalize the ACI principles, SWE-agent implements three purpose-built toolsets tailored for repository navigation and repair:\n\n"
        "• Structured Search Interface: Replaces unbounded bash grep with search_dir, search_file, and find_file. Output results are bounded "
        "and formatted with line numbers and file paths, completely preventing context exhaustion.\n"
        "• Windowed File Viewer: Files are inspected via open <path> [line_num], goto <line_num>, scroll_down, and scroll_up. The observation "
        "window is strictly fixed at 100 lines (~600 tokens), striking an optimal balance between local syntax context and global token budget.\n"
        "• Guardrailed File Editor: Modifications use the atomic edit <start>:<end> command. The proposed replacement text is validated by "
        "an automated linter inside the Docker container. If syntax errors occur, the file state is preserved and an actionable diff error is returned."
    )
    y_cur3 = draw_wrapped_text(d3, sec3_text, 70, 115, PAGE_W - 140, f_body, line_spacing=3)
    
    # Embed Fig 3
    fig3 = Image.open(ASSETS_DIR / "fig3_tooling.png")
    h_target3 = int(fig3.height * (w_target / fig3.width))
    fig3_resized = fig3.resize((w_target, h_target3), Image.Resampling.LANCZOS)
    p3.paste(fig3_resized, (80, y_cur3 + 25))
    d3.text((80, y_cur3 + 30 + h_target3), "Figure 3: Details of the three specialized ACI toolsets: Search, Windowed Viewer, and Guardrailed Editor.", fill="#555555", font=f_caption)
    
    pages.append(p3)
    
    # --- PAGE 4 ---
    p4, d4 = create_page()
    draw_header_footer(d4, 4)
    
    d4.text((70, 85), "4. Empirical Evaluation on SWE-bench and HumanEvalFix", fill="#111111", font=f_sec)
    sec4_text = (
        "We evaluate SWE-agent extensively on SWE-bench (2,294 full GitHub issues across 12 mature Python repositories) and SWE-bench Lite (300 issues), "
        "as well as the HumanEvalFix benchmark. As shown in Figure 4 and Table 1, SWE-agent with GPT-4 Turbo resolves 12.47% (286 issues) on SWE-bench Full, "
        "representing a massive 6.4x improvement over previous published state-of-the-art retrieval-based baselines (1.96%). "
        "On SWE-bench Lite, SWE-agent achieves 18.00% pass rate. On HumanEvalFix, SWE-agent reaches 87.7% pass@1 (compared to 76.8% for raw models)."
    )
    y_cur4 = draw_wrapped_text(d4, sec4_text, 70, 115, PAGE_W - 140, f_body, line_spacing=3)
    
    # Embed Fig 4
    fig4 = Image.open(ASSETS_DIR / "fig4_benchmark_results.png")
    h_target4 = int(fig4.height * (w_target / fig4.width))
    fig4_resized = fig4.resize((w_target, h_target4), Image.Resampling.LANCZOS)
    p4.paste(fig4_resized, (80, y_cur4 + 25))
    d4.text((80, y_cur4 + 30 + h_target4), "Figure 4: SWE-bench full and Lite benchmark results comparing SWE-agent against non-interactive and raw shell baselines.", fill="#555555", font=f_caption)
    
    pages.append(p4)
    
    # --- PAGE 5 ---
    p5, d5 = create_page()
    draw_header_footer(d5, 5)
    
    d5.text((70, 85), "5. Ablation Studies & Behavioral Analysis", fill="#111111", font=f_sec)
    sec5_text = (
        "To quantify the individual contributions of each ACI component, we conduct controlled ablation studies on SWE-bench Lite:\n\n"
        "• Removal of File Editor: Forcing the agent to edit files via standard bash utilities (sed, echo, python scripts) drops performance from "
        "18.00% down to 10.33% (-7.67%). Silent multi-line errors and lack of immediate visual feedback severely impair agent recovery.\n"
        "• Removal of Linter Guardrails: Disabling pre-commit syntax checking reduces resolution rate from 18.00% to 15.00% (-3.00%), confirming that "
        "syntax errors trigger catastrophic cascading failure loops.\n"
        "• File Viewer Window Size: Displaying 30 lines yields 14.33% (-3.67%) due to excessive scrolling turns, while dumping the entire file drops "
        "performance to 12.67% (-5.33%) due to attention dispersion and hallucination. 100 lines represents the empirical sweet spot."
    )
    y_cur5 = draw_wrapped_text(d5, sec5_text, 70, 115, PAGE_W - 140, f_body, line_spacing=3)
    
    # Embed Fig 5
    fig5 = Image.open(ASSETS_DIR / "fig5_ablations.png")
    h_target5 = int(fig5.height * (w_target / fig5.width))
    fig5_resized = fig5.resize((w_target, h_target5), Image.Resampling.LANCZOS)
    p5.paste(fig5_resized, (80, y_cur5 + 25))
    d5.text((80, y_cur5 + 30 + h_target5), "Figure 5: Systematic ablation results on SWE-bench Lite examining editor, linter, and window size effects.", fill="#555555", font=f_caption)
    
    pages.append(p5)
    
    # --- PAGE 6 ---
    p6, d6 = create_page()
    draw_header_footer(d6, 6)
    
    d6.text((70, 85), "6. Evolution, Industrial Impact & Conclusion", fill="#111111", font=f_sec)
    sec6_text = (
        "SWE-agent marks a decisive transition in the field of autonomous agents. By establishing that language models must be treated as "
        "a distinct class of end users with tailored interface needs, SWE-agent laid the architectural foundation for subsequent industrial "
        "software engineering agents including Devin, Cursor Agent, Claude Code, and OpenHands (OpenDevin).\n\n"
        "Conclusion: In automated software engineering, the interface between the model and the computer is just as vital as the base model's "
        "underlying parameter scale. A well-designed Agent-Computer Interface (ACI) unlocks latent problem-solving capabilities in current LMs, "
        "providing a blueprint for next-generation test-time search and agentic reinforcement learning."
    )
    y_cur6 = draw_wrapped_text(d6, sec6_text, 70, 115, PAGE_W - 140, f_body, line_spacing=3)
    
    # Embed Fig 6
    fig6 = Image.open(ASSETS_DIR / "fig6_agent_evolution.png")
    h_target6 = int(fig6.height * (w_target / fig6.width))
    fig6_resized = fig6.resize((w_target, h_target6), Image.Resampling.LANCZOS)
    p6.paste(fig6_resized, (80, y_cur6 + 25))
    d6.text((80, y_cur6 + 30 + h_target6), "Figure 6: Historical evolution from early prompt loops to SWE-agent ACI and modern industrial coding agents.", fill="#555555", font=f_caption)
    
    pages.append(p6)
    
    # Save multi-page PDF
    pages[0].save(
        PDF_OUT,
        "PDF",
        resolution=150.0,
        save_all=True,
        append_images=pages[1:]
    )
    print(f"Successfully generated 6-page academic preprint PDF: {PDF_OUT}")

if __name__ == "__main__":
    render_all_pages()
