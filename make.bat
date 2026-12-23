@echo off
rem SkillStack make.bat -- the stock-Windows twin of the Makefile.
rem
rem The Makefile needs `make` and the justfile needs `just`; this file needs
rem nothing beyond Python, so `make.bat <target>` works on a stock Windows
rem machine. Every target calls the same CamelCase script under scripts\
rem (the single source of truth), and `zip` uses the portable
rem scripts\PackRelease.py. Keep this file in sync with the Makefile and the
rem justfile -- the three are one contract with three entry points.

setlocal
set "PYTHON=python"
set "TARGET=%~1"
if "%TARGET%"=="" set "TARGET=help"
set "EC=0"

if /i "%TARGET%"=="lint" goto :lint
if /i "%TARGET%"=="manifest" goto :manifest
if /i "%TARGET%"=="health" goto :health
if /i "%TARGET%"=="coverage" goto :coverage
if /i "%TARGET%"=="graph" goto :graph
if /i "%TARGET%"=="links" goto :links
if /i "%TARGET%"=="citations" goto :citations
if /i "%TARGET%"=="audit-show" goto :audit_show
if /i "%TARGET%"=="cache-all" goto :cache_all
if /i "%TARGET%"=="export-anthropic" goto :export_anthropic
if /i "%TARGET%"=="smoke-test" goto :smoke_test
if /i "%TARGET%"=="test-maestro" goto :test_maestro
if /i "%TARGET%"=="zip" goto :zip
if /i "%TARGET%"=="ci-local" goto :ci_local
goto :help

:lint
call :run "LintSkills.py"
goto :end

:manifest
call :run "GenerateManifest.py"
goto :end

:health
call :run "SkillHealth.py"
goto :end

:coverage
call :run "CoverageReport.py"
goto :end

:graph
call :run "GraphvizChains.py"
goto :end

:links
call :run "CheckLinks.py"
goto :end

:citations
call :run "VerifyCitations.py"
goto :end

:audit_show
call :run "Audit.py" "show"
goto :end

:cache_all
call :run "CacheSkill.py" "--all"
goto :end

:export_anthropic
call :run "ExportAnthropic.py"
goto :end

:smoke_test
call :run "SmokeTest.py"
goto :end

:test_maestro
call :run "TestMaestro.py"
goto :end

:zip
call :run "PackRelease.py"
goto :end

:ci_local
echo Running the local CI gate (lint, manifest, smoke, routing, governance, freshness)...
call :run "LintSkills.py"
if not "%EC%"=="0" goto :end
call :run "GenerateManifest.py"
if not "%EC%"=="0" goto :end
call :run "SmokeTest.py"
if not "%EC%"=="0" goto :end
call :run "TestMaestro.py"
if not "%EC%"=="0" goto :end
call :run "CheckRepo.py"
if not "%EC%"=="0" goto :end
call :run "CheckMarkdownLinks.py"
if not "%EC%"=="0" goto :end
call :run "CheckSite.py"
if not "%EC%"=="0" goto :end
call :run "CoverageReport.py" "--check"
if not "%EC%"=="0" goto :end
call :run "SkillHealth.py" "--check"
if not "%EC%"=="0" goto :end
echo Local CI gate passed.
goto :end

:help
echo Usage: make.bat ^<target^>
echo.
echo   lint            Lint every SKILL.md (frontmatter, sections, line count)
echo   manifest        Regenerate skills.yaml from the tree
echo   health          Regenerate docs/health.html
echo   coverage        Regenerate docs/Coverage.md
echo   graph           Render the skill dependency graph
echo   links           Live-check every URL referenced by a skill
echo   citations       Verify every arXiv ID and DOI cited by a skill
echo   audit-show      Print the local audit log
echo   cache-all       Cache every skill under .cache\
echo   export-anthropic Export every skill to export/anthropic/
echo   smoke-test      Parse every skill and execute its fenced code
echo   test-maestro    Run the 76-case routing regression suite
echo   zip              Build skillstack-vX.Y.Z.zip (from CITATION.cff)
echo   ci-local        Run the full local gate suite
goto :end

:run
"%PYTHON%" "scripts\%~1" %~2
set "EC=%errorlevel%"
goto :eof

:end
endlocal & exit /b %EC%
