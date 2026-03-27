@echo off
title ALAN_Trader
chcp 65001 >nul
cd /d D:\Academic\ALAN_Trader
if not exist "start_realtime.py" (
  echo [ERROR] Run from D:\Academic\ALAN_Trader
  pause
  exit /b 1
)

REM Edit CHANGE_ME. THS_EXE = full path to xiadan.exe
set "ALAN_THS_PW=CHANGE_ME"
set ALAN_MIN_CASH=50000
set "THS_EXE=C:\CHANGE_ME_TO\xiadan.exe"

echo Starting... (if window used to close instantly, use start_realtime.py)
where python >nul 2>&1
if errorlevel 1 (
  py -3 -u start_realtime.py
) else (
  python -u start_realtime.py
)
echo.
echo Exit code %ERRORLEVEL%
pause
