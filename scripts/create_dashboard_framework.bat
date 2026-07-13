@echo off
title RadPilot Dashboard Framework

cd /d "%~dp0\.."

echo ===================================================
echo       RADPILOT DASHBOARD FRAMEWORK
echo ===================================================
echo.

mkdir app\ui\widgets 2>nul
mkdir app\ui\dialogs 2>nul
mkdir app\ui\pages 2>nul
mkdir app\ui\icons 2>nul
mkdir app\ui\styles 2>nul

echo Creating Dashboard Files...

type nul > app\ui\dashboard.py
type nul > app\ui\main_window.py
type nul > app\ui\sidebar.py
type nul > app\ui\toolbar.py
type nul > app\ui\statusbar.py
type nul > app\ui\menubar.py
type nul > app\ui\navigation.py

type nul > app\ui\widgets\__init__.py
type nul > app\ui\dialogs\__init__.py
type nul > app\ui\pages\__init__.py

echo.

echo ===================================================
echo Dashboard Framework Created
echo ===================================================

pause