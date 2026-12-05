# Awesome RSI[![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome)

> RSI 递归自我改进自有资源合集（v3，2026-12-06 批次 3 同步版：共 **91 条已核验收录 + 4 条待核验候选**）。基线参考上游 [lobehub/awesome-rsi](https://github.com/lobehub/awesome-rsi)（只读快照捕获于 2026-11-28T02:00:54+08:00），逐条核验元数据与审计记录见 [`data/catalog-audit.json`](data/catalog-audit.json)。
> 零虚构声明：收录条目全部取自输入快照，未从记忆新增条目；全部链接本轮实测核验（GitHub 条目经 api.github.com REST 端点字段实测，直链经 curl -w 状态码实测，字段逐字节转录自工具输出，见 `data/catalog-audit.json`）；[Archived] = 最近 push 早于 2024-11-28（超过 2 年）或 API archived=true。
> 合集类型收录涵盖三类：开源项目 / 论文 / 技术方案；同一项目的论文与官方代码仓分列收录、各计一次（如 DGM、SEAL、ACE、ADAS、STaR）。
> 本清单条目元数据采用 CC0-1.0 发布，各收录仓库与论文遵循其自身开源许可。

## Contents

- [综述与理论奠基](#综述与理论奠基)
- [模型级核心方法](#模型级核心方法)
- [Harness级核心论文](#harness级核心论文)
- [开源项目（框架与工具）](#开源项目框架与工具)
- [基准与评测](#基准与评测)
- [相关合集](#相关合集)
- [博客与讨论](#博客与讨论)
- [待核验](#待核验)
- [核验说明与必交项](#核验说明与必交项)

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

## 基准与评测

- [openai/mle-bench](https://github.com/openai/mle-bench) — 75 场 Kaggle 竞赛的端到端机器学习工程基准，亦用于追踪模型自我改进能力 — ⭐ 1807 · `Python` · `NOASSERTION` · push 2026-04-24（ICLR 2025）
- [SWE-bench/SWE-bench](https://github.com/SWE-bench/SWE-bench) — 可复现真实软件议题基准，DGM 等自改进系统的实测场 — ⭐ 6258 · `Python` · `MIT` · push 2026-09-18（ICLR 2024）
- [METR/RE-Bench](https://github.com/METR/RE-Bench) — 固定时间预算下 AI 代理与人类专家对比的开放式 ML 研究工程任务（API description 实测空，一句话取自快照原文） — ⭐ 171 · `Python` · `NOASSERTION` · push 2026-10-20 **[Archived]**（API 实测 archived=true）（ICML 2025）
- [sunghunkwag/rsi-bench](https://github.com/sunghunkwag/rsi-bench) — RSI-Bench：自修改深度、改进轨迹、算子发现、适应、安全与目标生成的六轴社区框架 — ⭐ 2 · `Python` · `MIT` · push 2026-11-27
- [METR Task-Completion Time Horizon](https://arxiv.org/abs/2503.14499) — 估计代理给定成功概率下的人类等效任务时长，直接度量递归改进的能力瓶颈 — 实测 200（NeurIPS 2025）
- [Waiting for Gödel: Do Self-Improving Agents Improve at Improving?](https://arxiv.org/abs/2612.06167) — 区分「编辑者/被改对象」角色、把改进能力与任务表现解耦评测（5 模型 × 3 基准 harness 自改写实验；Improver gain 证据级的直接方法学，结论：自改写提升验证任务表现但进化后编辑者不一定更会改进，且 prompt 扰动可显著收窄已报道优势） — 实测 200（批次3 策展人实测 2026-12-04T20:52–20:56+08）

## 相关合集

- [e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) — 自主代理项目与基础设施广目录，可作自改进系统的组件与基线 — ⭐ 31096 · 语言 `null`（API 实测） · `NOASSERTION` · push 2026-08-21
- [hibayesian/awesome-automl-papers](https://github.com/hibayesian/awesome-automl-papers) — 自动模型选择、架构搜索、超参优化文献精选 — ⭐ 4166 · 语言 `null`（API 实测） · `Apache-2.0` · push 2024-06-11 **[Archived]**
- [selfimproving-agent/Awesome-Self-Improving-Agents](https://github.com/selfimproving-agent/awesome-Self-Improving-Agents) — 基座模型自改进代理专题书目（快照小写链接实测 200，full_name 按实测大写 A 转录） — ⭐ 657 · `TeX` · `MIT` · push 2026-11-21
- [vicfei/awesome-self-improving-coding-agents](https://github.com/vicfei/awesome-self-improving-coding-agents) — 自改进编码代理目录（中英双语、每日 arXiv 雷达、评测基准并列） — ⭐ 3 · `Python` · `CC0-1.0` · push 2026-11-27
- [Cherish0925/BeforeRSI](https://github.com/Cherish0925/BeforeRSI) — 中英双语交互式 RSI 研究图谱：模型/机制/文献关联 — ⭐ 4 · `HTML` · `MIT` · push 2026-11-09
- [Prism-Shadow/awesome-rsi](https://github.com/Prism-Shadow/awesome-rsi) — 独立开源 RSI 索引站（与基线源 lobehub/awesome-rsi 非同一实体，不重复；其被荐文章收录于博客与讨论节） — ⭐ 663 · `JavaScript` · license `null`（API 实测） · push 2026-11-27（策展人 2026-11-29T02:10+08 API 实测）
- [wkqdzkd/Awesome-Reliable-Self-Evolving-Agents](https://github.com/wkqdzkd/Awesome-Reliable-Self-Evolving-Agents) — 可靠自演化代理专题资源合集（配套 survey《Diving into Reliable Self-Evolving Agents》） — ⭐ 667 · `HTML` · `MIT` · push 2026-12-02（批次3 API 实测 20:57）
- [XMUDeepLIT/Awesome-Self-Evolving-Agents](https://github.com/XMUDeepLIT/Awesome-Self-Evolving-Agents) — 自演化代理 survey 资源合集（与已收录综述 2507.21046 同团队谱系；合集与论文分列、各计一次） — ⭐ 500 · 语言 `null`（API 实测） · license `null`（API 实测） · push 2026-12-03（批次3 API 实测 20:57）

## 博客与讨论

- [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/) — Lilian Weng 综述：harness 工程作为通往 RSI 的近路 — 实测 200（2026）
- [The Darwin Gödel Machine: AI That Improves Itself by Rewriting Its Own Code](https://sakana.ai/dgm/) — Sakana AI 官方解读 DGM：用实证替代证明式 Gödel Machine 自修改 — 实测 200（2025）
- [AlphaEvolve: A Gemini-Powered Coding Agent for Designing Advanced Algorithms](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) — Google DeepMind 讲解 AlphaEvolve 评估器引导进化环 — 实测 200（2025）
- [Metalearning Machines Learn to Learn](https://people.idsia.ch/~juergen/metalearning.html) — Schmidhuber 自述 1987 年元进化至 Gödel Machines 的自指学习脉络 — 实测 200（2020）
- [Understanding RSI（Prism-Shadow awesome-rsi 博客）](https://prism-shadow.github.io/awesome-rsi/blog/understanding-rsi/) — X 上被荐的 RSI 入门文章（推文原文给出的链接即 canonical；其所属索引仓见「相关合集」节） — 实测 200（批次2 策展人复测 2026-11-29T02:11+08）

## 待核验

以下候选经一手核验轮仍不可核验（bot 墙正文不可读 / 持续限流），不计入收录条目，下一窗口复采：

- [Recursive Self-Improvement](https://www.alignmentforum.org/w/recursive-self-improvement) — Alignment Forum 的 RSI 概览（起飞动力学、种子 AI、控制问题） — 五次直连实测全部 429（2026-11-28 02:20:59、02:26:27、20:12，2026-11-29 02:11，2026-12-04T21:09:08+08 批次3 复测；批次3 另试 r.jina.ai 镜像 40s 超时，通道无效如实记录；2026-12-06T02:06:02+08 同步轮第 6 次复测仍 429（响应体为 Vercel Security Checkpoint 挑战页），维持待核验
- [先把 Harness Agent 放一边，递归式 Agent Harness² 的效果好十倍](https://www.51cto.com/article/862165.html) — 51CTO 标题原文；curl 200 但 bot 墙正文不可读（批次3 2026-12-04T21:09:09+08 第三次复测仍 JS 壳；web_extract 后端为搜索专用、r.jina.ai 超时；2026-12-06T02:06:02+08 第 4 次复测 HTTP 200 但正文仍为 EO_Bot JS 壳（986B）），arXiv 标题检索无命中，待下一窗口
- [二十个AI Agents组队，四天狂跑350次实验，超越ClickBench最佳公开成绩](https://www.51cto.com/article/862270.html) — 51CTO 标题原文；curl 200 但 bot 墙正文不可读（批次3 2026-12-04T21:09:09+08 第三次复测；2026-12-06T02:06:02+08 第 4 次复测 HTTP 200 但正文仍为 EO_Bot JS 壳（987B）），arXiv 检索无命中，待下一窗口
- [递归自我改进（RSI）四层归约与 AI4AI-Bench 实验解读](https://mp.weixin.qq.com/s/0PEaWnxvixXwl9QN-NQGiw) — 微信公众号文章（批次3 内容工厂 zh 通道命中）：输出层/脚手架层/权重层/评测器层四层归约，称 AI4AI-Bench 显示瓶颈在「是否愿意把搜索对准学习规则」；curl -L 遇「环境异常」验证墙正文不可读；AI4AI-Bench 名称未见于本窗口 arXiv 检索结果，主题与 2612.06167（改进能力解耦评测）相近但同一性不可证实；2026-12-06T02:06:02+08 第 2 次复测 HTTP 200/18164B 但正文仍为「环境异常」验证墙，待下一窗口

## 核验说明

- 实测通道：GitHub 条目走 api.github.com REST 端点（批次1预算 25/25 用尽，GitHub.com 网页直连本机通道超时不计为条目失败）；arXiv 21 条 + 独立域名 6 条直链 curl -w 实测；抽查复测 3 条（cs/0309048、lilianweng、sakana.ai）与批量一致。GitHub 条目字段（stars/语言/许可/push）逐字节 jq 提取自原始落盘响应（详情见 `data/catalog-audit.json`）；直链条目仅含状态码实测。
- 批次2 策展人复测通道（2026-11-29T02:10–02:11+08）：GitHub core API 8/8 全部 200（其中 sentrux/Formal-Verification-RSI/NeoHorse/Dream-RSI 四项与独立核验通道逐字节一致；SenseNova 1153→1162★、Loopers 494→523★ 为活跃仓自然增长，与 push 活动一致）；arXiv 直链 4 条 + prism-shadow 博客直链 1 条全部 200；alignmentforum 第 4 次复测仍 429（如实记录，维持待核验）。
- 分类骨架与中文一句话定位属编辑层（按「开源项目/论文/技术方案」三类型裁剪自上游快照结构，共 7 类 + 待核验，符合 5–8 顶层类规范）；条目均源自输入快照，零记忆新增。
- papers 与官方代码仓分列各计一次（DGM、SEAL、ACE、ADAS、STaR 成对）；无跨类重复收录行。
- [Archived] 判定：push 早于 2024-11-28 → funsearch、Voyager、awesome-automl-papers（历史奠基性条目按规范保留并标注）；METR/RE-Bench 按 API archived=true 标注。
- 本批无记忆偏差项（候选池即快照，无 hint 修正）；唯一未核验条目见「待核验」节，未静默删除。（批次1 存档记录；合并后本文件计数见下。）
- **每文件条目计数（批次2 合并后终值）**：本 MD 条目行 67（收录 64 + 待核验 3）。分类计数：综述与理论奠基 9 · 模型级核心方法 6 · Harness级核心论文 10 · 开源项目（框架与工具）23 · 基准与评测 5 · 相关合集 6 · 博客与讨论 5 · 待核验 3。批次2 净增收录 13 行 = 12 个 canonical 实体 + JevRSI 论文/官方仓按规范分列各计一次；同源合并 3 条推文、rejected 11 条（纯媒体转述已剔除）；13 条批次1窗口候选全部经一手核验处理完毕。
- **批次3 同步核验通道**：窗口调研 2026-12-04T20:45（内容工厂 + Web/学术双源）；全量条目核验 2026-12-05T06:12–06:13（GitHub core API 匿名 15/15 全部 200，含相关合集 2 条；arXiv 直链 12/12 全部 200；证据 `reports/rsia-b3-spotcheck-20261205.json` 与 `reports/rsia-b3-spotcheck-arxiv-20261205.json`）；独立第三通道复验 2026-12-05T18:00（OpenViking/GenericAgent/EvoMap 三仓 + arXiv 2612.06167 全部命中）。待核验 4 条于 2026-12-06T02:06:02+08 全量复测：alignmentforum 第 6 次 429（Vercel Security Checkpoint）、51CTO 两篇 200 但正文为 EO_Bot JS 壳（986B/987B）、微信文章 200/18164B 但正文为「环境异常」验证墙，全部维持待核验、未计入收录。
- **当前汇总计数（2026-12-06 批次3 同步后；机械口径：`sed -n '/^## 综述与理论奠基/,/^## 核验说明/p' README.md | grep -E '^- \[' | grep -vc '](#'`）**：共 95 条目行（91 条已核验收录 + 4 条待核验）；分类分布：综述与理论奠基 11 · 模型级核心方法 9 · Harness级核心论文 16 · 开源项目（框架与工具） 36 · 基准与评测 6 · 相关合集 8 · 博客与讨论 5 · 待核验 4。
