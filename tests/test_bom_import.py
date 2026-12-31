import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from semicheck.importers.bom_csv import parse_bom_csv

ROOT = Path(__file__).resolve().parents[1]


def test_sample_bom_parses():
    rows = parse_bom_csv(ROOT / "examples" / "sample_bom.csv")
    assert len(rows) == 6
    assert rows[0] == {
        "ref": "Q1", "part": "IRLZ44N", "package": "TO-220",
        "qty": 1, "vendor": "Infineon",
    }
    assert all(isinstance(r["qty"], int) and r["qty"] > 0 for r in rows)


def test_english_headers(tmp_path):
    p = tmp_path / "bom.csv"
    p.write_text("ref,part,package,qty,vendor\nD1,SS34,SMA,2,Vishay\n", encoding="utf-8")
    rows = parse_bom_csv(p)
    assert rows[0]["part"] == "SS34" and rows[0]["qty"] == 2


def test_bad_qty_raises_with_line(tmp_path):
    p = tmp_path / "bom.csv"
    p.write_text("位号,型号,封装,数量,厂商\nQ1,IRLZ44N,TO-220,two,Infineon\n", encoding="utf-8")
    with pytest.raises(ValueError, match=":2:"):
        parse_bom_csv(p)


def test_missing_column_raises(tmp_path):
    p = tmp_path / "bom.csv"
    p.write_text("位号,型号,封装,数量\nQ1,IRLZ44N,TO-220,1\n", encoding="utf-8")
    with pytest.raises(ValueError, match="missing columns"):
        parse_bom_csv(p)


def test_empty_field_raises(tmp_path):
    p = tmp_path / "bom.csv"
    p.write_text("位号,型号,封装,数量,厂商\nQ1,,TO-220,1,Infineon\n", encoding="utf-8")
    with pytest.raises(ValueError, match="empty part"):
        parse_bom_csv(p)
