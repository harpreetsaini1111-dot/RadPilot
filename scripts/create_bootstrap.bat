@echo off
title RadPilot Bootstrap

cd /d "%~dp0\.."

echo ==========================================
echo      RADPILOT BOOTSTRAP
echo ==========================================

echo Creating Bootstrap Files...

if not exist app\core mkdir app\core

type nul > app\core\bootstrap.py
type nul > app\core\application.py
type nul > app\core\lifecycle.py

echo.

echo Bootstrap Ready.

pause