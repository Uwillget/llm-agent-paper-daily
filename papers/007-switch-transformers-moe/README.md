# Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity (稀疏混合专家 MoE、Top-1 路由、负载均衡与现代细粒度演进, JMLR 2022)

> **论文信息**：William Fedus, Barret Zoph, Noam Shazeer (Google Brain, JMLR 2022). *Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity*. [arXiv:2101.03961](https://arxiv.org/abs/2101.03961)（现代演进延伸：Mixtral 8×7B, Jiang et al. 2024；DeepSeekMoE, Dai et al. 2024；DeepSeek-V3 无辅助损失负载均衡, DeepSeek-AI 2024）
>
> **模块定位**：基石课程第 7 讲（稀疏混合专家 MoE 范式、算力与参数量解耦、万亿参数稳定性工程与现代细粒度共享专家架构） | **原文 PDF**：[`paper.pdf`](paper.pdf) | **字幕文件**：[`subtitles.srt`](subtitles.srt) | **完整 1080p 讲解视频**：[`video.mp4`](video.mp4)

---

## 一、核心矛盾：稠密 Transformer 的“算力-参数量死锁”与第四扩展维度

Scaling Laws（Kaplan et al., 2020）揭示了一条震撼的规律：在模型参数量、数据规模与算力预算同步扩张时，语言模型的测试损失遵循平滑的幂律下降，且更大的模型拥有更高的样本效率（Sample Efficiency）。

然而，传统**稠密（Dense）Transformer**存在一个根深蒂固的物理死锁：**每一个输入词元（Token）都必须激活网络中 100% 的参数**。尤其是占模型总权重约三分之二的逐位置前馈网络（FFN），只要参数规模扩大 $10\times$，单个词元的前向与反向浮点计算量（FLOPs）就必须同比例暴涨 $10\times$，直接撞上算力与能耗天花板。

**Switch Transformer 提出的“第四扩展维度”**：将**模型总参数量（知识存储容量）**与**单词元激活计算量（FLOPs/token）**彻底解耦！核心机制是将稠密 FFN 替换为由 $N$ 个独立前馈专家 $\{E_i\}_{i=1}^N$ 组成的**稀疏混合专家层（Sparse MoE）**，为每个词元动态激活极少数专家——参数规模可随设备数线性扩张至**万亿级**，而每个词元消耗的 FLOPs 保持恒定！

---

## 二、第一性原理数学推导：Top-1 Switch Routing 为何反直觉地击败 Top-2 MoE？

### 1. 经典稀疏门控路由（Shazeer et al., 2017）

给定单个词元表征 $x \in \mathbb{R}^{d_{\text{model}}}$ 与当前层的 $N$ 个专家网络 $\{E_i(x)\}_{i=1}^N$，轻量级线性路由器 $W_r \in \mathbb{R}^{N \times d_{\text{model}}}$ 首先计算每个专家的未归一化打分 $h(x) = W_r \cdot x$，再经 $\mathrm{Softmax}$ 得到路由门控概率分布（论文 Equation 1）：

$$p_i(x) = \frac{e^{h(x)_i}}{\sum_{j=1}^{N} e^{h(x)_j}}$$

随后仅选取概率最高的 Top-$k$ 个专家索引集合 $\mathcal{T}$，以门控概率加权求和输出（论文 Equation 2）：

$$y = \sum_{i \in \mathcal{T}} p_i(x)\, E_i(x)$$

### 2. 推翻 $k \ge 2$ 猜想：极简 $k=1$ Switch 路由

此前 Shazeer et al. (2017) 与 GShard (Lepikhin et al., 2020) 普遍认为必须至少路由到 $k \ge 2$ 个专家，才能让路由器在多个候选专家间做对比并获得非平凡梯度。Switch Transformer 勇敢地将 $k$ 极简化为 **$k = 1$**（每个词元仅路由到得分最高的单一专家 $i^* = \arg\max_j p_j(x)$）：

$$y = p_{i^*}(x)\, E_{i^*}(x)$$

- **为何 $k=1$ 依然完全可微？** 尽管 $\arg\max$ 选路操作本身离散，但输出乘上了连续可微的 $\mathrm{Softmax}$ 门控值 $p_{i^*}(x)$（论文 Figure 2 中虚线所示的 $p=0.65$ 与 $p=0.8$），反向传播时梯度 $\frac{\partial \mathcal{L}}{\partial p_{i^*}} \frac{\partial p_{i^*}}{\partial h(x)}$ 依然直接回流至路由矩阵 $W_r$！
- **$k=1$ 带来的三大系统级红利**：
  1. **路由计算量更低**：每个词元仅需派发与回收 1 份专家计算；
  2. **单专家批大小（Expert Capacity）至少减半**：显存峰值与冗余填充大幅下降；
  3. **跨设备 All-to-All 通信量减半**：极大缓解分布式专家并行下的网络带宽瓶颈。

### 3. 原论文 Table 1 实测：Top-1 全面胜出 Top-2

在 32 核 TPUv3、128 专家的严格同硬件对决中（Table 1，目标质量阈值 Neg. Log Perp. $= -1.50$）：

| 模型 | 路由策略 | Capacity Factor | 100k 步质量 (↑) | 达标耗时 (↓) | 吞吐速度 (ex/s, ↑) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| T5-Base (Dense) | — | — | $-1.731$ | 未达标 | $1600$ |
| T5-Large (Dense) | — | — | $-1.550$ | $131.1\ \mathrm{h}$ | $470$ |
| MoE-Base | Top-2 | $1.0$ | $-1.572$ | $80.1\ \mathrm{h}$ | $860$ |
| **Switch-Base** | **Top-1** | **$1.0$** | **$-1.561$** | **$62.8\ \mathrm{h}$** | **$1000$** |
| **Switch-Base+**（扩宽对齐 MoE 速度） | **Top-1** | **$1.0$** | **$-1.534$** | $67.6\ \mathrm{h}$ | $780$ |

---

## 三、路由坍缩危机、可微负载均衡损失与专家容量因子

### 1. 路由坍缩（Routing Collapse）与可微辅助损失（Equations 4–6）

稀疏路由天生面临**马太效应（Rich-Get-Richer）**：训练初期某 1–2 个专家偶然拟合稍快 $\implies$ 路由器把更多词元派给它们 $\implies$ 它们获得更多梯度更新、变得更强 $\implies$ 最终全部词元坍缩到极少数专家，其余 $N-2$ 个专家彻底“饿死”退化为稠密小模型！

为了强制所有 $N$ 个专家均匀分摊一个批次 $\mathcal{B}$（含 $T$ 个词元）的负载，Switch Transformer 引入了简洁优雅的**可微负载均衡辅助损失**：

$$\mathcal{L}_{\text{aux}} = \alpha \cdot N \sum_{i=1}^{N} f_i \cdot P_i$$

其中两个统计向量分别定义如下：

$$f_i = \frac{1}{T} \sum_{x \in \mathcal{B}} \mathbb{1}\{\arg\max p(x) = i\}, \qquad P_i = \frac{1}{T} \sum_{x \in \mathcal{B}} p_i(x)$$

- **$f_i$**：实际被硬派发到专家 $i$ 的词元比例（由于含指示函数 $\mathbb{1}\{\cdot\}$，**不可微**）；
- **$P_i$**：路由器分配给专家 $i$ 的平均概率质量（由 $\mathrm{Softmax}$ 求和得到，**光滑可微**）；
- **为何内积 $\sum f_i P_i$ 能实现均匀均衡？** 在 $\sum f_i = \sum P_i = 1$ 约束下，当路由分布趋近一致时，内积在完全均匀分布 $f_i = P_i = \frac{1}{N}$ 处取得下界 $\frac{1}{N}$。虽然 $\nabla f_i = 0$，但对 $P_i$ 求导得 $\frac{\partial \mathcal{L}_{\text{aux}}}{\partial P_i} = \alpha N f_i$——**某个专家接收的真实词元比例 $f_i$ 越大，反向梯度就越猛烈地压低它的路由概率 $P_i$！**
- **乘子 $N$ 与系数 $\alpha$**：均匀分布时 $\sum_{i=1}^N \frac{1}{N}\cdot \frac{1}{N} = \frac{1}{N}$，乘以 $N$ 可将均匀基线严格归一化为常数 $\alpha$，使损失量级不随专家数 $N$ 变化。论文经 $10^{-1}\sim 10^{-5}$ 扫描确定最优值为 **$\alpha = 10^{-2}$**。

### 2. 静态张量与专家容量因子（Expert Capacity Factor, Figure 3）

TPU/GPU 分布式编译需要静态声明每个专家处理的固定批大小，由**容量因子（Capacity Factor, CF）**控制（论文 Equation 3）：

$$\text{Expert Capacity} = \left(\frac{\text{tokens per batch}}{\text{number of experts}}\right) \times \text{Capacity Factor}$$

- **$\text{CF} = 1.0$**：每个专家恰好分得均值容量，无多余显存浪费；但一旦某专家接收词元超载，多余词元将被**丢弃（Token Dropping，Figure 3 红色虚线）**，跳过当前 FFN 直接走残差连接传向下一层。
- **$\text{CF} = 1.25 \sim 1.5$**：预留缓冲槽位将丢弃率压低至 $<1\%$，但欠载专家的空槽位（Figure 3 白色空白格）会带来额外的无效计算与通信填充开销。

---

## 四、万亿参数稀疏训练的稳定性工程与蒸馏压缩

稀疏硬切换叠加上万亿参数与低精度 `bfloat16`，极易在路由器 $\mathrm{Softmax}$ 指数运算中触发数值溢出与梯度发散。论文 Section 2.4 与 Section 4.2 提出了三项工程铁律：

1. **选择性 FP32 路由精度（Selective Precision, Table 2）**：
   - 全程 `bfloat16` 训练直接发散（`-3.780 [diverged]`，速度 `1390 ex/s`）；全程 `float32` 虽稳定（`-1.718`），但跨卡通信与计算拖慢至 `1160 ex/s`。
   - **解法**：仅在**单卡局部路由函数内部**将张量转为 `float32` 计算 logits、$\mathrm{Softmax}$ 与 dispatch/combine 权重，出路由前立刻转回 `bfloat16` 再做跨卡 All-to-All 通信——既获得 `-1.716` 的全精度稳定性，又保留了完整的 `1390 ex/s` 高吞吐！
   - *(后续演进)*：同一团队在 ST-MoE (Zoph et al., 2022) 中进一步提出 **Router Z-loss**：$\mathcal{L}_z = \frac{1}{T} \sum_{x\in\mathcal{B}} \left(\log \sum_{j=1}^N e^{h(x)_j}\right)^2$，直接惩罚过大的路由 logit，彻底锁死指数溢出风险。
2. **缩小 $10\times$ 参数初始化尺度（Smaller Initialization, Table 3）**：
   - 截断正态初始化 $\sigma = \sqrt{s / n}$ 中，将默认缩放因子 $s = 1.0$ 缩小十倍至 **$s = 0.1$**，3.5k 步早期质量从 $-3.60 \pm 0.68$ 飙升至 **$-2.72 \pm 0.01$**，跨随机种子方差骤降 $68$ 倍，成为从 223M 扩展到 1.6T 的关键稳定器。
3. **差异化专家正则与稀疏到稠密蒸馏（Expert Dropout & Distillation, Tables 4 & 7）**：
   - 小数据集微调时稀疏专家极易过拟合；全局调高 Dropout（$d=0.3$）会损伤非专家层，最优策略是**非专家层保持 $d=0.1$，仅在专家 FFN 内部施加重度 Expert Dropout（$ed=0.4$）**（GLUE 提升至 `85.2`）。
   - 为降低推理部署显存，用稀疏教师的非专家权重初始化稠密学生，并结合 `0.75` 真值硬标签 + `0.25` 教师软概率进行知识蒸馏，可将 14.7B 稀疏模型**压缩高达 $99\%$** 回 223M 稠密 T5-Base，同时保留约 **$30\%$**（$28\%\sim 37\%$）的稀疏质量增益。

---

## 五、实证扩展律：7× 预训练加速与 1.6 万亿参数 Switch-C

1. **恒定 FLOPs 幂律扩展（Figure 1 & Figure 4）**：固定单词元计算量，将专家数从 $1\text{e}$（223M）一路倍增至 $256\text{e}$（14.7B），C4 测试损失呈平滑单调下降，64 专家模型步数效率提升达 **$7.5\times$**。
2. **真实墙钟时间加速（Figure 5 & Figure 6）**：在 32 核 TPUv3 上计入全部路由与通信开销后，64 专家 `Switch-Base` 相比算力对齐的 `T5-Base` 实现 **$7.0\times$ 墙钟预训练加速**，甚至以少 $3.5\times$ 的单词元 FLOPs 反超更庞大的 `T5-Large` 达 **$2.5\times$ 加速**！在 mC4 101 种语言多任务预训练中，实现 **101/101 全语种正收益**（平均 $5\times$ 加速，91% 语种 $\ge 4\times$）。
3. **迈向万亿参数里程碑（Table 9）**：融合数据并行、模型并行与专家并行，构建了两大旗舰稀疏模型：

| 模型 | 总参数量 | 单序列 FLOPs | 专家数 $N$ | 专家频率 | 250k 步 (↑) | 500k 步 (↑) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| T5-Base (Dense) | $0.2\mathrm{B}$ | $124\mathrm{B}$ | — | — | $-1.599$ | $-1.556$ |
| T5-XXL (Dense) | $11\mathrm{B}$ | $6.3\mathrm{T}$ | — | — | $-1.147$ | $-1.095$ |
| **Switch-Base** | $7\mathrm{B}$ | $124\mathrm{B}$ | $128$ | $1/2$ | $-1.370$ | $-1.306$ |
| **Switch-XXL** | **$395\mathrm{B}$** | $6.3\mathrm{T}$ | $64$ | $1/2$ | **$-1.086$** | **$-1.008$** |
| **Switch-C** | **$1571\mathrm{B}$ ($\approx 1.6\mathrm{T}$)** | **$890\mathrm{B}$** | **$2048$** | $1$ | $-1.096$ | $-1.043$ |

纯专家并行（零模型并行）的 **1.6 万亿参数 Switch-C** 仅消耗 T5-XXL 约 $1/7$ 的单序列 FLOPs，全程零发散稳定训练，以 **$4\times$ 更快的预训练速度**超越 11B 稠密霸主 T5-XXL！

---

## 六、现代前沿演进：从 Switch Top-1 到 Mixtral 与 DeepSeekMoE

Switch Transformer 奠定了现代稀疏大模型的工程基石，但也暴露了两大深层瓶颈：（1）粗粒度少专家存在**知识冗余**（语法、常识被迫在多个独立大专家中重复存储）且**组合专业化自由度不足**；（2）辅助负载均衡损失 $\mathcal{L}_{\text{aux}}$ 与主交叉熵语言建模损失之间存在**梯度拔河（Gradient Interference）**。此后三代架构完成了关键跃迁：

| 演进代际 | 代表模型 | 路由与粒度策略 | 核心突破 |
| :--- | :--- | :--- | :--- |
| **第一代 · 极简稀疏** | **Switch Transformer** (2021) | 粗粒度 **Top-1**（$N=64\sim 2048$）+ 固定容量丢弃 | 证明 $k=1$ 可微且通信减半，确立 $\mathcal{L}_{\text{aux}}$、选择性 FP32 与万亿扩展范式 |
| **第二代 · 开源复兴** | **Mixtral 8×7B** (2023) | 粗粒度 **Top-2**（8 专家激活 2 个，46.7B 总 / 12.9B 激活） | 在开源社区验证轻量 Top-2 MoE 以极低推理成本对标 70B 稠密模型；结合 Dropless 块稀疏核消除 Token 丢弃 |
| **第三代 · 细粒度与无损均衡** | **DeepSeekMoE / V2 / V3** (2024–2025) | **细粒度切分 + 常驻共享专家**（如 V3 共 256 路由专家激活 Top-8 + 1 共享专家） | ① **细粒度切分**：等算力下将大专家拆细、激活更多，组合自由度 $\binom{N}{k}$ 指数爆炸；② **共享专家（Shared Experts）**：承接通用语法与常识，彻底消除路由专家间的知识冗余；③ **无辅助损失负载均衡（Auxiliary-Loss-Free）**：仅在 Top-$k$ 选路打分中加入动态偏置 $s'_i = s_i + b_i$（不进入门控加权梯度），过载则下调 $b_i$、欠载则上调 $b_i$，实现零梯度干扰的完美负载均衡！ |
