# RoFormer: Enhanced Transformer with Rotary Position Embedding (RoPE, 2021)

> **论文信息**：Jianlin Su, Yu Lu, Shengfeng Pan, Ahmed Murtadha, Bo Wen, Yunfeng Liu (Zhuiyi Technology, 2021). *RoFormer: Enhanced Transformer with Rotary Position Embedding*. Neurocomputing / [arXiv:2104.09864](https://arxiv.org/abs/2104.09864)
>
> **模块定位**：基石课程第 4 讲（旋转位置编码 RoPE 第一性原理推导与长上下文几何） | **原文 PDF**：[`paper.pdf`](paper.pdf) | **字幕文件**：[`subtitles.srt`](subtitles.srt) | **完整 1080p 讲解视频**：[`video.mp4`](video.mp4)

---

## 一、核心痛点：为什么加法位置编码（$\mathbf{x}_m + \mathbf{p}_m$）不够纯粹？

在原版 Transformer 与 BERT / GPT-2 中，位置编码都是在第 0 层输入端与词向量**直接相加**（$\tilde{\mathbf{x}}_m = \mathbf{x}_m + \mathbf{p}_m$）。把注意力内积 $\mathbf{q}_m^\top \mathbf{k}_n$ 展开（原论文公式 6）：

$$\mathbf{q}_m^\top \mathbf{k}_n = \mathbf{x}_m^\top \mathbf{W}_q^\top \mathbf{W}_k \mathbf{x}_n + \mathbf{x}_m^\top \mathbf{W}_q^\top \mathbf{W}_k \mathbf{p}_n + \mathbf{p}_m^\top \mathbf{W}_q^\top \mathbf{W}_k \mathbf{x}_n + \mathbf{p}_m^\top \mathbf{W}_q^\top \mathbf{W}_k \mathbf{p}_n$$

1. **语义与绝对位置交叉污染**：展开式中混入了四项交叉耦合，位置信息与词义共用同一套投影矩阵 $\mathbf{W}_q, \mathbf{W}_k$，经过多层非线性 FFN 后绝对位置信号逐渐模糊退化，且完全破坏了绝对坐标与相对距离的纯粹分离。
2. **传统相对位置编码（Shaw / T5 / DeBERTa）的代价**：直接在注意力矩阵上加相对偏置 $b_{m-n}$ 或修改展开项，不仅打破了自注意力的标准内积形式（导致**无法兼容 $O(N)$ 线性注意力**），还在 KV Cache 缓存与长文本外推时引入额外工程负担。

---

## 二、第一性原理推导：用复平面方程“算”出 RoPE（Section 3.1 – 3.4.1）

苏剑林没有靠拍脑袋猜公式，而是直接写下了一个极其优美的**第一性原理泛函方程（公式 11）**：
我们能否找到对单点独立施加的位置变换 $\mathbf{q}_m = f_q(\mathbf{x}_m, m)$ 与 $\mathbf{k}_n = f_k(\mathbf{x}_n, n)$，使得**两者的内积严格只依赖词向量本身与相对距离 $(m - n)$**？

$$\left\langle f_q(\mathbf{x}_m, m),\; f_k(\mathbf{x}_n, n) \right\rangle = g(\mathbf{x}_m, \mathbf{x}_n, m - n)$$

### 1. 二维复平面极坐标唯一解推导

先在二维空间 $d=2$ 中，将二维实向量 $(u_1, u_2)$ 等价看作复数 $u_1 + i u_2 = \|u\| e^{i\theta}$，两个向量的实数内积恰好等于复数共轭乘积的实部 $\langle z_1, z_2 \rangle = \mathrm{Re}[z_1 z_2^*]$。
将待求函数写成极坐标形式 $f_{\{q,k\}}(\mathbf{x}_m, m) = R_{\{q,k\}}(\mathbf{x}_m, m)\, e^{i\Theta_{\{q,k\}}(\mathbf{x}_m, m)}$：

1. **模长守恒（径向方程）**：令 $m = n$，利用初始条件 $f(\mathbf{x}, 0) = \mathbf{W}\mathbf{x}$ 可立即解出 $R_q(\mathbf{x}_m, m) = \|\mathbf{q}_m\|$，$R_k(\mathbf{x}_n, n) = \|\mathbf{k}_n\|$——**位置编码绝不改变向量的模长（能量守恒）**！
2. **相位等差（角向方程）**：由 $\Theta_k(n) - \Theta_q(m) = \Theta_g(n - m)$，令 $n = m + 1$ 可得相邻位置相位差 $\phi(m+1) - \phi(m) = \theta$ 为常数，因此位置相位必然是等差线性函数 $\phi(m) = m\theta$！

于是唯一极简解自然涌现（公式 12–13）：

$$f_q(\mathbf{x}_m, m) = (\mathbf{W}_q \mathbf{x}_m)\, e^{i m \theta} = \begin{pmatrix} \cos m\theta & -\sin m\theta \\ \sin m\theta & \cos m\theta \end{pmatrix} \mathbf{W}_q \mathbf{x}_m$$

此时注意力内积自动满足：
$$\langle \mathbf{q}_m, \mathbf{k}_n \rangle = \mathrm{Re}\!\left[(\mathbf{W}_q \mathbf{x}_m)(\mathbf{W}_k \mathbf{x}_n)^* e^{i(m-n)\theta}\right]$$
**绝对位置 $m, n$ 在单侧独立乘性旋转注入，而在点积的一瞬间，$m$ 与 $-n$ 相消，只留下纯粹的相对距离 $(m - n)$！**

---

## 三、高维推广、$O(d)$ 极速实现与三大黄金性质

### 1. $d$ 维分块旋转与 $O(d)$ 逐元素实现（公式 15 & 公式 34）

将偶数维 $d$ 拆分为 $d/2$ 个独立的二维复平面子空间，频率沿用几何级数 $\theta_i = 10000^{-2(i-1)/d}$。由于分块对角矩阵 $\mathbf{R}_{\Theta, m}^d$ 极度稀疏，实际代码中绝不乘 $d \times d$ 矩阵，而是用公式 (34) 的**两次 $O(d)$ 逐元素向量乘加**：

$$\mathbf{R}_{\Theta, m}^d \mathbf{x} = \mathbf{x} \otimes \cos(m\boldsymbol{\theta}) + \mathrm{rotate\_half}(\mathbf{x}) \otimes \sin(m\boldsymbol{\theta})$$

### 2. RoPE 的三大黄金性质

1. **天然远程衰减性（Long-term Decay，Figure 2）**：通过 **Abel 分部求和变换（公式 35–37）** 严格证明，随着相对距离 $|m - n|$ 增大，多频旋转相位的相消干涉使注意力内积上界呈自然震荡衰减，完美契合自然语言的局部相关性先验！
2. **正交保范与训练稳定性**：旋转矩阵是严格正交矩阵（$\|\mathbf{R}\mathbf{q}\|_2 = \|\mathbf{q}\|_2$），在每一层注入位置信息的同时绝不扰动激活值方差与梯度范数。
3. **完美兼容 KV Cache 与线性注意力**：因为位置 $m$ 的旋转只依赖自身索引 $m$（不改写注意力矩阵公式），缓存下来的历史 $\tilde{\mathbf{k}}_n = \mathbf{R}_n \mathbf{k}_n$ 永久有效，且可直接嵌入 $O(N)$ 核函数线性注意力（PerFormer + RoPE，Figure 3 右）与 FlashAttention 算子！

---

## 四、现代长上下文演进：从 RoPE 到 NTK-Aware / YaRN 百万上下文

RoPE 不仅成为了 Llama、Qwen、Mistral、DeepSeek 等几乎所有现代开源与闭源大模型的**绝对标配**，其清晰的频率几何物理意义（高频低维转得快管局部，低频高维转得慢管全局）更直接孕育了现代长上下文扩展技术：
- 直接线性位置内插（PI）会挤压高频局部语义；
- **NTK-Aware Scaling / RoPE Base 扩频（$10000 \to 500000 / 10^6$）与 YaRN（高频不插值、低频内插 + 温度修正）** 正是利用 RoPE 的多频旋转几何，轻松将大模型上下文从 $4\mathrm{K}$ 拓展至 $128\mathrm{K}\sim 1\mathrm{M}$！
