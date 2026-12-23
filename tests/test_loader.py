import pandas as pd

from src.data.loader import load_prices


def test_load_prices(monkeypatch):
    def mock_download(ticker, **kwargs):
        return pd.DataFrame(
            {"Close": [100.0, 105.0]},
            index=pd.date_range("2026-01-05", periods=2),
        )

    monkeypatch.setattr("src.data.loader.yf.download", mock_download)

    prices, source = load_prices()

    assert prices.shape == (2, 3)
    assert list(prices.columns) == [
        "instrument_a",
        "instrument_b",
        "benchmark",
    ]
    assert source == "yahoo"
