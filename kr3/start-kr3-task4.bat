@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo -------------------------------------------------------
echo   KR3 Task 4 Demo: Server Validation POST /api/tasks
echo -------------------------------------------------------
set ELECTRON_RUN_AS_NODE=1
if exist "run_task4_demo.js" (
    "C:\Users\user\AppData\Local\Programs\Microsoft VS Code\Code.exe" run_task4_demo.js
) else (
    "C:\Users\user\AppData\Local\Programs\Microsoft VS Code\Code.exe" kr3\run_task4_demo.js
)
pause
