# Usage Modes, 24 Disciplines, 97 Venues & Custom Mode Extensibility

A standalone user-facing guide to the three-axis mode matrix, zero-friction single-sentence inference, 24 first-level disciplines, 97 conference/journal mode guides, and custom discipline/venue registration (canonical skill reference: [skills/autoresearch/references/usage-modes.md](../skills/autoresearch/references/usage-modes.md)).

---

## 1. Zero-Friction One-Sentence Usage

You never have to fill out a verbose config form. Just give one natural sentence in Chinese or English:

```text
帮我在人工智能领域，并完成一项面向 NeurIPS 的研究。
```
```text
我有一个 idea：用低秩投影加速 Sinkhorn 最优传输，面向 ICML 验证并写稿。
```
```text
帮我在形式化验证领域研究 SMT 求解器并行启发式，面向 CAV，同时探索多个方向优胜劣汰。
```
```text
全自动在密码学领域同时维护多个独立课题，面向 CRYPTO。
```

`ar_cli.py infer` and `ar_cli.py init --prompt "..."` automatically resolve all three mode axes plus the exact discipline guide and venue guide, and print a concise 1-line confirmation before starting. Every inferred field can still be overridden with explicit flags whenever desired.

---

## 2. Three Orthogonal Mode Axes

### Axis A: User Entry Mode (`entry_mode`)
- **`idea-driven`**: You already have a concrete hypothesis/method -> runs targeted novelty & trivial-baseline audit directly on your idea, then fast-tracks to formal specification & red-teaming.
- **`topic-driven`**: You give a specific sub-problem -> scouts 3–5 concrete angles within that topic.
- **`domain-driven`**: You give a broad/fuzzy discipline -> scouts 3–7 distinct high-value sub-problems calibrated to your target conference or journal.

### Axis B: Human Oversight Mode (`mode`)
- **`guided`**: Pauses for your approval after topic/idea lock (`SELECT`), before major pivots/pruning, and before final `PACKAGE`.
- **`review-on-demand`** *(default)*: Runs autonomously while writing readable `checkpoints/CP_*.md` checkpoints after major milestones so you can inspect or steer anytime.
- **`autonomous`**: Runs end-to-end inside strict compute/round/time budgets, stopping gracefully on budget exhaustion or external blockers.

### Axis C: Idea Progression Strategy (`progression_mode`)
- **`focused`**: Lock 1 idea and go deep end-to-end (default pairing for `idea-driven`).
- **`multi-candidate`**: Explore multiple candidate tracks (`tracks/tracks.json`), run cheap early falsification probes, and prune weaker tracks strictly by objective early evidence (`ar_cli.py track score/prune`).
- **`adaptive`**: Explore multiple candidates early, score objectively, then concentrate remaining budget onto the single winning track (`ar_cli.py track focus`; default pairing for `topic-driven` and `domain-driven`).
- **`portfolio`**: Maintain multiple independent research projects simultaneously under `tracks/<track-id>/` (`ar_cli.py track init-subproject`), each with its own state machine, claim ledger, sealed runs, and release bundle.

---

## 3. All 24 First-Level Disciplines & Dedicated Venue Mode Guides

Every discipline has a dedicated guidance playbook under `skills/autoresearch/references/disciplines/<id>.md`, and every conference/journal option has its own tailored guidance playbook under `skills/autoresearch/references/venues/<discipline>/<venue>.md` capturing venue-specific editorial focus, acceptance bar, page budget, evidence calibration, writing pacing, artifact policy, and common rejection modes:

1. **Mathematics (数学)** — Annals of Mathematics, JAMS, Inventiones Mathematicae, Advances in Mathematics
2. **Theoretical & Computational Physics (理论与计算物理)** — PRL, JHEP, PRD, JCP
3. **Artificial Intelligence (人工智能)** — NeurIPS, ICML, ICLR, ACL, CVPR
4. **Computer Systems & Networking (网络与计算机系统)** — OSDI, SOSP, SIGCOMM, NSDI
5. **Data Mining & Databases (数据挖掘与数据库)** — SIGMOD, VLDB/PVLDB, KDD, ICDE
6. **Algorithms & Learning Theory (算法与学习理论)** — STOC, FOCS, SODA, COLT
7. **Operations Research & Optimization (运筹学与优化)** — Operations Research, Management Science, Mathematical Programming, SIOPT
8. **Statistics & Causal Inference (统计学与因果推断)** — Annals of Statistics, JASA, JRSS-B, Biometrika
9. **Computational Mathematics & Numerical Analysis (计算数学与数值分析)** — SINUM, SISC, Mathematics of Computation, Numerische Mathematik
10. **Information Theory & Communications (信息论与通信理论)** — IEEE TIT, ISIT, IEEE JSAC, IEEE TCOM
11. **Control Theory (控制理论)** — IEEE TAC, Automatica, SICON, IEEE CDC
12. **PL & Software Engineering (程序语言与软件工程)** — POPL, PLDI, ICSE, FSE
13. **Formal Methods & Automated Reasoning (形式化验证与自动推理)** — CAV, LICS, ITP, TACAS
14. **Cryptography & Security (密码学与安全)** — CRYPTO, EUROCRYPT, IEEE S&P, ACM CCS
15. **Computational Economics & Game Theory (计算经济学与博弈论)** — ACM EC, Econometrica, GEB, WINE
16. **Computational Finance (计算金融)** — Mathematical Finance, Finance & Stochastics, SIFIN, Journal of Finance
17. **Computer Graphics (计算机图形学)** — SIGGRAPH, ACM TOG, Eurographics, IEEE TVCG
18. **Computational Chemistry & Materials Science (计算化学与材料科学)** — JCTC, J. Chem. Phys., npj Computational Materials, JACS
19. **Computational Biology & Medicine (计算生物学与医学)** — Nature Methods, Nature Medicine, ISMB/Bioinformatics, RECOMB
20. **Computational Neuroscience (计算神经科学)** — Nature Neuroscience, PLOS Comp. Biol., J. Neurosci., Neural Computation
21. **EDA & Computer Architecture (芯片设计与计算机体系结构)** — ISCA, MICRO, ASPLOS, DAC
22. **Robotics & Engineering Simulation (机器人与工程仿真)** — RSS, ICRA, IJRR, IEEE T-RO
23. **Computational Earth & Space Sciences (计算地球与空间科学)** — JAMES, GRL, ApJ, GMD
24. **Computational Social Science & Humanities (计算社会科学与人文)** — PNAS, Nature Human Behaviour, ICWSM, CSCW

Browse live via CLI:
```bash
python3 skills/autoresearch/scripts/ar_cli.py catalog list-disciplines
python3 skills/autoresearch/scripts/ar_cli.py catalog list-venues --discipline artificial-intelligence
python3 skills/autoresearch/scripts/ar_cli.py catalog show --discipline formal-methods --venue cav
```

---

## 4. Registering Your Own Custom Discipline or Conference/Journal Mode

Want to target a niche journal, workshop, or emerging interdisciplinary field not listed above? Register it as a **first-class mode** — the CLI validates your specification, stores it in the custom registry (globally or inside a workspace `--custom-dir`), wires it into single-sentence auto-inference, and **automatically generates complete discipline and venue mode guidance `.md` files**:

```bash
# Option 1: From JSON spec templates (see skills/autoresearch/assets/templates/custom_*_spec.json)
python3 skills/autoresearch/scripts/ar_cli.py catalog add-discipline \
  --from-json skills/autoresearch/assets/templates/custom_discipline_spec.json

python3 skills/autoresearch/scripts/ar_cli.py catalog add-venue \
  --from-json skills/autoresearch/assets/templates/custom_venue_spec.json

# Option 2: Direct CLI flags
python3 skills/autoresearch/scripts/ar_cli.py catalog add-venue \
  --id aaai --discipline artificial-intelligence \
  --name "AAAI Conference on Artificial Intelligence" --short-name AAAI \
  --type conference --page-limit 7 --review-style double-blind \
  --focus "Broad AI algorithms, planning, reasoning, ML, and multi-agent systems."
```
