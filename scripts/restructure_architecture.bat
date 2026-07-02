@echo off
title RadPilot Architecture v1.0

echo =====================================
echo    RadPilot Architecture Upgrade
echo =====================================

cd /d "%~dp0.."

echo.
echo Creating new folders...

mkdir app\modules 2>nul
mkdir app\shared 2>nul

echo.
echo Moving feature folders...

move app\automation app\modules >nul 2>&1
move app\database app\modules >nul 2>&1
move app\gmail app\modules >nul 2>&1
move app\knowledge app\modules >nul 2>&1
move app\learning app\modules >nul 2>&1
move app\llm app\modules >nul 2>&1
move app\macros app\modules >nul 2>&1
move app\memory app\modules >nul 2>&1
move app\patient app\modules >nul 2>&1
move app\platforms app\modules >nul 2>&1
move app\plugins app\modules >nul 2>&1
move app\quality app\modules >nul 2>&1
move app\scheduler app\modules >nul 2>&1
move app\speech app\modules >nul 2>&1
move app\templates app\modules >nul 2>&1
move app\verification app\modules >nul 2>&1
move app\viewer app\modules >nul 2>&1
move app\word app\modules >nul 2>&1
move app\workflow app\modules >nul 2>&1

echo.
echo Creating shared files...

type nul > app\shared\constants.py
type nul > app\shared\helpers.py
type nul > app\shared\validators.py
type nul > app\shared\exceptions.py
type nul > app\shared\models.py
type nul > app\shared\utils.py
type nul > app\shared\__init__.py

echo.
echo =====================================
echo Architecture updated successfully.
echo =====================================
pause