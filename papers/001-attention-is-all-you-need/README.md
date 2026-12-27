# Day 001 | Attention Is All You Need (Transformer, NeurIPS 2017)

> **论文信息**：Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, Illia Polosukhin. *Attention Is All You Need*. NeurIPS 2017. [arXiv:1706.03762](https://arxiv.org/abs/1706.03762)
>
> **类型**：经典奠基（LLM 基础架构原点） | **原文 PDF**：[`paper.pdf`](paper.pdf) | **字幕文件**：[`subtitles.srt`](subtitles.srt) | **完整 1080p 讲解视频**：[GitHub Release `day-001`](https://github.com/Uwillget/llm-agent-paper-daily/releases/tag/day-001)

---

## 一、核心动机：为什么 2017 年必须"抛弃循环"？

在 Transformer 提出之前，序列建模（机器翻译、语言建模）的主流是 **RNN / LSTM + Bahdanau/Luong Attention** 或 **ConvS2S**。论文开篇直指循环结构的本质瓶颈——**时序依赖锁死了并行化**：

- 在 RNN 中，隐状态 $h_t = f(h_{t-1}, x_t)$ 必须严格按时间步串行推进，导致训练时的顺序操作数为 $O(n)$，GPU 巨大的矩阵并行算力被严重浪费。
- 同时，任意两个相距 $n$ 的词元之间，前向信号与反向梯度必须穿越 $O(n)$ 步非线性变换，长程依赖学习极其脆弱（梯度消失/信息瓶颈压缩）。
- 卷积序列模型（如 ConvS2S、ByteNet）虽能并行，但单层感受野受限于卷积核宽度 $k$，连接全局仍需堆叠 $O(n/k)$ 或 $O(\log_k n)$ 层。

**核心革命**：Attention 不再只是挂在 RNN 上的"辅助检索外挂"，而是**直接取代循环与卷积，成为唯一负责序列间信息路由的骨架**。

---

## 二、第一性原理直觉（3B1B / 漫士视角）

### 1. Scaled Dot-Product Attention 与 $\frac{1}{\sqrt{d_k}}$ 的方差守恒

$$\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{QK^T}{\sqrt{d_k}}\right) V$$

- **直觉本质**：每个 Token 发出一个查询向量 $q$（"我需要什么上下文？"），与所有位置的键向量 $k$（"我提供什么特征？"）做内积匹配，经 Softmax 归一化为动态路由权重，再对值向量 $v$（"我携带的实际信息"）加权聚合。
- **为什么要除以 $\sqrt{d_k}$？（Footnote 4 推导）**
  假设 $q, k \in \mathbb{R}^{d_k}$ 的各分量独立同分布，均值为 $0$、方差为 $1$：
  $$\mathbb{E}[q \cdot k] = 0, \qquad \text{Var}(q \cdot k) = \sum_{i=1}^{d_k} \text{Var}(q_i k_i) = d_k$$
  当 $d_k$ 较大（如 $64$ 或 $512$）时，内积幅值以 $\sqrt{d_k}$ 膨胀，导致 Softmax 分布迅速坍缩为近似 one-hot，进入梯度趋近于 $0$ 的饱和区。除以 $\sqrt{d_k}$ 恰好将方差重新拉回 $1$，使训练早期梯度保持健康流动。

### 2. Multi-Head Attention：同算力下的多子空间并行路由

$$\text{MultiHead}(Q, K, V) = \text{Concat}(\text{head}_1, \dots, \text{head}_h) W^O, \quad \text{head}_i = \text{Attention}(QW_i^Q, KW_i^K, VW_i^V)$$

- 如果只用一个大头（$d_k = 512$），Softmax 对所有位置只产生一组权重，模型在聚合不同特征时会被**平均化效应（averaging inhibits representation）**稀释。
- 将 $d_{\text{model}} = 512$ 切分为 $h = 8$ 个头、每头 $d_k = d_v = 64$，**总计算量与单头几乎完全一致**，却允许不同注意力头在各自独立投影的子空间中同时追踪主谓搭配、远距离指代（如原论文 Figure 3/4 中的 `making ... more difficult` 与 `its -> Law`）与局部短语结构。

### 3. 正弦位置编码（Sinusoidal Positional Encoding）的旋转几何直觉

$$\text{PE}_{(pos, 2i)} = \sin\!\left(\frac{pos}{10000^{2i/d_{\text{model}}}}\right), \qquad \text{PE}_{(pos, 2i+1)} = \cos\!\left(\frac{pos}{10000^{2i/d_{\text{model}}}}\right)$$

- **多进制时钟类比**：波长从 $2\pi$ 到 $10000 \cdot 2\pi$ 呈几何级数增长，低维高频像"秒针"刻画局部相邻位置，高维低频像"时针"刻画宏观全局位置。
- **线性相对偏移性质**：对任意固定偏移量 $k$，由三角和差公式：
  $$\begin{pmatrix} \sin(\omega_i (pos+k)) \\ \cos(\omega_i (pos+k)) \end{pmatrix} = \begin{pmatrix} \cos(\omega_i k) & \sin(\omega_i k) \\ -\sin(\omega_i k) & \cos(\omega_i k) \end{pmatrix} \begin{pmatrix} \sin(\omega_i pos) \\ \cos(\omega_i pos) \end{pmatrix}$$
  即 $\text{PE}_{pos+k}$ 是 $\text{PE}_{pos}$ 的**正交旋转线性变换**（且旋转矩阵仅依赖相对距离 $k$，不依赖绝对位置 $pos$）。这直接启发了后来现代大模型的标准配置——**RoPE（Rotary Position Embedding）**。

---

## 三、云组会精读：复杂度、SOTA 成果与关键消融

### 1. Table 1：为什么是 Self-Attention？

| Layer Type | Complexity per Layer | Sequential Operations | Maximum Path Length |
| :--- | :---: | :---: | :---: |
| **Self-Attention** | $O(n^2 \cdot d)$ | **$O(1)$** | **$O(1)$** |
| Recurrent (RNN) | $O(n \cdot d^2)$ | $O(n)$ | $O(n)$ |
| Convolutional | $O(k \cdot n \cdot d^2)$ | $O(1)$ | $O(\log_k n)$ |
| Self-Attention (restricted) | $O(r \cdot n \cdot d)$ | $O(1)$ | $O(n/r)$ |

- **关键洞察**：2017 年机器翻译序列长度 $n \approx 50 \sim 100$，远小于表征维度 $d = 512$，因此 $O(n^2 d)$ **甚至比 RNN 的 $O(n d^2)$ 算得更少**，同时拿到 $O(1)$ 并行度与 $O(1)$ 全局路径！
- **反转视角**：进入长上下文时代（$n \gg d$，如 128K–1M tokens），$O(n^2 d)$ 成为核心瓶颈，催生了 FlashAttention、稀疏注意力、Mamba/线性注意力等整条效率研究脉络。

### 2. Table 2：算力碾压的 WMT 2014 成绩

- **EN-DE**：Transformer (big) 达到 **28.4 BLEU**，超过此前最强集成模型（ConvS2S Ensemble 26.36）超过 **2.0 BLEU**；仅用 8 块 P100 训练 **3.5 天**（$2.3 \times 10^{19}$ FLOPs）。
- **EN-FR**：Transformer (big) 达到 **41.8 BLEU**（原文表 2 数值，正文早期版本写作 41.0），训练开销不到当时最强单模型的 **1/4**。
- **Transformer (base)** 仅用 $3.3 \times 10^{18}$ FLOPs（8×P100 约 12 小时）就在 EN-DE 上拿到 **27.3 BLEU**，单模型吊打所有旧时代集成模型。

### 3. Table 3 消融实验：隐藏在表格里的工程真知

1. **Row (A) 注意力头数 $h$ 的倒 U 型曲线**：固定总维度 $d_{\text{model}} = 512$，单头（$h=1$）BLEU 从 25.8 暴跌至 24.9（-0.9）；但头数过多（$h=32, d_k=16$）也跌回 25.4。说明**子空间数量与单头几何容量之间存在最优平衡**。
2. **Row (B) 键维度 $d_k$ 的重要性**：把 $d_k$ 降到 16 后 BLEU 降至 25.1，作者直言"判断两者的兼容性并非易事，低维内积会损失匹配表达力"。
3. **Row (D) Label Smoothing ($\epsilon_{ls} = 0.1$) 的反直觉现象**：加入标签平滑后，验证集困惑度 **PPL 反而变差**（4.67 → 4.92），因为模型被刻意惩罚不要过于自信；但最终生成质量 **BLEU 却明显提升**（25.3 → 25.8）。
4. **Row (E) 位置编码对比**：可学习位置编码（25.7 BLEU）与正弦固定编码（25.8 BLEU）几乎打平。

---

## 四、批判性思考与现代 LLM 的演进分岔

回头以今日视角审视 2017 原版 Transformer，有四处设计已被现代大模型系统性革新：

1. **Post-LN → Pre-LN + RMSNorm**：原论文采用 $\text{LayerNorm}(x + \text{Sublayer}(x))$，深层网络梯度在残差主干上容易爆炸，极度依赖 4000 步 Warmup；现代 LLM 普遍采用 Pre-LN + RMSNorm，大幅提升百层深网训练稳定性。
2. **加法正弦 PE → RoPE（乘法旋转注入）**：原版把 PE 直接加到词向量上，位置与语义在第一层后迅速纠缠，长度外推较弱；RoPE 将原论文里的二维旋转矩阵直接作用在每层的 $Q, K$ 上，真正让点积天然只依赖相对距离 $m - n$。
3. **FFN ReLU → SwiGLU & KV Cache 瓶颈 → GQA / MLA**：门控激活提升了每参数知识容量；多头自回归推理时的 KV 显存带宽墙催生了 Grouped-Query Attention 与 Multi-head Latent Attention。
4. **三大经典分支的诞生（后续阅读主线）**：
   - **Encoder-only（双向 Self-Attention）** → **BERT**：擅长语义理解与判别任务；
   - **Decoder-only（Causal Masked Self-Attention）** → **GPT-1/2/3 → 现代统一 LLM 范式**：统一一切生成、推理与 Agent 决策；
   - **Encoder-Decoder** → **T5 / BART**：保留条件序列到序列结构。
