# Maestro Routing Test Cases

106 sample prompts and their expected routes — 90 English, 8 Arabic, 8 Chinese. Use these to verify routing
regressions. The multilingual rows exercise the curated Arabic and Chinese hint tables in
`scripts/TestMaestro.py` (`CuratedSkillHintsAr` / `CuratedSkillHintsZh`).

| #  | User Prompt                                                           | Theme               | Skill                          |
|----|-----------------------------------------------------------------------|---------------------|--------------------------------|
| 1  | "Propose 3 research ideas for a medical imaging journal"              | academic-research   | research-ideation-planner      |
| 2  | "Scaffold a research repo with src/, configs, and manual"             | academic-research   | research-repo-builder          |
| 3  | "Draft the methods section of my paper in LaTeX"                      | academic-research   | journal-manuscript-writer      |
| 4  | "Find gaps in prior work on federated learning"                       | academic-research   | related-work-surveyor          |
| 5  | "Plan a 3-aim grant for an NIH R01 submission"                        | academic-research   | grant-proposal-writer          |
| 6  | "Outline chapter 4 of my PhD thesis"                                  | academic-research   | thesis-chapter-planner         |
| 7  | "Enforce 2-space indent and CamelCase in my Python repo"              | style-integrity     | coding-conventions-enforcer    |
| 8  | "Check my LaTeX for missing % ====== % separators"                    | style-integrity     | latex-style-guard              |
| 9  | "Verify every DOI in my bibliography is real"                         | writing-citation    | doi-verifier                   |
| 10 | "Flag banned filler words like 'very' and 'really'"                   | style-integrity     | banned-vocabulary-filter       |
| 11 | "Catch passive voice in my paper's abstract"                          | style-integrity     | passive-voice-detector         |
| 12 | "Make sure I write 3.14 not 3.141592 in tables"                       | style-integrity     | numerical-value-formatter      |
| 13 | "Run a multi-seed training loop with .to(device) on every nn.Module"  | ml-engineering      | reproducible-experiment-runner |
| 14 | "Bayesian hyperparameter search with Optuna TPE"                      | ml-engineering      | hyperparameter-tuner           |
| 15 | "Generate SHAP summary and dependence plots for my classifier"        | ml-engineering      | model-explainer                |
| 16 | "Scaffold a PyTorch Lightning module with train and val steps"        | ml-engineering      | pytorch-lightning-scaffold     |
| 17 | "Find a good learning-rate range before training my transformer"      | ml-engineering      | learning-rate-finder           |
| 18 | "Run 5-fold cross-validation with stratification and report mean±std" | ml-engineering      | cross-validation-engine        |
| 19 | "Build an ETL with idempotent transforms and audit trail"             | data-engineering    | etl-pipeline-builder           |
| 20 | "Validate my CSV against a pandera schema"                            | data-engineering    | data-quality-validator         |
| 21 | "One-hot encode categoricals for my XGBoost model"                    | data-engineering    | categorical-encoder            |
| 22 | "Track which rows came from which source file"                        | data-engineering    | data-lineage-tracker           |
| 23 | "Detect distribution drift between train and prod data"               | data-engineering    | data-drift-monitor             |
| 24 | "Generate a dataset card in Model Card format"                        | data-engineering    | dataset-card-generator         |
| 25 | "Make a journal-ready 300 DPI matplotlib figure"                      | visualization       | publication-figure-maker       |
| 26 | "Draw a TikZ pipeline diagram with solid grouping lines"              | visualization       | tikz-framework-diagrammer      |
| 27 | "Pick a colorblind-safe palette for 7-class ROC curves"               | visualization       | color-palette-selector         |
| 28 | "Compose a 2x3 multi-panel figure for my ablation study"              | visualization       | multi-panel-figure-composer    |
| 29 | "Plot ROC and PR curves for my binary classifier"                     | visualization       | roc-pr-curve-plotter           |
| 30 | "Design a scientific poster for my conference talk"                   | visualization       | scientific-poster-designer     |
| 31 | "Convert my .bib to IEEE citation style"                              | writing-citation    | citation-style-converter       |
| 32 | "Check that every bibitem is \\cite'd at least once"                  | writing-citation    | bibtex-citation-manager        |
| 33 | "Verify a list of DOIs resolves to the right papers"                  | writing-citation    | doi-verifier                   |
| 34 | "Smooth transitions between paragraphs in my intro"                   | writing-citation    | paragraph-transition-smoother  |
| 35 | "Build an annotated bibliography of 30 papers"                        | writing-citation    | annotated-bibliography-builder |
| 36 | "Detect if this essay is AI-generated"                                | ai-text             | ai-text-detector               |
| 37 | "Humanize this AI text but keep all facts intact"                     | ai-text             | ai-text-humanizer              |
| 38 | "Score perplexity and burstiness of this text"                        | ai-text             | perplexity-burstiness-scorer   |
| 39 | "Find AI tells like 'delve' and 'tapestry' in my draft"               | ai-text             | ai-tell-catalogue                |
| 40 | "Check if this text carries a SynthID watermark"                      | ai-text             | ai-watermark-detector          |
| 41 | "Check if this LLM response contains hallucinated facts"              | ai-output-judgement | hallucination-detector         |
| 42 | "Verify the factual claims in this AI-generated paragraph"            | ai-output-judgement | factuality-checker             |
| 43 | "Check if my RAG output is grounded in the retrieved docs"            | ai-output-judgement | groundedness-verifier          |
| 44 | "Audit my LLM outputs for gender and race bias"                       | ai-output-judgement | bias-auditor                   |
| 45 | "Build an LLM eval harness with MMLU and GSM8K"                       | ai-output-judgement | evaluation-harness-builder     |
| 46 | "Bundle my repo into a zip excluding results/ and .git/"              | project-tooling     | project-zip-packager           |
| 47 | "Write a Dockerfile for reproducible research"                        | project-tooling     | docker-research-container      |
| 48 | "Generate a README.md for my Python package"                          | project-tooling     | readme-generator               |
| 49 | "Generate release notes from my git log"                              | project-tooling     | release-notes-generator        |
| 50 | "Create a pyproject.toml for my scientific Python package"            | project-tooling     | pyproject-toml-builder         |
| 51 | "Turn my quarterly results into a scrollytelling narrative"            | data-storytelling  | interactive-narrative-builder  |
| 52 | "Build an infographic summarizing our user survey"                     | visualization      | infographic-summarizer        |
| 53 | "Write a Helm chart for my training-job deployment"                    | devops             | helm-chart-author             |
| 54 | "Set up Prometheus alerts for GPU saturation"                          | devops             | prometheus-metrics-designer   |
| 55 | "Draft an IRB protocol for a survey study"                             | ethics-compliance  | irb-protocol-drafter          |
| 56 | "Check my data pipeline for GDPR compliance"                           | ethics-compliance  | gdpr-data-protection-assessor |
| 57 | "Design a chain-of-thought prompt for math word problems"              | prompt-engineering | chain-of-thought-prompter     |
| 58 | "Build a few-shot template for my text classifier"                     | prompt-engineering | few-shot-template-builder     |
| 59 | "Write learning objectives using Bloom's taxonomy"                     | teaching-pedagogy  | learning-objective-writer     |
| 60 | "Create a rubric for grading group projects"                           | teaching-pedagogy  | rubric-builder                |
| 61 | "ساعدني في تنسيق المراجع وفق نمط APA في ورقتي"                          | writing-citation   | citation-style-converter      |
| 62 | "اكتب خطة درس تفاعلية عن الخلايا لطلاب المرحلة الثانوية"                | teaching-pedagogy  | lesson-plan-builder           |
| 63 | "اكتشف الجمل المبنية للمجهول في ملخص ورقتي"                            | style-integrity    | passive-voice-detector        |
| 64 | "قارن أداء نموذجين باستخدام التحقق المتقاطع بخمس طيات"                  | ml-engineering     | cross-validation-engine       |
| 65 | "املأ القيم المفقودة في بيانات المرضى بالوسيط"                          | data-engineering   | missing-data-imputer          |
| 66 | "صمم لوحة ألوان آمنة لعمى الألوان في منشور طبي"                        | visualization      | color-palette-selector        |
| 67 | "تحقق من غياب الهلوسة في إجابات النموذج"                               | ai-output-judgement | hallucination-detector       |
| 68 | "جهّز ملصق علمي لمؤتمر عن التعلم الآلي"                                | visualization      | scientific-poster-designer    |
| 69 | "帮我把论文的参考文献格式从 APA 转成 IEEE"                              | writing-citation   | citation-style-converter      |
| 70 | "为高中生物课写一份互动教案"                                            | teaching-pedagogy  | lesson-plan-builder           |
| 71 | "检查我摘要里的被动语态并改写"                                          | style-integrity    | passive-voice-detector        |
| 72 | "用五折交叉验证比较两个模型并报告均值和标准差"                          | ml-engineering     | cross-validation-engine       |
| 73 | "用中位数插补填补患者数据中的缺失值"                                    | data-engineering   | missing-data-imputer          |
| 74 | "为医学出版物选一个色盲安全的配色方案"                                  | visualization      | color-palette-selector        |
| 75 | "审查模型回答中的幻觉检测盲区"                                          | ai-output-judgement | hallucination-detector       |
| 76 | "把学位论文的第四章整理成可写的章节大纲"                                | academic-research  | thesis-chapter-planner        |
| 77 | "Threat-model our support agent against MITRE ATLAS techniques" | ai-security-compliance | llm-threat-modeler |
| 78 | "Fuzz our chatbot for prompt injection before launch" | ai-security-compliance | prompt-injection-fuzzer |
| 79 | "Run a jailbreak campaign with escalation personas on the assistant" | ai-security-compliance | llm-jailbreak-simulator |
| 80 | "Audit the hiring model for demographic parity before release" | ai-security-compliance | ai-bias-fairness-auditor |
| 81 | "Build an LLM evaluation harness with LLM-as-a-judge" | llmops-production | llm-evaluation-harness |
| 82 | "Version our prompts and gate releases on eval regressions" | llmops-production | prompt-versioning-manager |
| 83 | "Set up vector database maintenance with garbage collection" | llmops-production | vector-db-maintenance |
| 84 | "Fine-tune the support model with QLoRA and eval gates" | llmops-production | llm-fine-tuning-pipeline |
| 85 | "Orchestrate a research worker and a writer agent with handoffs" | agentic-workflows | multi-agent-orchestrator |
| 86 | "Validate the agent's tool calls against strict JSON schemas" | agentic-workflows | tool-calling-validator |
| 87 | "Add a human approval gate before the deploy agent runs" | agentic-workflows | human-in-the-loop-gate |
| 88 | "Design data contracts with CI breaking-change gates" | cloud-data-architecture | data-contract-enforcer |
| 89 | "Set up CDC from the orders database to the warehouse" | cloud-data-architecture | cdc-pipeline-architect |
| 90 | "Monitor data freshness and schema drift across pipelines" | cloud-data-architecture | data-observability-setup |
| 91 | "Write property-based tests with shrinking for the parser" | software-testing-qa | property-based-tester |
| 92 | "Measure the test suite's effectiveness with mutation testing" | software-testing-qa | mutation-testing-runner |
| 93 | "Load-test the API to find its breaking point before launch" | software-testing-qa | performance-load-tester |
| 94 | "Design the KPI dashboard for the weekly revenue review" | business-intelligence | kpi-dashboard-designer |
| 95 | "Compute sample size and power for our A/B test" | business-intelligence | ab-testing-statistician |
| 96 | "Run a root-cause analysis on the 12% activation drop" | business-intelligence | root-cause-analyzer |
| 97 | "Build a component library with design tokens and accessibility built in" | frontend-ui-ux | component-library-architect |
| 98 | "Fix LCP and CLS on the marketing site" | frontend-ui-ux | web-performance-optimizer |
| 99 | "Add a strict Content Security Policy without breaking the app" | frontend-ui-ux | frontend-security-hardener |
| 100 | "De-identify these DICOM studies for the research pipeline" | healthcare-ai-compliance | dicom-image-processor |
| 101 | "Backtest the mean-reversion strategy with walk-forward validation" | fintech-ai-security | algorithmic-trading-backtester |
| 102 | "Tune fraud thresholds by the cost matrix of false declines" | fintech-ai-security | fraud-detection-pipeline-designer |
| 103 | "Scaffold a lifecycle ROS 2 node with per-topic QoS" | robotics-automation | ros2-node-scaffolder |
| 104 | "Fuse IMU and GPS with an extended Kalman filter and gating" | robotics-automation | sensor-fusion-pipeline-builder |
| 105 | "Extract termination clauses from these MSAs with provenance" | legal-tech-ai | contract-clause-extractor |
| 106 | "Verify every citation in the brief is still good law" | legal-tech-ai | legal-citation-verifier |

## Coverage Summary

| Theme               | Cases (En / Ar / Zh) | Skills Covered                                                                                                                                             |
|---------------------|-------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| academic-research   | 7 (6/0/1)   | research-ideation-planner, research-repo-builder, journal-manuscript-writer, related-work-surveyor, grant-proposal-writer, thesis-chapter-planner          |
| style-integrity     | 8 (6/2/0)   | coding-conventions-enforcer, latex-style-guard, zero-fabrication-guard, banned-vocabulary-filter, passive-voice-detector, numerical-value-formatter        |
| ml-engineering      | 8 (6/2/0)   | reproducible-experiment-runner, hyperparameter-tuner, model-explainer, pytorch-lightning-scaffold, learning-rate-finder, cross-validation-engine           |
| data-engineering    | 8 (6/2/0)   | etl-pipeline-builder, data-quality-validator, categorical-encoder, data-lineage-tracker, data-drift-monitor, dataset-card-generator, missing-data-imputer |
| visualization       | 9 (7/2/1)   | publication-figure-maker, tikz-framework-diagrammer, color-palette-selector, multi-panel-figure-composer, roc-pr-curve-plotter, scientific-poster-designer, infographic-summarizer |
| writing-citation    | 7 (5/2/0)   | citation-style-converter, bibtex-citation-manager, doi-verifier, paragraph-transition-smoother, annotated-bibliography-builder                             |
| ai-text             | 5 (5/0/0)   | ai-text-detector, ai-text-humanizer, perplexity-burstiness-scorer, ai-tell-catalogue, ai-watermark-detector                                                  |
| ai-output-judgement | 7 (5/2/1)   | hallucination-detector, factuality-checker, groundedness-verifier, bias-auditor, evaluation-harness-builder                                                |
| project-tooling     | 5 (5/0/0)   | project-zip-packager, docker-research-container, readme-generator, release-notes-generator, pyproject-toml-builder                                         |
| prompt-engineering  | 2 (2/0/0)   | chain-of-thought-prompter, few-shot-template-builder                                                                                                       |
| devops              | 2 (2/0/0)   | helm-chart-author, prometheus-metrics-designer                                                                                                              |
| ethics-compliance   | 2 (2/0/0)   | irb-protocol-drafter, gdpr-data-protection-assessor                                                                                                         |
| teaching-pedagogy  | 4 (2/2/0)   | learning-objective-writer, rubric-builder, lesson-plan-builder                                                                                              |
| data-storytelling   | 1 (1/0/0)   | interactive-narrative-builder                                                                                                                               |
| **Total**           | **76 (60/8/8)** | **All 14 themes covered in all three languages**                                                                                                          |

## How To Use

1. Run each prompt through the maestro routing logic.
2. Compare the routed skill to the expected skill column.
3. A mismatch means a routing regression — investigate whether a skill's `description` or `tags` drifted, or whether
   maestro's conflict resolver picked the wrong branch.
4. Add new rows as new skills land; keep the count at or above 106.
5. When adding an Arabic or Chinese row, add its distinctive phrase to the matching hint table
   (`CuratedSkillHintsAr` / `CuratedSkillHintsZh` in `scripts/TestMaestro.py`) — the suite fails until the hint and the
   expected route agree, which is exactly the regression tripwire working.
