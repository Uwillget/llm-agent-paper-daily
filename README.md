# LLM & Agent Paper Daily

每日精选一篇 **LLM / Agent 领域经受时间检验的经典奠基论文** 或 **具备范式爆点潜力的前沿预印本**（约 1:1 交替推进），自动完成原文 PDF 下载、深度思想拆解、**3B1B / 漫士沉思录 + Lau 博士云组会融合风格**的中配中字讲解视频制作，并同步归档至本仓库。

## 定位与风格标准

- **读者画像**：进阶阶段（熟悉深度学习与 Transformer 基础，能读懂核心公式，追求第一性原理直觉推导、创新动机与批判性视角）。
- **视频结构（10–15 分钟，1080p 30fps）**：
  - **前半段 · 3B1B / 漫士沉思录风**：剥离复杂工程外壳，用动态数学、几何与信息流动画把核心思想讲透。
  - **后半段 · Lau 博士云组会风**：切入原论文高清图表，逐项剖析架构设计、核心消融实验、局限性以及对后续范式的深远影响。
- **配音与字幕**：中文专业自然口播（公式采用纯语义口播读法，保留关键英文术语）+ 底部 TeXLive 真正 LaTeX 数学排版烧录字幕（同步提供独立 `.srt` 字幕文件，成片支持直接对外公开分享）。
- **更新频率**：前 6 期为系统化的**现代大模型入门深潜基石课程（`001`–`006`）**；自第 `007` 期起每日北京时间 **08:00**（`Asia/Shanghai`）自动搜集新近高潜力前沿论文与后训练/推理/Agent 里程碑经典持续精读。

## 入门深潜基石课程（`001`–`006`，已完结）

| 期数 | 模块主题 | 奠基论文 | 精读笔记 | 1080p30 讲解视频 |
| :---: | :--- | :--- | :---: | :---: |
| 001 | 全注意力骨架总纲 | *Attention Is All You Need* (Vaswani et al., 2017) | [笔记](papers/001-attention-is-all-you-need/README.md) | [12:02 视频](papers/001-attention-is-all-you-need/video.mp4) |
| 002 | 双向编码与掩码预训练 | *BERT: Pre-training of Deep Bidirectional Transformers* (Devlin et al., 2018) | [笔记](papers/002-bert-bidirectional-pretraining/README.md) | [09:44 视频](papers/002-bert-bidirectional-pretraining/video.mp4) |
| 003 | 因果自回归与统一生成 | *Language Models are Unsupervised Multitask Learners (GPT-2)* (Radford et al., 2019) | [笔记](papers/003-gpt2-autoregressive-decoder/README.md) | [09:38 视频](papers/003-gpt2-autoregressive-decoder/video.mp4) |
| 004 | 旋转位置编码与复平面几何 | *RoFormer: Enhanced Transformer with Rotary Position Embedding* (Su et al., 2021) | [笔记](papers/004-roformer-rotary-position-embedding/README.md) | [07:43 视频](papers/004-roformer-rotary-position-embedding/video.mp4) |
| 005 | 深层残差动力学与门控前馈层 | *On Layer Normalization in the Transformer Architecture* (Xiong et al., 2020) + RMSNorm & SwiGLU | [笔记](papers/005-preln-norm-and-ffn-dynamics/README.md) | [07:03 视频](papers/005-preln-norm-and-ffn-dynamics/video.mp4) |
| 006 | 硬件感知注意力与推理架构 | *FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness* (Dao et al., 2022) + KV Cache & GQA | [笔记](papers/006-flashattention-io-and-kv-cache/README.md) | [07:31 视频](papers/006-flashattention-io-and-kv-cache/video.mp4) |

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
