@echo off
title ALAN_Trader
chcp 65001 >nul
cd /d D:\Academic\ALAN_Trader
if not exist "start_realtime.py" (
  echo [ERROR] Run from D:\Academic\ALAN_Trader
  pause
  exit /b 1
)

REM 把 CHANGE_ME 改成你的交易密码；THS_EXE 可不写（自动找 xiadan.exe）
set "ALAN_THS_PW=CHANGE_ME"
set ALAN_MIN_CASH=50000
REM set "THS_EXE=C:\path\to\xiadan.exe"
REM 虚拟盘主窗常无「虚拟」字样，必须保留下一行，否则会报 AssertionError
set ALAN_VIRTUAL_OK=1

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
