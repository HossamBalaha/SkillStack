#!/usr/bin/env python3
"""
Validate the GitHub Pages site bundle before deployment.

The deploy gate for the site: entrypoints exist and are well-formed,
every local asset referenced by every page resolves inside the bundle,
the search index is fresh (regenerates and compares byte-for-byte), the
identifier quintet agrees (canonical, og:url, sitemap, robots), and the
required root files (robots.txt, sitemap.xml, .nojekyll, 404.html,
manifest, service worker) are present. Exits non-zero on any violation.

CLI:
  python scripts/CheckSite.py
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _SkillLib import SkillsRoot

# The site pages validated for entrypoint and asset integrity.
SitePages = ["index.html", "skills.html", "how-tos.html", "404.html"]

# The required root files of the site bundle.
RequiredFiles = [
  "index.html", "skills.html", "how-tos.html", "404.html", "robots.txt",
  "sitemap.xml", ".nojekyll", "site.webmanifest", "browserconfig.xml", "sw.js",
  "assets/styles.css", "assets/app.js", "assets/skills.json", "assets/site.json",
  "assets/logo.svg", "assets/favicon.svg", "assets/favicon.ico", "assets/og-image.png",
  "assets/favicon-16x16.png", "assets/favicon-32x32.png", "assets/favicon-96x96.png",
  "assets/apple-touch-icon.png", "assets/android-chrome-192x192.png",
  "assets/android-chrome-512x512.png", "assets/mstile-150x150.png",
  "assets/support-qr.png", "docs-quickstart.html",
]

# The canonical deployment origin every identifier must agree on.
# GitHub Pages project-site paths are case-sensitive: the segment must match
# the repository name (SkillStack) exactly, or the URL 404s.
CanonicalOrigin = "https://hossambalaha.github.io/SkillStack/"

# Pattern matching an attribute value in the HTML (src, href).
AttrPattern = re.compile(r"(?:src|href)=\"([^\"#]+)\"")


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


def CheckRequired(siteDir: Path) -> None:
  """
  Verify every required bundle file exists and is non-empty.

  Args:
    siteDir (Path): The site directory.
  """
  # Walk the required list.
  for name in RequiredFiles:
    p = siteDir / name
    Check(p.is_file(), f"missing site file: {name}")
    # .nojekyll is a zero-byte flag file by definition — the only exempt one.
    if (p.is_file() and name != ".nojekyll"):
      Check(p.stat().st_size > 0, f"empty site file: {name}")


def CheckAssetsResolve(siteDir: Path) -> None:
  """
  Verify every local asset referenced by each page resolves in the bundle.

  Args:
    siteDir (Path): The site directory.
  """
  # Walk every page and extract its local asset references.
  for page in SitePages:
    p = siteDir / page
    if (not p.is_file()):
      continue
    text = p.read_text(encoding="utf-8")
    Check("</html>" in text, f"{page} is truncated (no closing </html>)")
    for target in AttrPattern.findall(text):
      # Skip external, mailto, data, and pure-anchor targets.
      if (target.startswith(("http://", "https://", "mailto:", "data:", "#"))):
        continue
      # Strip the query string and resolve relative to the site root.
      pathPart = target.split("?")[0]
      if (not pathPart):
        continue
      resolved = (siteDir / pathPart).resolve()
      Check(resolved.exists(), f"{page} references missing asset: {target}")


def CheckSubpathSafety(siteDir: Path) -> None:
  """
  Verify no page references an absolute local path that breaks the subpath.

  Args:
    siteDir (Path): The site directory.
  """
  # Walk every page and look for root-absolute local references.
  for page in SitePages:
    p = siteDir / page
    if (not p.is_file()):
      continue
    text = p.read_text(encoding="utf-8")
    for target in AttrPattern.findall(text):
      # A root-absolute reference (starts with / but not //) breaks under /SkillStack/.
      if (target.startswith("/") and not target.startswith("//")):
        Check(False, f"{page} uses root-absolute reference '{target}' (breaks the /SkillStack/ subpath)")


def CheckIndexFresh(root: Path) -> None:
  """
  Verify the generated site data matches a fresh regeneration byte-for-byte.

  Args:
    root (Path): The repository root.
  """
  # Run the generator in check mode.
  result = subprocess.run([sys.executable, str(root / "scripts" / "GenerateSiteIndex.py"), "--check"], capture_output=True, text=True, cwd=root)
  Check(result.returncode == 0, "site data is stale (run scripts/GenerateSiteIndex.py): " + result.stdout.strip())


def CheckIdentifierQuintet(siteDir: Path) -> None:
  """
  Verify the canonical identifier agrees across pages, sitemap, and robots.

  Args:
    siteDir (Path): The site directory.
  """
  # The canonical link must appear in the landing page.
  index = (siteDir / "index.html").read_text(encoding="utf-8") if ((siteDir / "index.html").is_file()) else ""
  Check(f'rel="canonical" href="{CanonicalOrigin}"' in index, "index.html canonical does not point at the deployment origin")
  Check(f'property="og:url" content="{CanonicalOrigin}"' in index, "index.html og:url does not match the canonical origin")
  # The sitemap must list the same origin.
  sitemap = (siteDir / "sitemap.xml").read_text(encoding="utf-8") if ((siteDir / "sitemap.xml").is_file()) else ""
  Check(f"<loc>{CanonicalOrigin}</loc>" in sitemap, "sitemap.xml does not list the canonical origin")
  # The robots.txt must point the sitemap at the same origin.
  robots = (siteDir / "robots.txt").read_text(encoding="utf-8") if ((siteDir / "robots.txt").is_file()) else ""
  Check(CanonicalOrigin + "sitemap.xml" in robots, "robots.txt sitemap directive does not match the canonical origin")


def Main(argv: list[str] | None = None) -> int:
  """
  Entry point for the site bundle validator.

  Args:
    argv (list[str] | None): Optional argv override for tests.

  Returns:
    int: 0 when the bundle validates, 1 otherwise.
  """
  # Resolve the site directory and run every check.
  root = SkillsRoot()
  siteDir = root / "site"
  CheckRequired(siteDir)
  CheckAssetsResolve(siteDir)
  CheckSubpathSafety(siteDir)
  CheckIndexFresh(root)
  CheckIdentifierQuintet(siteDir)
  # Report the outcome.
  if (Failures()):
    print(f"SITE CHECK: FAIL ({len(Failures())} violation(s))")
    for failure in Failures():
      print(f"  - {failure}")
    return 1
  print("SITE CHECK: PASS (entrypoints, assets, subpath safety, fresh index, identifier quintet)")
  return 0


if (__name__ == "__main__"):
  # Propagate the exit code to the shell.
  sys.exit(Main())
