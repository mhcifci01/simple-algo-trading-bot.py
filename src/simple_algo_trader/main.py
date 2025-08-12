import argparse
import pandas as pd
from .market import generate_price_series
from .strategies import sma_crossover
from .backtest import Backtester

def parse_args():
    parser = argparse.ArgumentParser(description='Simple Algo-Trading Bot (simulation)')
    parser.add_argument('--days', type=int, default=252, help='Number of days to simulate')
    parser.add_argument('--start', type=float, default=100.0, help='Start price')
    parser.add_argument('--seed', type=int, default=None, help='Random seed')
    parser.add_argument('--short', type=int, default=10, help='Short SMA window')
    parser.add_argument('--long', type=int, default=40, help='Long SMA window')
    parser.add_argument('--output', type=str, default=None, help='Path to save results CSV')
    return parser.parse_args()

def main():
    args = parse_args()
    prices = generate_price_series(start_price=args.start, days=args.days, seed=args.seed)
    signals = sma_crossover(prices, short_window=args.short, long_window=args.long)
    bt = Backtester(prices)
    df, stats = bt.run(signals)
    print('=== Backtest Results ===')
    print(f"Initial cash: {stats['initial_cash']}")
    print(f"Final portfolio value: {stats['final_value']:.2f}")
    print(f"Total return: {stats['total_return']*100:.2f}%")
    print(f"Max drawdown: {stats['max_drawdown']*100:.2f}%")
    if args.output:
        df.to_csv(args.output)
        print(f"Saved detailed results to {args.output}")

if __name__ == '__main__':
    main()
