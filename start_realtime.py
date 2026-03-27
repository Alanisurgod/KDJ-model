"""
启动器：捕获导入阶段与运行阶段所有异常，按回车前窗口不关（避免黑窗闪退看不到报错）。
用法：python start_realtime.py
"""
import os
import sys
import traceback

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def _wait_exit():
    print()
    try:
        input("Press Enter to close this window...")
    except Exception:
        pass


if __name__ == "__main__":
    try:
        from realtime.kdj_realtime import main

        main()
    except SystemExit as e:
        if e.code not in (0, None):
            print("Exit code:", e.code)
            _wait_exit()
    except BaseException:
        traceback.print_exc()
        _wait_exit()
        sys.exit(1)
