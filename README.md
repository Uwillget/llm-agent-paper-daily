# LLM & Agent Paper Daily

每日精选一篇 **LLM / Agent 领域经受时间检验的经典奠基论文** 或 **具备范式爆点潜力的前沿预印本**（约 1:1 交替推进），自动完成原文 PDF 下载、深度思想拆解、**3B1B / 漫士沉思录 + Lau 博士云组会融合风格**的中配中字讲解视频制作，并同步归档至本仓库。

## 定位与风格标准

- **读者画像**：进阶阶段（熟悉深度学习与 Transformer 基础，能读懂核心公式，追求第一性原理直觉推导、创新动机与批判性视角）。
- **视频结构（10–15 分钟，1080p 30fps）**：
  - **前半段 · 3B1B / 漫士沉思录风**：剥离复杂工程外壳，用动态数学、几何与信息流动画把核心思想讲透。
  - **后半段 · Lau 博士云组会风**：切入原论文高清图表，逐项剖析架构设计、核心消融实验、局限性以及对后续范式的深远影响。
- **配音与字幕**：中文自然口播（保留关键英文专业术语）+ 底部安全区精排中文字幕（同步提供独立 `.srt` 字幕文件）。
- **更新频率**：每日北京时间 **08:00**（`Asia/Shanghai`）自动更新。

## 仓库结构

```text
llm-agent-paper-daily/
├── profile.yaml         # 学习背景画像、选题策略与视频参数配置
├── ROADMAP.md           # 经典线演进路线图与前沿线选文原则
├── INDEX.md             # 每日论文台账与快速跳转索引
├── scripts/             # 可复用自动化生产工具链（Edge-TTS / Mathtext / PyMuPDF / Manim / FFmpeg）
└── papers/
    └── 001-attention-is-all-you-need/
        ├── paper.pdf        # 原文 PDF
        ├── README.md        # 深度精读笔记（动机、直觉推导、实验拆解、批判性思考）
        ├── script.json      # 分段口播与动画同步脚本
        ├── scenes.py        # Manim 动画与云组会场景源码
        ├── subtitles.srt    # 完整时间轴字幕
        └── keyframes/       # 各章节关键帧预览
```

> **关于完整 1080p 讲解视频**：为保持 Git 仓库轻量与克隆速度，每期成品 `.mp4` 高清讲解视频均发布在对应的 [GitHub Releases](https://github.com/Uwillget/llm-agent-paper-daily/releases) 中，并在 [`INDEX.md`](INDEX.md) 与每期目录的 `README.md` 顶部提供直链。

## 每日论文目录

详见 [`INDEX.md`](INDEX.md) 与 [`ROADMAP.md`](ROADMAP.md)。
