import pandas as pd
import yfinance as yf

TICKERS = {
    "instrument_a": "BLK",
    "instrument_b": "BX",
    "benchmark": "^GSPC",
}


def load_prices() -> tuple[pd.DataFrame, str]:
    """Download one year of daily prices from Yahoo Finance."""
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

    return result, "yahoo"
