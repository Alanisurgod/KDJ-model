"""
【最后一次自动交易联调】按当前 KDJ 信号在虚拟盘真实委托一次（与 start_realtime 的 execute 相同逻辑）。

⚠ 仅在确认已登录同花顺虚拟盘时使用。若当日有买入/卖出信号，会真的下单。

用法（PowerShell）：
  cd D:\\Academic\\ALAN_Trader
  $env:ALAN_THS_PW="你的密码"
  $env:ALAN_VIRTUAL_OK="1"
  python test_auto_trade_once.py
"""
from __future__ import annotations

import os
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    if not os.environ.get("ALAN_THS_PW", "").strip():
        print("请先设置环境变量 ALAN_THS_PW")
        sys.exit(1)
    if os.environ.get("ALAN_VIRTUAL_OK", "").strip().lower() not in (
        "1",
        "true",
        "yes",
        "on",
    ):
        print("请先设置 ALAN_VIRTUAL_OK=1（确认当前为虚拟盘）")
        sys.exit(1)

    print(
        "\n>>> 即将执行一次 execute()：有信号则向虚拟盘下单。按 Ctrl+C 退出，回车继续...",
        flush=True,
    )
    try:
        input()
    except EOFError:
        pass

    from realtime.kdj_realtime import KDJRealtime

    pw = os.environ["ALAN_THS_PW"].strip()
    r = KDJRealtime(pw)
    r.safety_check()
    print("--- 执行 scan + 下单 ---", flush=True)
    r.execute()
    print("--- 完成。请打开同花顺查看委托/成交 ---", flush=True)


if __name__ == "__main__":
    try:
        main()
    except BaseException:
        traceback.print_exc()
        print()
        input("Press Enter to close...")
        sys.exit(1)
