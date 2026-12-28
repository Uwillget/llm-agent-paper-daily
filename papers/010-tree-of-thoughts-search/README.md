# Tree of Thoughts: Deliberate Problem Solving with Large Language Models (思维树搜索、System 2 规划与回溯推理, NeurIPS 2023)

> **论文信息**：Shunyu Yao, Dian Yu, Jeffrey Zhao, Izhak Shafran, Thomas L. Griffiths, Yuan Cao, Karthik Narasimhan (Princeton University & Google DeepMind, NeurIPS 2023). *Tree of Thoughts: Deliberate Problem Solving with Large Language Models*. [arXiv:2305.10601](https://arxiv.org/abs/2305.10601)
>
> **模块定位**：LLM 与 Agent 核心论文精读第 10 讲（从线性思维链迈向刻意树搜索、前瞻评估与回溯机制） | **原文 PDF**：[`paper.pdf`](paper.pdf) | **字幕文件**：[`subtitles.srt`](subtitles.srt) | **完整 1080p 讲解视频**：[`video.mp4`](video.mp4)

---

## 一、核心动机：为什么 CoT 依然会一头撞进死胡同？（System 1 vs System 2）

尽管大语言模型通过 **Chain-of-Thought（CoT）** 与 **Self-Consistency（CoT-SC）** 在多步推理上取得了显著突破，但其底层生成范式依然被锁死在**词元级、从左到右的单向自回归解码**之中：

$$p_\theta(x) = \prod_{i=1}^n p_\theta\bigl(x[i] \mid x[1\dots i-1]\bigr)$$

借用诺贝尔奖得主丹尼尔·卡尼曼（Daniel Kahneman）的认知心理学**双过程理论（Dual Process Theory）**：
- **System 1（快思考 / 联想直觉）**：快速、自动、无意识的逐词生成，对应 IO 与标准 CoT。它存在两大结构性缺陷：
  1. **局部无分叉探索**：在单条思维链内部，模型只能顺着已生成的局部决策一条路走到黑，无法在同一节点展开多种候选路径；
  2. **全局无前瞻（Lookahead）与回溯（Backtracking）**：一旦早期步骤选错，后续所有算力都耗费在无法挽回的死路上。正如论文 **Figure 3(b)** 在 24 点游戏中的误差分析所示，**约 $60\%$ 的 GPT-4 CoT 样本在生成第一步（仅仅前三个词，如 `4 + 9`）时就已经注定失败！**
- **System 2（慢思考 / 刻意规划）**：回归 1950 年代 Newell、Shaw 与 Simon 提出的符号主义启发式搜索范式——将问题求解形式化为**组合状态空间中的树搜索**。**Tree of Thoughts（ToT）** 正是用语言模型搭建 System 2 推理引擎的通用框架（原文 **Figure 1** 展示了 IO $\to$ CoT $\to$ CoT-SC $\to$ ToT 的完整范式演进）。

---

## 二、ToT 四轴形式化框架（The 4-Axis Mathematical Framework）

在 ToT 框架中，推理过程被建模为一棵状态搜索树：每个节点代表一个**部分解状态** $s = [x, z_{1\dots i}]$，由原始问题输入 $x$ 与迄今生成的中间思维序列 $z_{1\dots i}$ 构成。实例化任意任务的 ToT 只需沿着**四个正交设计轴**作答：

### 1. 思维分解（Thought Decomposition）
思维步骤 $z_i$ 并非单个词元，而是具备语义完整性的中间步骤（原文 **Table 1**）。粒度设计遵循双向权衡原则：
- 必须**足够小**，让语言模型能在当前上下文生成多样且高质量的候选（直接生成整本书粒度过大）；
- 必须**足够大**，让语言模型能清晰判断该中间态距离终解的前景（单个 Token 粒度过小，无法估值）。
- 实例：24 点为**一行中间算式**（共 3 步），创意写作为**一段构思大纲**（共 1 步），$5\times 5$ 迷你填字为**一个填入单词**（5–10 步）。

### 2. 思维生成器 $G(p_\theta, s, k)$（Thought Generator）
给定当前状态 $s = [x, z_{1\dots i}]$，生成 $k$ 个下一步候选思维，支持两种互补策略：
- **策略 (a) 独立采样（Sample）**：从 CoT 提示独立同分布采样 $k$ 次，
  $$z^{(j)} \sim p_\theta^{\mathrm{CoT}}(z_{i+1} \mid s), \quad j = 1, \dots, k$$
  适合语义空间广阔、开放度高的任务（如创意写作大纲），天然保证候选多样性。
- **策略 (b) 上下文提议（Propose）**：在单次前向中顺序提议 $k$ 个候选，
  $$\bigl[z^{(1)}, \dots, z^{(k)}\bigr] \sim p_\theta^{\mathrm{propose}}\!\left(z_{i+1}^{(1\dots k)} \mid s\right)$$
  适合动作空间受限的任务（如 24 点剩余数字组合、填字线索），同上下文枚举可有效避免候选重复。

### 3. 状态评估器 $V(p_\theta, S)$（State Evaluator）
传统树搜索的启发式函数要么靠人工规则硬编码（如深蓝 DeepBlue），要么靠海量数据训练专用价值网络（如 AlphaGo）。ToT 开创了**第三条路径**：直接让语言模型自身通过自然语言前瞻推演与常识校验给出启发式估值，包含两种模式：
- **模式 (a) 独立打分（Value）**：
  $$V(p_\theta, S)(s) \sim p_\theta^{\mathrm{value}}(v \mid s), \quad \forall s \in S$$
  对每个状态独立输出标量分数或三档离散判定（如 `sure / maybe / impossible`），通过少量前瞻推演提拔高潜力状态，并借常识迅速剪除明显死局（如数字 `10 13 13` 过大无法凑出 24，或字母约束 `tm_s_` 找不到英文词）。
- **模式 (b) 集体投票（Vote）**：
  $$V(p_\theta, S)(s) = \mathbb{1}[s = s^*], \quad s^* \sim p_\theta^{\mathrm{vote}}(s^* \mid S)$$
  当绝对质量难以量化（例如文章连贯性）时，将候选集合 $S$ 放入同一提示中两两/集体对比，以多次采样投票选出最优状态 $s^*$，等价于“步骤级的自洽性投票”。

### 4. 搜索算法（Search Algorithm，Algorithm 1 & 2）
- **广度优先搜索 ToT-BFS（Algorithm 1）**：每层从扩展集合 $S'_t = \{[s, z] \mid s \in S_{t-1},\, z \in G(p_\theta, s, k)\}$ 中保留总价值最高的 $b$ 个状态（束宽 $b$）：
  $$S_t \leftarrow \arg\max_{S \subset S'_t,\, |S| = b} \sum_{s \in S} V_t(s)$$
  适用于深度较浅（$T \le 3$）的任务（Game of 24、Creative Writing）。
- **深度优先搜索 ToT-DFS（Algorithm 2）**：按候选置信度排序优先向深处推进，直至到达终点 $t > T$ 或状态评估跌破剪枝阈值 $V(p_\theta, \{s'\})(s) \le v_{\mathrm{th}}$；触发剪枝后立即舍弃整棵子树并**回溯（Backtrack）**到父节点尝试次优分支，适用于深度较大且约束强耦合的组合难题（$5\times 5$ Mini Crosswords）。

---

## 三、三大基准实验与核心实证突破（基于 GPT-4）

| 任务基准 | 思维粒度与深度 | 生成器 / 评估器 | 搜索算法 | IO 基线 | CoT 基线 | **ToT 成果** | 关键洞察 |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| **Game of 24**（100 道高难算题） | 中间算式（3 步） | Propose / Value (`sure/maybe/impossible`) | BFS ($b=5$) | $7.3\%$ | $4.0\%$（CoT-SC $9.0\%$） | **$74\%$**（$b=1$ 亦达 $45\%$） | 远超 Best-of-100 CoT 神谕上限（$49\%$）；CoT 约 $60\%$ 败在第一步 |
| **Creative Writing**（100 组四随机句） | 写作大纲（1 步，总深 2） | Sample ($k=5$) / Vote ($5$ 票) | BFS ($b=1$) | $6.19$ 分 | $6.93$ 分 | **$7.56$ 分**（+Refine **$7.91$**） | 人类盲评 **41 胜 vs 21 负**（38 平）；集体投票挑出全局统一隐喻 |
| **5×5 Mini Crosswords**（20 盘填字） | 单个填词（5–10 步） | Propose（5 次置信聚合）/ 逐线索 Value 剪枝 | DFS（限 100 步） | 词 $14\%$ / 盘 $0\%$ | 词 $15.6\%$ / 盘 $1\%$ | **词 $60\%$ / 盘 $20\%$**（+best state **词 $67.5\%$ / 盘 $35\%$**） | 去掉剪枝 `-prune` 盘降为 $5\%$；去掉回溯 `-backtrack` 词暴跌至 $20\%$ |

### 逐项拆解核心实验发现
1. **Game of 24（原文 Figure 2、Table 2、Figure 3）**：
   - 在 4nums.com 人类耗时最长的 901–1000 号难题上，CoT（$4.0\%$）甚至不如直接 IO（$7.3\%$），即使采样 100 次取多数票（CoT-SC）也仅 $9.0\%$；即使引入真值错误反馈循环反思 10 轮（IO + Refine）也只有 $27\%$。
   - ToT 在每步先用 Propose 列出合理下一步，再以 Value Prompt 采样 3 次做 `sure / maybe / impossible` 剪枝、保留前 $b=5$ 个节点。仅 $b=1$ 就飙升到 $45\%$，$b=5$ 达到 **$74\%$**，用不到 70 个访问节点就大幅碾压采样 100 条独立链的 CoT 神谕（$49\%$）。
2. **Creative Writing（原文 Figure 4、Figure 5）**：
   - 输入 4 个毫无关联的随机句子，要求写成 4 段连贯短文且每段末句恰好对应这 4 句话。ToT 在大纲层独立采样 5 个构思并集体投票 5 次——例如 Figure 4 中 Plan 1 只是生硬拼凑四个场景（$0/5$ 票），而 Plan 2 用“一本反常规的自我成长指南”统领全篇隐喻（$3/5$ 票胜出）——随后在正文层再采样 5 篇并投票，证明 ToT 同样适用于无唯一标准答案的开放创造任务。
3. **5×5 Mini Crosswords（原文 Figure 6、Table 3）**：
   - 5 条横向与 5 条纵向线索两两交叉形成 25 格强约束网格。ToT 将已填词实时翻译为剩余线索的字母通配约束（如 `v1. To heap: tm_s_`），只要状态评估器发现**任意一条剩余线索变成 `impossible`**，立刻剪枝整个子树并回溯到父节点改填次优候选（如从 `h4.salon` 回溯改走 `h3.grand`）。
   - Table 3 的消融实验堪称经典：不剪枝（`-prune`）会在死子树白白耗尽 100 步预算，整盘解出率跌至 $5\%$；不回溯（`-backtrack`，类似允许覆盖的贪心搜索）单词成功率直接从 $60\%$ 腰斩再腰斩至 $20\%$！

---

## 四、批判性审视与通往现代推理大模型（Test-Time Compute）的演进桥梁

ToT 是一篇奠基性的推理范式论文，但在工程落地与算法本质上暴露了两大核心瓶颈（论文 Section 6 与 Appendix B 亦坦诚剖析）：

1. **高昂的测试时 Token 与成本代价（Appendix B.3 Table 7 & 8）**：
   - 树搜索的生成 Token 消耗是单次 CoT 的 **$5\times\sim 100\times$**。在 24 点上每道题耗费 $5.5\mathrm{k}$ 生成 Token（约 0.74 美元/题），创意写作每题 $4\mathrm{k}$ 生成 Token（约 $5\times$ 成本）。
   - 对于 GPT-4 原本就足够强的常规基准（如 Appendix Table 4 中 GSM8K 从 $86\%\to 90\%$、StrategyQA 从 $82\%\to 83\%$），强行套用 ToT 的投入产出比并不划算。
2. **自我评估幻觉（Generator = Verifier 困境）**：
   - 当状态评估器与思维生成器复用同一个未经验证专训的通用 LLM 时，评估器自身的知识盲区或算术幻觉会导致**误剪枝（False Pruning）**——论文脚注 2 举例，填字中出现罕见古词 `agend` 时，GPT-4 误判其为 `agenda` 的拼写错误并剪掉了正确解！
   - Appendix B.2 的跨模型交叉实验（Table 5 及正文）进一步揭示：GPT-4 生成 + GPT-3.5 评估仍达 **$64\%$**，而 GPT-3.5 生成 + GPT-4 评估仅 **$31\%$**，说明“生成器”与“评估器”完全可以异构解耦以优化成本。

### 从外挂显式 ToT 到现代推理大模型的三条演进主线
ToT 正式拉开了 **Test-Time Compute Scaling（测试时算力扩展）** 的序幕，并直接演化为当代三大前沿方向：
1. **更强的树搜索算法（MCTS & Best-First Search）**：用带有探索-利用权衡（UCB/PUCT）与反向传播价值更新的蒙特卡洛树搜索（如 RAP、rStar、AlphaProof）替代固定宽度的 BFS/DFS；
2. **专用过程奖励模型（PRM, Process Reward Model）**：不再依赖脆弱的零样本自评 Prompt，而是专门训练步级验证器（Verifier / PRM）对中间思维状态精准打分，打破生成器自评上限；
3. **搜索内化为强化学习权重（Internalized Backtracking / Long CoT）**：正如论文 Section 6 末尾所预言的“用反事实决策微调语言模型”，现代推理模型（如 OpenAI o1、DeepSeek-R1）通过大规模强化学习（RLVR / GRPO），将 ToT 原本依赖外部脚本编排的**试探、前瞻检验、自我否定与推倒回溯**直接内化压缩进了单条长思维链（Long CoT）之中——让模型在一次自回归前向中自发涌现出“隐式思维树”！
