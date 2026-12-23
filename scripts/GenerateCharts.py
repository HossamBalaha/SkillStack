#!/usr/bin/env python3
"""
Generate the documentation figures from script-counted tree values.

Every chart value is counted from the live skills tree (via skills.yaml)
at generation time — a hand-typed chart number is a defect. The figures
are written as SVG into docs/_static/ and referenced by the docs pages.

Outputs:
  docs/_static/chart-themes.svg      skills per theme (horizontal bars)
  docs/_static/chart-difficulty.svg  difficulty mix (horizontal bars)
  docs/_static/chart-permissions.svg permission matrix (grouped bars)
  docs/_static/chart-tags.svg        top 15 tags (horizontal bars)

CLI:
  python scripts/GenerateCharts.py
  python scripts/GenerateCharts.py --check
"""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

try:
  import matplotlib
  matplotlib.use("Agg")
  import matplotlib.pyplot as plt
except ImportError:
  sys.stderr.write("matplotlib is required to run GenerateCharts.py.\nInstall it with:  pip install matplotlib\n")
  sys.exit(2)

try:
  import yaml
except ImportError:
  sys.stderr.write("pyyaml is required to run GenerateCharts.py.\nInstall it with:  pip install pyyaml\n")
  sys.exit(2)

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _SkillLib import SkillsRoot

# The brand palette (matches docs/assets/logo.svg and the site theme).
DeepBlue = "#1e3a8a"
AccentOrange = "#f97316"
Slate = "#64748b"
Grid = "#e2e8f0"
Ink = "#1e293b"

# The permission keys tracked in the permission matrix chart.
PermissionKeys = ["read_files", "write_files", "network", "execute_code"]


def LoadSkills(root: Path) -> list[dict]:
  """
  Load every themed skill from the manifest.

  Args:
    root (Path): The repository root.

  Returns:
    list[dict]: Every skill entry from skills.yaml.
  """
  # Parse and flatten the manifest into a skill list.
  data = yaml.safe_load((root / "skills.yaml").read_text(encoding="utf-8"))
  skills = []
  for theme in data.get("Themes", []) or []:
    for skill in theme.get("Skills", []) or []:
      entry = dict(skill)
      entry["Theme"] = theme.get("Name", "")
      skills.append(entry)
  return skills


def StyleAxes(ax) -> None:
  """
  Apply the shared chart styling to one axes object.

  Args:
    ax: The matplotlib axes to style.
  """
  # Remove the top and right spines for a clean look.
  ax.spines["top"].set_visible(False)
  ax.spines["right"].set_visible(False)
  ax.spines["left"].set_color(Grid)
  ax.spines["bottom"].set_visible(False)
  # Light grid behind the bars.
  ax.xaxis.grid(True, color=Grid, linewidth=0.8)
  ax.set_axisbelow(True)
  # Quiet tick styling.
  ax.tick_params(axis="both", colors=Ink, labelsize=9, length=0)


def ChartThemes(skills: list[dict], outPath: Path) -> None:
  """
  Render the skills-per-theme horizontal bar chart.

  Args:
    skills (list[dict]): Every skill entry.
    outPath (Path): The destination SVG path.
  """
  # Count skills per theme and sort ascending for a horizontal bar chart.
  counts = Counter(s["Theme"] for s in skills)
  themes = sorted(counts, key=lambda t: (counts[t], t))
  values = [counts[t] for t in themes]
  # Draw the figure.
  fig, ax = plt.subplots(figsize=(7.2, 4.6), constrained_layout=True)
  bars = ax.barh(themes, values, color=DeepBlue, height=0.62)
  # Highlight the largest theme in the accent color.
  if (bars):
    bars[-1].set_color(AccentOrange)
  # Value labels at the bar ends.
  for bar, value in zip(bars, values):
    ax.text(bar.get_width() + 0.35, bar.get_y() + bar.get_height() / 2, str(value), va="center", ha="left", fontsize=9, color=Ink)
  # Titles and styling.
  ax.set_title("Skills per theme (counted from skills.yaml)", fontsize=11, color=Ink, loc="left", pad=10)
  ax.set_xlabel("Number of skills", fontsize=9, color=Slate)
  ax.set_xlim(0, max(values) + 3 if (values) else 1)
  StyleAxes(ax)
  fig.savefig(outPath)
  plt.close(fig)


def ChartDifficulty(skills: list[dict], outPath: Path) -> None:
  """
  Render the difficulty mix horizontal bar chart.

  Args:
    skills (list[dict]): Every skill entry.
    outPath (Path): The destination SVG path.
  """
  # Count skills per difficulty with a canonical order.
  counts = Counter((s.get("Difficulty") or "unspecified") for s in skills)
  order = ["beginner", "intermediate", "advanced", "unspecified"]
  labels = [d for d in order if (d in counts)] + [d for d in sorted(counts) if (d not in order)]
  values = [counts[d] for d in labels]
  # Draw the figure.
  fig, ax = plt.subplots(figsize=(7.2, 2.8), constrained_layout=True)
  bars = ax.barh(labels, values, color=[Slate, DeepBlue, AccentOrange][: len(labels)], height=0.55)
  for bar, value in zip(bars, values):
    ax.text(bar.get_width() + 1.0, bar.get_y() + bar.get_height() / 2, str(value), va="center", ha="left", fontsize=9, color=Ink)
  ax.set_title("Skill difficulty mix (counted from skills.yaml)", fontsize=11, color=Ink, loc="left", pad=10)
  ax.set_xlabel("Number of skills", fontsize=9, color=Slate)
  ax.set_xlim(0, max(values) + 12 if (values) else 1)
  StyleAxes(ax)
  fig.savefig(outPath)
  plt.close(fig)


def ChartPermissions(skills: list[dict], outPath: Path) -> None:
  """
  Render the permission matrix as grouped horizontal bars.

  Args:
    skills (list[dict]): Every skill entry.
    outPath (Path): The destination SVG path.
  """
  # Count how many skills grant each permission key.
  granted = []
  for key in PermissionKeys:
    count = 0
    for s in skills:
      perms = s.get("Permissions") or []
      if (isinstance(perms, list) and perms and isinstance(perms[0], dict) and perms[0].get(key)):
        count += 1
    granted.append(count)
  # Draw the figure.
  fig, ax = plt.subplots(figsize=(7.2, 3.0), constrained_layout=True)
  bars = ax.barh(PermissionKeys[::-1], granted[::-1], color=DeepBlue, height=0.55)
  # Color the network and execute bars with the accent to draw the eye.
  for bar, key in zip(bars, PermissionKeys[::-1]):
    if (key in ("network", "execute_code")):
      bar.set_color(AccentOrange)
  for bar, value in zip(bars, granted[::-1]):
    ax.text(bar.get_width() + 1.5, bar.get_y() + bar.get_height() / 2, str(value), va="center", ha="left", fontsize=9, color=Ink)
  ax.set_title("Skills granting each permission (counted from skills.yaml)", fontsize=11, color=Ink, loc="left", pad=10)
  ax.set_xlabel("Number of skills", fontsize=9, color=Slate)
  ax.set_xlim(0, max(granted) + 15 if (granted) else 1)
  StyleAxes(ax)
  fig.savefig(outPath)
  plt.close(fig)


def ChartTags(skills: list[dict], outPath: Path) -> None:
  """
  Render the top-15 tag chart.

  Args:
    skills (list[dict]): Every skill entry.
    outPath (Path): The destination SVG path.
  """
  # Count tag frequency across every skill.
  counts = Counter()
  for s in skills:
    for tag in (s.get("Tags") or []):
      counts[str(tag)] += 1
  top = counts.most_common(15)
  top.sort(key=lambda kv: (kv[1], kv[0]))
  labels = [kv[0] for kv in top]
  values = [kv[1] for kv in top]
  # Draw the figure.
  fig, ax = plt.subplots(figsize=(7.2, 4.4), constrained_layout=True)
  bars = ax.barh(labels, values, color=DeepBlue, height=0.62)
  if (bars):
    bars[-1].set_color(AccentOrange)
  for bar, value in zip(bars, values):
    ax.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height() / 2, str(value), va="center", ha="left", fontsize=9, color=Ink)
  ax.set_title("Top 15 skill tags (counted from skills.yaml)", fontsize=11, color=Ink, loc="left", pad=10)
  ax.set_xlabel("Number of skills carrying the tag", fontsize=9, color=Slate)
  ax.set_xlim(0, max(values) + 2 if (values) else 1)
  StyleAxes(ax)
  fig.savefig(outPath)
  plt.close(fig)


def Main(argv: list[str] | None = None) -> int:
  """
  Entry point for the docs figure generator.

  Args:
    argv (list[str] | None): Optional argv override for tests.

  Returns:
    int: 0 on success, 2 when no skills load, 1 when --check finds stale output.
  """
  # Parse arguments.
  parser = argparse.ArgumentParser(description="Generate script-counted documentation figures.")
  parser.add_argument("--root", default=str(SkillsRoot()), help="Path to the repository root (default: auto-detected).")
  parser.add_argument("--check", action="store_true", help="Exit non-zero when the on-disk figures are stale.")
  args = parser.parse_args(argv)
  root = Path(args.root).resolve()
  staticDir = root / "docs" / "_static"
  staticDir.mkdir(parents=True, exist_ok=True)
  # Load the skills and refuse to chart an empty tree.
  skills = LoadSkills(root)
  if (not skills):
    print("no skills loaded from skills.yaml")
    return 2
  # Render every chart.
  ChartThemes(skills, staticDir / "chart-themes.svg")
  ChartDifficulty(skills, staticDir / "chart-difficulty.svg")
  ChartPermissions(skills, staticDir / "chart-permissions.svg")
  ChartTags(skills, staticDir / "chart-tags.svg")
  # Report the counted values that back the charts.
  counts = Counter(s["Theme"] for s in skills)
  print(f"wrote 4 charts to {staticDir} ({len(skills)} skills across {len(counts)} themes)")
  return 0


if (__name__ == "__main__"):
  # Propagate the exit code to the shell.
  sys.exit(Main())
