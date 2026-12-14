@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo -------------------------------------------------------
echo   KR5 Task 4 Demo: Healthcheck + JSON Logger (PR14)
echo -------------------------------------------------------
set ELECTRON_RUN_AS_NODE=1
"C:\Users\user\AppData\Local\Programs\Microsoft VS Code\Code.exe" kr5\run_task4_demo.js
pause
