@echo off
title RadPilot Kernel Generator

cd /d "%~dp0\.."

echo ==========================================
echo      RADPILOT KERNEL GENERATOR
echo ==========================================

mkdir scripts\templates\kernel 2>nul

echo Creating Kernel Templates...

type nul > scripts\templates\kernel\kernel.py.tpl
type nul > scripts\templates\kernel\event_manager.py.tpl
type nul > scripts\templates\kernel\service_registry.py.tpl
type nul > scripts\templates\kernel\plugin_loader.py.tpl
type nul > scripts\templates\kernel\workflow_engine.py.tpl
type nul > scripts\templates\kernel\automation_engine.py.tpl
type nul > scripts\templates\kernel\startup.py.tpl
type nul > scripts\templates\kernel\shutdown.py.tpl
type nul > scripts\templates\kernel\logger.py.tpl
type nul > scripts\templates\kernel\config.py.tpl
type nul > scripts\templates\kernel\exception_manager.py.tpl
type nul > scripts\templates\kernel\bootstrap.py.tpl

echo.

echo Kernel Templates Ready.

pause