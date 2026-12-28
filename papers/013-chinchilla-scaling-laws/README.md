# Training Compute-Optimal Large Language Models (Chinchilla 缩放定律、拉格朗日最优分配与推理最优过训练, NeurIPS 2022)

> **论文信息**：Jordan Hoffmann*, Sebastian Borgeaud*, Arthur Mensch*, Elena Buchatskaya, Trevor Cai, Eliza Rutherford, Diego de Las Casas, Lisa Anne Hendricks, Johannes Welbl, Aidan Clark, Tom Hennigan, Eric Noland, Katie Millican, George van den Driessche, Bogdan Damoc, Aurelia Guy, Simon Osindero, Karen Simonyan, Erich Elsen, Jack W. Rae, Oriol Vinyals & Laurent Sifre* (DeepMind, NeurIPS 2022). *Training Compute-Optimal Large Language Models*. [arXiv:2203.15556](https://arxiv.org/abs/2203.15556)
>
> **模块定位**：LLM 与 Agent 前沿精读第 13 讲（预训练缩放定律范式重构、Chinchilla 20× 黄金法则与后 Chinchilla 推理最优过训练） | **原文 PDF**：[`paper.pdf`](paper.pdf) | **字幕文件**：[`subtitles.srt`](subtitles.srt) | **完整 1080p 讲解视频**：[`video.mp4`](video.mp4)

---

## 一、十亿美元的预训练赌局：给定算力预算，做大模型还是喂多数据？

训练一个前沿大语言模型耗资数百万乃至上亿美元，在启动前往往只有一次“开枪”的机会。给定固定的集群规模与训练时长——即总浮点运算预算 $C$（单位 FLOPs）——核心资源分配问题可以严格表述为（论文 Eq. 1）：

$$N_{\mathrm{opt}}(C),\; D_{\mathrm{opt}}(C) = \arg\min_{N,\, D \;\text{s.t.}\; \mathrm{FLOPs}(N, D) = C} L(N, D)$$

其中 $N$ 为模型参数量，$D$ 为训练词元数（Tokens），而 Transformer 稠密模型的预训练总计算量满足经典近似关系：

$$\mathrm{FLOPs}(N, D) \approx 6 N D = C$$

> **为什么系数是 $6$？** 每处理 $1$ 个词元，前向传播的矩阵乘加为每个参数贡献约 $2$ 次浮点运算（$1$ 次乘法 + $1$ 次加法），反向传播需要分别计算对输入激活和权重的梯度，约为前向的 $2$ 倍即 $4$ FLOPs，前反向合计约 **$6$ FLOPs / 参数 / 词元**。

### 2020–2022 年的“巨模型迷思”（论文 Table 1 & Figure 1）

在 OpenAI Kaplan et al. (2020) 提出缩放定律 $N_{\mathrm{opt}} \propto C^{0.73},\; D_{\mathrm{opt}} \propto C^{0.27}$ 之后，工业界普遍认为**算力每扩大 $10\times$，参数量应扩大 $5.5\times$，而训练数据只需扩大 $1.8\times$**。结果几乎所有顶级巨无霸模型都把算力砸向了暴涨的参数量，训练数据量却长期原地踏步在约 $300\mathrm{B}$ tokens：

| 模型 | 参数量 $N$ | 训练词元数 $D$ | 数据/参数比 $D/N$ | 状态诊断 |
| :--- | :---: | :---: | :---: | :--- |
| LaMDA (2022) | $137\mathrm{B}$ | $168\mathrm{B}$ | $1.23$ | 严重欠训练 |
| GPT-3 (2020) | $175\mathrm{B}$ | $300\mathrm{B}$ | $1.71$ | 严重欠训练 |
| Jurassic-1 (2021) | $178\mathrm{B}$ | $300\mathrm{B}$ | $1.69$ | 严重欠训练 |
| **Gopher (2021)** | **$280\mathrm{B}$** | **$300\mathrm{B}$** | **$1.07$** | **严重欠训练** |
| MT-NLG 530B (2022) | $530\mathrm{B}$ | $270\mathrm{B}$ | $0.51$ | 极度欠训练 |
| **Chinchilla (2022)** | **$70\mathrm{B}$** | **$1.4\mathrm{T}$** | **$20.0$** | **计算最优前沿** |

DeepMind 团队通过训练超过 **$400$ 个模型**（参数量 $70\mathrm{M}\sim 16\mathrm{B}$，词元数 $5\mathrm{B}\sim 500\mathrm{B}$）彻底改写了这一认知：**当时的全部巨型模型都严重“营养不良”（Significantly Undertrained）！**

---

## 二、复盘 Kaplan (2020) 的方法论陷阱与拉格朗日第一性原理推导

### 1. 为什么 Kaplan et al. (2020) 会误判 $a=0.73, b=0.27$？

论文 Section 2 与 Appendix B（**Figure A1**）一针见血地指出了两个核心实验偏差：
1. **固定余弦学习率周期陷阱（最致命）**：Kaplan 对所有规模的模型都固定采用衰减至 $130\mathrm{B}$ tokens 的同一条余弦学习率曲线（Cosine LR Schedule），并在训练中途直接截取较短步数 $D' \ll 130\mathrm{B}$ 处的中间损失来拟合缩放规律。DeepMind 在 **Figure A1** 中系统扫描了余弦周期长度（$1.0\times$ 至 $5.0\times$ 目标步数），证明**只要余弦周期比实际训练步数长出 $25\%$ 以上，学习率在中途远未充分衰减，最终损失就会显著变差！** 截取未衰减完的中间损失，系统性地高估了小数据量 $D'$ 时的损失，从而让曲线拟合误以为“增加数据收益低、必须疯狂加参数”。
2. **模型尺度覆盖与词表参数口径**：Kaplan 的大量实验集中在 $<100\mathrm{M}$ 的小模型上，且在估算 $N$ 时剔除了词嵌入层参数；而 Chinchilla 覆盖高达 $16\mathrm{B}$ 参数（绝大多数 $>500\mathrm{M}$）并完整计入嵌入层 FLOPs，避开了小尺度区域的边界曲率偏差（Appendix E）。

### 2. 风险分解模型与拉格朗日乘数法闭式解（Section 3.3 & Appendix D.2）

遵循经典统计学习的风险分解（Eq. 9），总预训练交叉熵损失 $\hat{L}(N, D)$ 由三项构成（Eq. 2）：

$$\hat{L}(N, D) = E + \frac{A}{N^\alpha} + \frac{B}{D^\beta}$$

- **$E = 1.69$**：自然文本真实数据分布的贝叶斯不可约熵（Irreducible Entropy），再大的模型、再多的数据也无法越过这道香农熵地板；
- **$A / N^\alpha$**（$A = 406.4,\; \alpha = 0.34$）：有限参数空间 $\mathcal{H}_N$ 的函数逼近误差；
- **$B / D^\beta$**（$B = 410.7,\; \beta = 0.28$）：单轮有限样本上随机梯度优化未收敛的泛化/优化误差。

在总算力约束 $6ND = C$ 下，构造拉格朗日函数：

$$\mathcal{L}(N, D, \lambda) = E + A N^{-\alpha} + B D^{-\beta} + \lambda(6 N D - C)$$

对 $N$ 和 $D$ 分别求偏导并令其为零：

$$\frac{\partial \mathcal{L}}{\partial N} = -\alpha A N^{-\alpha - 1} + 6\lambda D = 0 \implies \alpha A N^{-\alpha} = 6\lambda N D = \lambda C$$

$$\frac{\partial \mathcal{L}}{\partial D} = -\beta B D^{-\beta - 1} + 6\lambda N = 0 \implies \beta B D^{-\beta} = 6\lambda N D = \lambda C$$

两式右侧完全相等，立刻导出极为对称的**边际误差平衡条件**：

$$\alpha A N^{-\alpha} = \beta B D^{-\beta}$$

将约束 $D = \frac{C}{6N}$ 代入上式：

$$\alpha A N^{-\alpha} = \beta B \left(\frac{C}{6}\right)^{-\beta} N^{\beta} \implies N^{\alpha + \beta} = \frac{\alpha A}{\beta B}\left(\frac{C}{6}\right)^\beta$$

两边同取 $\frac{1}{\alpha + \beta}$ 次幂，得到论文 **Eq. 4** 的精确闭式有效前沿：

$$N_{\mathrm{opt}}(C) = G\!\left(\frac{C}{6}\right)^a, \qquad D_{\mathrm{opt}}(C) = G^{-1}\!\left(\frac{C}{6}\right)^b$$

$$\text{其中}\quad G = \left(\frac{\alpha A}{\beta B}\right)^{\frac{1}{\alpha + \beta}}, \qquad a = \frac{\beta}{\alpha + \beta}, \qquad b = \frac{\alpha}{\alpha + \beta}$$

**关键数学洞察**：注意最优指数 $a$ 和 $b$ 恰好与 $\alpha, \beta$ 呈**交叉比值**！当 $\alpha \approx \beta$（实测 $\alpha = 0.34,\; \beta = 0.28$）时，立得 $a = \frac{0.28}{0.62} \approx 0.46$、$b = \frac{0.34}{0.62} \approx 0.54$——模型规模与数据规模必须近乎**等比例同步扩张**！

---

## 三、三路独立实验方法的惊人收敛（Figures 2, 3, 4 & Table 2）

为了确保结论不依赖单一拟合假设，DeepMind 用三套完全独立的方法对 $400+$ 次训练进行了交叉验证（均在 Gopher 算力预算 $C_{\mathrm{Gopher}} = 5.76 \times 10^{23}$ FLOPs 上外推预测）：

| 估算方法 | 核心思想与原论文图表 | 参数指数 $a$ ($N_{\mathrm{opt}} \propto C^a$) | 数据指数 $b$ ($D_{\mathrm{opt}} \propto C^b$) | Gopher 预算最优预测 |
| :--- | :--- | :---: | :---: | :---: |
| **方法 1：训练曲线最小包络** | 固定模型（$70\mathrm{M}\sim 10\mathrm{B}$），各跑 4 种匹配周期取下包络（**Figure 2**） | **$0.50$** `(0.488, 0.502)` | **$0.50$** `(0.501, 0.512)` | $67\mathrm{B}$ 参数 / $1.5\mathrm{T}$ tokens |
| **方法 2：等算力 IsoFLOP 剖面** | 固定 9 档算力（$6\times 10^{18}\sim 3\times 10^{21}$），扫描参数拟合抛物线谷底（**Figure 3**） | **$0.49$** `(0.462, 0.534)` | **$0.51$** `(0.483, 0.529)` | $63\mathrm{B}$ 参数 / $1.4\mathrm{T}$ tokens |
| **方法 3：参数化曲面 Huber 拟合** | 用 L-BFGS + Huber($\delta=10^{-3}$) 拟合 $\hat{L}(N,D)$ 等损线与解析前沿（**Figure 4**） | **$0.46$** `(0.454, 0.455)` | **$0.54$** `(0.542, 0.543)` | $40\mathrm{B}$ 参数 / $2.4\mathrm{T}$ tokens |
| *对照：Kaplan et al. (2020)* | *固定 $130\mathrm{B}$ 余弦衰减周期、截取中途损失* | *$0.73$* | *$0.27$* | *偏大 $4\times$ 以上* |

三条技术路线殊途同归地给出了 **Chinchilla 黄金经验法则**：
- **等比例缩放**：$a \approx b \approx 0.50$——**算力每翻 $4\times$，参数量 $N$ 与训练词元数 $D$ 各翻 $2\times$**；
- **20× 词元参数比**：从 Table 3 可见，无论是 $400\mathrm{M}$ 模型（$8.0\mathrm{B}$ tokens）、$10\mathrm{B}$ 模型（$205\mathrm{B}$ tokens）还是 $67\mathrm{B}$ 模型（$1.5\mathrm{T}$ tokens），计算最优前沿都稳定落在 **$D \approx 20 N$（每 $1$ 个参数配约 $20$ 个训练词元）**！
- 按此推算，想把 $175\mathrm{B}$ 的 GPT-3 喂饱需要 $3.7\mathrm{T}$ tokens，把 $280\mathrm{B}$ 的 Gopher 喂饱需要 $5.9\mathrm{T}$ tokens，而 $1\mathrm{T}$ 参数稠密模型需要高达 $21.2\mathrm{T}$ tokens 与 $221\times$ Gopher 算力！

---

## 四、同算力决战：Chinchilla 70B（1.4T）全面碾压 Gopher 280B（300B）

为了正面验证缩放律预测，DeepMind 在与 Gopher 完全相同的训练算力预算（约 $5.76\times 10^{23}$ FLOPs）下，将模型参数砍掉四分之三缩至 **$70\mathrm{B}$**（80 层、$d_{\mathrm{model}}=8192$、64 头），并将 MassiveText 训练词元数放大 $4.67\times$ 至 **$1.4\mathrm{T}$ tokens**（配合 AdamW 与无 NFKC 归一化的 SentencePiece 分词器，Table 4）。

结果令人震撼——**体积仅四分之一的 Chinchilla 在几乎所有评测维度上全面击溃 Gopher 280B，甚至越级击败 $530\mathrm{B}$ 的 MT-NLG**：

| 评测基准 | Chinchilla (70B, 1.4T) | Gopher (280B, 300B) | GPT-3 (175B) | MT-NLG (530B) | 核心亮点 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **MMLU (5-shot, Table 6)** | **$67.6\%$** *(摘要 67.5%)* | $60.0\%$ | $43.9\%$ | — | **$+7.6\%$**，57 科中胜 51 科，提前一年打穿 2023.6 专家预测 ($63.4\%$) |
| **BIG-bench (62 项均值, Fig. 7)** | **$65.1\%$** | $54.4\%$ | — | — | **$+10.7\%$**，62 项中胜 58 项 |
| **LAMBADA (0-shot, Table 7)** | **$77.4\%$** | $74.5\%$ | $76.2\%$ | $76.6\%$ | 击败 7.5× 体积的 MT-NLG 530B |
| **RACE-m / RACE-h (Table 7)** | **$86.8\% / 82.3\%$** | $75.1\% / 71.6\%$ | $58.1\% / 46.8\%$ | — / $47.9\%$ | 两项阅读理解均暴涨超 **$+10\%$** |
| **TruthfulQA (0-shot / 10-shot)** | **$43.6\% / 66.7\%$** | $29.5\% / 43.7\%$ | — | — | 0-shot 暴涨 **$+14.1\%$**，打破“越大越不诚实”魔咒 |
| **HellaSWAG / Winogrande / BoolQ** | **$80.8\% / 74.9\% / 83.7\%$** | $79.2\% / 70.1\% / 79.3\%$ | $78.9\% / 70.2\% / 60.5\%$ | $80.2\% / 73.0\% / 78.2\%$ | 常识推理全线领先 |
| **推理显存与单步延迟** | **$1\times$（基准）** | **$4\times$** | $2.5\times$ | $7.6\times$ | **推理与微调硬件开销直降 4 倍！** |

---

## 五、后 Chinchilla 范式反转：推理最优过训练（Inference-Optimal Overtraining）

Chinchilla 论文发表后，几乎立刻重塑了全球大模型的预训练配方——然而从 2023 年的 LLaMA-1 到 2024 年的 Llama-3 与 Qwen-2.5，工业界却**故意大幅违背了“20 tokens/param”的 Chinchilla 比例**！为什么？

### 被 Chinchilla 目标函数忽略的隐藏项：全生命周期推理成本！

Chinchilla 的优化目标 $\min L(N, D)\ \text{s.t.}\ 6ND = C_{\mathrm{train}}$ **只计入了“一次性预训练算力”**，隐式假设模型训完后推理次数为零！但在真实世界里，一个开源或云端基座模型可能被调用数十亿甚至上万亿次（累计推理词元数 $D_{\mathrm{infer}}$ 远超训练词元数 $D_{\mathrm{train}}$），其全生命周期总算力为：

$$C_{\mathrm{total}}(N, D_{\mathrm{train}}) \approx \underbrace{6 N D_{\mathrm{train}}}_{\text{一次性预训练算力}} + \underbrace{2 N D_{\mathrm{infer}}}_{\text{海量线上推理算力}}$$

- 一旦模型上线，$N$ 永久锁定了每一次生成时的 GPU 显存、KV Cache 带宽和 Token 单价；
- 只要 $D_{\mathrm{infer}}$ 足够大，将一部分预算从增大模型 $N$ 转移到给**更小模型喂入极海量数据 $D_{\mathrm{train}}$（即 Overtraining 过训练）**，哪怕预训练算力略高于“训练计算最优前沿”，却能把更强智能压缩进小尺寸模型中，在漫长的线上推理期省下十倍甚至百倍的真金白银！

| 时代与代表模型 | 参数量 $N$ | 训练词元数 $D$ | $D / N$ 比例 | 相对 Chinchilla ($20\times$) |
| :--- | :---: | :---: | :---: | :---: |
| Gopher (2021, Kaplan 时代) | $280\mathrm{B}$ | $0.3\mathrm{T}$ | $1.1$ | $0.05\times$（严重欠训练） |
| **Chinchilla (2022, 训练计算最优)** | **$70\mathrm{B}$** | **$1.4\mathrm{T}$** | **$20$** | **$1\times$（训练最优基准）** |
| LLaMA-1 7B (2023) | $7\mathrm{B}$ | $1.0\mathrm{T}$ | $143$ | $7\times$（轻度过训练） |
| Llama-2 7B (2023) | $7\mathrm{B}$ | $2.0\mathrm{T}$ | $286$ | $14\times$（中度过训练） |
| **Llama-3 8B (2024, 推理最优典范)** | **$8\mathrm{B}$** | **$15.0\mathrm{T}$** | **$1875$** | **$94\times$（极限推理最优过训练！）** |

令人惊叹的是，Meta 报告 Llama-3 8B 即便喂到 $15\mathrm{T}$ tokens（近 Chinchilla 比例的 $100$ 倍），其下游对数线性精度依然在稳步攀升而未彻底饱和！

---

## 六、从预训练数据墙到多维缩放新前沿

当所有实验室都向十几万亿词元狂奔时，公开互联网上的高质量人类文本正迅速逼近枯竭（**Data Wall / 数据墙**）。建立在 Chinchilla 思想框架之上，现代大模型已将二维的 $(N, D)$ 预训练缩放律拓展为**多维缩放新范式**：

1. **数据质量与合成数据缩放（Data Quality & Synthetic Scaling）**：通过精细数据清洗、课程配比与强模型生成高质量合成推理轨迹，直接提高数据有效熵与收敛指数 $\beta$，突破纯网页抓取的数据墙；
2. **稀疏架构 MoE 缩放（Sparse Capacity Scaling）**：以 Mixtral、DeepSeek-V2/V3 为代表的混合专家架构，将总知识容量 $N_{\mathrm{total}}$ 与单词元实际激活计算量 $N_{\mathrm{active}}$ 彻底解耦，同时打破训练算力与推理延迟的刚性绑定；
3. **测试时计算缩放（Test-Time Compute Scaling）**：从 OpenAI o1 到 DeepSeek-R1，模型不再只靠预训练阶段堆 $(N, D)$ 死记硬背，而是在推理期通过强化学习驱动的长思维链（CoT）与验证搜索动态分配算力——正式开启了独立于 Chinchilla 预训练平面之外的**第三条缩放轴**！
