@echo off
title RadPilot - Project Inspector V1

cd /d "%~dp0\.."

echo ==============================================
echo      RADPILOT PROJECT INSPECTOR V1
echo ==============================================
echo.

REM =====================================
REM Create Inspector Folder
REM =====================================

mkdir scripts\tools\inspector 2>nul
mkdir reports 2>nul

echo Creating Inspector Files...

REM Main
type nul > scripts\tools\inspector\__init__.py
type nul > scripts\tools\inspector\inspector.py
type nul > scripts\tools\inspector\scanner.py
type nul > scripts\tools\inspector\stats.py
type nul > scripts\tools\inspector\config.py
type nul > scripts\tools\inspector\utils.py
type nul > scripts\tools\inspector\logger.py

REM Checkers
type nul > scripts\tools\inspector\empty_file_checker.py
type nul > scripts\tools\inspector\duplicate_checker.py
type nul > scripts\tools\inspector\missing_init_checker.py
type nul > scripts\tools\inspector\import_checker.py
type nul > scripts\tools\inspector\todo_checker.py
type nul > scripts\tools\inspector\large_file_checker.py
type nul > scripts\tools\inspector\dead_file_checker.py

REM Reports
type nul > scripts\tools\inspector\report_generator.py
type nul > scripts\tools\inspector\html_report.py
type nul > scripts\tools\inspector\json_report.py
type nul > scripts\tools\inspector\summary.py
type nul > scripts\tools\inspector\health_score.py

REM Config
type nul > scripts\tools\inspector\project_structure.json
type nul > scripts\tools\inspector\ignore.txt

REM Reports Folder
type nul > reports\latest_report.md
type nul > reports\latest_report.html
type nul > reports\latest_report.json

echo.
echo ==============================================
echo          PROJECT INSPECTOR CREATED
echo ==============================================
echo.

dir scripts\tools\inspector

echo.
pause