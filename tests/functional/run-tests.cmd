@echo off
rem Runs the Humanize functional tests. Results go to results.zip in this folder.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0run-tests.ps1"
echo.
echo Finished. You can close this window.
pause
