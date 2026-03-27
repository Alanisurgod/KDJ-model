@echo off
title ALAN_Trader
chcp 65001 >nul
cd /d D:\Academic\ALAN_Trader
set "ALAN_THS_PW=CHANGE_ME"
set ALAN_MIN_CASH=100000
set ALAN_VIRTUAL_OK=1
REM set "THS_EXE=C:\path\to\xiadan.exe"
where python >nul 2>&1
if errorlevel 1 (
  py -3 -u start_realtime.py
) else (
  python -u start_realtime.py
)
echo Exit %ERRORLEVEL%
pause
