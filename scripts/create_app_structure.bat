@echo off
title RadPilot App Structure Creator

echo ==========================================
echo      Creating RadPilot App Structure
echo ==========================================

REM ===== Root App Folders =====
mkdir ..\app\core
mkdir ..\app\services
mkdir ..\app\modules
mkdir ..\app\ui
mkdir ..\app\utils

REM ===== Core =====
mkdir ..\app\core\interfaces

REM ===== Services =====
mkdir ..\app\services\config
mkdir ..\app\services\logger
mkdir ..\app\services\database
mkdir ..\app\services\word
mkdir ..\app\services\gmail
mkdir ..\app\services\speech
mkdir ..\app\services\ai
mkdir ..\app\services\backup
mkdir ..\app\services\updater
mkdir ..\app\services\notification
mkdir ..\app\services\scheduler

REM ===== Modules =====
mkdir ..\app\modules\patient
mkdir ..\app\modules\viewer
mkdir ..\app\modules\platforms
mkdir ..\app\modules\templates
mkdir ..\app\modules\reports
mkdir ..\app\modules\speech
mkdir ..\app\modules\automation
mkdir ..\app\modules\verification
mkdir ..\app\modules\learning
mkdir ..\app\modules\knowledge
mkdir ..\app\modules\macros
mkdir ..\app\modules\ai

REM ===== UI =====
mkdir ..\app\ui\dashboard
mkdir ..\app\ui\settings
mkdir ..\app\ui\dialogs
mkdir ..\app\ui\widgets
mkdir ..\app\ui\toolbar
mkdir ..\app\ui\statusbar

echo.
echo ==========================================
echo       App Structure Created Successfully
echo ==========================================
pause