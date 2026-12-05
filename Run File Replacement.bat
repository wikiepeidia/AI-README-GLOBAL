@echo off
setlocal
python "%~dp0File replacement.py"
set "app_exit=%errorlevel%"
if not "%app_exit%"=="0" pause
exit /b %app_exit%
