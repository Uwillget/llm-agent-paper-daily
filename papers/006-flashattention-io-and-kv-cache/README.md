# FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness (硬件感知注意力、Online Softmax 与 KV Cache / GQA, NeurIPS 2022)

> **论文信息**：Tri Dao, Daniel Y. Fu, Stefano Ermon, Atri Rudra, Christopher Ré (Stanford, NeurIPS 2022). *FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness*. [arXiv:2205.14135](https://arxiv.org/abs/2205.14135)（延伸融合：推理阶段自回归 KV Cache 显存墙与 *GQA: Training Generalized Multi-Query Transformer Models*, Ainslie et al. 2023）
>
> **模块定位**：基石课程第 6 讲（二次方复杂度突围、GPU 存储金字塔与现代训练/推理效率基石） | **原文 PDF**：[`paper.pdf`](paper.pdf) | **字幕文件**：[`subtitles.srt`](subtitles.srt) | **完整 1080p 讲解视频**：[`video.mp4`](video.mp4)

---

## 一、反直觉悬念：为什么算力降低到 $O(N)$ 的近似注意力反而没变快？

在第一讲原版 Transformer 的 Table 1 中，自注意力每层计算复杂度为 $O(N^2 d)$。为了突破长序列瓶颈，2019–2021 年涌现了数十篇稀疏注意力与线性近似注意力（如 Linformer、Performer、Reformer），理论上把浮点运算量 FLOPs 压到了 $O(N)$——**然而在真实 GPU 上实测，它们往往并不比标准注意力快，且精度明显受损！**

Tri Dao 指出了此前整个算法界忽视的物理真相：**现代 GPU 的算力增速远远超过了显存带宽增速，注意力机制的真正瓶颈根本不是计算（Compute-bound），而是显存读写（Memory-bound / IO-bound）！**

### GPU 存储金字塔（以 A100 为例，Figure 1 左）
- **片上高速缓存 SRAM**：带宽高达 **$19\ \mathrm{TB/s}$**，但容量极小，每个流多处理器仅有百余 KB（全卡共 **$20\ \mathrm{MB}$**）；
- **高带宽显存 HBM（即常说的 40GB / 80GB 显存）**：容量大（$40\sim 80\ \mathrm{GB}$），但带宽仅有 **$1.5\sim 2.0\ \mathrm{TB/s}$**（比 SRAM 慢整整一个数量级！）。

**标准 Attention 的致命硬伤**：为了算 $\mathbf{O} = \mathrm{softmax}(\mathbf{Q}\mathbf{K}^\top)\mathbf{V}$，PyTorch 标准实现必须把庞大的中间矩阵 $\mathbf{S} = \mathbf{Q}\mathbf{K}^\top \in \mathbb{R}^{N\times N}$ 和 $\mathbf{P} = \mathrm{softmax}(\mathbf{S}) \in \mathbb{R}^{N\times N}$ **反复写回慢速 HBM 再读出来**（加上 Mask、Dropout 共产生 $\Theta(Nd + N^2)$ 次 HBM 读写）！当 $N$ 很大时，GPU 绝大部分时间都在干等 HBM 搬运 $N\times N$ 矩阵！

---

## 二、第一性原理数学突破：Online Softmax 分块递推（零近似！）

如果能像矩阵乘法分块（Tiling）一样，把 $\mathbf{Q}, \mathbf{K}, \mathbf{V}$ 切成能塞进 $20\ \mathrm{MB}$ 片上 SRAM 的小块，在片上一次性算完直接写出最终结果 $\mathbf{O}$，**全程永不在 HBM 中实例化 $N\times N$ 矩阵**，就能把额外显存从 $O(N^2)$ 直接降为 **$O(N)$**！

**拦路虎**：$\mathrm{Softmax}$ 的分母 $\sum_{j=1}^N e^{s_{ij} - m_i}$ 与全局行最大值 $m_i = \max_j s_{ij}$ **耦合了一整行的全部 $N$ 列**！只把第 1 块 $\mathbf{K}_1$ 读进 SRAM 时，根本不知道后面第 2 块 $\mathbf{K}_2$ 里有没有更大的最大值！

### Online Softmax 精确重缩放恒等式（论文 Section 3.1）

FlashAttention 仅为每一行额外维护两个标量统计量——当前局部最大值 $m(x)$ 和局部指数和 $\ell(x) = \sum e^{x_i - m(x)}$。当新来一个分块 $x^{(2)}$ 时：

$$m_{\mathrm{new}} = \max\!\left(m^{(1)},\; m^{(2)}\right)$$

$$\ell_{\mathrm{new}} = e^{m^{(1)} - m_{\mathrm{new}}}\, \ell^{(1)} + e^{m^{(2)} - m_{\mathrm{new}}}\, \ell^{(2)}$$

$$\mathbf{O}_{\mathrm{new}} = \frac{1}{\ell_{\mathrm{new}}}\!\left(\ell^{(1)} e^{m^{(1)} - m_{\mathrm{new}}}\, \mathbf{O}_{\mathrm{old}} + e^{m^{(2)} - m_{\mathrm{new}}}\, \tilde{\mathbf{P}}^{(2)} \mathbf{V}^{(2)}\right)$$

**数学奇迹**：利用指数函数的乘法可分解性 $e^{a - c} = e^{a - b}\cdot e^{b - c}$，每当遇到新的更大值 $m_{\mathrm{new}}$，只需给之前累加的旧输出乘上一个修正系数 $e^{m_{\mathrm{old}} - m_{\mathrm{new}}}$，就能在遍历完最后一个分块时，得到**与标准全局 Softmax 逐比特等价的精确解（Zero Approximation）**！

---

## 三、重计算反直觉加速、IO 复杂度定理与推理 KV Cache / GQA

### 1. Figure 2 的经典反直觉表：FLOPs 变多，速度反而快 $5.7$ 倍！

在反向传播中，由于前向没有保存 $N\times N$ 的注意力矩阵 $\mathbf{P}$，FlashAttention 仅凭存下的 $O(N)$ 统计量 $(m, \ell)$ 在片上 SRAM 里**当场重算** $\mathbf{S}_{ij}, \mathbf{P}_{ij}$：
- 看原论文 **Figure 2 左表**：因为反向重算，总计算量从 $66.6\ \mathrm{GFLOPs}$ **增加**到了 $75.2\ \mathrm{GFLOPs}$；
- 但 HBM 显存读写量从 **$40.3\ \mathrm{GB}$ 暴降至 $4.4\ \mathrm{GB}$（减少 $9$ 倍！）**，端到端耗时从 **$41.7\ \mathrm{ms}$ 暴降至 $7.3\ \mathrm{ms}$**！
- **Theorem 2（IO 复杂度定理）**：将 HBM 访存复杂度从 $\Theta(Nd + N^2)$ 严格降低至 $\Theta\!\left(N^2 d^2 M^{-1}\right)$（其中 $M$ 为 SRAM 容量，$d^2 \ll M$），并证明这是任何精确注意力算法的渐近理论下界！

### 2. 从训练/预填充到自回归解码：KV Cache 显存带宽墙与 MQA / GQA

把视野拼齐现代大模型的**两个阶段**：
1. **训练与提示词预填充（Prefill）**：并行处理整段长度为 $N$ 的序列，瓶颈是 $N\times N$ 中间注意力矩阵 $\implies$ **由 FlashAttention 的 SRAM 分块融合彻底攻克**；
2. **自回归逐词解码（Decoding）**：每次只输入 $1$ 个新查询词 $\mathbf{q}_t \in \mathbb{R}^{1\times d}$，却必须从 HBM 把前面所有 $t$ 个历史位置的 **KV Cache**（$2 \times L \times n_{\mathrm{heads}} \times t \times d_h$）全部搬进芯片算一次向量-矩阵乘！算术强度极低，彻底卡死在 **HBM 容量与读取带宽墙**上。
3. **MQA $\to$ GQA（Grouped-Query Attention）的破局**：将 $h$ 个查询头分为 $g$ 组（$1 < g < h$），**同组内的多个 Query 头共享同一份 Key 头与 Value 头**！例如 $32$ 个查询头共享 $4$ 组 KV 头，**KV Cache 显存占用与每步 HBM 读取量瞬间直降 $8$ 倍**，而精度几乎无损追平标准 MHA（后来 DeepSeek-V2/V3 更进一步将 KV 联合低秩压缩为潜在向量 **MLA**）。
