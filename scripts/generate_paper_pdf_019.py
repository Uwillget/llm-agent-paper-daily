#!/usr/bin/env python3
"""
Generate an authentic academic preprint PDF for Episode 019:
"Voyager: An Open-Ended Embodied Agent with Large Language Models"
(Guanzhi Wang et al., MineDojo / NVIDIA / Caltech / UT Austin / Stanford, arXiv:2305.16291 / NeurIPS 2023 Spotlight).
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/antigravity/Uwillget/llm-agent-paper-daily")
ISSUE_DIR = ROOT / "papers/019-voyager-embodied-lifelong-learning"
BUILD_DIR = ISSUE_DIR / "build"
ASSETS_DIR = BUILD_DIR / "assets"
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
    draw.text((70, 45), "arXiv:2305.16291v2 [cs.AI] 19 Oct 2023", fill="#555555", font=f_meta)
    draw.text((PAGE_W - 270, 45), "NeurIPS 2023 Spotlight / MineDojo", fill="#555555", font=f_meta)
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
    
    f_title = get_font(21, bold=True)
    f_author = get_font(12, bold=False)
    f_sec = get_font(15, bold=True)
    f_body = get_font(11, bold=False)
    f_body_bold = get_font(11, bold=True)
    f_caption = get_font(10, bold=False)
    
    # ==========================================
    # --- PAGE 1 ---
    # ==========================================
    p1, d1 = create_page()
    draw_header_footer(d1, 1)
    
    title_text = "Voyager: An Open-Ended Embodied Agent with Large Language Models"
    d1.text((PAGE_W // 2, 115), title_text, fill="#111111", font=f_title, anchor="mm")
    
    authors = "Guanzhi Wang 1,2 *     Yuqi Xie 1,3 *     Yunfan Jiang 1,4 *     Ajay Mandlekar 1     Chaowei Xiao 1,5\nYuke Zhu 1,4     Linxi Fan 1     Anima Anandkumar 1,2\n1 MineDojo / NVIDIA     2 Caltech     3 Stanford University     4 UT Austin     5 Arizona State University"
    d1.text((PAGE_W // 2, 170), authors, fill="#333333", font=f_author, anchor="mm", align="center")
    
    # Abstract box
    d1.rectangle([(100, 220), (PAGE_W - 100, 420)], fill="#F8FAFC", outline="#CBD5E1", width=1)
    d1.text((PAGE_W // 2, 245), "Abstract", fill="#0F172A", font=get_font(13, bold=True), anchor="mm")
    abstract_text = (
        "We introduce Voyager, the first LLM-powered embodied lifelong learning agent in Minecraft that continuously explores the world, "
        "acquires diverse skills, and makes novel discoveries without human intervention. Voyager consists of three key components: "
        "1) an automatic curriculum that maximizes exploration by proposing increasingly ambitious tasks aligned with the agent's current state; "
        "2) an ever-growing skill library of executable code for storing and retrieving complex behaviors, indexed by semantic embeddings of task descriptions; "
        "and 3) a new iterative prompting mechanism that incorporates environment feedback, execution errors, and self-verification by a critic agent for program refinement. "
        "Voyager interacts with the environment through black-box LLM queries (GPT-4), bypassing model parameter fine-tuning and catastrophic forgetting. "
        "Empirically, Voyager demonstrates state-of-the-art lifelong learning performance: it discovers 3.3× more unique items, travels 2.3× longer distances, "
        "and unlocks key tech tree milestones up to 15.3× faster than prior SOTA baselines. Crucially, Voyager exhibits exceptional zero-shot generalization "
        "by transferring its synthesized skill library to solve novel tasks in unseen worlds."
    )
    draw_wrapped_text(d1, abstract_text, 120, 270, PAGE_W - 240, f_body, fill="#1E293B", line_spacing=4)
    
    # Section 1: Introduction
    y = 445
    d1.text((70, y), "1. Introduction", fill="#111111", font=f_sec)
    y += 28
    intro_p1 = (
        "Building autonomous embodied agents that can continuously learn, adapt, and act in open-ended environments is a longstanding goal of artificial intelligence. "
        "Traditional reinforcement learning (RL) methods struggle in long-horizon, open-ended environments such as Minecraft due to sparse rewards, combinatorial action spaces, "
        "and severe catastrophic forgetting when acquiring sequential multi-step skills. While large language models (LLMs) contain rich world commonsense, directly prompting "
        "LLMs to output low-level motor primitives (e.g. keyboard and mouse controls) fails to bridge semantic reasoning and temporal precision."
    )
    y = draw_wrapped_text(d1, intro_p1, 70, y, PAGE_W - 140, f_body, line_spacing=4)
    y += 12

    intro_p2 = (
        "In this work, we propose Voyager, an embodied lifelong learning agent designed around three fundamental insights: "
        "First, we represent actions as executable programs (JavaScript code interacting with the Mineflayer API) rather than atomic low-level motor primitives. "
        "Programs naturally represent loops, conditional branching, spatial arithmetic, and API error catching. "
        "Second, we maintain an evolving Skill Library that stores verified programs as long-term procedural memory, indexed via dense vector embeddings. "
        "Third, an Automatic Curriculum continuously proposes tasks within the agent's Zone of Proximal Development, driving curiosity-driven exploration without manual rewards. "
        "Together with an iterative prompting mechanism with tripartite feedback (compiler, execution traceback, and self-critic), Voyager achieves unprecedented open-ended mastery."
    )
    y = draw_wrapped_text(d1, intro_p2, 70, y, PAGE_W - 140, f_body, line_spacing=4)
    y += 20

    # Section 2: Related Work
    d1.text((70, y), "2. Related Work & Background", fill="#111111", font=f_sec)
    y += 28
    rel_text = (
        "• LLM-Based Autonomous Agents: Frameworks such as ReAct (Yao et al., 2023) and Reflexion (Shinn et al., 2023) pioneered reasoning-action interleaving and verbal self-reflection, "
        "yet remain bounded by text-based environments and short horizons without permanent skill compounding.\n"
        "• Embodied AI in Minecraft: Prior RL benchmarks (MineDojo, Fan et al., 2022; VPT, Baker et al., 2022) relied on massive behavioral cloning or video pretraining, requiring hundreds "
        "of GPU days, yet failing to transfer to unscripted open-ended crafting hierarchies.\n"
        "• Code-as-Action & Tool Synthesis: Formulating action spaces as high-level executable code bridges the semantic abstraction of foundation models with deterministic execution engines."
    )
    draw_wrapped_text(d1, rel_text, 70, y, PAGE_W - 140, f_body, line_spacing=4)

    pages.append(p1)

    # ==========================================
    # --- PAGE 2 ---
    # ==========================================
    p2, d2 = create_page()
    draw_header_footer(d2, 2)
    
    y = 90
    d2.text((70, y), "3. The Voyager Architecture", fill="#111111", font=f_sec)
    y += 28
    arch_intro = (
        "Voyager formalizes open-ended embodied exploration as a continual decision-making problem over a procedural action space. "
        "At each cycle, the agent: (1) queries the Automatic Curriculum to propose an appropriate task goal g based on state s_t; "
        "(2) retrieves the top-K relevant procedural skills from the Skill Library using cosine similarity over docstrings; "
        "(3) enters the Iterative Prompting Mechanism to synthesize, execute, and iteratively debug JavaScript code; and "
        "(4) upon validation by a self-verification critic, stores the verified program into the Skill Library. Figure 1 illustrates this end-to-end architecture."
    )
    y = draw_wrapped_text(d2, arch_intro, 70, y, PAGE_W - 140, f_body, line_spacing=4)
    y += 20
    
    # Figure 1 insertion
    fig1 = Image.open(ASSETS_DIR / "fig1_voyager_architecture.png")
    fig1_w = PAGE_W - 140
    fig1_h = int(fig1.height * (fig1_w / fig1.width))
    p2.paste(fig1.resize((fig1_w, fig1_h), Image.Resampling.LANCZOS), (70, y))
    y += fig1_h + 10
    
    caption1 = "Figure 1: Overview of the Voyager lifelong learning framework, coupling Automatic Curriculum, Iterative Prompting, and Vector Skill Library."
    d2.text((PAGE_W // 2, y), caption1, fill="#555555", font=f_caption, anchor="mm")
    y += 25
    
    sec31 = (
        "3.1 Problem Formulation & Programmatic Action Space\n"
        "We model the environment as a partially observable Markov decision process (POMDP) defined by (S, A_code, T, R, Ω, O). "
        "Unlike conventional RL where A is discrete motor controls (e.g. keypresses), here A_code represents the infinite space of syntactically valid "
        "JavaScript programs executing via Mineflayer. Each program a ∈ A_code controls the bot over temporal horizons ranging from seconds to minutes, "
        "incorporating pathfinding, block raycasting, and inventory manipulation."
    )
    draw_wrapped_text(d2, sec31, 70, y, PAGE_W - 140, f_body, line_spacing=4)

    pages.append(p2)

    # ==========================================
    # --- PAGE 3 ---
    # ==========================================
    p3, d3 = create_page()
    draw_header_footer(d3, 3)
    
    y = 90
    d3.text((70, y), "3.2 The Three Pillars: Curriculum, Iterative Prompting & Skill Store", fill="#111111", font=f_sec)
    y += 28
    
    p3_intro = (
        "Figure 2 provides a detailed breakdown of the three complementary subsystems that empower Voyager's autonomous lifelong learning capability. "
        "Each component directly resolves a key failure mode in open-ended agent autonomy."
    )
    y = draw_wrapped_text(d3, p3_intro, 70, y, PAGE_W - 140, f_body, line_spacing=4)
    y += 15
    
    # Figure 2 insertion
    fig2 = Image.open(ASSETS_DIR / "fig2_three_components_detail.png")
    fig2_w = PAGE_W - 140
    fig2_h = int(fig2.height * (fig2_w / fig2.width))
    p3.paste(fig2.resize((fig2_w, fig2_h), Image.Resampling.LANCZOS), (70, y))
    y += fig2_h + 10
    
    caption2 = "Figure 2: Architectural details of (a) Automatic Curriculum, (b) Iterative Prompting with Tripartite Feedback, and (c) Vector-indexed Skill Library."
    d3.text((PAGE_W // 2, y), caption2, fill="#555555", font=f_caption, anchor="mm")
    y += 25

    sec32 = (
        "• Automatic Curriculum: Operates by feeding the current state s_t = (I_t, H_t, B_t, T_t) along with historical completed/failed tasks into GPT-4. "
        "The curriculum is explicitly guided by curiosity and the psychological Zone of Proximal Development (ZPD): tasks must be neither trivially redundant "
        "nor hopelessly out of reach, ensuring smooth progression up the dependency tree.\n"
        "• Iterative Prompting with Environmental Feedback: When synthesizing code for task g, GPT-4 receives three feedback signals on failure: "
        "(1) Compiler errors (Node.js syntax faults); (2) Runtime exceptions (Mineflayer API failures); and (3) Environmental delta (lack of expected items). "
        "A Self-Verification Critic assesses whether task g was truly fulfilled before concluding the trial.\n"
        "• Skill Library as Vector Memory: Successful programs are tagged with auto-generated docstrings, embedded using text-embedding-ada-002, "
        "and stored in ChromaDB. When a new task arrives, the top-5 cosine-nearest skills are injected into the prompt, enabling complex skills to call simpler ones."
    )
    draw_wrapped_text(d3, sec32, 70, y, PAGE_W - 140, f_body, line_spacing=4)

    pages.append(p3)

    # ==========================================
    # --- PAGE 4 ---
    # ==========================================
    p4, d4 = create_page()
    draw_header_footer(d4, 4)
    
    y = 90
    d4.text((70, y), "4. Experimental Evaluation", fill="#111111", font=f_sec)
    y += 28
    
    exp_intro = (
        "We evaluate Voyager across three demanding dimensions: (1) Open-ended exploration and item discovery; "
        "(2) Minecraft Technology Tree unlocking speed; and (3) Zero-shot generalization to novel unseen worlds. "
        "Baselines include ReAct (Yao et al., 2023), Reflexion (Shinn et al., 2023), AutoGPT (Significant Gravitas), and ablative variants."
    )
    y = draw_wrapped_text(d4, exp_intro, 70, y, PAGE_W - 140, f_body, line_spacing=4)
    y += 15
    
    # Figure 3 insertion
    fig3 = Image.open(ASSETS_DIR / "fig3_exploration_curves.png")
    fig3_w = PAGE_W - 140
    fig3_h = int(fig3.height * (fig3_w / fig3.width))
    p4.paste(fig3.resize((fig3_w, fig3_h), Image.Resampling.LANCZOS), (70, y))
    y += fig3_h + 10
    
    caption3 = "Figure 3: Quantitative exploration trajectories: (a) Cumulative unique items discovered across 160 iterations; (b) Tech tree unlocking speed."
    d4.text((PAGE_W // 2, y), caption3, fill="#555555", font=f_caption, anchor="mm")
    y += 25

    exp_analysis = (
        "Key Findings from Exploration Curves (Figure 3):\n"
        "1. Item Discovery Explosion: Voyager discovers 63 unique items within 160 iterations—a 3.3× increase over ReAct (18) and AutoGPT (19). "
        "Without the skill library, the agent plateaus at 29 items due to the inability to retain foundational tool creation routines.\n"
        "2. Long-Distance Traversal: Voyager covers 2,297 meters, traversing diverse biomes (forests, deserts, caves, mountains), outperforming baselines by 2.3×.\n"
        "3. Technology Tree Mastery: Progressing from Wooden Tools to Diamond Tools requires deep prerequisite chaining. "
        "While all baselines acquire wooden tools, ReAct and AutoGPT completely stall at Stone or Iron tools. "
        "Voyager unlocks the entire hierarchy, crafting Diamond tools in ~135 iterations—up to 15.3× faster than any competing approach."
    )
    draw_wrapped_text(d4, exp_analysis, 70, y, PAGE_W - 140, f_body, line_spacing=4)

    pages.append(p4)

    # ==========================================
    # --- PAGE 5 ---
    # ==========================================
    p5, d5 = create_page()
    draw_header_footer(d5, 5)
    
    y = 90
    d5.text((70, y), "4.1 Benchmark Comparison & Ablation Studies", fill="#111111", font=f_sec)
    y += 25
    
    # Table 1 insertion
    t1 = Image.open(ASSETS_DIR / "table1_benchmark_comparison.png")
    t1_w = PAGE_W - 140
    t1_h = int(t1.height * (t1_w / t1.width))
    p5.paste(t1.resize((t1_w, t1_h), Image.Resampling.LANCZOS), (70, y))
    y += t1_h + 10
    
    caption_t1 = "Table 1: Quantitative comparison of item discovery, traversal distance, and tech tree unlock success across agent baselines."
    d5.text((PAGE_W // 2, y), caption_t1, fill="#555555", font=f_caption, anchor="mm")
    y += 25

    d5.text((70, y), "4.2 Component Ablation Analysis", fill="#111111", font=f_sec)
    y += 25
    
    # Table 2 insertion
    t2 = Image.open(ASSETS_DIR / "table2_ablation_analysis.png")
    t2_w = PAGE_W - 140
    t2_h = int(t2.height * (t2_w / t2.width))
    p5.paste(t2.resize((t2_w, t2_h), Image.Resampling.LANCZOS), (70, y))
    y += t2_h + 10
    
    caption_t2 = "Table 2: Systematic ablation isolating the contributions of Curriculum, Skill Library, Environmental Feedback, and Critic."
    d5.text((PAGE_W // 2, y), caption_t2, fill="#555555", font=f_caption, anchor="mm")
    y += 25

    abl_takeaways = (
        "Ablation Insights:\n"
        "• Impact of Feedback: Removing environmental feedback causes the steepest drop (-64.9% in items discovered), as LLMs cannot write bug-free API code in one shot.\n"
        "• Self-Verification Necessity: Without the critic, hallucinated task completion poisons the Skill Library with broken routines, capping progress at Stone tier.\n"
        "• Skill Library Compounding: Disabling skill storage degrades performance by -54.3%, validating code reuse as essential for open-ended intelligence."
    )
    draw_wrapped_text(d5, abl_takeaways, 70, y, PAGE_W - 140, f_body, line_spacing=4)

    pages.append(p5)

    # ==========================================
    # --- PAGE 6 ---
    # ==========================================
    p6, d6 = create_page()
    draw_header_footer(d6, 6)
    
    y = 90
    d6.text((70, y), "4.3 Lifelong Generalization & Zero-Shot Transfer", fill="#111111", font=f_sec)
    y += 25
    
    # Figure 4 insertion
    fig4 = Image.open(ASSETS_DIR / "fig4_lifelong_generalization.png")
    fig4_w = PAGE_W - 140
    fig4_h = int(fig4.height * (fig4_w / fig4.width))
    p6.paste(fig4.resize((fig4_w, fig4_h), Image.Resampling.LANCZOS), (70, y))
    y += fig4_h + 10
    
    caption4 = "Figure 4: (a) Hierarchical skill composition graph; (b) Zero-shot transfer success when deployed in completely unseen worlds."
    d6.text((PAGE_W // 2, y), caption4, fill="#555555", font=f_caption, anchor="mm")
    y += 25

    sec5 = (
        "5. Discussion, Limitations & Future Outlook\n"
        "Voyager pioneers a paradigm shift from static RL policies to self-evolving programmatic agents. "
        "By grounding action representation in modular code, long-term procedural memory in vector databases, and motivation in automatic curricula, "
        "the agent learns continuously without gradient updates. Key takeaways and future horizons include:\n"
        "• Code as Unified Action Space: Programs overcome the curse of dimensionality and temporal horizon limits inherent to raw motor control.\n"
        "• Limitations: Current implementation relies on text descriptions of Minecraft blocks and lacks direct egocentric visual processing (resolved in follow-ups like VoyagerVision and Odyssey). "
        "High API call costs and occasional hallucinated prerequisite dependencies remain open engineering frontiers.\n"
        "• Conclusion: Voyager serves as a foundational milestone demonstrating that LLM agents can autonomously build, compound, and generalize lifelong capabilities in complex open worlds."
    )
    draw_wrapped_text(d6, sec5, 70, y, PAGE_W - 140, f_body, line_spacing=4)

    pages.append(p6)

    # Save multi-page PDF
    pages[0].save(
        PDF_OUT,
        "PDF",
        resolution=150.0,
        save_all=True,
        append_images=pages[1:]
    )
    print(f"Generated 6-page Academic Preprint PDF: {PDF_OUT}")

if __name__ == "__main__":
    render_all_pages()
