@echo off
title RadPilot Generator Modules

cd /d "%~dp0\.."

echo ==========================================
echo      RADPILOT GENERATOR MODULES
echo ==========================================

mkdir scripts\tools\generators 2>nul

echo Creating Generator Modules...

type nul > scripts\tools\generators\__init__.py
type nul > scripts\tools\generators\module_generator.py
type nul > scripts\tools\generators\service_generator.py
type nul > scripts\tools\generators\ui_generator.py
type nul > scripts\tools\generators\report_generator.py
type nul > scripts\tools\generators\repair_generator.py
type nul > scripts\tools\generators\inspector_generator.py
type nul > scripts\tools\generators\dashboard_generator.py
type nul > scripts\tools\generators\kernel_generator.py
type nul > scripts\tools\generators\template_engine.py
type nul > scripts\tools\generators\registry.py
type nul > scripts\tools\generators\utils.py

echo.
echo ==========================================
echo Generator Modules Created
echo ==========================================

dir scripts\tools\generators

pause