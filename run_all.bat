@echo off
chcp 65001 >nul
cd /d D:\Academic\ALAN_Trader
if not exist data mkdir data
python -m pip install -r requirements.txt
python data\pro_market_download.py
python backtest\pro_backtest.py
echo 回测完成，按任意键启动实时交易（需已登录同花顺客户端）
pause
python realtime\kdj_realtime.py
