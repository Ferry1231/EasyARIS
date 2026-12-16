# Usage Modes, Four-Level Entry Hierarchy & 24-Domain Style Catalog

`autoresearch-skill` organizes every research session along **three orthogonal operational axes** plus **24 first-level Domain style guides × 97 flagship Venue playbooks** (extensible with user-defined custom domains and venues) — while requiring **only a single natural-language sentence** from the user.

> **Core Design Principle:** The **agent itself drives scientific discovery, topic ideation, hypothesis formulation, and technical execution**. The 24 Domain guides and 97 Venue guides exist specifically to calibrate **research style, progression discipline, baseline/verification rigor, and manuscript conventions**, because each academic domain and target venue has distinct norms.

---

## 1. Zero-Friction Single-Sentence Contract

**NEVER force the user to fill out a multi-field configuration form.** A single sentence at any level of clarity is sufficient:
- *"帮我在人工智能领域，并完成一项面向 NeurIPS 的研究。"*
- *"帮我在计算机系统的 LLM 推理系统方向，完成一项面向 OSDI 的研究。"*
- *"帮我研究极值超图理论，面向 Advances in Mathematics。"*
- *"基于链式稀疏 SOS 的多边际鞅最优传输数据驱动可认证界，面向 Mathematical Programming。"*

Run deterministic inference or direct initialization:
```bash
python3 <skill_dir>/scripts/ar_cli.py infer --prompt "<user sentence>"
python3 <skill_dir>/scripts/ar_cli.py init --workspace ./research_workspace --prompt "<user sentence>"
```

---

## 2. Axis 1: Four-Level Entry Mode (`entry_mode`)

Research requests naturally sit along a **4-level granularity hierarchy (`Domain -> Direction -> Topic -> Idea`)**:

| Domain（一级学科） | Direction（研究方向） | Topic（具体课题） | Idea（具体方案/假设） |
| :--- | :--- | :--- | :--- |
| 人工智能 | 多模态大模型 | 视觉幻觉 | 基于跨模态一致性的幻觉抑制方法 |
| 人工智能 | Agent | 持续学习 | 基于历史交互反馈的自适应经验选择 |
| 数学 | 组合数学 | 极值超图理论 | 利用稀疏 SOS 证书改进特定超图的 Turán 密度上界 |
| 理论物理 | 量子信息 | 量子纠缠度量 | 构造特定量子态纠缠度的可计算上下界 |
| 计算机系统 | LLM 推理系统 | KV Cache 管理 | 基于访问模式预测的动态缓存调度 |
| 运筹学 | 最优传输 | 多边际鞅最优传输 | 基于链式稀疏 SOS 的数据驱动可认证界 |

| Entry Mode | Granularity | How `SCOUT` & `SELECT` Adapt | Auto-Paired Progression |
| :--- | :--- | :--- | :--- |
| **`domain-driven`** | L1: Broad first-level domain | Scout promising **Directions** & **Topics** across the domain calibrated to the target venue; run trivial-baseline & resource-fit triage. | `adaptive` |
| **`direction-driven`** | L2: Research sub-field / direction | Skip broad discipline scouting; explore 3–6 sharp open **Topics** & early **Ideas** inside that exact direction, checking closest prior art & strong baselines. | `adaptive` |
| **`topic-driven`** | L3: Specific research problem | Focus directly on formulating & stress-testing 2–4 competing **Ideas** (mechanisms/proofs/algorithms) that solve the exact stated topic. | `multi-candidate` |
| **`idea-driven`** | L4: Concrete proposed idea | Do **not** brainstorm unrelated topics. Run a targeted novelty check, closest prior-theorem comparison, and trivial-baseline check directly on the user's idea, then fast-track to `SPECIFY` -> `RED_TEAM`. | `focused` |

---

## 3. Axis 2: Human Oversight Mode (`mode`)

| Oversight Mode | Milestone Behavior | Stops / Pauses |
| :--- | :--- | :--- |
| **`guided`** | Writes `checkpoints/CP_*.md` and **pauses** for human approval at key junctions. | Pauses after `SELECT` (topic/track lock), before major scope pivots or portfolio pruning, and before `PACKAGE`. |
| **`review-on-demand`** *(default)* | Runs autonomously while writing clean `checkpoints/CP_*.md` after `SELECT`, `SPECIFY`, `VERIFY`, and `PACKAGE`. | Continues smoothly; human inspects, steers, or pauses anytime. |
| **`autonomous`** | Executes end-to-end inside strict `max_rounds`, `max_wall_seconds`, and `max_execution_runs` budgets. | Stops only on budget exhaustion (`incomplete_budget_stop`), missing permissions, or irreplaceable external blockers. |

---

## 4. Axis 3: Idea Progression Strategy (`progression_mode`)

Managed deterministically by `scripts/track_manager.py` (`ar_cli.py track ...`) via `tracks/tracks.json`:

| Strategy | Working Mechanism | CLI Lifecycle (`ar_cli.py track ...`) | Best For |
| :--- | :--- | :--- | :--- |
| **`focused`** | Lock **1** idea track (`TRK-001`) and drill deep end-to-end. | `track add` (auto-promotes single track; blocks > 1 active track). | `idea-driven` runs or tight compute budgets. |
| **`multi-candidate`** | Explore **multiple** candidate ideas concurrently, run cheap early falsification probes, and **prune weaker/refuted directions** strictly by early objective evidence. | `track add` (multiple) -> early probes -> `track score` -> `track prune --reason ...`. | `topic-driven` problems with several competing technical approaches. |
| **`adaptive`** | **Explore** multiple candidates early with bounded budget, score objectively (`verifiability`, `baseline_beat`, `novelty`, `resource_fit`, `falsification_status`), prune weak tracks, then call `track focus` to concentrate 100% of remaining resources on the strongest surviving direction. | `track add` -> `track score` -> `track prune` -> `track focus --id TRK-00X`. | `domain-driven` and `direction-driven` discovery balancing breadth and depth. |
| **`portfolio`** | Maintain **multiple independent research projects** simultaneously under `tracks/<track-id>/`, each with isolated `state.json`, `claims/ledger.jsonl`, sealed `runs/`, and `release/` bundles. | `track add` -> `track init-subproject --id TRK-001` (and `TRK-002`, ...). | Parallel multi-paper agendas or overnight independent explorations. |

**Integrity Rule:** Never prune or promote tracks using simulated reviewer scores (`"Oral"`, `"9/10"`). Pruned and parked tracks are preserved transparently in `tracks/tracks.json` and `release/limitations.md`.

---

## 5. 24 First-Level Domains (Style Guides) & 97 Venue Modes

Every built-in domain lives in `registry/domains.json` with a dedicated style guide in `references/domains/<domain-id>.md`, and every built-in conference/journal lives in `registry/venues.json` with a dedicated guide in `references/venues/<domain-id>/<venue-id>.md`.

| # | Domain ID | Domain (EN / ZH) | Built-In Venue Options |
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

Always load **ONLY** the 1 active domain style guide (`references/domains/<id>.md`) and 1 active venue style guide (`references/venues/<domain>/<venue>.md`) listed in `state.json["mode_guides"]`.

---

## 6. Adding User-Defined Custom Domains & Venues

Promote ANY custom field or target journal/conference into a **first-class mode** (complete with auto-inference aliases, `example_directions`, and an automatically generated `.md` style guide):

```bash
# Add a custom domain (via flags or --from-json assets/templates/custom_domain_spec.json)
python3 <skill_dir>/scripts/ar_cli.py catalog add-domain \
  --from-json <skill_dir>/assets/templates/custom_domain_spec.json

# Add a custom conference or journal under any built-in or custom domain
python3 <skill_dir>/scripts/ar_cli.py catalog add-venue \
  --from-json <skill_dir>/assets/templates/custom_venue_spec.json

# Inspect or cleanly remove custom entries
python3 <skill_dir>/scripts/ar_cli.py catalog show --domain quantum-information-engineering --venue prx-quantum
python3 <skill_dir>/scripts/ar_cli.py catalog remove-custom --venue prx-quantum
```

Pass `--custom-dir <path>` to store custom modes inside a project workspace without mutating the global skill directory.
