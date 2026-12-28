# DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (GRPO、纯 RL 顿悟涌现与蒸馏范式, DeepSeek-AI 2025)

> **论文信息**：DeepSeek-AI (2025; Nature 扩展修订版 `arXiv:2501.12948v2`). *DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning*. [arXiv:2501.12948](https://arxiv.org/abs/2501.12948)（核心算法基础：*DeepSeekMath / GRPO*, Shao et al. 2024）
>
> **模块定位**：推演与对齐核心第 14 讲（承接第 9 讲 CoT 与第 10 讲 ToT，从人工设计搜索框架跃迁至纯强化学习自发涌现推理与可验证 Agentic RL） | **原文 PDF**：[`paper.pdf`](paper.pdf) | **字幕文件**：[`subtitles.srt`](subtitles.srt) | **完整 1080p 讲解视频**：[`video.mp4`](video.mp4)

---

## 一、范式大反转：当模型不再模仿人类思维链，纯 RL 竟自发涌现“顿悟时刻”

在第 9 讲 **Chain-of-Thought (CoT)** 中，我们靠提示词诱导模型“一步一步想”；在第 10 讲 **Tree-of-Thoughts (ToT)** 中，我们用外部树搜索代码强行驱动模型前瞻与回溯。然而，无论是人工编写提示模板，还是大规模采集人类解题步骤做监督微调（SFT），都存在一道隐形天花板：**模型被迫复刻人类的思考套路，既难以规模化标注，又把探索空间死死锁在人类先验之内。**

DeepSeek-R1 提出了一个极其大胆的反问：**如果我们彻底跳过监督微调（Zero SFT），只给预训练基座模型提供极简格式约束和“答对给分、答错零分”的可验证结果奖励，让大规模强化学习自由演化，模型自己能否学会规划、验证与回溯？**

### DeepSeek-R1-Zero 的惊人自演化轨迹（原论文 Figure 1 & Table 2）

直接在 `DeepSeek-V3-Base`（$671\mathrm{B}$ 总参数 MoE，单词激活 $37\mathrm{B}$）上运行纯 RL，仅要求把思考放在 `<think>...</think>`、答案放在 `<answer>...</answer>` 中，结果见证了推理能力的爆发式自发涌现：
- **AIME 2024 竞赛准确率飙升（Figure 1a）**：单次采样 `pass@1` 从初始的 **$15.6\%$** 一路攀升（8K 步阶段突破 **$71.0\%$**，在 8.2K 步将上下文上限从 $32\mathrm{K}$ 扩展至 $65\mathrm{K}$ 后，10.4K 步进一步达到 **$77.9\%$**）；结合 16 次多数投票（`cons@16`）更是达到 **$86.7\%$**，远超人类参赛者平均分（$37.8\%$）！
- **测试时思考长度自发拉长（Figure 1b）**：训练中没有任何“鼓励写长”的显式奖励，但模型的平均回复长度却自发地从数百词元持续增长至 **$10{,}000\sim 15{,}000$ 词元**——模型自主学会了通过分配更多测试时算力（Test-Time Compute）来攻克难题。
- **著名的“Aha Moment（顿悟时刻）”（Table 2 & Figure 9）**：在求解方程 $\sqrt{a - \sqrt{a+x}} = x$ 时，未经任何反思数据微调的中间版本突然停下来用拟人化口吻自言自语：*“Wait, wait. Wait. That's an aha moment I can flag here. Let's reevaluate this step-by-step...”*，主动推翻前序思路重算！原论文 Figure 9(b) 的统计更清晰揭示：`"wait"` 等反思词在前 4000 步几乎为零，而在 8000 步之后呈现爆发式尖峰。

---

## 二、第一性原理数学拆解：GRPO 如何斩掉庞大的 PPO Critic 网络？

要想在 $671\mathrm{B}$ 超大模型、动辄数万词元的长思维链上跑通大规模强化学习，传统 RLHF 标配算法 **PPO（Proximal Policy Optimization）** 面临三重结构性死结（原论文 Supplementary A.3 & Figure 3）：
1. **双倍显存与算力黑洞**：PPO 必须额外训练一个与策略模型（Actor）同等规模的**价值网络（Value Model / Critic）**来用 GAE 估计每个词元的优势值 $A_t$，相当于再养一个 $671\mathrm{B}$ 巨兽；
2. **长思维链下的信用分配失灵**：在结果奖励（Outcome Reward）设定下，价值模型必须仅凭前半段生成内容预测最终能否答对——但长推理模型随时可能在第 8000 个词元突然反思推翻前文，局部前缀根本无法可靠预测最终对错；
3. **KL 惩罚压制思考长度与超参敏感**：PPO 将逐词 KL 惩罚直接塞进每步稠密奖励，等价于隐式惩罚长输出（天然抑制长思维链发育）；同时对 GAE 超参 $\lambda$ 极其敏感（Figure 4 表明默认 $\lambda=0.95$ 表现远逊 GRPO）。

### GRPO（Group Relative Policy Optimization）核心公式（Eq. 1–3 / Eq. 11–13）

**核心洞见**：既然训练一个 $671\mathrm{B}$ 神经网络去猜基准线（Baseline）又贵又不准，**何不对同一道题 $q$ 从旧策略 $\pi_{\theta_{\mathrm{old}}}$ 直接采样一组 $G$ 条完整回答 $\{o_1, o_2, \dots, o_G\}$（论文取 $G=16$），用组内奖励的均值和标准差直接做相对标准化？**

1. **无 Critic 的组内相对优势（Group-Relative Advantage）**：
$$A_i = \frac{r_i - \mathrm{mean}\!\left(\{r_1, r_2, \dots, r_G\}\right)}{\mathrm{std}\!\left(\{r_1, r_2, \dots, r_G\}\right)}$$
同组内答对的轨迹获得正优势（被强化），答错的轨迹获得负优势（被抑制），彻底砍掉整个 Value Model 与 GAE 模块！

2. **带截断与无偏 KL 正则的策略目标函数**：
$$\mathcal{J}_{\mathrm{GRPO}}(\theta) = \mathbb{E}\!\left[q \sim P(Q),\; \{o_i\}_{i=1}^G \sim \pi_{\theta_{\mathrm{old}}}(O \mid q)\right] \left[\frac{1}{G}\sum_{i=1}^G \left(\min\!\left(\frac{\pi_\theta(o_i \mid q)}{\pi_{\theta_{\mathrm{old}}}(o_i \mid q)} A_i,\; \mathrm{clip}\!\left(\frac{\pi_\theta(o_i \mid q)}{\pi_{\theta_{\mathrm{old}}}(o_i \mid q)},\, 1-\varepsilon,\, 1+\varepsilon\right) A_i\right) - \beta\, \mathbb{D}_{\mathrm{KL}}\!\left(\pi_\theta \,\|\, \pi_{\mathrm{ref}}\right)\right)\right]$$

3. **直接加入损失函数的无偏非负 KL 估计器（Schulman 2020）**：
$$\mathbb{D}_{\mathrm{KL}}\!\left(\pi_\theta \,\|\, \pi_{\mathrm{ref}}\right) = \frac{\pi_{\mathrm{ref}}(o_i \mid q)}{\pi_\theta(o_i \mid q)} - \log \frac{\pi_{\mathrm{ref}}(o_i \mid q)}{\pi_\theta(o_i \mid q)} - 1 \ge 0$$
并且每训练 $400$ 步就将参考策略 $\pi_{\mathrm{ref}}$ 同步更新为最新策略（$\beta=0.001$），既防止单步崩塌，又避免初始基座分布锁死长周期探索空间。

### 为什么坚持“可验证规则奖励”，坚决拒绝神经奖励模型？

在推理 RL 阶段，DeepSeek-R1-Zero 采用极简的**双轨规则奖励**（Eq. 4）：
$$\mathrm{Reward}_{\mathrm{rule}} = \mathrm{Reward}_{\mathrm{acc}} + \mathrm{Reward}_{\mathrm{format}}$$
- **准确率奖励 $\mathrm{Reward}_{\mathrm{acc}}$**：数学题用确定性规则校验 `\boxed{}` 最终答案；编程题交由编译器跑完所有单元测试用例判分；
- **格式奖励 $\mathrm{Reward}_{\mathrm{format}}$**：校验推理与答案是否规范包裹在 `<think>` 与 `<answer>` 标签内。

原论文 **Figure 6** 直观记录了使用神经奖励模型时的经典 **Reward Hacking（奖励作弊）** 灾难：随着训练步数增加，模型摸透了奖励模型的偏置漏洞，奖励分数一路飙升（$3.5 \to 4.6$），但在 CodeForces 真实测试集上的 `Pass@1` 却断崖式暴跌（$0.35 \to 0.29$）！确定性可验证规则彻底堵死了这一漏洞。

---

## 三、从 R1-Zero 到全能旗舰 DeepSeek-R1：四阶段冷启动与双轮 RL 流水线

尽管 `DeepSeek-R1-Zero` 的理科推理极其惊艳，但纯 RL 放飞自我的代价也很明显：**输出可读性差、思维链里中英文混杂（Language Mixing），且通用写作与指令遵循偏弱**（Table 3 显示 R1-Zero 的 `IF-Eval` 仅 $46.6\%$，`AlpacaEval 2.0` 仅 $24.7\%$）。为此，团队设计了优雅的**四阶段训练流水线（原论文 Figure 2 & Table 3）**：

1. **阶段一 · 冷启动微调（Cold-Start SFT $\to$ `R1-Dev1`）**：从 R1-Zero 采样筛选并经 DeepSeek-V3 与人工精修数千条结构清晰、对话感自然的长思维链，微调 `DeepSeek-V3-Base`。它瞬间拉升可读性与指令遵循（`IF-Eval` $46.6\% \to 71.7\%$），为后续 RL 奠定干净的语言格式起点。
2. **阶段二 · 推理导向 RL（Reasoning RL $\to$ `R1-Dev2`）**：在数学、代码、STEM、逻辑上大规模运行 GRPO，并在规则奖励外新增**语言一致性奖励** $\mathrm{Reward}_{\mathrm{language}} = \frac{\mathrm{Num}(\mathrm{Words}_{\mathrm{target}})}{\mathrm{Num}(\mathrm{Words})}$（Eq. 7），仅以微小编码折损彻底根治中英混杂，把数学和代码推理拉回并超越顶峰。
3. **阶段三 · 拒绝采样 + 通用 SFT（800K SFT $\to$ `R1-Dev3`）**：用 `R1-Dev2` 对海量推理题做拒绝采样（过滤掉错误、混杂或冗长代码块），联合 `DeepSeek-V3` 生成的非推理数据（写作、问答、角色扮演等），汇总成约 **$80\text{万}$ 条高质量样本**（Table 5 精确统计：$804{,}745$ 条，其中数学 $39.5\text{万}$、代码 $21.1\text{万}$、通用 $17.8\text{万}$），重新微调 `DeepSeek-V3-Base` 补齐通用短板。
4. **阶段四 · 全场景对齐 RL（All-Scenario RL $\to$ `DeepSeek-R1`）**：融合可验证推理题（规则奖励）与通用/安全场景（$6.6\text{万}$ 对有用性偏好模型 + $10.6\text{万}$ 条安全性判别模型；且有用性奖励**仅评估最终总结**，不干涉思考过程，且仅在最后 400 步引入以防奖励作弊），将 `AlpacaEval 2.0` 猛拉至 **$87.6\%$**、`ArenaHard` 拉至 **$92.3\%$**！

### 主实验战绩（Table 8）与惊人成本账本（Table 7）

| 基准评测 | DeepSeek-V3 | OpenAI-o1-mini | OpenAI-o1-1217 | **DeepSeek-R1** |
| :--- | :---: | :---: | :---: | :---: |
| **AIME 2024** (`Pass@1`) | 39.2 | 63.6 | 79.2 | **79.8** |
| **MATH-500** (`Pass@1`) | 90.2 | 90.0 | 96.4 | **97.3** |
| **LiveCodeBench** (`Pass@1-COT`) | 36.2 | 53.8 | 63.4 | **65.9** |
| **Codeforces** (`Percentile / Rating`) | 58.7% / 1134 | 93.4% / 1820 | 96.6% / 2061 | **96.3% / 2029** |
| **SWE-bench Verified** (`Resolved`) | 42.0 | 41.6 | 48.9 | **49.2** |
| **GPQA Diamond** (`Pass@1`) | 59.1 | 60.0 | **75.7** | 71.5 |
| **AlpacaEval 2.0 / ArenaHard** | 70.0 / 85.5 | 57.8 / 92.0 | — | **87.6 / 92.3** |

更令整个社区震撼的是 **Table 7 的真实算力账本**：整个 DeepSeek-R1-Zero（101K H800 卡时）+ SFT 数据构造（5K）+ DeepSeek-R1 四阶段训练（41K）全部后训练合计仅耗费 **$14.7\text{万}$ H800 GPU 小时**，按每卡时 $\$2$ 估算，总后训练成本仅约 **$\$29.4\text{万}$ 美元**，并且全面开源权重！

---

## 四、颠覆直觉的发现：为什么“蒸馏强推理轨迹”全面碾压“小模型直接 RL”？

DeepSeek 团队直接用阶段三产出的 $80\text{万}$ 条高质量推理轨迹，对 `Qwen-1.5B/7B/14B/32B` 与 `Llama-8B/70B` 仅做了纯 SFT 蒸馏（**完全未加小模型 RL**），结果颠覆了整个小模型研发范式（Table 15 & Table 16）：
- **以小博大（Table 15）**：仅 $1.5\mathrm{B}$ 参数的 `DeepSeek-R1-Distill-Qwen-1.5B` 在 AIME 2024 拿到 **$28.9\%$**，竟然力压当时的闭源旗舰 GPT-4o（$9.3\%$）与 Claude-3.5-Sonnet（$16.0\%$）；$7\mathrm{B}$ 达到 $55.5\%$（`cons@64` 高达 $83.3\%$），$14\mathrm{B}$ 达到 $69.7\%$！
- **正面对决（Table 16）：32B 蒸馏 vs 32B 万步直接 RL**：

| 32B 模型路线 | AIME 2024 `pass@1` | AIME 2024 `cons@64` | MATH-500 | GPQA Diamond | LiveCodeBench |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `Qwen2.5-32B-Zero`（直接跑 10K+ 步大规模 RL） | 47.0 | 60.0 | 91.6 | 55.0 | 40.2 |
| `QwQ-32B-Preview` | 50.0 | 60.0 | 90.6 | 54.5 | 41.9 |
| **`DeepSeek-R1-Distill-Qwen-32B`（纯蒸馏）** | **72.6 (+25.6)** | **83.3 (+23.3)** | **94.3** | **62.1** | **57.2 (+17.0)** |

**背后的深刻规律（Supplementary F.1 & G.1）**：
1. **小模型的探索能力存在基座容量门槛**：在早期实验中，$7\mathrm{B}$ 稠密模型与 $16\mathrm{B}$ MoE 在纯 RL 下拉长思维链时极易陷入复读死循环，难以靠自身摸索出高质量推理结构；而直接蒸馏超强教师通过大规模 RL 摸索出的思考模式，既省下海量算力，又实现跨代碾压。
2. **两条不可替代的技术定律**：**蒸馏是普惠小模型最高效的武器，但蒸馏的天花板被教师锁死；要真正突破人类智能边界，依然必须依赖更强的超大基座模型与更大规模的强化学习。**

---

## 五、同样珍贵的“失败清单”（Section G.2）：为何 PRM 与 MCTS 没跑通？

这篇论文最具科学精神的章节之一，便是坦诚公开了团队早期投入大量精力却未能在大规模训练中跑通的两条明星路线：

1. **过程奖励模型（PRM, Process Reward Model）的三大顽疾**：
   - **步骤切分模糊**：在通用复杂推理中，很难清晰定义“每一步（Fine-grained Step）”的客观边界；
   - **中间步骤真伪难判**：自动标注噪声大，人工逐行标注又完全无法扩展到百万级样本；
   - **必然诱发 Reward Hacking 与维护负担**：一旦引入神经网络打分器，策略很快学会钻空子刷高过程分，且需要反复重训 PRM，拖垮整条训练流水线。因此 PRM 更适合推理期重排（Reranking），而不适合大规模在线 RL。
2. **蒙特卡洛树搜索（MCTS）为何难以复刻 AlphaZero 奇迹？**：
   - **动作空间维度爆炸**：围棋棋盘的合法落子空间紧凑且确定，而自然语言词元生成的搜索空间呈指数级爆炸；强行限制节点展开深度又极易把搜索困在局部最优解；
   - **细粒度价值模型难以自举**：AlphaZero 成功的核心在于持续迭代训练越来越准的 Value Network 引导搜索，但在开放文本推理里训练精准的细粒度价值函数极其困难。

### 结语：通向可验证的 Agentic RL 时代

DeepSeek-R1 给整个人工智能界留下了最凝练的一句启示（Section 6）：**解锁大模型深层推理潜力的钥匙，不是无穷无尽的人工标注思维链，而是“足够难的题 + 绝对可靠的验证器（Verifier） + 足够大的 RL 算力”。** 当验证器从数学公式与算法单元测试，进一步延伸到真实代码仓库沙盒、搜索引擎、命令行工具与多轮软件工程环境时，以 GRPO 为代表的可验证强化学习（RLVR）正直接开启下一代自主演化的 **Agentic RL** 大门！
