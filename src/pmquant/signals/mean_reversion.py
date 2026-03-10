"""Mean reversion signal generation for prediction markets."""

import pandas as pd


def mean_reversion_signal(df: pd.DataFrame, lookback: int = 20) -> pd.Series:
    """Generate a simple mean reversion signal.

    Args:
        df: Input market data with a price column.
        lookback: Lookback window for the moving average.

    Returns:
        A pandas Series containing signal values (e.g., 1 for long, -1 for short).
    """

    price = df["price"].astype(float)
    ma = price.rolling(lookback).mean()

    signal = (price < ma).astype(int) - (price > ma).astype(int)
    signal = signal.fillna(0)
    return signal
