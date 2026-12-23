import warnings
from pathlib import Path

import pandas as pd
import yfinance as yf
from yfinance.exceptions import YFException

from src.data.clean import clean_prices
from src.data.data_format import load_data

TICKERS = {
    "instrument_a": "BLK",
    "instrument_b": "BX",
    "benchmark": "^GSPC",
}

SAMPLE_PATH = Path(__file__).resolve().parents[2] / "data/sample_prices.csv"


def download_prices() -> pd.DataFrame:
    """Download historical market prices from Yahoo Finance."""
    prices = {}

    for name, ticker in TICKERS.items():
        data = yf.download(
            ticker,
            period="1y",
            interval="1d",
            auto_adjust=False,
            progress=False,
            multi_level_index=False,
        )

        if data is None or data.empty:
            raise RuntimeError(f"No data available for {ticker}")

        prices[name] = data["Close"]

    result = pd.DataFrame(prices)
    result.index.name = "date"

    return result


def load_sample_prices() -> pd.DataFrame:
    """Load fictional sample prices."""
    rows = load_data(SAMPLE_PATH)
    prices = pd.DataFrame(rows).set_index("date")
    return clean_prices(prices)


def load_prices() -> tuple[pd.DataFrame, str]:
    """Load market prices with a sample data fallback."""
    try:
        prices = clean_prices(download_prices())

        if len(prices) < 2:
            raise ValueError("Insufficient valid market data")

        return prices, "yahoo"

    except (YFException, RuntimeError, ValueError, KeyError, OSError) as exc:
        warnings.warn(
            f"Yahoo Finance unavailable: {exc}. Using fictional sample data.",
            RuntimeWarning,
            stacklevel=2,
        )
        return load_sample_prices(), "sample"
