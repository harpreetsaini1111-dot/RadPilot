@echo off
title RadPilot Plugin System

cd /d "%~dp0\.."

echo ===================================================
echo        RADPILOT PLUGIN SYSTEM
echo ===================================================
echo.

mkdir app\plugins 2>nul
mkdir app\plugins\core 2>nul
mkdir app\plugins\viewer 2>nul
mkdir app\plugins\speech 2>nul
mkdir app\plugins\word 2>nul
mkdir app\plugins\ai 2>nul
mkdir app\plugins\platforms 2>nul
mkdir app\plugins\templates 2>nul
mkdir app\plugins\workflow 2>nul

echo Creating Plugin Files...

type nul > app\plugins\__init__.py
type nul > app\plugins\plugin.py
type nul > app\plugins\plugin_loader.py
type nul > app\plugins\plugin_manager.py
type nul > app\plugins\plugin_registry.py

type nul > app\plugins\viewer\__init__.py
type nul > app\plugins\speech\__init__.py
type nul > app\plugins\word\__init__.py
type nul > app\plugins\ai\__init__.py
type nul > app\plugins\platforms\__init__.py
type nul > app\plugins\templates\__init__.py
type nul > app\plugins\workflow\__init__.py

echo.
echo ===================================================
echo Plugin System Created Successfully
echo ===================================================

pause