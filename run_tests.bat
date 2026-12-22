@echo off
rem run_tests.bat            all tests
rem run_tests.bat smoke      only the smoke group
chcp 65001 >nul
set PYTHONUTF8=1
cd /d "%~dp0"
where py >nul 2>nul && (set "PY=py -3") || (set "PY=python")
if not exist .venv\Scripts\python.exe (
    echo Installing packages, please wait...
    %PY% -m venv .venv
    .venv\Scripts\python -m pip install -q -r requirements.txt
)
if "%~1"=="" (
    .venv\Scripts\python -m pytest
) else (
    .venv\Scripts\python -m pytest -m %1
)
pause
