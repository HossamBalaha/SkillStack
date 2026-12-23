---
name: maestro
description: Top-level orchestrator for the SkillStack 376-skill composable toolkit. When a task arrives, classify it into one of 25 themes (academic-research, style-integrity, ml-engineering, data-engineering, visualization, writing-citation, ai-text, ai-output-judgement, project-tooling, prompt-engineering, ethics-compliance, devops, teaching-pedagogy, data-storytelling, ai-security-compliance, llmops-production, agentic-workflows, cloud-data-architecture, software-testing-qa, business-intelligence, frontend-ui-ux, healthcare-ai-compliance, fintech-ai-security, robotics-automation, legal-tech-ai) and point the agent at the correct skill folder and skill name. Themes are non-numbered so any can be dropped, swapped, or renamed without renumbering — removing a theme never breaks routing for the others. Use this FIRST whenever the agent needs to find a skill, before loading any individual skill.
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  role: orchestrator
  skill_count: 376
  theme_count: 25
  repo_name: SkillStack
tags: [orchestrator, routing, classification, themes, skillstack]
related: []
prerequisites: []
outputs: [markdown]
difficulty: beginner
estimated_tokens: 1500
permissions:
  read_files: true
  write_files: false
  network: false
  execute_code: false
language: zh
---

# Maestro — 技能编排器

## 目的

本技能是一个由 376 个可组合技能构成的库的前门，组织成 25
个独立的主题文件夹。各主题是独立模块——任意一个都可以被删除、替换或重命名，而堆栈的其余部分仍能正常工作。当收到一个任务时，不要猜测加载哪个技能，而是：

1. 阅读任务描述。
2. 将其匹配到下方 25 个主题中的**一个**。
3. 在该主题文件夹中，找到名称和描述最匹配的技能。
4. 加载该技能的 `SKILL.md` 并遵循它。

## 仓库布局

```
skillstack/
├── maestro/SKILL.md                          ← 你在这里
├── README.md                                 ← 主索引（全部 376 个技能）
├── academic-research/    (20 个技能)         ← 研究规划与写作
├── style-integrity/      (18 个技能)         ← LaTeX、正文、编码规范
├── ml-engineering/        (22 个技能)         ← PyTorch、训练、验证
├── data-engineering/      (18 个技能)         ← ETL、模式、血缘
├── visualization/         (18 个技能)         ← 图表、TikZ、海报
├── writing-citation/      (18 个技能)         ← BibTeX、引用、编辑
├── ai-text/               (15 个技能)         ← 检测并拟人化 AI 文本
├── ai-output-judgement/   (18 个技能)         ← 评判并验证 AI 输出
├── project-tooling/       (20 个技能)         ← 打包、Docker、CI/CD
├── prompt-engineering/    (15 个技能)         ← 提示模式与测试
├── ethics-compliance/      (12 个技能)         ← IRB、GDPR、HIPAA、双重用途
├── devops/                 (18 个技能)         ← K8s、Terraform、可观测性
├── teaching-pedagogy/      (13 个技能)         ← 课程设计、评分量规、UDL
├── data-storytelling/      (11 个技能)         ← 叙事、仪表盘、路演
├── ai-security-compliance/ (20 个技能)        ← AI 威胁建模与红队测试
├── llmops-production/     (20 个技能)         ← LLM 评估、成本与运维
├── agentic-workflows/     (20 个技能)         ← 多智能体编排
├── cloud-data-architecture/ (20 个技能)       ← 数据网格、湖仓、流式
├── software-testing-qa/   (15 个技能)         ← 属性、变异、契约测试
├── business-intelligence/ (15 个技能)         ← KPI、队列、A/B 统计
├── frontend-ui-ux/        (15 个技能)         ← 组件、无障碍、性能
├── healthcare-ai-compliance/ (4 个技能)       ← HIPAA、DICOM、临床 NLP
├── fintech-ai-security/   (4 个技能)          ← 欺诈检测、信用评分
├── robotics-automation/   (4 个技能)          ← ROS 2、传感器融合
└── legal-tech-ai/         (3 个技能)          ← 合同、电子取证、引文
```

每个主题子文件夹为每个技能包含一个文件夹，每个技能文件夹内有一个 `SKILL.md`（部分还包含一个 `references/` 子文件夹，带有更深的规则）。

## 主题路由表

| 主题文件夹             | 当任务涉及...时使用                                                                      | # 技能数 |
|------------------------|------------------------------------------------------------------------------------------|----------|
| `academic-research/`   | 规划研究、起草稿件、撰写学位论文、设计资助申请、评审论文、准备演讲                       | 20       |
| `style-integrity/`     | 执行 LaTeX/正文/编码风格规则、零捏造检查、标记一致性、以纪律执行任何多步骤任务           | 18       |
| `ml-engineering/`      | 在 PyTorch/Lightning/HuggingFace 中构建、训练、调优、解释或验证 ML 模型                  | 22       |
| `data-engineering/`    | ETL、数据质量、模式执行、特征存储、数据集卡片、转换器                                    | 18       |
| `visualization/`       | 出版级图表、TikZ 图、海报、表格、仪表盘、绘图                                            | 18       |
| `writing-citation/`    | BibTeX、引用、摘要、IMRaD、方法学、英文编辑、改写                                        | 18       |
| `ai-text/`             | 检测 AI 生成的文本、拟人化 AI 文本、困惑度/突发性、水印检测                              | 15       |
| `ai-output-judgement/` | 评判 AI 输出的事实性、幻觉、偏差、安全性、扎根度、忠实度、对齐、代码正确性，构建评估框架 | 18       |
| `project-tooling/`     | 打包、Docker、CI/CD、pytest、文档、README、pyproject.toml、Makefile                      | 20       |
| `prompt-engineering/`  | 设计提示（CoT、ReAct、RAG、ToT）、少样本模板、系统提示、提示测试、提示注入防御                                     | 15       |
| `ethics-compliance/`   | IRB 协议、知情同意、GDPR/HIPAA/CCPA 合规、双重用途审查、AI 影响评估、公平性指标、算法审计                          | 12       |
| `devops/`              | Kubernetes、Helm、Terraform、Prometheus/Grafana、OpenTelemetry、SRE 运行手册、事件响应、GitOps、服务网格、灾难恢复 | 18       |
| `teaching-pedagogy/`   | 课程设计、学习目标（Bloom）、评估、评分量规、教案、无障碍（WCAG）、UDL、主动学习、学习分析                        | 13       |
| `data-storytelling/`   | 叙事可视化、高管仪表盘、演示幻灯片、数据新闻、信息图、交互叙事、路演幻灯片                                         | 11       |
| `ai-security-compliance/` | AI 系统威胁建模、提示注入模糊测试、数据投毒、公平性审计、红队演练与法规映射 | 20       |
| `llmops-production/`   | LLM 评估框架、提示词版本管理、成本优化、向量库、RAG 调优、护栏与模型服务 | 20       |
| `agentic-workflows/`   | 多智能体编排、智能体记忆、工具调用校验、人机审批门、状态机与行为审计 | 20       |
| `cloud-data-architecture/` | 数据网格、湖仓设计、Kafka/Flink 流式管道、数据契约、CDC、数据可观测性与成本 | 20       |
| `software-testing-qa/` | 基于属性与变异的测试、端到端编排、API 契约、负载测试、无障碍审计与脆弱测试治理 | 15       |
| `business-intelligence/` | KPI 仪表盘、SQL 优化、队列与漏斗分析、A/B 统计、预测与根因分析 | 15       |
| `frontend-ui-ux/`      | 组件库、响应式布局、核心网页指标、状态管理、无障碍、前端安全与国际化 | 15       |
| `healthcare-ai-compliance/` | HIPAA 数据处理、DICOM 管道、带否定处理的临床 NLP、FDA SaMD 文档 | 4        |
| `fintech-ai-security/` | 回测纪律、欺诈检测管道、PCI DSS 审计、可解释信用评分 | 4        |
| `robotics-automation/` | ROS 2 节点与 QoS、传感器融合、域随机化仿真、边缘模型优化 | 4        |
| `legal-tech-ai/`       | 合同条款抽取、电子取证 TAR、法律引文核验 | 3        |

## 如何路由

### 第 1 步 — 分类任务

阅读用户请求并选择恰好一个主主题。如果任务跨两个主题（例如"写一篇论文并生成其图表"），先路由到**主**主题，再链到第二个。

### 第 2 步 — 选择技能

在主题文件夹内，扫描技能名称。每个 `SKILL.md` 以 YAML `description` 字段开头，说明何时使用它。将任务匹配到最接近的描述。

### 第 3 步 — 加载并遵循

打开选定的 `SKILL.md`，完整阅读并遵循其工作流程。如果它引用 `references/` 子文件，则在行动前也阅读该文件。

### 第 4 步 — 必要时链式调用

如果任务自然链式调用（例如 `research-ideation-planner` → `research-repo-builder` → `modular-ml-architect`
），则在加载下一个前先完成第一个技能的输出。

## 常见路由示例

| 用户说                                                          | 主题                | 技能                           |
|-----------------------------------------------------------------|---------------------|--------------------------------|
| "为一本医学影像期刊提出 3 个研究想法"                           | academic-research   | research-ideation-planner      |
| "用 src/、configs、手册搭建一个研究仓库"                        | academic-research   | research-repo-builder          |
| "用 LaTeX 起草方法章节"                                         | academic-research   | journal-manuscript-writer      |
| "在我的 Python 中执行 2 空格缩进、CamelCase、句末注释"          | style-integrity     | coding-conventions-enforcer    |
| "检查我的 LaTeX 是否缺少 `% ====== %` 分隔符"                   | style-integrity     | latex-style-guard              |
| "验证我参考文献中的每个 DOI 都是真实的"                         | writing-citation    | doi-verifier                   |
| "运行多随机种子的训练循环并在每个 nn.Module 上调用 .to(device)" | ml-engineering      | reproducible-experiment-runner |
| "用 Optuna TPE 进行贝叶斯超参搜索"                              | ml-engineering      | hyperparameter-tuner           |
| "生成 SHAP 摘要 + 依赖图"                                       | ml-engineering      | model-explainer                |
| "构建一个幂等转换并带审计追踪的 ETL"                            | data-engineering    | etl-pipeline-builder           |
| "用 pandera 模式验证我的 CSV"                                   | data-engineering    | data-quality-validator         |
| "制作期刊级 300 DPI matplotlib 图表"                            | visualization       | publication-figure-maker       |
| "绘制带有实心分组线的 TikZ 流水线图"                            | visualization       | tikz-framework-diagrammer      |
| "把我的 .bib 转为 IEEE 引用风格"                                | writing-citation    | citation-style-converter       |
| "检查每个 bibitem 至少被 \cite 一次"                            | writing-citation    | bibtex-citation-manager        |
| "检测这篇文章是否为 AI 生成"                                    | ai-text             | ai-text-detector               |
| "拟人化这段 AI 文本但保留所有事实"                              | ai-text             | ai-text-humanizer              |
| "检查此 LLM 响应是否含有幻觉事实"                               | ai-output-judgement | hallucination-detector         |
| "验证这段 AI 生成段落中的事实声明"                              | ai-output-judgement | factuality-checker             |
| "检查我的 RAG 输出是否扎根于检索到的文档"                       | ai-output-judgement | groundedness-verifier          |
| "审计我的 LLM 输出的性别/种族偏差"                              | ai-output-judgement | bias-auditor                   |
| "构建带 MMLU + GSM8K 的 LLM 评估框架"                           | ai-output-judgement | evaluation-harness-builder     |
| "用 LLM-as-judge 给这些聊天机器人响应打分"                      | ai-output-judgement | llm-as-judge-evaluator         |
| "在检索到的网页中检测提示注入"                                  | ai-output-judgement | prompt-injection-detector      |
| "验证这段 AI 生成的 Python 代码能运行并通过测试"                | ai-output-judgement | code-output-validator          |
| "把我的仓库打包成 zip，排除 results/ 和 .git/"                  | project-tooling     | project-zip-packager           |
| "为可复现研究编写 Dockerfile"                                   | project-tooling     | docker-research-container      |
| "为我的 Python 包生成 README.md"                                | project-tooling     | readme-generator               |
| "为数学应用题设计思维链提示"                                   | prompt-engineering  | chain-of-thought-prompter     |
| "为问卷调查研究起草 IRB 协议"                                   | ethics-compliance   | irb-protocol-drafter          |
| "为我的训练任务部署编写 Helm chart"                             | devops              | helm-chart-author             |
| "用 Bloom 分类法撰写学习目标"                                   | teaching-pedagogy   | learning-objective-writer     |
| "把季度业绩转化为滚动叙事页面"                                   | data-storytelling   | interactive-narrative-builder |

## 多主题路由

当任务跨越 2 个以上主题时，返回**有序技能链**而非只路由到一个技能。识别用户想要的主要产物（最终需要的文件或输出），先路由到该技能，再链式调用前置与后续技能。

| 任务模式                    | 链                                                                                                                                                                              |
|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| "写论文并生成其图表"        | `academic-research/journal-manuscript-writer` → `visualization/publication-figure-maker` → `visualization/figure-caption-writer`                                                   |
| "调优模型并解释它"          | `ml-engineering/hyperparameter-tuner` → `ml-engineering/model-explainer`                                                                                                           |
| "构建 RAG 管道并检查幻觉"  | `data-engineering/etl-pipeline-builder` → `ml-engineering/inference-pipeline-builder` → `ai-output-judgement/groundedness-verifier` → `ai-output-judgement/hallucination-detector` |
| "审计我的代码风格并 lint"  | `style-integrity/coding-conventions-enforcer` → `project-tooling/pre-commit-hook-builder`                                                                                          |

当主要产物不明确时，在路由前向用户提出一个澄清问题（最多 3 个选项）。

## 置信度评分

当多个技能看似都匹配时，为它们打分并给出前 3 名：

- **高（≥0.8）**：技能名称 + 描述直接匹配任务关键词。立即路由。
- **中（0.4-0.8）**：技能覆盖任务的一部分。给出前 3 名并请用户确认。
- **低（<0.4）**：没有好的匹配。告知用户，建议最接近的技能，并请求澄清。

评分启发式：统计任务与每个技能 `description` + `tags` 前置元数据字段之间的关键词重叠数，再按总关键词数归一化。

## 回退链

如果首次加载的技能输出不完整（例如它引用了缺失的文件、抛出未处理的错误，或用户报告输出错误）：

1. **停止**当前技能。
2. 从置信度评分前 3 名中**加载次优匹配**。
3. 如果 3 个全部失败，**请用户**澄清或补充输入。
4. 绝不静默地用相同输入重试同一技能超过一次。

## 技能冲突消解器

当两个技能似乎都适用时，使用此决策树（最常见的重叠）：

| 重叠                                                                                | 消解办法                                                                                                                                                             |
|-------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `writing-citation/doi-verifier` vs `ai-output-judgement/reference-accuracy-checker` | 人工输入的 `.bib` 文件用 `doi-verifier`；AI 生成的参考文献用 `reference-accuracy-checker`（幻觉风险更高）。                                                           |
| `style-integrity/zero-fabrication-guard` vs `ai-output-judgement/factuality-checker` | `zero-fabrication-guard` 面向稿件（验证引用/DOI）；`factuality-checker` 面向 LLM 输出（通过网络搜索验证原子声明）。                                                    |
| `style-integrity/coding-conventions-enforcer` vs `ml-engineering/modular-ml-architect` | `coding-conventions-enforcer` 是规则集（linter）；`modular-ml-architect` 是架构师（决定目录结构）。先加载 `coding-conventions-enforcer`，再加载 `modular-ml-architect`。 |
| `visualization/publication-figure-maker` vs `visualization/academic-plotting-pipeline` | `publication-figure-maker` 用于单张成品图；`academic-plotting-pipeline` 用于从原始数据选择图表类型。                                                                   |
| `ml-engineering/hyperparameter-tuner` vs `ml-engineering/learning-rate-finder`      | `learning-rate-finder` 是训练前的一次性学习率范围测试；`hyperparameter-tuner` 是完整的 Optuna 搜索。                                                                  |
| `project-tooling/requirements-pinner` vs `project-tooling/environment-yaml-builder` | 仅 pip 用 `requirements-pinner`；conda 环境用 `environment-yaml-builder`。                                                                                            |
| `ai-text/ai-text-detector` vs `ai-output-judgement/hallucination-detector`          | `ai-text-detector` 检查文本是否像 AI 写的；`hallucination-detector` 检查 AI 输出是否包含捏造的事实。                                                                  |
| `writing-citation/bibtex-citation-manager` vs `writing-citation/citation-style-converter` | `bibtex-citation-manager` 管理 `.bib` 文件（引用键、去重）；`citation-style-converter` 在 IEEE/APA/Chicago 之间重排格式。                                              |
| `data-engineering/data-quality-validator` vs `data-engineering/data-schema-enforcer` | `data-schema-enforcer` 拒绝违反模式的行；`data-quality-validator` 运行更宽泛的检查（空值、重复、离群值、漂移）。                                                       |
| `project-tooling/sphinx-docs-builder` vs `project-tooling/readme-generator`         | 仓库门面用 `readme-generator`；完整 API 文档用 `sphinx-docs-builder`。                                                                                                 |
| `visualization/infographic-summarizer` vs `data-storytelling/infographic-crafter`   | `infographic-summarizer` 把已有的密集文档/报告/问卷压缩成一页；`infographic-crafter` 从一条核心信息及其统计数据设计全新的单要点信息图。                                 |

## 编码规范技能（特别说明）

用户仓库执行严格的非标准 Python 风格。每当在本仓库中编写或编辑 Python 代码时，**首先**加载
`style-integrity/coding-conventions-enforcer/SKILL.md`。五条规则：

1. **变量**使用 `camelCase`（例如 `dataSourceUrl`）。
2. **函数、类、文件名、字典键**使用 `CamelCase`（例如 `ProcessData`、`DataProcessor`、`VisualizationUtils.py`、
   `"ValidationStatus"`）。
3. **`if` 语句**始终将条件用括号包裹：`if (condition):`。
4. **注释**位于每条语句上方并以句点结尾：`# Initialize the data source URL.`。
5. **字符串**在 docstring 之外的所有地方使用双引号 `""`。

框架强制的小写方法名（`forward`、`backward`、`training_step`、`validation_step`、`configure_optimizers`、`setUp`、`tearDown`
）豁免。

## 冲突解决

如果似乎有两个技能都适用：

- 优先选择**更具体**的技能。
- 优先选择与任务**主要输出**（用户最终想要的文件或产物）所属主题匹配的技能。
- 当仍不确定时，请用户确认其想要产生哪种产物。

## 何时不使用 Maestro

- 简单问答或单文件读取（直接回答）。
- 已由本仓库之外的技能覆盖的任务（例如内置的 `docx`、`pdf`、`xlsx`、`charts` 技能）。
- 仅需网络研究而无需调用技能的任务。

## 更新本文件

如果你向任何主题添加新技能，请更新上述路由表中该主题的计数以及 `README.md`。保持两个文件同步。

主题故意不编号——你可以删除或重命名任何主题文件夹而无需对其余重新编号。maestro 按文件夹名称而非序数路由。
