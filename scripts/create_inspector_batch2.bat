@echo off
title RadPilot Inspector Batch 2

cd /d "%~dp0\.."

echo.
echo ===============================
echo Creating Inspector Batch 2
echo ===============================
echo.

type nul > scripts\tools\inspector\project_structure.json
type nul > scripts\tools\inspector\ignore.txt
type nul > reports\latest_report.md
type nul > reports\latest_report.json
type nul > reports\latest_report.html

echo Done.

pause