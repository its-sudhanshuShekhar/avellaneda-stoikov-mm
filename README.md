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
Sweeping $\gamma \in [0.01, 1.0]$ illustrates the core market-making trade-off: higher risk aversion tightens inventory control at the cost of lower expected PnL due to wider spreads and fewer fills.

![Gamma Sensitivity Analysis](gamma_sensitivity.png)

## How to Run
```bash
pip install -r requirements.txt
python main.py
```
