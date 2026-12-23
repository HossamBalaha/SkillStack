<!-- Thank you for improving SkillStack. A complete form is a fast review. -->

## What does this change do?

<!-- One paragraph: what the PR adds, fixes, or changes. -->

## Why is it needed?

<!-- The problem or request this addresses. Link the issue when one exists. -->

## What did you verify?

<!-- The gates you ran locally, e.g.:
  - python scripts/LintSkills.py
  - python scripts/GenerateManifest.py --check
  - python scripts/TestMaestro.py
  - python scripts/CheckRepo.py
-->

## Checklist

- [ ] The skill linter passes (`python scripts/LintSkills.py`).
- [ ] The manifest is regenerated when skills or frontmatter changed (`python scripts/GenerateManifest.py`).
- [ ] The site data is regenerated when skill metadata changed (`python scripts/GenerateSiteIndex.py`).
- [ ] Counts stayed true: the README badge, the maestro frontmatter, and `CITATION.cff` agree with the tree.
- [ ] New content follows the dual license (skills CC BY-NC 4.0; tooling MIT) and attributes third-party names correctly.
- [ ] `CHANGELOG.md` carries an entry for user-facing changes.
