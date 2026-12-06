@echo off
rem Humanize diagnostics: detection pattern test and Claude Code skill listing (one short call).
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0diagnose.ps1"
echo.
echo Finished. You can close this window.
pause
