from simple_algo_trader.market import generate_price_series
from simple_algo_trader.strategies import sma_crossover
from simple_algo_trader.backtest import Backtester

if __name__ == '__main__':
    prices = generate_price_series(days=300, seed=42)
    signals = sma_crossover(prices, short_window=12, long_window=48)
    bt = Backtester(prices)
    df, stats = bt.run(signals)
    print(stats)
