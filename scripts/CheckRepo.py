#!/usr/bin/env python3
"""
SkillStack repository governance check.

The machine gate that runs in CI and before every release: required files
present, YAML files parse, versions agree across every surface, skill
counts match the actual tree, frontmatter names match folders, and no
session residue or forbidden artifacts ship. Exits non-zero with a
per-check failure list on any violation.

Checks:
  1. Required root files and directories exist.
  2. ``CITATION.cff`` and every ``.github/workflows/*.yml`` parse as YAML.
  3. The version agrees across ``CITATION.cff``, ``mcp-server/package.json``,
     and the generated site data (``site/assets/site.json``).
  4. The skill/theme counts in the manifest match the real tree and the
     counts claimed in the README badge, the maestro frontmatter, and the
     CITATION abstract.
  5. Every skill's frontmatter ``name`` equals its folder name.
  6. No bytecode, caches, archives, audit logs, export trees, or session
     scaffolding (``AGENTS.md``, ``UPDATES.md``) ship in the tree.
  7. No placeholder markers (TODO, FIXME, XXX, TBD) in governance files.
  8. No banned product names appear anywhere in the tree.
  9. No file references the private verification report.

CLI:
  python scripts/CheckRepo.py
  python scripts/CheckRepo.py --root <path>
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

try:
  import yaml
except ImportError:
  sys.stderr.write("pyyaml is required to run CheckRepo.py.\nInstall it with:  pip install pyyaml\n")
  sys.exit(2)

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _SkillLib import IterateSkills, SkillsRoot

# Required root files for the published repository.
RequiredFiles = [
  "README.md", "CHANGELOG.md", "KNOWN-ISSUES.md", "CONTRIBUTING.md",
  "CODE_OF_CONDUCT.md", "SECURITY.md", "DISCLAIMER.md", "IP_NOTICE.md",
  "ATTRIBUTION.md", "FEATURE-MATRIX.md", "NOTICE", "LICENSE", "CITATION.cff",
  "FUNDING.yml", ".gitignore", ".readthedocs.yaml", "skills.yaml",
  "Makefile", "justfile", "requirements-scripts.txt",
]

# Required directories for the published repository.
RequiredDirs = ["docs", "scripts", "site", "maestro", "mcp-server", ".github/workflows"]

# The 25 SkillStack-owned theme folders (the manifest scope). The first 14
# are the founding themes; the 11 that follow joined in v0.3.0.
SkillStackThemes = {
  "academic-research", "style-integrity", "ml-engineering", "data-engineering",
  "visualization", "writing-citation", "ai-text", "ai-output-judgement",
  "project-tooling", "prompt-engineering", "ethics-compliance", "devops",
  "teaching-pedagogy", "data-storytelling",
  "ai-security-compliance", "llmops-production", "agentic-workflows",
  "cloud-data-architecture", "software-testing-qa", "business-intelligence",
  "frontend-ui-ux", "healthcare-ai-compliance", "fintech-ai-security",
  "robotics-automation", "legal-tech-ai",
}

# Files whose presence in the tree is a shipping defect.
ForbiddenArtifacts = [
  "AGENTS.md", "UPDATES.md", "VERIFICATION_REPORT.md", ".audit-log.jsonl",
  "skills.yaml.next", "output_chart.svg", "dev.log",
]

# Placeholder markers that must never appear in the governance set.
PlaceholderMarkers = ["TODO", "FIXME", "XXX", "TBD", "lorem ipsum", "[Insert ", "【"]

# Files scanned for placeholder markers.
GovernanceFiles = [
  "README.md", "CHANGELOG.md", "KNOWN-ISSUES.md", "CONTRIBUTING.md",
  "CODE_OF_CONDUCT.md", "SECURITY.md", "DISCLAIMER.md", "IP_NOTICE.md",
  "ATTRIBUTION.md", "FEATURE-MATRIX.md", "NOTICE",
]

# Strings that must never appear in any shipped file (cross-product contamination).
BannedStrings = ["Praxam", "PRAXAM", "VERIFICATION_REPORT"]

# Binary or generated extensions skipped by the text scan.
SkippedSuffixes = {".png", ".ico", ".jpg", ".jpeg", ".webp", ".zip", ".pyc", ".woff", ".woff2", ".lock", ".svg"}


def Failures() -> list[str]:
  """Return the module-level failure collector (created on first call)."""
  # The list is created once and appended to by every check.
  global _Failures
  if ("_Failures" not in globals()):
    _Failures = []
  return _Failures


def Check(condition: bool, message: str) -> None:
  """
  Record a failure when the condition is false.

  Args:
    condition (bool): The check result.
    message (str): The human-readable failure description.
  """
  # Append the message only when the check fails.
  if (not condition):
    Failures().append(message)


def CheckRequiredPaths(root: Path) -> None:
  """
  Verify every required file and directory exists.

  Args:
    root (Path): The repository root.
  """
  # Walk the required file list.
  for name in RequiredFiles:
    Check((root / name).is_file(), f"missing required file: {name}")
  # Walk the required directory list.
  for name in RequiredDirs:
    Check((root / name).is_dir(), f"missing required directory: {name}")


def CheckYamlParses(root: Path) -> None:
  """
  Verify CITATION.cff and every workflow parse as YAML.

  Args:
    root (Path): The repository root.
  """
  # Parse the citation file.
  cffPath = root / "CITATION.cff"
  if (cffPath.is_file()):
    try:
      yaml.safe_load(cffPath.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
      Check(False, f"CITATION.cff does not parse as YAML: {exc}")
  # Parse every workflow file.
  workflowsDir = root / ".github" / "workflows"
  if (workflowsDir.is_dir()):
    for wf in sorted(workflowsDir.glob("*.yml")):
      try:
        yaml.safe_load(wf.read_text(encoding="utf-8"))
      except yaml.YAMLError as exc:
        Check(False, f"{wf.name} does not parse as YAML: {exc}")


def ReadVersion(root: Path) -> str:
  """
  Read the single-source version from CITATION.cff.

  Args:
    root (Path): The repository root.

  Returns:
    str: The version string, or an empty string when unreadable.
  """
  # Parse and return the version field.
  try:
    data = yaml.safe_load((root / "CITATION.cff").read_text(encoding="utf-8"))
    return str(data.get("version", "") or "")
  except Exception:
    return ""


def CheckVersionAgreement(root: Path) -> None:
  """
  Verify the version agrees across CITATION.cff, package.json, and the site data.

  Args:
    root (Path): The repository root.
  """
  # The citation file is the single editable source.
  version = ReadVersion(root)
  Check(bool(version), "CITATION.cff has no version field")
  # The MCP server package manifest must agree.
  pkgPath = root / "mcp-server" / "package.json"
  if (pkgPath.is_file()):
    try:
      pkg = json.loads(pkgPath.read_text(encoding="utf-8"))
      Check(str(pkg.get("version", "")) == version, f"mcp-server/package.json version {pkg.get('version')} != CITATION.cff version {version}")
    except json.JSONDecodeError as exc:
      Check(False, f"mcp-server/package.json does not parse: {exc}")
  # The generated site data must carry the same version stamp.
  sitePath = root / "site" / "assets" / "site.json"
  if (sitePath.is_file()):
    try:
      site = json.loads(sitePath.read_text(encoding="utf-8"))
      Check(str(site.get("Version", "")) == version, f"site/assets/site.json Version {site.get('Version')} != CITATION.cff version {version}")
    except json.JSONDecodeError as exc:
      Check(False, f"site/assets/site.json does not parse: {exc}")
  else:
    Check(False, "site/assets/site.json is missing (run scripts/GenerateSiteIndex.py)")


def CountTreeSkills(root: Path) -> tuple[int, int]:
  """
  Count the themed skills and themes actually present in the tree.

  Args:
    root (Path): The repository root.

  Returns:
    tuple[int, int]: A ("SkillCount", "ThemeCount") pair scoped to the
      SkillStack-owned themes, excluding the maestro.
  """
  # Count skills and themes from the walker.
  skillCount = 0
  themes: set[str] = set()
  for doc in IterateSkills(root):
    # The maestro is the orchestrator, not a themed skill.
    if (doc.Theme == "maestro" or doc.Theme not in SkillStackThemes):
      continue
    skillCount += 1
    themes.add(doc.Theme)
  return skillCount, len(themes)


def CheckCounts(root: Path, skillCount: int, themeCount: int) -> None:
  """
  Verify every claimed count matches the counted tree.

  Args:
    root (Path): The repository root.
    skillCount (int): The counted themed skills.
    themeCount (int): The counted themes.
  """
  # The manifest totals must match the tree.
  try:
    data = yaml.safe_load((root / "skills.yaml").read_text(encoding="utf-8"))
    Check(int(data.get("TotalSkills", -1)) == skillCount, f"skills.yaml TotalSkills {data.get('TotalSkills')} != tree count {skillCount}")
    Check(int(data.get("TotalThemes", -1)) == themeCount, f"skills.yaml TotalThemes {data.get('TotalThemes')} != tree count {themeCount}")
  except Exception as exc:
    Check(False, f"skills.yaml does not parse: {exc}")
  # The README badge must carry the counted skill total.
  readme = (root / "README.md").read_text(encoding="utf-8") if ((root / "README.md").is_file()) else ""
  Check(f"Skills-{skillCount}-blue" in readme, f"README badge does not say Skills-{skillCount}")
  # The maestro frontmatter must carry the counted skill total.
  maestro = (root / "maestro" / "SKILL.md").read_text(encoding="utf-8") if ((root / "maestro" / "SKILL.md").is_file()) else ""
  Check(f"skill_count: {skillCount}" in maestro, f"maestro/SKILL.md does not say skill_count: {skillCount}")
  # The maestro description must carry the counted skill total.
  Check(f"{skillCount}-skill composable toolkit" in maestro, f"maestro/SKILL.md description does not say {skillCount}-skill")
  # The CITATION abstract must carry the counted totals (parsed, so YAML
  # line wrapping cannot hide the phrase from the check).
  citation = (root / "CITATION.cff").read_text(encoding="utf-8") if ((root / "CITATION.cff").is_file()) else ""
  try:
    citationData = yaml.safe_load(citation)
    abstract = str(citationData.get("abstract", "") or "")
  except yaml.YAMLError:
    abstract = ""
  Check(f"library of {skillCount} skills" in abstract, f"CITATION.cff abstract does not say library of {skillCount} skills")
  Check(f"{themeCount} independent theme folders" in abstract, f"CITATION.cff abstract does not say {themeCount} theme folders")


def CheckFrontmatterNames(root: Path) -> None:
  """
  Verify every skill's frontmatter name equals its folder name.

  Args:
    root (Path): The repository root.
  """
  # Walk every themed skill and compare name against folder.
  for doc in IterateSkills(root):
    if (doc.Theme not in SkillStackThemes):
      continue
    folderName = doc.SkillPath.parent.name
    Check(doc.Name == folderName, f"frontmatter name '{doc.Name}' != folder '{folderName}' ({doc.SkillPath})")


def CheckNoArtifacts(root: Path) -> None:
  """
  Verify no archives or session residue ship in the tree.

  Interpreter caches (``__pycache__/``) are runtime state, not shipped
  content: git ignores them, every archive excludes them, and the gate
  scripts themselves create them while running (CI's compileall step
  populates the tree before this check). A cache directory is therefore
  tolerated; a stray compiled file OUTSIDE a cache directory is still a
  shipping defect.

  Args:
    root (Path): The repository root.
  """
  # Walk the whole tree for forbidden files and directories.
  for path in sorted(root.rglob("*")):
    rel = path.relative_to(root).as_posix()
    parts = path.relative_to(root).parts
    # Skip the node_modules tree of the MCP server (never shipped, never scanned).
    if (rel.startswith("mcp-server/node_modules")):
      continue
    # Skip interpreter cache directories (runtime state, never shipped content).
    if ("__pycache__" in parts):
      continue
    # Forbidden named artifacts.
    if (path.is_file() and path.name in ForbiddenArtifacts):
      Check(False, f"forbidden artifact ships in the tree: {rel}")
    # Stray bytecode outside a cache directory anywhere.
    if (path.is_file() and path.suffix in {".pyc", ".pyo"}):
      Check(False, f"bytecode artifact ships in the tree: {rel}")
    # Archives anywhere.
    if (path.suffix in {".zip", ".tar.gz", ".tgz"} and path.is_file()):
      Check(False, f"archive ships in the tree: {rel}")
    # Export and build trees.
    if (path.is_dir() and path.name in {"export", "_build"} and "docs" in rel.split("/")):
      Check(False, f"generated build tree ships: {rel}")
    # macOS noise.
    if (path.name == ".DS_Store"):
      Check(False, f"OS noise ships in the tree: {rel}")


def CheckPlaceholders(root: Path) -> None:
  """
  Verify governance files carry no placeholder markers.

  Args:
    root (Path): The repository root.
  """
  # Scan each governance file for each marker.
  for name in GovernanceFiles:
    p = root / name
    if (not p.is_file()):
      continue
    text = p.read_text(encoding="utf-8")
    for marker in PlaceholderMarkers:
      Check(marker not in text, f"placeholder marker '{marker}' in {name}")


def CheckNoBannedStrings(root: Path) -> None:
  """
  Verify no banned product names or private report references appear anywhere.

  Args:
    root (Path): The repository root.
  """
  # Walk every text file and scan for banned strings.
  for path in sorted(root.rglob("*")):
    if (not path.is_file()):
      continue
    rel = path.relative_to(root).as_posix()
    # Skip vendored trees, binaries, the node_modules install, and this
    # checker itself (its own BannedStrings table must name the strings).
    if (rel.startswith("mcp-server/node_modules") or path.suffix in SkippedSuffixes or rel == "scripts/CheckRepo.py"):
      continue
    try:
      text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
      continue
    for banned in BannedStrings:
      Check(banned not in text, f"banned string '{banned}' appears in {rel}")


def Main(argv: list[str] | None = None) -> int:
  """
  Entry point for the repository governance check.

  Args:
    argv (list[str] | None): Optional argv override for tests.

  Returns:
    int: 0 when every check passes, 1 otherwise.
  """
  # Parse arguments and resolve the repository root.
  parser = argparse.ArgumentParser(description="Run the SkillStack repository governance checks.")
  parser.add_argument("--root", default=str(SkillsRoot()), help="Path to the repository root (default: auto-detected).")
  args = parser.parse_args(argv)
  root = Path(args.root).resolve()
  # Run every check in order.
  CheckRequiredPaths(root)
  CheckYamlParses(root)
  CheckVersionAgreement(root)
  skillCount, themeCount = CountTreeSkills(root)
  CheckCounts(root, skillCount, themeCount)
  CheckFrontmatterNames(root)
  CheckNoArtifacts(root)
  CheckPlaceholders(root)
  CheckNoBannedStrings(root)
  # Report the outcome.
  if (Failures()):
    print(f"GOVERNANCE CHECK: FAIL ({len(Failures())} violation(s))")
    for failure in Failures():
      print(f"  - {failure}")
    return 1
  print(f"GOVERNANCE CHECK: PASS (skills={skillCount}, themes={themeCount}, version={ReadVersion(root)})")
  return 0


if (__name__ == "__main__"):
  # Propagate the exit code to the shell.
  sys.exit(Main())
