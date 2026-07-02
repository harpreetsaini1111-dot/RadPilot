@echo off
title RadPilot RP-003 Setup

cd /d "%~dp0\.."

echo.
echo =====================================
echo     RadPilot Sprint RP-003 Setup
echo =====================================
echo.

echo Creating folders...

mkdir scripts\tools\create 2>nul
mkdir scripts\tools\health 2>nul
mkdir scripts\tools\repair 2>nul
mkdir scripts\tools\templates 2>nul
mkdir scripts\logs 2>nul

echo Creating Python files...

type nul > scripts\tools\create\service_creator.py
type nul > scripts\tools\create\test_creator.py
type nul > scripts\tools\create\__init__.py

type nul > scripts\tools\health\health_check.py
type nul > scripts\tools\health\__init__.py

type nul > scripts\tools\repair\repair.py
type nul > scripts\tools\repair\scanner.py
type nul > scripts\tools\repair\validator.py
type nul > scripts\tools\repair\report.py
type nul > scripts\tools\repair\__init__.py

echo.

echo =====================================
echo Setup Completed Successfully.
echo =====================================

pause