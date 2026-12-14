@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo -------------------------------------------------------
echo   KR4 Task 3 Demo: Dynamic SQL + DB Table Output
echo -------------------------------------------------------
set ELECTRON_RUN_AS_NODE=1
"C:\Users\user\AppData\Local\Programs\Microsoft VS Code\Code.exe" --experimental-sqlite kr4\run_task3_demo.js
pause
