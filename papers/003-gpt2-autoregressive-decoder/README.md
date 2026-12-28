# Language Models are Unsupervised Multitask Learners (GPT-2 & Decoder-Only 统一范式, 2019)

> **论文信息**：Alec Radford, Jeffrey Wu, Rewon Child, David Luan, Dario Amodei, Ilya Sutskever (OpenAI, 2019). *Language Models are Unsupervised Multitask Learners*. [OpenAI Technical Report](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)
>
> **模块定位**：基石课程第 3 讲（因果自回归 Decoder-only 与多任务零样本泛化深潜） | **原文 PDF**：[`paper.pdf`](paper.pdf) | **字幕文件**：[`subtitles.srt`](subtitles.srt) | **完整 1080p 讲解视频**：[`video.mp4`](video.mp4)

---

## 一、核心转折：为什么要砍掉 Encoder，只留单向 Decoder？

如果说 BERT 把原版 Transformer 左侧的**双向编码器**推向了判别理解的巅峰，那么 OpenAI 的 GPT-1 / GPT-2 路线则走向了截然相反的极简主义：**彻底砍掉 Encoder 和 Cross-Attention，只保留右侧带下三角因果掩码（Causal Mask）的 Decoder 堆叠**，用最纯粹的自回归联合概率链式法则训练模型：

$$P(x_1, x_2, \dots, x_n) = \prod_{t=1}^{n} P\!\left(x_t \;\middle|\; x_1, \dots, x_{t-1}\right)$$

在 2018–2019 年，学界主流普遍认为“单向模型先天残缺，微调还不如双向 BERT”。但 GPT-2 提出了一个石破天惊的哲学命题：**“预训练 + 有监督微调”本身依然太狭隘了；一个足够大的自回归语言模型，无需任何梯度更新与任务专属分类头，本质上就是一个无监督多任务学习器！**

---

## 二、第一性原理直觉：为什么自回归 Decoder-only 最终统一了现代大模型？

### 1. 万物皆条件概率：从 $p(\text{output} \mid \text{input})$ 到 $p(\text{output} \mid \text{input}, \text{task})$

传统的单任务监督学习是在拟合条件分布 $p(y \mid x)$；而通用多任务系统必须拟合 $p(\text{output} \mid \text{input}, \text{task})$。
GPT-2 指出：自然语言本身就是最通用的任务描述接口！无论是翻译 `(translate to french, english text, french text)`、摘要 `(article, TL;DR:, summary)` 还是问答 `(document, question, A:, answer)`，**全都是自然文本序列 $(s_1, \dots, s_n)$ 的子集**。由于全局自回归目标与子序列上的有监督目标拥有**完全相同的全局最优解**，只要互联网语料足够丰富、模型容量足够大，最大化全序列似然就会迫使模型自发学会识别上下文中的任务指令并零样本执行（Prompting 与 In-Context Learning 的真正起源）。

### 2. 训练并行与推理缓存的三重结构红利

为什么今天从 Llama、Qwen、DeepSeek 到 GPT-4/Claude 全部收敛到了 Decoder-only，而不是 Encoder-Decoder 或双向 MLM？
1. **$100\%$ 词元监督效率（Teacher Forcing + Causal Mask）**：训练时整条长度为 $n$ 的序列一次性并行输入，下三角掩码 $M_{ij} = -\infty\ (j>i)$ 保证第 $t$ 行只聚合 $\le t$ 的前缀，**一次前向传播同时对 $100\%$ 的词元计算精确交叉熵梯度**（对比 BERT 每步仅有 $15\%$ 词元产生梯度）。
2. **$100\%$ 参数满载复用**：在 Encoder-Decoder 双塔结构中，编码器参数只处理输入、解码器参数只处理输出，给定总参数预算 $N$ 时每一步实际激活的表达容量被一分为二；而在 Decoder-only 中，每一层参数无差别地同时作用于输入提示（Prompt）与生成序列（Response）。
3. **因果状态的时序不变性与 KV Cache 零重算**：由于位置 $t$ 的键向量 $k_t$ 和值向量 $v_t$ 严格只依赖 $x_{\le t}$，当未来生成 $x_{t+1}, x_{t+2}$ 时，历史位置的 $K, V$ **永远不会改变**！这使得长提示词预填充（Prefill）与多轮智能体对话可以完美缓存并增量复用 KV Cache。

---

## 三、架构演进与原文图表精读

### 1. GPT-2 对原版 Transformer 的三大工程改造（Section 2.2 & 2.3）

1. **Byte-Level BPE（字节级子词切分，$50,257$ 词表）**：直接在 UTF-8 的 $256$ 个基础字节上构建 BPE（并禁止跨字符类别贪心合并），彻底消灭了 `<UNK>` 未知词元，使模型能对任意语言、代码与符号串赋予精确概率。
2. **正式引入 Pre-LN 结构**：将 LayerNorm 从残差主干移至每个子层入口 $\mathbf{x} + \mathrm{Sublayer}(\mathrm{LN}(\mathbf{x}))$，并在顶层最后额外加一层 LayerNorm，保障了 $48$ 层 $1.5\mathrm{B}$ 深网的稳定训练。
3. **残差深度缩放初始化 $\frac{1}{\sqrt{N}}$**：随着残差层数 $N$ 累加，主干方差会线性增长；GPT-2 在初始化时将所有残差出口投影矩阵权重乘以 $\frac{1}{\sqrt{N}}$，抑制深层方差爆炸。

### 2. 核心实验证据（Table 3, Figure 2–4, Table 4）

- **Table 3（零样本横扫语言建模基准）**：在零微调、零训练样本接触下，GPT-2（$1542\mathrm{M}$）在 $8$ 个语言建模基准中的 $7$ 个直接刷新 SOTA（如 LAMBADA 困惑度从 $99.8$ 暴降至 **$8.63$**）。
- **Table 4（`TL;DR:` 提示触发行为切换）**：在 CNN/DailyMail 文章末尾仅追加四个字符 `TL;DR:`，模型即自动进入摘要生成模式；一旦删掉这四个提示字符（`no hint`），ROUGE 均分立刻暴跌 $6.4$ 分（$21.40 \to 15.03$），首次定量证实了**自然语言提示词对大模型行为模式的显式激活**。
- **Figure 4（对数线性规模曲线，Scaling Laws 前奏）**：从 $117\mathrm{M} \to 345\mathrm{M} \to 762\mathrm{M} \to 1542\mathrm{M}$，WebText 测试集困惑度在对数坐标下呈平滑直线下降且毫无饱和迹象，直接点燃了此后 GPT-3 与大模型规模定律的算力革命。

---

## 四、局限性与通往现代 LLM / Agent 的桥梁

- **零样本与微调天花板的早期差距**：在 $1.5\mathrm{B}$ 规模下，GPT-2 在机器翻译与抽取式问答上仍落后于有监督 BERT，直到一年后 **GPT-3（$175\mathrm{B}$）** 跨过涌现阈值才真正爆发 Few-shot 上下文学习能力。
- **预训练分布与人类意图未对齐**：纯极大似然自回归只会“顺着互联网语料往下续写”（问一个问题可能续写出更多问题），这直接引出了后续 **SFT 指令微调 + RLHF / DPO 偏好对齐** 以及 **ReAct 智能体推理-行动循环**。
