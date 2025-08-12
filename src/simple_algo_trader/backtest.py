import numpy as np
import pandas as pd

class Backtester:
    """Simple backtesting engine for single-asset, discrete-time strategies.

    Assumptions:
    - Trades execute at next period's open (simulated via index shift).
    - No transaction costs by default (configurable).
    - Single position sizing: fully long (1) or flat (0). Shorting is not implemented.
    """

    def __init__(self, prices: pd.Series, initial_cash: float = 10000.0, commission: float = 0.0):
        self.prices = prices.sort_index()
        self.initial_cash = float(initial_cash)
        self.commission = float(commission)

    def run(self, signals: pd.Series):
        """Run backtest.

        signals: Series indexed like prices containing 1 (long) or 0 (flat).
        Returns a DataFrame with portfolio and trade stats.
        """
        prices = self.prices.reindex(signals.index).ffill()
        # positions are held the day after a signal (simple execution assumption)
        positions = signals.shift(1).fillna(0).astype(int)

        df = pd.DataFrame({
            'price': prices,
            'signal': signals.astype(int),
            'position': positions
        })

        # calculate returns
        df['price_ret'] = df['price'].pct_change().fillna(0)
        df['strategy_ret'] = df['position'] * df['price_ret']

        # equity curve
        df['cum_ret'] = (1 + df['strategy_ret']).cumprod()
        df['portfolio_value'] = self.initial_cash * df['cum_ret']

        # simple metrics
        total_return = df['portfolio_value'].iloc[-1] / self.initial_cash - 1
        running_max = df['portfolio_value'].cummax()
        dd = (df['portfolio_value'] - running_max) / running_max
        max_drawdown = dd.min()

        stats = {
            'initial_cash': self.initial_cash,
            'final_value': float(df['portfolio_value'].iloc[-1]),
            'total_return': float(total_return),
            'max_drawdown': float(max_drawdown)
        }
        return df, stats
