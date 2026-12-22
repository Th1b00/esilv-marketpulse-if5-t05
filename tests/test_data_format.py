import tempfile
import unittest
from pathlib import Path

from scripts.generate_sample_data import OUTPUT, ROWS, generate
from src.data.data_format import load_data

HEADER = "date,instrument_a,instrument_b,benchmark\n"
GOOD = "2024-01-01,100,100,100\n"


class TestDataFormat(unittest.TestCase):
    def test_sample_is_valid(self):
        self.assertEqual(len(load_data(OUTPUT)), ROWS)

    def test_sample_is_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "copy.csv"
            generate(copy)
            self.assertEqual(copy.read_text(), OUTPUT.read_text())

    def test_invalid_files_are_rejected(self):
        cases = {
            "empty file": "",
            "no rows": HEADER,
            "wrong header": "date,a,b,c\n" + GOOD,
            "missing value": HEADER + "2024-01-01,100,,100\n",
            "missing field": HEADER + "2024-01-01,100,100\n",
            "bad date": HEADER + "01/01/2024,100,100,100\n",
            "duplicate date": HEADER + GOOD + GOOD,
            "negative value": HEADER + "2024-01-01,-1,100,100\n",
            "NaN": HEADER + "2024-01-01,nan,100,100\n",
        }
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.csv"
            for name, content in cases.items():
                with self.subTest(name):
                    path.write_text(content)
                    with self.assertRaises(ValueError):
                        load_data(path)


if __name__ == "__main__":
    unittest.main()
