import pandas as pd
import pytest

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


def test_load_prices_fallback(monkeypatch):
    def mock_download(*args, **kwargs):
        raise RuntimeError("Network unavailable")

    monkeypatch.setattr("src.data.loader.yf.download", mock_download)

    with pytest.warns(RuntimeWarning):
        prices, source = load_prices()

    assert source == "sample"
    assert not prices.empty
    assert prices.shape[1] == 3
    assert not prices.isna().any().any()
