# Simple Algo-Trading Bot (simulation)

**Project name:** simple-algo-trading-bot  
**Short description:** A minimal, educational algorithmic trading simulator and backtester in Python. Includes a demo strategy (SMA crossover), simulated market data generator, CLI runner, unit tests, and GitHub Actions for CI.

## Features
- Simulated price series generator (random walk with drift & volatility)
- Simple SMA crossover strategy (configurable short & long windows)
- Backtester with position management, PnL calculation, and basic metrics (return, max drawdown)
- CLI to run simulations and save results as CSV
- Unit tests with pytest
- Ready-to-publish GitHub repository layout

## Quickstart

1. Create a virtual environment and install dependencies:
```bash
python -m venv .venv
source .venv/bin/activate    # on Windows use `.venv\Scripts\activate`
pip install -r requirements.txt
```

2. Run a quick simulation:
```bash
python -m simple_algo_trader.main --days 500 --seed 42 --short 10 --long 40
```

3. Run tests:
```bash
pytest -q
```

## Files of interest
- `src/simple_algo_trader/main.py` — CLI entrypoint and example runner
- `src/simple_algo_trader/backtest.py` — backtesting engine
- `src/simple_algo_trader/strategies.py` — sample strategies (SMA crossover)
- `tests/test_backtest.py` — basic unit tests

## License
MIT
