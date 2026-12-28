# On Layer Normalization in the Transformer Architecture (Pre-LN 梯度动力学、RMSNorm 与 SwiGLU 前馈层, ICML 2020)

> **论文信息**：Ruibin Xiong, Yunchang Yang, Di He, Kai Zheng, Shuxin Zheng, Chen Xing, Huishuai Zhang, Yanyan Lan, Liwei Wang, Tie-Yan Liu. *On Layer Normalization in the Transformer Architecture*. ICML 2020. [arXiv:2002.04745](https://arxiv.org/abs/2002.04745)（延伸融合：*Root Mean Square Layer Normalization*, Zhang & Sennrich 2019; *GLU Variants Improve Transformer*, Noam Shazeer 2020）
>
> **模块定位**：基石课程第 5 讲（深层残差梯度动力学、Warmup 本质与现代 Transformer Block 解剖） | **原文 PDF**：[`paper.pdf`](paper.pdf) | **字幕文件**：[`subtitles.srt`](subtitles.srt) | **完整 1080p 讲解视频**：[`video.mp4`](video.mp4)

---

## 一、历史悬案：为什么 2017 原版 Transformer 离开 Warmup 就立刻崩溃？

在 CNN（ResNet）和 RNN 时代，训练深度网络通常一上来就可以给一个较大的初始学习率；唯独 2017 年原版 Transformer 引入了一条极其脆弱的铁律——必须在训练前 $T_{\mathrm{warmup}} = 4000$ 步将学习率从 $0$ 极其缓慢地线性拉起。

原论文 Figure 2 给出了触目惊心的实证：
- 在 IWSLT14 德英翻译上，去掉 Warmup 后，原版 Post-LN Transformer 的 BLEU 从 **$34+$ 直接暴跌至 $8.45$**（完全发散崩溃）；
- 当时不少人误以为这是因为 Adam 优化器早期二阶动量方差不稳定（如 RAdam 的猜想），但作者把优化器换成**最朴素的 SGD** 后，无 Warmup 的 Post-LN **依然彻底崩盘（BLEU 接近 0）**！这证明病根根本不在优化器，而在 **Post-LN 的网络拓扑本身**。

---

## 二、第一性原理均值场推导：Post-LN vs Pre-LN 的梯度生死线

对比两种残差归一化位置（Figure 1 & Table 1）：
- **Post-LN（原版）**：$x_{l+1} = \mathrm{LN}\!\left(x_l + \mathrm{Sublayer}(x_l)\right)$ —— 归一化卡在**残差主干**上；
- **Pre-LN（现代主流）**：$x_{l+1} = x_l + \mathrm{Sublayer}\!\left(\mathrm{LN}(x_l)\right)$，并在最后一层输出前加 `Final LN` —— 归一化退入**残差支路**，主干是一条纯粹的恒等加法直通车！

### 1. 前向方差膨胀与 Post-LN 的“主干重缩放诅咒”

在初始化时刻，设主干输入方差为 $1$，子层输出方差也为 $\mathcal{O}(1)$：
- 在 **Post-LN** 中，每次残差相加后方差变为 $1 + \sigma^2 > 1$，紧接着主干上的 $\mathrm{LN}$ 强行除以 $\sqrt{1+\sigma^2}$ 把总方差压回 $1$。这意味着**越底层的输入信号，每往上传一层就被衰减一次 $\frac{1}{\sqrt{1+\sigma^2}}$**，经过 $L$ 层后底层信号按指数级 $(1+\sigma^2)^{-L/2}$ 被稀释；反向传播时，梯度每往下传一层同样被 $\mathrm{LN}$ 的雅可比矩阵指数级削弱！
- 而在 **Pre-LN** 中，主干不经过任何 $\mathrm{LN}$，第 $L$ 层主干方差随深度呈温和的**线性增长** $\mathrm{Var}(x_L) = \mathcal{O}(L)$；到了顶层 `Final LN` 时，雅可比矩阵自带因子 $\frac{1}{\sqrt{L}}$，而反向梯度沿着残差主干 $\frac{\partial x_L}{\partial x_l} = \mathbf{I} + \sum \dots$ **无损恒等直达任意底层**！

### 2. Theorem 1（顶层梯度范数定理）与 Figure 3

论文通过均值场理论严格证明了初始化时最后一层 FFN 权重 $W^{2,L}$ 的梯度期望范数上界（Theorem 1）：

$$\text{Post-LN:}\quad \left\|\frac{\partial \tilde{\mathcal{L}}}{\partial W^{2,L}}\right\|_F \le \mathcal{O}\!\left(d\sqrt{\ln d}\right) \qquad\text{vs.}\qquad \text{Pre-LN:}\quad \left\|\frac{\partial \tilde{\mathcal{L}}}{\partial W^{2,L}}\right\|_F \le \mathcal{O}\!\left(d\sqrt{\frac{\ln d}{L}}\right)$$

- 看 Figure 3：在 **Post-LN** 中，顶层梯度巨大且**不随深度 $L$ 减小**，而越往底层梯度呈指数衰减（头重脚轻！一旦初始学习率稍大，顶层瞬间参数爆炸）；
- 在 **Pre-LN** 中，从第 $1$ 层到第 $L$ 层梯度分布均匀平坦，且随深度 $L$ 自动按 $1/\sqrt{L}$ 温和缩放！因此 **Pre-LN 彻底摆脱了对 Warmup 的依赖**，在 BERT 预训练上直接提速 **$40\%$**（Figure 5：$500\mathrm{k}$ 步即追平 Post-LN $700\mathrm{k}$ 步的验证损失）！

---

## 三、现代 Transformer Block 的进一步进化：RMSNorm、DeepNorm 与 SwiGLU

### 1. 从 LayerNorm 到 RMSNorm（均方根归一化）

标准 LayerNorm 先减均值 $\mu$ 再除标准差 $\sigma$；Zhang & Sennrich (2019) 证明 LayerNorm 的成功主要来自**缩放不变性（Re-scaling invariance）**而非平移不变性（Re-centering）。**RMSNorm** 直接砍掉均值计算与偏置项 $\beta$：

$$\mathrm{RMSNorm}(\mathbf{x}) = \frac{\mathbf{x}}{\sqrt{\frac{1}{d}\sum_{i=1}^d x_i^2 + \epsilon}} \odot \boldsymbol{\gamma}$$

效果与 LayerNorm 完全持平，但减少了约 $7\%\sim 40\%$ 的归约访存开销，成为 Llama / Qwen / DeepSeek 的统一标准。（注：在超深百层以上网络中，Pre-LN 也可能出现“深层支路贡献被主干大方差稀释”的现象，催生了残差缩放与 QK-Norm / Sandwich-LN 等精细改进。）

### 2. 前馈层的进化：键值记忆机理与 SwiGLU 门控激活

- **FFN 的键值记忆本质**（Geva et al., 2021）：两层 FFN $\sigma(\mathbf{x}\mathbf{W}_1)\mathbf{W}_2 = \sum_{j=1}^{d_{\mathrm{ff}}} \sigma(\mathbf{x}\cdot \mathbf{k}_j)\mathbf{v}_j$ 本质上是一个拥有 $d_{\mathrm{ff}}$ 个槽位的**静态知识键值记忆库**——第一层行向量匹配输入特征模式，第二层列向量读出事实知识。
- **SwiGLU 门控线性单元**（Shazeer, 2020）：用双路门控乘法取代单路 ReLU 截断：
  $$\mathrm{SwiGLU}(\mathbf{x}) = \left(\mathrm{Swish}_1(\mathbf{x}\mathbf{W}_{\mathrm{gate}}) \odot (\mathbf{x}\mathbf{W}_{\mathrm{up}})\right) \mathbf{W}_{\mathrm{down}}$$
  为了让三矩阵参数量与传统两矩阵（$d_{\mathrm{ff}} = 4d$，参数 $8d^2$）严格相等，现代大模型将中间维度设为 $d_{\mathrm{ff}} = \frac{8}{3}d$（向上取整对齐硬件倍数，总参数仍为 $3 \times \frac{8}{3}d^2 = 8d^2$），利用平滑门控与二阶交互显著提升了每参数知识密度。
