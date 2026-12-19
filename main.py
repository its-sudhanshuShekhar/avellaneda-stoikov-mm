import numpy as np
import matplotlib.pyplot as plt
from engine import SimConfig, run_simulation
from metrics import summarize_monte_carlo

def plot_single_session(config: SimConfig):
    as_res = run_simulation(config, strategy="as", seed=42)
    naive_res = run_simulation(config, strategy="naive", seed=42)

    fig, axes = plt.subplots(3, 1, figsize=(10, 9), sharex=True)

    # 1. Price & Quotes
    axes[0].plot(as_res["mid_prices"], label="Mid-Price", color="black", lw=1.2)
    axes[0].plot(as_res["bids"], label="AS Bid", color="green", alpha=0.6, ls="--")
    axes[0].plot(as_res["asks"], label="AS Ask", color="red", alpha=0.6, ls="--")
    axes[0].set_ylabel("Price ($)")
    axes[0].set_title("Avellaneda-Stoikov Quotes vs. Mid-Price")
    axes[0].legend(loc="upper left")

    # 2. Inventory Comparison
    axes[1].plot(as_res["inventory"], label="Avellaneda-Stoikov", color="blue")
    axes[1].plot(naive_res["inventory"], label="Naive Symmetric", color="orange", alpha=0.7)
    axes[1].axhline(0, color="gray", ls=":", lw=1)
    axes[1].set_ylabel("Inventory (Shares)")
    axes[1].set_title("Inventory Management Over Time")
    axes[1].legend(loc="upper left")

    # 3. PnL Comparison
    axes[2].plot(as_res["pnl"], label="Avellaneda-Stoikov PnL", color="blue")
    axes[2].plot(naive_res["pnl"], label="Naive Symmetric PnL", color="orange", alpha=0.7)
    axes[2].set_ylabel("Mark-to-Market PnL ($)")
    axes[2].set_xlabel("Time Steps")
    axes[2].set_title("Cumulative PnL")
    axes[2].legend(loc="upper left")

    plt.tight_layout()
    plt.savefig("single_session_comparison.png", dpi=150)
    plt.show()

def run_monte_carlo(config: SimConfig, n_runs: int = 500):
    as_pnls, naive_pnls = [], []
    as_invs, naive_invs = [], []

    for i in range(n_runs):
        res_as = run_simulation(config, strategy="as", seed=i)
        res_naive = run_simulation(config, strategy="naive", seed=i)

        as_pnls.append(res_as["pnl"][-1])
        naive_pnls.append(res_naive["pnl"][-1])
        as_invs.append(res_as["inventory"][-1])
        naive_invs.append(res_naive["inventory"][-1])

    as_pnls, naive_pnls = np.array(as_pnls), np.array(naive_pnls)
    as_invs, naive_invs = np.array(as_invs), np.array(naive_invs)

    print(f"=== Monte Carlo Results ({n_runs} Simulations) ===\n")
    summarize_monte_carlo(as_pnls, as_invs, "Avellaneda-Stoikov (Inventory-Aware)")
    summarize_monte_carlo(naive_pnls, naive_invs, "Naive Symmetric (Fixed Spread)")

    # Plot PnL Distribution
    plt.figure(figsize=(9, 5))
    plt.hist(naive_pnls, bins=35, alpha=0.5, label="Naive Symmetric", color="orange")
    plt.hist(as_pnls, bins=35, alpha=0.7, label="Avellaneda-Stoikov", color="blue")
    plt.axvline(np.mean(as_pnls), color="blue", ls="--", lw=1.5)
    plt.axvline(np.mean(naive_pnls), color="orange", ls="--", lw=1.5)
    plt.title(f"Terminal PnL Distribution ({n_runs} Simulations)")
    plt.xlabel("Final PnL ($)")
    plt.ylabel("Frequency")
    plt.legend()
    plt.tight_layout()
    plt.savefig("monte_carlo_pnl.png", dpi=150)
    plt.show()

if __name__ == "__main__":
    cfg = SimConfig()
    plot_single_session(cfg)
    run_monte_carlo(cfg, n_runs=500)
