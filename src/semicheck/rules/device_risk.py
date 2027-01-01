"""Device category classification for SemiCheck (D4, positioning-neutral).

Classifies parsed BOM rows into MOSFET / diode / LDO / DC-DC / unknown
by part-number prefix and keyword rules. Unknown parts are labelled
explicitly, never guessed. Each result carries the rule that matched
so later parameter checks can attach evidence.
"""
from __future__ import annotations

# (category, rule_id, prefixes) — matched on normalized part number start.
_PREFIX_RULES = [
    ("mosfet", "prefix:ir", ("IRF", "IRL", "IRLML", "IRFR")),
    ("mosfet", "prefix:ao", ("AO340", "AON", "AOD")),
    ("mosfet", "prefix:si", ("SI23", "SI34", "SI44", "SI49", "SI71", "SI72", "SI73", "SI74", "SI75", "SI76", "SI78", "SI79", "SI80", "SI81", "SI82", "SI84", "SI86", "SI87", "SI88", "SI89", "SI91", "SI92", "SI94", "SI96", "SI97", "SI98", "SI99")),
    ("diode", "prefix:ss", ("SS12", "SS14", "SS16", "SS24", "SS26", "SS34", "SS36", "SS54", "SS56")),
    ("diode", "prefix:1n", ("1N4148", "1N400", "1N581", "1N582")),
    ("diode", "prefix:bat", ("BAT54", "BAT43")),
    ("ldo", "prefix:ams1117", ("AMS1117",)),
    ("ldo", "prefix:lm1117", ("LM1117",)),
    ("ldo", "prefix:ht73", ("HT733", "HT735")),
    ("ldo", "prefix:me6211", ("ME6211",)),
    ("ldo", "prefix:xc6206", ("XC6206",)),
    ("dc_dc", "prefix:mp15", ("MP1584", "MP2307", "MP2315")),
    ("dc_dc", "prefix:lm2596", ("LM2596",)),
    ("dc_dc", "prefix:xl40", ("XL400", "XL401", "XL600")),
    ("dc_dc", "prefix:tps54", ("TPS54", "TPS56", "TPS61", "TPS62")),
    ("dc_dc", "prefix:sy80", ("SY808", "SY811")),
]

_KEYWORD_RULES = [
    ("mosfet", "keyword:mosfet", ("MOSFET",)),
    ("diode", "keyword:diode", ("DIODE", "SCHOTTKY")),
    ("ldo", "keyword:ldo", ("LDO", "LINEAR REGULATOR")),
    ("dc_dc", "keyword:buck", ("BUCK", "BOOST", "DC-DC", "DCDC")),
]


def _normalize(part: str) -> str:
    return "".join(part.split()).upper()


def classify_part(part: str) -> dict:
    """Return {category, rule, basis} for one part number."""
    norm = _normalize(part)
    if not norm:
        return {"category": "unknown", "rule": "empty", "basis": "empty part number"}
    for category, rule, prefixes in _PREFIX_RULES:
        for prefix in prefixes:
            if norm.startswith(prefix):
                return {
                    "category": category,
                    "rule": rule,
                    "basis": f"part {norm} starts with {prefix}",
                }
    for category, rule, keywords in _KEYWORD_RULES:
        for kw in keywords:
            if kw in norm:
                return {
                    "category": category,
                    "rule": rule,
                    "basis": f"part {norm} contains {kw}",
                }
    return {
        "category": "unknown",
        "rule": "no-match",
        "basis": f"no rule matched {norm}; labelled unknown, not guessed",
    }


def classify_bom(rows: list[dict]) -> list[dict]:
    """Attach category/rule/basis to each parsed BOM row (new dicts)."""
    out = []
    for row in rows:
        result = dict(row)
        result.update(classify_part(row.get("part", "")))
        out.append(result)
    return out
