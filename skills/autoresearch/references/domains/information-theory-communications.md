# Domain Research & Style Guide: Information Theory & Communications (信息论与通信理论)

> **#10 · `information-theory-communications`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Achievability and matching converse bounds (Shannon/finite-blocklength/rate-distortion/network IT), algebraic/modern coding theory, signal processing, and Monte Carlo BER/FER channel simulations.
- **Illustrative Sub-Directions (`direction-driven` examples):** `信道编码`, `有限块长信息论`, `无线通信`, `语义通信`, `网络信息论`, `channel coding`, `finite-blocklength information theory`, `wireless communications`, `semantic communications`
- **Expected Verification Artifacts:**
  - Achievability + matching converse proofs (proofs/*.md)
  - Exact single-letter / finite-blocklength bound evaluations
  - Monte Carlo BER/FER vs. SNR (Eb/N0) recorded plot_data
  - TikZ channel/coding/factor-graph diagrams

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Achievability and converse bounds MUST use identical channel models, power/cost constraints, feedback/CSI assumptions, and error criteria (average vs. maximal).
2. Verify special cases (BSC, BEC, AWGN, symmetric/degraded channels, zero-noise/high-SNR limits) explicitly.
3. For BER/FER simulations: report exact number of frame errors collected (e.g., >= 100 frame errors per SNR point) and exact modulation/rate normalization.
4. Check trivial baselines (uncoded transmission, time-sharing, Gaussian-input baseline, standard LDPC/Polar/Shannon limit).

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Test binary/2-state toy channels to expose broken converse inequalities or invalid Markov chain steps.
- Never confuse asymptotic capacity with finite-blocklength achievability without dispersion/O(1/sqrt(n)) terms.

## 4. Writing & Figure Conventions
- Explicit System Model section defining alphabets, channel transition kernels, codebooks, and rate/power units (bits vs. nats).
- Semi-log BER/FER vs. Eb/N0 (dB) plots with Shannon/normal-approximation reference curves.

## 5. Explicit Scope Boundaries
- Information-theoretic proofs, coding algorithms, and baseband/channel Monte Carlo simulations; excludes RF hardware/spectrum transmission.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `ieee-jsac` | IEEE Journal on Selected Areas in Communications | `journal` | 14 | `single-blind-refereed` | [IEEE JSAC Guide](../venues/information-theory-communications/ieee-jsac.md) |
| `ieee-tcom` | IEEE Transactions on Communications | `journal` | 14 | `single-blind-refereed` | [IEEE TCOM Guide](../venues/information-theory-communications/ieee-tcom.md) |
| `ieee-tit` | IEEE Transactions on Information Theory *(default)* | `journal` | Flexible / Archival | `single-blind-refereed` | [IEEE TIT Guide](../venues/information-theory-communications/ieee-tit.md) |
| `isit` | IEEE ISIT (International Symposium on Information Theory) | `conference` | 5 | `single-blind-refereed` | [ISIT Guide](../venues/information-theory-communications/isit.md) |
