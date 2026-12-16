# Usage Modes, Idea Progression Strategies & 24-Discipline Catalog Guide

`autoresearch-skill` organizes every research run along **three orthogonal operational axes** plus a **24-discipline × 97-venue catalog** (extensible with user-defined custom disciplines and venues) — while requiring **only a single natural-language sentence** from the user.

---

## 1. Zero-Friction Single-Sentence Interaction Contract

**NEVER force the user to fill out a multi-field configuration form.**
The simplest valid user request is a single sentence such as:
- *"帮我在人工智能领域，并完成一项面向 NeurIPS 的研究。"*
- *"我有一个 idea：用稀疏投影加速最优传输，帮我按 ICML 标准验证并成稿。"*
- *"Help me explore computational biology and complete a study targeting Nature Methods."*

Immediately run deterministic inference via:
```bash
python3 <skill_dir>/scripts/ar_cli.py infer --prompt "<user sentence>"
```
Or initialize directly in one command:
```bash
python3 <skill_dir>/scripts/ar_cli.py init --workspace ./research_workspace --prompt "<user sentence>"
```

Report the inferred configuration concisely in 2–3 lines (entry mode, oversight mode, progression strategy, discipline, target venue, and exact mode guides loaded) and proceed immediately unless `guided` mode requests approval.

---

## 2. Axis 1: User Entry Mode (`entry_mode`)

| Entry Mode | Trigger Pattern | How `SCOUT` & `SELECT` Adapt | Default Pairing |
| :--- | :--- | :--- | :--- |
| **`idea-driven`** | User supplies a concrete idea, method, conjecture, or hypothesis (*"我有一个 idea..."*, *"my hypothesis is..."*). | Do **not** brainstorm unrelated topics. Run a focused novelty check, closest prior-theorem comparison, and trivial/static baseline check directly on the user's idea, then advance immediately to `SPECIFY` -> `RED_TEAM`. | `focused` |
| **`topic-driven`** | User supplies a specific sub-problem or technical topic (*"研究 SMT 求解器并行启发式"*, *"speculative decoding KV compression"*). | Scout 3–5 genuinely distinct angles/formulations within that specific topic, run trivial-baseline & resource-fit checks, and rank candidates objectively. | `adaptive` |
| **`domain-driven`** | User supplies a broad or fuzzy discipline (*"帮我在人工智能领域..."*, *"computational finance"*). | Run full landscape scouting across 3–7 distinct high-value sub-problems within the discipline calibrated to the target venue's acceptance bar. | `adaptive` |

---

## 3. Axis 2: Human Oversight Mode (`mode`)

| Oversight Mode | Milestone Behavior | Stops / Pauses |
| :--- | :--- | :--- |
| **`guided`** | Writes `checkpoints/CP_*.md` and **pauses** for human approval at key junctions. | Pauses after `SELECT` (topic/idea lock), before major scope pivots or portfolio pruning, and before `PACKAGE`. |
| **`review-on-demand`** *(default)* | Runs autonomously while writing clean `checkpoints/CP_*.md` after `SELECT`, `SPECIFY`, `VERIFY`, and `PACKAGE`. | Never blocks unnecessarily; human can inspect, steer, or pause at any checkpoint. |
| **`autonomous`** | Executes end-to-end inside strict `max_rounds`, `max_wall_seconds`, and `max_execution_runs` budgets. | Stops only on budget exhaustion (`incomplete_budget_stop`), missing permissions, or irreplaceable external blockers. |

---

## 4. Axis 3: Idea Progression Strategy (`progression_mode`)

Managed deterministically by `scripts/track_manager.py` (`ar_cli.py track ...`) via `tracks/tracks.json`:

| Strategy | Working Mechanism | CLI Lifecycle (`ar_cli.py track ...`) | Best For |
| :--- | :--- | :--- | :--- |
| **`focused`** | Lock **1** idea track (`TRK-001`) and drive it deeply end-to-end (maximum depth per unit budget). | `track add` (auto-promotes single track; refuses > 1 active track). | `idea-driven` runs or tight compute/round budgets. |
| **`multi-candidate`** | Explore **multiple** candidate tracks (`TRK-001..TRK-00K`) concurrently, run cheap early falsification/trivial-baseline probes, and **prune weak or refuted directions** by objective early evidence. | `track add` (multiple) -> early probes -> `track score` -> `track prune --reason ...`. | Uncertain `topic-driven` or `domain-driven` problems where early empirical/counterexample elimination saves deep effort. |
| **`adaptive`** *(default for topic/domain)* | **Phase 1 (Explore):** Register and probe 2–4 candidate tracks with a bounded exploration budget.<br>**Phase 2 (Focus):** Score tracks strictly on objective criteria (`verifiability`, `baseline_beat`, `novelty`, `resource_fit`, `falsification_status`), prune refuted tracks, and call `track focus` to concentrate 100% of remaining budget on the winning track. | `track add` -> `track score` -> `track prune` -> `track focus --id TRK-00X`. | Best default balance of breadth + depth for `topic-driven` and `domain-driven` research. |
| **`portfolio`** | Maintain **multiple independent research projects** simultaneously under one workspace (`tracks/<track-id>/`), each with its own isolated `state.json`, `claims/ledger.jsonl`, sealed `runs/`, and `release/` bundle, sharing a top-level budget supervisor. | `track add` -> `track init-subproject --id TRK-001` (and `TRK-002`, ...) -> drive each child workspace independently. | Multi-paper lab agendas, parallel orthogonal hypotheses, or overnight multi-project exploration. |

**Integrity Rule for Multi-Track Progression:** Never prune or promote a track using simulated reviewer scores (`"Oral"`, `"9/10"`). Pruned and parked tracks are preserved transparently in `tracks/tracks.json` and summarized in `release/limitations.md`.

---

## 5. 24 First-Level Disciplines & Optional Target Venues

Every built-in discipline lives in `registry/disciplines.json` with a dedicated mode guide in `references/disciplines/<discipline-id>.md`, and every built-in conference/journal lives in `registry/venues.json` with a dedicated mode guide in `references/venues/<discipline-id>/<venue-id>.md`.

| # | Discipline ID | Discipline (EN / ZH) | Built-In Venue Options |
| :-: | :--- | :--- | :--- |
| 1 | `mathematics` | Mathematics / 数学 | `annals-of-mathematics`, `jams`, `inventiones`, `advances-in-mathematics` |
| 2 | `physics` | Theoretical & Computational Physics / 理论与计算物理 | `prl`, `jhep`, `prd`, `jcp-physics` |
| 3 | `artificial-intelligence` | Artificial Intelligence / 人工智能 | `neurips`, `icml`, `iclr`, `acl`, `cvpr` |
| 4 | `computer-systems` | Computer Systems & Networking / 网络与计算机系统 | `osdi`, `sosp`, `sigcomm`, `nsdi` |
| 5 | `data-mining-databases` | Data Mining & Databases / 数据挖掘与数据库 | `sigmod`, `vldb`, `kdd`, `icde` |
| 6 | `algorithms-learning-theory` | Algorithms & Learning Theory / 算法与学习理论 | `stoc`, `focs`, `soda`, `colt` |
| 7 | `operations-research` | Operations Research & Optimization / 运筹学与优化 | `operations-research`, `management-science`, `mathematical-programming`, `siam-jopt` |
| 8 | `statistics-causal-inference` | Statistics & Causal Inference / 统计学与因果推断 | `annals-of-statistics`, `jasa`, `jrssb`, `biometrika` |
| 9 | `numerical-analysis` | Computational Math & Numerical Analysis / 计算数学与数值分析 | `siam-jnum`, `siam-sisc`, `math-comp`, `numerische-mathematik` |
| 10 | `information-theory-communications` | Information Theory & Communications / 信息论与通信理论 | `ieee-tit`, `isit`, `ieee-jsac`, `ieee-tcom` |
| 11 | `control-theory` | Control Theory / 控制理论 | `ieee-tac`, `automatica`, `siam-jco`, `cdc` |
| 12 | `pl-software-engineering` | PL & Software Engineering / 程序语言与软件工程 | `popl`, `pldi`, `icse`, `fse` |
| 13 | `formal-methods` | Formal Methods & Automated Reasoning / 形式化验证与自动推理 | `cav`, `lics`, `itp`, `tacas` |
| 14 | `cryptography-security` | Cryptography & Security / 密码学与安全 | `crypto`, `eurocrypt`, `ieee-sp`, `ccs` |
| 15 | `computational-economics` | Computational Economics & Game Theory / 计算经济学与博弈论 | `acm-ec`, `econometrica`, `games-econ-behavior`, `wine` |
| 16 | `computational-finance` | Computational Finance / 计算金融 | `mathematical-finance`, `finance-and-stochastics`, `siam-jfm`, `journal-of-finance` |
| 17 | `computer-graphics` | Computer Graphics / 计算机图形学 | `siggraph`, `tog`, `eurographics`, `ieee-tvcg` |
| 18 | `chemistry-materials` | Computational Chemistry & Materials / 计算化学与材料科学 | `jctc`, `jcp-chem`, `npj-computational-materials`, `jacs` |
| 19 | `computational-biology-medicine` | Computational Biology & Medicine / 计算生物学与医学 | `nature-methods`, `nature-medicine`, `ismb-bioinformatics`, `recomb` |
| 20 | `computational-neuroscience` | Computational Neuroscience / 计算神经科学 | `nature-neuroscience`, `plos-comp-bio`, `journal-of-neuroscience`, `neural-computation` |
| 21 | `eda-architecture` | EDA & Computer Architecture / 芯片设计与计算机体系结构 | `isca`, `micro`, `asplos`, `dac` |
| 22 | `robotics-engineering` | Robotics & Engineering Simulation / 机器人与工程仿真 | `rss`, `icra`, `ijrr`, `ieee-tro` |
| 23 | `earth-space-sciences` | Computational Earth & Space Sciences / 计算地球与空间科学 | `james`, `grl`, `apj`, `gmd` |
| 24 | `computational-social-science` | Computational Social Science & Humanities / 计算社会科学与人文 | `pnas`, `nature-human-behaviour`, `icwsm`, `cscw` |

Always load **ONLY** the 1 active discipline guide (`references/disciplines/<id>.md`) and 1 active venue guide (`references/venues/<discipline>/<venue>.md`) listed in `state.json["mode_guides"]`. Never bulk-load other disciplines or venues into context.

---

## 6. Extending the Catalog: User-Defined Custom Disciplines & Venues

Users can promote ANY custom research field or target journal/conference into a **first-class mode** (complete with structured metadata, auto-inference aliases, and an automatically generated mode guidance `.md` file):

```bash
# 1. Add a custom discipline (via flags or --from-json assets/templates/custom_discipline_spec.json)
python3 <skill_dir>/scripts/ar_cli.py catalog add-discipline \
  --id quantum-error-correction \
  --name-en "Quantum Error Correction" \
  --name-zh "量子纠错" \
  --legacy-profile theo-hep-physics \
  --alias "qec" --alias "量子纠错" \
  --gate "Verify stabilizer commutation and exact [[n,k,d]] parameters algebraically."

# 2. Add a custom conference or journal under any built-in or custom discipline
python3 <skill_dir>/scripts/ar_cli.py catalog add-venue \
  --id prx-quantum \
  --discipline quantum-error-correction \
  --name "PRX Quantum" \
  --short-name "PRX Quantum" \
  --type journal \
  --page-limit 18 \
  --review-style single-blind-refereed

# 3. Inspect or remove custom entries without affecting built-in catalog
python3 <skill_dir>/scripts/ar_cli.py catalog show --discipline quantum-error-correction --venue prx-quantum
python3 <skill_dir>/scripts/ar_cli.py catalog remove-custom --venue prx-quantum
```

Pass `--custom-dir <path>` to store custom modes inside a project workspace instead of modifying the global skill directory.
