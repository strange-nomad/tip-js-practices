@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo -------------------------------------------------------
echo   KR4 Task 4 Demo: Store and DB Integration Tests
echo -------------------------------------------------------
set ELECTRON_RUN_AS_NODE=1
"C:\Users\user\AppData\Local\Programs\Microsoft VS Code\Code.exe" --experimental-sqlite --test practice-12\checks\store.test.js
pause
