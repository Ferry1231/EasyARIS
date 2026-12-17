# Domain Research & Style Guide: Computational Finance (计算金融)

> **#16 · `computational-finance`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Stochastic calculus & no-arbitrage pricing (martingale/BSDE/PDE/rough volatility), portfolio optimization & risk measures, optimal execution/market microstructure, and leak-free out-of-sample / Monte Carlo validation.
- **Illustrative Sub-Directions (`direction-driven` examples):** `衍生品定价`, `粗糙波动率`, `最优执行`, `投资组合优化`, `系统性风险`, `derivatives pricing`, `rough volatility`, `optimal execution`, `portfolio optimization`
- **Expected Verification Artifacts:**
  - No-arbitrage / martingale / HJB-BSDE proofs (proofs/*.md)
  - Variance-reduced Monte Carlo & PDE pricing convergence tables (float64)
  - Strict walk-forward / out-of-sample backtest harness (zero look-ahead bias)
  - Transaction-cost, slippage & regime-stress sensitivity tables

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. ZERO look-ahead bias, survivorship bias, or in-sample peeking: enforce strict chronological walk-forward splits with explicit decision timestamps.
2. Check no-arbitrage / martingale consistency (put-call parity, positivity, static arbitrage bounds, risk-neutral measure integrability).
3. For portfolio/execution studies: ALWAYS include realistic transaction costs, market impact, turnover, Sharpe/Sortino, max drawdown, and simple 1/N + Markowitz baselines.
4. For Monte Carlo pricing: report standard error, confidence intervals, discretization bias (Euler/Milstein), and Greeks stability.

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Test the naive 1/N equal-weight portfolio, Black-Scholes analytical benchmark, or Almgren-Chriss execution baseline before claiming gains.
- Verify strategy performance does not collapse under 2x transaction costs or out-of-sample regime shifts.

## 4. Writing & Figure Conventions
- Explicit filtered probability space, SDE/dynamics, and risk-neutral vs. physical measure notation.
- Implied-volatility smile fits, pricing convergence plots, and out-of-sample wealth/drawdown curves with turnover tables.

## 5. Explicit Scope Boundaries
- Mathematical finance, derivative pricing numerics, and academic research backtests on synthetic/public data; explicitly NOT live trading execution or investment advice.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `finance-and-stochastics` | Finance and Stochastics | `journal` | Flexible / Archival | `single-blind-refereed` | [Fin. Stoch. Guide](../venues/computational-finance/finance-and-stochastics.md) |
| `journal-of-finance` | The Journal of Finance | `journal` | 45 | `single-blind-refereed` | [JF Guide](../venues/computational-finance/journal-of-finance.md) |
| `mathematical-finance` | Mathematical Finance *(default)* | `journal` | 30 | `single-blind-refereed` | [Math. Finance Guide](../venues/computational-finance/mathematical-finance.md) |
| `siam-jfm` | SIAM Journal on Financial Mathematics | `journal` | Flexible / Archival | `single-blind-refereed` | [SIFIN Guide](../venues/computational-finance/siam-jfm.md) |
