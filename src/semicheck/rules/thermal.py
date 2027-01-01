"""Thermal derating estimation for SemiCheck (D5, positioning-neutral).

Estimates junction temperature Tj = Ta + P * theta_ja and a red/yellow/
green margin against Tj_max. All inputs are explicit assumptions; the
result carries them so a report can show its basis. No datasheet values
are invented here — callers pass P, theta_ja and Tj_max from evidence.
"""
from __future__ import annotations


def estimate_junction_temp(power_w: float, theta_ja_c_per_w: float,
                           ambient_c: float = 25.0) -> float:
    if power_w < 0:
        raise ValueError(f"power_w must be >= 0, got {power_w}")
    if theta_ja_c_per_w <= 0:
        raise ValueError(f"theta_ja must be > 0, got {theta_ja_c_per_w}")
    return ambient_c + power_w * theta_ja_c_per_w


def thermal_margin(power_w: float, theta_ja_c_per_w: float,
                   tj_max_c: float, ambient_c: float = 25.0) -> dict:
    """Return Tj estimate, margin and level.

    green: margin >= 25 C; yellow: 10 <= margin < 25; red: margin < 10
    (including over-temperature, margin negative).
    """
    if tj_max_c <= ambient_c:
        raise ValueError(f"tj_max_c ({tj_max_c}) must exceed ambient ({ambient_c})")
    tj = estimate_junction_temp(power_w, theta_ja_c_per_w, ambient_c)
    margin = tj_max_c - tj
    if margin >= 25:
        level = "green"
    elif margin >= 10:
        level = "yellow"
    else:
        level = "red"
    return {
        "tj_c": round(tj, 2),
        "tj_max_c": tj_max_c,
        "margin_c": round(margin, 2),
        "level": level,
        "assumptions": {
            "power_w": power_w,
            "theta_ja_c_per_w": theta_ja_c_per_w,
            "ambient_c": ambient_c,
            "formula": "Tj = Ta + P * theta_ja",
        },
    }
