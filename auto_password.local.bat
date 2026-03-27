@echo off
title ALAN_Trader
chcp 65001 >nul
cd /d D:\Academic\ALAN_Trader
if not exist "start_realtime.py" (
  echo [ERROR] Run from D:\Academic\ALAN_Trader
  pause
  exit /b 1
)

REM 把下面 CHANGE_ME 改成你的同花顺交易密码（只改等号后面）
set "ALAN_THS_PW=CHANGE_ME"
set ALAN_MIN_CASH=50000
set ALAN_VIRTUAL_OK=1
REM 若自动找不到 xiadan.exe 再取消下一行注释并填路径
REM set "THS_EXE=D:\Program\同花顺\xiadan.exe"

echo Starting...
where python >nul 2>&1
if errorlevel 1 (
  py -3 -u start_realtime.py
) else (
  python -u start_realtime.py
)
echo.
echo Exit code %ERRORLEVEL%
pause
