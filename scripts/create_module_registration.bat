@echo off
title RadPilot Module Registration

cd /d "%~dp0\.."

echo ===================================================
echo     RADPILOT MODULE REGISTRATION
echo ===================================================
echo.

if not exist app\modules mkdir app\modules

echo Creating Registration Files...

type nul > app\modules\module.py
type nul > app\modules\module_manager.py
type nul > app\modules\module_registry.py
type nul > app\modules\module_loader.py

echo.

echo Creating Documentation...

mkdir developer\architecture 2>nul

(
echo ===================================================
echo MODULE REGISTRATION
echo ===================================================
echo.
echo Every module must:
echo.
echo 1. Register with Kernel
echo 2. Register Services
echo 3. Register Events
echo 4. Register Commands
echo 5. Register UI ^(optional^)
echo.
echo Example:
echo.
echo Viewer
echo Speech
echo Word
echo Patient
echo LLM
echo Verification
echo.
echo ===================================================
)> developer\architecture\MODULE_REGISTRATION.md

echo.
echo ===================================================
echo Module Registration Ready
echo ===================================================
echo.

pause