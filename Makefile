# SkillStack Makefile.
#
# Common developer entry points for linting, manifest generation, coverage,
# graphs, link/citation checks, audit, caching, exports, smoke tests, maestro
# routing tests, and packaging a release zip.
#
# Note: Makefile recipes MUST be indented with TAB characters, not spaces.
# This is the one file in the repo that is exempt from the 2-space-indent
# convention enforced by style-integrity/coding-conventions-enforcer.
#
# Usage:
#   make lint            # python scripts/LintSkills.py
#   make manifest        # python scripts/GenerateManifest.py
#   make health          # python scripts/SkillHealth.py
#   make coverage        # python scripts/CoverageReport.py
#   make graph           # python scripts/GraphvizChains.py
#   make links           # python scripts/CheckLinks.py
#   make citations       # python scripts/VerifyCitations.py
#   make audit-show      # python scripts/Audit.py show
#   make cache-all       # python scripts/CacheSkill.py --all
#   make export-anthropic  # python scripts/ExportAnthropic.py
#   make smoke-test      # python scripts/SmokeTest.py
#   make test-maestro    # python scripts/TestMaestro.py
#   make zip             # build the clean, version-named release archive
#
# All targets are phony — no file artifacts are produced by the targets
# themselves except `zip`.

PYTHON ?= python

.PHONY: lint manifest health coverage graph links citations audit-show cache-all export-anthropic smoke-test test-maestro zip

lint:
	$(PYTHON) scripts/LintSkills.py

manifest:
	$(PYTHON) scripts/GenerateManifest.py

health:
	$(PYTHON) scripts/SkillHealth.py

coverage:
	$(PYTHON) scripts/CoverageReport.py

graph:
	$(PYTHON) scripts/GraphvizChains.py

links:
	$(PYTHON) scripts/CheckLinks.py

citations:
	$(PYTHON) scripts/VerifyCitations.py

audit-show:
	$(PYTHON) scripts/Audit.py show

cache-all:
	$(PYTHON) scripts/CacheSkill.py --all

export-anthropic:
	$(PYTHON) scripts/ExportAnthropic.py

smoke-test:
	$(PYTHON) scripts/SmokeTest.py

test-maestro:
	$(PYTHON) scripts/TestMaestro.py

zip:
	$(PYTHON) scripts/PackRelease.py

.PHONY: ci-local
ci-local: lint manifest smoke-test test-maestro
	$(PYTHON) scripts/CheckRepo.py
	$(PYTHON) scripts/CheckMarkdownLinks.py
	$(PYTHON) scripts/CheckSite.py
	$(PYTHON) scripts/CoverageReport.py --check
	$(PYTHON) scripts/SkillHealth.py --check
	@echo "Local CI gate passed."
