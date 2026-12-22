"""Shared data format: all project modules should load data through here."""

import csv
import math
import re
from datetime import date
from pathlib import Path

DATE_COLUMN = "date"
VALUE_COLUMNS = ("instrument_a", "instrument_b", "benchmark")
COLUMNS = (DATE_COLUMN, *VALUE_COLUMNS)


def load_data(path):
    """Return a list of dicts (date: datetime.date, values: float).

    Raise ValueError if the file does not respect the format.
    """
    with Path(path).open(newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader, None)
        if header != list(COLUMNS):
            raise ValueError(f"Expected columns {list(COLUMNS)}, got {header}")
        rows = []
        for line, raw in enumerate(reader, start=2):
            if len(raw) != len(COLUMNS):
                raise ValueError(f"Line {line}: expected {len(COLUMNS)} fields")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", raw[0]):
                raise ValueError(f"Line {line}: date must be YYYY-MM-DD")
            try:
                day = date.fromisoformat(raw[0])
                values = [float(v) for v in raw[1:]]
            except ValueError as exc:
                raise ValueError(f"Line {line}: {exc}") from exc
            if not all(math.isfinite(v) and v > 0 for v in values):
                raise ValueError(f"Line {line}: values must be finite and > 0")
            if rows and day <= rows[-1][DATE_COLUMN]:
                raise ValueError(f"Line {line}: dates must be unique and increasing")
            rows.append({DATE_COLUMN: day, **dict(zip(VALUE_COLUMNS, values))})
    if not rows:
        raise ValueError("The file contains no data")
    return rows
