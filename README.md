# Regime-Adaptive Portfolio Allocation

**A Hybrid HMM–Reinforcement Learning Framework for Dynamic Asset Management**

[![Live Dashboard](https://img.shields.io/badge/Dashboard-Live-brightgreen?style=for-the-badge)](https://regime-portfolio-dashboard.onrender.com)

---

## Overview

This project combines **Hidden Markov Models (HMM)** for unsupervised market regime detection with **Proximal Policy Optimization (PPO)** reinforcement learning for dynamic multi-asset portfolio allocation. The system identifies distinct market regimes (bull, bear, sideways) and learns regime-conditioned allocation strategies that adapt in real time.

## Architecture

```
yfinance API → Feature Engineering (18 features) → PCA (95% variance)
    → K-Means Init → Gaussian HMM (BIC-selected states)
    → Custom Gym Environment → PPO Training
    → Backtesting vs Benchmarks → Interactive Dashboard
```

## Novel Contributions

- **HMM + PPO Hybrid** — unified unsupervised regime detection with deep RL allocation
- **BIC-Driven State Selection** — automatic determination of optimal regime count
- **Differential Sharpe Ratio Reward** — Moody & Saffell (2001) reward signal for direct risk-adjusted optimization
- **Regime-Conditioned State Space** — the RL agent observes its current regime, enabling distinct per-regime strategies

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Data | yfinance API, pandas, numpy |
| Feature Engineering | PCA, StandardScaler (scikit-learn) |
| Regime Detection | Gaussian HMM (hmmlearn), K-Means |
| RL Agent | PPO (stable-baselines3), Gymnasium |
| Backend | Flask, Gunicorn |
| Dashboard | Chart.js, vanilla HTML/CSS/JS |
| Deployment | Render |

## Assets

- `SPY` (S&P 500), `TLT` (20+ Year Treasury), `GLD` (Gold), `HYG` (High Yield Corporate Bond)
- VIX as a feature (not traded)
- Period: Nov 2004 – Nov 2026

## Project Structure

```
├── app.py                        # Flask web server
├── templates/
│   └── index.html                # Interactive dashboard
├── requirements.txt              # Python dependencies
├── render.yaml                   # Render deployment config
└── README.md
```

## Local Development

```bash
git clone https://github.com/Tarun-sai1/regime-adaptive-portfolio.git
cd regime-adaptive-portfolio
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
# Visit http://localhost:5000
```

## References

- Moody, J. & Saffell, M. (2001). "Learning to Trade via Direct Reinforcement." *IEEE Transactions on Neural Networks*.
- Rabiner, L. R. (1989). "A Tutorial on Hidden Markov Models." *Proceedings of the IEEE*.
- Schulman, J. et al. (2017). "Proximal Policy Optimization Algorithms." *arXiv preprint*.

## Author

**Tarun Sai Kuna**  
B.Tech AI & Data Science

---

*Built with Python · HMM · PPO · Flask · Chart.js*
