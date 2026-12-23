import pandas as pd
import pytest

from src.analytics.performance import (
    cumulative_performance,
    daily_returns,
    normalize_base_100,
)


def test_daily_returns():
    prices = pd.DataFrame({"BLK": [100, 110, 121]})
    result = daily_returns(prices)

    assert pd.isna(result.iloc[0, 0])
    assert result.iloc[1, 0] == pytest.approx(0.10)
    assert result.iloc[2, 0] == pytest.approx(0.10)


def test_cumulative_performance():
    prices = pd.DataFrame({"BLK": [100, 110, 121]})
    result = cumulative_performance(prices)

    assert result.iloc[0, 0] == pytest.approx(0.0)
    assert result.iloc[1, 0] == pytest.approx(0.10)
    assert result.iloc[2, 0] == pytest.approx(0.21)


def test_normalize_base_100():
    prices = pd.DataFrame(
        {
            "BLK": [100, 110, 121],
            "BX": [200, 220, 242],
        }
    )

    result = normalize_base_100(prices)

    assert result.iloc[0].tolist() == [100, 100]
    assert result.iloc[1].tolist() == pytest.approx([110, 110])
    assert result.iloc[2].tolist() == pytest.approx([121, 121])
