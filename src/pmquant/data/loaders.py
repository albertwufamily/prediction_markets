"""Loaders for prediction market datasets."""

from pathlib import Path
import pandas as pd


def load_market_data(path: Path) -> pd.DataFrame:
    """Load market data from a CSV file.

    Args:
        path: Path to a CSV file containing market data.

    Returns:
        A pandas DataFrame.
    """

    return pd.read_csv(path)
