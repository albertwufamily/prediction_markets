"""Lightweight backtest engine for prediction market strategies."""

from __future__ import annotations

import pandas as pd


class Backtest:
    """Backtest runner for strategy signals."""

    def __init__(self, data: pd.DataFrame, signal: pd.Series):
        self.data = data
        self.signal = signal

    def run(self) -> pd.DataFrame:
        """Run the backtest and return a results DataFrame."""

        results = self.data.copy()
        results["signal"] = self.signal
        results["returns"] = results["price"].pct_change().fillna(0)
        results["strategy_returns"] = results["signal"].shift(1) * results["returns"]
        results["cum_returns"] = (1 + results["strategy_returns"]).cumprod() - 1
        return results
