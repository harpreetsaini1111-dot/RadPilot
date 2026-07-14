@echo off
title RadPilot Builder
color 0A

cd /d "%~dp0.."

echo ===========================================
echo           RADPILOT BUILDER
echo ===========================================
echo.
echo 1. Create Everything
echo 2. Core
echo 3. AI Agent
echo 4. Automation
echo 5. Measurements
echo 6. Reporting
echo 7. Viewer
echo 8. Integrations
echo 9. Speech
echo 10. Tests
echo 11. Exit
echo.

set /p choice=Select Option :

if "%choice%"=="1" py scripts\tools\builder.py all
if "%choice%"=="2" py scripts\tools\builder.py core
if "%choice%"=="3" py scripts\tools\builder.py ai
if "%choice%"=="4" py scripts\tools\builder.py automation
if "%choice%"=="5" py scripts\tools\builder.py measurements
if "%choice%"=="6" py scripts\tools\builder.py reporting
if "%choice%"=="7" py scripts\tools\builder.py viewer
if "%choice%"=="8" py scripts\tools\builder.py integrations
if "%choice%"=="9" py scripts\tools\builder.py speech
if "%choice%"=="10" py scripts\tools\builder.py tests

pause