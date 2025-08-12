import numpy as np
import pandas as pd

def generate_price_series(start_price: float = 100.0, days: int = 252, drift: float = 0.0, vol: float = 0.02, seed: int = None):
    """Generate a simple geometric random walk (daily returns)."""
    rng = np.random.default_rng(seed)
    # daily returns ~ Normal(drift/days, vol/sqrt(days)) scaled for number of steps
    returns = rng.normal(loc=drift/days, scale=vol/np.sqrt(days), size=days)
    price = start_price * np.exp(np.cumsum(returns))
    dates = pd.date_range(end=pd.Timestamp.today(), periods=days, freq='D')
    return pd.Series(price, index=dates)
