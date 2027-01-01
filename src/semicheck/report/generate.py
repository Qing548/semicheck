"""End-to-end Chinese checkup report for SemiCheck (D6, positioning-neutral).

Pipeline: BOM CSV -> device category -> thermal estimate (only where the
caller supplies power/theta/Tj_max) -> Markdown report. Missing thermal
inputs are reported as 待补参数, never invented.
"""
from __future__ import annotations

from semicheck.importers.bom_csv import parse_bom_csv
from semicheck.rules.device_risk import classify_bom
from semicheck.rules.thermal import thermal_margin

_LEVEL_CN = {"green": "🟢 绿", "yellow": "🟡 黄", "red": "🔴 红"}
_CAT_CN = {"mosfet": "MOSFET", "diode": "二极管", "ldo": "LDO",
           "dc_dc": "DC-DC", "unknown": "未识别"}


def build_report(bom_path, thermal_inputs: dict | None = None,
                 ambient_c: float = 25.0) -> str:
    """thermal_inputs: {ref: {power_w, theta_ja_c_per_w, tj_max_c}}"""
    thermal_inputs = thermal_inputs or {}
    rows = classify_bom(parse_bom_csv(bom_path))
    lines = [
        "# SemiCheck 半导体设计体检报告",
        "",
        f"- BOM 来源：`{bom_path}`",
        f"- 器件行数：{len(rows)}",
        f"- 环境温度假设：{ambient_c}°C",
        "",
        "| 位号 | 型号 | 封装 | 数量 | 厂商 | 类别 | 识别依据 | 热降额 |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        ti = thermal_inputs.get(r["ref"])
        if ti:
            t = thermal_margin(ti["power_w"], ti["theta_ja_c_per_w"],
                               ti["tj_max_c"], ambient_c)
            thermal = (f"{_LEVEL_CN[t['level']]} Tj≈{t['tj_c']}°C "
                       f"裕量{t['margin_c']}°C")
        else:
            thermal = "待补参数（P/θja/Tj_max）"
        lines.append(
            f"| {r['ref']} | {r['part']} | {r['package']} | {r['qty']} "
            f"| {r['vendor']} | {_CAT_CN[r['category']]} | {r['basis']} | {thermal} |"
        )
    unknown = [r["ref"] for r in rows if r["category"] == "unknown"]
    lines += ["", "## 说明", ""]
    if unknown:
        lines.append(f"- 未识别器件 {', '.join(unknown)} 需人工确认，不硬猜类别。")
    lines.append("- 热降额参数必须来自数据手册或用户输入，缺参数行不估算。")
    lines.append("- 本报告为体检提示，不替代数据手册核验与实测。")
    return "\n".join(lines) + "\n"
