import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from semicheck.importers.bom_csv import parse_bom_csv
from semicheck.rules.device_risk import classify_bom, classify_part

ROOT = Path(__file__).resolve().parents[1]


def test_each_category():
    assert classify_part("IRLZ44N")["category"] == "mosfet"
    assert classify_part("SS34")["category"] == "diode"
    assert classify_part("AMS1117-3.3")["category"] == "ldo"
    assert classify_part("MP1584EN")["category"] == "dc_dc"


def test_unknown_not_guessed():
    r = classify_part("GRM188R61H104KA93")
    assert r["category"] == "unknown"
    assert r["rule"] == "no-match"


def test_case_and_space_tolerant():
    assert classify_part(" ams1117-3.3 ")["category"] == "ldo"
    assert classify_part("irlz44n")["category"] == "mosfet"


def test_result_carries_basis():
    r = classify_part("SS34")
    assert r["rule"] and "SS34" in r["basis"]


def test_sample_bom_end_to_end():
    rows = classify_bom(parse_bom_csv(ROOT / "examples" / "sample_bom.csv"))
    cats = [r["category"] for r in rows]
    assert cats == ["mosfet", "diode", "ldo", "dc_dc", "unknown", "unknown"]
