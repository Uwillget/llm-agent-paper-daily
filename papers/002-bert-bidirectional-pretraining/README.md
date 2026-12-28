# BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding (NAACL 2019 / arXiv 2018)

> **论文信息**：Jacob Devlin, Ming-Wei Chang, Kenton Lee, Kristina Toutanova (Google AI Language). *BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding*. NAACL 2019 (arXiv 2018). [arXiv:1810.04805](https://arxiv.org/abs/1810.04805)
>
> **模块定位**：基石课程第 2 讲（双向编码器与掩码语言模型深潜） | **原文 PDF**：[`paper.pdf`](paper.pdf) | **字幕文件**：[`subtitles.srt`](subtitles.srt) | **完整 1080p 讲解视频**：[`video.mp4`](video.mp4)

---

## 一、核心问题：为什么“深度双向预训练”在 2018 年之前是个死结？

在原版 Transformer（*Attention Is All You Need*）中，左侧 **Encoder** 天然拥有全局双向注意力（每个位置可以同时看到左侧和右侧所有词元），右侧 **Decoder** 则受限于下三角因果掩码（只能看左侧历史）。

然而当研究者试图在海量无标注文本上做语言模型预训练时，却撞上了一个看似无解的**双向信息泄漏悖论（See-Itself Paradox）**：

- 标准自回归语言模型优化条件概率 $P(x_t \mid x_1, \dots, x_{t-1})$，依靠单向因果掩码防止目标词 $x_t$ 偷看到自己。
- 如果直接去掉掩码、叠上多层双向 Self-Attention：在第 1 层，位置 $t$ 的信息扩散到相邻位置 $t-1$ 和 $t+1$；到了第 2 层，位置 $t$ 再去聚合 $t-1$ 和 $t+1$ 时，**自己的真实词向量已经顺着双向图回流到了自身**！模型只需学一个恒等捷径就能拿到 $100\%$ 准确率，根本学不到任何上下文语义表征。
- 此前 ELMo 的妥协方案是分别独立训练一个从左到右 LSTM 和一个从右到左 LSTM，仅在顶层做浅层向量拼接 $h_t = [\overrightarrow{h}_t ; \overleftarrow{h}_t]$——但**在中间每一层内部，左右两侧上下文从未真正发生过交叉交互**。

---

## 二、第一性原理直觉：MLM 与 80-10-10 掩码博弈

### 1. Masked Language Model (MLM)：用输入端挖空打破跨层回流

BERT 的破局之道极其干净：**既然多层双向图里只要输入端存在 $x_t$ 就会跨层泄漏，那就干脆在输入端直接把 $15\%$ 的词元抹掉（完形填空 / Cloze Task）！**

$$\mathcal{L}_{\mathrm{MLM}}(\theta) = -\sum_{i \in \mathcal{M}} \log P_\theta\!\left(x_i \;\middle|\; \tilde{\mathbf{x}}\right)$$

由于被预测位置 $i \in \mathcal{M}$ 在第 0 层输入时根本没有真实词向量 $x_i$，哪怕上面堆叠 $L=12$ 或 $24$ 层完全无掩码的双向 Self-Attention，信息在任意层任意方向自由流动，也绝无可能发生“自己看见自己”的作弊捷径，迫使模型必须在每一层联合左右全局上下文来推理缺失词元。

### 2. 为什么要设计看似繁琐的 80% - 10% - 10% 替换策略？

如果把选中的 $15\%$ 词元 $100\%$ 全部替换成特殊符号 `[MASK]`，会引发严重的**预训练与微调分布不一致（Pre-train / Fine-tune Mismatch）**：下游真实任务输入里**从来不会出现 `[MASK]` 词元**！

BERT 对选中的 $15\%$ 目标位置设计了精巧的三态随机扰动：
- **$80\%$ 概率替换为 `[MASK]`**：保留核心完形填空推理压力；
- **$10\%$ 概率替换为词表随机词（Random Token）**：注入噪声，迫使模型不能轻信输入词本身，必须时刻用双向上下文做纠错校验；
- **$10\%$ 概率保持原词不变（Unchanged）**：让模型学习真实未遮挡词元的上下文表征，且由于模型**不知道哪一个词是真词、哪一个是 $10\%$ 随机假词**，它被迫对句子里的**每一个位置**都维持高质量的双向语义编码！

---

## 三、架构与原文图表精读

### 1. 三合一输入表征（Figure 2）与统一任务接口（Figure 1 & 4）

$$\mathbf{E}_{\text{input}}(i) = \mathbf{E}_{\text{token}}(i) + \mathbf{E}_{\text{segment}}(A/B) + \mathbf{E}_{\text{position}}(i)$$

- 通过引入句首聚合词元 `[CLS]`（输出隐状态 $\mathbf{C} \in \mathbb{R}^H$ 用于句子/句对分类）与分隔词元 `[SEP]` + 句段嵌入 $\mathbf{E}_A / \mathbf{E}_B$，BERT 第一次用**完全相同的单塔编码器骨干**，无需为特定任务设计专属复杂拓扑，仅靠顶层一个线性层就统一了：
  1. 单句分类（情感/语法可接受度 CoLA）；
  2. 句对蕴含与语义匹配（MNLI / QQP：两句拼接后在每一层直接做双向 Cross-Attention！）；
  3. 抽取式阅读理解（SQuAD：预测答案片段的起止位置概率 $P_{\text{start}}(i), P_{\text{end}}(j)$）；
  4. 序列标注（NER：逐词元分类）。

### 2. 核心消融实验密码（Table 5、Figure 5 与 Table 8）

1. **Table 5（深度双向的决定性证据）**：在完全相同的数据、参数量（$110\mathrm{M}$）与训练预算下，将双向 MLM（`No NSP`）退化为单向自回归（`LTR & No NSP`），MRPC 从 $86.5$ 暴跌至 $77.5$，SQuAD F1 从 **$87.9$ 断崖式暴跌至 $77.8$（$-10.1$ 分！）**；哪怕在顶层硬加一层随机初始化的 BiLSTM，也远追不上深度双向表征。
2. **Figure 5（训练效率代价 vs 表征上限）**：MLM 每步只有 $15\%$ 的词元产生损失梯度，因此早期收敛确实略慢于每个词都算损失的 LTR 模型；但从约 $10\mathrm{K}$ 步起，MLM 在下游准确率上便全面反超并一路拉开鸿沟。
3. **Table 8（80-10-10 消融验证）**：若采用 $100\%$ `[MASK]`，在冻结特征提取（Feature-based NER）场景下性能显著滑坡（$94.9 \to 94.0$），直接印证了消除预训练-下游分布鸿沟的必要性。

---

## 四、批判性复盘与后续演进

1. **NSP（下一句预测）的历史局限**：原论文引入二分类 NSP 任务，但后续 **RoBERTa**（Liu et al., 2019）通过严格消融证明：NSP 负样本来自不同文档，模型其实靠“主题词差异”就能轻易猜对，根本没学到篇章逻辑连贯性；去掉 NSP 并改用动态掩码与长连续文本块效果反而更好。
2. **独立性假设与自回归生成的缺失**：MLM 假设同一批被掩码词元之间条件独立 $P(x_{m_1}, x_{m_2} \mid \tilde{\mathbf{x}}) \approx P(x_{m_1}\mid\tilde{\mathbf{x}})P(x_{m_2}\mid\tilde{\mathbf{x}})$，且没有因果链式分解 $\prod_t P(x_t\mid x_{<t})$，因此 BERT 无法自然地做开放式长文本自回归生成（催生了后来 XLNet 的排列语言模型与现代 Diffusion LLM 的掩码迭代解码复兴）。
3. **在现代大模型生态中的持久生态位**：虽然开放生成与推理主干被 Decoder-only（GPT 路线）接管，但 BERT 开创的双向 Encoder 依然是今天 **RAG 稠密向量检索（Dense Embedding / BGE）、Cross-Encoder 精排（Reranker）以及多模态视觉编码器（ViT / SigLIP）** 不可替代的基石。
