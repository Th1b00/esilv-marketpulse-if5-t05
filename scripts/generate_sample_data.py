"""Generate the FICTIONAL sample dataset. Same output on every run."""

import csv
import random
from datetime import date, timedelta
from pathlib import Path

SEED = 42
START = date(2024, 1, 1)
ROWS = 260
OUTPUT = Path(__file__).resolve().parents[1] / "data" / "sample_prices.csv"


def generate(path=OUTPUT):
    rng = random.Random(SEED)
    market, a, b = 100.0, 100.0, 100.0
    day, count = START, 0
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["date", "instrument_a", "instrument_b", "benchmark"])
        while count < ROWS:
            if day.weekday() < 5:  # Monday to Friday
                if count:  # the first row is the base value, 100
                    shock = rng.random() - 0.5
                    market *= 1 + 0.030 * shock
                    a *= 1 + 0.036 * shock + 0.015 * (rng.random() - 0.5)
                    b *= 1 + 0.024 * shock + 0.020 * (rng.random() - 0.5)
                writer.writerow([day.isoformat(), f"{a:.4f}", f"{b:.4f}", f"{market:.4f}"])
                count += 1
            day += timedelta(days=1)


if __name__ == "__main__":
    generate()
    print(f"Written: {OUTPUT}")
