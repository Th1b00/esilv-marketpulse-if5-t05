import pandas as pd

PRICE_COLUMNS = ["instrument_a", "instrument_b", "benchmark"]


def clean_prices(prices: pd.DataFrame) -> pd.DataFrame:
    """Clean and align historical market prices."""
    data = prices[PRICE_COLUMNS].copy()

    data.index = pd.to_datetime(data.index, errors="coerce")
    data.index.name = "date"

    data = data.loc[data.index.notna()]
    data = data.loc[~data.index.duplicated(keep="last")]
    data = data.sort_index()

    data = data.apply(pd.to_numeric, errors="coerce")
    data = data.replace([float("inf"), float("-inf")], float("nan"))
    data = data.dropna()
    data = data.loc[(data > 0).all(axis=1)]

    return data
