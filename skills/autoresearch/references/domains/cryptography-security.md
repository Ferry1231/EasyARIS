# Domain Research & Style Guide: Cryptography & Security (密码学与安全)

> **#14 · `cryptography-security`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Provable cryptographic reductions (game-hopping/UC/simulation-based security under exact hardness assumptions), lattice/ZK/MPC/FHE protocol design, threat modeling, and ethical security/defense evaluations.
- **Illustrative Sub-Directions (`direction-driven` examples):** `零知识证明`, `格密码`, `多方安全计算`, `全同态加密`, `差分隐私`, `系统安全`, `zero-knowledge proofs`, `lattice cryptography`, `secure multiparty computation`, `fully homomorphic encryption`
- **Expected Verification Artifacts:**
  - Explicit threat/adversary model & hardness assumptions
  - Complete game-hopping / simulator security proofs (proofs/*.md)
  - Concrete parameter selection (bit-security level, proof size, prover/verifier time)
  - Constant-time / side-channel / ethical disclosure audit

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Explicitly state the adversary model (semi-honest vs. malicious, static vs. adaptive, QROM/ROM vs. standard model) and exact hardness assumptions (LWE, SIS, DDH, etc.).
2. Every security proof MUST explicitly track advantage loss / tightness across every hybrid game hop — no informal 'indistinguishable' leaps.
3. Concrete cryptographic benchmarks MUST report security level (e.g., 128-bit), communication bytes, prover/verifier time, and single-threaded vs. multi-threaded fairness.
4. STRICT ETHICS GUARDRAIL: Never generate weaponized exploits against live unauthorized targets or leak credentials/private data.

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Attempt concrete attacks (algebraic, lattice BKZ/estimator, malleability, replay, Chosen-Ciphertext) against the protocol in RED_TEAM before proving security.
- Verify concrete security parameters do not fall below claimed bit-security under standard attack estimators.

## 4. Writing & Figure Conventions
- Standard game/oracle boxes and protocol interaction diagrams in crisp native TikZ.
- Comparison table contrasting Assumption, Security Model, Proof Size / Comm., Prover Time, Verifier Time.

## 5. Explicit Scope Boundaries
- Provable cryptography, defensive security, privacy analysis, and authorized local benchmark prototypes; zero live unauthorized exploitation.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `ccs` | ACM CCS (Computer and Communications Security) | `conference` | 12 | `double-blind` | [ACM CCS Guide](../venues/cryptography-security/ccs.md) |
| `crypto` | IACR CRYPTO (Annual International Cryptology Conference) *(default)* | `conference` | 30 | `double-blind` | [CRYPTO Guide](../venues/cryptography-security/crypto.md) |
| `eurocrypt` | IACR EUROCRYPT | `conference` | 30 | `double-blind` | [EUROCRYPT Guide](../venues/cryptography-security/eurocrypt.md) |
| `ieee-sp` | IEEE Symposium on Security and Privacy (S&P / Oakland) | `conference` | 13 | `double-blind` | [IEEE S&P Guide](../venues/cryptography-security/ieee-sp.md) |
