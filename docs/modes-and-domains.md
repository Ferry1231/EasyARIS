# Usage Modes, Four-Level Granularity (`Domain -> Direction -> Topic -> Idea`) & 24-Domain Style Catalog

A user-facing guide to the three-axis mode matrix, zero-friction single-sentence inference, the 4-level entry spectrum, 24 first-level domain style guides × 97 venue playbooks, and custom domain/venue registration (canonical skill reference: [skills/autoresearch/references/usage-modes.md](../skills/autoresearch/references/usage-modes.md)).

> **Design Philosophy:** The **agent itself drives the research** (literature discovery, direction scouting, hypothesis formulation, proofs, experiments, and writing). The **24 Domain guides** and **97 Venue guides** exist to guide **research style, progression discipline, baseline/verification rigor, and presentation conventions**, because each domain and venue evaluates work differently.

---

## 1. Zero-Friction One-Sentence Usage

Start with one natural sentence at whatever granularity you currently have — no configuration forms required:

```text
帮我在人工智能领域，并完成一项面向 NeurIPS 的研究。
```
```text
帮我在计算机系统的 LLM 推理系统方向，完成一项面向 OSDI 的研究。
```
```text
帮我在 LLM 推理系统中研究 KV Cache 管理问题，面向 OSDI。
```
```text
基于访问模式预测的动态 KV Cache 缓存调度，面向 OSDI。
```

`ar_cli.py infer` and `ar_cli.py init --prompt "..."` automatically resolve all three mode axes plus the exact domain and venue style guides. Every inferred field can still be overridden explicitly if desired.

---

## 2. Three Orthogonal Mode Axes

### Axis A: Four-Level User Entry Mode (`entry_mode`)

| Domain（一级学科） | Direction（研究方向） | Topic（具体课题） | Idea（具体方案/假设） |
| :--- | :--- | :--- | :--- |
| 人工智能 | 多模态大模型 | 视觉幻觉 | 基于跨模态一致性的幻觉抑制方法 |
| 人工智能 | Agent | 持续学习 | 基于历史交互反馈的自适应经验选择 |
| 数学 | 组合数学 | 极值超图理论 | 利用稀疏 SOS 证书改进特定超图的 Turán 密度上界 |
| 理论物理 | 量子信息 | 量子纠缠度量 | 构造特定量子态纠缠度的可计算上下界 |
| 计算机系统 | LLM 推理系统 | KV Cache 管理 | 基于访问模式预测的动态缓存调度 |
| 运筹学 | 最优传输 | 多边际鞅最优传输 | 基于链式稀疏 SOS 的数据驱动可认证界 |

- **`domain-driven` (L1):** Broad academic domain -> agent scouts promising Directions & Topics calibrated to the target venue (auto-pairs with `adaptive`).
- **`direction-driven` (L2):** Specific sub-field / direction -> agent skips broad domain scouting and maps 3–6 sharp open Topics within that direction (auto-pairs with `adaptive`).
- **`topic-driven` (L3):** Concrete research problem -> agent formulates and stress-tests 2–4 competing Ideas for that exact topic (auto-pairs with `multi-candidate`).
- **`idea-driven` (L4):** Concrete proposed method/proof -> agent audits novelty & trivial baselines directly on your idea, then fast-tracks to `SPECIFY -> RED_TEAM` (auto-pairs with `focused`).

### Axis B: Human Oversight Mode (`mode`)
- **`guided`**: Pauses for human approval after topic/track lock (`SELECT`), before major pivots/pruning, and before final `PACKAGE`.
- **`review-on-demand`** *(default)*: Runs autonomously while writing readable `checkpoints/CP_*.md` milestones so you can inspect or steer anytime.
- **`autonomous`**: Runs end-to-end inside strict compute/round/time budgets, stopping gracefully on exhaustion or blockers.

### Axis C: Idea Progression Strategy (`progression_mode`)
- **`focused`**: Lock 1 idea and go deep end-to-end.
- **`multi-candidate`**: Explore multiple candidate ideas (`tracks/tracks.json`) and prune weaker/refuted ones by early objective evidence (`ar_cli.py track score/prune`).
- **`adaptive`**: Explore multiple candidates early, score objectively, then concentrate all remaining budget onto the single winning direction (`ar_cli.py track focus`).
- **`portfolio`**: Maintain multiple independent research projects simultaneously under `tracks/<track-id>/` (`ar_cli.py track init-subproject`), each with its own isolated state machine, claim ledger, sealed runs, and release bundle.

---

## 3. All 24 First-Level Domains & Dedicated Venue Style Guides

Each domain has its own style guide under `skills/autoresearch/references/domains/<id>.md`, and each venue has its own tailored guide under `skills/autoresearch/references/venues/<domain>/<venue>.md`:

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
python3 skills/autoresearch/scripts/ar_cli.py catalog list-domains
python3 skills/autoresearch/scripts/ar_cli.py catalog list-venues --domain computer-systems
python3 skills/autoresearch/scripts/ar_cli.py catalog show --domain formal-methods --venue cav
```

---

## 4. Adding Your Own Custom Domain or Conference/Journal Mode

Register any custom field or target venue as a **first-class mode** (complete with auto-inference keywords, `example_directions`, and an auto-generated `.md` style guide — see [examples/custom_mode_example/](../examples/custom_mode_example/README.md)):

```bash
python3 skills/autoresearch/scripts/ar_cli.py catalog add-domain \
  --from-json examples/custom_mode_example/custom_domain_spec.json

python3 skills/autoresearch/scripts/ar_cli.py catalog add-venue \
  --from-json examples/custom_mode_example/custom_venue_spec.json
```
