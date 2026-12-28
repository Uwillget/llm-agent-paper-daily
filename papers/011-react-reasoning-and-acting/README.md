# ReAct: Synergizing Reasoning and Acting in Language Models (思考与行动协同、增强动作空间与现代 Agent 范式基石, ICLR 2023)

> **论文信息**：Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan & Yuan Cao (Princeton University & Google Research Brain Team, ICLR 2023). *ReAct: Synergizing Reasoning and Acting in Language Models*. [arXiv:2210.03629](https://arxiv.org/abs/2210.03629)
>
> **模块定位**：推理与智能体演进第 11 讲（从封闭思维链迈向闭环工具智能体的里程碑） | **原文 PDF**：[`paper.pdf`](paper.pdf) | **字幕文件**：[`subtitles.srt`](subtitles.srt) | **完整 1080p 讲解视频**：[`video.mp4`](video.mp4)

---

## 一、核心痛点：为什么纯思考会“幻觉”，而纯行动会“迷失”？

在 ReAct 之前，大语言模型的**推理（Reasoning）**与**行动（Acting）**被当作两条割裂的研究路线分别推进——而原论文 **Figure 1** 用两个经典案例一针见血地暴露了两者的致命缺陷：

1. **纯思维链 CoT（Reason Only）是“缸中之脑”**：模型完全依赖静态参数里的内部记忆自说自话，无法向外部世界求证或更新事实，极易发生**事实幻觉与链式错误传播**。例如在 Figure 1(1b) 的 HotpotQA 问答中，模型被问及 *"Aside from the Apple Remote, what other device can control the program Apple Remote was originally designed to interact with?"*，CoT 凭空编造 Apple Remote 最初是为了控制 Apple TV，接着顺理成章地推出错误答案 `iPhone, iPad, iPod Touch`。
2. **纯行动模式 Act-Only 是“无头苍蝇”**：模型虽然能调用外部工具（如检索 Wikipedia 或在家庭环境里移动），但缺乏显式的高层目标分解、工作记忆与常识推理。结果在 HotpotQA（Figure 1(1c)）里即便查到了 `Front Row (software)`，最后却无力整合上下文而胡乱输出 `Finish[yes]`；在 ALFWorld（Figure 1(2a)）里明明看到水槽上没有胡椒瓶，仍反复执行 `Take peppershaker 1 from sinkbasin 1`，在 `Nothing happens` 中彻底死锁。

**人类的解法**：正如心理语言学中的**内部言语（Inner Speech）**所揭示的，人类在厨房做菜时天然将“动手”与“动脑”交织在一起——切完菜在脑中盘点进度（**以思导行**），发现没盐时立刻翻橱柜或上网查替代方案（**以行证思**）。ReAct 正是将这种双向协同引入大模型。

---

## 二、第一性原理形式化：扩张动作空间 $\hat{\mathcal{A}} = \mathcal{A} \cup \mathcal{L}$ 的闭环 POMDP

在标准交互决策框架（POMDP）中，智能体在第 $t$ 步从环境接收观测 $o_t \in \mathcal{O}$，基于迄今为止的交互上下文轨迹

$$c_t = (o_1, a_1, \dots, o_{t-1}, a_{t-1}, o_t)$$

依照策略 $\pi(a_t \mid c_t)$ 采样外部动作 $a_t \in \mathcal{A}$。当映射 $c_t \mapsto a_t$ 需要跨步检索、多跳整合或子目标规划时，直接从原始观测序列一步跳到最优动作的计算负担极高。

### ReAct 的极简而深刻的数学重构（Section 2）

ReAct 将智能体的动作空间扩张为**外部动作空间 $\mathcal{A}$ 与自然语言思考空间 $\mathcal{L}$ 的并集**：

$$\hat{\mathcal{A}} = \mathcal{A} \cup \mathcal{L}$$

在统一策略 $\pi(\hat{a}_t \mid c_t)$ 下，每一步动作分流为两种物理意义截然不同的转移：

- **内部语言思考（Thought，$\hat{a}_t \in \mathcal{L}$）**：**不改变外部环境状态，也不产生外部观测反馈**；它通过对当前轨迹 $c_t$ 进行显式推理、抽取关键信息、规划子目标或处理异常，将新生成的认知状态写回工作记忆，仅更新内部上下文：
  $$c_{t+1} = (c_t,\; \hat{a}_t)$$
- **外部环境交互（Action，$a_t \in \mathcal{A}$）**：作用于外部工具或环境，获取真实世界的新观测 $o_{t+1} \in \mathcal{O}$，更新轨迹：
  $$c_{t+1} = (c_t,\; a_t,\; o_{t+1})$$

由此构成经典的 **`Thought → Action → Observation` 闭环飞轮**。论文还针对不同任务复杂度区分了两种节拍：
- **密集交替思考（Dense Thoughts）**：用于 HotpotQA / FEVER 等知识推理任务，每一步严格交替 `Thought → Act → Obs`，让推理与检索步步互校；
- **稀疏异步思考（Sparse Thoughts）**：用于 ALFWorld / WebShop 等数十步长程决策任务，让模型自主决定何时插入 `Think[...]`（只在拆解目标、切换子目标或调用常识定位物品时思考），避免每步赘述拖垮上下文。

---

## 三、事实锚定与幻觉清零：HotpotQA & FEVER 深度实验（Table 1 / 2 & Figure 2）

在多跳问答（HotpotQA）与事实核查（FEVER）上，作者为模型设计了一个极简的模拟人类浏览器的 Wikipedia API，仅包含 3 个原子动作：`Search[entity]`（返回词条前 5 句或相似词条推荐）、`Lookup[string]`（模拟 `Ctrl+F` 定位下一含关键词句子）与 `Finish[answer]`。

### 1. Table 2 人工诊断：把 CoT 56% 的事实幻觉直接打成 0%

作者随机抽样了 200 条 HotpotQA 轨迹（ReAct 与 CoT 各 50 成功 + 50 失败）进行逐条人工归因（**Table 2**）：

| 诊断维度 | 子类型 | ReAct | CoT | 核心启示 |
| :--- | :--- | :---: | :---: | :--- |
| **成功轨迹** | 真阳性（推理与事实全对） | **94%** | 86% | ReAct 的正确推理高度可信、可溯源 |
| **成功轨迹** | 假阳性（靠幻觉蒙对答案） | **6%** | 14% | CoT 即使答对，也有 14% 过程掺杂编造 |
| **失败轨迹** | **事实幻觉（Hallucination）** | **0%** | **56%** | **外部工具锚定彻底消除 CoT 头号死因！** |
| **失败轨迹** | 推理错误（含重复死循环） | **47%** | 16% | 固定交错格式降低了自由推理灵活性 |
| **失败轨迹** | 检索结果错误（无有效信息） | **23%** | — | 弱检索器返回空/无关内容易带偏思路 |
| **失败轨迹** | 标签歧义（答对但未精确匹配） | 29% | 28% | 含数据集过时答案（见 Appendix Figure 4） |

### 2. Table 1 & Figure 2：内部知识与外部检索的黄金互补（`ReAct + CoT-SC`）

在 PaLM-540B 上（**Table 1**）：
- 单独对比时，ReAct 在 **FEVER** 上凭借精准查证以 **$60.9\%$** 全面击败 CoT（$56.3\%$）、Act（$58.9\%$）甚至 21 路自洽投票 CoT-SC（$60.4\%$）；在 **HotpotQA** 上 ReAct（$27.4\%$）虽稳定高于 Act（$25.7\%$），但因检索与循环瓶颈略低于 CoT（$29.4\%$）。
- **混合协同直接登顶**：
  - **`ReAct → CoT-SC`**（ReAct 在 7 步内未能给出答案时回退至内部自洽推理）：HotpotQA EM 飙升至 **$35.1\%$**（所有 Prompting 方法第一）；
  - **`CoT-SC → ReAct`**（CoT-SC 多数票比例不足 $n/2$ 时回退至 ReAct 外部查证）：FEVER 准确率飙升至 **$64.6\%$**（所有 Prompting 方法第一）；
  - **Figure 2 效率曲线**更表明：混合策略仅需 **3–5 次 CoT-SC 采样**，就能追平甚至反超纯 CoT-SC **21 次采样**的精度！

---

## 四、长程决策跃升：1–2 个示例暴打 10 万条专家轨迹（ALFWorld & WebShop）

在稀疏奖励的长程交互环境里，ReAct 的“稀疏思考检查点”展现出压倒性威力（**Table 3 & Table 4**）：

1. **ALFWorld（具身家庭文本游戏，6 类任务、50+ 地点、50+ 步长程）**：
   - 仅用 **2 条**人工轨迹作为 few-shot 提示，PaLM-540B 上的 ReAct（best of 6）总成功率高达 **$71\%$**（6 组平均 $57\%$，甚至最差一组 $48\%$ 也全面超越所有基线最优成绩！）；
   - 对比纯行动 `Act`（最优 $45\%$），ReAct 在全部 6 组受控实验中相对提升 $33\%\sim 90\%$（平均 $+62\%$）；
   - 对比在每类任务上用 **$10^5$ 条专家轨迹**训练的模仿学习标杆 **BUTLER（$37\%$）**，ReAct 取得 **$+34\%$ 的绝对成功率暴涨**！
   - **关键消融 `ReAct-IM`（$53\%$）**：把思考限制为类似 Inner Monologue 的“稠密环境状态复述”，成绩骤降 $18$ 个百分点——证明真正起作用的是**高层子目标分解与预训练常识推理**，而不仅仅是被动响应外部反馈。
2. **WebShop（118 万真实亚马逊商品、1.2 万条多约束购物指令）**：
   - 仅用 **1 条** few-shot 示例，ReAct 取得 $66.6$ 综合分与 **$40.0\%$** 完整成功率，比纯 Act（$30.1\%$）、模仿学习 IL（$29.1\%$，1,012 条人工轨迹）与 IL+RL（$28.7\%$，10,587 条指令训练）**绝对提升 $+10\%$**！
3. **跨模型通用性与人机实时可控性（Appendix A）**：
   - 换成指令微调后的 GPT-3（`text-davinci-002`，**Table 5**），ReAct 在 HotpotQA（$30.8\%$）与 ALFWorld（$78.4\%$）上表现进一步跃升；
   - **Figure 5（Thought Editing）**：人类只需在线删改轨迹中一句产生幻觉的 Thought，无需修改任何模型权重，就能让智能体瞬间扭转行为、完成任务。

---

## 五、缩放与微调范式逆转：教小模型“会查资料”胜过“背题库”（Figure 3）

原论文 **Figure 3** 揭示了比 Prompting 更具深远意义的发现：
- **在 Few-Shot 提示下**：中小模型（PaLM-8B / PaLM-62B）的 ReAct 成绩在四种方法中垫底，因为仅凭上下文示例同时学会“推理+调工具”对小参数模型门槛过高；
- **一旦引入微调（仅 3,000 条自举正确轨迹）**：格局彻底逆转！
  - 微调后的 **PaLM-8B ReAct** 直接击败所有 **PaLM-62B Prompting 方法**；
  - 微调后的 **PaLM-62B ReAct** 直接超越所有 **PaLM-540B Prompting 方法**！
- **深层机理**：对 Standard 或 CoT 做微调，本质上是在强迫小模型**死记硬背静态事实**（且训练步数稍多便过拟合退化，见 Appendix B.1）；而对 ReAct 做微调，教给模型的是**“如何拆解问题、调用工具并从外部结果中提炼答案”的通用元能力**，泛化性截然不同！

---

## 六、局限反思与演进脉络：现代 AI Agent 的共同 DNA

原版 ReAct 同样坦诚暴露了早期 Prompting Agent 的三大瓶颈：
1. **上下文线性膨胀**：每步观测全文拼接进 $c_t$，在长网页、大代码库或多轮工具调用中极易撑爆上下文窗口；
2. **贪心解码与重复死循环**：Table 2 中 47% 的推理错误源于模型反复生成相同 Thought/Action 却无力跳出；
3. **单向轨迹、缺乏反思与错误恢复**：当搜索返回空结果（23% 错误）或工具报错时，缺乏显式的跨步反思与状态回溯机制。

然而正是 ReAct 确立的 **`Thought → Action → Observation`** 闭环原型，生长出了今天整个现代 AI Agent 生态：
- **结构化 Function Calling & MCP**：把脆弱的纯文本正则 `Search[...]` 进化为原生强类型工具调用协议与统一的外部生态接口；
- **反思、记忆与上下文管理（Reflexion / Context Compaction）**：通过外部经验记忆、摘要折叠与工作区状态管理破解死循环与上下文墙；
- **Coding Agents & Computer-Use Agents**：在终端 Bash、代码仓库、编译器报错与浏览器 DOM 之间高速运转 ReAct 循环，用执行反馈代替空想；
- **Agentic RL（智能体强化学习）**：彻底兑现论文结语中的前瞻预言——直接在大规模多轮工具交互环境中，用可验证结果奖励端到端强化训练 $\hat{\mathcal{A}} = \mathcal{A} \cup \mathcal{L}$ 策略！
