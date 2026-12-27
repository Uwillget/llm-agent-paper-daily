# 选文路线图（Classic ↔ Frontier 1:1 交替）

本仓库采用 **经典奠基论文（奇数列）** 与 **高潜力前沿预印本/顶会论文（偶数列）** 1:1 交替推进的策略：
- **经典线**：按技术演进因果链推进（从 Transformer 起源，延伸至 Decoder-only / Encoder-only、Scaling Laws、对齐与推理、效率革命、Agent 范式）。
- **前沿线**：每日结合最新 arXiv / 顶会 / 社区高热度方向，挑选具备范式转移潜力、思想凝练、值得精读的前沿论文（在当日执行时动态检索并锁定）。

## 经典论文演进主线（计划池）

| 序号 | 阶段 | 经典论文 | 核心脉络 | 状态 |
| :---: | :--- | :--- | :--- | :---: |
| 001 | 架构奠基 | **Attention Is All You Need** (Vaswani et al., 2017) | Transformer 原点：抛弃循环卷积，全注意力建模 | ✅ 已完成 |
| 003 | Decoder-only | **Improving Language Understanding by Generative Pre-Training (GPT-1)** / **GPT-2** (Radford et al., 2018/2019) | 单向自回归预训练与 Zero-shot 任务泛化起源 | 待读 |
| 005 | Encoder-only | **BERT: Pre-training of Deep Bidirectional Transformers** (Devlin et al., 2018) | MLM 双向上下文表征与预训练-微调范式 | 待读 |
| 007 | 规模定律 | **Scaling Laws for Neural Language Models** (Kaplan et al., 2020) / **Chinchilla** (Hoffmann et al., 2022) | 算力、数据、参数量的幂律关系 | 待读 |
| 009 | 涌现与上下文学习 | **Language Models are Few-Shot Learners (GPT-3)** (Brown et al., 2020) | In-Context Learning 与大模型通用接口 | 待读 |
| 011 | 硬件感知效率 | **FlashAttention** (Dao et al., 2022) | IO-Aware 精确注意力与长上下文算力解放 | 待读 |
| 013 | 对齐范式 | **InstructGPT** (Ouyang et al., 2022) / **DPO** (Rafailov et al., 2023) | 从 RLHF 到直接偏好优化的理论等价性 | 待读 |
| 015 | 推理与思维链 | **Chain-of-Thought Prompting** (Wei et al., 2022) & **DeepSeek-R1 / GRPO** (2025) | 推理时计算与纯 RL 激发长思维链 | 待读 |
| 017 | Agent 奠基 | **ReAct: Synergizing Reasoning and Acting** (Yao et al., 2022) | 推理轨迹与外部环境交互的统一闭环 | 待读 |
| 019 | 稀疏架构 | **Switch Transformers / DeepSeekMoE** | 细粒度混合专家与路由负载均衡 | 待读 |
| 021 | 记忆与工具 | **Generative Agents** (Park et al., 2023) / **Toolformer** (Schick et al., 2023) | 长期记忆反思与自主工具调用 | 待读 |

> **偶数日（002, 004, 006...）**：每日实时检索近期 arXiv (`cs.CL`, `cs.AI`, `cs.LG`) 与顶会高影响力前沿论文（涵盖 Test-time Scaling、Agentic RL、长上下文/线性注意力、World Models、Self-Evolving Agents、Code/GUI Agents 等），避免与历史论文重复。
