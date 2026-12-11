@echo off
title Gysta website - email setup
cd /d "%~dp0backend"

where node >nul 2>nul
if errorlevel 1 (
  echo.
  echo  Node.js is not installed on this computer.
  echo  Opening the download page: install the "LTS" version, then double-click setup-email.bat again.
  echo.
  start "" "https://nodejs.org/en/download"
  pause
  exit /b 1
)

if not exist "node_modules" (
  echo Installing the backend - first run only, this takes a minute...
  call npm install --no-audit --no-fund
  if errorlevel 1 (
    echo.
    echo  Installation failed. Check your internet connection and try again.
    pause
    exit /b 1
  )
)

node scripts\setup-email.js
echo.
pause
