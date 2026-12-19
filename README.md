# Avellaneda-Stoikov Market Making Simulator

A Python simulation framework implementing the **Avellaneda-Stoikov (2008)** optimal market-making model and benchmarking it against a naive symmetric market maker.

## Core Quantitative Model
- **Mid-Price Dynamics:** Arithmetic Brownian Motion ($dS_t = \sigma dW_t$).
- **Order Arrival Intensity:** Exponentially decaying Poisson process ($\lambda(\delta) = A e^{-k\delta}$).
- **Reservation Price:** $r(s, q, t) = s - q \gamma \sigma^2 (T - t)$
- **Optimal Spread:** $\delta^a + \delta^b = \gamma \sigma^2 (T - t) + \frac{2}{\gamma} \ln\left(1 + \frac{\gamma}{k}\right)$

## Key Findings
Across 500 Monte Carlo simulations, the Avellaneda-Stoikov strategy achieves a **significantly higher Sharpe ratio** and **drastically lower terminal inventory variance** than a naive fixed-spread strategy by dynamically skewing quotes to mean-revert inventory toward zero.

![Single Session Comparison](single_session_comparison.png)
![Monte Carlo PnL Distribution](monte_carlo_pnl.png)

## Risk Aversion ($\gamma$) Sensitivity
| Risk Aversion ($\gamma$) | Mean PnL ($) | PnL Std Dev ($) | Sharpe-like Ratio | Final Inventory Std (Shares) |
| :--- | :---: | :---: | :---: | :---: |
| **0.01** | 60.13 | 9.08 | 6.62 | 4.52 |
| **0.05** | 58.99 | 7.30 | 8.08 | 3.07 |
| **0.10** | 57.13 | 6.67 | 8.57 | 2.66 |
| **0.25** | **51.49** | **5.69** | **9.05** | **2.27** |
| **0.50** | 42.44 | 5.45 | 7.78 | 1.97 |
| **1.00** | 27.25 | 4.50 | 6.06 | 1.70 |

*Increasing $\gamma$ from `0.01` to `1.00` reduces terminal inventory standard deviation by **62.4%** (4.52 $\to$ 1.70 shares) and cuts PnL standard deviation in half ($9.08 $\to$ $4.50). Note: Results are from a stylized simulation without adverse selection, fees, or discrete tick constraints.*
Sweeping $\gamma \in [0.01, 1.0]$ illustrates the core market-making trade-off: higher risk aversion tightens inventory control at the cost of lower expected PnL due to wider spreads and fewer fills.

![Gamma Sensitivity Analysis](gamma_sensitivity.png)

## How to Run
```bash
pip install -r requirements.txt
python main.py
```
