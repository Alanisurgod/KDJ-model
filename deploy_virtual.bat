@echo off
title ALAN_Trader deploy
chcp 65001 >nul
cd /d D:\Academic\ALAN_Trader
if not exist "realtime\kdj_realtime.py" (
  echo [ERROR] Folder wrong. Need D:\Academic\ALAN_Trader
  pause
  exit /b 1
)
echo.
echo === ALAN_Trader startup ===
echo 1. Check Tonghuashun is logged in (virtual/sim), then press a key...
pause
echo 2. pip install...
where python >nul 2>&1
if errorlevel 1 (
  py -3 -m pip install -r requirements.txt
) else (
  python -m pip install -r requirements.txt
)
echo pip exit %ERRORLEVEL%
pause
echo 3. Start realtime (errors will show here).
where python >nul 2>&1
if errorlevel 1 (
  py -3 -u start_realtime.py
) else (
  python -u start_realtime.py
)
echo.
echo Python exit code %ERRORLEVEL%
pause
