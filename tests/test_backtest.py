import pandas as pd
import numpy as np
from simple_algo_trader.market import generate_price_series
from simple_algo_trader.strategies import sma_crossover
from simple_algo_trader.backtest import Backtester

def test_backtest_runs_without_error():
    prices = generate_price_series(days=100, seed=123)
    signals = sma_crossover(prices, short_window=5, long_window=20)
    bt = Backtester(prices)
    df, stats = bt.run(signals)
    assert 'portfolio_value' in df.columns
    assert stats['initial_cash'] == 10000.0
    assert isinstance(stats['final_value'], float)

def test_all_flat_signals_produces_no_gain():
    prices = generate_price_series(days=50, seed=1)
    signals = pd.Series(0, index=prices.index)
    bt = Backtester(prices)
    df, stats = bt.run(signals)
    assert stats['final_value'] == 10000.0
