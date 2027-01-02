# LLM & Agent Paper Daily

每日精选一篇 **LLM / Agent 领域经受时间检验的经典奠基论文** 或 **具备范式爆点潜力的前沿预印本**（约 1:1 交替推进），自动完成原文 PDF 下载、深度思想拆解、**3B1B / 漫士沉思录 + Lau 博士云组会融合风格**的中配中字讲解视频制作，并同步归档至本仓库。

## 定位与风格标准

- **读者画像**：进阶阶段（熟悉深度学习与 Transformer 基础，能读懂核心公式，追求第一性原理直觉推导、创新动机与批判性视角）。
- **视频结构（10–15 分钟，1080p 30fps）**：
  - **前半段 · 3B1B / 漫士沉思录风**：剥离复杂工程外壳，用动态数学、几何与信息流动画把核心思想讲透。
  - **后半段 · Lau 博士云组会风**：切入原论文高清图表，逐项剖析架构设计、核心消融实验、局限性以及对后续范式的深远影响。
- **配音与字幕**：中文专业自然口播（公式采用纯语义口播读法，保留关键英文术语）+ 底部 TeXLive 真正 LaTeX 数学排版烧录字幕（同步提供独立 `.srt` 字幕文件，成片支持直接对外公开分享）。
- **更新频率**：前 14 期为系统化的**现代大模型与 Agent 完整基石课程（`001`–`014`）**；自第 `015` 期起每日北京时间 **08:00**（`Asia/Shanghai`）自动搜集新近高潜力前沿论文持续精读。

## 第一阶段：现代大模型底层架构基石（`001`–`006`，已完结）

| 期数 | 模块主题 | 奠基论文 | 精读笔记 | 1080p30 讲解视频 |
| :---: | :--- | :--- | :---: | :---: |
| 001 | 全注意力骨架总纲 | *Attention Is All You Need* (Vaswani et al., 2017) | [笔记](papers/001-attention-is-all-you-need/README.md) | [12:02 视频](papers/001-attention-is-all-you-need/video.mp4) |
| 002 | 双向编码与掩码预训练 | *BERT: Pre-training of Deep Bidirectional Transformers* (Devlin et al., 2018) | [笔记](papers/002-bert-bidirectional-pretraining/README.md) | [09:44 视频](papers/002-bert-bidirectional-pretraining/video.mp4) |
| 003 | 因果自回归与统一生成 | *Language Models are Unsupervised Multitask Learners (GPT-2)* (Radford et al., 2019) | [笔记](papers/003-gpt2-autoregressive-decoder/README.md) | [09:38 视频](papers/003-gpt2-autoregressive-decoder/video.mp4) |
| 004 | 旋转位置编码与复平面几何 | *RoFormer: Enhanced Transformer with Rotary Position Embedding* (Su et al., 2021) | [笔记](papers/004-roformer-rotary-position-embedding/README.md) | [07:43 视频](papers/004-roformer-rotary-position-embedding/video.mp4) |
| 005 | 深层残差动力学与门控前馈层 | *On Layer Normalization in the Transformer Architecture* (Xiong et al., 2020) + RMSNorm & SwiGLU | [笔记](papers/005-preln-norm-and-ffn-dynamics/README.md) | [07:03 视频](papers/005-preln-norm-and-ffn-dynamics/video.mp4) |
| 006 | 硬件感知注意力与推理架构 | *FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness* (Dao et al., 2022) + KV Cache & GQA | [笔记](papers/006-flashattention-io-and-kv-cache/README.md) | [07:31 视频](papers/006-flashattention-io-and-kv-cache/video.mp4) |

## 第二阶段：架构进阶、推理搜索、Agent 与后训练基石（`007`–`014`，已完结）

| 期数 | 模块主题 | 奠基论文 | 精读笔记 | 1080p30 讲解视频 |
| :---: | :--- | :--- | :---: | :---: |
| 007 | 稀疏混合专家 (MoE) | *Switch Transformers* (Fedus et al., 2022) + DeepSeekMoE | [笔记](papers/007-switch-transformers-moe/README.md) | [06:33 视频](papers/007-switch-transformers-moe/video.mp4) |
| 008 | 线性注意力与状态空间 | *Transformers are RNNs: Linear Attention* (Katharopoulos et al., 2020) + Mamba/GLA/DeltaNet | [笔记](papers/008-linear-attention-and-ssm/README.md) | [06:33 视频](papers/008-linear-attention-and-ssm/video.mp4) |
| 009 | 思维链涌现 (CoT) | *Chain-of-Thought Prompting* (Wei et al., 2022) | [笔记](papers/009-chain-of-thought-reasoning/README.md) | [06:43 视频](papers/009-chain-of-thought-reasoning/video.mp4) |
| 010 | 思维树与系统二搜索 (ToT) | *Tree of Thoughts* (Yao et al., 2023) | [笔记](papers/010-tree-of-thoughts-search/README.md) | [06:42 视频](papers/010-tree-of-thoughts-search/video.mp4) |
| 011 | 推理行动协同与智能体闭环 | *ReAct: Synergizing Reasoning and Acting* (Yao et al., 2023) | [笔记](papers/011-react-reasoning-and-acting/README.md) | [06:50 视频](papers/011-react-reasoning-and-acting/video.mp4) |
| 012 | 人类偏好直接对齐 (DPO) | *Direct Preference Optimization* (Rafailov et al., 2023) | [笔记](papers/012-direct-preference-optimization/README.md) | [06:49 视频](papers/012-direct-preference-optimization/video.mp4) |
| 013 | 算力最优规模法则 | *Training Compute-Optimal LLMs (Chinchilla)* (Hoffmann et al., 2022) | [笔记](papers/013-chinchilla-scaling-laws/README.md) | [06:33 视频](papers/013-chinchilla-scaling-laws/video.mp4) |
| 014 | 纯强化学习长思维链 | *DeepSeek-R1 & GRPO* (DeepSeek-AI, 2025) | [笔记](papers/014-deepseek-r1-grpo-reasoning/README.md) | [06:58 视频](papers/014-deepseek-r1-grpo-reasoning/video.mp4) |

## 第三阶段：前沿高潜力爆点论文持续精读（`015` 起）

| 期数 | 模块主题 | 前沿论文 | 精读笔记 | 1080p30 讲解视频 |
| :---: | :--- | :--- | :---: | :---: |
| 015 | 测试时算力扩展 | *Scaling LLM Test-Time Compute Optimally* (Snell et al., 2024 / ICLR 2025 Spotlight) | [笔记](papers/015-scaling-test-time-compute/README.md) | [07:04 视频](papers/015-scaling-test-time-compute/video.mp4) |
| 016 | 语言强化学习与自反思 | *Reflexion: Language Agents with Verbal Reinforcement Learning* (Shinn et al., 2023 / NeurIPS 2023) | [笔记](papers/016-reflexion-verbal-reinforcement-learning/README.md) | [06:55 视频](papers/016-reflexion-verbal-reinforcement-learning/video.mp4) |
| 017 | 智能体计算机接口 (ACI) | *SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering* (Yang et al., 2024 / NeurIPS 2024) | [笔记](papers/017-swe-agent-computer-interfaces/README.md) | [07:12 视频](papers/017-swe-agent-computer-interfaces/video.mp4) |
| 018 | 分层虚拟内存与 Agent OS | *MemGPT: Towards LLMs as Operating Systems* (Packer et al., 2023 / ICML 2024) | [笔记](papers/018-memgpt-virtual-context-os/README.md) | [07:05 视频](papers/018-memgpt-virtual-context-os/video.mp4) |
| 019 | 具身终身学习与代码动作空间 | *Voyager: An Open-Ended Embodied Agent with Large Language Models* (Wang et al., 2023 / NeurIPS 2023 Spotlight) | [笔记](papers/019-voyager-embodied-lifelong-learning/README.md) | [07:54 视频](papers/019-voyager-embodied-lifelong-learning/video.mp4) |

## 仓库结构

```text
llm-agent-paper-daily/
├── profile.yaml         # 学习背景画像、选题策略与公开成片质量规范
├── ROADMAP.md           # 第一阶段基石 6 讲 + 第二阶段前沿与里程碑路线图
├── INDEX.md             # 全量论文精读台账与快速跳转索引
├── scripts/             # 可复用自动化生产工具链（Edge-TTS / TeXLive LaTeX 混排 / PyMuPDF / Manim / FFmpeg）
└── papers/
    └── NNN-<paper-slug>/
        ├── paper.pdf        # 原文 PDF
        ├── README.md        # 深度精读笔记（动机、直觉推导、实验拆解、批判性思考）
        ├── script.json      # 逐句配音读法 (tts) 与逐字对应 LaTeX 字幕 (sub) 脚本
        ├── scenes.py        # Manim 1080p30 动画与原文图表精读场景源码
        ├── subtitles.srt    # 完整时间轴字幕
        ├── video.mp4        # 完整 1080p 30fps 带配音与内嵌 LaTeX 字幕讲解视频
        └── keyframes/       # 各章节关键帧预览
```

> **关于完整 1080p 讲解视频**：每期成品视频采用 H.264 + 48kHz AAC 高效压缩（约 14–25 MB），直接归档于对应论文目录的 `video.mp4` 中，克隆或拉取仓库即可离线观看，也可在 GitHub 页面点击下载或对外分享。

## 完整台账与后续路线

详见 [`INDEX.md`](INDEX.md) 与 [`ROADMAP.md`](ROADMAP.md)。
