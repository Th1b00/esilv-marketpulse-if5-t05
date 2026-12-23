import pandas as pd


def daily_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Calculate daily simple returns."""
    return prices.pct_change(fill_method=None)


def cumulative_performance(prices: pd.DataFrame) -> pd.DataFrame:
    """Calculate cumulative performance from the initial price."""
    if prices.empty:
        raise ValueError("Price data is empty")

    return prices.div(prices.iloc[0]) - 1
