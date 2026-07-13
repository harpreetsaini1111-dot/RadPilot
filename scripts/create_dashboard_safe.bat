@echo off
title RadPilot Dashboard Safe Generator

cd /d "%~dp0\.."

echo ===========================================
echo      RADPILOT DASHBOARD GENERATOR
echo ===========================================

if not exist app\ui mkdir app\ui
if not exist app\ui\widgets mkdir app\ui\widgets
if not exist app\ui\dialogs mkdir app\ui\dialogs
if not exist app\ui\pages mkdir app\ui\pages

call :Create app\ui\dashboard.py
call :Create app\ui\main_window.py
call :Create app\ui\sidebar.py
call :Create app\ui\toolbar.py
call :Create app\ui\statusbar.py
call :Create app\ui\menubar.py
call :Create app\ui\navigation.py

echo.
echo ===========================================
echo Dashboard Structure Verified
echo ===========================================
pause
exit /b

:Create
if exist "%~1" (
    echo [SKIP] %~1
) else (
    type nul > "%~1"
    echo [NEW ] %~1
)
exit /b