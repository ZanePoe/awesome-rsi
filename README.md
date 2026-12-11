# Awesome RSI[![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome)

> RSI 递归自我改进自有资源合集（v5，2026-12-11 批次 5 同步版：共 **140 条已核验收录 + 19 条待核验候选**）。基线参考上游 [lobehub/awesome-rsi](https://github.com/lobehub/awesome-rsi)（只读快照捕获于 2026-11-28T02:00:54+08:00），逐条核验元数据与审计记录见 [`data/catalog-audit.json`](data/catalog-audit.json)。
> 零虚构声明：收录条目全部取自输入快照，未从记忆新增条目；全部链接本轮实测核验（GitHub 条目经 api.github.com REST 端点字段实测，直链经 curl -w 状态码实测，字段逐字节转录自工具输出，见 `data/catalog-audit.json`）；[Archived] = 最近 push 早于 2024-11-28（超过 2 年）或 API archived=true。
> 合集类型收录涵盖三类：开源项目 / 论文 / 技术方案；同一项目的论文与官方代码仓分列收录、各计一次（如 DGM、SEAL、ACE、ADAS、STaR）。
> 本清单条目元数据采用 CC0-1.0 发布，各收录仓库与论文遵循其自身开源许可。
🌐 **简体中文** · [English](locales/en/README.md) · [Español](locales/es/README.md) · [Français](locales/fr/README.md) · [हिन्दी](locales/hi/README.md)

## Contents

- [综述与理论奠基](#综述与理论奠基)
- [模型级核心方法](#模型级核心方法)
- [Harness级核心论文](#harness级核心论文)
- [开源项目（框架与工具）](#开源项目框架与工具)
- [基准与评测](#基准与评测)
- [相关合集](#相关合集)
- [博客与讨论](#博客与讨论)
- [待核验](#待核验)
- [核验说明](#核验说明)

## 综述与理论奠基

- [Recursive Self-Improvement in AI: From Bounded Self-Refinement to Autonomous Research Loops](https://arxiv.org/abs/2607.07663) — 基线综述（快照 Fundamentals 锚点，按 canonical abs 链接收录，pdf 链接为同一实体不重复计）：按更新目标与闭环程度区分有界自我精化与开放式 RSI — 实测 200（arXiv 2026）
- [A Survey of Self-Evolving Agents: On Path to Artificial Super Intelligence](https://arxiv.org/abs/2507.21046) — 综述基础模型代理在模型、记忆、工具、架构各层的进化（何物/何时/如何） — 实测 200（TMLR 2026）
- [A Survey on Self-Evolution of Large Language Models](https://arxiv.org/abs/2404.14387) — 自演化 LLM 四阶段分类法：经验获取、精化、更新、评测 — 实测 200（arXiv 2024）
- [A Formulation of Recursive Self-Improvement and Its Possible Efficiency](https://arxiv.org/abs/1805.06610) — 受限 RSI 系统的形式定义与可计算性分析 — 实测 200（arXiv 2018）
- [Gödel Machines: Self-Referential Universal Problem Solvers Making Provably Optimal Self-Improvements](https://arxiv.org/abs/cs/0309048) — 完全自指、证明最优后重写自身的机器 — 实测 200（AGI book 2006）
- [Risks from Learned Optimization in Advanced Machine Learning Systems](https://arxiv.org/abs/1906.01820) — 学习优化器（mesa-optimizer）与其目标分叉的经典分析 — 实测 200（arXiv 2019）
- [Concrete Problems in AI Safety](https://arxiv.org/abs/1606.06565) — 奖赏黑客、可扩展监督、安全探索、分布偏移等奠基问题 — 实测 200（arXiv 2016）
- [Intelligence Explosion Microeconomics](https://intelligence.org/files/IEM.pdf) — 递归改进的回报与瓶颈：何时加速、何时平台期、何时爆炸 — 实测 200（MIRI 2013）
- [Safety in Self-Evolving Agents: A Survey](https://arxiv.org/abs/2610.00093) — 自演化代理安全综述：经验累积与跨上下文复用下性质能否存活 — 实测 200（arXiv 2026）
- [Generalized Residual Closure: A Unified Theory of Continual Learning and Recursive Self-Improvement](https://arxiv.org/abs/2612.04596) — 将学习系统视为需保持未来相关关系可用的因果过程，给出现代学习系统与经典 RSI 的统一形式定义 — 实测 200（批次3 策展人实测 2026-12-04T20:52–20:56+08）
- [Self-Evolve Safely: Quantifying and Mitigating Misevolution in Multimodal Agents with Uncertainty and Intent](https://arxiv.org/abs/2612.02376) — 量化并缓解多模态自演化代理的 misevolution（偏离意图的演化）：不确定性与意图双通道 — 实测 200（批次3 策展人实测 2026-12-04T20:52–20:56+08）
- [Recursive Self-Improvement in Embodied Agents: What the Robot Experiments Show](https://arxiv.org/abs/2612.06775) — 综述：机器人能否用经验改变自己的下一次学习实验方式并在同资源下获得更多学习，跨机器人策略与技能库梳理具身 RSI 证据 — 实测 200（批次4 策展人实测 2026-12-07T20:57:09+08）
- [Recursive Self-Improvement of Large Language Models: A Meta-Analysis](https://arxiv.org/abs/2612.14864) — 对「模型采样→打分规则选取→在自身输出上再训练」自训练环做元分析：量化改进规模、变异性与相关因素，回应单篇自报指标不可互比问题 — 实测 200（提交 2026-12-09，批次5 策展人 abs 页实测 2026-12-10T21:29:58+08，RSS 通道发现）
- [The Hegel Machine: Epistemic Recursive Self-Improvement Where the History of Assumptions Is the Theory Itself](https://arxiv.org/abs/2612.13350) — 认识论 RSI：科学不丢弃被反驳理论而是收窄其有效域并保留旧式在其仍成立处，把「假设史」本身提升为理论层 — 实测 200（提交 2026-12-08，批次5 策展人 abs 页实测 2026-12-10T21:29:58+08）

## 模型级核心方法

- [STaR: Bootstrapping Reasoning With Reasoning](https://arxiv.org/abs/2203.14465) — 基线锚点：生成解释→筛选正解→微调的自举循环 — 实测 200（NeurIPS 2022）
- [Self-Rewarding Language Models](https://arxiv.org/abs/2401.10020) — 模型生成并自评自身数据，重复对齐轮 — 实测 200（ICML 2024）
- [RLAIF vs. RLHF: Scaling Reinforcement Learning from Human Feedback with AI Feedback](https://arxiv.org/abs/2309.00267) — AI 反馈作为直接人类反馈的可扩展替代 — 实测 200（ICML 2024）
- [Self-Play Fine-Tuning Converts Weak Language Models to Strong Language Models](https://arxiv.org/abs/2401.01335) — 无新增人工标注的自博弈偏好学习 — 实测 200（ICML 2024）
- [Beyond Human Data: Scaling Self-Training for Problem-Solving with Language Models](https://arxiv.org/abs/2312.06585) — ReST：对模型自生成解反复采样、过滤、再训练 — 实测 200（TMLR 2024）
- [Self-Adapting Language Models](https://arxiv.org/abs/2506.10943) — SEAL：自行生成适配数据与微调指令；官方代码仓见开源项目节 — 实测 200（NeurIPS 2025）
- [From Self-Correction to Self-Evolution: Agentic Test-Time Learning for Mathematical Reasoning](https://arxiv.org/abs/2612.03069) — 把纠错经验沉淀为可复用技能，从自我纠错推进到测试时自演化数学推理 — 实测 200（批次3 策展人实测 2026-12-04T20:52–20:56+08）
- [LoopEngine: Recursive Self-Improvement of Generalist Robot Policies from Deployment Rollouts](https://arxiv.org/abs/2612.06147) — 部署回滚（成败混合）上训练通用机器人策略的 RSI 路线（具身领域应用） — 实测 200（批次3 策展人实测 2026-12-04T20:52–20:56+08）
- [SpikeRSI: Recursive Self-Improvement for Spiking Neural Network Design](https://arxiv.org/abs/2612.05516) — 脉冲神经网络设计的递归自我改进：AI 设计更好的 AI 并改进设计方法本身 — 实测 200（批次3 策展人实测 2026-12-04T20:52–20:56+08）
- [Minimalist Recursive Self-Improvement: Autonomous Strategy Evolution and Its Stability Limits](https://arxiv.org/abs/2612.07676) — Qwen2.5-Math-1.5B 固定 K12 语料上：脚手架自训练（ScafRSI）22 代持续改进但随熵急剧收缩而减速，去脚手架后的自主策略演化及其稳定性上限（Task gain 可测、存在平台期） — 实测 200（批次4 策展人实测 2026-12-07T20:57+08）
- [AOPSI: Assisted On-Policy Self-Improvement for World Action Models](https://arxiv.org/abs/2612.07980) — 世界动作模型在专家演示训练下的 action-exposure bias 的 on-policy 自我改进缓解路线（辅助式，冻结/在线设定见摘要） — 实测 200（批次4 策展人实测 2026-12-07T20:57+08）
- [Preserving Task Principles in Recursive Self-Play](https://arxiv.org/abs/2612.14114) — 任务生成式递归自博弈的学习目标只优化演进课程上的性能、未显式保证对任务原则的持续遵循（adherence），指出目标失配 — 实测 200（提交 2026-12-09，批次5 策展人 abs 页实测 2026-12-10T21:29:58+08）
- [C-Vis: Targeted Self-Evolution of Vision-Language Models via Autonomous Curriculum Synthesis](https://arxiv.org/abs/2612.15338) — VLM 自演化后训练：Proposer-Solver 自博弈升级任务难度但缺定向性，自主课程合成实现定向自演化 — 实测 200（提交 2026-12-09，批次5 策展人 abs 页实测 2026-12-10T21:29:58+08）

## Harness级核心论文

- [Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304) — LLM 编写的改进器改进「负责改进的程序」，经典 RSI 演示 — 实测 200（COLM 2024）
- [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714) — 按用户指标自动优化提示与演示的声明式 LM 程序编译 — 实测 200（NeurIPS 2023 R0-FoMo Workshop）
- [Promptbreeder: Self-Referential Self-Improvement Via Prompt Evolution](https://arxiv.org/abs/2309.16797) — 任务提示与生成改进的变异提示共同进化 — 实测 200（ICML 2024）
- [Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models](https://arxiv.org/abs/2510.04618) — ACE：生成-反思-策展演化结构化 playbook 上下文，避免上下文坍缩；官方实现见开源项目节 — 实测 200（ICLR 2026）
- [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) — 以自然语言反思跨试验改进代理 — 实测 200（NeurIPS 2023）
- [Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) — 自改写编码代理 + 经验证的开放式改进档案库；官方实现见开源项目节 — 实测 200（ICLR 2026）
- [Think Once, Act Fast: Cost-Effective Recursive Self-Improvement for Decision Model Harness](https://arxiv.org/abs/2611.22432) — JevRSI：Jev 风格决策模型实时选动作、异步大模型递归改进状态记忆/流程/世界模型三类外挂模块（与官方代码仓交叉锚定，见开源项目节） — 实测 200（批次2 策展人复测 2026-11-29T02:11+08；标题取自 arXiv 原文）
- [GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance](https://arxiv.org/abs/2611.23476) — 以 regret guidance 稳定 RSI 循环（与 51cto/862057 同源合并计一条） — 实测 200（批次2 策展人复测 2026-11-29T02:11+08）
- [Recursive Collective Intelligence: Emergence on an Equal-Budget Ladder in Multi-Agent LLM Systems](https://arxiv.org/abs/2611.32606) — 多智能体等预算阶梯上的涌现（斯坦福联合 UC Berkeley/NVIDIA/西北，作者阵容与转述一致） — 实测 200（批次2 策展人复测 2026-11-29T02:11+08）
- [From Repositories to Training Environments: Scaling Long-Horizon Coding Agents with Environment Evolution Loop](https://arxiv.org/abs/2611.21152) — 仓库到训练环境：环境演化环扩展长程编码代理（一手来源经 arXiv 检索标题逐项确认，中高置信） — 实测 200（批次2 策展人复测 2026-11-29T02:11+08）
- [StageGate-RSI: Stage-Decoupled Attribution and Statistically Gated Recursive Self-Improvement for Agentic Vulnerability Discovery](https://arxiv.org/abs/2612.06134) — 阶段解耦归因 + 统计门控，让漏洞发现代理从自身执行轨迹安全地递归自改进 — 实测 200（批次3 策展人实测 2026-12-04T20:52–20:56+08）
- [RSInfer: Re-architecting LLM Serving Engines for Fast, Safe, and Accountable Self-Improvement](https://arxiv.org/abs/2612.05815) — 面向编码代理分钟级探测/改写/基准化重写调度器、缓存与 GPU kernel 的推理引擎再架构（快、安全、可问责） — 实测 200（批次3 策展人实测 2026-12-04T20:52–20:56+08）
- [HyperInfraRSI: Evidence-Guided Optimization of Distributed Model Training](https://arxiv.org/abs/2612.05885) — 规划代理读取训练框架 trace 提出代码/配置变更、试验门控验证的分布式训练设施自优化 — 实测 200（批次3 策展人实测 2026-12-04T20:52–20:56+08）
- [MESH: Co-Evolving Beliefs and Solutions for Recursively Self-Improving Discovery](https://arxiv.org/abs/2612.00733) — 有限预算下信念与解共同进化的递归自改进发现循环 — 实测 200（批次3 策展人实测 2026-12-04T20:52–20:56+08）
- [ReBranch: Self-Evolving Agents through Retrospective Branching](https://arxiv.org/abs/2612.01870) — 把失败证据转为「回溯早期决策 + 尝试候选动作」的分支，自演化代理 — 实测 200（批次3 策展人实测 2026-12-04T20:52–20:56+08）
- [MemRSI: Learning Self-Improving Memory Agents via Recursive Policy-Harness Evolution](https://arxiv.org/abs/2611.36706) — 记忆管理器依据自身失败反馈递归进化策略与 harness；与本期内容工厂 MemRSI 解读文章同源合并（解读称长期对话记忆平均 +8.6 分） — 实测 200（提交 2026-11-26，批次3 经内容工厂通道发现并策展人实测 2026-12-04T20:59+08）
- [CoEvo-RSI: A Recursive Self-Improvement Framework for Long-Horizon Model--Harness Co-Evolution](https://arxiv.org/abs/2612.06756) — 仅进化 harness 会放大模型与执行接口的错配：长时程下模型与 harness 共同进化的 RSI 框架 — 实测 200（批次4 策展人实测 2026-12-07T20:57:10+08）
- [NovaHarness: Recursive Self-Improvement of Financial Agent Harnesses](https://arxiv.org/abs/2612.07186) — 金融分析代理 harness（检索+推理编排）的 RSI 自动演化；现有 harness RSI 多面向编码任务，本文转向金融域（对本部量化场景直接相关） — 实测 200（批次4 策展人实测 2026-12-07T20:57:08+08）
- [Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents](https://arxiv.org/abs/2612.07455) — S-Code 开源编码 harness 的自演化层：把经过验证的修复沉淀为简短可复用的 Experience，模型权重与代理代码保持不变 — 实测 200（批次4 策展人实测 2026-12-07T20:57+08）
- [Rethinking Agent Skill Orchestration: Do we Need to Compile Skills Before Each Execution?](https://arxiv.org/abs/2612.07398) — 同类任务反复执行时逐实例重编译技能额外消耗 LLM 调用与延迟并丢弃已积累经验：技能编排复用/缓存路线 — 实测 200（批次4 策展人实测 2026-12-07T20:57+08）
- [Learned Behavior as Ambient Authority: Confining Cross-Context Disclosure Drift in Self-Evolving LLM Agents](https://arxiv.org/abs/2612.07857) — 安全研究（无攻击者基线）：自演化代理把某授权上下文习得的规程/记忆无差别复用到其他上下文，形成「环境权限」式跨上下文披露漂移及其约束方法 — 实测 200（批次4 策展人实测 2026-12-07T20:57+08）
- [Asynchronous Agentic Poisoning](https://arxiv.org/abs/2612.06851) — 攻击面研究：针对记忆演化型自演化代理的异步投毒（自我进化部署期机制被利用） — 实测 200（批次4 策展人实测 2026-12-07T20:57+08）
- [Freehand: The Bitter Lesson Comes to Agent Harnesses](https://arxiv.org/abs/2612.02442) — 苦涩教训降临 harness：主流 harness 替模型预先决定大部分流程对弱模型有助、但限制强模型；官方代码仓 microsoft/FreeHand 见开源项目节（按规范分列各计一次） — 实测 200（提交 2026-12-01，前窗口漏采、本窗口经 rss.arxiv.org 通道发现，批次5 策展人实测 2026-12-10T21:29:58+08）
- [Rethinking Search Agents Beyond Weights: Harness Evolution via Recursive Self-Improvement](https://arxiv.org/abs/2612.15230) — 开放网络搜索代理的测试时 Harness RSI：处理静默检索失败、judge 打分噪声与编辑归因三大验证难题 — 实测 200（提交 2026-12-09，批次5 策展人实测 2026-12-10T21:29:58+08）
- [HarnessWorld: Learning to Look Ahead for Efficient Recursive Self-Improvement of Agent Harnesses](https://arxiv.org/abs/2612.15249) — 用世界模型预测 harness 编辑效果以降低试错成本；一步评分会低估长期收益编辑，需向前看 — 实测 200（提交 2026-12-09，批次5 策展人实测 2026-12-10T21:29:58+08）
- [EvoHint: Evolving Agent Harnesses through a Learnable Hint Generator](https://arxiv.org/abs/2612.15347) — 以可学习提示生成器进化代理 harness — 实测 200（提交 2026-12-09，批次5 策展人实测 2026-12-10T21:29:58+08）
- [MiniMax Code: Harness Engineering for Agent Efficiency](https://arxiv.org/abs/2612.13801) — 同一 M4 checkpoint × 8 主流编码 harness × 230 任务：顶级分数趋同但每任务 token 成本差近 3 倍；agent-harness 效率工程研究 — 实测 200（提交 2026-12-08，批次5 策展人实测 2026-12-10T21:29:58+08）

## 开源项目（框架与工具）

- [jennyzzt/dgm](https://github.com/jennyzzt/dgm) — Darwin Gödel Machine 官方实现：开放式档案进化的自改写编码代理 — ⭐ 2550 · `Python` · `Apache-2.0` · push 2025-08-13
- [Arvid-pku/Godel_Agent](https://github.com/Arvid-pku/Godel_Agent) — Gödel Agent 自指代理框架官方实现 — ⭐ 244 · `Python` · `MIT` · push 2025-09-17
- [zzatpku/AgentFactory](https://github.com/zzatpku/AgentFactory) — 通过可执行子代理累积与复用自我进化的框架 — ⭐ 68 · `Python` · `MIT` · push 2026-07-10
- [Continual-Intelligence/SEAL](https://github.com/Continual-Intelligence/SEAL) — 语言模型自生成适配数据与更新指令的官方代码 — ⭐ 1894 · `Python` · `MIT` · push 2025-08-01
- [hexo-ai/sia](https://github.com/hexo-ai/sia) — SIA：迭代更新代理 harness 与（可配置）目标模型权重的自改进框架 — ⭐ 2173 · `Python` · `MIT` · push 2026-08-26
- [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) — 随经验创建并精化技能的学习型个人代理（本工作区执行层） — ⭐ 266595 · `Python` · `MIT` · push 2026-11-27
- [SakanaAI/AI-Scientist](https://github.com/SakanaAI/AI-Scientist) — 端到端自动科研管线：想法、实验、论文 — ⭐ 15053 · `Jupyter Notebook` · `NOASSERTION` · push 2025-12-19
- [karpathy/autoresearch](https://github.com/karpathy/autoresearch) — 自主循环编辑 LLM 训练程序、只保留改进项 — ⭐ 100705 · `Python` · license `null`（API 实测 null） · push 2026-03-26
- [google-deepmind/funsearch](https://github.com/google-deepmind/funsearch) — FunSearch 参考实现：LLM 引导的进化式程序搜索（API description 实测空，一句话取自快照原文） — ⭐ 1158 · `Jupyter Notebook` · `Apache-2.0` · push 2024-02-05 **[Archived]**
- [InternScience/MLEvolve](https://github.com/InternScience/MLEvolve) — 端到端机器学习算法发现的自进化多代理框架（渐进搜索+经验记忆） — ⭐ 473 · `Python` · `Apache-2.0` · push 2026-11-16
- [algorithmicsuperintelligence/openevolve](https://github.com/algorithmicsuperintelligence/openevolve) — AlphaEvolve 的开源实现 — ⭐ 7877 · `Python` · `Apache-2.0` · push 2026-11-27
- [ShengranHu/ADAS](https://github.com/ShengranHu/ADAS) — 元代理在可执行代理设计上进化搜索（ADAS 官方实现） — ⭐ 1671 · `Python` · `Apache-2.0` · push 2025-01-28
- [ace-agent/ace](https://github.com/ace-agent/ace) — Agentic Context Engineering（ACE）官方实现 — ⭐ 1475 · `Python` · `Apache-2.0` · push 2026-08-24
- [letta-ai/letta-code](https://github.com/letta-ai/letta-code) — 记忆优先编码代理 harness：长生命周期代理重写上下文、从经验学技能 — ⭐ 3923 · `TypeScript` · `Apache-2.0` · push 2026-11-27
- [agentscope-ai/ReMe](https://github.com/agentscope-ai/ReMe) — 本地优先代理记忆系统：把对话与资源固化为持久演化的 Markdown 知识 — ⭐ 3860 · `Python` · `Apache-2.0` · push 2026-11-26
- [MineDojo/Voyager](https://github.com/MineDojo/Voyager) — 开放具身终身学习代理：自动课程 + 可复用技能库 — ⭐ 7346 · `JavaScript` · `MIT` · push 2024-04-03 **[Archived]**
- [OpenSenseNova/SenseNova-RoboRSI](https://github.com/OpenSenseNova/SenseNova-RoboRSI) — 商汤 SenseNova-RoboRSI-27B 官方仓：多轮 RSI 迭代训练实现仿真到真实机械臂迁移（积木堆叠与多类物体抓取） — ⭐ 1162 · `Python` · `Apache-2.0` · push 2026-11-27（策展人 2026-11-29T02:10+08 API 实测；分析员通道 1153★→自然增长）
- [usail-hkust/JevRSI](https://github.com/usail-hkust/JevRSI) — JevRSI 论文官方仓（homepage 指向 arXiv:2611.22432 交叉锚定；论文见 Harness 级节，按规范分列各计一次） — ⭐ 8 · `Python` · `MIT` · push 2026-11-19（策展人 2026-11-29T02:10+08 API 实测）
- [eelbaz/Recursive-Self-Improving-Loopers](https://github.com/eelbaz/Recursive-Self-Improving-Loopers) — 自主多代递归自我改进循环；首个开源权重 RSI 生成循环模型 Inkblot-2-mini（SelfWrite + Banach 不动点对齐；HF 资产直连本机超时，以 GitHub canonical 为准） — ⭐ 523 · `Python` · license `null`（API 实测） · push 2026-11-27（策展人 2026-11-29T02:10+08 API 实测；分析员通道 494★→自然增长）
- [sentrux/sentrux](https://github.com/sentrux/sentrux) — RSI 属实（描述明示 recursive self-improvement of code quality）：反馈闭环传感器工具链 — ⭐ 3346 · `Rust` · `MIT` · push 2026-03-19（策展人与独立核验双通道逐字节一致）
- [sahibzada-allahyar/Formal-Verification-RSI](https://github.com/sahibzada-allahyar/Formal-Verification-RSI) — verified RSI：AI 形式化验证（Lean 4 + Dafny 证明检查、抓假证明/reward hacking） — ⭐ 2923 · `Python` · `MIT` · push 2026-10-22（策展人与独立核验双通道逐字节一致）
- [TokenRhythm/NeoHorse](https://github.com/TokenRhythm/NeoHorse) — NeoHorse-1: Towards Recursive Self-Improvement via Agentic Post-Training with Routing Harness — ⭐ 1715 · `Python` · `Apache-2.0` · push 2026-09-26（策展人与独立核验双通道逐字节一致）
- [zhengkid/Dream-RSI](https://github.com/zhengkid/Dream-RSI) — Dream-RSI: Recursive Self-Improvement through Evolving Worlds 官方仓 — ⭐ 1644 · 语言 `null`（API 实测） · license `null`（API 实测） · push 2026-10-23（策展人与独立核验双通道逐字节一致）
- [PrimeIntellect-ai/prime-agent](https://github.com/PrimeIntellect-ai/prime-agent) — 自我改进 RLM 代理：编码工作流与长时自主任务 — ⭐ 23016 · `Rust` · `NOASSERTION` · push 2026-12-04（批次3 API 实测 20:56）
- [volcengine/OpenViking](https://github.com/volcengine/OpenViking) — 自演化代理上下文数据库：统一 Agent 记忆、知识 RAG 与技能 — ⭐ 43209 · `Python` · `AGPL-3.0` · push 2026-12-04（批次3 API 实测 20:57）
- [lsdefine/GenericAgent](https://github.com/lsdefine/GenericAgent) — 自演化代理：从 3.3K 行种子生长技能树，实现全系统控制 — ⭐ 14513 · `Python` · `MIT` · push 2026-12-03（批次3 API 实测 20:57）
- [MemTensor/MemOS](https://github.com/MemTensor/MemOS) — 自演化记忆 OS：超持久记忆 + 混合检索（记忆机制类，边界条目按记忆主线收录） — ⭐ 12577 · `TypeScript` · `Apache-2.0` · push 2026-12-04（批次3 API 实测 20:57）
- [EvoMap/evolver](https://github.com/EvoMap/evolver) — GEP 驱动的自演化引擎：Genes/Capsules 可审计进化 — ⭐ 8755 · `JavaScript` · `GPL-3.0` · push 2026-12-04（批次3 API 实测 20:57）
- [Human-Agent-Society/reef](https://github.com/Human-Agent-Society/reef) — 持续自我改进代理的基础设施 — ⭐ 7559 · `Python` · `Apache-2.0` · push 2026-12-04（批次3 API 实测 20:56）
- [EverMind-AI/Raven](https://github.com/EverMind-AI/Raven) — “Harness of Harnesses”：可信持久自演化多代理执行环境 — ⭐ 6415 · `Python` · `Apache-2.0` · push 2026-12-04（批次3 API 实测 20:57）
- [greyhaven-ai/autocontext](https://github.com/greyhaven-ai/autocontext) — 递归自我改进 harness：为代理及其后续迭代维护进化上下文 — ⭐ 1334 · `Python` · `Apache-2.0` · push 2026-12-02（批次3 API 实测 20:56）
- [miuuyy/Octopus-SI-OS](https://github.com/miuuyy/Octopus-SI-OS) — 自演化 agentic OS：以操作系统架构组织代理执行 — ⭐ 964 · `Rust` · `MIT` · push 2026-12-03（批次3 API 实测 20:57）
- [ksenxx/kiss_ai](https://github.com/ksenxx/kiss_ai) — 开源通用递归自演化 AI 系统：长时任务与持续学习 — ⭐ 564 · `Python` · `NOASSERTION` · push 2026-12-02（批次3 API 实测 20:57）
- [ReflexioAI/reflexio](https://github.com/ReflexioAI/reflexio) — 代理自我改进 harness：让代理自我改进的反馈环工具 — ⭐ 389 · `Python` · `Apache-2.0` · push 2026-12-04（批次3 API 实测 20:56）
- [Undertone0809/rudder](https://github.com/Undertone0809/rudder) — 自改进代理团队的本地 Agent harness：运行代理、审查工作、编排协作 — ⭐ 296 · `TypeScript` · `Apache-2.0` · push 2026-12-03（批次3 API 实测 20:56）
- [ThinkFlowLab/agentdescent](https://github.com/ThinkFlowLab/agentdescent) — 「参数是代理的梯度下降」：并行异步自改进框架 — ⭐ 217 · `Python` · `MIT` · push 2026-12-04（批次3 API 实测 20:57）
- [zhayujie/CowAgent](https://github.com/zhayujie/CowAgent) — 开源个人 AI 助手 / Agent Harness：规划任务、运行工具与技能、随记忆持续自演化（自演化为特性之一，边界条目按明示口径收录） — ⭐ 48274 · `Python` · `MIT` · push 2026-12-07（批次4 API 实测 20:56:36）
- [kirodotdev/KiroCrew](https://github.com/kirodotdev/KiroCrew) — 自我改进的持久开发工作区：跨会话持续接力完成开发任务 — ⭐ 5267 · `Python` · `Apache-2.0` · push 2026-12-07（批次4 API 实测 20:56:38）
- [Asymptote-Labs/agent-beacon](https://github.com/Asymptote-Labs/agent-beacon) — 跨 harness 自我改进记忆层（cross-harness self-improving memory layer） — ⭐ 4137 · `Go` · `MIT` · push 2026-12-07（批次4 API 实测 21:00:40）
- [Prism-Shadow/penguin-harness](https://github.com/Prism-Shadow/penguin-harness) — Unified and Stable RSI Platform（与相关合集节 Prism-Shadow/awesome-rsi 同谱系、不同实体分列） — ⭐ 3413 · `TypeScript` · `Apache-2.0` · push 2026-12-07（批次4 API 实测 20:56:39）
- [oceanbase/powercontext](https://github.com/oceanbase/powercontext) — 代理与 harness 上下文管理器：省 token 25–90%、多代理协作、自我改进与安全治理（API description 实测） — ⭐ 2060 · `Python` · `Apache-2.0` · push 2026-12-07（批次4 API 实测 20:56:40）
- [zeenie-ai/OpenCompany](https://github.com/zeenie-ai/OpenCompany) — Self-improving AI Employees：开源自我改进 AI 员工系统 — ⭐ 1125 · `Python` · `MIT` · push 2026-12-07（批次4 API 实测 20:56:42）
- [opencrabs/opencrabs](https://github.com/opencrabs/opencrabs) — 全能自主代理：self-improving、self-healing，TUI/CLI/Daemon 三形态、零遥测 — ⭐ 1038 · `Rust` · `MIT` · push 2026-12-07（批次4 API 实测 21:00:43）
- [fainir/most-capable-agent-system-prompt](https://github.com/fainir/most-capable-agent-system-prompt) — 一段系统提示词让编码代理（Claude Code/Codex/Cursor）为任意电脑工作搭建自改进代理系统 — ⭐ 896 · 语言 `null`（API 实测） · `MIT` · push 2026-12-06（批次4 API 实测 21:00:44）
- [vostride/agent-qa](https://github.com/vostride/agent-qa) — 自我改进 QA 代理：带记忆的测试 harness，自然语言写测试、每次运行学习并适应 UI 变化 — ⭐ 833 · `TypeScript` · `NOASSERTION` · push 2026-12-07（批次4 API 实测 21:00:45）
- [mobius-system/mobius](https://github.com/mobius-system/mobius) — Self-Evolving Multi-Agent Operation System — ⭐ 142 · `TypeScript` · `NOASSERTION` · push 2026-12-07（批次4 API 实测 20:56:45）
- [unifyai/unify-agent](https://github.com/unifyai/unify-agent) — 自我改进代理 harness 研究框架：研究助手如何学习任务与技能 — ⭐ 133 · `Python` · `MIT` · push 2026-12-06（批次4 API 实测 21:00:46）
- [Toyhom/EvoSprig](https://github.com/Toyhom/EvoSprig) — 自演化代理开源框架：可视化工作流、多代理协作、记忆与工具 — ⭐ 105 · `Python` · `NOASSERTION` · push 2026-12-07（批次4 API 实测 20:56:47）
- [zhang677/AccelOpt](https://github.com/zhang677/AccelOpt) — AI 加速器 kernel 优化的自我改进代理（MLSys 2026） — ⭐ 83 · `Python` · `Apache-2.0` · push 2026-12-07（批次4 API 实测 21:00:47）
- [Shadow-Azure/harness-evolution](https://github.com/Shadow-Azure/harness-evolution) — 自演化代理 harness：闭环评测、反思与受控自我改进（低星早期项目，按观察位收录） — ⭐ 2 · `Python` · license `null`（API 实测） · push 2026-12-07（批次4 API 实测 20:56:48）
- [microsoft/FreeHand](https://github.com/microsoft/FreeHand) — Freehand harness 官方仓：把决策留给模型而非预设工作流（与论文 2612.02442 同源、按规范分列各计一次）；本窗口 GitHub search 与 arXiv 双通道交叉命中 — ⭐ 9588 · `Python` · `MIT` · push 2026-12-10（批次5 API 实测 21:29:58）
- [EvoScientist/EvoScientist](https://github.com/EvoScientist/EvoScientist) — Harness Vibe Research with Self-evolving AI Scientists：自演化 AI 科学家（研究流程自改进，AI R&D 方向） — ⭐ 5170 · `Python` · `Apache-2.0` · push 2026-12-10（批次5 API 实测；首次 core 调用瞬时 404、search 通道交叉确认存在后复测 200）
- [ashlrai/phantom](https://github.com/ashlrai/phantom) — Chasing open-source RSI：完全自主软件工厂（低星早期项目，按观察位收录） — ⭐ 10 · `TypeScript` · `MIT` · push 2026-12-10（批次5 API 实测）

## 基准与评测

- [openai/mle-bench](https://github.com/openai/mle-bench) — 75 场 Kaggle 竞赛的端到端机器学习工程基准，亦用于追踪模型自我改进能力 — ⭐ 1807 · `Python` · `NOASSERTION` · push 2026-04-24（ICLR 2025）
- [SWE-bench/SWE-bench](https://github.com/SWE-bench/SWE-bench) — 可复现真实软件议题基准，DGM 等自改进系统的实测场 — ⭐ 6258 · `Python` · `MIT` · push 2026-09-18（ICLR 2024）
- [METR/RE-Bench](https://github.com/METR/RE-Bench) — 固定时间预算下 AI 代理与人类专家对比的开放式 ML 研究工程任务（API description 实测空，一句话取自快照原文） — ⭐ 171 · `Python` · `NOASSERTION` · push 2026-10-20 **[Archived]**（API 实测 archived=true）（ICML 2025）
- [sunghunkwag/rsi-bench](https://github.com/sunghunkwag/rsi-bench) — RSI-Bench：自修改深度、改进轨迹、算子发现、适应、安全与目标生成的六轴社区框架 — ⭐ 2 · `Python` · `MIT` · push 2026-11-27
- [METR Task-Completion Time Horizon](https://arxiv.org/abs/2503.14499) — 估计代理给定成功概率下的人类等效任务时长，直接度量递归改进的能力瓶颈 — 实测 200（NeurIPS 2025）
- [Waiting for Gödel: Do Self-Improving Agents Improve at Improving?](https://arxiv.org/abs/2612.06167) — 区分「编辑者/被改对象」角色、把改进能力与任务表现解耦评测（5 模型 × 3 基准 harness 自改写实验；Improver gain 证据级的直接方法学，结论：自改写提升验证任务表现但进化后编辑者不一定更会改进，且 prompt 扰动可显著收窄已报道优势） — 实测 200（批次3 策展人实测 2026-12-04T20:52–20:56+08）
- [Improving the Improver: Does Recursive Harness Improvement Emerge in Web Search Agents?](https://arxiv.org/abs/2612.14010) — 提出并检验 RHI（Recursive Harness Improvement）：每一代是否成为更好的 harness 改进器（web 搜索代理；与 2612.06167 同为 Improver gain 证据级方法学互补） — 实测 200（提交 2026-12-08，批次5 策展人实测 2026-12-10T21:29:58+08）
- [What Are We Actually Measuring? A Harness Sensitivity Audit (HSA) for Agent Benchmarks](https://arxiv.org/abs/2612.06911) — 单一任务成功率随 harness 变体漂移：harness 敏感性审计方法（答案是否落在观测数据上、失败调用是否重试等由 harness 选择决定） — 实测 200（提交 2026-12-04，前窗口漏采、本窗口 rss 通道发现，批次5 策展人实测 2026-12-10T21:29:58+08）
- [Bench-DoReMi: Can LLMs Repair Domain Models with Missing Information?](https://arxiv.org/abs/2612.04093) — 65 个信息缺失的图像/文本/表格领域模型，LLM 在隔离沙箱中无梯度直接编辑权重修复，外部评测器在隐藏测试集打分；AI R&D 能力代理指标（lobehub/awesome-rsi 2026-12-09 社区 commit #142 新增，策展人复测） — 实测 200（提交 2026-12-02，批次5 策展人实测 2026-12-10T21:29:58+08）
- [Robot Daily Exam: Benchmarking Self-Improving Robot-Use Agents in Daily Work](https://arxiv.org/abs/2612.15352) — 具身基准：超越孤立任务，评测连续人际交互、持久物理状态与跨天日常工作下的自改进机器人使用代理 — 实测 200（提交 2026-12-09，批次5 策展人实测 2026-12-10T21:29:58+08）
- [On the science of autonomous research and discovery I](https://arxiv.org/abs/2612.15488) — 多代理自主科研系统（MARS）在代码优化任务上爬坡的绩效分解框架：持续学习等可测量组分 — 实测 200（提交 2026-12-09，批次5 策展人实测 2026-12-10T21:29:58+08）

## 相关合集

- [e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) — 自主代理项目与基础设施广目录，可作自改进系统的组件与基线 — ⭐ 31096 · 语言 `null`（API 实测） · `NOASSERTION` · push 2026-08-21
- [hibayesian/awesome-automl-papers](https://github.com/hibayesian/awesome-automl-papers) — 自动模型选择、架构搜索、超参优化文献精选 — ⭐ 4166 · 语言 `null`（API 实测） · `Apache-2.0` · push 2024-06-11 **[Archived]**
- [selfimproving-agent/Awesome-Self-Improving-Agents](https://github.com/selfimproving-agent/awesome-Self-Improving-Agents) — 基座模型自改进代理专题书目（快照小写链接实测 200，full_name 按实测大写 A 转录） — ⭐ 657 · `TeX` · `MIT` · push 2026-11-21
- [vicfei/awesome-self-improving-coding-agents](https://github.com/vicfei/awesome-self-improving-coding-agents) — 自改进编码代理目录（中英双语、每日 arXiv 雷达、评测基准并列） — ⭐ 3 · `Python` · `CC0-1.0` · push 2026-11-27
- [Cherish0925/BeforeRSI](https://github.com/Cherish0925/BeforeRSI) — 中英双语交互式 RSI 研究图谱：模型/机制/文献关联 — ⭐ 4 · `HTML` · `MIT` · push 2026-11-09
- [Prism-Shadow/awesome-rsi](https://github.com/Prism-Shadow/awesome-rsi) — 独立开源 RSI 索引站（与基线源 lobehub/awesome-rsi 非同一实体，不重复；其被荐文章收录于博客与讨论节） — ⭐ 663 · `JavaScript` · license `null`（API 实测） · push 2026-11-27（策展人 2026-11-29T02:10+08 API 实测）
- [wkqdzkd/Awesome-Reliable-Self-Evolving-Agents](https://github.com/wkqdzkd/Awesome-Reliable-Self-Evolving-Agents) — 可靠自演化代理专题资源合集（配套 survey《Diving into Reliable Self-Evolving Agents》） — ⭐ 667 · `HTML` · `MIT` · push 2026-12-02（批次3 API 实测 20:57）
- [XMUDeepLIT/Awesome-Self-Evolving-Agents](https://github.com/XMUDeepLIT/Awesome-Self-Evolving-Agents) — 自演化代理 survey 资源合集（与已收录综述 2507.21046 同团队谱系；合集与论文分列、各计一次） — ⭐ 500 · 语言 `null`（API 实测） · license `null`（API 实测） · push 2026-12-03（批次3 API 实测 20:57）
- [EvoMap/awesome-agent-evolution](https://github.com/EvoMap/awesome-agent-evolution) — AI 代理演化、记忆系统、多代理架构与自我改进项目精选清单 — ⭐ 250 · `JavaScript` · `NOASSERTION` · push 2026-12-07（批次4 API 实测 20:56:44）

## 博客与讨论

- [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/) — Lilian Weng 综述：harness 工程作为通往 RSI 的近路 — 实测 200（2026）
- [The Darwin Gödel Machine: AI That Improves Itself by Rewriting Its Own Code](https://sakana.ai/dgm/) — Sakana AI 官方解读 DGM：用实证替代证明式 Gödel Machine 自修改 — 实测 200（2025）
- [AlphaEvolve: A Gemini-Powered Coding Agent for Designing Advanced Algorithms](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) — Google DeepMind 讲解 AlphaEvolve 评估器引导进化环 — 实测 200（2025）
- [Metalearning Machines Learn to Learn](https://people.idsia.ch/~juergen/metalearning.html) — Schmidhuber 自述 1987 年元进化至 Gödel Machines 的自指学习脉络 — 实测 200（2020）
- [Understanding RSI（Prism-Shadow awesome-rsi 博客）](https://prism-shadow.github.io/awesome-rsi/blog/understanding-rsi/) — X 上被荐的 RSI 入门文章（推文原文给出的链接即 canonical；其所属索引仓见「相关合集」节） — 实测 200（批次2 策展人复测 2026-11-29T02:11+08）
- [Agent Harness 架构演进与核心设计原则](https://juejin.cn/post/7715269542658015266) — 基于 Pi、OpenCode、Hermes、OpenClaw 的对比研究（掘金，2026-12-05 索引） — 实测 200/196869B 正文可读、标题核对（批次4 策展人实测 2026-12-07T20:57:14+08）
- [Harness Engineering：在 Agent 优先的世界中用好 Codex](https://juejin.cn/post/7715483987427246122) — 团队五个月 Codex/harness 工程实践复盘（掘金，2026-12-07 索引） — 实测 200/148222B 正文可读、标题核对（批次4 策展人实测 2026-12-07T20:57:15+08）
- [DeepSeek Harness 系统教程：Agent、Harness、插件、应用、生态](https://post.smzdm.com/p/aqrzo5nk/) — 什么值得买技术篇（2026-12-05 索引） — 实测 200/221500B 正文可读、标题核对（批次4 策展人实测 2026-12-07T20:57:15+08）
- [@hxiao 推文：RSI 的算力经济学](https://x.com/hxiao/status/2128275151192252554) — 面向 model research 的 RSI 之问：如何用最便宜 GPU 跑最强开源权重并把成果保留为可复用知识（「更便宜」是 RSI 核心之一）；发帖 2026-12-03（UTC 12-02 23:48），本窗口经内容工厂通道索引；x.com 直连超时，fxtwitter 镜像实测 200（2026-12-07T20:57:12+08）
- [生数科技 Motubrain 2.0 开源（@shao__meng 推文）](https://x.com/shao__meng/status/2128288450113888275) — 冻住 20B 世界动作模型、靠改 Harness 自我改进：官方称核心方法为 Harness 层递归自我改进（RSI），放出多组权重、推理与真机执行代码、首批真机数据与质检算子；发帖 2026-12-03（UTC），本窗口索引；fxtwitter 镜像实测 200（2026-12-07T20:57:13+08）
- [面向长周期应用开发的 Harness 设计](https://juejin.cn/post/7715389914182860819) — Anthropic Labs 工程师分享如何把长周期应用开发拆分给 harness（掘金，2026-12-08 内容工厂索引） — 实测 200/194810B 正文可读、标题核对（批次5 策展人实测 2026-12-10T21:29:58+08）
- [Harness 标准化后，工程师还需要做哪些工程设计和决策](https://juejin.cn/post/7716442167947149312) — harness 标准化之后的工程设计与决策清单（掘金，2026-12-09 内容工厂索引） — 实测 200/202880B 正文可读、标题核对（批次5 策展人实测 2026-12-10T21:29:58+08）
- [火了半年的RSI，还撑不起一门生意](https://www.woshipm.com/ai/6507560.html) — RSI 赛道商业化冷观察：热度与实际营收落差（人人都是产品经理，2026-12-10 内容工厂索引） — 实测 200/99872B 正文可读、标题核对（批次5 策展人实测 2026-12-10T21:29:58+08）

## 待核验

以下候选经一手核验轮仍不可核验（bot 墙正文不可读 / 持续限流），不计入收录条目，下一窗口复采：

- [Recursive Self-Improvement](https://www.alignmentforum.org/w/recursive-self-improvement) — Alignment Forum 的 RSI 概览（起飞动力学、种子 AI、控制问题） — 五次直连实测全部 429（2026-11-28 02:20:59、02:26:27、20:12，2026-11-29 02:11，2026-12-04T21:09:08+08 批次3 复测；批次3 另试 r.jina.ai 镜像 40s 超时，通道无效如实记录；2026-12-06T02:06:02+08 同步轮第 6 次复测仍 429（响应体为 Vercel Security Checkpoint 挑战页）；2026-12-07T21:02:07+08 批次4 按登记原文第 8 次复测仍 429（25131B 挑战页），维持待核验；2026-12-10T21:16:08+08 批次5 复测仍 429（25220B 挑战页），维持待核验
- [先把 Harness Agent 放一边，递归式 Agent Harness² 的效果好十倍](https://www.51cto.com/article/862165.html) — 51CTO 标题原文；curl 200 但 bot 墙正文不可读（批次3 2026-12-04T21:09:09+08 第三次复测仍 JS 壳；web_extract 后端为搜索专用、r.jina.ai 超时；2026-12-06T02:06:02+08 第 4 次复测 HTTP 200 但正文仍为 EO_Bot JS 壳（986B）），arXiv 标题检索无命中；2026-12-07T20:57:19+08 批次4 第 5 次复测仍 200/987B JS 壳，维持待核验；2026-12-10T21:16+08 批次5 复测仍 200 但为 TEOJsChallengeSdk/EO-Bot 挑战墙（payload 升至 24193B、正文仍不可读），维持待核验
- [二十个AI Agents组队，四天狂跑350次实验，超越ClickBench最佳公开成绩](https://www.51cto.com/article/862270.html) — 51CTO 标题原文；curl 200 但 bot 墙正文不可读（批次3 2026-12-04T21:09:09+08 第三次复测；2026-12-06T02:06:02+08 第 4 次复测 HTTP 200 但正文仍为 EO_Bot JS 壳（987B）），arXiv 检索无命中；2026-12-07T20:57:19+08 批次4 第 5 次复测仍 200/987B JS 壳，维持待核验；2026-12-10T21:16+08 批次5 复测仍挑战墙（25769B），维持待核验
- [递归自我改进（RSI）四层归约与 AI4AI-Bench 实验解读](https://mp.weixin.qq.com/s/0PEaWnxvixXwl9QN-NQGiw) — 微信公众号文章（批次3 内容工厂 zh 通道命中）：输出层/脚手架层/权重层/评测器层四层归约，称 AI4AI-Bench 显示瓶颈在「是否愿意把搜索对准学习规则」；curl -L 遇「环境异常」验证墙正文不可读；AI4AI-Bench 名称未见于本窗口 arXiv 检索结果，主题与 2612.06167（改进能力解耦评测）相近但同一性不可证实；2026-12-06T02:06:02+08 第 2 次复测 HTTP 200/18164B 但正文仍为「环境异常」验证墙；2026-12-07T21:02:08+08 批次4 第 3 次复测仍 200/18165B 验证墙，维持待核验；2026-12-10T21:16:08+08 批次5 复测仍 200/18164B 验证墙，维持待核验
- [MSRA全新开源Agent框架，一个bash跑赢御三家官方Harness](https://www.51cto.com/article/863108.html) — 51CTO 标题原文（批次4 内容工厂 zh-evolve 通道命中，2026-12-07 索引）；curl -L 200/988B 但正文为 EO_Bot JS 壳（与 862165/862270 同墙）；canonical 项目仓反查尝试（GitHub 匿名 search org:microsoft agent harness）触发匿名配额限制未能完成，下一窗口继续反查一手来源（批次4 实测 2026-12-07T20:57:17+08）；2026-12-10T21:16+08 批次5 复测仍挑战墙（25252B）；本窗口 GitHub 匿名 search 重试成功但仅命中非 microsoft org 的 hyperharness 系小仓（见新待核验 HyperHarness 条），未反查到 MSRA 归因一手仓，维持待核验
- [北大校友翁荔回归OpenAI后罕见长谈：RSI炒过头了！新人还要手写Transformer](https://www.51cto.com/article/863118.html) — 51CTO 标题原文（媒体访谈转述，批次4 zh 通道命中）；curl -L 200/989B EO_Bot JS 壳；按既有口径纯媒体转述不直接收录，仅当 RSI 舆论信号记录（批次4 实测 2026-12-07T20:57:17+08）；2026-12-10T21:17+08 批次5 复测仍挑战墙（25979B）；本窗口内容工厂再命中同主题媒体转述（51CTO 863238「OpenAI 翁荔最新对谈：递归自我改进的真相」12-08 索引），维持舆论信号口径
- [Safe RSI: 个人助理RSI太超前了](https://www.51cto.com/article/863046.html) — 51CTO 标题原文（批次4 zh-selfimprove 通道命中）；curl -L 200/987B EO_Bot JS 壳；疑似转述某个「Safe RSI」项目/论文，GitHub `"safe rsi"` 反查与 arXiv all:"Safe RSI" 检索均无一手命中（arXiv 0 条，GitHub 匿名 search 配额受限），待下一窗口（批次4 实测 2026-12-07T20:57:17+08）；2026-12-10T21:16:08+08 批次5 复测仍挑战墙（25558B）；本窗口内容工厂命中 mp.weixin/GWyIBsPlhORN6a1ECyfv7A 摘要明示 SafeRSI 组件（AgentDoG2 + ManipulationArena + 失败记录转防御更新，12-10 索引）——疑似同源但一手未证实；arXiv www 检索 "SafeRSI" 0 命中、GitHub search "AgentDoG" 触匿名配额 403 一次，维持待核验
- [微信公众号文章（_WyKriEuLr9gbaP2DBiKKQ）](https://mp.weixin.qq.com/s/_WyKriEuLr9gbaP2DBiKKQ) — 批次4 en-selfimproving/zh-evolve 通道命中（2026-12-07 索引），RSI/harness 相关；curl -L 200/18165B「环境异常」验证墙正文不可读（批次4 实测 2026-12-07T20:57:17+08）；2026-12-10 本窗口内容工厂 zh-evolve 通道再命中并带 AI 摘要（Orca 与 Tigerose 多 Agent 协同 harness 对比：任务契约、审计与交接流程），摘要不能替代一手正文；2026-12-10T21:16:08+08 复测仍 200/18165B 验证墙，维持待核验
- [微信公众号文章（uOfIP0KPI6fIVKLccMbOjg）](https://mp.weixin.qq.com/s/uOfIP0KPI6fIVKLccMbOjg) — 批次4 zh-aiscience/zh-evolve 通道命中（2026-12-04 索引）；curl -L 200/18165B「环境异常」验证墙（批次4 实测 2026-12-07T20:57:17+08）；2026-12-10T21:16:08+08 批次5 复测仍 200/18164B 验证墙，维持待核验
- [微信公众号文章（AhIW1eeIezI_NZbJ3J5RUg）](https://mp.weixin.qq.com/s/AhIW1eeIezI_NZbJ3J5RUg) — 批次4 zh-aiscience/zh-selfimprove 通道命中（2026-12-04 索引）；curl -L 200/18164B「环境异常」验证墙（批次4 实测 2026-12-07T20:57:17+08）；2026-12-10T21:16:08+08 批次5 复测仍 200/18164B 验证墙，维持待核验
- [NuyoahUUU/MiniCode](https://github.com/NuyoahUUU/MiniCode) — Verifiable Self-Evolving Coding Agent Runtime & Meta-Harness Optimization Framework；GitHub core API 实测 200 活仓（2026-12-07T20:56:49+08，⭐ 0 · `Python` · license `null`）；创建即当日（2026-12-07）、零星标，存活与质量信息不足以策展收录，下一窗口复评；2026-12-10T21:17+08 批次5 复测仍 ⭐ 0 · push 2026-12-07 无变化（创建已 3 天零星标），再给一个窗口，无变化则降级为采样后未收录
- [微软开源 HyperHarness：Personal Agent 可定制化 Harness 架构设计（51CTO 双篇）](https://www.51cto.com/article/863263.html) — 51CTO 两篇同主题（863263 12-08 索引、863435 12-09 索引「个性化 Agent 从记忆存储升级到策略编译驱动控制流」）均 EO-Bot 挑战墙正文不可读；GitHub 匿名 search "HyperHarness" 仅命中 TamSiuhin/hyperharness-code（⭐ 17 · `Python` · license `null` · push 2026-11-21，非 microsoft org，core API 实测 200）与 TamSiuhin/hyperharness 官网仓（push 2026-11-28）；「微软开源」归因一手不可证实（批次5 实测 2026-12-10T21:29:58+08）
- [AAAI 2027 | 智能体记得越多，就越会用吗？CoEvo-Mem 让检索策略与记忆库共同演化](https://www.51cto.com/article/863270.html) — 51CTO 标题原文（批次5 内容工厂 zh 通道命中，12-08 索引）；EO-Bot 挑战墙；arXiv 标题反查本窗口未执行（quota 优先留给 rss 命中项），下一窗口反查一手论文
- [大模型越强，Harness越该做减法？微软发现强弱模型效果出现反转](https://www.51cto.com/article/863489.html) — 51CTO 标题原文（批次5 zh 通道命中，12-10 索引）；EO-Bot 挑战墙；主题与已收录 2612.02442 Freehand 论文高度相近（预设工作流助弱模型、限强模型），若为同一研究应并条、待正文可读后判同一性
- [小红书自研 Agent Harness 支撑复杂 C 端业务生产落地](https://www.51cto.com/article/863467.html) — 51CTO 标题原文（批次5 zh 通道命中，12-10 索引）；EO-Bot 挑战墙；工业界 harness 工程实践报道，一手技术来源待定
- [微信公众号文章（6YNGIxHfagwE0XX2C_dntg：浙大 TS-RSI）](https://mp.weixin.qq.com/s/6YNGIxHfagwE0XX2C_dntg) — 批次5 内容工厂 en-evolving 通道命中（2026-12-09 索引）；CF 摘要：浙大团队提出 TS-RSI 框架，为每个 RSI 循环配备手写对手，PEMS 交通数据集预测误差显著下降甚至低于手写程序（RSI 用于时间序列预测，与本部 TSAW 交叉）；curl -L 200/18164B「环境异常」验证墙；rss 5 类与 arXiv 检索均未命中 "TS-RSI"（批次5 实测 2026-12-10T21:29:58+08）
- [微信公众号文章（skvO80Lyhppj5KZ2HcKk6g：CARE-31B 工业级有界 RSI）](https://mp.weixin.qq.com/s/skvO80Lyhppj5KZ2HcKk6g) — 批次5 内容工厂通道命中（2026-12-09 索引）；CF 摘要：生产轨迹冷启动→线上失败质检→错误归因→反事实修复→On-Policy 自蒸馏→评估上线五轮迭代，CARE-31B Bad Case 率 6.42%→1.97%、优于 GPT-5.4 的 4.60%；「环境异常」验证墙正文不可读
- [微信公众号文章（GWyIBsPlhORN6a1ECyfv7A：AgentDoG2 + ManipulationArena + SafeRSI）](https://mp.weixin.qq.com/s/GWyIBsPlhORN6a1ECyfv7A) — 批次5 内容工厂通道命中（2026-12-10 索引）；CF 摘要：AgentDoG2 框架用 ManipulationArena 复现长任务隐蔽目标操纵、三款轻量守卫模型提前识别风险、SafeRSI 把失败记录转化为防御更新；「环境异常」验证墙；arXiv www "SafeRSI" 0 命中、GitHub "AgentDoG" search 触匿名配额 403；疑与旧待核验 863046「Safe RSI」同源（批次5 实测 2026-12-10T21:29:58+08）
- [微信公众号文章（_HXvEUAzS0JE2vbdyTYL5g：提案者模型修改运行框架）](https://mp.weixin.qq.com/s/_HXvEUAzS0JE2vbdyTYL5g) — 批次5 内容工厂 en-selfimproving 通道唯一命中（2026-12-08 索引）；CF 摘要：训练专门提案者模型在执行反馈中学习修改运行框架、跨任务泛化，21 个未见家族单步修改平均分 0.32→0.62、多轮中 4B 平均表现反超 35B 教师；「环境异常」验证墙；主题与已收录 C-Vis 2612.15338（Proposer-Solver）及 Harness RSI 2612.15230 谱系相近但同一性不可证实（批次5 实测 2026-12-10T21:29:58+08）

## 核验说明

- 实测通道：GitHub 条目走 api.github.com REST 端点（批次1预算 25/25 用尽，GitHub.com 网页直连本机通道超时不计为条目失败）；arXiv 21 条 + 独立域名 6 条直链 curl -w 实测；抽查复测 3 条（cs/0309048、lilianweng、sakana.ai）与批量一致。GitHub 条目字段（stars/语言/许可/push）逐字节 jq 提取自原始落盘响应（详情见 `data/catalog-audit.json`）；直链条目仅含状态码实测。
- 批次2 策展人复测通道（2026-11-29T02:10–02:11+08）：GitHub core API 8/8 全部 200（其中 sentrux/Formal-Verification-RSI/NeoHorse/Dream-RSI 四项与独立核验通道逐字节一致；SenseNova 1153→1162★、Loopers 494→523★ 为活跃仓自然增长，与 push 活动一致）；arXiv 直链 4 条 + prism-shadow 博客直链 1 条全部 200；alignmentforum 第 4 次复测仍 429（如实记录，维持待核验）。
- 分类骨架与中文一句话定位属编辑层（按「开源项目/论文/技术方案」三类型裁剪自上游快照结构，共 7 类 + 待核验，符合 5–8 顶层类规范）；条目均源自输入快照，零记忆新增。
- papers 与官方代码仓分列各计一次（DGM、SEAL、ACE、ADAS、STaR 成对）；无跨类重复收录行。
- [Archived] 判定：push 早于 2024-11-28 → funsearch、Voyager、awesome-automl-papers（历史奠基性条目按规范保留并标注）；METR/RE-Bench 按 API archived=true 标注。
- 本批无记忆偏差项（候选池即快照，无 hint 修正）；唯一未核验条目见「待核验」节，未静默删除。（批次1 存档记录；合并后本文件计数见下。）
- **每文件条目计数（批次2 合并后终值）**：本 MD 条目行 67（收录 64 + 待核验 3）。分类计数：综述与理论奠基 9 · 模型级核心方法 6 · Harness级核心论文 10 · 开源项目（框架与工具）23 · 基准与评测 5 · 相关合集 6 · 博客与讨论 5 · 待核验 3。批次2 净增收录 13 行 = 12 个 canonical 实体 + JevRSI 论文/官方仓按规范分列各计一次；同源合并 3 条推文、rejected 11 条（纯媒体转述已剔除）；13 条批次1窗口候选全部经一手核验处理完毕。
- **批次3 同步核验通道**：窗口调研 2026-12-04T20:45（内容工厂 + Web/学术双源）；全量条目核验 2026-12-05T06:12–06:13（GitHub core API 匿名 15/15 全部 200，含相关合集 2 条；arXiv 直链 12/12 全部 200；证据 `reports/rsia-b3-spotcheck-20261205.json` 与 `reports/rsia-b3-spotcheck-arxiv-20261205.json`）；独立第三通道复验 2026-12-05T18:00（OpenViking/GenericAgent/EvoMap 三仓 + arXiv 2612.06167 全部命中）。待核验 4 条于 2026-12-06T02:06:02+08 全量复测：alignmentforum 第 6 次 429（Vercel Security Checkpoint）、51CTO 两篇 200 但正文为 EO_Bot JS 壳（986B/987B）、微信文章 200/18164B 但正文为「环境异常」验证墙，全部维持待核验、未计入收录。
- **批次4 同步核验通道（2026-12-08）**：窗口调研 2026-12-07T20:45–21:08（内容工厂 + Web/学术双源，原始件 `reports/rsia-b4-raw-20261207/`，逐条核验元数据见 `data/catalog-audit.json` batch4_window_20261207 节）；新增收录 29 行全部一手实测（GitHub core API 17 仓全部 200、arXiv 直链全部 200、直连/fxtwitter 逐条记录）；新增待核验 7 条（51CTO EO_Bot JS 壳 x3、微信「环境异常」验证墙 x3、当日创建零星新仓 MiniCode 待复评），旧待核验 4 条批次4 复测仍不可核验（429 挑战页 / EO_Bot JS 壳 x2 / 微信验证墙），零静默删除。audit 合并脚本因窗口槽尾段中止未执行，由 2026-12-08 06:00 复盘槽机械收尾（原脚本零修改执行、24 个正文重拉字节与原判逐一吻合、reconstruction_note 登记），本文件覆盖仓内 data/ 副本。
- **批次5 同步核验通道（2026-12-11）**：窗口调研 2026-12-10T20:45–21:29（内容工厂 + Web/学术双源，原始件 `reports/rsia-b5-raw-20261210/`，逐条核验元数据见 `data/catalog-audit.json` batch5_window_20261210 节；audit batch5 节由 2026-12-11 06:00 复盘槽按 backup→current diff 机械重建并登记 reconstruction_note）；新增收录 20 行全部一手实测（arXiv abs 直链 14/14 全部 200、GitHub core API 6 个新候选仓全部 200（EvoScientist 首调瞬时 404、复测 200）、博客直链全部 200）；**arXiv export API 本窗口 5 次全部 429（无效通道，如实记录）**，改用官方 rss 5 类目全部 200；新增待核验 8 条（51CTO EO-Bot 挑战墙 x4、微信「环境异常」验证墙 x4），旧待核验 11 条全部复测维持，零静默删除。
- **当前汇总计数（2026-12-11 批次5 同步后；机械口径：`sed -n '/^## 综述与理论奠基/,/^## 核验说明/p' README.md | grep -E '^- \[' | grep -vc '](#'`）**：共 159 条目行（140 条已核验收录 + 19 条待核验）；分类分布：综述与理论奠基 14 · 模型级核心方法 13 · Harness级核心论文 27 · 开源项目（框架与工具） 53 · 基准与评测 11 · 相关合集 9 · 博客与讨论 13 · 待核验 19。
