# Direct Preference Optimization (DPO): Your Language Model is Secretly a Reward Model (NeurIPS 2023)

> **论文信息**：Rafael Rafailov\*, Archit Sharma\*, Eric Mitchell\*, Stefano Ermon, Christopher D. Manning, Chelsea Finn (Stanford University & CZ Biohub, NeurIPS 2023). *Direct Preference Optimization: Your Language Model is Secretly a Reward Model*. [arXiv:2305.18290](https://arxiv.org/abs/2305.18290)
>
> **模块定位**：后训练对齐与强化学习核心篇第 12 讲（从复杂脆弱的 RLHF-PPO 到闭式解析的直接偏好优化，以及迈向 Online DPO / SimPO / GRPO 的演进脉络） | **原文 PDF**：[`paper.pdf`](paper.pdf) | **字幕文件**：[`subtitles.srt`](subtitles.srt) | **完整 1080p 讲解视频**：[`video.mp4`](video.mp4)

---

## 一、核心痛点：为什么基于 PPO 的经典 RLHF 如此脆弱且昂贵？

经过海量无监督预训练的大语言模型（LLM）掌握了广博的知识与能力，但也吸收了互联网上良莠不齐的表达习惯。为了让模型输出安全、诚实、符合人类偏好的回答，OpenAI 在 InstructGPT 中确立了经典的三阶段 **RLHF（Reinforcement Learning from Human Feedback）** 范式：

1. **有监督微调（SFT）**：在高质量指令示范数据上微调基座模型，得到初始策略 $\pi_{\mathrm{SFT}}$；
2. **奖励模型训练（Reward Modeling）**：给定提示词 $x$，采样一对回复 $(y_1, y_2) \sim \pi_{\mathrm{SFT}}(\cdot\mid x)$，由人类标注偏好 $y_w \succ y_l \mid x$，在 **Bradley-Terry（BT）** 成对比较模型下通过极大似然拟合显式奖励网络 $r_\phi(x, y)$：
   $$p^*(y_1 \succ y_2 \mid x) = \frac{\exp(r^*(x, y_1))}{\exp(r^*(x, y_1)) + \exp(r^*(x, y_2))} = \sigma\!\big(r^*(x, y_1) - r^*(x, y_2)\big)$$
   $$\mathcal{L}_R(r_\phi, \mathcal{D}) = -\mathbb{E}_{(x, y_w, y_l)\sim\mathcal{D}}\!\left[\log \sigma\!\big(r_\phi(x, y_w) - r_\phi(x, y_l)\big)\right]$$
3. **强化学习微调（RL Optimization, PPO）**：固定参考策略 $\pi_{\mathrm{ref}} = \pi_{\mathrm{SFT}}$，利用 PPO 优化带 KL 散度正则的期望奖励目标（防止策略过度漂移、陷入奖励黑客 Reward Hacking 或模式坍缩）：
   $$\max_{\pi_\theta}\;\mathbb{E}_{x\sim\mathcal{D},\,y\sim\pi_\theta(y\mid x)}\!\left[r_\phi(x, y)\right] - \beta\, D_{\mathrm{KL}}\!\left(\pi_\theta(y\mid x)\,\|\,\pi_{\mathrm{ref}}(y\mid x)\right)$$

**经典 RLHF-PPO 的工程与优化噩梦**：
- **四模型同驻显存**：训练循环中必须同时维护 **4 个大模型**——可训练策略网络（Actor $\pi_\theta$）、冻结参考模型（Reference $\pi_{\mathrm{ref}}$）、冻结奖励模型（Reward $r_\phi$）以及可训练价值网络（Critic $V_\psi$），显存开销极为庞大；
- **在线采样瓶颈**：每一步优化都需要从当前策略 $\pi_\theta$ 自回归生成整条回复序列，吞吐量远低于普通并行监督训练；
- **高方差与极端脆弱**：Actor-Critic 训练对学习率、裁剪范围、奖励归一化、KL 系数 $\beta$ 极度敏感，稍有不慎便出现梯度震荡或语言崩溃。

**DPO 的颠覆性洞察（Figure 1）**：我们真的需要“先训奖励模型，再用强化学习拟合最优策略”吗？Stanford 团队通过一次优雅的**变量替换（Change of Variables）**证明：**KL 约束下的 RLHF 最优策略与奖励函数之间存在精确闭式映射，可以直接把强化学习问题等价转化为纯监督的二元交叉熵分类损失，彻底告别显式奖励模型与在线 RL 采样！**

---

## 二、第一性原理完整数学推导：从 KL 约束目标到配分函数奇迹消去

### 第一步：求解 KL 约束 RLHF 的闭式最优策略（Gibbs 分布，Appendix A.1）

从任意奖励函数 $r(x, y)$ 对应的 KL 约束优化目标出发（论文 Eq. 3 / Eq. 11）：

$$\max_{\pi}\;\mathbb{E}_{x\sim\mathcal{D},\,y\sim\pi(y\mid x)}\!\left[r(x, y) - \beta \log \frac{\pi(y\mid x)}{\pi_{\mathrm{ref}}(y\mid x)}\right]$$

将其转化为等价的最小化问题，两边同除以 $-\beta$（$\beta > 0$）：

$$\min_{\pi}\;\mathbb{E}_{x\sim\mathcal{D}}\,\mathbb{E}_{y\sim\pi(y\mid x)}\!\left[\log \frac{\pi(y\mid x)}{\pi_{\mathrm{ref}}(y\mid x)\exp\!\left(\frac{1}{\beta}r(x, y)\right)}\right]$$

为了把分母变成一个合法的概率分布，引入仅与提示词 $x$ 有关的**配分函数（Partition Function）**归一化常数：

$$Z(x) = \sum_{y} \pi_{\mathrm{ref}}(y\mid x)\exp\!\left(\frac{1}{\beta}r(x, y)\right)$$

并定义目标 Gibbs（玻尔兹曼）分布：

$$\pi^*(y\mid x) = \frac{1}{Z(x)}\,\pi_{\mathrm{ref}}(y\mid x)\exp\!\left(\frac{1}{\beta}r(x, y)\right)$$

显然 $\pi^*(y\mid x) \ge 0$ 且 $\sum_y \pi^*(y\mid x) = 1$。在分子分母同时乘除 $Z(x)$，原优化目标精确化简为：

$$\min_{\pi}\;\mathbb{E}_{x\sim\mathcal{D}}\!\left[\mathbb{E}_{y\sim\pi(y\mid x)}\!\left[\log \frac{\pi(y\mid x)}{\pi^*(y\mid x)}\right] - \log Z(x)\right] = \min_{\pi}\;\mathbb{E}_{x\sim\mathcal{D}}\!\left[D_{\mathrm{KL}}\!\left(\pi(y\mid x)\,\|\,\pi^*(y\mid x)\right) - \log Z(x)\right]$$

由于 $\log Z(x)$ 完全不依赖于待优化策略 $\pi$，根据 **Gibbs 不等式**（$D_{\mathrm{KL}}(p\|q) \ge 0$，当且仅当 $p = q$ 时取零），非参数空间上的唯一全局最优策略就是闭式解（论文 Eq. 4）：

$$\pi^*(y\mid x) = \frac{1}{Z(x)}\,\pi_{\mathrm{ref}}(y\mid x)\exp\!\left(\frac{1}{\beta}r(x, y)\right)$$

**看似无解的拦路虎**：即便我们拿到了精确奖励函数 $r(x, y)$，也无法直接计算 $\pi^*(y\mid x)$——因为配分函数 $Z(x)$ 需要对所有可能生成的 token 序列 $y \in \mathcal{V}^*$ 求和，在离散词表空间中是**指数级不可计算（Intractable）**的！

---

### 第二步：逆向反解——用最优策略直接表达奖励函数（Eq. 5）

DPO 最具神来之笔的一步不是硬算 $Z(x)$，而是**反过来解出 $r(x, y)$**！对 Eq. 4 两边同时取自然对数并移项：

$$\log \frac{\pi^*(y\mid x)}{\pi_{\mathrm{ref}}(y\mid x)} = \frac{1}{\beta}r(x, y) - \log Z(x)$$

整理即得**奖励函数的最优策略重参数化恒等式（Eq. 5）**：

$$r^*(x, y) = \beta \log \frac{\pi^*(y\mid x)}{\pi_{\mathrm{ref}}(y\mid x)} + \beta \log Z(x)$$

这意味着任何真实潜在奖励 $r^*(x, y)$ 都可以被唯一对应的最优语言模型 $\pi^*$ 与参考模型 $\pi_{\mathrm{ref}}$ 的对数似然比表达出来——只多了一个仅依赖提示词 $x$ 的未知偏置项 $\beta \log Z(x)$。

---

### 第三步：代入 Bradley-Terry 模型——配分函数 $Z(x)$ 奇迹般彻底消去！（Eq. 6–7）

关键转折点来了：**人类偏好比较只取决于同一个提示词 $x$ 下两个回复的奖励之差**！将 Eq. 5 代入 Bradley-Terry 成对偏好模型 $p^*(y_w \succ y_l \mid x) = \sigma\!\big(r^*(x, y_w) - r^*(x, y_l)\big)$：

$$r^*(x, y_w) - r^*(x, y_l) = \left(\beta \log \frac{\pi^*(y_w\mid x)}{\pi_{\mathrm{ref}}(y_w\mid x)} + \cancel{\beta \log Z(x)}\right) - \left(\beta \log \frac{\pi^*(y_l\mid x)}{\pi_{\mathrm{ref}}(y_l\mid x)} + \cancel{\beta \log Z(x)}\right)$$

**数学奇迹发生**：同一个提示词 $x$ 对应的不可计算项 $\beta \log Z(x)$ 一正一负**精确抵消为零**！（这一性质同样无缝推广到多候选排序的 Plackett-Luce 模型，见 Appendix A.3。）

由此，人类偏好概率完全只由语言模型本身表示（论文 Eq. 6）：

$$p^*(y_w \succ y_l \mid x) = \sigma\!\left(\beta \log \frac{\pi^*(y_w\mid x)}{\pi_{\mathrm{ref}}(y_w\mid x)} - \beta \log \frac{\pi^*(y_l\mid x)}{\pi_{\mathrm{ref}}(y_l\mid x)}\right)$$

用参数化策略 $\pi_\theta$ 替代 $\pi^*$，直接在静态偏好数据集 $\mathcal{D} = \{(x^{(i)}, y_w^{(i)}, y_l^{(i)})\}_{i=1}^N$ 上最大化对数似然，便诞生了极其简洁的 **DPO 损失函数（论文 Eq. 7）**：

$$\mathcal{L}_{\mathrm{DPO}}(\pi_\theta; \pi_{\mathrm{ref}}) = -\mathbb{E}_{(x, y_w, y_l)\sim\mathcal{D}}\!\left[\log \sigma\!\left(\beta \log \frac{\pi_\theta(y_w\mid x)}{\pi_{\mathrm{ref}}(y_w\mid x)} - \beta \log \frac{\pi_\theta(y_l\mid x)}{\pi_{\mathrm{ref}}(y_l\mid x)}\right)\right]$$

### 第四步：Theorem 1 理论完备性——“你的语言模型暗地里就是奖励模型”

读者可能会追问：去掉 $\beta \log Z(x)$、强行把奖励写成 $\hat{r}_\theta(x, y) = \beta \log \frac{\pi_\theta(y\mid x)}{\pi_{\mathrm{ref}}(y\mid x)}$，会不会损失奖励函数的表达能力？

论文 Section 5.1 给出了严格的理论证明：
- **等价类定义（Definition 1）**：若两个奖励函数仅相差一个只与 $x$ 有关的函数，即 $r'(x, y) = r(x, y) + f(x)$，则它们属于同一等价类；
- **Lemma 1 & Lemma 2**：同一等价类中的所有奖励函数诱导**完全相同的 Bradley-Terry / Plackett-Luce 偏好分布**，也诱导**完全相同的 KL 约束最优策略**；
- **Theorem 1**：通过投影算子 $f(r; \pi_{\mathrm{ref}}, \beta)(x, y) = r(x, y) - \beta \log Z(x)$，**每一个奖励等价类中都存在且仅存在一个满足归一化条件 $\sum_y \pi_{\mathrm{ref}}(y\mid x)\exp(\frac{1}{\beta}r(x,y)) = 1$ 的唯一代表元**，恰好写作 $\beta \log \frac{\pi(y\mid x)}{\pi_{\mathrm{ref}}(y\mid x)}$！这不仅毫无表达力损失，还自动消除了传统 PPO 奖励模型因平移不变性产生的高方差基准估计难题（Section 5.2）。

在工程实现上（Appendix B），整个 DPO 损失在 PyTorch 中甚至不到 **6 行核心代码**：

```python
pi_logratios  = pi_yw_logps - pi_yl_logps
ref_logratios = ref_yw_logps - ref_yl_logps
losses = -F.logsigmoid(beta * (pi_logratios - ref_logratios))
```

---

## 三、机制直觉剖析：为什么 DPO 梯度里的动态 Sigmoid 权重生死攸关？

定义语言模型隐式诱导的奖励为 $\hat{r}_\theta(x, y) = \beta \log \frac{\pi_\theta(y\mid x)}{\pi_{\mathrm{ref}}(y\mid x)}$，令奖励差 $\Delta_\theta = \hat{r}_\theta(x, y_w) - \hat{r}_\theta(x, y_l)$。利用 $\frac{d}{du}\log\sigma(u) = 1 - \sigma(u) = \sigma(-u)$ 且冻结模型满足 $\nabla_\theta \log \pi_{\mathrm{ref}} = 0$，对 $\mathcal{L}_{\mathrm{DPO}}$ 求梯度可得极具洞察力的结构（论文第 5 页）：

$$\nabla_\theta \mathcal{L}_{\mathrm{DPO}}(\pi_\theta; \pi_{\mathrm{ref}}) = -\beta\,\mathbb{E}_{(x, y_w, y_l)\sim\mathcal{D}}\!\left[\underbrace{\sigma\!\left(\hat{r}_\theta(x, y_l) - \hat{r}_\theta(x, y_w)\right)}_{\text{动态错排权重：错得越离谱，权重越大}} \Big(\underbrace{\nabla_\theta \log \pi_\theta(y_w\mid x)}_{\text{提高偏好回复 } y_w \text{ 概率}} - \underbrace{\nabla_\theta \log \pi_\theta(y_l\mid x)}_{\text{压低拒绝回复 } y_l \text{ 概率}}\Big)\right]$$

这条梯度公式揭示了两个常被忽略的深层机制：
1. **$\pi_{\mathrm{ref}}$ 虽然在求导方向里消掉了，却牢牢坐镇在动态权重内部！** 梯度方向看似只是“拉高 $y_w$、压低 $y_l$”，但标量权重 $\sigma(\hat{r}_\theta(x, y_l) - \hat{r}_\theta(x, y_w))$ 实时度量了当前策略相对于参考模型是否**错排**了这对样本：
   - 当模型严重错排（$\hat{r}_\theta(x, y_l) \gg \hat{r}_\theta(x, y_w)$）时，权重 $\sigma(\cdot) \to 1$，施加全额强修正梯度；
   - 当模型已经正确拉开差距（$\hat{r}_\theta(x, y_w) \gg \hat{r}_\theta(x, y_l)$）时，权重 $\sigma(\cdot) \to 0$，梯度自动衰减刹车，防止过度推离参考分布！
2. **反面铁证——去掉动态权重就会彻底崩溃（Appendix Table 3）**：如果天真地省去这个 Sigmoid 权重，直接做无权重对数似然比推拉（即 **Unlikelihood** 训练），一旦某条拒绝回复 $y_l$ 已经被压低后仍不断施加负似然梯度，模型会为了把 $y_l$ 的概率压向零而彻底摧毁语言建模分布！原论文 Appendix Table 3 展示了 Unlikelihood 在 TL;DR 摘要上退化为无意义死循环乱码的实拍样本：`"girl when when when when when ... whenUB"`。

---

## 四、原论文核心实验全景解读（Figure 2、Figure 3 与 Table 1–2）

论文在三个难度递进的开放生成任务上全面检验了 DPO（模型规模最高至 6B）：

| 实验任务 | 基座与参考模型 | 核心评估指标 | 原论文关键结论 |
| :--- | :--- | :--- | :--- |
| **IMDb 情感可控生成**（Figure 2 左） | GPT-2-large（真实情感分类器作 Oracle 奖励） | Reward vs. $\mathrm{KL}(\pi_\theta\|\pi_{\mathrm{ref}})$ 帕累托前沿 | **DPO 在所有 KL 预算下严格支配 PPO，甚至击败能直接读取真实奖励的 Oracle `PPO-GT`！** |
| **Reddit TL;DR 摘要**（Figure 2 右 & Table 2） | GPT-J 6B SFT | GPT-4 胜率 & 人类盲测胜率（跨采样温度 $T\in[0, 1]$） | **DPO 在 $T=0$ 达 ~61% 胜率（超越 PPO 57%）；高温下 PPO 暴跌至基座水平而 DPO 保持高度稳健；人类盲测 DPO 58% 击败 PPO。** |
| **Anthropic-HH 单轮对话**（Figure 3） | Pythia-2.8B（Preferred-FT 作 $\pi_{\mathrm{ref}}$） | GPT-4 对比测试集 Chosen 回复的胜率 | **DPO 是唯一超过 50% 胜率的高效方法，追平甚至略超昂贵的 Best-of-128 基线，且训练步进收敛极快。** |
| **跨分布新闻摘要泛化**（Table 1） | TL;DR 训练模型零样本评测 CNN/DailyMail | GPT-4 对比真实新闻摘要胜率 | **OOD 泛化显著领先 PPO：$T=0$ 时 0.36 vs 0.26（+10pp），$T=0.25$ 时 0.31 vs 0.23（+8pp）。** |

此外，**Table 2** 通过真人志愿者盲测验证了 GPT-4 评估的可靠性：在精简提示词 `GPT-4 (C)` 下，GPT-4 与人类的判断一致率（67%–85%）与人类标注者彼此之间的一致率（65%–87%）相当，印证了实验结论的稳健性。

---

## 五、批判性反思与后 2023 演进：离线 DPO 的三大局限与 Online / SimPO / GRPO

尽管 DPO 以极致的数学简洁性统治了 2023–2024 年的开源对齐生态（Zephyr、Llama 3 早期对齐、Qwen 等广泛采用），后续理论与大规模实战很快暴露出**离线 DPO（Offline DPO）**的三大结构性短板：

1. **离线分布偏移（Offline Distribution Shift）**：DPO 只在静态数据集 $(x, y_w, y_l)$ 上计算梯度，训练过程中从不采样当前策略 $\pi_\theta$ 自己生成的新回复。一旦 $\pi_\theta$ 在数据支持集之外（Out-of-Support）生成了新型低质量回答，DPO 损失对这些区域**完全盲视**，缺乏在线 RL 的主动探索与纠错闭环。
2. **似然同步下坠（Likelihood Displacement）**：DPO 只约束相对奖励差 $\hat{r}_\theta(x, y_w) - \hat{r}_\theta(x, y_l)$ 增大——但在优化过程中，模型往往会让**好回复 $y_w$ 和坏回复 $y_l$ 的绝对对数概率同时下降**，只是 $y_l$ 掉得比 $y_w$ 更快！这会导致大量概率质量泄漏到未见过的奇怪词元上，尤其在数学推理与代码生成等需要精确答案的任务上损害准确率。
3. **长度偏置与冗长倾向（Length / Verbosity Bias）**：序列对数似然是逐词求和 $\log \pi_\theta(y\mid x) = \sum_{t=1}^{|y|} \log \pi_\theta(y_t\mid x, y_{<t})$，隐式奖励幅度天然随序列长度 $|y|$ 线性放大，叠加偏好数据中“长回答更易获胜”的标注偏差，离线 DPO 往往训练出过度啰嗦的模型。

### 现代对齐与推理后训练的演进路线

- **Iterative / Online DPO**：打破纯离线静态数据限制——每隔若干步用当前策略 $\pi_\theta$ 重新在线采样回复对，由奖励模型或裁判打分构造新偏好对再跑 DPO，显著弥合分布偏移；
- **SimPO（Simple Preference Optimization, Meng et al. 2024）**：直接用**长度归一化平均对数似然** $\frac{\beta}{|y|}\log\pi_\theta(y\mid x)$ 作为隐式奖励，并引入显式间隔边际 $\gamma$，同时根除长度偏置与参考模型 $\pi_{\mathrm{ref}}$ 的显存开销；
- **回归在线强化学习——GRPO（Group Relative Policy Optimization, DeepSeekMath / DeepSeek-R1）**：在数学、代码等具备**客观可验证奖励（RLVR）**的任务上，抛弃对静态人类偏好对的依赖，利用同组多条在线采样的组内相对优势替代 PPO 昂贵的 Critic 网络——既保留了类似 DPO 的显存轻量化，又重启了在线探索涌现长思维链（Long CoT）推理能力的引擎！
