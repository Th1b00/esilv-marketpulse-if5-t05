import pandas as pd


def daily_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Calculate daily simple returns."""
    return prices.pct_change(fill_method=None)


def cumulative_performance(prices: pd.DataFrame) -> pd.DataFrame:
    """Calculate cumulative performance from the initial price."""
    if prices.empty:
        raise ValueError("Price data is empty")

    return prices.div(prices.iloc[0]) - 1


def normalize_base_100(prices: pd.DataFrame) -> pd.DataFrame:
    """Normalize historical prices to a starting value of 100."""
    if prices.empty:
        raise ValueError("Price data is empty")

    return prices.div(prices.iloc[0]) * 100


def relative_performance(prices: pd.DataFrame) -> pd.DataFrame:
    """Calculate outperformance against the benchmark in percentage points."""
    performance = cumulative_performance(prices)
    benchmark = performance["benchmark"]

    return performance.drop(columns="benchmark").sub(benchmark, axis=0) * 100
