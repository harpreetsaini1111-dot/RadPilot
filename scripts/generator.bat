@echo off
title RadPilot Generator

echo =====================================
echo RadPilot Generator
echo =====================================

echo Current Folder:
cd

echo.

echo Running Python...
echo.

py "%~dp0tools\generator.py" %*

echo.
pause