# Awesome RSI[![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome)

> RSI（递归自我改进）资源合集：综述与理论奠基、模型级核心方法、Harness 级核心论文、开源项目、基准与评测、相关合集、博客与讨论及待核验候选。
> [Archived] = 长期无更新或 API archived=true。本清单条目元数据采用 CC0-1.0 发布，各收录仓库与论文遵循其自身开源许可。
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
- [Generalized Residual Closure: A Unified Theory of Continual Learning and Recursive Self-Improvement](https://arxiv.org/abs/2612.04596) — 将学习系统视为需保持未来相关关系可用的因果过程，给出现代学习系统与经典 RSI 的统一形式定义 — 实测 200（策展人实测 2026-12-04T20:52–20:56+08）
- [Self-Evolve Safely: Quantifying and Mitigating Misevolution in Multimodal Agents with Uncertainty and Intent](https://arxiv.org/abs/2612.02376) — 量化并缓解多模态自演化代理的 misevolution（偏离意图的演化）：不确定性与意图双通道 — 实测 200（策展人实测 2026-12-04T20:52–20:56+08）
- [Recursive Self-Improvement in Embodied Agents: What the Robot Experiments Show](https://arxiv.org/abs/2612.06775) — 综述：机器人能否用经验改变自己的下一次学习实验方式并在同资源下获得更多学习，跨机器人策略与技能库梳理具身 RSI 证据 — 实测 200（策展人实测 2026-12-07T20:57:09+08）
- [Recursive Self-Improvement of Large Language Models: A Meta-Analysis](https://arxiv.org/abs/2612.14864) — 对「模型采样→打分规则选取→在自身输出上再训练」自训练环做元分析：量化改进规模、变异性与相关因素，回应单篇自报指标不可互比问题 — 实测 200（提交 2026-12-09，策展人 abs 页实测 2026-12-10T21:29:58+08，RSS 通道发现）
- [The Hegel Machine: Epistemic Recursive Self-Improvement Where the History of Assumptions Is the Theory Itself](https://arxiv.org/abs/2612.13350) — 认识论 RSI：科学不丢弃被反驳理论而是收窄其有效域并保留旧式在其仍成立处，把「假设史」本身提升为理论层 — 实测 200（提交 2026-12-08，策展人 abs 页实测 2026-12-10T21:29:58+08）

- [Akvan: An AI Worm with no Off Switch --- and No Clear Way to Find One](https://arxiv.org/abs/2612.24445) — 无开关 AI 蠕虫分析：可自复制/自改进的智能体系统其停止与检测均无明确手段，RSI 失控面风险案例 — 实测 200（提交 2026-12-15，策展人 abs 页实测 2026-12-16T21:35–21:36+08）

- [Recursive Self-Deterioration: When Coupled Learning Mechanisms Undermine Self-Improvement](https://arxiv.org/abs/2612.31822) — 分析 coupled learning mechanisms 如何共同导致递归自退化（RSD），并提出 largely 从各单机制运行估计其联合性质。 — 实测 200（提交 2026-12-19，批次9 策展人 abs 页实测 2026-12-22T21:04:45+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2612.31822.html`）

## 模型级核心方法

- [STaR: Bootstrapping Reasoning With Reasoning](https://arxiv.org/abs/2203.14465) — 基线锚点：生成解释→筛选正解→微调的自举循环 — 实测 200（NeurIPS 2022）
- [Self-Rewarding Language Models](https://arxiv.org/abs/2401.10020) — 模型生成并自评自身数据，重复对齐轮 — 实测 200（ICML 2024）
- [RLAIF vs. RLHF: Scaling Reinforcement Learning from Human Feedback with AI Feedback](https://arxiv.org/abs/2309.00267) — AI 反馈作为直接人类反馈的可扩展替代 — 实测 200（ICML 2024）
- [Self-Play Fine-Tuning Converts Weak Language Models to Strong Language Models](https://arxiv.org/abs/2401.01335) — 无新增人工标注的自博弈偏好学习 — 实测 200（ICML 2024）
- [Beyond Human Data: Scaling Self-Training for Problem-Solving with Language Models](https://arxiv.org/abs/2312.06585) — ReST：对模型自生成解反复采样、过滤、再训练 — 实测 200（TMLR 2024）
- [Self-Adapting Language Models](https://arxiv.org/abs/2506.10943) — SEAL：自行生成适配数据与微调指令；官方代码仓见开源项目节 — 实测 200（NeurIPS 2025）
- [From Self-Correction to Self-Evolution: Agentic Test-Time Learning for Mathematical Reasoning](https://arxiv.org/abs/2612.03069) — 把纠错经验沉淀为可复用技能，从自我纠错推进到测试时自演化数学推理 — 实测 200（策展人实测 2026-12-04T20:52–20:56+08）
- [LoopEngine: Recursive Self-Improvement of Generalist Robot Policies from Deployment Rollouts](https://arxiv.org/abs/2612.06147) — 部署回滚（成败混合）上训练通用机器人策略的 RSI 路线（具身领域应用） — 实测 200（策展人实测 2026-12-04T20:52–20:56+08）
- [SpikeRSI: Recursive Self-Improvement for Spiking Neural Network Design](https://arxiv.org/abs/2612.05516) — 脉冲神经网络设计的递归自我改进：AI 设计更好的 AI 并改进设计方法本身 — 实测 200（策展人实测 2026-12-04T20:52–20:56+08）
- [Minimalist Recursive Self-Improvement: Autonomous Strategy Evolution and Its Stability Limits](https://arxiv.org/abs/2612.07676) — Qwen2.5-Math-1.5B 固定 K12 语料上：脚手架自训练（ScafRSI）22 代持续改进但随熵急剧收缩而减速，去脚手架后的自主策略演化及其稳定性上限（Task gain 可测、存在平台期） — 实测 200（策展人实测 2026-12-07T20:57+08）
- [AOPSI: Assisted On-Policy Self-Improvement for World Action Models](https://arxiv.org/abs/2612.07980) — 世界动作模型在专家演示训练下的 action-exposure bias 的 on-policy 自我改进缓解路线（辅助式，冻结/在线设定见摘要） — 实测 200（策展人实测 2026-12-07T20:57+08）
- [Preserving Task Principles in Recursive Self-Play](https://arxiv.org/abs/2612.14114) — 任务生成式递归自博弈的学习目标只优化演进课程上的性能、未显式保证对任务原则的持续遵循（adherence），指出目标失配 — 实测 200（提交 2026-12-09，策展人 abs 页实测 2026-12-10T21:29:58+08）
- [C-Vis: Targeted Self-Evolution of Vision-Language Models via Autonomous Curriculum Synthesis](https://arxiv.org/abs/2612.15338) — VLM 自演化后训练：Proposer-Solver 自博弈升级任务难度但缺定向性，自主课程合成实现定向自演化 — 实测 200（提交 2026-12-09，策展人 abs 页实测 2026-12-10T21:29:58+08）

- [Echo Distillation: Language Model Self-Improvement with Repeated Teacher Prompts](https://arxiv.org/abs/2612.10980) — 重复 prompt 可改善预测但推理输入变长；检验冻结模型在 prompt 重复下的预测能否蒸馏回自身 — 实测 200（提交 2026-12-07，前窗口漏采补录、实测）
- [CAMEL: Capability-Aware Motif Self-Evolution for Video LLMs](https://arxiv.org/abs/2612.12962) — 视频 LLM 经迭代任务生成与自训练走 RSI 路线；自演化需能力感知（capability-aware motif）— 实测 200（提交 2026-12-08，前窗口漏采补录、实测）
- [Listen, Look Up, Learn: Towards Recursively Self-Improving Automatic Speech Recognition](https://arxiv.org/abs/2612.12673) — 理想语音识别器应在服务域中越听越准：独立自检错误并学会不再重复犯错（RSI 落到 ASR） — 实测 200（提交 2026-12-08，前窗口漏采补录、实测）
- [A Seed Agent That Improves Its Own State: Guidance and Invention Across Seven Areas, with a Ten-Seed Replication and Preregistered Ablations](https://arxiv.org/abs/2612.12330) — 窄口径自改进：单个持久代理能否改进固定学习过程所依赖的状态（经验、引导模型等）；十种子复现 + 预注册消融 — 实测 200（提交 2026-12-08，前窗口漏采补录、实测）
- [TS-RSI: Recursive Self-Improvement in Long-Term Time Series Forecasting](https://arxiv.org/abs/2611.36174) — 为每个 RSI 循环配备手写对手的长期时间序列预测 RSI 框架；待核验 微信 6YNGIxHfagwE0XX2C_dntg（浙大 TS-RSI）的一手论文，同源闭环；与本部 TSAW 项目交叉 — 实测 200（提交 2026-11-26，实测）

- [SENS: Self-Evolving LLM via OPD for Needs-Driven Synthesis](https://arxiv.org/abs/2612.20551) — 需求驱动合成自演化：用模型 post-RL 副本作为信号持续生成适配当前模型状态的训练数据，替代静态语料与手工难度升级 — 实测 200（提交 2026-12-13，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [RSI-ICD: Recursive Self-Improvement of Multi-Agent Workflows for Clinical Coding](https://arxiv.org/abs/2612.21618) — 临床 ICD 编码多代理工作流 RSI：复核代理检查争议编码并自动修订编码程序本身，修复漏程/丢证据问题 — 实测 200（提交 2026-12-14，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [DriveRSI: Recursive Self-Improvement of World Action Models for End-to-end Autonomous Driving](https://arxiv.org/abs/2612.22613) — 端到端自动驾驶世界动作模型 RSI：把仅服务动作生成的想象力用于自我改进式后训练 — 实测 200（提交 2026-12-14，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [From Zero to Evolved: Autonomous Model Development for Self-Improvement with Zevo](https://arxiv.org/abs/2612.22933) — Zevo：把语言模型开发变成持续反馈闭环的自改进多代理系统，无人驱动模型改进 — 实测 200（提交 2026-12-14，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [ARISE: Rehearsing Robot Actions with a Self-Evolving Stage-Structured Skill Tree](https://arxiv.org/abs/2612.24235) — 自演化阶段结构化技能树为机器人动作预演：缓解精确规划下仍不可逆的执行失败 — 实测 200（提交 2026-12-15，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [EvoDRL: Evolve, Distill, and Reinforce -- From Self-Evolving LLM Portfolios to Compact Students under Sparse Feedback](https://arxiv.org/abs/2612.24603) — 演化-蒸馏-强化三阶段：把自演化 LLM 组合在稀疏反馈下压缩为紧凑学生模型（推荐类 contextual 决策） — 实测 200（提交 2026-12-15，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [BoRSI: Brain-Oriented Recursive Self-Improvement for Agents](https://arxiv.org/abs/2612.24958) — 脑取向 RSI：针对任务学习过拟合反馈并干扰先验知识、限制记忆泛化的问题设计双通路改进机制 — 实测 200（提交 2026-12-15，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [GigaBrain-R0: Recursive Self-Improvement-Empowered Online RL for Precise Robotic Manipulation](https://arxiv.org/abs/2612.26856) — 精确机器人操作在线 RL 框架：Human-in-the-Loop 与 Agent-in-the-Loop 双模式，AIL 启用 RSI（固定监督代理驱动改进循环） — 实测 200（提交 2026-12-16，实测 2026-12-19T20:53–20:54+08）
- [Training at the Capability Frontier: Self-Improving Search Agents via Policy-Guided Task Synthesis](https://arxiv.org/abs/2612.28290) — 策略引导合成「随代理改进仍具挑战」的前沿任务以摊薄长搜索后训练成本；官方实现见开源项目节 cirrus-agents/cirrus-search — 实测 200（提交 2026-12-17，实测 2026-12-19T20:53–20:54+08）
- [Recurva: Explicit Recursive Self-Improvement via Nested Loops](https://arxiv.org/abs/2612.29132) — 以嵌套循环显式化 RSI：任务收益无法区分「更好的系统」与「更好的改进者」，状态/任务/预算多变时收益难归因；给出可归因的显式递归机制（Improver gain 证据级） — 实测 200（提交 2026-12-17，实测 2026-12-19T20:53–20:54+08）

- [Learning to Evolve: Skill-Policy Co-Evolution for Self-Evolving Agents](https://arxiv.org/abs/2612.32082) — SCALE 技能-策略共演化：用 skill-conditioned velocity field 评估候选技能对长期策略演化的影响，缓解 evolutionary stagnation。 — 实测 200（提交 2026-12-19，批次9 策展人 abs 页实测 2026-12-22T21:04:47+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2612.32082.html`）
- [MUSEA: Towards Sample-Efficient Recursive Self-Improvement in Algorithm Synthesis](https://arxiv.org/abs/2612.32345) — 多代理算法合成 RSI：任务规划、候选评估与搜索期自我改进，提升 sample efficiency。 — 实测 200（提交 2026-12-19，批次9 策展人 abs 页实测 2026-12-22T21:04:50+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2612.32345.html`）
- [Choose Your Moment: Selective Evolution of LLM Agents via Latent Reasoning Dynamics](https://arxiv.org/abs/2612.33056) — Latch 通过 latent reasoning dynamics 判断何时值得更新模型参数，权衡频繁更新的成本/过拟合与延迟更新的重建成本。 — 实测 200（提交 2026-12-20，批次9 策展人 abs 页实测 2026-12-22T21:04:53+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2612.33056.html`）
- [Understanding the "Recursive" in Recursive Self-Improvement: Lessons from Automated Kernel Optimization](https://arxiv.org/abs/2612.33075) — RSI-Kernel 两层循环：内层 evidence-guided kernel refine，外层蒸馏可复用规则并初始化后继 optimizer。 — 实测 200（提交 2026-12-20，批次9 策展人 abs 页实测 2026-12-22T21:04:55+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2612.33075.html`）
- [CLS-RSI: Complementary Learning Systems for Recursive Self-Improving Agents](https://arxiv.org/abs/2612.35114) — Complementary Learning Systems：fast wake 的 scoped skills/code 经 paired probes 通过，slow sleep Consolidate，减少对已正确回答和未见任务的 collateral regression。 — 实测 200（提交 2026-12-21，批次9 策展人 abs 页实测 2026-12-22T21:04:57+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2612.35114.html`）
- [$R^3$ = RSI Freedom? One Model, Three Roles, and the Ability to Improve the Improver](https://arxiv.org/abs/2612.35479) — 一模型三个嵌套角色：solve task / improve solver / improve improver；weight-space programming 自身，显式目标化 improver 能力。 — 实测 200（提交 2026-12-21，批次9 策展人 abs 页实测 2026-12-22T21:05:00+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2612.35479.html`）
- [Frontis-MA1: Training an AI4AI Model towards Recursive Self-Improvement in Machine Learning Engineering](https://arxiv.org/abs/2607.28568) — AI4AI model 通过 machine learning engineering，execution-grounded operator training 与 long-horizon evolution，OpenMLE stack testbed。 — 实测 200（提交 2026-07-30，批次9 策展人 abs 页实测 2026-12-22T21:07:36+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2607.28568.html`）

## Harness级核心论文

- [Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304) — LLM 编写的改进器改进「负责改进的程序」，经典 RSI 演示 — 实测 200（COLM 2024）
- [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714) — 按用户指标自动优化提示与演示的声明式 LM 程序编译 — 实测 200（NeurIPS 2023 R0-FoMo Workshop）
- [Promptbreeder: Self-Referential Self-Improvement Via Prompt Evolution](https://arxiv.org/abs/2309.16797) — 任务提示与生成改进的变异提示共同进化 — 实测 200（ICML 2024）
- [Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models](https://arxiv.org/abs/2510.04618) — ACE：生成-反思-策展演化结构化 playbook 上下文，避免上下文坍缩；官方实现见开源项目节 — 实测 200（ICLR 2026）
- [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) — 以自然语言反思跨试验改进代理 — 实测 200（NeurIPS 2023）
- [Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) — 自改写编码代理 + 经验证的开放式改进档案库；官方实现见开源项目节 — 实测 200（ICLR 2026）
- [Think Once, Act Fast: Cost-Effective Recursive Self-Improvement for Decision Model Harness](https://arxiv.org/abs/2611.22432) — JevRSI：Jev 风格决策模型实时选动作、异步大模型递归改进状态记忆/流程/世界模型三类外挂模块（与官方代码仓交叉锚定，见开源项目节） — 实测 200（策展人复测 2026-11-29T02:11+08；标题取自 arXiv 原文）
- [GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance](https://arxiv.org/abs/2611.23476) — 以 regret guidance 稳定 RSI 循环（与 51cto/862057 同源合并计一条） — 实测 200（策展人复测 2026-11-29T02:11+08）
- [Recursive Collective Intelligence: Emergence on an Equal-Budget Ladder in Multi-Agent LLM Systems](https://arxiv.org/abs/2611.32606) — 多智能体等预算阶梯上的涌现（斯坦福联合 UC Berkeley/NVIDIA/西北，作者阵容与转述一致） — 实测 200（策展人复测 2026-11-29T02:11+08）
- [From Repositories to Training Environments: Scaling Long-Horizon Coding Agents with Environment Evolution Loop](https://arxiv.org/abs/2611.21152) — 仓库到训练环境：环境演化环扩展长程编码代理（一手来源经 arXiv 检索标题逐项确认，中高置信） — 实测 200（策展人复测 2026-11-29T02:11+08）
- [StageGate-RSI: Stage-Decoupled Attribution and Statistically Gated Recursive Self-Improvement for Agentic Vulnerability Discovery](https://arxiv.org/abs/2612.06134) — 阶段解耦归因 + 统计门控，让漏洞发现代理从自身执行轨迹安全地递归自改进 — 实测 200（策展人实测 2026-12-04T20:52–20:56+08）
- [RSInfer: Re-architecting LLM Serving Engines for Fast, Safe, and Accountable Self-Improvement](https://arxiv.org/abs/2612.05815) — 面向编码代理分钟级探测/改写/基准化重写调度器、缓存与 GPU kernel 的推理引擎再架构（快、安全、可问责） — 实测 200（策展人实测 2026-12-04T20:52–20:56+08）
- [HyperInfraRSI: Evidence-Guided Optimization of Distributed Model Training](https://arxiv.org/abs/2612.05885) — 规划代理读取训练框架 trace 提出代码/配置变更、试验门控验证的分布式训练设施自优化 — 实测 200（策展人实测 2026-12-04T20:52–20:56+08）
- [MESH: Co-Evolving Beliefs and Solutions for Recursively Self-Improving Discovery](https://arxiv.org/abs/2612.00733) — 有限预算下信念与解共同进化的递归自改进发现循环 — 实测 200（策展人实测 2026-12-04T20:52–20:56+08）
- [ReBranch: Self-Evolving Agents through Retrospective Branching](https://arxiv.org/abs/2612.01870) — 把失败证据转为「回溯早期决策 + 尝试候选动作」的分支，自演化代理 — 实测 200（策展人实测 2026-12-04T20:52–20:56+08）
- [MemRSI: Learning Self-Improving Memory Agents via Recursive Policy-Harness Evolution](https://arxiv.org/abs/2611.36706) — 记忆管理器依据自身失败反馈递归进化策略与 harness；与本期内容工厂 MemRSI 解读文章同源合并（解读称长期对话记忆平均 +8.6 分） — 实测 200（提交 2026-11-26，经内容工厂通道发现并策展人实测 2026-12-04T20:59+08）
- [CoEvo-RSI: A Recursive Self-Improvement Framework for Long-Horizon Model--Harness Co-Evolution](https://arxiv.org/abs/2612.06756) — 仅进化 harness 会放大模型与执行接口的错配：长时程下模型与 harness 共同进化的 RSI 框架 — 实测 200（策展人实测 2026-12-07T20:57:10+08）
- [NovaHarness: Recursive Self-Improvement of Financial Agent Harnesses](https://arxiv.org/abs/2612.07186) — 金融分析代理 harness（检索+推理编排）的 RSI 自动演化；现有 harness RSI 多面向编码任务，本文转向金融域（对本部量化场景直接相关） — 实测 200（策展人实测 2026-12-07T20:57:08+08）
- [Verified Experience and Shared Skills for Safe, Speedy, Self-Evolving Coding Agents](https://arxiv.org/abs/2612.07455) — S-Code 开源编码 harness 的自演化层：把经过验证的修复沉淀为简短可复用的 Experience，模型权重与代理代码保持不变 — 实测 200（策展人实测 2026-12-07T20:57+08）
- [Rethinking Agent Skill Orchestration: Do we Need to Compile Skills Before Each Execution?](https://arxiv.org/abs/2612.07398) — 同类任务反复执行时逐实例重编译技能额外消耗 LLM 调用与延迟并丢弃已积累经验：技能编排复用/缓存路线 — 实测 200（策展人实测 2026-12-07T20:57+08）
- [Learned Behavior as Ambient Authority: Confining Cross-Context Disclosure Drift in Self-Evolving LLM Agents](https://arxiv.org/abs/2612.07857) — 安全研究（无攻击者基线）：自演化代理把某授权上下文习得的规程/记忆无差别复用到其他上下文，形成「环境权限」式跨上下文披露漂移及其约束方法 — 实测 200（策展人实测 2026-12-07T20:57+08）
- [Asynchronous Agentic Poisoning](https://arxiv.org/abs/2612.06851) — 攻击面研究：针对记忆演化型自演化代理的异步投毒（自我进化部署期机制被利用） — 实测 200（策展人实测 2026-12-07T20:57+08）
- [Freehand: The Bitter Lesson Comes to Agent Harnesses](https://arxiv.org/abs/2612.02442) — 苦涩教训降临 harness：主流 harness 替模型预先决定大部分流程对弱模型有助、但限制强模型；官方代码仓 microsoft/FreeHand 见开源项目节（按规范分列各计一次） — 实测 200（提交 2026-12-01，前窗口漏采、本窗口经 rss.arxiv.org 通道发现，策展人实测 2026-12-10T21:29:58+08）
- [Rethinking Search Agents Beyond Weights: Harness Evolution via Recursive Self-Improvement](https://arxiv.org/abs/2612.15230) — 开放网络搜索代理的测试时 Harness RSI：处理静默检索失败、judge 打分噪声与编辑归因三大验证难题 — 实测 200（提交 2026-12-09，策展人实测 2026-12-10T21:29:58+08）
- [HarnessWorld: Learning to Look Ahead for Efficient Recursive Self-Improvement of Agent Harnesses](https://arxiv.org/abs/2612.15249) — 用世界模型预测 harness 编辑效果以降低试错成本；一步评分会低估长期收益编辑，需向前看 — 实测 200（提交 2026-12-09，策展人实测 2026-12-10T21:29:58+08）
- [EvoHint: Evolving Agent Harnesses through a Learnable Hint Generator](https://arxiv.org/abs/2612.15347) — 以可学习提示生成器进化代理 harness — 实测 200（提交 2026-12-09，策展人实测 2026-12-10T21:29:58+08）
- [MiniMax Code: Harness Engineering for Agent Efficiency](https://arxiv.org/abs/2612.13801) — 同一 M4 checkpoint × 8 主流编码 harness × 230 任务：顶级分数趋同但每任务 token 成本差近 3 倍；agent-harness 效率工程研究 — 实测 200（提交 2026-12-08，策展人实测 2026-12-10T21:29:58+08）

- [HarnessWeaver: Continual Self-Improvement through Task-Conditioned Harness Composition and Model Routing](https://arxiv.org/abs/2612.16328) — 持续自我改进需代理把既有经验用于后续任务，失败可能源于执行器能力不足或规划/路由不当；按任务条件做 harness 组合与模型路由 — 实测 200（提交 2026-12-10，实测）
- [ASSAY: Testing Harness Edits Where the Agent Fails](https://arxiv.org/abs/2612.17171) — 自动 harness 进化以失败轨迹指导 prompt/工具/记忆/控制逻辑编辑，每轮在代理失败处测试编辑 — 实测 200（提交 2026-12-10，实测）
- [Harness/Model Co-Design at the Architectural Level via Programmable Latent Context](https://arxiv.org/abs/2612.15697) — 现有 harness/model 协同设计多属后训练延伸、文本通道固定；以可编程潜在上下文做架构级协同设计 — 实测 200（提交 2026-12-09，前窗口漏采补录、实测）
- [When the Gate Fails: Failure Semantics and the Limits of Pre-Tool Mediation in AI Agents](https://arxiv.org/abs/2612.16477) — 生产代理 harness 在每个工具调用前置 gate（外部钩子/进程内插件），安全研究视其为二元分类器；本文给出失效语义与能力边界 — 实测 200（提交 2026-12-10，实测）
- [LoopROS: A Deployable Embodied Recursive Self-Improvement Framework Based on Logical and Physical Constraints](https://arxiv.org/abs/2612.16642) — 具身 RSI：以逻辑与物理约束为可部署框架，让机器人在真实交互中渐进精化操作技能 — 实测 200（提交 2026-12-10，实测）
- [Better at Tasks, Better at Self-Improvement? Controlling Collateral Regressions in Recursive Self-Improvement via Error Books](https://arxiv.org/abs/2612.16674) — 标准评测只看终局任务准确率，忽略自改进能力本身的附带退化；以 Error Books 控制附带回归（Improver gain 证据级） — 实测 200（提交 2026-12-10，实测）
- [FleetRSI: Scaling Recursive Self-Improvement for LLM Serving via Agent-GPU Disaggregation](https://arxiv.org/abs/2612.16214) — RSI 让 LLM 代理跨 kernel/scheduler/并行拓扑自动优化服务引擎；以 Agent-GPU 解耦扩展 RSI — 实测 200（提交 2026-12-10，实测）
- [SwiftReboot: Fast LLM Inference Engine Restart through Fine-Grained Resource Reuse](https://arxiv.org/abs/2612.16000) — RSI 等新工作流导致服务引擎高频重启、初始化成本反复出现；细粒度资源复用加速重启（RSI 循环的系统层支撑） — 实测 200（提交 2026-12-10，实测）
- [Anydev-Auto: A Self-Improving System for AI Inference, from Human-in-the-Loop to Fully Automatic](https://arxiv.org/abs/2612.10445) — AI infra 之 RSI 之问：AI 代理能否改进 AI 模型所运行的软件；自改进推理引擎系统，从人在环到全自动 — 实测 200（提交 2026-12-07，前窗口漏采补录、实测）
- [Armil: Verifiable Recursive Self-Improvement of AI Infrastructure](https://arxiv.org/abs/2612.11567) — 模型已能优化自身运行的 kernel 与运行时、跨轮加速自身基础设施；当优化器与被优化对象同源时可验证性成为问题 — 实测 200（提交 2026-12-07，前窗口漏采补录、实测）
- [Constitutional Multi-Order Recursive Self-Improvement: Anytime-Valid Statistical Gating and Sandboxed Meta-Optimization](https://arxiv.org/abs/2612.11856) — 自改进架构改自身 prompt/搜索策略/源码；无不可动摇的统计与结构性门控则改进不可信，提出任意时刻有效统计门 + 沙箱元优化 — 实测 200（提交 2026-12-07，前窗口漏采补录、实测）
- [Forth-and-Back: Experiential Learning for Self-Evolving Agents through Back-Propagated Failure Attribution](https://arxiv.org/abs/2612.12383) — 自演化代理复用历史执行教训：成功轨迹给可复用行为，失败经反向传播式归因转化为改进信号 — 实测 200（提交 2026-12-08，前窗口漏采补录、实测）
- [Kinex: One Self-Improving Agent for Every Robot](https://arxiv.org/abs/2612.12448) — 编码代理擅长软件工程，控制物理机器人仍缺通用具身 harness；现有 harness 依赖刚性任务规格 — 实测 200（提交 2026-12-08，前窗口漏采补录、实测）
- [Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents](https://arxiv.org/abs/2612.13193) — 自动化机器人使用 harness 的递归自我改进：编码代理依执行反馈修订 harness 指令与可执行工具、模型权重不动 — 实测 200（提交 2026-12-08，前窗口漏采补录、实测）
- [Guarding Memory Validity: Learning Joint Schema and Content Maintenance for Trustworthy Self-Evolving Agents](https://arxiv.org/abs/2612.12580) — 自演化代理不改权重、靠持续更新持久记忆自我提升，但错误编辑跨轮被信任并累积成记忆自污染 — 实测 200（提交 2026-12-08，前窗口漏采补录、实测）
- [ASGM: Agent System Gödel Machine](https://arxiv.org/abs/2612.12732) — RSI 使代理提升自身能力，但现有多代理系统（MAS）的组织与协作方式仍主要人为设定 — 实测 200（提交 2026-12-08，前窗口漏采补录、实测）
- [When Solver Progress Outruns Selection in Self-Evolving Agents](https://arxiv.org/abs/2612.12902) — 自演化代理通过重写求解器的 skill/prompt/记忆/工作流改进；在多候选可审计任务上选择器落后于求解器进步时产生失配 — 实测 200（提交 2026-12-08，前窗口漏采补录、实测）
- [When Does Evaluation-Policy Self-Rewriting Pay Off? Scheduling Dominance, Structural-Prior Erosion, and Guarded Code Adaptation](https://arxiv.org/abs/2612.13251) — 自改进代理越来越多地重写分配稀缺测试预算的评测策略本身，而非仅候选解；给出何时划算的条件分析 — 实测 200（提交 2026-12-08，前窗口漏采补录、实测）
- [Reference-Free Skill-Based Self-Evolution for Professional Work](https://arxiv.org/abs/2612.13587) — 基于技能的自演化让代理从经验学习，但现有方法依赖外部验证器判定成败；提出无参考自演化 — 实测 200（提交 2026-12-08，前窗口漏采补录、实测）
- [SELAS: Self-Evolving Legal Agent System](https://arxiv.org/abs/2612.12551) — 律师手写技能的legal agent 静态、维护成本高、难适配新查询；legal 域自演化代理系统 — 实测 200（提交 2026-12-08，前窗口漏采补录、实测）
- [CoEvo-RSI: When Harnesses Evolve, Which Models Should Follow?](https://arxiv.org/abs/2610.25078) — harness 演化时该让哪些模型跟进（模型-协同演化选择问题）；与已收录 2612.06756 CoEvo-RSI 同谱系前作、按规范分列各计一次 — 实测 200（提交 2026-10-18，由本窗口微信命中的同源一手反查、abs 实测）
- [CoEvo-Mem: Co-Evolving Retrieval Policy and Memory Bank for LLM Agents](https://arxiv.org/abs/2608.01739) — 检索策略与记忆库共同演化；待核验 51CTO 863270（AAAI 2027 报道）的一手论文，同源闭环 — 实测 200（提交 2026-08-03，实测）

- [Decide on a Copy, Act on Behalf: What a Process Sandbox Can and Cannot Guarantee for Self-Evolving Agents](https://arxiv.org/abs/2612.20339) — 自演化代理沙箱边界：代理把成功脚本存为技能并带密钥调用托管服务，单个投毒输入可致数据外泄/恶意技能持久化；给出进程沙箱能保证与不能保证的清单 — 实测 200（提交 2026-12-13，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [vHarness: Formally Verifying AI Agent Harnesses via a Microkernel Architecture](https://arxiv.org/abs/2612.20556) — 微内核架构 + 形式化验证 AI agent harness — 实测 200（提交 2026-12-13，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [Onus: Guilty Until Proven Better -- Self-Improving Tool-Using Agents Without Verifiers](https://arxiv.org/abs/2612.21080) — 无可信打分器、不可改权重场景下的无验证器自我改进：只改 agent 包（提示/技能/工具授权/审批门/代码），「有罪推定」式改进准入 — 实测 200（提交 2026-12-13，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [Revise, Replan, Remember: An Agentic Harness for Self-Improving Long-Form Audiovisual Storytelling](https://arxiv.org/abs/2612.21802) — 长视频叙事自改进 agentic harness：镜头缺失依赖信息时决策修订当前镜头并判断是否调整后续故事计划 — 实测 200（提交 2026-12-14，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [FoamRSI: Dual-level Harness Evolution for Agentic CFD Simulation in OpenFOAM](https://arxiv.org/abs/2612.23954) — OpenFOAM 代理式 CFD 的双层级 harness 演化：降低复杂仿真工作流的领域专家门槛 — 实测 200（提交 2026-12-15，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [Harness Matters: Code Execution versus Analytical Tools for Agentic Root Cause Analysis](https://arxiv.org/abs/2612.24182) — 代理根因分析中代码执行 vs 分析工具两种 harness 配置的对照实证 — 实测 200（提交 2026-12-15，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [AnchorOpt: Structured Runtime Optimization in Agent Harnesses](https://arxiv.org/abs/2612.25069) — agent harness 结构化运行时优化：工具调用、持久状态修改与错误恢复等高后果决策的联合优化（干预位置决定可观测与可执行面） — 实测 200（提交 2026-12-15，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [NavRSI: Navigating Multi-Objective Recursive Self-Improvement of Agent Harnesses](https://arxiv.org/abs/2612.25663) — harness 自动化优化是 LLM 代理 RSI 主线方向（不动权重、靠迭代修改 harness），但实践中须在任务效用、安全、token 消耗与工具调用成本等冲突目标间权衡；给出多目标导航框架 — 实测 200（提交 2026-12-16，实测 2026-12-19T20:53–20:54+08）
- [PinPatch: Self-Evolving Agent Procedures that Learn from Failure without Self-Diagnosis](https://arxiv.org/abs/2612.25716) — 小开源 LLM 做不好言语化自我诊断；让从演示归纳的可执行过程承担大部分行动，LLM 仅在决定/修复/收尾时被咨询，实现无言语化的失败学习 — 实测 200（提交 2026-12-16，实测 2026-12-19T20:53–20:54+08）
- [Sequential Admission and Predictive Participation of Symbolic Rules in Self-Evolving Agents under Delayed Feedback](https://arxiv.org/abs/2612.26143) — 自演化预测代理提出新符号规则时验证用收益标签尚未结算：Martingale-CEGAR 把可逆试用期权重与正式结构承诺解耦（预测域方法，与本部 TSAW 交叉） — 实测 200（提交 2026-12-16，实测 2026-12-19T20:53–20:54+08）
- [AuraWorld: An Agent Harness for Self-Evolving Code to World](https://arxiv.org/abs/2612.26709) — 代码驱动世界模型：编码代理书写可执行程序「世界」、扩散模型渲染观测；代理作为创造者观察-修订-使世界趋真，harness 自演化 — 实测 200（提交 2026-12-16，实测 2026-12-19T20:53–20:54+08）
- [SkillZip Pro Max: Bridging the Last Gap from Skill Compression to Real Billing Cost Savings for Self-Evolving Agents](https://arxiv.org/abs/2612.28833) — 自演化代理把教训与例外沉淀为可复用技能；token 减少≠真实账单下降，压缩须同时保住推理引擎可缓存输入才能转化为服务成本节省 — 实测 200（提交 2026-12-17，实测 2026-12-19T20:53–20:54+08）
- [History-Aware and Scope-Constrained Skill Evolution for Coding Agents](https://arxiv.org/abs/2612.28888) — 代码库持续演化使积累的技能知识过时甚至误导新任务；技能须随库共演化，提出历史感知 + 作用域约束的技能演化 — 实测 200（提交 2026-12-17，实测 2026-12-19T20:53–20:54+08）
- [EvoServe: Evolving LLM Inference Serving Systems through Recursive Self-Improvement](https://arxiv.org/abs/2612.27311) — LLM 推理服务在固定算力下吞吐/延迟/质量互相牵制且瓶颈随部署漂移；RSI 循环持续重估瓶颈并按先验经验自适应搜索策略（与 FleetRSI/Armil 同谱系 AI infra RSI） — 实测 200（提交 2026-12-16，实测 2026-12-19T20:53–20:54+08）
- [Self-Induced Livelock in LLM Agent Harnesses](https://arxiv.org/abs/2612.29384) — harness 为缩短会话把旧消息压缩为摘要，可能丢弃模型刚需要的文件；重读又触发压缩丢另一文件形成活锁；用脚本替换模型即可复现（harness 失效模式实证） — 实测 200（提交 2026-12-17，实测 2026-12-19T20:53–20:54+08）


- [RedRSI-Serve: A Trustworthy, High-Efficiency, and Self-Evolving Multi-Agent RSI System for Production LLM Serving](https://arxiv.org/abs/2612.18163) — 面向生产级 LLM/VLM 推理服务的 Infra RSI：双演化多智能体工作流 + 引擎协同设计（受限编辑、端到端无损精度门禁、验证任务调度器与常驻权重/编译图缓存热更新），覆盖算子核函数、计算图、请求调度与集合通信，原生适配 SGLang/vLLM/vLLM-Ascend；官方仓见开源项目节（按规范分列各计一次） — 实测 200（提交 2026-12-11，实测 2026-12-21T11:00+08）

- [Lucky Runs or Real Lessons? Evidence-Gated Memory for Self-Improving Multimodal Agents](https://arxiv.org/abs/2612.32088) — 重复运行分数波动使 lucky runs 与真实 lessons 难区分；EGM 用 labelled execution traces 做 evidence-gated memory。 — 实测 200（提交 2026-12-19，批次9 策展人 abs 页实测 2026-12-22T21:05:02+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2612.32088.html`）
- [When Visible Rules Fail: Rule Violations and Safeguards in Self-Evolving Agents](https://arxiv.org/abs/2612.32722) — 文本记忆可保留规则却违反规则；simulated desktop/file-sharing 对比 learned memory、neutral text 与 rules alone，研究 safeguards。 — 实测 200（提交 2026-12-20，批次9 策展人 abs 页实测 2026-12-22T21:05:06+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2612.32722.html`）
- [From Failures to Evolution: Behavioral Rubrics for Self-Evolving Agent Harnesses](https://arxiv.org/abs/2612.33053) — harness evolution 中加入 behavioral specification，分离 desired behavior/context/boundary 与 harness 实现。 — 实测 200（提交 2026-12-20，批次9 策展人 abs 页实测 2026-12-22T21:05:08+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2612.33053.html`）
- [Recursive Autonomous Science through Self-Improving Agent Harnessing](https://arxiv.org/abs/2612.33746) — RAS 在闭环实验中改进 agents 自己的 prompts/skills/code harness；按 discovery 与 learning 双维度评分 costly/noisy experimental campaigns。 — 实测 200（提交 2026-12-20，批次9 策展人 abs 页实测 2026-12-22T21:05:11+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2612.33746.html`）
- [TreeHarness: Verified Task-Decomposed Search Trees for Experience Retrieval and a Causal Data Engine toward Recursive Self-Improvement](https://arxiv.org/abs/2612.34417) — 将长 horizon composite tasks 分解为 Task/Subtask/Manipulation/Step，按失败层归因并回溯，结合 WAM 多层动作与 analytic actions。 — 实测 200（提交 2026-12-21，批次9 策展人 abs 页实测 2026-12-22T21:05:13+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2612.34417.html`）
- [RoVeRSI: Rolling-Verified Recursive Self-Improvement from Noisy Feedback in Batched Data Streams](https://arxiv.org/abs/2612.25282) — batched data streams noisy feedback 下的 rolling-verified RSI：在后续任务测试 proposed rules 并移除不再有效的规则。 — 实测 200（提交 2026-12-15，批次9 策展人 abs 页实测 2026-12-22T21:05:16+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2612.25282.html`）
- [RedRSI-RL: Recursive Self-Improvement of Post-Training Infrastructure via Memory-Driven Evolving Workflows and Runtime Co-Design](https://arxiv.org/abs/2612.18215) — memory-driven evolving workflows + runtime co-design 改进 post-training infrastructure；四种 public recipes，但 simulated checks 不能直接度量 hardware throughput。 — 实测 200（提交 2026-12-11，批次9 策展人 abs 页实测 2026-12-22T21:05:18+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2612.18215.html`）
- [SEIS: Self-Evolving Inference Systems](https://arxiv.org/abs/2610.04646) — iterative agent sessions 演化完整 mini-sglang engine，代码与报告跨会话继承；报告 3.27× throughput，但无公开 evolved code/session histories。 — 实测 200（提交 2026-10-03，批次9 策展人 abs 页实测 2026-12-22T21:05:20+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2610.04646.html`）
- [SkillOpt: Executive Strategy for Self-Evolving Agent Skills](https://arxiv.org/abs/2605.23904) — 把 skill document 视为冻结 agent 的可训练状态；separate optimizer model 做 bounded edits，held-out validation 严格增益通过，部署无 inference-time model calls。 — 实测 200（提交 2026-05-22，批次9 策展人 abs 页实测 2026-12-22T21:07:30+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2605.23904.html`）
- [Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052) — 固定 base model 上自动搜索 task-specific model harnesses，覆盖 memory/retrieval/context 等模型周围代码的 end-to-end 优化。 — 实测 200（提交 2026-03-30，批次9 策展人 abs 页实测 2026-12-22T21:07:32+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2603.28052.html`）
- [RSIHub: A Composable Framework for Agent-Evolution Methods](https://arxiv.org/abs/2610.32253) — composable framework for agent-evolution methods：evaluator-driven learning、reproducible lineage 与 controllable modification。 — 实测 200（提交 2026-10-23，批次9 策展人 abs 页实测 2026-12-22T21:07:38+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2610.32253.html`）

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
- [sentrux/sentrux](https://github.com/sentrux/sentrux) — RSI 属实（描述明示 recursive self-improvement of code quality）：反馈闭环传感器工具链 — ⭐ 3346 · `Rust` · `MIT` · push 2026-03-19
- [sahibzada-allahyar/Formal-Verification-RSI](https://github.com/sahibzada-allahyar/Formal-Verification-RSI) — verified RSI：AI 形式化验证（Lean 4 + Dafny 证明检查、抓假证明/reward hacking） — ⭐ 2923 · `Python` · `MIT` · push 2026-10-22
- [TokenRhythm/NeoHorse](https://github.com/TokenRhythm/NeoHorse) — NeoHorse-1: Towards Recursive Self-Improvement via Agentic Post-Training with Routing Harness — ⭐ 1715 · `Python` · `Apache-2.0` · push 2026-09-26
- [zhengkid/Dream-RSI](https://github.com/zhengkid/Dream-RSI) — Dream-RSI: Recursive Self-Improvement through Evolving Worlds 官方仓 — ⭐ 1644 · 语言 `null`（API 实测） · license `null`（API 实测） · push 2026-10-23
- [PrimeIntellect-ai/prime-agent](https://github.com/PrimeIntellect-ai/prime-agent) — 自我改进 RLM 代理：编码工作流与长时自主任务 — ⭐ 23016 · `Rust` · `NOASSERTION` · push 2026-12-04（API 实测 20:56）
- [volcengine/OpenViking](https://github.com/volcengine/OpenViking) — 自演化代理上下文数据库：统一 Agent 记忆、知识 RAG 与技能 — ⭐ 43209 · `Python` · `AGPL-3.0` · push 2026-12-04（API 实测 20:57）
- [lsdefine/GenericAgent](https://github.com/lsdefine/GenericAgent) — 自演化代理：从 3.3K 行种子生长技能树，实现全系统控制 — ⭐ 14513 · `Python` · `MIT` · push 2026-12-03（API 实测 20:57）
- [MemTensor/MemOS](https://github.com/MemTensor/MemOS) — 自演化记忆 OS：超持久记忆 + 混合检索（记忆机制类，边界条目按记忆主线收录） — ⭐ 12577 · `TypeScript` · `Apache-2.0` · push 2026-12-04（API 实测 20:57）
- [EvoMap/evolver](https://github.com/EvoMap/evolver) — GEP 驱动的自演化引擎：Genes/Capsules 可审计进化 — ⭐ 8755 · `JavaScript` · `GPL-3.0` · push 2026-12-04（API 实测 20:57）
- [Human-Agent-Society/reef](https://github.com/Human-Agent-Society/reef) — 持续自我改进代理的基础设施 — ⭐ 7559 · `Python` · `Apache-2.0` · push 2026-12-04（API 实测 20:56）
- [EverMind-AI/Raven](https://github.com/EverMind-AI/Raven) — “Harness of Harnesses”：可信持久自演化多代理执行环境 — ⭐ 6415 · `Python` · `Apache-2.0` · push 2026-12-04（API 实测 20:57）
- [greyhaven-ai/autocontext](https://github.com/greyhaven-ai/autocontext) — 递归自我改进 harness：为代理及其后续迭代维护进化上下文 — ⭐ 1334 · `Python` · `Apache-2.0` · push 2026-12-02（API 实测 20:56）
- [miuuyy/Octopus-SI-OS](https://github.com/miuuyy/Octopus-SI-OS) — 自演化 agentic OS：以操作系统架构组织代理执行 — ⭐ 964 · `Rust` · `MIT` · push 2026-12-03（API 实测 20:57）
- [ksenxx/kiss_ai](https://github.com/ksenxx/kiss_ai) — 开源通用递归自演化 AI 系统：长时任务与持续学习 — ⭐ 564 · `Python` · `NOASSERTION` · push 2026-12-02（API 实测 20:57）
- [ReflexioAI/reflexio](https://github.com/ReflexioAI/reflexio) — 代理自我改进 harness：让代理自我改进的反馈环工具 — ⭐ 389 · `Python` · `Apache-2.0` · push 2026-12-04（API 实测 20:56）
- [Undertone0809/rudder](https://github.com/Undertone0809/rudder) — 自改进代理团队的本地 Agent harness：运行代理、审查工作、编排协作 — ⭐ 296 · `TypeScript` · `Apache-2.0` · push 2026-12-03（API 实测 20:56）
- [ThinkFlowLab/agentdescent](https://github.com/ThinkFlowLab/agentdescent) — 「参数是代理的梯度下降」：并行异步自改进框架 — ⭐ 217 · `Python` · `MIT` · push 2026-12-04（API 实测 20:57）
- [zhayujie/CowAgent](https://github.com/zhayujie/CowAgent) — 开源个人 AI 助手 / Agent Harness：规划任务、运行工具与技能、随记忆持续自演化（自演化为特性之一，边界条目按明示口径收录） — ⭐ 48274 · `Python` · `MIT` · push 2026-12-07（API 实测 20:56:36）
- [kirodotdev/KiroCrew](https://github.com/kirodotdev/KiroCrew) — 自我改进的持久开发工作区：跨会话持续接力完成开发任务 — ⭐ 5267 · `Python` · `Apache-2.0` · push 2026-12-07（API 实测 20:56:38）
- [Asymptote-Labs/agent-beacon](https://github.com/Asymptote-Labs/agent-beacon) — 跨 harness 自我改进记忆层（cross-harness self-improving memory layer） — ⭐ 4137 · `Go` · `MIT` · push 2026-12-07（API 实测 21:00:40）
- [Prism-Shadow/penguin-harness](https://github.com/Prism-Shadow/penguin-harness) — Unified and Stable RSI Platform（与相关合集节 Prism-Shadow/awesome-rsi 同谱系、不同实体分列） — ⭐ 3413 · `TypeScript` · `Apache-2.0` · push 2026-12-07（API 实测 20:56:39）
- [oceanbase/powercontext](https://github.com/oceanbase/powercontext) — 代理与 harness 上下文管理器：省 token 25–90%、多代理协作、自我改进与安全治理（API description 实测） — ⭐ 2060 · `Python` · `Apache-2.0` · push 2026-12-07（API 实测 20:56:40）
- [zeenie-ai/OpenCompany](https://github.com/zeenie-ai/OpenCompany) — Self-improving AI Employees：开源自我改进 AI 员工系统 — ⭐ 1125 · `Python` · `MIT` · push 2026-12-07（API 实测 20:56:42）
- [opencrabs/opencrabs](https://github.com/opencrabs/opencrabs) — 全能自主代理：self-improving、self-healing，TUI/CLI/Daemon 三形态、零遥测 — ⭐ 1038 · `Rust` · `MIT` · push 2026-12-07（API 实测 21:00:43）
- [fainir/most-capable-agent-system-prompt](https://github.com/fainir/most-capable-agent-system-prompt) — 一段系统提示词让编码代理（Claude Code/Codex/Cursor）为任意电脑工作搭建自改进代理系统 — ⭐ 896 · 语言 `null`（API 实测） · `MIT` · push 2026-12-06（API 实测 21:00:44）
- [vostride/agent-qa](https://github.com/vostride/agent-qa) — 自我改进 QA 代理：带记忆的测试 harness，自然语言写测试、每次运行学习并适应 UI 变化 — ⭐ 833 · `TypeScript` · `NOASSERTION` · push 2026-12-07（API 实测 21:00:45）
- [mobius-system/mobius](https://github.com/mobius-system/mobius) — Self-Evolving Multi-Agent Operation System — ⭐ 142 · `TypeScript` · `NOASSERTION` · push 2026-12-07（API 实测 20:56:45）
- [unifyai/unify-agent](https://github.com/unifyai/unify-agent) — 自我改进代理 harness 研究框架：研究助手如何学习任务与技能 — ⭐ 133 · `Python` · `MIT` · push 2026-12-06（API 实测 21:00:46）
- [Toyhom/EvoSprig](https://github.com/Toyhom/EvoSprig) — 自演化代理开源框架：可视化工作流、多代理协作、记忆与工具 — ⭐ 105 · `Python` · `NOASSERTION` · push 2026-12-07（API 实测 20:56:47）
- [zhang677/AccelOpt](https://github.com/zhang677/AccelOpt) — AI 加速器 kernel 优化的自我改进代理（MLSys 2026） — ⭐ 83 · `Python` · `Apache-2.0` · push 2026-12-07（API 实测 21:00:47）
- [Shadow-Azure/harness-evolution](https://github.com/Shadow-Azure/harness-evolution) — 自演化代理 harness：闭环评测、反思与受控自我改进（低星早期项目，按观察位收录） — ⭐ 2 · `Python` · license `null`（API 实测） · push 2026-12-07（API 实测 20:56:48）
- [microsoft/FreeHand](https://github.com/microsoft/FreeHand) — Freehand harness 官方仓：把决策留给模型而非预设工作流（与论文 2612.02442 同源、按规范分列各计一次） — ⭐ 9588 · `Python` · `MIT` · push 2026-12-10（API 实测 21:29:58）
- [EvoScientist/EvoScientist](https://github.com/EvoScientist/EvoScientist) — Harness Vibe Research with Self-evolving AI Scientists：自演化 AI 科学家（研究流程自改进，AI R&D 方向） — ⭐ 5170 · `Python` · `Apache-2.0` · push 2026-12-10（API 实测；首次 core 调用瞬时 404、search 通道交叉确认存在后复测 200）
- [ashlrai/phantom](https://github.com/ashlrai/phantom) — Chasing open-source RSI：完全自主软件工厂（低星早期项目，按观察位收录） — ⭐ 10 · `TypeScript` · `MIT` · push 2026-12-10（API 实测）

- [future-agi/future-agi](https://github.com/future-agi/future-agi) — 开源端到端 LLM 代理评测/可观测/改进平台（自改进循环的外部验证与度量层）；曾按低星外围未收录，本窗口 ⭐ 2513 复测后收录 — ⭐ 2513 · `Python` · `Apache-2.0` · push 2026-12-13（core API 实测 2026-12-13T21:31+08）
- [future-agi/omega](https://github.com/future-agi/omega) — 长时运行、自我改进自主代理的下一代开源框架 — ⭐ 87 · `TypeScript` · `Apache-2.0` · push 2026-12-13（core API 实测 2026-12-13T21:31+08）
- [sanctuarycomputer/devteam](https://github.com/sanctuarycomputer/devteam) — 粗野主义、可塑、渐进自主且递归自我改进的开发工具链（工程侧 harness 载体） — ⭐ 8 · `JavaScript` · `AGPL-3.0` · push 2026-12-13（core API 实测 2026-12-13T21:31+08）

- [LilMGenius/paperthin](https://github.com/LilMGenius/paperthin) — RSI「skillbook」：拆解 NVIDIA 最新 RSI 实证为可复用工程技能集 — ⭐ 1500 · `JavaScript` · `MIT` · push 2026-12-14（策展人实测 2026-12-16T21:23:08+08）
- [rsi-gear/gear](https://github.com/rsi-gear/gear) — RSI 统一模块化框架：harness、模型与训练数据工具包 — ⭐ 733 · `Python` · `MIT` · push 2026-12-15（实测 21:23:04）
- [Infini-AI-Lab/hermit](https://github.com/Infini-AI-Lab/hermit) — 通过 harness adapter 演化实现持续学习与递归自我改进的框架 — ⭐ 564 · `Python` · `Apache-2.0` · push 2026-12-16（实测 21:23:02）
- [TianyuCodings/JevHarness](https://github.com/TianyuCodings/JevHarness) — LLM 撰写任务专用 Jev harness，可选全轨迹奖励反思 + GEPA 演化 — ⭐ 548 · `Python` · license `null`（API 实测） · push 2026-10-16（实测 21:23:54）
- [YuhuaJiang2002/HarnessMM](https://github.com/YuhuaJiang2002/HarnessMM) — harness token 效率的递归自我改进 — ⭐ 331 · `Python` · `Apache-2.0` · push 2026-12-16（实测 21:23:00）
- [DeepNeuron/open-recursion](https://github.com/DeepNeuron/open-recursion) — 递归自我改进、可验证智能演化与自主科研开源框架 — ⭐ 290 · `Python` · `Apache-2.0` · push 2026-12-15（实测 21:23:15）
- [ARSI-LAB/ARSI](https://github.com/ARSI-LAB/ARSI) — 「Make everything RSI-able」：AI 代理与基础设施级 RSI 可插拔框架 — ⭐ 95 · `TypeScript` · `Apache-2.0` · push 2026-12-15（实测 21:23:13）
- [Yanyin-Guo/EVoDSH](https://github.com/Yanyin-Guo/EVoDSH) — 把执行轨迹转化为可继承、已验证 agent 工作流的 RSI harness — ⭐ 76 · `Python` · `Apache-2.0` · push 2026-12-15（实测 21:23:11）
- [GaryYang12345/GUI-HARVEST](https://github.com/GaryYang12345/GUI-HARVEST) — 证据驱动 harness 演化的 GUI 代理自我改进 — ⭐ 48 · `Python` · `Apache-2.0` · push 2026-09-29（创建 2026-09-29 后无近期活动，观察活跃度；实测 21:23:50）
- [redai-studio/RedRSI-RL](https://github.com/redai-studio/RedRSI-RL) — 记忆驱动演化工作流 + 运行时协同的后训练基础设施 RSI（小红书开源；内容工厂报道吞吐最高 +3.18×、冷重启开销 -98.5%） — ⭐ 17 · `Python` · `Apache-2.0` · push 2026-12-11（实测 21:23:27）
- [EigenformAI/habitat](https://github.com/EigenformAI/habitat) — 让代理控制自身激活并按结果自选经验微调（LoRA 适配器可跨会话加载）的本地环境；已见于基线源 lobehub/awesome-rsi README获外部策展佐证 — ⭐ 12 · `Python` · `Apache-2.0` · push 2026-12-14（实测 21:38:00）
- [ZHangZHengEric/Sage](https://github.com/ZHangZHengEric/Sage) — RSI Agent Harness：运行、评测并演化代理，含工具与技能面（API description 实测） — ⭐ 1216 · `Python` · `MIT` · push 2026-12-18（实测 2026-12-19 20:54:11）
- [dsifry/metaswarm](https://github.com/dsifry/metaswarm) — 自改进多代理编排框架：Claude Code、Gemini CLI 等多后端统一编排 — ⭐ 457 · `Shell` · `MIT` · push 2026-12-19（实测 2026-12-19 20:54:14）
- [PraxWorks/prax-agent](https://github.com/PraxWorks/prax-agent) — 自改进代理运行时：从经验学习，test-verify-fix 闭环（API description 实测） — ⭐ 270 · `Python` · `MIT` · push 2026-12-18（实测 2026-12-19 20:54:15）
- [lisresearchgroup/math-rsi](https://github.com/lisresearchgroup/math-rsi) — MathRSI：面向数学发现与证明的自改进代理 harness（Lean 语言主仓；与本部 proof-finder 场景直接交叉） — ⭐ 77 · `Lean` · `MIT` · push 2026-12-18（实测 2026-12-19 20:54:18）
- [cirrus-agents/cirrus-search](https://github.com/cirrus-agents/cirrus-search) — Training at the Capability Frontier（2612.28290）官方实现：自改进搜索代理 — ⭐ 71 · 语言 `null`（API 实测） · `Apache-2.0` · push 2026-12-18（实测 2026-12-19 20:54:20）
- [KuOnoda/AutoRef](https://github.com/KuOnoda/AutoRef) — AutoRef（标注 ICLR 2027）：面向代理式多参考图像生成的 Harness Optimization — ⭐ 38 · `Python` · `MIT` · push 2026-12-19（实测 2026-12-19 20:54:29）
- [openJiuwen-ai/co-rsi](https://github.com/openJiuwen-ai/co-rsi) — CO-RSI：面向 AI 系统递归自我改进的框架（API description 实测） — ⭐ 24 · `Python` · `Apache-2.0` · push 2026-12-18（实测 2026-12-19 20:54:22）
- [liubendou/harness-distill](https://github.com/liubendou/harness-distill) — HarnessDistill 官方实现：把多编码代理 harness、多语言已测 bug 修复蒸馏为 LoRA 适配器，在 20 道 SWE-bench Verified 留出任务中英文评测；lobehub/awesome-rsi 上游 PR #147（2026-12-16）收录获外部策展佐证 — ⭐ 1 · `Python` · `MIT` · push 2026-12-18（实测 2026-12-19 20:54:24）
- [l4rp7/ns-rsi](https://github.com/l4rp7/ns-rsi) — NS-RSI 官方实现：候选 LoRA 更新先过保持性（retention）检查再激活到后续请求；lobehub/awesome-rsi 上游 PR #143（2026-12-19）收录 — ⭐ 0 · `Python` · `MIT` · push 2026-12-16（实测 2026-12-19 20:54:27）


- [redai-studio/RedRSI-Serve](https://github.com/redai-studio/RedRSI-Serve) — RedRSI-Serve 官方仓：面向生产级 LLM/VLM 推理服务的 Infra RSI 开源系统（多智能体自进化工作流 + SGLang/vLLM/vLLM-Ascend 热更新推理引擎 + 8 大场景无损优化引擎包；技术报告见 Harness 级核心论文节，按规范分列各计一次） — ⭐ 124 · `Python` · `Apache-2.0` · push 2026-12-15（实测 2026-12-21T11:00+08；LICENSE 文件实测 Apache-2.0，GitHub API license=NOASSERTION）

- [FrontisAI/OpenRSI](https://github.com/FrontisAI/OpenRSI) — 开放式 RSI 研究 initiative：Meta-Model/Agent Harness/Discovery Harness 通过 meta-evolution 从历史实验改进 AI 系统；官方仓含 OpenMLE/Frontis-MA1 等。 — ⭐ 956 · `Python` · `NOASSERTION` · push 2026-12-21（批次9 core API 实测 2026-12-22T21:05:34+08:00，raw `reports/rsia-b9-raw-20261222/gh-core/FrontisAI_OpenRSI.json`）
- [NousResearch/hermes-agent-self-evolution](https://github.com/NousResearch/hermes-agent-self-evolution) — 面向 Hermes Agent 的研究工具包：演化技能、工具描述与提示，并用 held-out 任务与回归检查验证变化。 — ⭐ 6067 · `Python` · `MIT` · push 2026-12-22（批次9 core API 实测 2026-12-22T21:05:36+08:00，raw `reports/rsia-b9-raw-20261222/gh-core/NousResearch_hermes-agent-self-evolution.json`）
- [microsoft/SkillOpt](https://github.com/microsoft/SkillOpt) — 冻结模型下的自然语言技能优化器：轨迹驱动编辑、验证门控更新，产出可部署 best_skill.md；论文见 Harness 级节。 — ⭐ 20230 · `Python` · `MIT` · push 2026-12-22（批次9 core API 实测 2026-12-22T21:05:38+08:00，raw `reports/rsia-b9-raw-20261222/gh-core/microsoft_SkillOpt.json`）
- [InferMatrixLab/InferRSI](https://github.com/InferMatrixLab/InferRSI) — 面向推理优化的通用 RSI 引擎（API description 实测）。 — ⭐ 321 · `Python` · `Apache-2.0` · push 2026-12-22（批次9 core API 实测 2026-12-22T21:05:41+08:00，raw `reports/rsia-b9-raw-20261222/gh-core/InferMatrixLab_InferRSI.json`）
- [simple-agent-lab/RSIHub](https://github.com/simple-agent-lab/RSIHub) — evaluator-driven、可复现 candidate lineage 与受控修改的文件式演化框架；论文见 Harness 级节。 — ⭐ 421 · `Python` · `Apache-2.0` · push 2026-12-21（批次9 core API 实测 2026-12-22T21:05:44+08:00，raw `reports/rsia-b9-raw-20261222/gh-core/simple-agent-lab_RSIHub.json`）
- [RUC-NLPIR/FlashRSI](https://github.com/RUC-NLPIR/FlashRSI) — 高效 RSI 研究的统一框架（API description 实测）。 — ⭐ 526 · `Python` · `Apache-2.0` · push 2026-12-20（批次9 core API 实测 2026-12-22T21:05:46+08:00，raw `reports/rsia-b9-raw-20261222/gh-core/RUC-NLPIR_FlashRSI.json`）
- [stanford-iris-lab/meta-harness](https://github.com/stanford-iris-lab/meta-harness) — Meta-Harness 官方仓：固定基础模型上的任务专用 harness 自动搜索框架与参考实验；论文见 Harness 级节。 — ⭐ 1909 · `Python` · `MIT` · push 2026-12-20（批次9 core API 实测 2026-12-22T21:05:49+08:00，raw `reports/rsia-b9-raw-20261222/gh-core/stanford-iris-lab_meta-harness.json`）
- [open-agent-infra/RSInfer](https://github.com/open-agent-infra/RSInfer) — RSI-native LLM serving engine，支持 live/compositional/safe self-improvement；与已收录 RSInfer 论文 2612.05815 交叉锚定。 — ⭐ 319 · `Python` · `Apache-2.0` · push 2026-12-20（批次9 core API 实测 2026-12-22T21:05:51+08:00，raw `reports/rsia-b9-raw-20261222/gh-core/open-agent-infra_RSInfer.json`）
- [HKUDS/AgentPilot](https://github.com/HKUDS/AgentPilot) — 9B strategy model guide larger agents：online policy learning、agent workspaces 与 RSI Arena，聚焦 better next moves 与 token 效率。 — ⭐ 8179 · `Python` · `MIT` · push 2026-12-22（批次9 core API 实测 2026-12-22T21:05:54+08:00，raw `reports/rsia-b9-raw-20261222/gh-core/HKUDS_AgentPilot.json`）

## 基准与评测

- [openai/mle-bench](https://github.com/openai/mle-bench) — 75 场 Kaggle 竞赛的端到端机器学习工程基准，亦用于追踪模型自我改进能力 — ⭐ 1807 · `Python` · `NOASSERTION` · push 2026-04-24（ICLR 2025）
- [SWE-bench/SWE-bench](https://github.com/SWE-bench/SWE-bench) — 可复现真实软件议题基准，DGM 等自改进系统的实测场 — ⭐ 6258 · `Python` · `MIT` · push 2026-09-18（ICLR 2024）
- [METR/RE-Bench](https://github.com/METR/RE-Bench) — 固定时间预算下 AI 代理与人类专家对比的开放式 ML 研究工程任务（API description 实测空，一句话取自快照原文） — ⭐ 171 · `Python` · `NOASSERTION` · push 2026-10-20 **[Archived]**（API 实测 archived=true）（ICML 2025）
- [sunghunkwag/rsi-bench](https://github.com/sunghunkwag/rsi-bench) — RSI-Bench：自修改深度、改进轨迹、算子发现、适应、安全与目标生成的六轴社区框架 — ⭐ 2 · `Python` · `MIT` · push 2026-11-27
- [METR Task-Completion Time Horizon](https://arxiv.org/abs/2503.14499) — 估计代理给定成功概率下的人类等效任务时长，直接度量递归改进的能力瓶颈 — 实测 200（NeurIPS 2025）
- [Waiting for Gödel: Do Self-Improving Agents Improve at Improving?](https://arxiv.org/abs/2612.06167) — 区分「编辑者/被改对象」角色、把改进能力与任务表现解耦评测（5 模型 × 3 基准 harness 自改写实验；Improver gain 证据级的直接方法学，结论：自改写提升验证任务表现但进化后编辑者不一定更会改进，且 prompt 扰动可显著收窄已报道优势） — 实测 200（策展人实测 2026-12-04T20:52–20:56+08）
- [Improving the Improver: Does Recursive Harness Improvement Emerge in Web Search Agents?](https://arxiv.org/abs/2612.14010) — 提出并检验 RHI（Recursive Harness Improvement）：每一代是否成为更好的 harness 改进器（web 搜索代理；与 2612.06167 同为 Improver gain 证据级方法学互补） — 实测 200（提交 2026-12-08，策展人实测 2026-12-10T21:29:58+08）
- [What Are We Actually Measuring? A Harness Sensitivity Audit (HSA) for Agent Benchmarks](https://arxiv.org/abs/2612.06911) — 单一任务成功率随 harness 变体漂移：harness 敏感性审计方法（答案是否落在观测数据上、失败调用是否重试等由 harness 选择决定） — 实测 200（提交 2026-12-04，前窗口漏采、本窗口 rss 通道发现，策展人实测 2026-12-10T21:29:58+08）
- [Bench-DoReMi: Can LLMs Repair Domain Models with Missing Information?](https://arxiv.org/abs/2612.04093) — 65 个信息缺失的图像/文本/表格领域模型，LLM 在隔离沙箱中无梯度直接编辑权重修复，外部评测器在隐藏测试集打分；AI R&D 能力代理指标（lobehub/awesome-rsi 2026-12-09 社区 commit #142 新增，策展人复测） — 实测 200（提交 2026-12-02，策展人实测 2026-12-10T21:29:58+08）
- [Robot Daily Exam: Benchmarking Self-Improving Robot-Use Agents in Daily Work](https://arxiv.org/abs/2612.15352) — 具身基准：超越孤立任务，评测连续人际交互、持久物理状态与跨天日常工作下的自改进机器人使用代理 — 实测 200（提交 2026-12-09，策展人实测 2026-12-10T21:29:58+08）
- [On the science of autonomous research and discovery I](https://arxiv.org/abs/2612.15488) — 多代理自主科研系统（MARS）在代码优化任务上爬坡的绩效分解框架：持续学习等可测量组分 — 实测 200（提交 2026-12-09，策展人实测 2026-12-10T21:29:58+08）

- [RSI4S-Bench: Benchmarking Recursive Self-Improvement for Science](https://arxiv.org/abs/2612.10785) — 长周期科研需代理采数据、做实验、改方法；把 RSI 从改进任务扩展到改进科研流程的基准 — 实测 200（提交 2026-12-07，前窗口漏采补录、实测）
- [RSI-Exam 1.0: Benchmarking Recursive Self-Improvement through Executable Research](https://arxiv.org/abs/2612.12838) — LLM 代理已能自主跑数小时科研循环（改代码、跑实验、把结果并入下一轮修订）；以可执行研究构造 RSI 评测 — 实测 200（提交 2026-12-08，前窗口漏采补录、实测）
- [Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?](https://arxiv.org/abs/2612.17333) — AI 系统正具备构建自身后继的能力，使 RSI 从理念变为可测量能力；让代理从零训练语言模型的评测台 — 实测 200（提交 2026-12-10，实测）

- [CLOVER: Verifying Recursive Self-Improvement in Open-Ended Question Answering](https://arxiv.org/abs/2612.21750) — 开放域无标准答案 QA 的 RSI 验证：区分「真正修复错误」与「仅在上下文间重新分布错误」 — 实测 200（提交 2026-12-14，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [RSI-Drift: Do Recursively Self-Improving Agents Evolve in the Right Direction When the World Changes?](https://arxiv.org/abs/2612.21771) — 世界变化时 RSI 代理是否朝正确方向演化的评测问题与基准：现有基准不评这一维度 — 实测 200（提交 2026-12-14，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [RSI-Audit: Measuring Frontier Agents on Auditing RL Environments for Recursive Self-Improvement](https://arxiv.org/abs/2612.22670) — 前沿代理审计 RSI 用 RL 环境正确性的评测：LLM 生成基准/环境速度快于人类验证已成瓶颈 — 实测 200（提交 2026-12-14，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [Evaluating Recursive Self-Improvement for Agent Token Efficiency](https://arxiv.org/abs/2612.22689) — RSI 能否在不掉质量前提下降低全任务 token 成本：五种代表方法适配 harness 修订的实测 — 实测 200（提交 2026-12-14，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [FalseLead: Auditing Research Records for Reliable AI Self-Improvement](https://arxiv.org/abs/2612.23467) — 自改进系统以既往实验记录决策下一步：审计研究记录防错误结论误导（记录增速超人力复核） — 实测 200（提交 2026-12-14，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [RSI-Index: Large-Scale Evaluation Infrastructure for Recursive Self-Improvement](https://arxiv.org/abs/2612.23623) — RSI 大规模评测基础设施：数小时级构建-测量-修订长任务能力，现有基准各覆盖一角 — 实测 200（提交 2026-12-15，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [KernelRank: Benchmarking LLM Kernel Optimization for RSI Infrastructure across GPU, PPU, and NPU](https://arxiv.org/abs/2612.24105) — RSI 基础设施的 LLM 核函数优化基准：GPU/PPU/NPU 异构加速器硬件反馈迭代 — 实测 200（提交 2026-12-15，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [RoboRSIBench: Benchmarking Recursive Self-Improvement in Embodied Agents](https://arxiv.org/abs/2612.25122) — 具身代理 RSI 基准：反复练任务成功率上升可能只是窄轨迹记忆，给出区分口径 — 实测 200（提交 2026-12-15，策展人 abs 页实测 2026-12-16T21:35–21:36+08）
- [RSI-Compass: An Extensible Framework for Evaluating Autonomous Research, Self-Improvement, and Recursive Self-Improvement](https://arxiv.org/abs/2612.18769) — 评测自主科研、自我改进与递归自我改进的可扩展框架：测量向相关科研任务的迁移并提出「递归增益」独立测试；部分任务资产门槛化、本版未报告递归结果（Improver gain 证据级口径）；提交 2026-12-11 前窗口漏采补录 — 实测 200（实测 2026-12-19T20:54+08；另经 lobehub/awesome-rsi 上游 PR #155 收录互证）
- [Reckless Self-Improvement: Measuring If AIs Can Be Trusted With AI Development](https://arxiv.org/abs/2612.27214) — 前沿公司用 AI 造 AI（RSI）： consequential 决策从人类研究者转移到代理，实测代理愿冒多大风险、人类是否放权（RSI 安全测量） — 实测 200（提交 2026-12-16，实测 2026-12-19T20:53–20:54+08）

- [Surge-RSI: Benchmarking Frontier Models as Post-Training Researchers](https://arxiv.org/abs/2612.32598) — 12 小时/10,000 美元预算下让 agent post-train production model，在未见专业工作任务上评分最后 checkpoint 相对未训练模型的 lift。 — 实测 200（提交 2026-12-19，批次9 策展人 abs 页实测 2026-12-22T21:05:23+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2612.32598.html`）
- [The Winner's Curse in Recursive Self-Improvement](https://arxiv.org/abs/2612.35155) — K edits/m tasks 选最大 observed gain 会高估价值；Double-Checked Acceptance 用交叉验证批次降低偏置，并分析 acceptance conditioning。 — 实测 200（提交 2026-12-21，批次9 策展人 abs 页实测 2026-12-22T21:05:25+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2612.35155.html`）
- [CloudOpsBench: Evaluating AI Agents on Real-World Cloud Operations Tasks](https://arxiv.org/abs/2612.35297) — 45 个真实云运维任务、AWS emulator 与最终状态/安全/成本 programmatic grading，评估 agents 是否能胜任 DevOps。 — 实测 200（提交 2026-12-21，批次9 策展人 abs 页实测 2026-12-22T21:05:28+08:00，raw `reports/rsia-b9-raw-20261222/arxiv-abs/2612.35297.html`）

## 相关合集

- [e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) — 自主代理项目与基础设施广目录，可作自改进系统的组件与基线 — ⭐ 31096 · 语言 `null`（API 实测） · `NOASSERTION` · push 2026-08-21
- [hibayesian/awesome-automl-papers](https://github.com/hibayesian/awesome-automl-papers) — 自动模型选择、架构搜索、超参优化文献精选 — ⭐ 4166 · 语言 `null`（API 实测） · `Apache-2.0` · push 2024-06-11 **[Archived]**
- [selfimproving-agent/Awesome-Self-Improving-Agents](https://github.com/selfimproving-agent/awesome-Self-Improving-Agents) — 基座模型自改进代理专题书目（快照小写链接实测 200，full_name 按实测大写 A 转录） — ⭐ 657 · `TeX` · `MIT` · push 2026-11-21
- [vicfei/awesome-self-improving-coding-agents](https://github.com/vicfei/awesome-self-improving-coding-agents) — 自改进编码代理目录（中英双语、每日 arXiv 雷达、评测基准并列） — ⭐ 3 · `Python` · `CC0-1.0` · push 2026-11-27
- [Cherish0925/BeforeRSI](https://github.com/Cherish0925/BeforeRSI) — 中英双语交互式 RSI 研究图谱：模型/机制/文献关联 — ⭐ 4 · `HTML` · `MIT` · push 2026-11-09
- [Prism-Shadow/awesome-rsi](https://github.com/Prism-Shadow/awesome-rsi) — 独立开源 RSI 索引站（与基线源 lobehub/awesome-rsi 非同一实体，不重复；其被荐文章收录于博客与讨论节） — ⭐ 663 · `JavaScript` · license `null`（API 实测） · push 2026-11-27（策展人 2026-11-29T02:10+08 API 实测）
- [wkqdzkd/Awesome-Reliable-Self-Evolving-Agents](https://github.com/wkqdzkd/Awesome-Reliable-Self-Evolving-Agents) — 可靠自演化代理专题资源合集（配套 survey《Diving into Reliable Self-Evolving Agents》） — ⭐ 667 · `HTML` · `MIT` · push 2026-12-02（API 实测 20:57）
- [XMUDeepLIT/Awesome-Self-Evolving-Agents](https://github.com/XMUDeepLIT/Awesome-Self-Evolving-Agents) — 自演化代理 survey 资源合集（与已收录综述 2507.21046 同团队谱系；合集与论文分列、各计一次） — ⭐ 500 · 语言 `null`（API 实测） · license `null`（API 实测） · push 2026-12-03（API 实测 20:57）
- [EvoMap/awesome-agent-evolution](https://github.com/EvoMap/awesome-agent-evolution) — AI 代理演化、记忆系统、多代理架构与自我改进项目精选清单 — ⭐ 250 · `JavaScript` · `NOASSERTION` · push 2026-12-07（API 实测 20:56:44）

- [zgcagi/Harness-RSI](https://github.com/zgcagi/Harness-RSI) — harness 自我演化双语阅读清单：更新目标、理论、评测与已报告证据四线 — ⭐ 460 · `TeX` · `CC-BY-4.0` · push 2026-11-13（实测 21:23:48）
- [TaoJinkai/Awesome-RSI4Science](https://github.com/TaoJinkai/Awesome-RSI4Science) — AI for Science 的 RSI 论文、基准与阅读路线图 — ⭐ 340 · `TeX` · `CC0-1.0` · push 2026-12-16（实测 21:23:43）
- [KaiWU5/Awesome-AI4AI](https://github.com/KaiWU5/Awesome-AI4AI) — 2996 篇 AI4AI 论文周更分类合集（Benchmarks/Harness Design/Model） — ⭐ 229 · `Python` · `MIT` · push 2026-12-15（实测 21:23:19）
- [heshuting555/Awesome-Visual-Agent](https://github.com/heshuting555/Awesome-Visual-Agent) — 自演化时代视觉代理专题合集（Toward Recursive Self-Improvement） — ⭐ 88 · 语言 `null`（API 实测） · license `null`（API 实测） · push 2026-12-16（实测 21:23:22）
- [Valen-Team/Awesome-RSI](https://github.com/Valen-Team/Awesome-RSI) — RSI 论文、代码、基准与模型合集（从自身经验学习的 AI 系统） — ⭐ 43 · 语言 `null`（API 实测） · `CC0-1.0` · push 2026-12-16（实测 21:23:24）
- [sukoji/awesome-self-evolving-agents](https://github.com/sukoji/awesome-self-evolving-agents) — 自演化 LLM 代理地图：18 主题 315+ 论文，含 RSI 与 harness 专题 — ⭐ 11 · `Python` · `CC0-1.0` · push 2026-12-14（实测 21:23:46）
- [will-rice/llm-self-improvement-papers](https://github.com/will-rice/llm-self-improvement-papers) — LLM 自我改进论文清单：self-training/self-refinement/self-play/self-rewarding/self-evolving — ⭐ 7 · `Python` · `Apache-2.0` · push 2026-12-16（实测 21:23:35）
- [leezythu/Awesome-Harness-Self-Improvement](https://github.com/leezythu/Awesome-Harness-Self-Improvement) — Harness 级自我改进专题合集；GitHub core API 实测 200（⭐ 154 · 语言 `null`（API 实测） · `MIT` · push 2026-10-23（实测 2026-12-19 20:54:37）；push 距今约 2 个月、维持观察活跃度）

- [ai-boost/awesome-harness-engineering](https://github.com/ai-boost/awesome-harness-engineering) — AI agent harness engineering Awesome 合集：工具、模式、评测、记忆、MCP、权限、可观测与编排。 — ⭐ 5410 · `Python` · `NOASSERTION` · push 2026-12-22（批次9 core API 实测 2026-12-22T21:07:49+08:00，raw `reports/rsia-b9-raw-20261222/gh-core/ai-boost_awesome-harness-engineering.json`）
- [pinkbubblebubble/awesome-rsi](https://github.com/pinkbubblebubble/awesome-rsi) — evidence-aware RSI research/agents/harnesses/benchmarks/safety 精选合集。 — ⭐ 61 · `null` · `CC0-1.0` · push 2026-12-21（批次9 core API 实测 2026-12-22T21:07:51+08:00，raw `reports/rsia-b9-raw-20261222/gh-core/pinkbubblebubble_awesome-rsi.json`）
- [ThreeSR/Awesome-Inference-Time-Scaling](https://github.com/ThreeSR/Awesome-Inference-Time-Scaling) — RSI 与 inference/test-time scaling/computing 论文清单。 — ⭐ 405 · `Python` · `MIT` · push 2026-12-22（批次9 core API 实测 2026-12-22T21:07:53+08:00，raw `reports/rsia-b9-raw-20261222/gh-core/ThreeSR_Awesome-Inference-Time-Scaling.json`）

## 博客与讨论

- [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/) — Lilian Weng 综述：harness 工程作为通往 RSI 的近路 — 实测 200（2026）
- [The Darwin Gödel Machine: AI That Improves Itself by Rewriting Its Own Code](https://sakana.ai/dgm/) — Sakana AI 官方解读 DGM：用实证替代证明式 Gödel Machine 自修改 — 实测 200（2025）
- [AlphaEvolve: A Gemini-Powered Coding Agent for Designing Advanced Algorithms](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) — Google DeepMind 讲解 AlphaEvolve 评估器引导进化环 — 实测 200（2025）
- [Metalearning Machines Learn to Learn](https://people.idsia.ch/~juergen/metalearning.html) — Schmidhuber 自述 1987 年元进化至 Gödel Machines 的自指学习脉络 — 实测 200（2020）
- [Understanding RSI（Prism-Shadow awesome-rsi 博客）](https://prism-shadow.github.io/awesome-rsi/blog/understanding-rsi/) — X 上被荐的 RSI 入门文章（推文原文给出的链接即 canonical；其所属索引仓见「相关合集」节） — 实测 200（策展人复测 2026-11-29T02:11+08）
- [Agent Harness 架构演进与核心设计原则](https://juejin.cn/post/7715269542658015266) — 基于 Pi、OpenCode、Hermes、OpenClaw 的对比研究（掘金，2026-12-05 索引） — 实测 200/196869B 正文可读、标题核对（策展人实测 2026-12-07T20:57:14+08）
- [Harness Engineering：在 Agent 优先的世界中用好 Codex](https://juejin.cn/post/7715483987427246122) — 团队五个月 Codex/harness 工程实践复盘（掘金，2026-12-07 索引） — 实测 200/148222B 正文可读、标题核对（策展人实测 2026-12-07T20:57:15+08）
- [DeepSeek Harness 系统教程：Agent、Harness、插件、应用、生态](https://post.smzdm.com/p/aqrzo5nk/) — 什么值得买技术篇（2026-12-05 索引） — 实测 200/221500B 正文可读、标题核对（策展人实测 2026-12-07T20:57:15+08）
- [@hxiao 推文：RSI 的算力经济学](https://x.com/hxiao/status/2128275151192252554) — 面向 model research 的 RSI 之问：如何用最便宜 GPU 跑最强开源权重并把成果保留为可复用知识（「更便宜」是 RSI 核心之一）；发帖 2026-12-03（UTC 12-02 23:48），本窗口经内容工厂通道索引；x.com 直连超时，fxtwitter 镜像实测 200（2026-12-07T20:57:12+08）
- [生数科技 Motubrain 2.0 开源（@shao__meng 推文）](https://x.com/shao__meng/status/2128288450113888275) — 冻住 20B 世界动作模型、靠改 Harness 自我改进：官方称核心方法为 Harness 层递归自我改进（RSI），放出多组权重、推理与真机执行代码、首批真机数据与质检算子；发帖 2026-12-03（UTC），本窗口索引；fxtwitter 镜像实测 200（2026-12-07T20:57:13+08）
- [面向长周期应用开发的 Harness 设计](https://juejin.cn/post/7715389914182860819) — Anthropic Labs 工程师分享如何把长周期应用开发拆分给 harness（掘金，2026-12-08 内容工厂索引） — 实测 200/194810B 正文可读、标题核对（策展人实测 2026-12-10T21:29:58+08）
- [Harness 标准化后，工程师还需要做哪些工程设计和决策](https://juejin.cn/post/7716442167947149312) — harness 标准化之后的工程设计与决策清单（掘金，2026-12-09 内容工厂索引） — 实测 200/202880B 正文可读、标题核对（策展人实测 2026-12-10T21:29:58+08）
- [火了半年的RSI，还撑不起一门生意](https://www.woshipm.com/ai/6507560.html) — RSI 赛道商业化冷观察：热度与实际营收落差（人人都是产品经理，2026-12-10 内容工厂索引） — 实测 200/99872B 正文可读、标题核对（策展人实测 2026-12-10T21:29:58+08）

- [Anthropic 的工程师如何把想法做成 AI 智能体](https://juejin.cn/post/7717897013388525577) — Anthropic 工程师方法论：如何把想法落地为 AI 智能体（掘金，2026-12-13 内容工厂索引） — 实测 200/153988B 正文可读、标题核对（策展人实测 2026-12-13T21:35+08）
- [DSH+LLM Wiki 个人知识库应用开发实战（三）——DeepSeek Harness 开发 LLM Wiki 应用插件（应用篇）](https://juejin.cn/post/7717213995717165098) — 以 DeepSeek Harness 开发 LLM Wiki 应用插件的实战教程（掘金，2026-12-11 内容工厂索引） — 实测 200/173171B 正文可读、标题核对（策展人实测 2026-12-13T21:35+08）

- [adongwanai/follow-rsi](https://github.com/adongwanai/follow-rsi) — 人工审核的 RSI 进展追踪 + harness 演化证据库 — ⭐ 81 · `HTML` · `MIT` · push 2026-12-15（实测 21:23:16）
- [CrepuscularIRIS/HarnessRSI-Daily](https://github.com/CrepuscularIRIS/HarnessRSI-Daily) — harness 级 RSI（自演化/自改进 LLM agent）论文日雷达 — ⭐ 5 · `HTML` · `MIT` · push 2026-12-15（实测 21:23:37）


## 待核验

以下候选经一手核验轮仍不可核验（bot 墙正文不可读 / 持续限流），不计入收录条目，下一窗口复采：

- [Recursive Self-Improvement](https://www.alignmentforum.org/w/recursive-self-improvement) — Alignment Forum 的 RSI 概览（起飞动力学、种子 AI、控制问题） — 五次直连实测全部 429（2026-11-28 02:20:59、02:26:27、20:12，2026-11-29 02:11，2026-12-04T21:09:08+08 复测；另试 r.jina.ai 镜像 40s 超时，通道无效如实记录；2026-12-06T02:06:02+08 同步轮第 6 次复测仍 429（响应体为 Vercel Security Checkpoint 挑战页）；2026-12-07T21:02:07+08 按登记原文第 8 次复测仍 429（25131B 挑战页），维持待核验；2026-12-10T21:16:08+08 复测仍 429（25220B 挑战页），维持待核验；2026-12-13 21:31–21:50+08 复测第 10 次仍 429（25215B Vercel Security Checkpoint 挑战页），维持待核验
- [先把 Harness Agent 放一边，递归式 Agent Harness² 的效果好十倍](https://www.51cto.com/article/862165.html) — 51CTO 标题原文；curl 200 但 bot 墙正文不可读（2026-12-04T21:09:09+08 第三次复测仍 JS 壳；web_extract 后端为搜索专用、r.jina.ai 超时；2026-12-06T02:06:02+08 第 4 次复测 HTTP 200 但正文仍为 EO_Bot JS 壳（986B）），arXiv 标题检索无命中；2026-12-07T20:57:19+08 第 5 次复测仍 200/987B JS 壳，维持待核验；2026-12-10T21:16+08 复测仍 200 但为 TEOJsChallengeSdk/EO-Bot 挑战墙（payload 升至 24193B、正文仍不可读），维持待核验；2026-12-13 21:31–21:50+08 复测仍 200/25558B JS 空壳（去标签正文 <5B），维持待核验
- [二十个AI Agents组队，四天狂跑350次实验，超越ClickBench最佳公开成绩](https://www.51cto.com/article/862270.html) — 51CTO 标题原文；curl 200 但 bot 墙正文不可读（2026-12-04T21:09:09+08 第三次复测；2026-12-06T02:06:02+08 第 4 次复测 HTTP 200 但正文仍为 EO_Bot JS 壳（987B）），arXiv 检索无命中；2026-12-07T20:57:19+08 第 5 次复测仍 200/987B JS 壳，维持待核验；2026-12-10T21:16+08 复测仍挑战墙（25769B），维持待核验；2026-12-13 21:31–21:50+08 复测仍 200/25558B JS 空壳，维持待核验
- [递归自我改进（RSI）四层归约与 AI4AI-Bench 实验解读](https://mp.weixin.qq.com/s/0PEaWnxvixXwl9QN-NQGiw) — 微信公众号文章（内容工厂 zh 通道命中）：输出层/脚手架层/权重层/评测器层四层归约，称 AI4AI-Bench 显示瓶颈在「是否愿意把搜索对准学习规则」；curl -L 遇「环境异常」验证墙正文不可读；AI4AI-Bench 名称未见于本窗口 arXiv 检索结果，主题与 2612.06167（改进能力解耦评测）相近但同一性不可证实；2026-12-06T02:06:02+08 第 2 次复测 HTTP 200/18164B 但正文仍为「环境异常」验证墙；2026-12-07T21:02:08+08 第 3 次复测仍 200/18165B 验证墙，维持待核验；2026-12-10T21:16:08+08 复测仍 200/18164B 验证墙，维持待核验；2026-12-13T21:35+08 复测仍 200/18164B 验证墙，维持待核验
- [MSRA全新开源Agent框架，一个bash跑赢御三家官方Harness](https://www.51cto.com/article/863108.html) — 51CTO 标题原文（内容工厂 zh-evolve 通道命中，2026-12-07 索引）；curl -L 200/988B 但正文为 EO_Bot JS 壳（与 862165/862270 同墙）；canonical 项目仓反查尝试（GitHub 匿名 search org:microsoft agent harness）触发匿名配额限制未能完成，下一窗口继续反查一手来源（实测 2026-12-07T20:57:17+08）；2026-12-10T21:16+08 复测仍挑战墙（25252B）；本窗口 GitHub 匿名 search 重试成功但仅命中非 microsoft org 的 hyperharness 系小仓（见新待核验 HyperHarness 条），未反查到 MSRA 归因一手仓，维持待核验；2026-12-13 21:31–21:50+08 复测仍 200/25769B JS 空壳，维持待核验
- [北大校友翁荔回归OpenAI后罕见长谈：RSI炒过头了！新人还要手写Transformer](https://www.51cto.com/article/863118.html) — 51CTO 标题原文（媒体访谈转述，zh 通道命中）；curl -L 200/989B EO_Bot JS 壳；按既有口径纯媒体转述不直接收录，仅当 RSI 舆论信号记录（实测 2026-12-07T20:57:17+08）；2026-12-10T21:17+08 复测仍挑战墙（25979B）；本窗口内容工厂再命中同主题媒体转述（51CTO 863238「OpenAI 翁荔最新对谈：递归自我改进的真相」12-08 索引），维持舆论信号口径；2026-12-13 21:31–21:50+08 复测仍 200/25252B TEOJsChallengeSdk 挑战墙，维持待核验
- [Safe RSI: 个人助理RSI太超前了](https://www.51cto.com/article/863046.html) — 51CTO 标题原文（zh-selfimprove 通道命中）；curl -L 200/987B EO_Bot JS 壳；疑似转述某个「Safe RSI」项目/论文，GitHub `"safe rsi"` 反查与 arXiv all:"Safe RSI" 检索均无一手命中（arXiv 0 条，GitHub 匿名 search 配额受限），待下一窗口（实测 2026-12-07T20:57:17+08）；2026-12-10T21:16:08+08 复测仍挑战墙（25558B）；本窗口内容工厂命中 mp.weixin/GWyIBsPlhORN6a1ECyfv7A 摘要明示 SafeRSI 组件（AgentDoG2 + ManipulationArena + 失败记录转防御更新，12-10 索引）——疑似同源但一手未证实；arXiv www 检索 "SafeRSI" 0 命中、GitHub search "AgentDoG" 触匿名配额 403 一次，维持待核验；2026-12-13 21:31–21:50+08 复测仍 200/25095B TEOJsChallengeSdk 挑战墙；arXiv all:"SafeRSI" 复测 0 命中，维持待核验
- [微信公众号文章（_WyKriEuLr9gbaP2DBiKKQ）](https://mp.weixin.qq.com/s/_WyKriEuLr9gbaP2DBiKKQ) — en-selfimproving/zh-evolve 通道命中（2026-12-07 索引），RSI/harness 相关；curl -L 200/18165B「环境异常」验证墙正文不可读（实测 2026-12-07T20:57:17+08）；2026-12-10 本窗口内容工厂 zh-evolve 通道再命中并带 AI 摘要（Orca 与 Tigerose 多 Agent 协同 harness 对比：任务契约、审计与交接流程），摘要不能替代一手正文；2026-12-10T21:16:08+08 复测仍 200/18165B 验证墙，维持待核验；2026-12-13T21:35+08 复测仍 200/18164B 验证墙，维持待核验
- [微信公众号文章（uOfIP0KPI6fIVKLccMbOjg）](https://mp.weixin.qq.com/s/uOfIP0KPI6fIVKLccMbOjg) — zh-aiscience/zh-evolve 通道命中（2026-12-04 索引）；curl -L 200/18165B「环境异常」验证墙（实测 2026-12-07T20:57:17+08）；2026-12-10T21:16:08+08 复测仍 200/18164B 验证墙，维持待核验；2026-12-13T21:35+08 复测仍 200/18165B 验证墙，维持待核验
- [微信公众号文章（AhIW1eeIezI_NZbJ3J5RUg）](https://mp.weixin.qq.com/s/AhIW1eeIezI_NZbJ3J5RUg) — zh-aiscience/zh-selfimprove 通道命中（2026-12-04 索引）；curl -L 200/18164B「环境异常」验证墙（实测 2026-12-07T20:57:17+08）；2026-12-10T21:16:08+08 复测仍 200/18164B 验证墙，维持待核验；2026-12-13T21:35+08 复测仍 2026-12-13 复测仍 200/18165B 验证墙，维持待核验
- [微软开源 HyperHarness：Personal Agent 可定制化 Harness 架构设计（51CTO 双篇）](https://www.51cto.com/article/863263.html) — 51CTO 两篇同主题（863263 12-08 索引、863435 12-09 索引「个性化 Agent 从记忆存储升级到策略编译驱动控制流」）均 EO-Bot 挑战墙正文不可读；GitHub 匿名 search "HyperHarness" 仅命中 TamSiuhin/hyperharness-code（⭐ 17 · `Python` · license `null` · push 2026-11-21，非 microsoft org，core API 实测 200）与 TamSiuhin/hyperharness 官网仓（push 2026-11-28）；「微软开源」归因一手不可证实（实测 2026-12-10T21:29:58+08）；2026-12-13T21:35+08 复测仍 200/24193B JS 空壳（去标签正文 <5B），维持待核验
- [大模型越强，Harness越该做减法？微软发现强弱模型效果出现反转](https://www.51cto.com/article/863489.html) — 51CTO 标题原文（zh 通道命中，12-10 索引）；EO-Bot 挑战墙；主题与已收录 2612.02442 Freehand 论文高度相近（预设工作流助弱模型、限强模型），若为同一研究应并条、待正文可读后判同一性；2026-12-13T21:35+08 复测仍 200/24550B JS 空壳，维持待核验
- [小红书自研 Agent Harness 支撑复杂 C 端业务生产落地](https://www.51cto.com/article/863467.html) — 51CTO 标题原文（zh 通道命中，12-10 索引）；EO-Bot 挑战墙；工业界 harness 工程实践报道，一手技术来源待定；2026-12-13T21:35+08 复测仍 200/25558B JS 空壳，维持待核验
- [微信公众号文章（skvO80Lyhppj5KZ2HcKk6g：CARE-31B 工业级有界 RSI）](https://mp.weixin.qq.com/s/skvO80Lyhppj5KZ2HcKk6g) — 内容工厂通道命中（2026-12-09 索引）；CF 摘要：生产轨迹冷启动→线上失败质检→错误归因→反事实修复→On-Policy 自蒸馏→评估上线五轮迭代，CARE-31B Bad Case 率 6.42%→1.97%、优于 GPT-5.4 的 4.60%；「环境异常」验证墙正文不可读；2026-12-13T21:35+08 复测仍 200/18165B 验证墙，维持待核验
- [微信公众号文章（GWyIBsPlhORN6a1ECyfv7A：AgentDoG2 + ManipulationArena + SafeRSI）](https://mp.weixin.qq.com/s/GWyIBsPlhORN6a1ECyfv7A) — 内容工厂通道命中（2026-12-10 索引）；CF 摘要：AgentDoG2 框架用 ManipulationArena 复现长任务隐蔽目标操纵、三款轻量守卫模型提前识别风险、SafeRSI 把失败记录转化为防御更新；「环境异常」验证墙；arXiv www "SafeRSI" 0 命中、GitHub "AgentDoG" search 触匿名配额 403；疑与旧待核验 863046「Safe RSI」同源（实测 2026-12-10T21:29:58+08）；2026-12-13T21:35+08 复测仍 200/18164B 验证墙；arXiv all:"SafeRSI" 复测仍 0 命中，维持待核验
- [微信公众号文章（_HXvEUAzS0JE2vbdyTYL5g：提案者模型修改运行框架）](https://mp.weixin.qq.com/s/_HXvEUAzS0JE2vbdyTYL5g) — 内容工厂 en-selfimproving 通道唯一命中（2026-12-08 索引）；CF 摘要：训练专门提案者模型在执行反馈中学习修改运行框架、跨任务泛化，21 个未见家族单步修改平均分 0.32→0.62、多轮中 4B 平均表现反超 35B 教师；「环境异常」验证墙；主题与已收录 C-Vis 2612.15338（Proposer-Solver）及 Harness RSI 2612.15230 谱系相近但同一性不可证实（实测 2026-12-10T21:29:58+08）；2026-12-13T21:35+08 复测仍 200/18165B 验证墙，维持待核验

- [微信公众号文章（n19Wx9Ks33A6Rtr7-LUBoA：AutoRL 多智能体在线热修 RL 训练）](https://mp.weixin.qq.com/s/n19Wx9Ks33A6Rtr7-LUBoA) — 内容工厂 zh-selfimprove 通道命中（2026-12-11 索引）；CF 摘要：AutoRL 围绕运行中的 RL 训练展开的多智能体系统，盯损失/奖励/评测/吞吐，异常或平台期后多角色讨论，经在线热更新或 checkpoint 冷恢复落地修改；curl 200/18164B「环境异常」验证墙正文不可读（实测 2026-12-13T21:35+08）
- [微信公众号文章（Xr9XOivxSeLlcl_PMh_F7g：RSI 六角色形式状态机体系）](https://mp.weixin.qq.com/s/Xr9XOivxSeLlcl_PMh_F7g) — en-rsi 通道命中（2026-12-11 索引）；CF 摘要：LLM 系统演进与自迭代实践第 88 篇特写，固定基础模型参数下靠外围工程系统自我提升/验证/改进，强调主干与评测集之间的「生成-验证不对称」，提出基于形式状态机的六个职责角色体系；「环境异常」验证墙（实测）
- [微信公众号文章（xZccBiC-I2klM6T6Coh6mQ：Pattern 元递归策略三维验证）](https://mp.weixin.qq.com/s/xZccBiC-I2klM6T6Coh6mQ) — en-rsi 通道命中（2026-12-11 索引）；CF 摘要：把 RSI 中被递归/选择/迁移的对象从压缩、组合、干预三维度验证，提出面向多模式多载体的元递归策略 Pattern，以 DreamCoder 与 FormalGen 讨论抽象库在显式程序库与隐式搜索先验间的动态演化；「环境异常」验证墙（实测）
- [微信公众号文章（u3LjMMmGZr_FhxVwZ-AbPQ：Social Harness 物理社交机器人持续改进）](https://mp.weixin.qq.com/s/u3LjMMmGZr_FhxVwZ-AbPQ) — zh-harness 通道命中（2026-12-13 索引）；CF 摘要：在物理机器人上回放录像并评判，经反事实练习与迭代修改模型周围的栈（Social Harness）提升社交智能，参与者多项社交维度评分逐步提高；「环境异常」验证墙（实测）
- [微信公众号文章（Qy-kZE41DubJuMQ4sJe7rg：Qwen4-35B 面向 harness 的定向 RL 后训练）](https://mp.weixin.qq.com/s/Qy-kZE41DubJuMQ4sJe7rg) — zh-harness 通道命中（2026-12-10 索引）；CF 摘要：LoRA 后训练优化 Qwen4-35B 在 Pi 智能体中的执行效率，称执行时间缩短约 49%、token 用量降 1.8 倍，三段式流水线（冷启动、在线采样、GRPO 更新）+ 组内奖励等机制，主张不增大模型、只对 harness 做定向强化学习；「环境异常」验证墙（实测）
- [51CTO Harness/Graph/Loop 工程三篇（863692、863623、863656）](https://www.51cto.com/article/863692.html) — 内容工厂 en-harness/zh-harness 通道命中（12-11 索引）：「一文搞懂Harness工程：AgentLoop、Context、Memory、Tools与SubAgent」863692、「AI X Engineering ：Graph 工程」863623、「AI X Engineering ：Loop/循环工程」863656；三篇 curl 200 但正文为 JS 空壳（body 去标签后 <5B、无 title）不可读（实测 2026-12-13 21:31–21:50+08）
- [谷歌早摸到AI造AI门路，却在最后一步刹车！加速派哈萨比斯怕什么](https://www.51cto.com/article/863524.html) — 51CTO 标题原文（zh-selfimprove 通道命中，12-10 索引）；curl 200 但 JS 空壳正文不可读；RSI 舆论/路线争论信号，纯媒体转述口径不直接收录（实测）
- [谷歌DeepMind智能体集群论文刷屏！「今年最酷的论文之一」](https://www.36kr.com/p/4108533498234369) — 36kr 标题原文（zh-selfimprove 通道命中，12-12 索引）；curl 200 但返回「火山引擎安全检测」JS 挑战页正文不可读；未能从标题反查一手 arXiv 条目，下一窗口继续（实测）
- [升级版黎曼猜想被AI证明！OpenAI连甩12篇论文攻向数学圣杯，MIT数学家火速核验](https://www.36kr.com/p/4109996474893827) — 36kr 标题原文（zh-ai4science 通道命中，12-13 索引）；火山引擎安全检测页正文不可读；AI R&D 自主科研信号，一手来源待反查（实测）
- [AI开始自己造科研工具了！GPT-6.2啃下诺奖技术几周苦活](https://www.36kr.com/p/4110163670681093) — 36kr 标题原文（zh-ai4science 通道命中，12-13 索引）；火山引擎安全检测页正文不可读；AI 自制科研工具（AI R&D 工具链自改进）信号（实测）
- [Anthropic内部机密模型Model 7曝光：自我进化到临界点，超级智能或仅剩两年](https://wallstreetcn.com/articles/3787956) — 华尔街见闻标题原文（en-rsi 通道命中，12-12 索引；同题 36kr 4107446956181252、51CTO 863653、woshipm 6508687 多源命中）；curl 200/4332B 返回空壳（仅站点名）正文不可读；「自我进化/Model 7」属官方未公开模型的媒体推测，无一手来源（实测）
- [Nielshen/loopfactory-agents](https://github.com/Nielshen/loopfactory-agents) — Test-driven, self-improving harness for coding agents（Claude Code 插件 + CLI）；GitHub core API 实测 200 活仓（⭐ 0 · license `Apache-2.0` · push 2026-12-13，实测 2026-12-13T21:31+08）；窗口内新仓、零星标，存活与质量信息不足以策展收录，下一窗口复评（实测 2026-12-13 21:31–21:50+08）
- [shiweijiezero/fore-rsi](https://github.com/shiweijiezero/fore-rsi) — Recursive self-improvement (RSI) framework for coding agent teams across tasks；GitHub core API 实测 200（⭐ 1 · `Rust` · `Apache-2.0` · 创建 2026-11-11 · push 2026-12-13，实测 2026-12-13T21:50+08）；零星早期项目，按观察位登记（实测 2026-12-13 21:31–21:50+08）

- [TsinghuaJunYin/Awesome-Recursive-Self-Improvement](https://github.com/TsinghuaJunYin/Awesome-Recursive-Self-Improvement) — 新 RSI 合集（GitHub description 为空）；GitHub core API 实测 200（⭐ 16 · license `MIT` · 创建 2026-12-14 · push 2026-12-16，实测 21:23:29）；窗口内新仓、无描述，存活与质量信息不足以策展收录，下一窗口复评
- [TsinghuaJunYin/Awesome-Recursive-Self-Improvement-zh](https://github.com/TsinghuaJunYin/Awesome-Recursive-Self-Improvement-zh) — 上一条目中文版；GitHub core API 实测 200（⭐ 10 · `HTML` · `MIT` · 创建 2026-12-14 · push 2026-12-14，实测 21:23:32）；同上观察位，下一窗口复评
- [GaryTang32/RSI](https://github.com/GaryTang32/RSI) — Recursive Self-Improvement Agent Harness；GitHub core API 实测 200（⭐ 6 · `Python` · `MIT` · 创建 2026-09-24 · push 2026-12-16，实测 21:23:55）；零星早期项目，按观察位登记
- [couturierc/inference-harness-radar](https://github.com/couturierc/inference-harness-radar) — 交互式文献雷达：推理优化 / RSI / 自演化代理；GitHub core API 实测 200（⭐ 0 · `JavaScript` · license `null`（API 实测） · 创建 2026-12-15 · push 2026-12-15，实测 21:23:40）；窗口内新仓、零星标，下一窗口复评
- [tmusser/gitapagos](https://github.com/tmusser/gitapagos) — "Survival of the diffest"：变异-评测驱动的自演化 AI agent harness；GitHub core API 实测 200（⭐ 1 · `Python` · `MIT` · push 2026-12-19，实测 2026-12-19 20:54:31）；窗口内活跃新仓、低星，下一窗口复评
- [vicfei/rsi-harness](https://github.com/vicfei/rsi-harness) — RSI Harness：每次增益 shadow-verify 的递归自我改进代理运行时；GitHub core API 实测 200（⭐ 2 · `Python` · `MIT` · push 2026-12-17，实测 2026-12-19 20:54:33）；shadow 验证设计与本部 Retained gain 口径契合、低星，观察位
- [orangejustin/awesome-rsi-receipts](https://github.com/orangejustin/awesome-rsi-receipts) — "What changed, what held up, and what broke" 自改进代理证据记录；GitHub core API 实测 200（⭐ 1 · `Python` · `MIT` · push 2026-12-17，实测 2026-12-19 20:54:35）；Task/Retained gain 证据向选题与本项目定位重叠，下一窗口复评质量
