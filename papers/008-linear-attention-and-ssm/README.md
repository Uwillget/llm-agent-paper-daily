# Transformers are RNNs: Fast Autoregressive Transformers with Linear Attention (线性注意力、Transformer-RNN 对偶与现代 Mamba / SSM 演进, ICML 2020)

> **论文信息**：Angelos Katharopoulos, Apoorv Vyas, Nikolaos Pappas, François Fleuret (Idiap Research Institute, EPFL, University of Washington, University of Geneva, ICML 2020). *Transformers are RNNs: Fast Autoregressive Transformers with Linear Attention*. [arXiv:2006.16236](https://arxiv.org/abs/2006.16236)（延伸融合：现代次二次方序列建模演进——Gated Linear Attention、Mamba Selective SSM、DeltaNet 与 Hybrid Transformer-SSM 架构）
>
> **模块定位**：核心架构精读（突破 $O(N^2)$ 计算与 $O(N)$ KV Cache 双重天花板、揭秘 Transformer 与 RNN 的数学对偶） | **原文 PDF**：[`paper.pdf`](paper.pdf) | **字幕文件**：[`subtitles.srt`](subtitles.srt) | **完整 1080p 讲解视频**：[`video.mp4`](video.mp4)

---

## 一、跨越 FlashAttention 之后：尚未打破的两道根本天花板

FlashAttention 通过片上 SRAM 分块与 Online Softmax 攻克了显存读写 IO 墙，将精确注意力的额外显存从 $O(N^2)$ 压缩至 $O(N)$。但在**算法复杂度本身**，标准 Softmax 注意力依然面临两道无法绕过的数学天花板：

1. **训练与预填充算力仍是二次方**：无论底层算子怎么融合，计算 $\mathrm{softmax}(QK^\top / \sqrt{d})V$ 的总浮点运算量始终是 **$O(N^2 d)$**，序列拉长 $10$ 倍，算力暴涨 $100$ 倍；
2. **自回归解码的 KV Cache 随长度无限膨胀**：每生成 $1$ 个新词，必须保存并读取前面全部 $t$ 个历史词元的键与值，显存占用与单步读取量随上下文长度 **$O(N)$ 线性增长**。

由此引出一个直击架构本质的追问：**能否让模型在训练时像 Transformer 一样全序列并行，在推理时却像 RNN 一样只维护一块固定大小的隐状态——实现与序列长度无关的 $O(1)$ 恒定解码显存与算力？**

---

## 二、第一性原理：核函数分解与矩阵乘法结合律 ($O(N^2 d) \to O(N d^2)$)

论文 Section 3.1–3.2 从广义相似度视角重新审视自注意力（论文 Eq. 3）：

$$V'_i = \frac{\sum_{j=1}^N \mathrm{sim}(Q_i, K_j)\, V_j}{\sum_{j=1}^N \mathrm{sim}(Q_i, K_j)}$$

标准 Softmax 注意力取 $\mathrm{sim}(q, k) = \exp\!\left(\frac{q^\top k}{\sqrt{d}}\right)$。由于指数核对应**无穷维**特征空间，无法将 $Q_i$ 与 $K_j$ 拆开。

### 核特征映射与结合律重排（论文 Eq. 4–6）

只需保证相似度函数非负，就可替换为任意有限维正核函数 $\mathrm{sim}(q, k) = \phi(q)^\top \phi(k)$（其中 $\phi: \mathbb{R}^d \to \mathbb{R}_+^c$）。代入后直接利用**矩阵乘法结合律**改变括号顺序：

$$V'_i = \frac{\sum_{j=1}^N \phi(Q_i)^\top \phi(K_j)\, V_j^\top}{\sum_{j=1}^N \phi(Q_i)^\top \phi(K_j)} = \frac{\phi(Q_i)^\top \sum_{j=1}^N \phi(K_j) V_j^\top}{\phi(Q_i)^\top \sum_{j=1}^N \phi(K_j)}$$

写成矩阵形式即为整篇论文最核心的一行恒等式（Eq. 6）：

$$\Bigl(\phi(Q)\,\phi(K)^\top\Bigr) V \;=\; \phi(Q)\,\Bigl(\phi(K)^\top V\Bigr)$$

- **左式（标准顺序）**：先算 $\phi(Q)\phi(K)^\top \in \mathbb{R}^{N\times N}$，再乘 $V \in \mathbb{R}^{N\times d}$ $\implies$ 计算复杂度 **$O(N^2 d)$**；
- **右式（结合律重排）**：先沿序列维度压缩出键值外积矩阵 $\phi(K)^\top V \in \mathbb{R}^{d\times d}$，再供所有 $N$ 个查询一次乘完 $\implies$ 计算复杂度骤降为 **$O(N d^2)$**（一般特征维 $C$ 时为 $O(N C M)$）！

当序列长度 $N \gg d$（例如头维度 $d=64$，序列长度 $N=65{,}536$）时，计算量与显存从二次方彻底降维为严格的**线性 $O(N)$**。

---

## 三、Transformer-RNN 对偶定理：因果前缀和化 KV Cache 为固定矩阵状态

在自回归生成任务中，位置 $i$ 只能看到 $j \le i$ 的历史词元（因果掩码，Eq. 8–12）。将分子与分母中的求和上限改为 $i$，并定义两个**因果前缀累积状态**：

$$S_i = \sum_{j=1}^i \phi(K_j)\, V_j^\top = S_{i-1} + \phi(K_i)\, V_i^\top \;\in\; \mathbb{R}^{d\times d}$$

$$Z_i = \sum_{j=1}^i \phi(K_j) = Z_{i-1} + \phi(K_i) \;\in\; \mathbb{R}^{d}$$

此时第 $i$ 步输出直接写成对这两个隐状态的查询（Eq. 12）：

$$V'_i = \frac{\phi(Q_i)^\top S_i}{\phi(Q_i)^\top Z_i}$$

### 论文 Section 3.4（Eq. 16–20）：任意因果 Transformer 皆为 RNN

令初始状态 $s_0 = 0,\; z_0 = 0$，单层因果 Transformer 的前向递推完全等价于一个循环神经网络：

$$s_i = s_{i-1} + \phi(x_i W_K)(x_i W_V)^\top, \qquad z_i = z_{i-1} + \phi(x_i W_K)$$

$$y_i = f_l\!\left(\frac{\phi(x_i W_Q)^\top s_i}{\phi(x_i W_Q)^\top z_i} + x_i\right)$$

这一数学对偶揭示了**鱼与熊掌兼得的双重形态（Dual Form）**：
- **训练期（并行形态）**：已知完整序列，可通过并行前缀扫描或分块矩阵乘充分榨干 GPU 张量核心；
- **自回归推理期（循环形态）**：彻底抛弃随长度无限膨胀的 $O(N d)$ KV Cache！无论生成第 $10$ 个词还是第 $100$ 万个词，只需在原地维护固定大小的 $d\times d$ 记忆矩阵 $S_i$ 与向量 $Z_i$，单步计算量恒为 $O(d^2)$、单步显存恒为 **$O(1)$（与序列长度无关）**！

---

## 四、关键工程细节：$\mathrm{ELU}+1$ 特征映射与恒定显存因果反向传播

### 1. 为什么选择 $\phi(x) = \mathrm{elu}(x) + 1$？（Eq. 7）

$$\phi(x) = \mathrm{elu}(x) + 1 = \begin{cases} x + 1, & x > 0 \\ e^x, & x \le 0 \end{cases}$$

- **严格正值保证**：任意输入均满足 $\phi(x) > 0$，保证所有注意力权重非负且分母 $\phi(Q_i)^\top Z_i$ 永不为零或变号；
- **负半轴梯度不死亡**：相较于 $\mathrm{ReLU}(x)$ 在 $x < 0$ 时梯度恒为 $0$，$\mathrm{ELU}+1$ 保留平滑指数梯度，训练收敛更稳健；
- **维度不膨胀**：保持特征维度 $C = D$，单层计算量仅为 $O(N D M)$（无需承担二次多项式核的 $O(N D^2 M)$ 代价）。

### 2. Algorithm 1：自定义双向累加梯度核，避免 $O(N d^2)$ 显存爆炸（Eq. 13–15）

若直接在 PyTorch 中用 `cumsum` 构造因果前向传播，自动微分框架必须把每一个时间步的 $S_i \in \mathbb{R}^{d\times d}$ 全部缓存在显存中，导致显存占用暴增至 $O(N d^2)$！

论文 Section 3.3.1 与 **Algorithm 1** 推导出无需保存历史 $S_i$ 的流式反向传播公式（设 $G_i = \nabla_{\bar{V}_i}\mathcal{L}$）：

$$\nabla_{\phi(Q_i)}\mathcal{L} = G_i \left(\sum_{j=1}^i \phi(K_j) V_j^\top\right)^\top \quad (\text{正向 } i = 1 \to N \text{ 累加})$$

$$\nabla_{\phi(K_i)}\mathcal{L} = \left(\sum_{j=i}^N \phi(Q_j) G_j^\top\right) V_i, \qquad \nabla_{V_i}\mathcal{L} = \left(\sum_{j=i}^N \phi(Q_j) G_j^\top\right)^\top \phi(K_i) \quad (\text{反向 } i = N \to 1 \text{ 累加})$$

只需维护一块随循环原地覆写的 $d\times d$ 累加矩阵（前向扫一遍算 $\nabla Q$，反向扫一遍算 $\nabla K, \nabla V$，类似 RNN 的 BPTT），仅用约 $200$ 行定制 CUDA 代码就将因果线性注意力的训练显存压回严格的 **$O(N d)$**。

---

## 五、原论文核心实验精读

1. **计算耗时与 GPU 显存扩展（Figure 1, GTX 1080 Ti 11GB）**：
   - 标准 Softmax 注意力呈陡峭二次方上升，在 $N = 4{,}096\ (2^{12})$ 即显存溢出（OOM）；Reformer (`lsh-4/8`) 止步于 $N = 16{,}384\ (2^{14})$；
   - Linear Attention 在时间与显存上严格呈斜率为 $1$ 的直线，平滑扩展至 **$N = 65{,}536\ (2^{16})$**，全区间耗时最低、显存最省。
2. **像素级自回归图像生成（Table 1、Table 2 与附录 Table 4）**：
   - **MNIST ($N=784$)**：测试集 Bits/dim 达 $0.644$（逼近 Softmax 的 $0.621$），吞吐量高达 **$142.8\ \text{img/s}$**——比无缓存 Softmax ($0.45$) 快 **$317\times$**，即便对比带完整 KV Cache 的 `Stateful-softmax` ($7.56$) 仍快 **$18.9\times$**，单卡可并发生成 $10{,}000$ 张图像；
   - **CIFAR-10 ($N=3{,}072$)**：在同为 $7$ 天单卡训练预算下，Linear 多跑 $3\times$ 轮次，Bits/dim 达 **$3.40$**（优于 Softmax 的 $3.47$），吞吐量 **$17.85\ \text{img/s}$**——比无缓存 Softmax ($0.004$) 快 **$4{,}462\times$**，比带 KV Cache 的 `Stateful-softmax` ($0.32$) 仍快 **$55.8\times$**！
3. **非自回归语音识别（WSJ 数据集，Table 3 & Figure 5c）**：
   - 每轮训练仅需 **$824\ \text{s}$**，比 Softmax ($2{,}711\ \text{s}$) 快 **$3.3\times$**；验证音素错误率（PER）为 **$8.08\%$**，显著胜过 Bi-LSTM ($10.94\%$) 和 Reformer ($9.33\%$)；
   - **关键伏笔**：与标准 Softmax 的 **$5.12\%$ PER** 相比，线性注意力仍存在肉眼可见的精度鸿沟！

---

## 六、批判性反思与现代大爆发：从纯加法线性注意力到门控衰减、Mamba SSM、DeltaNet 与混合架构

### 致命瓶颈：固定容量的“无遗忘加法溢出”（Memory Capacity Bottleneck）

观察原版线性注意力的核心更新公式：

$$S_t = S_{t-1} + \phi(K_t) V_t^\top$$

因为每一条新记忆都是**等权重纯加法**叠加进同一块固定大小的 $d\times d$ 矩阵，模型既**无法主动遗忘过期噪音**，也**无法定向擦除旧键**！由线性代数秩的限制可知，一块 $d\times d$ 矩阵最多无冲突地存储约 $d$ 组正交键值对；一旦上下文拉长到数千上万词元，历史外积不断叠加产生严重串扰，导致纯线性注意力在**精确联想回忆（Associative Recall）与大海捞针（Needle-in-a-Haystack）**任务上大幅落后于 Softmax 注意力。

### 2023–2025 现代次二次方架构的四步破局

为了保留 $O(1)$ 恒定推理状态与并行训练红利，同时攻克记忆容量溢出，现代序列建模演化出四条高度统一的路线：

1. **门控选择性遗忘（Gated Linear Attention / RetNet / RWKV）**：
   在状态递推前乘上数据依赖的衰减门 $G_t \in (0, 1)^{d\times d}$：
   $$S_t = G_t \odot S_{t-1} + k_t v_t^\top$$
   让模型像 LSTM 一样根据当前输入动态衰减过期记忆、腾出矩阵容量；配合硬件感知的**分块并行形式（Chunkwise Parallel / FlashLinearAttention）**，在 GPU Tensor Core 上做到兼顾高速与高表达力。
2. **选择性状态空间模型 Mamba / Mamba-2（Selective SSM & SSD）**：
   从连续时间状态空间方程 $h'(t) = A h(t) + B x(t)$ 出发，让离散化步长 $\Delta_t$ 与投影矩阵 $B_t, C_t$ 成为输入的函数（选择性遗忘与写入）。Mamba-2 更在理论上建立了**结构化状态空间对偶（SSD）**，证明带标量衰减门 $a_t$ 的线性注意力 $S_t = a_t S_{t-1} + k_t v_t^\top$ 与选择性 SSM 在数学上严格同构！
3. **在线误差修正覆写（DeltaNet / Gated DeltaNet）**：
   引入“快速权重增量规则（Delta Rule）”——在写入新值 $v_t$ 前先减去矩阵对当前键的旧预测 $S_{t-1} k_t$：
   $$S_t = \alpha_t\, S_{t-1}\bigl(I - \beta_t k_t k_t^\top\bigr) + \beta_t v_t k_t^\top$$
   实现按 key 定向精准覆写旧记忆，显著提升长程键值检索与大海捞针能力。
4. **工业界终极共识：混合注意力-SSM 架构（Hybrid Transformer-SSM）**：
   既然固定状态擅长低成本线性推进、而 Softmax KV Cache 擅长无损精确点查，现代超长上下文前沿模型（如 Jamba、Zamba、MiniMax-01、Qwen3-Next 等）普遍采用**混合叠层设计**——以门控线性注意力 / Mamba 层为主干（占 $75\%\sim 87.5\%$）实现极致吞吐与极低显存，每隔若干层穿插 $1$ 层标准 Softmax 注意力作为全局精确检索锚点，真正兼具 $O(N)$ 效率与无损长程记忆！
