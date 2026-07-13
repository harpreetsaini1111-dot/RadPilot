@echo off
title RadPilot - Create Project Inspector

cd /d "%~dp0\.."

echo ============================================
echo       Creating Project Inspector
echo ============================================
echo.

REM ===============================
REM Create Folder
REM ===============================

mkdir scripts\tools\inspector 2>nul
mkdir reports 2>nul

REM ===============================
REM Create Python Files
REM ===============================

type nul > scripts\tools\inspector\__init__.py
type nul > scripts\tools\inspector\inspector.py
type nul > scripts\tools\inspector\scanner.py
type nul > scripts\tools\inspector\project_parser.py
type nul > scripts\tools\inspector\folder_scanner.py
type nul > scripts\tools\inspector\file_scanner.py
type nul > scripts\tools\inspector\python_scanner.py
type nul > scripts\tools\inspector\duplicate_checker.py
type nul > scripts\tools\inspector\import_checker.py
type nul > scripts\tools\inspector\empty_file_checker.py
type nul > scripts\tools\inspector\todo_checker.py
type nul > scripts\tools\inspector\stats.py
type nul > scripts\tools\inspector\report_generator.py
type nul > scripts\tools\inspector\html_report.py
type nul > scripts\tools\inspector\json_report.py
type nul > scripts\tools\inspector\logger.py
type nul > scripts\tools\inspector\config.py
type nul > scripts\tools\inspector\utils.py

REM ===============================
REM Create Report Files
REM ===============================

type nul > reports\project_report.md
type nul > reports\project_report.html
type nul > reports\project_report.json

echo.
echo ============================================
echo      Project Inspector Created
echo ============================================
echo.

dir scripts\tools\inspector

echo.
pause