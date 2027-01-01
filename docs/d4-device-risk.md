# D4 器件类别识别说明

- 模块：`src/semicheck/rules/device_risk.py`
- 输入：D3 BOM 解析结果（位号/型号/封装/数量/厂商）
- 输出：每行附加 category（mosfet/diode/ldo/dc_dc/unknown）、命中的规则 id 与依据 basis

## 规则来源

型号前缀规则表，覆盖样例与常见通用型号（IR/AO/SI 系列 MOSFET、SS/1N/BAT 二极管、AMS1117 等 LDO、MP/LM2596/XL/TPS DC-DC），加少量关键词规则。

## 已知边界

- 只靠型号识别：同前缀不同器件、厂商改名、国产替代型号可能误判或落 unknown。
- unknown 明确标注不硬猜，后续接参数规则时 unknown 行单独提示人工确认。
- 类别识别不等于参数核验，耐压/电流/热降额在后续规则层做，结论必须带数据手册证据。

## 扩展

新厂商型号往前缀表加一行并补测试；参数规则按 category 分发，每条结论保留 rule 与 basis 方便挂证据。
