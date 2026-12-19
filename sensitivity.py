import numpy as np
import matplotlib.pyplot as plt
from engine import SimConfig, run_simulation

def run_gamma_sensitivity(gammas=None, n_runs: int = 200):
    if gammas is None:
        gammas = [0.01, 0.05, 0.1, 0.25, 0.5, 1.0]

    mean_pnls, std_pnls, sharpes, std_invs = [], [], [], []

    print(f"=== Gamma Sensitivity Analysis ({n_runs} runs per gamma) ===")
    print(f"{'Gamma':>8} | {'Mean PnL':>10} | {'PnL Std':>10} | {'Sharpe':>8} | {'Inv Std':>8}")
    print("-" * 55)

    for g in gammas:
        cfg = SimConfig(gamma=g)
        pnls, invs = [], []

        for i in range(n_runs):
            res = run_simulation(cfg, strategy="as", seed=i)
            pnls.append(res["pnl"][-1])
            invs.append(res["inventory"][-1])

        m_pnl = np.mean(pnls)
        s_pnl = np.std(pnls)
        sh = m_pnl / s_pnl if s_pnl > 0 else 0.0
        s_inv = np.std(invs)

        mean_pnls.append(m_pnl)
        std_pnls.append(s_pnl)
        sharpes.append(sh)
        std_invs.append(s_inv)

        print(f"{g:8.2f} | ${m_pnl:9.2f} | ${s_pnl:9.2f} | {sh:8.2f} | {s_inv:8.2f}")

    # Plot Risk-Return Frontier & Inventory Risk
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Left: Risk-Return Frontier
    axes[0].plot(std_pnls, mean_pnls, marker="o", color="blue", lw=1.8)
    for g, x, y in zip(gammas, std_pnls, mean_pnls):
        axes[0].annotate(f"γ={g}", (x, y), textcoords="offset points", xytext=(6, 6), fontsize=9)
    axes[0].set_title("Risk-Return Frontier Across γ")
    axes[0].set_xlabel("PnL Std Dev ($)")
    axes[0].set_ylabel("Mean PnL ($)")
    axes[0].grid(True, ls=":", alpha=0.6)

    # Right: Inventory Risk vs Gamma
    axes[1].plot(gammas, std_invs, marker="s", color="darkgreen", lw=1.8)
    axes[1].set_title("Terminal Inventory Risk vs. γ")
    axes[1].set_xlabel("Risk Aversion (γ)")
    axes[1].set_ylabel("Final Inventory Std Dev (Shares)")
    axes[1].grid(True, ls=":", alpha=0.6)

    plt.tight_layout()
    plt.savefig("gamma_sensitivity.png", dpi=150)
    plt.show()

if __name__ == "__main__":
    run_gamma_sensitivity()
