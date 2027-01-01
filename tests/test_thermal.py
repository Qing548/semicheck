import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from semicheck.rules.thermal import estimate_junction_temp, thermal_margin


def test_hand_calc_1():
    # Ta=25, P=1W, theta=50 -> Tj=75
    assert estimate_junction_temp(1.0, 50.0, 25.0) == 75.0


def test_hand_calc_2():
    # Ta=40, P=0.5W, theta=62 -> Tj=71
    assert estimate_junction_temp(0.5, 62.0, 40.0) == 71.0


def test_hand_calc_3():
    # Ta=25, P=2W, theta=40 -> Tj=105, Tj_max=150 margin 45 green
    r = thermal_margin(2.0, 40.0, 150.0, 25.0)
    assert r["tj_c"] == 105.0 and r["margin_c"] == 45.0 and r["level"] == "green"


def test_yellow_and_red():
    # Tj=25+1.6*50=105, max 125 margin 20 yellow
    assert thermal_margin(1.6, 50.0, 125.0)["level"] == "yellow"
    # Tj=25+2.4*50=145, max 150 margin 5 red
    assert thermal_margin(2.4, 50.0, 150.0)["level"] == "red"
    # over-temp margin negative red
    assert thermal_margin(3.0, 50.0, 150.0)["margin_c"] < 0


def test_invalid_inputs_raise():
    with pytest.raises(ValueError):
        estimate_junction_temp(-1.0, 50.0)
    with pytest.raises(ValueError):
        estimate_junction_temp(1.0, 0)
    with pytest.raises(ValueError):
        thermal_margin(1.0, 50.0, 20.0, ambient_c=25.0)


def test_assumptions_carried():
    r = thermal_margin(1.0, 50.0, 150.0)
    assert r["assumptions"]["formula"] == "Tj = Ta + P * theta_ja"
    assert r["assumptions"]["power_w"] == 1.0
