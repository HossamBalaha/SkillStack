#!/usr/bin/env python3
"""
Build the clean, version-named local release archive.

The Python twin of the classic ``make zip`` recipe — the same artifact
without requiring Unix ``zip``/``sha256sum`` binaries, so ``make zip``,
``just zip``, ``make.bat zip``, and a bare ``python scripts/PackRelease.py``
all produce the identical archive on Linux, macOS, and Windows.

Flow:

  1. Smoke: ``Skill.py list`` (quiet) — the manifest loads and every skill
     parses.
  2. Governance: ``CheckRepo.py`` — an archive is never built from a tree
     that fails the governance gate.
  3. Name: read the version from ``CITATION.cff`` — the archive is
     ``skillstack-vX.Y.Z.zip`` (the version only, never a build timestamp).
  4. Zip: package the tree minus version control, ``node_modules``,
     caches, build trees, logs, previous archives, and checksum sidecars.
  5. Checksum: write ``SHA256SUMS.txt`` (the sha256sum format) beside the
     archive and print both.

The archive is a transient local artifact: it is gitignored (``*.zip``),
and the governance gate fails while one lingers in the tree — move it out
(or delete it) before running the gates again.

CLI:
  python scripts/PackRelease.py
  python scripts/PackRelease.py --output-dir dist
"""

from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _SkillLib import SkillsRoot

# Directory names never packaged (matched at any depth).
ExcludedDirNames = {"node_modules", "__pycache__", ".git"}  # .git by name, any depth.
# Path prefixes never packaged (relative, POSIX, from the repo root).
# Top-level trees excluded from the archive (exact names, despite the
# variable name). `.github` is NOT in this set — the workflows ship.
ExcludedPrefixes = {".cache", "export", "docs/_build"}
# File suffixes never packaged.
ExcludedSuffixes = {".pyc", ".pyo", ".zip"}
# File names never packaged.
ExcludedNames = {".audit-log.jsonl", "SHA256SUMS.txt", ".DS_Store"}


def RunGate(label: str, command: list[str]) -> None:
  """
  Run one pre-archive gate and abort on failure.

  Args:
    label (str): Human-readable gate name for the error message.
    command (list[str]): The command to run (argv list).

  Raises:
    SystemExit: When the gate exits non-zero (the message names the gate).
  """
  # Run the gate with stdout/stderr captured so the archive output stays clean.
  result = subprocess.run(command, capture_output=True, text=True)
  if (result.returncode != 0):
    sys.stderr.write(result.stdout)
    sys.stderr.write(result.stderr)
    raise SystemExit(f"{label} failed with exit code {result.returncode}; no archive was built.")


def ReadVersion(root: Path) -> str:
  """
  Read the version from CITATION.cff (the single editable source).

  Args:
    root (Path): The repository root.

  Returns:
    str: The version string, for example ``0.2.0``.

  Raises:
    SystemExit: When CITATION.cff is missing or carries no parseable version.
  """
  # Read the citation file and extract the version field.
  cffPath = root / "CITATION.cff"
  if (not cffPath.is_file()):
    raise SystemExit("CITATION.cff is missing; the archive name cannot be stamped.")
  match = re.search(r'^version:\s*"?([0-9]+\.[0-9]+\.[0-9]+)"?', cffPath.read_text(encoding="utf-8"), re.MULTILINE)
  if (match is None):
    raise SystemExit("CITATION.cff has no parseable version field; the archive name cannot be stamped.")
  return match.group(1)


def ShouldInclude(root: Path, path: Path) -> bool:
  """
  Return True when one file belongs in the archive.

  Args:
    root (Path): The repository root.
    path (Path): The candidate file.

  Returns:
    bool: True when the file survives every exclusion rule.
  """
  # Never package the archive's own checksum sidecar or session residue.
  if (path.name in ExcludedNames):
    return False
  # Never package compiled code or a previous archive.
  if (path.suffix in ExcludedSuffixes):
    return False
  # Never package anything under a excluded top-level tree.
  rel = path.relative_to(root)
  parts = rel.parts
  if (parts[0] in ExcludedPrefixes):
    return False
  # Never package anything inside an excluded directory at any depth.
  for part in parts[:-1]:
    if (part in ExcludedDirNames):
      return False
  return True


def BuildArchive(root: Path, outputPath: Path) -> int:
  """
  Zip the tree deterministically (sorted order) into the output path.

  Args:
    root (Path): The repository root.
    outputPath (Path): The archive file to write.

  Returns:
    int: The number of files packaged.
  """
  # Collect every included file in sorted order for a stable layout.
  files = sorted(p for p in root.rglob("*") if (p.is_file() and ShouldInclude(root, p)))
  with zipfile.ZipFile(outputPath, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
    for path in files:
      # Preserve each file's own attributes, like `zip -r` does.
      archive.write(path, arcname=path.relative_to(root).as_posix())
  return len(files)


def WriteChecksum(outputPath: Path) -> str:
  """
  Write the SHA256SUMS.txt sidecar beside the archive.

  Args:
    outputPath (Path): The archive file that was just written.

  Returns:
    str: The checksum line (digest, two spaces, file name).
  """
  # Digest the archive in chunks so large files never load fully in memory.
  digest = hashlib.sha256()
  with outputPath.open("rb") as handle:
    for chunk in iter(lambda: handle.read(1024 * 1024), b""):
      digest.update(chunk)
  # sha256sum format: digest, two spaces, file name.
  line = f"{digest.hexdigest()}  {outputPath.name}\n"
  (outputPath.parent / "SHA256SUMS.txt").write_text(line, encoding="utf-8")
  return line


def ParseArgs(argv: list[str] | None = None) -> argparse.Namespace:
  """Parse command-line arguments."""
  parser = argparse.ArgumentParser(
    description="Build the clean, version-named release archive (the make zip recipe, portable).",
  )
  parser.add_argument(
    "--output-dir",
    default=".",
    help="Directory the archive lands in (default: the repository root).",
  )
  return parser.parse_args(argv)


def Main(argv: list[str] | None = None) -> int:
  """
  Entry point for the release archive builder.

  Args:
    argv (list[str] | None): Optional argv override for tests.

  Returns:
    int: Process exit code; zero when the archive was written.
  """
  args = ParseArgs(argv)
  root = SkillsRoot()
  # Gate 1: the manifest loads and every skill parses.
  RunGate("the Skill.py list smoke", [sys.executable, "scripts/Skill.py", "list"])
  # Gate 2: the governance check passes on this tree.
  RunGate("the CheckRepo governance gate", [sys.executable, "scripts/CheckRepo.py"])
  # Stamp the archive name from the citation version.
  version = ReadVersion(root)
  outputDir = Path(args.output_dir).resolve()
  outputDir.mkdir(parents=True, exist_ok=True)
  outputPath = outputDir / f"skillstack-v{version}.zip"
  # Build the archive and its checksum sidecar.
  count = BuildArchive(root, outputPath)
  line = WriteChecksum(outputPath)
  # Report both artifacts.
  print(f"wrote {outputPath} ({count} files)")
  print(line, end="")
  return 0


if (__name__ == "__main__"):
  raise SystemExit(Main())
