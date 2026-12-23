#!/usr/bin/env python3
"""
Maestro routing regression test suite.

Reads ``maestro/test-cases.md`` (106 prompts + expected routes — 90 English,
8 Arabic, 8 Chinese), runs a keyword-matcher simulation of the maestro for
each prompt, compares the actual route to the expected route, and reports
pass/fail per case.

The simulation:

  1. Parses the theme routing table in ``maestro/SKILL.md`` to extract
     theme keywords (the words in each theme's "Use When The Task
     Involves..." description).
  2. Loads ``skills.yaml`` to get every skill's name, description, and
     tags.
  3. For each test prompt:
     a. Scores every skill GLOBALLY: prompt tokens hitting a skill's NAME
        tokens count 10x, tag tokens 4x, description tokens 1x, and a
        curated distinctive-keyword hint counts 15x.
     b. Scores every theme by keyword overlap plus curated keyword boosts;
        the folder-name boost matches hyphen-split name parts (not
        substrings, so "learning" no longer drags every ML prompt into
        teaching-pedagogy).
     c. When the top global skill clears the routing threshold, the theme
        follows the skill (a distinctive skill hit outranks the theme
        keyword vote); otherwise the best theme wins and the best skill
        inside that theme is returned.
  4. Compares the actual route to the expected route from
     ``maestro/test-cases.md``.

Arabic and Chinese prompts are matched through curated distinctive-phrase
hint tables (``CuratedSkillHintsAr`` / ``CuratedSkillHintsZh``) applied as
substring containment on the raw prompt, with the Arabic definite article
("ال") tolerated in every position. Latin tool names (PyTorch, Optuna, SHAP)
inside an Arabic or Chinese prompt are still matched by the Latin tables,
so a multilingual prompt benefits from both layers.

The simulation is a stand-in for the real LLM maestro. Its purpose is to
catch routing regressions: when a skill's description or tags drift, the
keyword matcher picks a different route, and the test fails.

Exit code is non-zero when ANY case fails (the pass-rate floor was removed:
a routing suite that reports failures but exits 0 teaches CI to ignore it).

CLI:
  python scripts/TestMaestro.py
  python scripts/TestMaestro.py --case 5
  python scripts/TestMaestro.py --verbose
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from rich.console import Console
from rich.table import Table

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _SkillLib import SkillsRoot

try:
  import yaml
except ImportError as exc:
  # Surface a friendly error when PyYAML is missing.
  sys.stderr.write(
    "pyyaml is required to run TestMaestro.py.\n"
    "Install it with:  pip install pyyaml\n"
    f"Import error: {exc}\n"
  )
  sys.exit(2)

# Curated keyword-to-theme mapping for high-confidence routing (10x weight).
CuratedKeywordThemes = {
  "manuscript": "academic-research", "thesis": "academic-research", "dissertation": "academic-research",
  "grant": "academic-research", "peer-review": "academic-research", "literature": "academic-research",
  "bib"             : "writing-citation", "bibtex": "writing-citation", "citation": "writing-citation",
  "doi"             : "writing-citation", "zotero": "writing-citation", "ieee": "writing-citation",
  "optuna"          : "ml-engineering", "pytorch": "ml-engineering", "hyperparameter": "ml-engineering",
  "shap"            : "ml-engineering", "lightning": "ml-engineering", "huggingface": "ml-engineering",
  "checkpoint"      : "ml-engineering", "cross-validation": "ml-engineering", "xgboost": "ml-engineering",
  "etl"             : "data-engineering", "pandera": "data-engineering", "schema": "data-engineering",
  "drift"           : "data-engineering", "lineage": "data-engineering", "imputation": "data-engineering",
  "matplotlib"      : "visualization", "tikz": "visualization", "seaborn": "visualization",
  "poster"          : "visualization", "heatmap": "visualization", "roc": "visualization",
  "palette"         : "visualization", "colorblind": "visualization",
  "camelcase"        : "style-integrity", "coding-convention": "style-integrity",
  "em-dash"         : "style-integrity", "fabrication": "style-integrity", "passive-voice": "style-integrity",
  "filler"          : "style-integrity", "latex": "style-integrity",
  "ai-text"         : "ai-text", "humanize": "ai-text", "perplexity": "ai-text", "burstiness": "ai-text",
  "watermark"       : "ai-text", "ai-generated": "ai-text", "tell": "ai-text",
  "hallucination"   : "ai-output-judgement", "factuality": "ai-output-judgement",
  "groundedness"    : "ai-output-judgement", "bias-audit": "ai-output-judgement",
  "prompt-injection": "ai-output-judgement", "safety-classifier": "ai-output-judgement",
  "zip"             : "project-tooling", "dockerfile": "project-tooling", "makefile": "project-tooling",
  "readme"          : "project-tooling", "pyproject": "project-tooling", "pre-commit": "project-tooling",
  "kubernetes"      : "devops", "helm": "devops", "terraform": "devops",
  "prometheus"      : "devops", "grafana": "devops", "opentelemetry": "devops",
  "cot"             : "prompt-engineering", "react-agent": "prompt-engineering",
  "few-shot"        : "prompt-engineering", "system-prompt": "prompt-engineering",
  "irb"             : "ethics-compliance", "gdpr": "ethics-compliance", "hipaa": "ethics-compliance",
  "ccpa"            : "ethics-compliance", "fairness-metric": "ethics-compliance",
  "bloom"           : "teaching-pedagogy", "rubric": "teaching-pedagogy", "syllabus": "teaching-pedagogy",
  "udl"             : "teaching-pedagogy", "wcag": "teaching-pedagogy", "lesson-plan": "teaching-pedagogy",
  "narrative-arc"   : "data-storytelling", "infographic": "data-storytelling",
  "pitch-deck"      : "data-storytelling", "scrollytelling": "data-storytelling",
  # v0.3.0 themes.
  "mitre-atlas"     : "ai-security-compliance", "prompt-injection-fuzzer": "ai-security-compliance",
  "data-poisoning"  : "ai-security-compliance", "jailbreak": "ai-security-compliance",
  "llm-red-team"    : "ai-security-compliance", "eu-ai-act": "ai-security-compliance",
  "deepfake"        : "ai-security-compliance", "adversarial-examples": "ai-security-compliance",
  "watermark"       : "ai-text",
  "llmops"          : "llmops-production", "prompt-versioning": "llmops-production",
  "vector-database" : "llmops-production", "vllm": "llmops-production",
  "lora"            : "llmops-production", "qlora": "llmops-production",
  "llm-evaluation"  : "llmops-production", "model-registry": "llmops-production",
  "multi-agent"     : "agentic-workflows", "agent-memory": "agentic-workflows",
  "human-in-the-loop": "agentic-workflows", "tool-calling": "agentic-workflows",
  "agent-orchestration": "agentic-workflows", "self-correcting-agent": "agentic-workflows",
  "data-mesh"       : "cloud-data-architecture", "lakehouse": "cloud-data-architecture",
  "data-contract"   : "cloud-data-architecture", "debezium": "cloud-data-architecture",
  "change-data-capture": "cloud-data-architecture", "data-vault": "cloud-data-architecture",
  "event-sourcing"  : "cloud-data-architecture",
  "property-based"  : "software-testing-qa", "mutation-testing": "software-testing-qa",
  "flaky-test"      : "software-testing-qa", "chaos-experiment": "software-testing-qa",
  "contract-test"   : "software-testing-qa", "load-test": "software-testing-qa",
  "kpi-dashboard"   : "business-intelligence", "cohort-analysis": "business-intelligence",
  "a/b-test"        : "business-intelligence", "ab-test": "business-intelligence",
  "funnel-analysis" : "business-intelligence", "sql-optimization": "business-intelligence",
  "core-web-vitals" : "frontend-ui-ux", "component-library": "frontend-ui-ux",
  "css"             : "frontend-ui-ux", "aria-attributes": "frontend-ui-ux",
  "content-security-policy": "frontend-ui-ux", "pwa": "frontend-ui-ux",
  "dicom"           : "healthcare-ai-compliance", "hipaa-compliance": "healthcare-ai-compliance",
  "clinical-nlp"    : "healthcare-ai-compliance", "samd": "healthcare-ai-compliance",
  "pci-dss"         : "fintech-ai-security", "fraud-detection": "fintech-ai-security",
  "credit-scoring"  : "fintech-ai-security", "adverse-action": "fintech-ai-security",
  "ros2"            : "robotics-automation", "sensor-fusion": "robotics-automation",
  "kalman-filter"   : "robotics-automation", "domain-randomization": "robotics-automation",
  "clause-extraction": "legal-tech-ai", "e-discovery": "legal-tech-ai", "tar-workflow": "legal-tech-ai",
}

# Curated distinctive-phrase hints in ARABIC (15x weight on the named
# skill). Each key is a phrase a user would only type when they want THAT
# skill, written in its bare form so the definite-article variants cover
# both "قيم مفقودة" and "القيم المفقودة" in the same prompt.
CuratedSkillHintsAr = {
  "تنسيق المراجع" : "citation-style-converter",
  "قائمة المراجع" : "reference-list-formatter",
  "التحقق المتقاطع" : "cross-validation-engine",
  "قيم مفقودة"    : "missing-data-imputer",
  "انزياح البيانات" : "data-drift-monitor",
  "لوحة ألوان"    : "color-palette-selector",
  "ملصق علمي"     : "scientific-poster-designer",
  "المبني للمجهول" : "passive-voice-detector",
  "المبنية للمجهول" : "passive-voice-detector",
  "هلوسة"         : "hallucination-detector",
  "نصوص مولدة"    : "ai-text-detector",
  "موافقة مستنيرة" : "informed-consent-writer",
  "خطة درس"       : "lesson-plan-builder",
  "مقرر دراسي"    : "course-syllabus-designer",
  "لوحة معلومات"  : "executive-dashboard-designer",
  "منحة بحثية"    : "grant-proposal-writer",
  "مراجعة الأدبيات" : "related-work-surveyor",
  "فصول أطروحة"   : "thesis-chapter-planner",
}

# Curated distinctive-phrase hints in CHINESE (15x weight on the named
# skill). Chinese carries no inflection or articles, so a single substring
# containment per phrase is exact.
CuratedSkillHintsZh = {
  "参考文献格式" : "citation-style-converter",
  "交叉验证"    : "cross-validation-engine",
  "缺失值"      : "missing-data-imputer",
  "分布漂移"    : "data-drift-monitor",
  "配色方案"    : "color-palette-selector",
  "学术海报"    : "scientific-poster-designer",
  "被动语态"    : "passive-voice-detector",
  "幻觉检测"    : "hallucination-detector",
  "知情同意"    : "informed-consent-writer",
  "伦理审查"    : "irb-protocol-drafter",
  "教案"        : "lesson-plan-builder",
  "教学大纲"    : "course-syllabus-designer",
  "思维链"      : "chain-of-thought-prompter",
  "文献综述"    : "related-work-surveyor",
  "学位论文"    : "thesis-chapter-planner",
  "基金申请"    : "grant-proposal-writer",
}

# Curated distinctive-keyword-to-skill hints (15x weight on the named
# skill). Every entry must be a word a user would only type when they want
# THAT skill — never a generic word that could belong to another theme.
CuratedSkillHints = {
  "optuna"         : "hyperparameter-tuner",
  "shap"           : "model-explainer",
  "readme"         : "readme-generator",
  "watermark"      : "ai-watermark-detector",
  "perplexity"     : "perplexity-burstiness-scorer",
  "burstiness"     : "perplexity-burstiness-scorer",
  "humanize"       : "ai-text-humanizer",
  "colorblind"     : "color-palette-selector",
  "palette"        : "color-palette-selector",
  "zotero"         : "zotero-better-bibtex-bridge",
  "annotated"      : "annotated-bibliography-builder",
  "passive"        : "passive-voice-detector",
  "filler"         : "banned-vocabulary-filter",
  "one-hot"        : "categorical-encoder",
  "release-notes"  : "release-notes-generator",
  "methods-section": "journal-manuscript-writer",
  "multi-seed"     : "reproducible-experiment-runner",
  "pandera"        : "data-quality-validator",
  "3-14"           : "numerical-value-formatter",
  "source-file"    : "data-lineage-tracker",
  "bias"           : "bias-auditor",
  # v0.3.0 disambiguation hints: phrases that belong to one skill even
  # though a newer skill's name overlaps (e.g. "hallucination tracker").
  "bibitem"        : "bibtex-citation-manager",
  "hallucinated"   : "hallucination-detector",
  "mmlu"           : "evaluation-harness-builder",
  "gsm8k"          : "evaluation-harness-builder",
  "handoffs"       : "multi-agent-orchestrator",
  "freshness"      : "data-observability-setup",
  "root-cause"     : "root-cause-analyzer",
  "lcp"            : "web-performance-optimizer",
  "cls"            : "web-performance-optimizer",
  "core-web-vitals": "web-performance-optimizer",
  "content-security-policy": "frontend-security-hardener",
  "csp"            : "frontend-security-hardener",
  "false-declines"  : "fraud-detection-pipeline-designer",
  "walk-forward"   : "algorithmic-trading-backtester",
  "dicom"          : "dicom-image-processor",
}

# Stopwords ignored when scoring theme/skill keyword overlap.
Stopwords = {
  "a", "an", "and", "the", "of", "for", "to", "in", "on", "with", "by",
  "is", "are", "be", "my", "me", "i", "we", "our", "this", "that", "it",
  "or", "as", "at", "from", "into", "your", "you", "they", "them",
  "their", "his", "her", "its", "if", "then", "else", "when", "where",
  "which", "who", "whom", "whose", "what", "why", "how", "all", "any",
  "every", "some", "no", "not", "yes", "so", "do", "does", "did", "has",
  "have", "had", "will", "would", "could", "should", "can", "may",
  "might", "must", "shall", "than", "also", "but", "yet", "such",
  "very", "more", "most", "less", "least", "much", "many", "few",
  "several", "each", "both", "either", "neither", "between", "across",
  "through", "during", "before", "after", "above", "below", "over",
  "under", "again", "further", "once", "here", "there", "now", "out",
  "up", "down", "off", "about", "around", "make", "made", "use",
  "using", "used", "want", "wanting", "wants", "wanted", "need",
  "needing", "needs", "needed", "get", "getting", "got", "put", "run",
  "running", "runs", "ran", "show", "shows", "showing", "showed",
  "list", "lists", "find", "finds", "finding", "found", "give", "gives",
  "check", "checks", "checking", "checked", "build", "builds",
  "building", "built", "generate", "generates", "generating",
  "generated", "create", "creates", "creating", "created", "draft",
  "drafts", "drafting", "drafted", "write", "writes", "writing",
  "wrote", "scan", "scans", "scanning", "scanned", "detect", "detects",
  "detecting", "detected", "verify", "verifies", "verifying",
  "verified", "validate", "validates", "validating", "validated",
  "audit", "audits", "auditing", "audited", "tune", "tunes", "tuning",
  "tuned", "train", "trains", "training", "trained", "score", "scores",
  "scoring", "scored", "compose", "composes", "composing", "composed",
  "design", "designs", "designing", "designed", "plan", "plans",
  "planning", "planned", "enforce", "enforces", "enforcing", "enforced",
}

# Pattern matching the markdown table row in maestro/SKILL.md.
RoutingRowPattern = re.compile(
  r"^\|\s*`([^`]+)`\s*\|([^|]+)\|\s*\d+\s*\|$",
  re.MULTILINE,
)

# Pattern matching the markdown table row in maestro/test-cases.md.
TestCaseRowPattern = re.compile(
  r"^\|\s*(\d+)\s*\|\s*\"([^\"]+)\"\s*\|\s*([a-z-]+)\s*\|\s*([a-z0-9-]+)\s*\|$",
  re.MULTILINE,
)

# Shared rich console for every code path.
console = Console()

# Minimum global skill score that routes by the skill instead of the theme
# vote. One name-token hit (10) alone stays below the bar; a name hit plus
# any corroborating evidence (a tag, a description word, a curated hint)
# clears it.
SkillRouteThreshold = 12


@dataclass
class ThemeKeywords:
  """Keyword set extracted for one theme from the maestro routing table."""

  Theme: str
  Keywords: set[str] = field(default_factory=set)


@dataclass
class SkillKeywords:
  """Keyword set extracted for one skill from skills.yaml."""

  Theme: str
  Name: str
  Description: str
  Keywords: set[str] = field(default_factory=set)
  NameTokens: set[str] = field(default_factory=set)
  TagTokens: set[str] = field(default_factory=set)


@dataclass
class TestCase:
  """One parsed row of maestro/test-cases.md."""

  Index: int
  Prompt: str
  ExpectedTheme: str
  ExpectedSkill: str


@dataclass
class CaseResult:
  """Outcome of routing one test case through the keyword matcher."""

  Case: TestCase
  ActualTheme: str
  ActualSkill: str
  ThemeScore: int
  SkillScore: int

  @property
  def Passed(self) -> bool:
    """Return True when the actual route matches the expected route."""
    return (
      self.ActualTheme == self.Case.ExpectedTheme
      and self.ActualSkill == self.Case.ExpectedSkill
    )


@dataclass
class MaestroReport:
  """Aggregate outcome of routing every test case."""

  Total: int = 0
  Passed: int = 0
  Failed: int = 0
  Results: list[CaseResult] = field(default_factory=list)

  @property
  def ExitCode(self) -> int:
    """Return 0 only when every case passed; 1 when any case failed; 2 when nothing ran."""
    if (self.Total == 0):
      return 2
    return 0 if (self.Failed == 0) else 1


def MaestroPath() -> Path:
  """Return the absolute path of the maestro orchestrator SKILL.md."""
  return SkillsRoot() / "maestro" / "SKILL.md"


def TestCasesPath() -> Path:
  """Return the absolute path of the maestro routing test cases file."""
  return SkillsRoot() / "maestro" / "test-cases.md"


def ManifestPath() -> Path:
  """Return the absolute path of the skills.yaml manifest."""
  return SkillsRoot() / "skills.yaml"


def TokenVariants(token: str) -> set[str]:
  """
  Expand one token into its morphological variants for tolerant matching.

  Args:
    token (str): The lowercase token to expand.

  Returns:
    set[str]: The token plus conservative suffix-stripped variants
      (plurals, past tense, gerunds, -ization/-ation/-ion nouns). Two
      tokens match when their variant sets intersect, so "tells" matches
      "tell" and "hallucinated" matches "hallucination".
  """
  # Start with the token itself always present.
  variants = {token}
  # Numeric tokens carry no morphology.
  if (any(c.isdigit() for c in token)):
    return variants
  # Plurals: -ies -> -y, -s -> strip (never -ss/-us/-sis/-as; the -sis guard
  # protects analysis/basis while still letting "dois" stem to "doi").
  if (len(token) > 4 and token.endswith("ies")):
    variants.add(token[:-3] + "y")
  if (len(token) > 3 and token.endswith("s") and not token.endswith(("ss", "us", "sis", "as"))):
    variants.add(token[:-1])
  # Past tense: -ied -> -y, -ed -> stem and stem+e.
  if (len(token) > 5 and token.endswith("ied")):
    variants.add(token[:-3] + "y")
  if (len(token) > 6 and token.endswith("ed")):
    variants.add(token[:-2])
    variants.add(token[:-2] + "e")
  # Gerunds: -ing -> stem and stem+e.
  if (len(token) > 6 and token.endswith("ing")):
    variants.add(token[:-3])
    variants.add(token[:-3] + "e")
  # Nouns: -ization -> -ize, -ation -> -ate, -ion -> strip.
  if (len(token) > 10 and token.endswith("ization")):
    variants.add(token[:-7] + "ize")
  if (len(token) > 7 and token.endswith("ation")):
    variants.add(token[:-5] + "e")
  if (len(token) > 9 and token.endswith("ion")):
    variants.add(token[:-3])
  # Abstract nouns: -ity -> adjective (factuality -> factual), -ness -> adjective (groundedness -> grounded).
  if (len(token) > 7 and token.endswith("ity")):
    variants.add(token[:-3])
  if (len(token) > 8 and token.endswith("ness")):
    variants.add(token[:-4])
  # Agent nouns: -er -> stem (tracker -> track, formatter -> format).
  if (len(token) > 5 and token.endswith("er")):
    stem = token[:-2]
    variants.add(stem)
    # Collapse a doubled tail consonant (formatter -> format).
    if (len(stem) > 3 and stem[-1] == stem[-2]):
      variants.add(stem[:-1])
  return variants


def ExpandTokens(tokens: list[str]) -> set[str]:
  """
  Expand a token list into the union of every token's variant set.

  Args:
    tokens (list[str]): The tokens to expand.

  Returns:
    set[str]: Every variant of every token — the lookup side of variant
      matching (a prompt token matches when any of ITS variants lands in
      this set).
  """
  # Union every token's variants into one flat set.
  expanded: set[str] = set()
  for token in tokens:
    expanded.update(TokenVariants(token))
  return expanded


def RawWords(text: str) -> list[str]:
  """
  Split text into lowercase words WITHOUT stopword removal.

  Args:
    text (str): The text to split.

  Returns:
    list[str]: Every alphanumeric word in order — the phrase-matching
      substrate (curated phrases like "passive-voice" match consecutive
      words, stopword-free or not).
  """
  # Split on any non-alphanumeric character and drop empties.
  return [t for t in re.split(r"[^A-Za-z0-9]+", text.lower()) if (t)]


def ArticleVariants(phrase: str) -> list[str]:
  """
  Return the Arabic definite-article variants of a multiword phrase.

  Args:
    phrase (str): The bare-form phrase (e.g. "قيم مفقودة").

  Returns:
    list[str]: The phrase plus the variants with the definite article
      ("ال") attached to the first word, the tail words, or every word —
      so "قيم مفقودة", "القيم مفقودة", "قيم المفقودة", and "القيم المفقودة"
      all match one table entry.
  """
  # Split the phrase into its component words.
  words = phrase.split(" ")
  # The bare form itself always matches.
  variants = {phrase}
  # Every word definite: "القيم المفقودة".
  variants.add(" ".join("ال" + word for word in words))
  # Only the first word definite: "القيم مفقودة".
  variants.add(" ".join(["ال" + words[0]] + words[1:]))
  # Only the tail words definite: "قيم المفقودة".
  variants.add(" ".join([words[0]] + ["ال" + word for word in words[1:]]))
  return list(variants)


def PhraseInPrompt(phrase: str, prompt: str, arabic: bool) -> bool:
  """
  Return True when a non-Latin curated phrase occurs in the raw prompt.

  Args:
    phrase (str): The curated phrase in Arabic or Chinese.
    prompt (str): The raw, un-tokenized prompt.
    arabic (bool): True for Arabic phrases (definite-article variants);
      False for Chinese (plain substring containment).

  Returns:
    bool: True when the phrase (or an article variant) is contained in the
      prompt. The Latin tokenizer splits on non-alphanumeric characters, so
      Arabic and Chinese text produces no tokens — these hints must match
      on the raw string instead.
  """
  # Arabic: test every definite-article variant of the phrase.
  if (arabic):
    return any(variant in prompt for variant in ArticleVariants(phrase))
  # Chinese: a plain substring test carries no morphology.
  return phrase in prompt


def PhraseInWords(phrase: str, words: list[str]) -> bool:
  """
  Return True when a hyphen-joined phrase occurs as consecutive words.

  Args:
    phrase (str): The curated phrase with hyphens between its words
      (e.g. "passive-voice", "optuna", "release-notes").
    Returns:
    bool: True when the phrase's words appear consecutively in ``words``.
      A single-word phrase is a plain membership test. This is what makes
      hyphenated curated keys work at all — the tokenizer never emits a
      token containing a hyphen.
  """
  # Split the phrase into its component words.
  phraseWords = phrase.split("-")
  phraseLength = len(phraseWords)
  # A single-word phrase is a membership test over the whole list.
  if (phraseLength == 1):
    return phraseWords[0] in words
  # Slide a window of the phrase length over the word list.
  for start in range(len(words) - phraseLength + 1):
    if (words[start:start + phraseLength] == phraseWords):
      return True
  return False


def Tokenize(text: str) -> list[str]:
  """
  Tokenize a free-text string into lowercase alphanumeric tokens.

  Args:
    text (str): The text to tokenize.

  Returns:
    list[str]: Lowercase tokens (words and numeric runs) in the order
      they appear, with stopwords removed. Numbers stay because they are
      often the distinctive content of a task ("write 3.14 not 3.141592").
  """
  # Split on any non-alphanumeric character to get raw tokens.
  rawTokens = re.split(r"[^A-Za-z0-9]+", text.lower())
  # Filter out empty tokens and stopwords.
  return [t for t in rawTokens if (t and t not in Stopwords)]


def ParseRoutingTable(text: str) -> list[ThemeKeywords]:
  """
  Parse the theme routing table from maestro/SKILL.md.

  Args:
    text (str): The full text of maestro/SKILL.md.

  Returns:
    list[ThemeKeywords]: One entry per theme, with its keyword set.
  """
  themes: list[ThemeKeywords] = []
  # Walk every table row matching the routing-table pattern.
  for match in RoutingRowPattern.finditer(text):
    # Extract the theme folder name (strip the trailing slash).
    themeName = match.group(1).rstrip("/").strip()
    # Extract the "Use When The Task Involves..." description.
    description = match.group(2).strip()
    # Tokenize the description into keywords, expanded for variant matching.
    keywords = ExpandTokens(Tokenize(description))
    # Always include the theme name's own tokens as keywords.
    keywords.update(ExpandTokens(Tokenize(themeName)))
    themes.append(ThemeKeywords(Theme=themeName, Keywords=keywords))
  return themes


def ParseTestCases(text: str) -> list[TestCase]:
  """
  Parse the test-cases.md markdown table into TestCase objects.

  Args:
    text (str): The full text of maestro/test-cases.md.

  Returns:
    list[TestCase]: Every test case in the order it appears.
  """
  cases: list[TestCase] = []
  # Walk every table row matching the test-case pattern.
  for match in TestCaseRowPattern.finditer(text):
    index = int(match.group(1))
    prompt = match.group(2)
    expectedTheme = match.group(3).strip()
    expectedSkill = match.group(4).strip()
    cases.append(
      TestCase(
        Index=index,
        Prompt=prompt,
        ExpectedTheme=expectedTheme,
        ExpectedSkill=expectedSkill,
      )
    )
  return cases


def LoadSkills(manifestPath: Path) -> list[SkillKeywords]:
  """
  Load every skill from skills.yaml and extract its keyword set.

  Args:
    manifestPath (Path): The path to skills.yaml.

  Returns:
    list[SkillKeywords]: One entry per skill, with its keyword set.
  """
  # Read and parse the YAML manifest.
  with manifestPath.open("r", encoding="utf-8") as handle:
    data = yaml.safe_load(handle)
  skills: list[SkillKeywords] = []
  # Walk every theme and every skill inside it.
  for theme in data.get("Themes", []) or []:
    themeName = str(theme.get("Name", "") or "")
    for skill in theme.get("Skills", []) or []:
      name = str(skill.get("Name", "") or "")
      description = str(skill.get("Description", "") or "")
      tags = skill.get("Tags", []) or []
      # The skill-name tokens are the strongest routing signal.
      nameTokens = ExpandTokens(Tokenize(name))
      # Tag tokens are the second strongest signal.
      tagTokens = ExpandTokens([t for tag in tags for t in Tokenize(str(tag))])
      # The full keyword set covers name + description + every tag.
      keywords = ExpandTokens(Tokenize(name))
      keywords.update(ExpandTokens(Tokenize(description)))
      for tag in tags:
        keywords.update(ExpandTokens(Tokenize(str(tag))))
      keywords.update(tagTokens)
      keywords.update(nameTokens)
      skills.append(
        SkillKeywords(
          Theme=themeName,
          Name=name,
          Description=description,
          Keywords=keywords,
          NameTokens=nameTokens,
          TagTokens=tagTokens,
        )
      )
  return skills


def ScoreTheme(promptTokens: list[str], rawWordsList: list[str], theme: ThemeKeywords) -> int:
  """
  Score one theme by keyword overlaps and curated boosts.

  Args:
    promptTokens (list[str]): Tokenized prompt.
    rawWordsList (list[str]): Stopword-free-order raw words of the prompt
      (the phrase-matching substrate).
    theme (ThemeKeywords): The theme to score.

  Returns:
    int: The weighted score for this theme.
  """
  # Count the overlap between every prompt-token variant and the theme's
  # expanded keyword set.
  baseScore = 0
  for token in promptTokens:
    if (TokenVariants(token) & theme.Keywords):
      baseScore += 1
  # Boost: a prompt token matching a hyphen-split part of the theme's own
  # folder name (+5). Matching PARTS (not substrings) is the fix — the old
  # substring test let "learning" boost teaching-pedagogy for every
  # machine-learning prompt.
  themeNameParts = set(theme.Theme.split("-"))
  for token in promptTokens:
    if (TokenVariants(token) & themeNameParts):
      baseScore += 5
  # Boost: curated phrases mapped to this theme (+10 each).
  for phrase, mappedTheme in CuratedKeywordThemes.items():
    if (mappedTheme == theme.Theme and PhraseInWords(phrase, rawWordsList)):
      baseScore += 10
  return baseScore


def ScoreSkill(prompt: str, promptTokens: list[str], rawWordsList: list[str], skill: SkillKeywords) -> int:
  """
  Score one skill by weighted keyword overlaps with the prompt tokens.

  Args:
    prompt (str): The raw prompt (for the non-Latin phrase hints).
    promptTokens (list[str]): Tokenized prompt.
    rawWordsList (list[str]): Raw words of the prompt for phrase matching.
    skill (SkillKeywords): The skill to score.

  Returns:
    int: The weighted score — name-token hits count 10x, tag-token hits
      4x, description hits 1x, and a curated distinctive-phrase hint 15x.
  """
  score = 0
  # Walk every prompt token once, awarding per-field weights.
  for token in promptTokens:
    variants = TokenVariants(token)
    if (variants & skill.NameTokens):
      score += 10
    elif (variants & skill.TagTokens):
      score += 4
    elif (variants & skill.Keywords):
      score += 1
  # Curated distinctive-phrase hint: a strong push toward ONE skill.
  for phrase, skillName in CuratedSkillHints.items():
    if (skillName == skill.Name and PhraseInWords(phrase, rawWordsList)):
      score += 15
  # Arabic distinctive-phrase hints (substring on the raw prompt).
  for phrase, skillName in CuratedSkillHintsAr.items():
    if (skillName == skill.Name and PhraseInPrompt(phrase, prompt, True)):
      score += 15
  # Chinese distinctive-phrase hints (substring on the raw prompt).
  for phrase, skillName in CuratedSkillHintsZh.items():
    if (skillName == skill.Name and PhraseInPrompt(phrase, prompt, False)):
      score += 15
  return score


def RoutePrompt(
  prompt: str,
  themes: list[ThemeKeywords],
  skills: list[SkillKeywords],
) -> tuple[str, str, int, int]:
  """
  Route one prompt through the keyword-matcher simulation.

  Args:
    prompt (str): The user prompt.
    themes (list[ThemeKeywords]): Every theme's keyword set.
    skills (list[SkillKeywords]): Every skill's keyword set.

  Returns:
    tuple[str, str, int, int]: A (theme, skill, themeScore, skillScore)
      quadruple. When the best GLOBAL skill clears SkillRouteThreshold,
      the theme follows the skill (a distinctive skill hit outranks the
      theme keyword vote); otherwise the best theme wins and the best
      skill inside that theme is returned.
  """
  # Tokenize the prompt once (stemmed view + raw-words view).
  promptTokens = Tokenize(prompt)
  rawWordsList = RawWords(prompt)
  # Score every theme and pick the highest.
  bestTheme = ""
  bestThemeScore = -1
  for theme in themes:
    score = ScoreTheme(promptTokens, rawWordsList, theme)
    # Prefer the higher score, breaking ties alphabetically for stability.
    if (score > bestThemeScore or (score == bestThemeScore and theme.Theme < bestTheme)):
      bestTheme = theme.Theme
      bestThemeScore = score
  # Score every skill GLOBALLY (across all themes) and pick the highest.
  bestSkill = ""
  bestSkillTheme = ""
  bestSkillScore = -1
  for skill in skills:
    score = ScoreSkill(prompt, promptTokens, rawWordsList, skill)
    # Prefer the higher score, breaking ties alphabetically for stability.
    if (score > bestSkillScore or (score == bestSkillScore and skill.Name < bestSkill)):
      bestSkill = skill.Name
      bestSkillTheme = skill.Theme
      bestSkillScore = score
  # A distinctive global skill hit outranks the theme keyword vote.
  if (bestSkillScore >= SkillRouteThreshold):
    return bestSkillTheme, bestSkill, bestThemeScore, bestSkillScore
  # Otherwise fall back to the theme-first route: best skill in best theme.
  themeBestSkill = ""
  themeBestScore = -1
  for skill in skills:
    # Skip skills that are not in the winning theme.
    if (skill.Theme != bestTheme):
      continue
    score = ScoreSkill(prompt, promptTokens, rawWordsList, skill)
    # Prefer the higher score, breaking ties alphabetically for stability.
    if (score > themeBestScore or (score == themeBestScore and skill.Name < themeBestSkill)):
      themeBestSkill = skill.Name
      themeBestScore = score
  return bestTheme, themeBestSkill, bestThemeScore, themeBestScore


def RunSuite(
  cases: list[TestCase],
  themes: list[ThemeKeywords],
  skills: list[SkillKeywords],
) -> MaestroReport:
  """
  Route every test case through the keyword matcher and report results.

  Args:
    cases (list[TestCase]): Every parsed test case.
    themes (list[ThemeKeywords]): Every theme's keyword set.
    skills (list[SkillKeywords]): Every skill's keyword set.

  Returns:
    MaestroReport: The aggregate report across every case.
  """
  report = MaestroReport()
  # Walk every test case and route it through the simulation.
  for case in cases:
    theme, skill, themeScore, skillScore = RoutePrompt(case.Prompt, themes, skills)
    # Build the case result.
    result = CaseResult(
      Case=case,
      ActualTheme=theme,
      ActualSkill=skill,
      ThemeScore=themeScore,
      SkillScore=skillScore,
    )
    # Update the report totals.
    report.Total += 1
    if (result.Passed):
      report.Passed += 1
    else:
      report.Failed += 1
    report.Results.append(result)
  return report


def RenderSummary(report: MaestroReport, verbose: bool = False) -> None:
  """
  Print a summary table of the maestro routing report.

  Args:
    report (MaestroReport): The aggregate report.
    verbose (bool): When True, print every case (not just failures).
  """
  # Print the headline totals.
  console.print(
    f"[bold]Maestro routing: {report.Passed}/{report.Total} cases passed, "
    f"{report.Failed} failed[/bold]"
  )
  # Build a per-case summary table.
  table = Table(show_lines=False)
  table.add_column("#", style="white", justify="right")
  table.add_column("Prompt", style="cyan", overflow="fold")
  table.add_column("Expected", style="green")
  table.add_column("Actual", style="yellow")
  table.add_column("Status", style="white")
  for result in report.Results:
    # Skip passed cases in the default table when not verbose.
    if (result.Passed and not verbose):
      continue
    # Truncate the prompt for terminal display.
    prompt = result.Case.Prompt
    if (len(prompt) > 60):
      prompt = prompt[:57] + "..."
    # Render the expected and actual routes compactly.
    expected = f"{result.Case.ExpectedTheme}/{result.Case.ExpectedSkill}"
    actual = f"{result.ActualTheme}/{result.ActualSkill}"
    # Render the status as pass/fail with color.
    status = "[green]pass[/green]" if (result.Passed) else "[red]fail[/red]"
    table.add_row(str(result.Case.Index), prompt, expected, actual, status)
  console.print(table)


def ParseArgs(argv: list[str] | None = None) -> argparse.Namespace:
  """
  Parse the command-line arguments.

  Args:
    argv (list[str] | None): Optional argv override (for tests).

  Returns:
    argparse.Namespace: The parsed arguments.
  """
  parser = argparse.ArgumentParser(
    description="Run the maestro routing regression suite against the keyword-matcher simulation.",
  )
  # Optional single-case filter.
  parser.add_argument(
    "--case",
    type=int,
    default=None,
    help="Run only the case with this number (1-indexed).",
  )
  # Verbose flag to print every case, not just failures.
  parser.add_argument(
    "--verbose",
    action="store_true",
    help="Print every case, not just failures.",
  )
  return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
  """
  Main entry point for the TestMaestro script.

  Args:
    argv (list[str] | None): Optional argv override (for tests).

  Returns:
    int: The process exit code (0 on success, non-zero when any case
      failed).
  """
  args = ParseArgs(argv)
  # Read maestro/SKILL.md and parse the routing table.
  maestroText = MaestroPath().read_text(encoding="utf-8")
  themes = ParseRoutingTable(maestroText)
  # Bail out with a clear error when the routing table failed to parse.
  if (not themes):
    console.print("[red]error:[/red] could not parse theme routing table from maestro/SKILL.md")
    return 2
  # Read maestro/test-cases.md and parse the test cases.
  testCasesText = TestCasesPath().read_text(encoding="utf-8")
  cases = ParseTestCases(testCasesText)
  # Bail out with a clear error when no test cases were parsed.
  if (not cases):
    console.print("[red]error:[/red] could not parse any test cases from maestro/test-cases.md")
    return 2
  # Apply the optional single-case filter.
  if (args.case is not None):
    cases = [c for c in cases if (c.Index == args.case)]
    if (not cases):
      console.print(f"[red]error:[/red] no test case with number {args.case}")
      return 2
  # Load every skill from skills.yaml for the skill-level keyword match.
  skills = LoadSkills(ManifestPath())
  # Bail out with a clear error when no skills were loaded.
  if (not skills):
    console.print("[red]error:[/red] could not load any skills from skills.yaml")
    return 2
  # Run the routing simulation across every case.
  report = RunSuite(cases, themes, skills)
  # Print the summary table to the console.
  RenderSummary(report, verbose=args.verbose)
  # Exit non-zero when any case failed.
  return report.ExitCode


if (__name__ == "__main__"):
  # Propagate the exit code to the shell.
  sys.exit(main())
