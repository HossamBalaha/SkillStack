#!/usr/bin/env python3
"""
Generate the SkillStack health dashboard.

Produces docs/health.html with a per-skill card showing:

  * name, theme, line count
  * has-examples (yes/no)
  * has-references (yes/no)

The report is DETERMINISTIC: no wall-clock values and no per-file mtimes
are embedded, so regenerating against an unchanged tree reproduces the
file byte for byte. That is what makes ``--check`` possible: the shipped
dashboard can be verified as fresh (byte-identical to what the generator
would produce now) instead of drifting silently after hand edits.

Styling is provided by embedded CSS; no external dependencies are required.
There is exactly ONE renderer (plain string formatting): a jinja2 path was
removed so the output can never depend on which optional packages happen
to be installed in the environment.

CLI:
  python scripts/SkillHealth.py
  python scripts/SkillHealth.py --check
"""

from __future__ import annotations

import argparse
import html
import sys
from dataclasses import dataclass
from pathlib import Path
from rich.console import Console

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _SkillLib import (
  EnsureDir,
  IterateSkills,
  MinLineCount,
  SkillsRoot,
)


@dataclass
class HealthCard:
  """One card in the health dashboard."""

  Theme: str
  Name: str
  LineCount: int
  HasExamples: bool
  HasReferences: bool
  UnderMinLines: bool


def ReadFooterStamp(rootPath: Path) -> str:
  """
  Build the deterministic footer stamp from CITATION.cff.

  Args:
    rootPath (Path): The repository root (holding CITATION.cff).

  Returns:
    str: A note like "from the skillstack 0.2.0 tree (released 2026-12-23)".
      Falls back to "from the live tree" when the citation file is absent
      or unreadable. Never a wall-clock value — the dashboard must stay
      byte-identical across regenerations of the same tree.
  """
  # Read the citation file and pull the version and release date.
  cffPath = rootPath / "CITATION.cff"
  if (not cffPath.is_file()):
    return "from the live tree"
  try:
    import re
    text = cffPath.read_text(encoding="utf-8")
    version = re.search(r'^version:\s*"?([0-9][0-9.]*)"?', text, re.MULTILINE)
    released = re.search(r'^date-released:\s*"?([0-9]{4}-[0-9]{2}-[0-9]{2})"?', text, re.MULTILINE)
    if (version and released):
      return f"from the skillstack {version.group(1)} tree (released {released.group(1)})"
    if (version):
      return f"from the skillstack {version.group(1)} tree"
  except OSError:
    pass
  return "from the live tree"


def BuildCards(rootPath: Path) -> list[HealthCard]:
  """
  Build one HealthCard per skill, sorted by theme then name.

  Args:
    rootPath (Path): The skills repository root.

  Returns:
    list[HealthCard]: Cards sorted by theme then name.
  """
  cards = []
  for doc in IterateSkills(rootPath):
    cards.append(HealthCard(
      Theme=doc.Theme,
      Name=doc.Name or doc.SkillPath.parent.name,
      LineCount=doc.LineCount,
      HasExamples=doc.HasExamples,
      HasReferences=doc.HasReferences,
      UnderMinLines=(doc.LineCount < MinLineCount),
    ))
  # Sort cards by theme then name for stable dashboard layout.
  cards.sort(key=lambda c: (c.Theme, c.Name))
  return cards


# Embedded CSS for the dashboard, kept inline to avoid external dependencies.
EmbeddedCss = """
* { box-sizing: border-box; }
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  margin: 0;
  padding: 2rem;
  background: #f7f8fa;
  color: #1f2933;
}
header {
  margin-bottom: 1.5rem;
}
header h1 {
  margin: 0 0 0.25rem 0;
  font-size: 1.75rem;
}
header p {
  margin: 0;
  color: #52606d;
}
.theme-block {
  margin-bottom: 2rem;
}
.theme-block h2 {
  border-bottom: 2px solid #cbd2d9;
  padding-bottom: 0.25rem;
  font-size: 1.25rem;
  color: #243b53;
}
.cards {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 0.75rem;
}
.card {
  background: #ffffff;
  border: 1px solid #e4e7eb;
  border-radius: 8px;
  padding: 0.75rem 1rem;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.04);
}
.card h3 {
  margin: 0 0 0.5rem 0;
  font-size: 1rem;
  color: #1f2933;
}
.card .row {
  display: flex;
  justify-content: space-between;
  font-size: 0.85rem;
  margin: 0.15rem 0;
}
.card .row .label { color: #52606d; }
.card .row .value { color: #1f2933; font-weight: 600; }
.card .badge {
  display: inline-block;
  padding: 0.05rem 0.4rem;
  border-radius: 4px;
  font-size: 0.7rem;
  font-weight: 600;
  text-transform: uppercase;
  margin-left: 0.25rem;
}
.badge.ok { background: #c8f0d4; color: #1c6332; }
.badge.no { background: #ffd6d6; color: #8d1f1f; }
.badge.warn { background: #fff1c8; color: #6b4f00; }
"""


def RenderWithString(cards: list[HealthCard], footerNote: str) -> str:
  """
  Render the dashboard HTML (the single deterministic renderer).

  Args:
    cards (list[HealthCard]): Cards to render.
    footerNote (str): Deterministic stamp for the generated-from footer.

  Returns:
    str: HTML document string.
  """
  # Group cards by theme for sectioned rendering.
  byTheme: dict[str, list[HealthCard]] = {}
  for card in cards:
    byTheme.setdefault(card.Theme, []).append(card)
  themes = sorted(byTheme.keys())
  parts = []
  # Open the HTML document with the embedded CSS.
  parts.append("<!DOCTYPE html>")
  parts.append("<html lang=\"en\">")
  parts.append("<head>")
  parts.append("<meta charset=\"utf-8\">")
  parts.append("<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">")
  parts.append("<title>SkillStack Health Dashboard</title>")
  parts.append("<style>")
  parts.append(EmbeddedCss)
  parts.append("</style>")
  parts.append("</head>")
  parts.append("<body>")
  parts.append("<header>")
  parts.append("<h1>SkillStack Health Dashboard</h1>")
  parts.append(f"<p>Generated {html.escape(footerNote)} | {len(themes)} themes, {len(cards)} skills</p>")
  parts.append("</header>")
  # Render each theme as its own block of cards.
  for theme in themes:
    parts.append("<section class=\"theme-block\">")
    parts.append(f"<h2>{html.escape(theme)} ({len(byTheme[theme])} skills)</h2>")
    parts.append("<div class=\"cards\">")
    for card in byTheme[theme]:
      parts.append(RenderCardHtml(card))
    parts.append("</div>")
    parts.append("</section>")
  parts.append("</body>")
  parts.append("</html>")
  return "\n".join(parts)


def RenderCardHtml(card: HealthCard) -> str:
  """
  Render one health card as an HTML fragment.

  Args:
    card (HealthCard): The card to render.

  Returns:
    str: HTML fragment for one card.
  """
  # Compute badge classes for each boolean flag.
  examplesBadge = "yes" if (card.HasExamples) else "no"
  referencesBadge = "yes" if (card.HasReferences) else "no"
  lineBadge = "warn" if (card.UnderMinLines) else "ok"
  # Escape all user-controlled text to prevent HTML injection.
  safeName = html.escape(card.Name)
  safeTheme = html.escape(card.Theme)
  return (
    f"<div class=\"card\">"
    f"<h3>{safeName}</h3>"
    f"<div class=\"row\"><span class=\"label\">Theme</span><span class=\"value\">{safeTheme}</span></div>"
    f"<div class=\"row\"><span class=\"label\">Lines</span><span class=\"value\">{card.LineCount} <span class=\"badge {lineBadge}\">{('short' if card.UnderMinLines else 'ok')}</span></span></div>"
    f"<div class=\"row\"><span class=\"label\">Examples</span><span class=\"value\"><span class=\"badge {examplesBadge}\">{('yes' if card.HasExamples else 'no')}</span></span></div>"
    f"<div class=\"row\"><span class=\"label\">References</span><span class=\"value\"><span class=\"badge {referencesBadge}\">{('yes' if card.HasReferences else 'no')}</span></span></div>"
    f"</div>"
  )


def RenderHtml(cards: list[HealthCard], footerNote: str) -> str:
  """
  Render the dashboard HTML (single deterministic renderer).

  Args:
    cards (list[HealthCard]): Cards to render.
    footerNote (str): Deterministic stamp for the generated-from footer.

  Returns:
    str: HTML document string.
  """
  # The string renderer is the only path: one output, every environment.
  return RenderWithString(cards, footerNote)


def ParseArgs(argv: list[str] | None = None) -> argparse.Namespace:
  """Parse command-line arguments."""
  parser = argparse.ArgumentParser(
    description="Generate docs/health.html with per-skill health cards.",
  )
  parser.add_argument(
    "--root",
    default=str(SkillsRoot()),
    help="Path to the skills repository root (default: auto-detected).",
  )
  parser.add_argument(
    "--output",
    default=str(SkillsRoot() / "docs" / "health.html"),
    help="Destination HTML path (default: <root>/docs/health.html).",
  )
  parser.add_argument(
    "--check",
    action="store_true",
    help=(
      "Compare the tree against the existing dashboard instead of writing: "
      "exit 1 when the dashboard is stale or missing, 0 when fresh."
    ),
  )
  return parser.parse_args(argv)


def Main(argv: list[str] | None = None) -> int:
  """
  Entry point for the health dashboard generator.

  Args:
    argv (list[str] | None): Optional argv override for tests.

  Returns:
    int: Process exit code; zero on success (including a fresh --check),
      one when --check finds a stale dashboard, two on a bad invocation.
  """
  args = ParseArgs(argv)
  rootPath = Path(args.root).resolve()
  outputPath = Path(args.output).resolve()
  console = Console()
  # Build the per-skill cards from the parsed skills.
  cards = BuildCards(rootPath)
  # Build the deterministic footer stamp and render the dashboard HTML.
  footerNote = ReadFooterStamp(rootPath)
  htmlText = RenderHtml(cards, footerNote)
  # Check mode: compare the rendered dashboard against the file on disk.
  if (args.check):
    if (not outputPath.is_file()):
      console.print(f"[red]stale:[/red] {outputPath} does not exist (run SkillHealth.py)")
      return 1
    current = outputPath.read_text(encoding="utf-8")
    if (current == htmlText):
      console.print(f"[green]fresh:[/green] {outputPath} matches the tree ({len(cards)} skills)")
      return 0
    console.print(f"[red]stale:[/red] {outputPath} does not match the tree (run SkillHealth.py)")
    return 1
  # Write mode: render and write the dashboard to disk.
  EnsureDir(outputPath.parent)
  outputPath.write_text(htmlText, encoding="utf-8")
  # Print a one-line summary (the single renderer keeps the output stable).
  console.print(f"[green]wrote[/green] {outputPath} ({len(cards)} skills)")
  return 0


if (__name__ == "__main__"):
  sys.exit(Main())
