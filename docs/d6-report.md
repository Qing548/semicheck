# D6 端到端报告说明

- 模块：`src/semicheck/report/generate.py`
- 流水线：BOM CSV 解析 → 器件类别识别 → 热降额估算（有参数才算）→ 中文 Markdown 体检报告
- 样例输出：`examples/sample_report.md`

## 边界

- 热参数缺失行标待补参数，不编造 P/θja/Tj_max。
- 未识别器件单独提示人工确认。
- 报告是体检提示，不替代数据手册核验与实测。
