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

## 第二阶段：前沿爆点论文与里程碑经典持续精读（`007` 起，每日 08:00 自动更新）

完成前 6 讲基石课程后，从 **第 007 期** 开始进入常态化更新（**新近高潜力前沿论文** 与 **后训练/推理/Agent 里程碑论文** 交替推进）：

- **前沿追踪方向**：Test-time Compute Scaling、Agentic RL 与长程工具规划、长上下文/线性与稀疏注意力、Self-Evolving / Coding / GUI Agents、World Models 与多模态统一架构。
- **进阶经典池**：
  - *Scaling Laws* (Kaplan et al., 2020) & *Chinchilla* (Hoffmann et al., 2022)
  - *Language Models are Few-Shot Learners (GPT-3)* (Brown et al., 2020)
  - *InstructGPT* (Ouyang et al., 2022) & *Direct Preference Optimization (DPO)* (Rafailov et al., 2023)
  - *Chain-of-Thought* (Wei et al., 2022) & *DeepSeek-R1 / GRPO* (2025)
  - *ReAct: Synergizing Reasoning and Acting* (Yao et al., 2022)
  - *DeepSeekMoE / Switch Transformers*（细粒度稀疏专家路由）
