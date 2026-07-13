@echo off
title RadPilot Template Creator

cd /d "%~dp0\.."

echo ============================================
echo       RADPILOT TEMPLATE CREATOR
echo ============================================
echo.

REM ============================================
REM Create Template Folder
REM ============================================

mkdir scripts\templates 2>nul

echo Creating template files...

type nul > scripts\templates\module.py.tpl
type nul > scripts\templates\manager.py.tpl
type nul > scripts\templates\service.py.tpl
type nul > scripts\templates\ui.py.tpl
type nul > scripts\templates\models.py.tpl
type nul > scripts\templates\constants.py.tpl
type nul > scripts\templates\readme.tpl

echo.

echo ============================================
echo Templates Created Successfully
echo ============================================

echo.

dir scripts\templates

echo.
pause