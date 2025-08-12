import pandas as pd
import numpy as np

def sma_crossover(prices: pd.Series, short_window: int = 10, long_window: int = 40):
    """Generate 1/0 signals where 1 means go long when short SMA > long SMA."""
    short_sma = prices.rolling(window=short_window, min_periods=1).mean()
    long_sma = prices.rolling(window=long_window, min_periods=1).mean()
    signal = (short_sma > long_sma).astype(int)
    return signal
