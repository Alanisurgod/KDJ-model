# ALAN_Trader 零基础操作手册

> 工程路径：`D:\Academic\ALAN_Trader`  
> 截图：以下标注 **[截图占位]** 处，请你在本机对应界面截一张图替换说明（打印版可粘贴到 Word 再导出 PDF）。

---

## 一、环境准备（约 5 分钟）

1. 已安装 **Python 3**（安装时勾选 **Add Python to PATH**）。  
2. 打开 **PowerShell**，执行：

```powershell
cd D:\Academic\ALAN_Trader
python -m pip install -r requirements.txt
```

3. 若曾报缺 **`win32api`**，执行：`python -m pip install pywin32`。

**[截图占位：PowerShell 中 pip install 成功、无红色报错]**

---

## 二、同花顺虚拟盘

1. 安装 **同花顺网上股票交易系统**（含 `xiadan.exe`）。  
2. 打开软件，登录 **模拟 / 虚拟盘**（勿用实盘做测试）。  
3. 保持交易窗口开启。

**[截图占位：同花顺主界面左上角或账户区显示为模拟/虚拟]**

---

## 三、一键准备数据与回测（可选）

双击 **`run_all.bat`**（若存在）或按项目内说明运行 `data\pro_market_download.py` 与 `backtest\pro_backtest.py`。  
纯量化副本见 **`D:\Academic\ALAN_PureModel\run_pure.bat`**（无交易接口）。

---

## 四、实盘/虚拟自动交易启动

1. 用记事本编辑 **`auto_password.local.bat`**：  
   - `set "ALAN_THS_PW=你的密码"`  
   - `set ALAN_VIRTUAL_OK=1`（确认虚拟盘）  
2. 双击 **`auto_password.local.bat`**（内部调用 **`start_realtime.py`**）。  
3. 黑窗口**不要关**；停止时在该窗口按 **`Ctrl + C`**。

**[截图占位：黑色窗口中出现「使用同花顺程序: ...xiadan.exe」且无红色 Traceback]**

---

## 五、每日监控（约 1 分钟）

1. 打开 **`D:\Academic\ALAN_Trader\realtime_log.txt`**，看最近是否有「扫描 / 买入 / 卖出」记录。  
2. 打开同花顺，查看 **当日委托 / 持仓** 是否与策略预期大致一致。

**[截图占位：realtime_log.txt 最后几行内容（打码密码）]**

---

## 六、常见问题

| 现象 | 处理 |
|------|------|
| **bat 闪退** | 用 **`start_realtime.py`** 的异常捕获；或 **`run_realtime_keep_open.bat`**；勿用 `cd /d` 在 PowerShell 里，应 `cd D:\...` |
| **未检测到虚拟盘** | 在 bat 中加 **`set ALAN_VIRTUAL_OK=1`**；测试脚本 **`test_virtual_connection.py`** 会自动设为 1 |
| **无信号 / 无委托** | 非交易日或当日无 KDJ 信号时**正常**；纪律策略不会每天都有单 |
| **同花顺要验证码** | 自动化易触发风控；人在旁可手动输入；长期建议考虑 API 通道 |
| **找不到 xiadan.exe** | 程序会尝试自动发现；仍失败则在 bat 中设置 **`set "THS_EXE=...\xiadan.exe"`** |

---

## 七、扩容与实盘（5 万 → 50 万思路）

1. **虚拟盘**验证策略与路径无误。  
2. **小资金实盘**（如 5 万级）：检查佣金、滑点、涨跌停是否可成交。  
3. 逐步放大至 **50 万级**：分拆账户/控制单票上限、定期复盘 `backtest_results.xlsx` 与 `realtime_log.txt`。  
4. **风险提示**：历史回测不代表未来收益；极端单股 CAGR 多为小样本，以组合指标为准。

---

## 八、相关文件

| 文件 | 说明 |
|------|------|
| `start_realtime.py` | 启动调度（15:05 更新、15:10 交易） |
| `test_virtual_connection.py` | 连通性测试（不下单） |
| `test_auto_trade_once.py` | 一次性执行下单（虚拟盘慎用） |
| `reports/ALAN_Trader_投资报告.md` | 投资报告（含 500 只数据引用） |
| `reports/backtest_500_full.csv` | 500 只回测明细 |

---

*修订日期以文件保存时间为准。*
