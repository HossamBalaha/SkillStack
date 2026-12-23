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
language: ar
---

# Maestro — منسّق المهارات

## الغرض

هذه المهارة هي البوابة الأمامية لمكتبة قابلة للتكوين مؤلفة من 376 مهارة منظّمة في 25 مجلد موضوعات مستقلّة. الموضوعات
وحدات مستقلّة — يمكنك حذف أو استبدال أو إعادة تسمية أيٍّ منها ولا يزال باقي المجموع يعمل. عندما تتلقّى مهمّة، لا تخمّن
أيّ مهارة تُحمَّل، بل:

1. اقرأ وصف المهمّة.
2. طابقه مع **واحد** من الموضوعات الأربعة عشر أدناه.
3. داخل مجلد ذلك الموضوع، ابحث عن المهارة التي يناسب اسمها ووصفها المهمّة.
4. حمِّل `SKILL.md` الخاصّة بها واتّبعها.

## تخطيط المستودع

```
skillstack/
├── maestro/SKILL.md                          ← أنت هنا
├── README.md                                 ← الفهرس الرئيسي (كلّ المهارات الـ 376)
├── academic-research/    (20 مهارة)          ← تخطيط البحث والكتابة
├── style-integrity/      (18 مهارة)          ← LaTeX والنص وقواعد البرمجة
├── ml-engineering/        (22 مهارة)         ← PyTorch والتدريب والتحقّق
├── data-engineering/      (18 مهارة)         ← ETL والمخطّطات والنسب
├── visualization/         (18 مهارة)         ← الأشكال وTikZ والملصقات
├── writing-citation/      (18 مهارة)         ← BibTeX والاستشهادات والتحرير
├── ai-text/               (15 مهارة)         ← كشف النصّ الآليّ وتأنيسه
├── ai-output-judgement/   (18 مهارة)         ← تقييم مخرجات الذكاء الاصطناعيّ والتحقّق منها
├── project-tooling/       (20 مهارة)          ← التغليف وDocker والتكامل المستمرّ
├── prompt-engineering/    (15 مهارة)         ← أنماط الاستعلامات واختبارها
├── ethics-compliance/      (12 مهارة)         ← IRB وGDPR وHIPAA والاستخدام المزدوج
├── devops/                 (18 مهارة)         ← K8s وTerraform والمراقبة
├── teaching-pedagogy/      (13 مهارة)         ← تصميم المقررات وسلالم التقدير وUDL
├── data-storytelling/      (11 مهارة)         ← السرد ولوحات المعلومات والعروض
├── ai-security-compliance/ (20 مهارة)         ← نمذجة تهديدات الذكاء الاصطناعي
├── llmops-production/     (20 مهارة)          ← تقييم النماذج وتشغيلها وتكلفتها
├── agentic-workflows/     (20 مهارة)          ← تنسيق الوكلاء المتعدّدين
├── cloud-data-architecture/ (20 مهارة)        ← منصّات البيانات والبثّ والعقود
├── software-testing-qa/   (15 مهارة)          ← الاختبارات العقارية والطفريّة والعقدية
├── business-intelligence/ (15 مهارة)          ← مؤشّرات الأداء والتحليلات الإحصائيّة
├── frontend-ui-ux/        (15 مهارة)          ← مكوّنات الواجهة وسهولة الوصول
├── healthcare-ai-compliance/ (4 مهارات)       ← HIPAA وDICOM والطبّ
├── fintech-ai-security/   (4 مهارات)          ← الاحتيال والتقييم الائتمانيّ
├── robotics-automation/   (4 مهارات)          ← ROS 2 ودمج المستشعرات
└── legal-tech-ai/         (3 مهارات)          ← العقود والاقتباسات القانونيّة
```

كلّ مجلد موضوع فرعيّ يحتوي على مجلّد واحد لكلّ مهارة، وكلّ مجلد مهارة يحوي `SKILL.md`. بعض المهارات تُرفق أيضاً نسخة `LITE.md` مختصرة أو ترجمتَي `SKILL.ar.md` / `SKILL.zh.md`؛ ومجلد `references/` الفرعيّ اختياريّ حسب الاتفاقيّات لكن لا مهارة تُرفقه حاليّاً.

## جدول توجيه الموضوعات

| مجلد الموضوع           | يُستخدم عندما تتضمّن المهمّة...                                                                                                | # المهارات |
|------------------------|-----------------------------------------------------------------------------------------------------------------------------|------------|
| `academic-research/`   | تخطيط دراسة، صياغة مسوّدة مخطوطة، كتابة أطروحة، تصميم منح، مراجعة ورقة، تجهيز محاضرة                                         | 20         |
| `style-integrity/`     | فرض قواعد LaTeX/النص/البرمجة، فحوصات عدم الاختلاق، اتّساق الرموز، تنفيذ أيّ مهمّة متعدّدة الخطوات بانضباط                       | 18         |
| `ml-engineering/`      | بناء أو تدريب أو ضبط أو تفسير أو التحقّق من نماذج التعلّم الآليّ في PyTorch/Lightning/HuggingFace                              | 22         |
| `data-engineering/`    | ETL وجودة البيانات وفرض المخطّطات ومخازن الخصائص وبطاقات مجموعات البيانات والمحوّلات                                          | 18         |
| `visualization/`       | أشكال النشر ومخطّطات TikZ والملصقات والجداول ولوحات القيادة والرسوم البيانيّة                                                 | 18         |
| `writing-citation/`    | BibTeX والاستشهادات والملخّصات وIMRaD والمنهجيّة وتحرير الإنجليزيّة وإعادة الصياغة                                             | 18         |
| `ai-text/`             | كشف النصّ المُولَّد بالذكاء الاصطناعيّ، تأنيس النصّ الآليّ، التحيّز/الانفجاريّة، كشف العلامات المائيّة                                | 15         |
| `ai-output-judgement/` | تقييم مخرجات الذكاء الاصطناعيّ للواقعيّة والهلعلة والتحيّز والسلامة والتأريض والإخلاص والمحاذاة وصحّة الكود، بناء هياكل التقييم | 18         |
| `project-tooling/`     | التغليف وDocker والتكامل المستمرّ وpytest والتوثيق وREADMEs وpyproject.toml وMakefiles                                       | 20         |
| `prompt-engineering/`  | تصميم الاستعلامات (CoT وReAct وRAG وToT) وقوالب الأمثلة القليلة واستعلامات النظام واختبار الاستعلامات والدفاع ضد حقن الاستعلامات | 15       |
| `ethics-compliance/`   | بروتوكولات IRB والموافقة المستنيرة والامتثال لـ GDPR/HIPAA/CCPA ومراجعة الاستخدام المزدوج وتقييم أثر الذكاء الاصطناعيّ ومقاييس الإنصاف وتدقيق الخوارزميات | 12       |
| `devops/`              | Kubernetes وHelm وTerraform وPrometheus/Grafana وOpenTelemetry وأدلّة SRE والاستجابة للحوادث وGitOps وشبكة الخدمات والتعافي من الكوارث | 18       |
| `teaching-pedagogy/`   | تصميم المقررات والأهداف التعليمية (Bloom) والتقويم وسلالم التقدير وخطط الدروس وإتاحة الوصول (WCAG) وUDL والتعلّم النشط وتحليلات التعلّم | 13       |
| `data-storytelling/`   | السرد البصري ولوحات المعلومات التنفيذية وشرائح العرض وصحافة البيانات والإنفوغرافيك والسرد التفاعليّ وعروض الاستثمار | 11       |
| `ai-security-compliance/` | نمذجة تهديدات أنظمة الذكاء الاصطناعي، اختبار حقن التعليمات، تسميم البيانات، تدقيق الإنصاف، اختبار الاختراق، ومواءمة لوائح الذكاء الاصطناعي | 20       |
| `llmops-production/`   | تقييم النماذج اللغويّة، إصدارات التعليمات، تحسين التكلفة، قواعد المتجهات، ضبط RAG، الحواجز الوقائيّة، وخدمة النماذج | 20       |
| `agentic-workflows/`   | تنسيق الوكلاء المتعدّدين، ذاكرة الوكلاء، التحقّق من استدعاءات الأدوات، بوابات الموافقة البشريّة، ومراقبة الوكلاء | 20       |
| `cloud-data-architecture/` | نمذجة شبكة البيانات، تصميم البحيرات والمستودعات، خطوط البثّ، عقود البيانات، التقاط التغييرات، ومراقبة البيانات | 20       |
| `software-testing-qa/` | الاختبارات العقاريّة والطفريّة، تنسيق الاختبارات الشاملة، عقود الواجهات، اختبارات الحمل، تدقيق الوصول، وضبط الاختبارات الهشّة | 15       |
| `business-intelligence/` | تصميم لوحات المؤشّرات، تحسين SQL، تحليلات الأفواج والأقماع، إحصاءات الاختبارات A/B، والتنبؤ | 15       |
| `frontend-ui-ux/`      | مكتبات المكوّنات، التخطيطات المتكيّفة، أداء الويب، إدارة الحالة، سهولة الوصول، وأمن الواجهة | 15       |
| `healthcare-ai-compliance/` | التعامل مع بيانات HIPAA، خطوط DICOM، معالجة النصوص الطبّية، وتوثيق أجهزة البرمجيّات الطبّية | 4        |
| `fintech-ai-security/` | الانضباط في الاختبارات الرجعيّة، كشف الاحتيال، تدقيق PCI DSS، والتقييم الائتمانيّ القابل للتفسير | 4        |
| `robotics-automation/` | عقد ROS 2 وإعدادات QoS، دمج المستشعرات، المحاكاة، وتحسين النماذج الطرفيّة | 4        |
| `legal-tech-ai/`       | استخراج بنود العقود، المراجعة الإلكترونيّة للوثائق، والتحقّق من الاقتباسات القانونيّة | 3        |

## كيفيّة التوجيه

### الخطوة 1 — تصنيف المهمّة

اقرأ طلب المستخدم واختر موضوعاً أساسيّاً واحداً فقط. إذا امتدّت المهمّة عبر موضوعين (مثلاً «اكتب ورقة وأنتِج أشكالها»)،
وجِّه إلى الموضوع **الأساسي** أوّلاً ثمّ تسلسل إلى الثاني.

### الخطوة 2 — اختيار المهارة

داخل مجلد الموضوع، امسح أسماء المهارات. كلّ `SKILL.md` يبدأ بحقل `description` في YAML يوضّح متى يُستخدم. طابق المهمّة
مع أقرب وصف.

### الخطوة 3 — التحميل والاتّباع

افتح `SKILL.md` المختار، اقرأه كاملاً، واتّبع سير عمله. إذا أحال إلى ملفّ فرعيّ في `references/`، فاقرأه أيضاً قبل
التصرّف.

### الخطوة 4 — التسلسل عند الحاجة

إذا تسلسلت المهمّة طبيعيّاً (مثلاً `research-ideation-planner` ← `research-repo-builder` ← `modular-ml-architect`)،
فأكمل مخرجات المهارة الأولى قبل تحميل التالية.

## أمثلة شائعة على التوجيه

| يقول المستخدم                                                               | الموضوع             | المهارة                        |
|-----------------------------------------------------------------------------|---------------------|--------------------------------|
| "اقترح 3 أفكار بحثيّة لمجلّة تصوير طبيّ"                                       | academic-research   | research-ideation-planner      |
| "أنشئ مستودع بحثيّاً بـ src/ وconfigs ودليل"                                  | academic-research   | research-repo-builder          |
| "صُغ قسم المنهجيّة بـ LaTeX"                                                  | academic-research   | journal-manuscript-writer      |
| "افرض مسافة بادئة بمقدار 2 فراغ وCamelCase وتعليقات منتهيّة بنقطة في Python" | style-integrity     | coding-conventions-enforcer    |
| "افحص LaTeX بحثاً عن فواصل `% ====== %` مفقودة"                              | style-integrity     | latex-style-guard              |
| "تحقّق من أنّ كلّ DOI في المراجع حقيقيّ"                                        | writing-citation    | doi-verifier                   |
| "شغّل حلقة تدريب متعدّدة البذور مع `.to(device)` على كلّ nn.Module"            | ml-engineering      | reproducible-experiment-runner |
| "بحث بايزيّ للضبط الفائق بـ Optuna TPE"                                      | ml-engineering      | hyperparameter-tuner           |
| "أنشئ ملخّص SHAP + رسوم الاعتماديّة"                                          | ml-engineering      | model-explainer                |
| "ابنِ ETL بتحويلات غير مُتماثلة ومسار تدقيق"                                  | data-engineering    | etl-pipeline-builder           |
| "تحقّق من CSV مقابل مخطّط pandera"                                            | data-engineering    | data-quality-validator         |
| "اصنع شكل matplotlib بدقّة 300 DPI جاهز للنشر"                               | visualization       | publication-figure-maker       |
| "ارسم مخطّط TikZ لخطّ أنابيب بخطوط تجميع صلبة"                                | visualization       | tikz-framework-diagrammer      |
| "حوّل .bib إلى نمط استشهاد IEEE"                                             | writing-citation    | citation-style-converter       |
| "تأكّد أنّ كلّ bibitem مُستشهَد به مرة على الأقلّ"                                | writing-citation    | bibtex-citation-manager        |
| "اكشف إن كان هذا المقال مُولَّداً بالذكاء الاصطناعيّ"                            | ai-text             | ai-text-detector               |
| "أنسِن هذا النصّ الآليّ مع الحفاظ على كلّ الحقائق"                              | ai-text             | ai-text-humanizer              |
| "تحقّق إن كانت استجابة LLM تتضمّن حقائق مُهلْولة"                               | ai-output-judgement | hallucination-detector         |
| "تحقّق من الادّعاءات الواقعيّة في فقرة مُولَّدة بالذكاء الاصطناعيّ"                | ai-output-judgement | factuality-checker             |
| "تحقّق إن كان مخرج RAG مُؤرَّضاً في المستندات المسترجعة"                         | ai-output-judgement | groundedness-verifier          |
| "دقّق مخرجات LLM بحثاً عن تحيّز الجنس/العرق"                                   | ai-output-judgement | bias-auditor                   |
| "ابنِ هيكل تقييم LLM مع MMLU + GSM8K"                                        | ai-output-judgement | evaluation-harness-builder     |
| "استخدم LLM-as-judge لتقييم استجابات روبوت المحادثة"                        | ai-output-judgement | llm-as-judge-evaluator         |
| "اكشف حقن الأوامر في صفحة ويب مسترجعة"                                      | ai-output-judgement | prompt-injection-detector      |
| "تحقّق من أنّ كود Python المُولَّد بالذكاء الاصطناعيّ يعمل ويمرّر الاختبارات"      | ai-output-judgement | code-output-validator          |
| "احزم مستودعي في ملفّ zip مع استبعاد results/ و .git/"                       | project-tooling     | project-zip-packager           |
| "اكتب Dockerfile لبحث قابل للتكرار"                                         | project-tooling     | docker-research-container      |
| "ولِّد README.md لحزمتي Python"                                               | project-tooling     | readme-generator               |
| "صمّم استعلام تفكير تسلسليّ لمسائل الرياضيات اللفظية"            | prompt-engineering  | chain-of-thought-prompter     |
| "صِغ مسوّدة بروتوكول IRB لدراسة استبيان"                        | ethics-compliance   | irb-protocol-drafter          |
| "اكتب Helm chart لنشر مهمّة التدريب"                            | devops              | helm-chart-author             |
| "اكتب أهدافاً تعليمية باستخدام تصنيف Bloom"                     | teaching-pedagogy   | learning-objective-writer     |
| "حوِّل نتائج الربع إلى سردٍ تفاعليّ"                             | data-storytelling   | interactive-narrative-builder |

## التوجيه متعدّد الموضوعات

عندما تمتدّ المهمّة عبر موضوعين أو أكثر، أعد **سلسلة مهارات مرتّبة** بدلاً من التوجيه إلى مهارة واحدة. حدّد المنتج الأساسيّ الذي يريده المستخدم (الملفّ أو المخرج النهائيّ)، ووجّه إلى مهارته أوّلاً ثم سلسل المهارات السابقة واللاحقة.

| نمط المهمّة                     | السلسلة                                                                                                                                                                            |
|---------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| "اكتب ورقة وولِّد أشكالها"      | `academic-research/journal-manuscript-writer` → `visualization/publication-figure-maker` → `visualization/figure-caption-writer`                                                       |
| "اضبط النموذج وفسّره"           | `ml-engineering/hyperparameter-tuner` → `ml-engineering/model-explainer`                                                                                                               |
| "ابنِ خطّ RAG وافحص الهلوسة"    | `data-engineering/etl-pipeline-builder` → `ml-engineering/inference-pipeline-builder` → `ai-output-judgement/groundedness-verifier` → `ai-output-judgement/hallucination-detector`     |
| "دقّق أسلوب كودي ونفّذ lint"    | `style-integrity/coding-conventions-enforcer` → `project-tooling/pre-commit-hook-builder`                                                                                              |

عندما يكون المنتج الأساسيّ غامضاً، اطرح على المستخدم سؤالاً توضيحياً واحداً (بحدّ أقصى 3 خيارات) قبل التوجيه.

## تقييم الثقة

عندما تبدو عدّة مهارات مطابقة، قيّمها وقدّم أفضل ثلاثة:

- **عالٍ (≥0.8)**: اسم المهارة ووصفها يطابقان كلمات المهمّة مباشرةً. وجّه فوراً.
- **متوسّط (0.4-0.8)**: المهارة تغطّي جزءاً من المهمّة. قدّم أفضل ثلاثة واطلب التأكيد.
- **منخفض (<0.4)**: لا مطابقة جيّدة. أخبر المستخدم واقترح أقرب المهارات واطلب التوضيح.

الأسلوب التقريبيّ للتقييم: عُدّ الكلمات المشتركة بين المهمّة وحقلي `description` و`tags` في كلّ مهارة ثم طبّعها على العدد الكلّيّ للكلمات.

## سلسلة التراجع

إذا كان مخرج المهارة المحمّلة أوّلاً ناقصاً (مثل أن تشير إلى ملفّ مفقود أو ترفع خطأً غير معالَج أو يبلغ المستخدم عن خطأ):

1. **أوقف** المهارة الحالية.
2. **حمّل ثاني أفضل مطابقة** من أفضل ثلاثة.
3. إذا فشلت الثلاثة، **اطلب من المستخدم** التوضيح أو مدخلات إضافية.
4. لا تُعِد أبداً تجربة المهارة نفسها بالمدخلات نفسها أكثر من مرّة واحدة.

## حاسم تعارض المهارات

عندما تبدو مهارتان منطبقتين، استخدم شجرة القرار هذه (أكثر التداخلات شيوعاً):

| التداخل                                                                            | الحلّ                                                                                                                                                                   |
|-------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `writing-citation/doi-verifier` مقابل `ai-output-judgement/reference-accuracy-checker` | ملفّات `.bib` المكتوبة يدويّاً تستخدم `doi-verifier`؛ والمراجع المُولَّدة آليّاً تستخدم `reference-accuracy-checker` (خطر الهلوسة أعلى).                                     |
| `style-integrity/zero-fabrication-guard` مقابل `ai-output-judgement/factuality-checker` | `zero-fabrication-guard` للمخطوطات (يتحقّق من الاستشهادات وDOI)؛ و`factuality-checker` لمخرجات LLM (يتحقّق من الادّعاءات الذرّية عبر البحث في الويب).                        |
| `style-integrity/coding-conventions-enforcer` مقابل `ml-engineering/modular-ml-architect` | `coding-conventions-enforcer` هو مجموعة القواعد (المُنقّح)؛ و`modular-ml-architect` هو المعماريّ (يحدّد هيكل المجلدات). حمّل الأوّل ثم الثاني.                               |
| `visualization/publication-figure-maker` مقابل `visualization/academic-plotting-pipeline` | `publication-figure-maker` لشكل نهائيّ واحد؛ و`academic-plotting-pipeline` لاختيار نوع المخطّط من البيانات الخام.                                                           |
| `ml-engineering/hyperparameter-tuner` مقابل `ml-engineering/learning-rate-finder`  | `learning-rate-finder` اختبار مدى لمعدّل التعلّم قبل التدريب؛ و`hyperparameter-tuner` هو بحث Optuna الكامل.                                                                  |
| `project-tooling/requirements-pinner` مقابل `project-tooling/environment-yaml-builder` | `requirements-pinner` لـ pip فقط؛ و`environment-yaml-builder` لبيئات conda.                                                                                                |
| `ai-text/ai-text-detector` مقابل `ai-output-judgement/hallucination-detector`      | `ai-text-detector` يفحص إن كان النصّ يبدو مكتوباً آليّاً؛ و`hallucination-detector` يفحص إن كان مخرج الذكاء الاصطناعيّ يتضمّن وقائع مُختلَقة.                                |
| `writing-citation/bibtex-citation-manager` مقابل `writing-citation/citation-style-converter` | `bibtex-citation-manager` يدير ملفّ `.bib` (المفاتيح وإزالة التكرار)؛ و`citation-style-converter` يعيد التنسيق بين IEEE/APA/Chicago.                                        |
| `data-engineering/data-quality-validator` مقابل `data-engineering/data-schema-enforcer` | `data-schema-enforcer` يرفض الصفوف المخالفة للمخطّط؛ و`data-quality-validator` يجري فحوصاً أوسع (القيم المفقودة والتكرار والشواذ والانحراف).                                  |
| `project-tooling/sphinx-docs-builder` مقابل `project-tooling/readme-generator`     | `readme-generator` لواجهة المستودع؛ و`sphinx-docs-builder` لتوثيق API الكامل.                                                                                              |
| `visualization/infographic-summarizer` مقابل `data-storytelling/infographic-crafter` | `infographic-summarizer` يضغط مستنداً/تقريراً/استبياناً كثيفاً قائماً إلى صفحة واحدة؛ و`infographic-crafter` يصمّم إنفوغرافيك جديد الرسالة الواحدة من فكرة وإحصاءاتها.        |

## مهارة قواعد البرمجة (ملاحظة خاصّة)

يفرض مستودع المستخدم نمط Python صارماً وغير قياسيّ. كلّما كتبت أو حرّرت كود Python في هذا المستودع، حمّل
`style-integrity/coding-conventions-enforcer/SKILL.md` أوّلاً. القواعد الخمس:

1. **المتغيّرات** تستخدم `camelCase` (مثل `dataSourceUrl`).
2. **الدوالّ والأصناف وأسماء الملفّات ومفاتيح القواميس** تستخدم `CamelCase` (مثل `ProcessData`، `DataProcessor`،
   `VisualizationUtils.py`، `"ValidationStatus"`).
3. **عبارات `if`** تُحيط الشروط دائماً بأقواس: `if (condition):`.
4. **التعليقات** تأتي فوق كلّ عبارة وتنتهي بنقطة: `# Initialize the data source URL.`.
5. **النصوص** تستخدم علامتي اقتباس مزدوجتين `""` في كلّ مكان ما عدا داخل docstrings.

أسماء الطرق التي يفرضها إطار العمل بأحرف صغيرة (`forward`، `backward`، `training_step`، `validation_step`،
`configure_optimizers`، `setUp`، `tearDown`) معفاة.

## حلّ التعارض

إذا بدت مهارتان منطبقتين:

- فضِّل المهارة **الأكثر تخصّصاً**.
- فضِّل المهارة في الموضوع الذي يطابق **المخرج الأساسيّ** للمهمّة (الملفّ أو المنتج النهائيّ الذي يريده المستخدم).
- عند عدم اليقين، اطلب من المستخدم تأكيد أيّ منتج يريد إنتاجه.

## متى لا تستخدم Maestro

- أسئلة وأجوبة بسيطة أو قراءات لملفّ واحد (أجب مباشرة).
- مهامّ مغطّاة بمهارة خارج هذا المستودع (مثل المهارات المدمجة `docx`، `pdf`، `xlsx`، `charts`).
- بحث على الويب فقط دون الحاجة لاستدعاء مهارة.

## تحديث هذا الملفّ

إذا أضفت مهارة جديدة إلى أيّ موضوع، حدِّث عدّاد ذلك الموضوع في جدول التوجيه أعلاه وفي `README.md`. أبقِ الملفّين
متزامنين.

الموضوعات غير مرقّمة عمداً — يمكنك حذف أو إعادة تسمية أيّ مجلد موضوع دون إعادة ترقيم الباقي. الـ maestro يوجِّه حسب اسم
المجلد، لا حسب الترتيب.
