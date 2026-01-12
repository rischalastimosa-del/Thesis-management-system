@echo off
title Thesis System Orchestrator

echo Checking for Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in your PATH.
    pause
    exit /b
)

echo Checking for Orchestrator script...
if not exist "scripts\orchestrator.py" (
    echo [ERROR] Could not find scripts\orchestrator.py
    echo Are you running this from the root folder?
    dir /b
    pause
    exit /b
)

echo Launching Orchestrator...
python scripts\orchestrator.py

echo.
echo [PROCESS FINISHED]
pause