@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo -------------------------------------------------------
echo   Проверка функций Task 1 (typeof selectTasks)
echo -------------------------------------------------------
set ELECTRON_RUN_AS_NODE=1
if exist "check-function.js" (
    "C:\Users\user\AppData\Local\Programs\Microsoft VS Code\Code.exe" check-function.js
) else (
    "C:\Users\user\AppData\Local\Programs\Microsoft VS Code\Code.exe" practice-07\check-function.js
)
pause
