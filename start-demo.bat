@echo off
title Gysta website - demo (forms + demo inbox)
cd /d "%~dp0backend"

where node >nul 2>nul
if errorlevel 1 (
  echo.
  echo  Node.js is not installed on this computer.
  echo  Opening the download page: install the "LTS" version, then double-click start-demo.bat again.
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

if not exist ".env" if not exist ".no-email-setup" (
  echo.
  echo  Do you also want each demo email delivered to the real inbox, info@gystaglobalsolutions.com?
  echo  You need the app password of the mailbox that sends them. You can also do this later with setup-email.bat.
  echo.
  choice /c YN /m "Set up real email delivery now"
  if errorlevel 2 (
    type nul > ".no-email-setup"
  ) else (
    node scripts\setup-email.js
  )
)

echo.
echo  Starting the Gysta website in DEMO MODE...
echo  Your browser will open the website and the demo inbox. Close this window to stop.
echo.
node src\server.js --demo --open
pause
