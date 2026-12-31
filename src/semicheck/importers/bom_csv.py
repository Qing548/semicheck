"""Minimal BOM CSV importer for SemiCheck.

Reads a BOM CSV with columns 位号/型号/封装/数量/厂商 (Chinese or English
headers) into normalized component dicts. Malformed rows raise ValueError
with the line number; no row is silently dropped.
"""
from __future__ import annotations

import csv
from pathlib import Path

_HEADER_ALIASES = {
    "位号": "ref", "ref": "ref", "reference": "ref", "designator": "ref",
    "型号": "part", "part": "part", "mpn": "part", "model": "part",
    "封装": "package", "package": "package", "footprint": "package",
    "数量": "qty", "qty": "qty", "quantity": "qty",
    "厂商": "vendor", "vendor": "vendor", "manufacturer": "vendor",
}
_REQUIRED = ("ref", "part", "package", "qty", "vendor")


def parse_bom_csv(path: str | Path) -> list[dict]:
    path = Path(path)
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        try:
            header = next(reader)
        except StopIteration:
            raise ValueError(f"{path}: empty file") from None
        cols = [_HEADER_ALIASES.get(h.strip().lower()) for h in header]
        missing = [c for c in _REQUIRED if c not in cols]
        if missing:
            raise ValueError(f"{path}: missing columns {missing}, header={header}")
        rows = []
        for lineno, raw in enumerate(reader, start=2):
            if not any(c.strip() for c in raw):
                continue
            if len(raw) != len(header):
                raise ValueError(
                    f"{path}:{lineno}: expected {len(header)} fields, got {len(raw)}: {raw}"
                )
            row = {cols[i]: raw[i].strip() for i in range(len(header)) if cols[i]}
            for field in _REQUIRED:
                if not row.get(field):
                    raise ValueError(f"{path}:{lineno}: empty {field}: {raw}")
            try:
                qty = int(row["qty"])
            except ValueError:
                raise ValueError(f"{path}:{lineno}: qty not an integer: {row['qty']!r}") from None
            if qty <= 0:
                raise ValueError(f"{path}:{lineno}: qty must be positive: {qty}")
            row["qty"] = qty
            rows.append(row)
    if not rows:
        raise ValueError(f"{path}: no data rows")
    return rows
