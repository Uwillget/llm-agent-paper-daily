# 选文与系列路线图（Foundation Course + Frontier & Landmark Alternating）

本仓库分为两个有机衔接的阶段：

## 第一阶段：现代大模型基石 6 讲（入门深潜课程 `001`–`006`）

围绕 *Attention Is All You Need*（第 1 讲）引出的五大核心架构概念与两大演进分支，逐篇回到奠基原论文做第一性原理数学推导与原文图表精读：

| 序号 | 模块主题 | 原论文 | 深潜解决的核心问题 | 状态 |
| :---: | :--- | :--- | :--- | :---: |
| 001 | 全注意力骨架总纲 | **Attention Is All You Need** (Vaswani et al., 2017) | 抛弃循环卷积、$\frac{1}{\sqrt{d_k}}$ 方差守恒、多头子空间与原版架构 | ✅ 已完成 |
| 002 | 双向编码与掩码预训练 | **BERT: Pre-training of Deep Bidirectional Transformers** (Devlin et al., 2018) | 深度双向自注意力信息泄漏悖论、MLM 80-10-10 机制与理解范式 | ✅ 已完成 |
| 003 | 因果自回归与统一生成 | **Language Models are Unsupervised Multitask Learners (GPT-2)** (Radford et al., 2019) | 砍掉 Encoder 的 Decoder-only 范式、自回归条件概率统一多任务与 Zero-shot 泛化 | ✅ 已完成 |
| 004 | 旋转位置编码与复平面几何 | **RoFormer: Enhanced Transformer with Rotary Position Embedding** (Su et al., 2021) | 从加法正弦编码推导出乘性复数旋转 $e^{im\theta}$、严格相对距离内积与远程衰减 | ✅ 已完成 |
| 005 | 深层残差动力学与门控前馈层 | **On Layer Normalization in the Transformer Architecture** (Xiong et al., 2020) | Post-LN 梯度失衡与 Warmup 本质、Pre-LN / RMSNorm 恒等通路与 SwiGLU 键值记忆 | ✅ 已完成 |
| 006 | 硬件感知注意力与 KV Cache | **FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness** (Dao et al., 2022) | GPU HBM 访存墙、Online Softmax 分块递推精确注意力、推理 KV Cache 与 GQA | ✅ 已完成 |

---

## 第二阶段：架构进阶、推理搜索、Agent 与后训练基石（`007`–`014`）

承接前 6 讲稠密 Transformer 基石，系统攻克**稀疏/线性架构突破、推理时计算与智能体闭环、偏好对齐与规模定律**：

| 序号 | 模块主题 | 原论文 | 深潜解决的核心问题 | 状态 |
| :---: | :--- | :--- | :--- | :---: |
| 007 | 稀疏混合专家 (MoE) | **Switch Transformers** (Fedus et al., 2022) + DeepSeekMoE | Top-1 路由解耦参数与算力、负载均衡辅助损失、容量因子与现代细粒度共享专家 | ✅ 已完成 |
| 008 | 线性注意力与状态空间 | **Transformers are RNNs: Linear Attention** (Katharopoulos et al., 2020) + Mamba/SSM | 核函数结合律 $O(N^2d)\to O(Nd^2)$、因果前缀和 RNN 对偶性与选择性遗忘门控 | ✅ 已完成 |
| 009 | 思维链涌现 (CoT) | **Chain-of-Thought Prompting** (Wei et al., 2022) | 固定深度 $\mathrm{TC}^0$ 与动态串行算力、百亿规模相变、三组关键消融与测试时扩展 | ✅ 已完成 |
| 010 | 思维树与推理时搜索 (ToT) | **Tree of Thoughts** (Yao et al., 2023) | 系统二树搜索四要素、BFS/DFS 剪枝回溯、24 点 (`4%→74%`) 与 MCTS / PRM 演进 | ✅ 已完成 |
| 011 | 推理与行动闭环 (ReAct) | **ReAct: Synergizing Reasoning and Acting** (Yao et al., 2023) | 扩展动作空间 $\hat{\mathcal{A}}=\mathcal{A}\cup\mathcal{L}$、打破闭源幻觉、工具交互与现代 Agent 骨架 | ✅ 已完成 |
| 012 | 人类偏好直接对齐 (DPO) | **Direct Preference Optimization** (Rafailov et al., 2023) | KL 约束 RLHF 闭式解、配分函数 $Z(x)$ 抵消、动态梯度权重与在线对齐演进 | ✅ 已完成 |
| 013 | 算力最优规模法则 | **Training Compute-Optimal LLMs (Chinchilla)** (Hoffmann et al., 2022) | 拉格朗日最优分配、Kaplan 余弦衰减陷阱、`20 tok/param` 法则与推理最优过训练 | ✅ 已完成 |
| 014 | 纯强化学习长思维链 | **DeepSeek-R1 & GRPO** (DeepSeek-AI, 2025) | 无 Critic 群体相对优势 GRPO、R1-Zero 顿悟时刻、蒸馏超越小模型 RL 与失败复盘 | ✅ 已完成 |

---

## 第三阶段：每日新近前沿爆点论文持续精读（`015` 起，每日 08:00 自动更新）

完成上述 14 讲现代大模型架构、推理、对齐与 Agent 完整基石课程后，自 **第 015 期** 起每日北京时间 08:00 自动追踪最新高潜力前沿预印本与顶会亮点论文（Test-time Compute Scaling、Agentic RL、长程工具/编程/GUI Agent、稀疏与线性混合架构、World Models 与多模态统一模型）：

| 序号 | 模块主题 | 原论文 | 深潜解决的核心问题 | 状态 |
| :---: | :--- | :--- | :--- | :---: |
| 015 | 测试时算力扩展 | **Scaling LLM Test-Time Compute Optimally** (Snell et al., 2024 / ICLR 2025 Spotlight) | 突破预训练数据墙、PRM 搜索双刃剑与奖励作弊、顺序修正分布、FLOPs 兑换率反超 14 倍大模型 | ✅ 已完成 |
| 016 | 语言强化学习与自反思 | **Reflexion: Language Agents with Verbal Reinforcement Learning** (Shinn et al., 2023 / NeurIPS 2023) | 冻结权重与语义梯度、Actor-Evaluator-Reflection 三位一体、ALFWorld 具身破局、HotpotQA 记忆消融与假阳性陷阱 | ✅ 已完成 |
| 017 | 智能体计算机接口 (ACI) | **SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering** (Yang et al., 2024 / NeurIPS 2024) | 人机交互到 ACI 认知阻抗对齐、三大定制工具栈、Linter 语法安全拦截、SWE-bench 突破 12.5% (6.4x) 与全套消融 | ✅ 已完成 |
| 018 | 分层虚拟内存与 Agent OS | **MemGPT: Towards LLMs as Operating Systems** (Packer et al., 2023 / ICML 2024) | 操作系统虚拟内存映射、Prompt 高速 RAM 与磁盘解耦、70% 告警换页、心跳函数链与 128k 多跳指针穿透 | ✅ 已完成 |
| 019 | 具身终身学习与代码动作空间 | **Voyager: An Open-Ended Embodied Agent with Large Language Models** (Wang et al., 2023 / NeurIPS 2023 Spotlight) | 代码作为动作表征、近侧发展区自动课程、向量技能库有向无环图、三重视窗闭环与 15.3x 钻石科技树突破 | ✅ 已完成 |
