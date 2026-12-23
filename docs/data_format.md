# Data format

All project modules use this format.

## Columns (in this order)

| Column | Type | Description |
|---|---|---|
| `date` | `YYYY-MM-DD` | Common date index for the three series |
| `instrument_a` | decimal > 0 | Closing price of instrument A |
| `instrument_b` | decimal > 0 | Closing price of instrument B |
| `benchmark` | decimal > 0 | Closing level of the benchmark |

## Rules

- UTF-8 CSV, comma separator, dot as decimal mark, one header row.
- Dates are unique and strictly increasing.
- No missing values. A date that lacks one of the three values must be removed before loading.

## Sample dataset

**The data in `data/sample_prices.csv` is entirely fictional.** It is randomly generated, does not represent any real instrument or market, and must not be used for financial decisions.

- 260 rows, Monday to Friday starting 2024-01-01 (market holidays are not excluded).
- All series start at 100. Fixed random seed (42), so the output is reproducible.
- Stored in the repository: no network access is needed.

## Usage

Run from the repository root (Python 3.8+, standard library only):

```bash
python -m scripts.generate_sample_data   # regenerate the CSV
python -m unittest discover -s tests -t .  # run the offline tests
```

```python
from src.data.data_format import load_data

rows = load_data("data/sample_prices.csv")
print(rows[0]["date"], rows[0]["benchmark"])
```
