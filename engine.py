import numpy as np
from dataclasses import dataclass

@dataclass
class SimConfig:
    S0: float = 100.0        # Initial mid-price
    T: float = 1.0           # Total time horizon (e.g., 1 trading day)
    dt: float = 0.005        # Time step (200 steps per day)
    sigma: float = 2.0       # Asset volatility
    gamma: float = 0.1       # Risk aversion parameter
    k: float = 1.5           # Order book liquidity / decay parameter
    A: float = 140.0         # Baseline order arrival intensity

def run_simulation(config: SimConfig, strategy: str = "as", seed: int = None):
    """
    Simulates a single trading session for either:
    - 'as': Avellaneda-Stoikov optimal inventory-aware market maker
    - 'naive': Symmetric market maker with constant spread around mid-price
    """
    rng = np.random.default_rng(seed)
    n_steps = int(config.T / config.dt)

    # Pre-allocate arrays for speed
    mid_prices = np.zeros(n_steps + 1)
    bids = np.zeros(n_steps)
    asks = np.zeros(n_steps)
    inventory = np.zeros(n_steps + 1)
    cash = np.zeros(n_steps + 1)
    pnl = np.zeros(n_steps + 1)

    mid_prices[0] = config.S0

    # Baseline constant spread for the naive strategy (matches AS initial spread at t=0)
    naive_spread = config.gamma * (config.sigma ** 2) * config.T + (2.0 / config.gamma) * np.log(1.0 + config.gamma / config.k)

    for i in range(n_steps):
        t = i * config.dt
        time_left = config.T - t
        s = mid_prices[i]
        q = inventory[i]

        # 1. Determine Bid and Ask Quotes
        if strategy == "as":
            # Reservation (indifference) price shifts against current inventory
            r = s - q * config.gamma * (config.sigma ** 2) * time_left
            optimal_spread = config.gamma * (config.sigma ** 2) * time_left + (2.0 / config.gamma) * np.log(1.0 + config.gamma / config.k)
            bid = r - optimal_spread / 2.0
            ask = r + optimal_spread / 2.0
        elif strategy == "naive":
            bid = s - naive_spread / 2.0
            ask = s + naive_spread / 2.0
        else:
            raise ValueError("Strategy must be 'as' or 'naive'")

        bids[i] = bid
        asks[i] = ask

        # 2. Calculate Distance from Mid-Price & Poisson Fill Probabilities
        delta_b = max(s - bid, 0.0)
        delta_a = max(ask - s, 0.0)

        lambda_b = config.A * np.exp(-config.k * delta_b)
        lambda_a = config.A * np.exp(-config.k * delta_a)

        prob_bid_fill = 1.0 - np.exp(-lambda_b * config.dt)
        prob_ask_fill = 1.0 - np.exp(-lambda_a * config.dt)

        # 3. Simulate Order Executions
        bid_filled = rng.random() < prob_bid_fill
        ask_filled = rng.random() < prob_ask_fill

        dq = int(bid_filled) - int(ask_filled)
        dcash = (ask if ask_filled else 0.0) - (bid if bid_filled else 0.0)

        inventory[i + 1] = q + dq
        cash[i + 1] = cash[i] + dcash

        # 4. Evolve Mid-Price (Arithmetic Brownian Motion)
        mid_prices[i + 1] = s + config.sigma * np.sqrt(config.dt) * rng.standard_normal()

        # 5. Mark-to-Market PnL
        pnl[i + 1] = cash[i + 1] + inventory[i + 1] * mid_prices[i + 1]

    return {
        "mid_prices": mid_prices,
        "bids": bids,
        "asks": asks,
        "inventory": inventory,
        "pnl": pnl,
    }
