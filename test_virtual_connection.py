"""
虚拟盘连通性测试：连接同花顺 → 安全检查 → 扫描 KDJ 信号（不下单）。
在 PowerShell 中（先 cd 到项目目录）：

  cd D:\\Academic\\ALAN_Trader
  $env:ALAN_THS_PW=\"你的密码\"
  python test_virtual_connection.py

可选：手动指定 xiadan.exe 时再加 $env:THS_EXE=\"...\"
不设 ALAN_THS_PW 则会在终端询问密码。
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
    import getpass

    # 仅本测试脚本：ALAN_VIRTUAL_OK 未设或为空时默认=1（避免主窗标题无「虚拟」字样误杀）。
    # 若 bat 里写了 set ALAN_VIRTUAL_OK= 但后面没写 1，环境变量为空字符串，这里也会补上。
    _vo = os.environ.get("ALAN_VIRTUAL_OK", "").strip().lower()
    if _vo in ("0", "false", "no"):
        pass
    elif _vo not in ("1", "true", "yes", "on"):
        os.environ["ALAN_VIRTUAL_OK"] = "1"
        print(
            "[test] 已自动 ALAN_VIRTUAL_OK=1（仅 test_virtual_connection）。"
            "直接运行 py、未走 bat 时也会生效。",
            flush=True,
        )

    pw = os.environ.get("ALAN_THS_PW", "").strip()
    if not pw:
        pw = getpass.getpass("同花顺交易密码（不显示）: ").strip()

    from realtime.kdj_realtime import KDJRealtime

    print("--- 1/3 连接同花顺客户端 ---")
    r = KDJRealtime(pw)
    print("    OK")

    print("--- 2/3 虚拟盘安全检查 ---")
    r.safety_check()
    print("    OK（见 realtime_log.txt）")

    print("--- 3/3 扫描信号（不下单）---")
    sig = r.scan_signals()
    print(f"    今日信号数量: {len(sig)}")
    if sig:
        for i, (code, act) in enumerate(list(sig.items())[:10]):
            print(f"      {code} -> {act}")
        if len(sig) > 10:
            print(f"      ... 共 {len(sig)} 条")
    else:
        print("      无买卖信号（正常：多数时候为空）")

    print()
    print("=== 测试通过：程序可用。正式跑策略请用 start_realtime.py（15:10 可能下单）===")


if __name__ == "__main__":
    try:
        main()
    except BaseException:
        traceback.print_exc()
        print()
        input("Press Enter to close...")
        sys.exit(1)
