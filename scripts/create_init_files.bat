@echo off
title RadPilot __init__.py Creator

echo Creating __init__.py files...

type nul > ..\app\__init__.py
type nul > ..\app\core\__init__.py
type nul > ..\app\core\interfaces\__init__.py

type nul > ..\app\services\__init__.py
type nul > ..\app\services\config\__init__.py
type nul > ..\app\services\logger\__init__.py
type nul > ..\app\services\database\__init__.py
type nul > ..\app\services\word\__init__.py
type nul > ..\app\services\gmail\__init__.py
type nul > ..\app\services\speech\__init__.py
type nul > ..\app\services\ai\__init__.py
type nul > ..\app\services\backup\__init__.py
type nul > ..\app\services\updater\__init__.py
type nul > ..\app\services\notification\__init__.py
type nul > ..\app\services\scheduler\__init__.py

type nul > ..\app\modules\__init__.py
type nul > ..\app\modules\patient\__init__.py
type nul > ..\app\modules\viewer\__init__.py
type nul > ..\app\modules\platforms\__init__.py
type nul > ..\app\modules\templates\__init__.py
type nul > ..\app\modules\reports\__init__.py
type nul > ..\app\modules\speech\__init__.py
type nul > ..\app\modules\automation\__init__.py
type nul > ..\app\modules\verification\__init__.py
type nul > ..\app\modules\learning\__init__.py
type nul > ..\app\modules\knowledge\__init__.py
type nul > ..\app\modules\macros\__init__.py
type nul > ..\app\modules\ai\__init__.py

type nul > ..\app\ui\__init__.py
type nul > ..\app\ui\dashboard\__init__.py
type nul > ..\app\ui\settings\__init__.py
type nul > ..\app\ui\dialogs\__init__.py
type nul > ..\app\ui\widgets\__init__.py
type nul > ..\app\ui\toolbar\__init__.py
type nul > ..\app\ui\statusbar\__init__.py

type nul > ..\app\utils\__init__.py

echo.
echo ========================================
echo All __init__.py files created.
echo ========================================
pause