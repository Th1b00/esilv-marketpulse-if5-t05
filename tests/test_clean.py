import pandas as pd

from src.data.clean import clean_prices


def test_clean_prices():
    prices = pd.DataFrame(
        {
            "instrument_a": [106, 99, 101, None, -10],
            "instrument_b": [206, 199, 201, 207, 208],
            "benchmark": [306, 299, 301, 307, 308],
        },
        index=[
            "2026-01-06",
            "2026-01-05",
            "2026-01-05",
            "2026-01-07",
            "2026-01-08",
        ],
    )

    result = clean_prices(prices)

    assert len(result) == 2
    assert result.index.is_monotonic_increasing
    assert result.index.is_unique
    assert not result.isna().any().any()
    assert (result > 0).all().all()
    assert result.iloc[0]["instrument_a"] == 101
