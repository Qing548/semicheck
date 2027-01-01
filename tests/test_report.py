import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from semicheck.report.generate import build_report

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "examples" / "sample_bom.csv"


def test_report_contains_all_rows():
    md = build_report(SAMPLE)
    for ref in ("Q1", "D1", "U1", "U2", "C1", "R1"):
        assert ref in md
    assert "器件行数：6" in md


def test_categories_in_report():
    md = build_report(SAMPLE)
    assert "MOSFET" in md and "二极管" in md and "未识别" in md


def test_missing_thermal_not_invented():
    md = build_report(SAMPLE)
    assert "待补参数" in md


def test_thermal_when_supplied():
    md = build_report(SAMPLE, {"Q1": {"power_w": 2.0,
                                       "theta_ja_c_per_w": 40.0,
                                       "tj_max_c": 150.0}})
    assert "Tj≈105.0°C" in md and "绿" in md
