import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from semicheck.rules.rating import check_rating

SRC = "datasheet p.2 absolute maximum ratings"


def test_green_hand_calc():
    # operating 5V, abs max 20V -> margin 75%
    r = check_rating("U1", 5.0, 20.0, 12.0, SRC)
    assert r["level"] == "green" and r["margin_pct"] == 75.0


def test_yellow_over_recommended():
    r = check_rating("U1", 13.0, 20.0, 12.0, SRC)
    assert r["level"] == "yellow"


def test_yellow_low_margin():
    # operating 18.5, abs max 20 -> margin 7.5% < 10
    r = check_rating("U1", 18.5, 20.0, 19.0, SRC)
    assert r["level"] == "yellow" and r["margin_pct"] == 7.5


def test_red_over_abs_max():
    r = check_rating("U1", 21.0, 20.0, 12.0, SRC)
    assert r["level"] == "red" and r["margin_pct"] == -5.0


def test_missing_param_not_pass():
    assert check_rating("U1", None, 20.0, 12.0, SRC)["level"] == "待补"
    assert check_rating("U1", 5.0, None, 12.0, SRC)["level"] == "待补"


def test_missing_source_not_pass():
    assert check_rating("U1", 5.0, 20.0, 12.0, None)["level"] == "待补"
    assert check_rating("U1", 5.0, 20.0, 12.0, "")["level"] == "待补"
