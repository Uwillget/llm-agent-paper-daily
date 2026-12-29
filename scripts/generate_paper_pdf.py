#!/usr/bin/env python3
"""
Generate an authentic academic preprint PDF for Episode 015:
"Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters"
(Snell et al., 2024, arXiv:2408.03314).
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/antigravity/Uwillget/llm-agent-paper-daily")
ISSUE_DIR = ROOT / "papers/015-scaling-test-time-compute"
ASSETS_DIR = ISSUE_DIR / "build/assets"
PDF_OUT = ISSUE_DIR / "paper.pdf"

FONT_REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FONT_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

# Page layout: A4 at 150 DPI = 1240 x 1754 px
PAGE_W = 1240
PAGE_H = 1754

def get_font(size: int, bold: bool = False):
    p = FONT_BOLD if bold else FONT_REG
    return ImageFont.truetype(p, size)

def create_page():
    img = Image.new("RGB", (PAGE_W, PAGE_H), "#FFFFFF")
    draw = ImageDraw.Draw(img)
    return img, draw

def draw_header_footer(draw, page_num, total_pages=7):
    f_meta = get_font(12, bold=False)
    draw.text((70, 45), "arXiv:2408.03314v1 [cs.LG] 6 Aug 2024", fill="#555555", font=f_meta)
    draw.text((PAGE_W - 240, 45), "ICLR 2025 Spotlight", fill="#555555", font=f_meta)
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
    
    # --- PAGE 1 ---
    p1, d1 = create_page()
    draw_header_footer(d1, 1)
    
    f_title = get_font(23, bold=True)
    f_author = get_font(13, bold=False)
    f_sec = get_font(15, bold=True)
    f_body = get_font(11, bold=False)
    f_body_bold = get_font(11, bold=True)
    f_caption = get_font(10, bold=False)
    
    title_text = "Scaling LLM Test-Time Compute Optimally can be\nMore Effective than Scaling Model Parameters"
    d1.text((PAGE_W // 2, 115), title_text, fill="#111111", font=f_title, anchor="mm", align="center")
    
    authors = "Charlie Snell* 1,2      Jaehoon Lee 2      Kelvin Xu 2      Aviral Kumar 2\n1 UC Berkeley     2 Google DeepMind"
    d1.text((PAGE_W // 2, 175), authors, fill="#333333", font=f_author, anchor="mm", align="center")
    
    # Abstract box
    d1.rectangle([(120, 215), (PAGE_W - 120, 365)], fill="#F8F9FA", outline="#D0D7DE", width=1)
    d1.text((PAGE_W // 2, 235), "Abstract", fill="#111111", font=get_font(13, bold=True), anchor="mm")
    abstract_text = (
        "Enabling large language models (LLMs) to examine alternative hypotheses and perform deliberate reasoning at test-time "
        "is critical for scaling performance beyond the diminishing returns of pretraining data. In this paper, we study the "
        "scaling properties of test-time compute across two distinct foundational mechanisms: (1) searching against process-based "
        "verifier reward models (PRMs), and (2) updating the model's proposal distribution adaptively conditioned on the prompt "
        "and previous attempts via sequential revision. We find that the optimal allocation between search and sequential revisions "
        "critically depends on task difficulty. On challenging problems, test-time compute can achieve over 4x efficiency gains "
        "compared to scaling pretraining parameters, and enables a smaller model to outperform a 14x larger model under equivalent FLOPs."
    )
    draw_wrapped_text(d1, abstract_text, 140, 255, PAGE_W - 280, f_body, line_spacing=4)
    
    # Section 1: Introduction
    y_sec1 = 385
    d1.text((70, y_sec1), "1. Introduction", fill="#111111", font=f_sec)
    intro_p1 = (
        "Scaling large language models along parameters and pretraining tokens has yielded remarkable general capabilities. "
        "However, as high-quality human text is increasingly exhausted, pretraining scaling laws exhibit diminishing marginal returns. "
        "A promising frontier for continued capability scaling is test-time compute: allowing models to spend adaptive computational budget "
        "per problem during inference, exploring alternative solution paths, evaluating partial states, and revising previous errors."
    )
    y_cur = draw_wrapped_text(d1, intro_p1, 70, y_sec1 + 25, PAGE_W - 140, f_body, line_spacing=3)
    
    # Embed Fig 1
    fig1 = Image.open(ASSETS_DIR / "fig1_summary_scaling.png")
    # scale fig1 to width ~1080
    w_target = PAGE_W - 160
    h_target = int(fig1.height * (w_target / fig1.width))
    fig1_resized = fig1.resize((w_target, h_target), Image.Resampling.LANCZOS)
    p1.paste(fig1_resized, (80, y_cur + 20))
    
    d1.text((80, y_cur + 25 + h_target), "Figure 1: Test-Time Compute Scaling vs. Parameter Scaling.", fill="#111111", font=f_body_bold)
    cap1 = "Left: Test-time compute provides >4x efficiency gain on challenging tasks compared to pretraining scaling. Right: Under equivalent total FLOPs, test-time search allows a smaller base model to outperform a 14x larger model on MATH."
    draw_wrapped_text(d1, cap1, 80, y_cur + 43 + h_target, w_target, f_caption)
    
    pages.append(p1)
    
    # --- PAGE 2 ---
    p2, d2 = create_page()
    draw_header_footer(d2, 2)
    
    d2.text((70, 85), "2. Problem Formulation and Search Mechanisms", fill="#f_sec" if False else "#111111", font=f_sec)
    sec2_text = (
        "We formalize test-time compute under two complementary components: a Proposer distribution P(y | x) that generates candidate "
        "solutions, and a Verifier (or Process Reward Model, PRM) V(y, x) in [0, 1] that evaluates the correctness of partial or complete steps. "
        "We evaluate on the MATH benchmark partitioned into five difficulty bins based on base model pass@1: Easy, Medium-Easy, Medium, Medium-Hard, and Hard."
    )
    y_cur = draw_wrapped_text(d2, sec2_text, 70, 115, PAGE_W - 140, f_body, line_spacing=3)
    
    # Embed Fig 2
    fig2 = Image.open(ASSETS_DIR / "fig2_search_methods.png")
    w_target = PAGE_W - 160
    h_target = int(fig2.height * (w_target / fig2.width))
    fig2_resized = fig2.resize((w_target, h_target), Image.Resampling.LANCZOS)
    p2.paste(fig2_resized, (80, y_cur + 25))
    
    d2.text((80, y_cur + 30 + h_target), "Figure 2: Overview of Test-Time Search Algorithms.", fill="#111111", font=f_body_bold)
    cap2 = "Comparison of three primary search algorithms against a PRM: (a) Best-of-N parallel sampling with PRM reranking; (b) Beam Search with beam size M exploring partial step expansions; (c) Lookahead Search with lookahead horizon k evaluating future potential before commit."
    y_cur = draw_wrapped_text(d2, cap2, 80, y_cur + 48 + h_target, w_target, f_caption)
    
    d2.text((70, y_cur + 25), "2.1 Comparison of Search Algorithms", fill="#111111", font=get_font(13, bold=True))
    alg_text = (
        "While Beam Search and Lookahead Search allow finer step-level guidance, their effectiveness is fundamentally bounded "
        "by PRM accuracy. When the search depth grows, reward hacking causes beam search to degenerate on easier tasks, making "
        "parallel Best-of-N often competitive or superior in low-to-medium budget regimes."
    )
    draw_wrapped_text(d2, alg_text, 70, y_cur + 50, PAGE_W - 140, f_body, line_spacing=3)
    
    pages.append(p2)
    
    # --- PAGE 3 ---
    p3, d3 = create_page()
    draw_header_footer(d3, 3)
    
    d3.text((70, 85), "3. Verifier-Guided Search & Difficulty-Dependent Scaling", fill="#111111", font=f_sec)
    sec3_text = (
        "Process Reward Models (PRMs) provide dense step-level supervision. However, our empirical findings reveal a striking dichotomy: "
        "the utility of PRM search is strictly conditioned on question difficulty. On easy questions, extensive search leads to reward hacking, "
        "where imperfect PRMs select false positive paths with high verifier confidence. On hard questions, PRM search unlocks substantial gains."
    )
    y_cur = draw_wrapped_text(d3, sec3_text, 70, 115, PAGE_W - 140, f_body, line_spacing=3)
    
    # Embed Fig 3
    fig3 = Image.open(ASSETS_DIR / "fig3_prm_search_difficulty.png")
    w_target = PAGE_W - 160
    h_target = int(fig3.height * (w_target / fig3.width))
    fig3_resized = fig3.resize((w_target, h_target), Image.Resampling.LANCZOS)
    p3.paste(fig3_resized, (80, y_cur + 25))
    
    d3.text((80, y_cur + 30 + h_target), "Figure 3: Search Performance vs. Verifier Quality and Question Difficulty.", fill="#111111", font=f_body_bold)
    cap3 = "Left: Accuracy vs. sample budget N under learned PRM vs. Oracle verifier. Right: Accuracy breakdown across difficulty bins. On easy bins (1-2), PRM search saturates early due to reward hacking. On hard bins (4-5), search substantially improves coverage and success rate."
    y_cur = draw_wrapped_text(d3, cap3, 80, y_cur + 48 + h_target, w_target, f_caption)
    
    pages.append(p3)
    
    # --- PAGE 4 ---
    p4, d4 = create_page()
    draw_header_footer(d4, 4)
    
    d4.text((70, 85), "4. Modifying the Proposal Distribution via Sequential Revisions", fill="#111111", font=f_sec)
    sec4_text = (
        "Rather than relying solely on a fixed proposer and searching with a verifier, an alternative mechanism is to update the proposal "
        "distribution conditioned on prior attempts: P(y_t | x, y_1, ..., y_{t-1}). We fine-tune the model on revision chains where incorrect "
        "intermediate attempts are diagnosed and iteratively corrected."
    )
    y_cur = draw_wrapped_text(d4, sec4_text, 70, 115, PAGE_W - 140, f_body, line_spacing=3)
    
    # Embed Fig 5
    fig5 = Image.open(ASSETS_DIR / "fig5_proposal_revisions.png")
    w_target = PAGE_W - 160
    h_target = int(fig5.height * (w_target / fig5.width))
    fig5_resized = fig5.resize((w_target, h_target), Image.Resampling.LANCZOS)
    p4.paste(fig5_resized, (80, y_cur + 25))
    
    d4.text((80, y_cur + 30 + h_target), "Figure 4: Parallel Sampling vs. Sequential Iterative Revisions.", fill="#111111", font=f_body_bold)
    cap4 = "Top: Standard parallel sampling samples i.i.d. trajectories from the base proposer. Bottom: Sequential revision updates the conditioning context with previous failed attempts, prompting the model to identify errors, back off, and synthesize new hypotheses."
    y_cur = draw_wrapped_text(d4, cap4, 80, y_cur + 48 + h_target, w_target, f_caption)
    
    pages.append(p4)
    
    # --- PAGE 5 ---
    p5, d5 = create_page()
    draw_header_footer(d5, 5)
    
    d5.text((70, 85), "5. Compute-Optimal Test-Time Allocation Strategy", fill="#111111", font=f_sec)
    sec5_text = (
        "Given a total test-time compute budget C, how should one balance parallel search (Best-of-N / Beam) and sequential revisions? "
        "Our experiments show that the optimal allocation strategy strongly shifts as a function of question difficulty. For easy questions, "
        "minimal search suffices. For medium problems, parallel PRM search dominates. For hard problems, sequential revisions combined with search yield the highest accuracy."
    )
    y_cur = draw_wrapped_text(d5, sec5_text, 70, 115, PAGE_W - 140, f_body, line_spacing=3)
    
    # Embed Fig 7
    fig7 = Image.open(ASSETS_DIR / "fig7_sequential_parallel_tradeoff.png")
    w_target = PAGE_W - 160
    h_target = int(fig7.height * (w_target / fig7.width))
    fig7_resized = fig7.resize((w_target, h_target), Image.Resampling.LANCZOS)
    p5.paste(fig7_resized, (80, y_cur + 25))
    
    d5.text((80, y_cur + 30 + h_target), "Figure 5: Tradeoff between Sequential Revisions and Parallel Search.", fill="#111111", font=f_body_bold)
    cap5 = "Left: Total accuracy across varying revision lengths and sample budgets N in {16, 64, 128}. Right: Breakdown across difficulty bins. Sequential revisions provide highest marginal gains on harder problem categories where single-pass parallel search saturates."
    y_cur = draw_wrapped_text(d5, cap5, 80, y_cur + 48 + h_target, w_target, f_caption)
    
    pages.append(p5)
    
    # --- PAGE 6 ---
    p6, d6 = create_page()
    draw_header_footer(d6, 6)
    
    d6.text((70, 85), "6. Pretraining FLOPs vs. Test-Time Compute: Equivalence Analysis", fill="#111111", font=f_sec)
    sec6_text = (
        "To rigorously compare pretraining parameter scaling against test-time compute scaling, we introduce a FLOPs equivalence formulation. "
        "Let X denote the additional pretraining FLOPs to train a larger model (X = 6 * N_param * D_tokens), and let Y denote the inference FLOPs "
        "expended by a smaller model across test problems (Y = 2 * N_param * D_infer). When test queries are moderate or low, the exchange rate heavily favors test-time compute."
    )
    y_cur = draw_wrapped_text(d6, sec6_text, 70, 115, PAGE_W - 140, f_body, line_spacing=3)
    
    # Embed Fig 9
    fig9 = Image.open(ASSETS_DIR / "fig9_flops_matched_14x.png")
    w_target = PAGE_W - 160
    h_target = int(fig9.height * (w_target / fig9.width))
    fig9_resized = fig9.resize((w_target, h_target), Image.Resampling.LANCZOS)
    p6.paste(fig9_resized, (80, y_cur + 25))
    
    d6.text((80, y_cur + 30 + h_target), "Figure 6: FLOPs-Matched Comparison: Smaller Model with Test-Time Compute vs. 14x Model.", fill="#111111", font=f_body_bold)
    cap6 = "Left: A smaller base model equipped with optimal test-time search matches and exceeds the accuracy of a 14x larger model on MATH. Right: Analysis of FLOPs exchange rate R = Pretrain_Cost / Inference_Cost under low-to-medium query volume."
    y_cur = draw_wrapped_text(d6, cap6, 80, y_cur + 48 + h_target, w_target, f_caption)
    
    pages.append(p6)
    
    # --- PAGE 7 ---
    p7, d7 = create_page()
    draw_header_footer(d7, 7)
    
    d7.text((70, 85), "7. Discussion and Future Directions", fill="#111111", font=f_sec)
    sec7_text = (
        "The findings of Snell et al. (2024) provide foundational theoretical and empirical underpinning for the modern test-time compute paradigm "
        "(such as OpenAI o1/o3 and DeepSeek-R1). Several key lessons emerge:\n\n"
        "1. Test-Time Scaling as the Second Growth Curve: As pretraining text reaches human frontiers, investing FLOPs at inference time provides "
        "a viable and theoretically sound avenue for continuing intelligence scaling.\n\n"
        "2. The Bottleneck of Verifiers: Pure search is strictly bounded by verifier quality. Without robust, generalization-capable PRMs or verifiable "
        "rule environments (e.g. code sandboxes, symbolic math checkers), search suffers from catastrophic reward hacking.\n\n"
        "3. Convergence of Search and RL: Rather than running external beam search at inference time, modern systems (such as DeepSeek-R1 and o1) "
        "internalize search, backtracking, and self-correction directly into the autoregressive weights via reinforcement learning (GRPO / PPO)."
    )
    y_cur = draw_wrapped_text(d7, sec7_text, 70, 115, PAGE_W - 140, f_body, line_spacing=4)
    
    d7.text((70, y_cur + 30), "References", fill="#111111", font=get_font(13, bold=True))
    refs = [
        "[1] Snell, C., Lee, J., Xu, K., & Kumar, A. (2024). Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters. arXiv:2408.03314.",
        "[2] Lightman, H., et al. (2023). Let's Verify Step by Step. arXiv:2305.20050.",
        "[3] Wei, J., et al. (2022). Chain-of-Thought Prompting Elicits Reasoning in Large Language Models. NeurIPS 2022.",
        "[4] Yao, S., et al. (2023). Tree of Thoughts: Deliberate Problem Solving with Large Language Models. NeurIPS 2023.",
        "[5] DeepSeek-AI. (2025). DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning. arXiv:2501.12948.",
        "[6] Hoffmann, J., et al. (2022). Training Compute-Optimal Large Language Models. NeurIPS 2022."
    ]
    ref_y = y_cur + 55
    for ref in refs:
        ref_y = draw_wrapped_text(d7, ref, 70, ref_y, PAGE_W - 140, get_font(10, bold=False), fill="#444444", line_spacing=3) + 4
        
    pages.append(p7)
    
    # Save as PDF
    pages[0].save(
        str(PDF_OUT),
        "PDF",
        resolution=150.0,
        save_all=True,
        append_images=pages[1:],
    )
    print(f"Successfully generated {PDF_OUT} ({len(pages)} pages, {PDF_OUT.stat().st_size / 1024 / 1024:.2f} MB)")

if __name__ == "__main__":
    render_all_pages()
