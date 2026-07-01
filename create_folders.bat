@echo off
title RadPilot File Creator

echo Creating root files...

type nul > README.md
type nul > LICENSE
type nul > CHANGELOG.md
type nul > ROADMAP.md
type nul > CONTRIBUTING.md
type nul > CODE_OF_CONDUCT.md
type nul > requirements.txt
type nul > main.py
type nul > .gitignore

echo Creating app files...

type nul > app\app.py
type nul > app\startup.py
type nul > app\version.py
type nul > app\constants.py

type nul > app\core\agent.py
type nul > app\core\app_manager.py
type nul > app\core\plugin_loader.py
type nul > app\core\workflow_engine.py
type nul > app\core\automation_engine.py
type nul > app\core\event_manager.py
type nul > app\core\folder_manager.py

type nul > app\ui\dashboard.py
type nul > app\ui\settings.py
type nul > app\ui\toolbar.py
type nul > app\ui\sidebar.py
type nul > app\ui\statusbar.py
type nul > app\ui\about.py

type nul > app\word\word_manager.py
type nul > app\word\template_loader.py
type nul > app\word\placeholder_engine.py
type nul > app\word\signature_manager.py
type nul > app\word\pdf_export.py

type nul > app\patient\patient_reader.py
type nul > app\patient\patient_validator.py
type nul > app\patient\patient_history.py

type nul > app\viewer\viewer_manager.py
type nul > app\viewer\weasis.py
type nul > app\viewer\radiant.py

type nul > app\platforms\platform_manager.py
type nul > app\platforms\imagebytes.py
type nul > app\platforms\mednet.py
type nul > app\platforms\nandico.py

type nul > app\speech\speech_manager.py
type nul > app\speech\dragon.py
type nul > app\speech\whisper.py

type nul > app\llm\llm_manager.py
type nul > app\llm\openai.py
type nul > app\llm\groq.py
type nul > app\llm\gemini.py
type nul > app\llm\prompt_builder.py

type nul > app\templates\template_manager.py
type nul > app\templates\template_mapper.py

type nul > app\automation\rule_engine.py
type nul > app\automation\instruction_engine.py
type nul > app\automation\scheduler.py

type nul > app\verification\patient_verification.py
type nul > app\verification\report_verification.py

type nul > app\quality\quality_checker.py

type nul > app\gmail\gmail_auth.py
type nul > app\gmail\gmail_download.py
type nul > app\gmail\gmail_send.py

type nul > app\macros\macro_manager.py

type nul > app\knowledge\knowledge_manager.py

type nul > app\learning\learning_engine.py

type nul > app\memory\memory_manager.py

type nul > app\database\database.py

type nul > app\logger\logger.py

type nul > app\scheduler\task_scheduler.py

type nul > app\settings\settings_manager.py

type nul > app\utils\helpers.py
type nul > app\utils\paths.py
type nul > app\utils\validators.py

echo Creating configuration files...

type nul > config\config.json
type nul > config\paths.json
type nul > config\platforms.json
type nul > config\templates.json
type nul > config\automation.json
type nul > config\plugins.json
type nul > config\speech.json
type nul > config\llm.json
type nul > config\gmail.json
type nul > config\workflow.json
type nul > config\user.json

echo Creating developer files...

type nul > developer\ideas\ideas.md
type nul > developer\bugs\bugs.md
type nul > developer\todo\todo.md
type nul > developer\meeting_notes\meeting.md
type nul > developer\release_notes\release.md
type nul > developer\experiments\experiments.md

echo Creating documentation...

type nul > docs\architecture\architecture.md
type nul > docs\api\api.md
type nul > docs\user_manual\manual.md
type nul > docs\developer_manual\developer.md
type nul > docs\roadmap\roadmap.md

echo Creating tests...

type nul > tests\unit\test_core.py
type nul > tests\unit\test_word.py
type nul > tests\unit\test_patient.py
type nul > tests\unit\test_templates.py
type nul > tests\integration\test_weasis.py
type nul > tests\integration\test_imagebytes.py
type nul > tests\integration\test_gmail.py
type nul > tests\batch\batch_test.py
type nul > tests\regression\regression_test.py
type nul > tests\performance\performance_test.py
type nul > tests\sandbox\sandbox_test.py

echo.
echo ===============================================
echo     RadPilot Project Files Created Successfully
echo ===============================================
pause