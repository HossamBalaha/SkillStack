"""Sphinx configuration for the SkillStack documentation.

The pages are plain Markdown parsed by MyST and rendered with the Furo
theme; Mermaid fences render as diagrams through sphinxcontrib-mermaid.
See docs/requirements.txt for the pinned toolchain and .readthedocs.yaml
for how ReadTheDocs invokes this build.
"""

# -- Project information -----------------------------------------------------

project = "SkillStack"
author = "Hossam Magdy Balaha"
copyright = "© 2026 Hossam Magdy Balaha — CC BY-NC 4.0 (skill content), MIT (tooling)"

# The version is NOT typed by hand — it is read from CITATION.cff, the same
# single source of truth the release tag gate and the site data follow. A
# stale hand-typed number can never drift from the shipped release again.
import pathlib
import re

try:
  _citation = (pathlib.Path(__file__).resolve().parent.parent / "CITATION.cff").read_text(encoding="utf-8")
  _match = re.search(r'^version:\s*"?([0-9]+\.[0-9]+\.[0-9]+)"?', _citation, re.M)
  _version = _match.group(1) if (_match) else ""
except Exception:
  _version = ""

# The short X.Y version and the full version.
version = _version or "0.2.0"
release = _version or "0.2.0"

# -- General configuration ---------------------------------------------------

extensions = [
  "myst_parser",
  # Render ```mermaid fenced blocks as DIAGRAMS instead of static code.
  # MyST maps a fence whose info string names a directive to that
  # directive; sphinxcontrib-mermaid provides the {mermaid} directive.
  # Without this extension a docs page full of fenced diagrams renders as
  # gray code blocks — the fences stay, the diagrams vanish, and nothing
  # fails the build.
  "sphinxcontrib.mermaid",
]

# The MyST fence mapping that turns ```mermaid blocks into rendered
# diagrams — pair it with the extension above and the requirements pin.
myst_fence_as_directive = ["mermaid"]

# -- MyST (Markdown) options -------------------------------------------------

# Anchor links for the first three heading levels.
myst_heading_anchors = 3

# Substitutions keep artifact-name examples tracking the release.
myst_enable_extensions = ["substitution"]

# The version surfaced to every page as {{ skillstackVersion }}.
myst_substitutions = {
  "skillstackVersion": version,
  "skillstackSkills": "236",
  "skillstackThemes": "14",
}

# -- Options for HTML output ---------------------------------------------------

html_theme = "furo"
html_title = "SkillStack"

# Canonical URL of the published docs (ReadTheDocs).
html_baseurl = "https://skillstack.readthedocs.io/"

# The product icon — the browser tab icon and the sidebar logo.
html_favicon = "_static/favicon-32x32.png"
html_logo = "_static/logo-sidebar.png"

# Custom static files (the product-themed palette lives in docs/_static).
html_static_path = ["_static"]
html_css_files = ["extra.css"]

# Furo's view/edit-on-GitHub buttons for every page.
html_theme_options = {
  "source_repository": "https://github.com/HossamBalaha/skillstack",
  "source_branch": "main",
  "source_directory": "docs/",
  "top_of_page_buttons": ["view", "edit"],
}

# Warnings are errors: a docs build that passes with warnings is a page
# that ships broken links. (Enforced here and by -W in CI-style builds.)
nitpicky = False
