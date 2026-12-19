import numpy as np

def summarize_monte_carlo(pnls: np.ndarray, final_inventories: np.ndarray, label: str):
    mean_pnl = np.mean(pnls)
    std_pnl = np.std(pnls)
    sharpe = mean_pnl / std_pnl if std_pnl > 0 else 0.0
    mean_inv = np.mean(final_inventories)
    std_inv = np.std(final_inventories)

    print(f"--- {label} ---")
    print(f"Mean PnL:            ${mean_pnl:.2f}")
    print(f"PnL Std Dev:         ${std_pnl:.2f}")
    print(f"Sharpe-like Ratio:   {sharpe:.2f}")
    print(f"Final Inventory Std: {std_inv:.2f} shares (Mean: {mean_inv:.2f})\n")
