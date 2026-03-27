@echo off
REM Keeps cmd open after Python exits (success or fail).
title ALAN_Trader keep_open
chcp 65001 >nul
cd /d D:\Academic\ALAN_Trader
set "ALAN_THS_PW=CHANGE_ME"
set ALAN_MIN_CASH=50000
REM set "THS_EXE=C:\path\to\xiadan.exe"
where python >nul 2>&1
if errorlevel 1 (
  cmd /k py -3 -u start_realtime.py
) else (
  cmd /k python -u start_realtime.py
)
