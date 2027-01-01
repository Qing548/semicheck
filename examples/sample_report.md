# SemiCheck 半导体设计体检报告

- BOM 来源：`examples/sample_bom.csv`
- 器件行数：6
- 环境温度假设：25.0°C

| 位号 | 型号 | 封装 | 数量 | 厂商 | 类别 | 识别依据 | 热降额 |
|---|---|---|---|---|---|---|---|
| Q1 | IRLZ44N | TO-220 | 1 | Infineon | MOSFET | part IRLZ44N starts with IRL | 🟢 绿 Tj≈105.0°C 裕量45.0°C |
| D1 | SS34 | SMA | 2 | Vishay | 二极管 | part SS34 starts with SS34 | 待补参数（P/θja/Tj_max） |
| U1 | AMS1117-3.3 | SOT-223 | 1 | AMS | LDO | part AMS1117-3.3 starts with AMS1117 | 待补参数（P/θja/Tj_max） |
| U2 | MP1584EN | SOIC-8 | 1 | MPS | DC-DC | part MP1584EN starts with MP1584 | 待补参数（P/θja/Tj_max） |
| C1 | GRM188R61H104KA93 | 0603 | 4 | Murata | 未识别 | no rule matched GRM188R61H104KA93; labelled unknown, not guessed | 待补参数（P/θja/Tj_max） |
| R1 | RC0603FR-0710KL | 0603 | 2 | Yageo | 未识别 | no rule matched RC0603FR-0710KL; labelled unknown, not guessed | 待补参数（P/θja/Tj_max） |

## 说明

- 未识别器件 C1, R1 需人工确认，不硬猜类别。
- 热降额参数必须来自数据手册或用户输入，缺参数行不估算。
- 本报告为体检提示，不替代数据手册核验与实测。
