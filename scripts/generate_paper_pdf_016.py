#!/usr/bin/env python3
"""
Generate an authentic academic preprint PDF for Episode 016:
"Reflexion: Language Agents with Verbal Reinforcement Learning"
(Shinn et al., NeurIPS 2023, arXiv:2303.11366).
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/antigravity/Uwillget/llm-agent-paper-daily")
ISSUE_DIR = ROOT / "papers/016-reflexion-verbal-reinforcement-learning"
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
    draw.text((70, 45), "arXiv:2303.11366v4 [cs.AI] 10 Oct 2023", fill="#555555", font=f_meta)
    draw.text((PAGE_W - 220, 45), "NeurIPS 2023", fill="#555555", font=f_meta)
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
    
    title_text = "Reflexion: Language Agents with\nVerbal Reinforcement Learning"
    d1.text((PAGE_W // 2, 115), title_text, fill="#111111", font=f_title, anchor="mm", align="center")
    
    authors = "Noah Shinn 1     Federico Cassano 1     Edward Berman 1     Ashwin Gopinath 2     Karthik Narasimhan 3     Shunyu Yao 3\n1 Northeastern University     2 MIT     3 Princeton University"
    d1.text((PAGE_W // 2, 175), authors, fill="#333333", font=f_author, anchor="mm", align="center")
    
    # Abstract box
    d1.rectangle([(110, 215), (PAGE_W - 110, 365)], fill="#F8F9FA", outline="#D0D7DE", width=1)
    d1.text((PAGE_W // 2, 235), "Abstract", fill="#111111", font=get_font(13, bold=True), anchor="mm")
    abstract_text = (
        "Large language models (LLMs) have been increasingly used to interact with external environments as goal-driven agents. "
        "However, learning from trial-and-error remains challenging because traditional reinforcement learning requires extensive "
        "interaction samples and expensive gradient updates. We propose Reflexion, a novel framework that reinforces language agents "
        "not by updating neural network weights, but through linguistic feedback. Concretely, Reflexion agents verbally reflect on task "
        "feedback signals, storing reflective text in an episodic memory buffer to induce better decision-making in subsequent trials. "
        "Reflexion obtains significant improvements across decision-making (ALFWorld: 73% to 97%), reasoning (HotpotQA: 34% to 54%), "
        "and programming (HumanEval: 80% to 91% pass@1). We also provide an extensive ablation study analyzing the interplay between "
        "self-reflection and evaluation signals."
    )
    draw_wrapped_text(d1, abstract_text, 130, 255, PAGE_W - 260, f_body, line_spacing=4)
    
    # Section 1
    y_sec1 = 385
    d1.text((70, y_sec1), "1. Introduction", fill="#111111", font=f_sec)
    intro_p1 = (
        "Recent advances in autonomous agents (e.g. ReAct, Toolformer, SayCan) demonstrate the feasibility of grounding LLMs in "
        "complex environments. However, these methods are primarily open-loop: when an agent makes a mistake, repeating the prompt "
        "often results in the exact same failure pattern. Traditional RL fine-tuning with scalar rewards is sample-inefficient and "
        "fails to provide fine-grained credit assignment. Reflexion converts scalar environment feedback into natural language summaries, "
        "serving as a semantic gradient signal to steer subsequent attempts."
    )
    y_cur = draw_wrapped_text(d1, intro_p1, 70, y_sec1 + 25, PAGE_W - 140, f_body, line_spacing=3)
    
    # Embed Fig 1
    fig1 = Image.open(ASSETS_DIR / "fig1_reflexion_overview.png")
    w_target = PAGE_W - 160
    h_target = int(fig1.height * (w_target / fig1.width))
    fig1_resized = fig1.resize((w_target, h_target), Image.Resampling.LANCZOS)
    p1.paste(fig1_resized, (80, y_cur + 20))
    
    d1.text((80, y_cur + 25 + h_target), "Figure 1: Traditional RL vs. Verbal Reinforcement Learning (Reflexion).", fill="#111111", font=f_body_bold)
    cap1 = "Left: Traditional RL updates weights via backprop from scalar reward. Right: Reflexion parameterizes policy through episodic verbal memory without updating parameters, enabling fast trial-and-error adaptation."
    draw_wrapped_text(d1, cap1, 80, y_cur + 43 + h_target, w_target, f_caption)
    
    pages.append(p1)
    
    # --- PAGE 2 ---
    p2, d2 = create_page()
    draw_header_footer(d2, 2)
    
    d2.text((70, 85), "2. Reflexion: Architecture & Formal Algorithm", fill="#111111", font=f_sec)
    sec2_text = (
        "We formalize Reflexion using three tripartite components: an Actor M_a that generates trajectories, an Evaluator M_e that scores "
        "outputs with reward r_t, and a Self-Reflection model M_sr that generates verbal reinforcement cues sr_t. The agent maintains "
        "a short-term trajectory memory and a long-term episodic memory buffer mem of capacity Ω (typically 1 to 3)."
    )
    y_cur = draw_wrapped_text(d2, sec2_text, 70, 115, PAGE_W - 140, f_body, line_spacing=3)
    
    # Embed Fig 2
    fig2 = Image.open(ASSETS_DIR / "fig2_tripartite_architecture.png")
    w_target = PAGE_W - 160
    h_target = int(fig2.height * (w_target / fig2.width))
    fig2_resized = fig2.resize((w_target, h_target), Image.Resampling.LANCZOS)
    p2.paste(fig2_resized, (80, y_cur + 20))
    
    d2.text((80, y_cur + 25 + h_target), "Figure 2: Formal Algorithm 1 & Tripartite Architecture of Reflexion.", fill="#111111", font=f_body_bold)
    cap2 = "Left: Algorithm 1 pseudo-code iterating trials until success or budget exhaustion. Right: Short-term vs. long-term memory decoupling and policy parameterization θ = {M_a, mem}."
    y_cur = draw_wrapped_text(d2, cap2, 80, y_cur + 43 + h_target, w_target, f_caption)
    
    d2.text((70, y_cur + 25), "2.1 Semantic Credit Assignment", fill="#111111", font=get_font(13, bold=True))
    sec2_sub = (
        "Unlike numeric rewards where credit assignment across dozens of steps is notoriously noisy, verbal reflection directly isolates "
        "the erroneous action (e.g. searching the wrong cabinet) and formulates an actionable alternative heuristic for the next attempt."
    )
    draw_wrapped_text(d2, sec2_sub, 70, y_cur + 50, PAGE_W - 140, f_body, line_spacing=3)
    
    pages.append(p2)
    
    # --- PAGE 3 ---
    p3, d3 = create_page()
    draw_header_footer(d3, 3)
    
    d3.text((70, 85), "3. Sequential Decision-Making: ALFWorld Benchmark", fill="#111111", font=f_sec)
    sec3_text = (
        "ALFWorld consists of interactive embodied text environments across six household categories. We evaluate ReAct vs. ReAct + Reflexion "
        "on 134 tasks. Self-evaluation is implemented using a heuristic (detecting >3 identical actions or >30 steps) and an LLM classifier. "
        "While baseline ReAct plateaus at trial 6 (73% success), Reflexion learns over 12 trials to achieve 97% success (130/134 tasks solved)."
    )
    y_cur = draw_wrapped_text(d3, sec3_text, 70, 115, PAGE_W - 140, f_body, line_spacing=3)
    
    # Embed Fig 3
    fig3 = Image.open(ASSETS_DIR / "fig3_alfworld_benchmark.png")
    w_target = PAGE_W - 160
    h_target = int(fig3.height * (w_target / fig3.width))
    fig3_resized = fig3.resize((w_target, h_target), Image.Resampling.LANCZOS)
    p3.paste(fig3_resized, (80, y_cur + 20))
    
    d3.text((80, y_cur + 25 + h_target), "Figure 3: ALFWorld Cumulative Solved Tasks & Failure Mode Elimination.", fill="#111111", font=f_body_bold)
    cap3 = "Left: Cumulative success across 12 trials showing Reflexion climbing to 97%. Right: Failure taxonomy showing that Reflexion completely eliminates repetitive hallucination dead loops (22% to 0%)."
    y_cur = draw_wrapped_text(d3, cap3, 80, y_cur + 43 + h_target, w_target, f_caption)
    
    pages.append(p3)
    
    # --- PAGE 4 ---
    p4, d4 = create_page()
    draw_header_footer(d4, 4)
    
    d4.text((70, 85), "4. Reasoning: HotpotQA & Episodic Memory Ablation", fill="#111111", font=f_sec)
    sec4_text = (
        "HotpotQA evaluates multi-hop reasoning over Wikipedia documents. Across both retrieval-augmented ReAct and pure reasoning CoT, "
        "Reflexion significantly outperforms baselines. Most importantly, an ablation study on CoT (GT) isolates the effect of the self-reflective "
        "step: simply appending the raw failed trajectory gives only a modest gain (+5%), while verbal reflection provides an additional +8% "
        "absolute boost (reaching 74%), confirming that linguistic diagnosis acts as genuine semantic guidance."
    )
    y_cur = draw_wrapped_text(d4, sec4_text, 70, 115, PAGE_W - 140, f_body, line_spacing=3)
    
    # Embed Fig 4
    fig4 = Image.open(ASSETS_DIR / "fig4_hotpotqa_ablation.png")
    w_target = PAGE_W - 160
    h_target = int(fig4.height * (w_target / fig4.width))
    fig4_resized = fig4.resize((w_target, h_target), Image.Resampling.LANCZOS)
    p4.paste(fig4_resized, (80, y_cur + 20))
    
    d4.text((80, y_cur + 25 + h_target), "Figure 4: HotpotQA Exact Match Results and Episodic Memory (EPM) Ablation.", fill="#111111", font=f_body_bold)
    cap4 = "Left: Accuracy gains on ReAct (34% to 54%) and CoT. Right: The +8% semantic boost proves that self-reflection is far superior to raw trajectory stuffing."
    y_cur = draw_wrapped_text(d4, cap4, 80, y_cur + 43 + h_target, w_target, f_caption)
    
    pages.append(p4)
    
    # --- PAGE 5 ---
    p5, d5 = create_page()
    draw_header_footer(d5, 5)
    
    d5.text((70, 85), "5. Code Generation & The False Positive Test Trap", fill="#111111", font=f_sec)
    sec5_text = (
        "Programming represents an ideal testbed with objective execution feedback. Using self-generated unit test suites (via AST validation), "
        "Reflexion achieves a state-of-the-art 91.0% pass@1 on HumanEval Python (surpassing GPT-4's 80.1%) and doubles performance on the newly "
        "introduced LeetcodeHardGym (7.5% to 15.0%). However, on MBPP Python, performance regressed from 80.1% to 77.1%. Deep diagnostic analysis "
        "reveals a 16.3% false positive test rate on MBPP (flaky tests approving buggy code), causing early termination."
    )
    y_cur = draw_wrapped_text(d5, sec5_text, 70, 115, PAGE_W - 140, f_body, line_spacing=3)
    
    # Embed Fig 5
    fig5 = Image.open(ASSETS_DIR / "fig5_programming_benchmarks.png")
    w_target = PAGE_W - 160
    h_target = int(fig5.height * (w_target / fig5.width))
    fig5_resized = fig5.resize((w_target, h_target), Image.Resampling.LANCZOS)
    p5.paste(fig5_resized, (80, y_cur + 20))
    
    d5.text((80, y_cur + 25 + h_target), "Figure 5: Code Generation SOTA and False Positive Diagnostic (Table 2 Analysis).", fill="#111111", font=f_body_bold)
    cap5 = "Left: Benchmark comparisons on Python, Rust, and LeetcodeHard. Right: Analysis showing that Evaluator false positives are fatal to self-refinement."
    y_cur = draw_wrapped_text(d5, cap5, 80, y_cur + 43 + h_target, w_target, f_caption)
    
    pages.append(p5)
    
    # --- PAGE 6 ---
    p6, d6 = create_page()
    draw_header_footer(d6, 6)
    
    d6.text((70, 85), "6. Component Ablation & Evolution to Agentic RL", fill="#111111", font=f_sec)
    sec6_text = (
        "On HumanEval Rust (50 hardest problems), omitting unit tests drops accuracy to 52% (below baseline) because the agent edits code blindly. "
        "Omitting self-reflection drops accuracy to 60% (stagnant), proving both components are strictly load-bearing. Reflexion laid the foundation "
        "for modern hierarchical agent memory (MemGPT) and reinforcement learning with verifiable rewards (RLVR / DeepSeek-R1)."
    )
    y_cur = draw_wrapped_text(d6, sec6_text, 70, 115, PAGE_W - 140, f_body, line_spacing=3)
    
    # Embed Fig 6
    fig6 = Image.open(ASSETS_DIR / "fig6_ablation_and_evolution.png")
    w_target = PAGE_W - 160
    h_target = int(fig6.height * (w_target / fig6.width))
    fig6_resized = fig6.resize((w_target, h_target), Image.Resampling.LANCZOS)
    p6.paste(fig6_resized, (80, y_cur + 20))
    
    d6.text((80, y_cur + 25 + h_target), "Figure 6: HumanEval Rust Ablation and Evolution Map to Modern Agentic RL.", fill="#111111", font=f_body_bold)
    cap6 = "Left: Component ablation on 50 hardest Rust problems. Right: Architectural roadmap from prompt-level verbal RL (2023) to self-evolving agents (2026)."
    y_cur = draw_wrapped_text(d6, cap6, 80, y_cur + 43 + h_target, w_target, f_caption)
    
    # Conclusion note
    d6.text((70, y_cur + 25), "7. Conclusion", fill="#111111", font=get_font(13, bold=True))
    conc_text = (
        "Reflexion demonstrated that language agents can learn from trial-and-error without updating model weights. By translating task "
        "signals into persistent verbal memories, it established verbal reinforcement learning as a foundational paradigm for modern autonomous AI."
    )
    draw_wrapped_text(d6, conc_text, 70, y_cur + 50, PAGE_W - 140, f_body, line_spacing=3)
    
    pages.append(p6)
    
    # Save PDF
    print(f"Saving {len(pages)} pages to {PDF_OUT}...")
    pages[0].save(str(PDF_OUT), save_all=True, append_images=pages[1:], resolution=150.0, quality=95)
    fsize = PDF_OUT.stat().st_size / (1024 * 1024)
    print(f"Generated {PDF_OUT} ({fsize:.2f} MB, {len(pages)} pages) successfully!")

if __name__ == "__main__":
    render_all_pages()
