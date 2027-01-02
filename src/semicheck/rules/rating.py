"""Datasheet rating verification for SemiCheck (D7, positioning-neutral).

Checks operating voltage/current against absolute-maximum and
recommended limits supplied by the caller with an evidence source.
Missing parameters or source => 待补, never a pass. No datasheet
values are invented or fetched here.
"""
from __future__ import annotations


def check_rating(part: str, operating: float | None,
                 abs_max: float | None, recommended_max: float | None,
                 source: str | None, unit: str = "V") -> dict:
    base = {"part": part, "unit": unit, "source": source}
    if operating is None or abs_max is None or recommended_max is None:
        return {**base, "level": "待补", "margin_pct": None,
                "basis": "缺工作值/绝对最大额定/推荐上限，不判通过"}
    if not source:
        return {**base, "level": "待补", "margin_pct": None,
                "basis": "缺证据来源，不判通过"}
    if abs_max <= 0 or recommended_max <= 0 or operating < 0:
        raise ValueError("operating must be >= 0 and limits > 0")
    margin_pct = round((abs_max - operating) / abs_max * 100, 2)
    if operating > abs_max:
        level, basis = "red", f"工作值{operating}{unit}超绝对最大额定{abs_max}{unit}"
    elif operating > recommended_max or margin_pct < 10:
        level = "yellow"
        basis = (f"工作值{operating}{unit}，推荐上限{recommended_max}{unit}，"
                 f"对绝对最大额定裕量{margin_pct}%")
    else:
        level = "green"
        basis = (f"工作值{operating}{unit}在推荐上限{recommended_max}{unit}内，"
                 f"裕量{margin_pct}%")
    return {**base, "level": level, "margin_pct": margin_pct, "basis": basis}
