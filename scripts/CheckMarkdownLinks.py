#!/usr/bin/env python3
"""
Verify every relative link and image reference in the documentation set.

Scans README.md and every Markdown file under docs/ for relative links
(`](path)`, `](path#anchor)`, and image refs) and verifies the target
file exists in the tree. External URLs are out of scope here (that is
CheckLinks.py over the skills). Exits non-zero when any relative target
is missing.

CLI:
  python scripts/CheckMarkdownLinks.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _SkillLib import SkillsRoot

# Pattern matching a Markdown link target: [text](target).
LinkPattern = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
# Pattern matching a Markdown image reference: ![alt](target).
ImagePattern = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
# Protocol and anchor prefixes that are never file targets.
NonFilePrefixes = ("http://", "https://", "mailto:", "#", "data:")


def CheckFile(mdPath: Path, root: Path) -> list[str]:
  """
  Check every relative link in one Markdown file.

  Args:
    mdPath (Path): The Markdown file to scan.
    root (Path): The repository root.

  Returns:
    list[str]: Failure descriptions (empty when the file is clean).
  """
  # Collect failures for this file.
  failures = []
  text = mdPath.read_text(encoding="utf-8")
  # Strip fenced code blocks so example links are not checked.
  unfencedLines = []
  insideFence = False
  for line in text.splitlines():
    if (line.lstrip().startswith("```")):
      insideFence = (not insideFence)
      continue
    if (not insideFence):
      unfencedLines.append(line)
  unfenced = "\n".join(unfencedLines)
  # Walk every link and image target.
  targets = [m for m in (LinkPattern.findall(unfenced) + ImagePattern.findall(unfenced))]
  for target in targets:
    # Skip external and anchor-only targets.
    if (target.startswith(NonFilePrefixes)):
      continue
    # Strip the anchor fragment and query string.
    pathPart = target.split("#")[0].split("?")[0]
    # Skip empty targets after stripping.
    if (not pathPart):
      continue
    # Resolve relative to the Markdown file's directory.
    resolved = (mdPath.parent / pathPart).resolve()
    if (not resolved.exists()):
      failures.append(f"{mdPath.relative_to(root)}: broken link '{target}'")
  return failures


def Main(argv: list[str] | None = None) -> int:
  """
  Entry point for the documentation link checker.

  Args:
    argv (list[str] | None): Optional argv override for tests.

  Returns:
    int: 0 when every relative link resolves, 1 otherwise.
  """
  # Scan the README and every docs Markdown file.
  root = SkillsRoot()
  files = [root / "README.md"] + sorted((root / "docs").glob("*.md"))
  failures = []
  scanned = 0
  for mdPath in files:
    if (not mdPath.is_file()):
      continue
    scanned += 1
    failures.extend(CheckFile(mdPath, root))
  # Report the outcome.
  if (failures):
    print(f"DOCS LINK CHECK: FAIL ({len(failures)} broken link(s) across {scanned} files)")
    for failure in failures:
      print(f"  - {failure}")
    return 1
  print(f"DOCS LINK CHECK: PASS ({scanned} files, all relative links resolve)")
  return 0


if (__name__ == "__main__"):
  # Propagate the exit code to the shell.
  sys.exit(Main())
