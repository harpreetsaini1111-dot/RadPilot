@echo off
title RadPilot Project Cleanup

cd /d "%~dp0\.."

echo ============================================
echo        RADPILOT PROJECT CLEANUP
echo ============================================
echo.

echo [1/6] Removing accidental nested scripts folder...

if exist "scripts\tools\scripts" (
    ren "scripts\tools\scripts" "scripts_backup"
    echo    OK - Renamed to scripts_backup
) else (
    echo    OK - No nested scripts folder found
)

echo.
echo [2/6] Removing duplicate generator folder...

if exist "scripts\generators" (
    ren "scripts\generators" "generators_backup"
    echo    OK - Renamed to generators_backup
) else (
    echo    OK - No duplicate generator folder found
)

echo.
echo [3/6] Removing typo file...

if exist "app\core\ervice_registry.py" (
    ren "app\core\ervice_registry.py" "ervice_registry.py.bak"
    echo    OK - Typo file renamed
) else (
    echo    OK - Typo file not found
)

echo.
echo [4/6] Removing Python cache folders...

for /d /r %%d in (__pycache__) do (
    echo    Removing %%d
    rmdir /s /q "%%d"
)

echo.
echo [5/6] Removing *.pyc files...

del /s /q *.pyc >nul 2>&1

echo.
echo [6/6] Updating .gitignore...

(
echo __pycache__/
echo *.pyc
echo .pytest_cache/
echo .ruff_cache/
echo *.log
)> .gitignore.new

if exist ".gitignore" (
    type .gitignore >> .gitignore.new
)

move /y .gitignore.new .gitignore >nul

echo.
echo ============================================
echo          CLEANUP COMPLETE
echo ============================================
echo.

echo Please review:
echo.
echo   scripts\tools\
echo   app\core\
echo.
echo Backup folders:
echo.
echo   generators_backup
echo   scripts_backup
echo.

pause