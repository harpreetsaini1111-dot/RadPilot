@echo off
title RadPilot Core Lock

cd /d "%~dp0\.."

echo ============================================
echo         RADPILOT CORE LOCK v1.0
echo ============================================
echo.

mkdir developer\architecture 2>nul

(
echo ====================================================
echo RADPILOT CORE LOCK
echo ====================================================
echo.
echo Version : 1.0
echo Date    : %date%
echo.
echo LOCKED FILES
echo.
echo app\core\kernel.py
echo app\core\service_registry.py
echo app\core\app_manager.py
echo app\core\automation_engine.py
echo app\core\workflow_engine.py
echo app\core\event_manager.py
echo app\core\plugin_loader.py
echo.
echo ----------------------------------------------------
echo.
echo ALLOWED CHANGES
echo.
echo * Bug Fixes
echo * Logging Improvements
echo * Documentation
echo * Performance Improvements
echo * New Methods ^(Non-breaking^)
echo.
echo ----------------------------------------------------
echo.
echo NOT ALLOWED
echo.
echo * Rename Public Methods
echo * Remove Methods
echo * Change Method Signatures
echo * Move Locked Files
echo * Break API Compatibility
echo.
echo ====================================================
echo CORE LOCK ENABLED
echo ====================================================
) > developer\architecture\CORE_LOCK.md

echo.
echo Creating Version File...

(
echo CORE_VERSION=1.0
echo STATUS=LOCKED
echo DATE=%date%
echo TIME=%time%
) > developer\architecture\core.lock

echo.
echo ============================================
echo Core Locked Successfully
echo ============================================
echo.

echo Created:
echo.
echo developer\architecture\CORE_LOCK.md
echo developer\architecture\core.lock
echo.

pause