# `autoresearch-skill` — 订阅优先、跨宿主的自主科研 Skill 与本地确定性验证工具箱

[English (README.md)](README.md) | **中文文档**

> **只需要一句话——“帮我在 xxx，并完成一项面向 xxx 的研究”——就能用你已有的 AI 订阅驱动端到端、可审计的科学研究工作流：无需天价 API 账单、不强迫填写繁琐配置表、绝不编造引用或靠模拟“Strong Accept / Oral”绕过硬门控。**

`autoresearch-skill` 将渐进式披露的 **Open Agent Skill**（`skills/autoresearch/SKILL.md`）与**零第三方依赖的 Python 3.10+ 标准库确定性路由/门控/多轨道验证引擎**（`skills/autoresearch/scripts/ar_cli.py`）结合在一起。内置 **24 个一级学科 × 97 个顶会/顶刊专属研究与写作引导模式**，并支持用户随时添加自定义学科与期刊/会议模式。

---

## 核心特色

- **一句话极简启动（零表单摩擦）：** 只需输入一句自然语言（如 *“帮我在人工智能领域，并完成一项面向 NeurIPS 的研究”*），系统自动推断**使用入口模式**（`idea-driven` / `topic-driven` / `domain-driven`）、**人类参与模式**（`guided` / `review-on-demand` / `autonomous`）、**Idea 推进策略**（`focused` / `multi-candidate` / `adaptive` / `portfolio`），以及对应的**学科引导手册 + 会议/期刊引导手册**。
- **订阅优先，零高额 API 费用：** 原生适配 Codex、Claude Code、Google Antigravity、TRAE、DeepSeek Harness (`dsh`) 与 WorkBuddy（App / IDE / CLI）。
- **零强制依赖的本地确定性工具链：** 全部 13 个核心脚本仅依赖 **Python 3.10+ 标准库**（`pyproject.toml` 零必需运行时依赖）；`pdflatex`、`pdftoppm`、`matplotlib`、`sympy`、`pytest` 自动探测并优雅降级。
- **支持用户扩展的一等自定义模式：** 通过 `ar_cli.py catalog add-discipline` / `add-venue` 可一键添加任意自定义领域与期刊/会议，自动写入注册表、接入一句话自动推断，并**自动生成完整的模式引导 `.md` 文档**。

---

## 60 秒快速上手

### 1. 一键安装到你的 AI 宿主（macOS / Linux / Windows）

```bash
# macOS / Linux（无参数运行 `./install.sh` 打开交互式菜单）
./install.sh --host codex --scope global                         # ~/.agents/skills/autoresearch
./install.sh --host claude-code --scope global --install-plugin  # Skill + 独立盲审/验证子代理插件
./install.sh --host antigravity --scope global                   # ~/.gemini/config/skills/autoresearch
./install.sh --host trae --scope global                          # ~/.trae/skills/autoresearch
./install.sh --host dsh --scope global                           # ~/.agents/skills/autoresearch + dsh 指引
./install.sh --host workbuddy --scope global                     # ~/.workbuddy/skills/autoresearch
./install.sh --export-zip ./autoresearch-skill.zip               # 导出纯净 .zip 用于 UI 上传
```

Windows PowerShell：
```powershell
.\install.ps1 -HostName codex -Scope global
.\install.ps1 -HostName claude-code -Scope global -InstallPlugin
.\install.ps1 -ExportZip .\autoresearch-skill.zip
```

各宿主详细安装教程：[Codex](docs/install/codex.md) · [Claude Code](docs/install/claude-code.md) · [Antigravity](docs/install/antigravity.md) · [TRAE](docs/install/trae.md) · [DeepSeek Harness (`dsh`)](docs/install/dsh.md) · [WorkBuddy](docs/install/workbuddy.md) ｜ 诚实实测状态矩阵：[docs/compatibility.md](docs/compatibility.md)

### 2. 一句话直接启动（自动推断模式）

```text
帮我在人工智能领域，并完成一项面向 NeurIPS 的研究。
```
或：
```text
我有一个 idea：用低秩投影加速最优传输 Sinkhorn 迭代，面向 ICML 完成验证并写稿。
```
或：
```text
全自动在密码学领域同时维护多个独立课题，面向 CRYPTO。
```

### 3. 本地确定性 CLI 快速体验

```bash
# 体验一句话自动推断（模式 + 学科 + 会议/期刊 + 引导手册路径）
python3 skills/autoresearch/scripts/ar_cli.py infer \
  --prompt "帮我在形式化验证领域研究 SMT 求解器并行启发式，面向 CAV，同时探索多个方向优胜劣汰"

# 一句话直接初始化标准化研究工作区
python3 skills/autoresearch/scripts/ar_cli.py init \
  --workspace ./my_research --prompt "帮我在人工智能领域，并完成一项面向 NeurIPS 的研究"

# 查看全部 24 个一级学科与 97 个会议/期刊，或添加你自己的自定义模式
python3 skills/autoresearch/scripts/ar_cli.py catalog list-disciplines
python3 skills/autoresearch/scripts/ar_cli.py catalog list-venues --discipline artificial-intelligence
python3 skills/autoresearch/scripts/ar_cli.py catalog add-discipline --from-json skills/autoresearch/assets/templates/custom_discipline_spec.json
python3 skills/autoresearch/scripts/ar_cli.py catalog add-venue --from-json skills/autoresearch/assets/templates/custom_venue_spec.json
```

---

## 三大核心使用模式矩阵

完整说明见 [docs/modes-and-disciplines.md](docs/modes-and-disciplines.md)：

| 模式维度 | 可选模式 | 核心机制 |
| :--- | :--- | :--- |
| **1. 用户使用模式 (`entry_mode`)** | **`idea-driven`**（已有具体 idea）<br>**`topic-driven`**（给出具体子题）<br>**`domain-driven`**（给出模糊大领域） | 决定 `SCOUT/SELECT` 的发散深度：已有 idea 直接做新颖性与平凡基线体检并快速进入形式化与红队；具体子题聚焦 3–5 个切入点；模糊领域做全景 3–7 方向侦察。 |
| **2. 用户参与模式 (`mode`)** | **`guided`**（关键节点人工审批）<br>**`review-on-demand`**（默认，自动推进+里程碑检查点）<br>**`autonomous`**（硬预算内无人值守自跑） | 平衡人类掌控感与省心程度，断线后随时通过 `ar_cli.py state resume` 无损续跑。 |
| **3. Idea 推进模式 (`progression_mode`)** | **`focused`**（聚焦单一 Idea 持续深入）<br>**`multi-candidate`**（同时探索多方向，按早期证据淘汰弱项）<br>**`adaptive`**（先多路探索，再集中资源攻克最优方向）<br>**`portfolio`**（同时维护多个独立子研究项目 `tracks/<id>/`） | 由 `ar_cli.py track` 确定性管理轨道登记、客观早期评分、淘汰剪枝、资源收敛与独立子项目初始化；所有被淘汰轨道透明保留在 `release/limitations.md`。 |

---

## 24 个一级学科 × 97 个会议/期刊专属模式引导（支持自定义扩展）

每个学科均配有独立模式引导文档（`skills/autoresearch/references/disciplines/<id>.md`），每个会议/期刊均配有独立的研究设计、证据标尺、写作节奏与常见拒稿防雷指南（`skills/autoresearch/references/venues/<discipline>/<venue>.md`）：

1. **数学（Mathematics）**：Annals of Mathematics · JAMS · Inventiones Mathematicae · Advances in Mathematics
2. **理论与计算物理（Physics）**：PRL · JHEP · PRD · JCP
3. **人工智能（Artificial Intelligence）**：NeurIPS · ICML · ICLR · ACL · CVPR
4. **网络与计算机系统（Computer Systems）**：OSDI · SOSP · SIGCOMM · NSDI
5. **数据挖掘与数据库（Data Mining & Databases）**：SIGMOD · PVLDB/VLDB · KDD · ICDE
6. **算法与学习理论（Algorithms & Learning Theory）**：STOC · FOCS · SODA · COLT
7. **运筹学与优化（Operations Research）**：Operations Research · Management Science · Mathematical Programming · SIOPT
8. **统计学与因果推断（Statistics & Causal Inference）**：Annals of Statistics · JASA · JRSS-B · Biometrika
9. **计算数学与数值分析（Numerical Analysis）**：SINUM · SISC · Mathematics of Computation · Numerische Mathematik
10. **信息论与通信理论（Information Theory & Communications）**：IEEE TIT · ISIT · IEEE JSAC · IEEE TCOM
11. **控制理论（Control Theory）**：IEEE TAC · Automatica · SICON · IEEE CDC
12. **程序语言与软件工程（PL & Software Engineering）**：POPL · PLDI · ICSE · FSE
13. **形式化验证与自动推理（Formal Methods）**：CAV · LICS · ITP · TACAS
14. **密码学与安全（Cryptography & Security）**：CRYPTO · EUROCRYPT · IEEE S&P · ACM CCS
15. **计算经济学与博弈论（Computational Economics）**：ACM EC · Econometrica · GEB · WINE
16. **计算金融（Computational Finance）**：Mathematical Finance · Finance & Stochastics · SIFIN · Journal of Finance
17. **计算机图形学（Computer Graphics）**：SIGGRAPH · ACM TOG · Eurographics · IEEE TVCG
18. **计算化学与材料科学（Chemistry & Materials）**：JCTC · J. Chem. Phys. · npj Computational Materials · JACS
19. **计算生物学与医学（Computational Biology & Medicine）**：Nature Methods · Nature Medicine · ISMB/Bioinformatics · RECOMB
20. **计算神经科学（Computational Neuroscience）**：Nature Neuroscience · PLOS Comp. Biol. · J. Neurosci. · Neural Computation
21. **芯片设计与计算机体系结构（EDA & Architecture）**：ISCA · MICRO · ASPLOS · DAC
22. **机器人与工程仿真（Robotics & Engineering）**：RSS · ICRA · IJRR · IEEE T-RO
23. **计算地球与空间科学（Earth & Space Sciences）**：JAMES · GRL · ApJ · GMD
24. **计算社会科学与人文（Computational Social Science）**：PNAS · Nature Human Behaviour · ICWSM · CSCW

---

## 十一态硬门控、出版级视觉工坊与两段式论文流水线

- **硬门控防作弊（`state_manager.py` / `ledger_validator.py` / `archive_sealer.py` / `handoff_builder.py`）：** 理论状态与实验状态彻底解耦；假设变更自动沿 DAG 传播 `stale` 标记；盲审脱敏剥离作者吹捧与模拟打分；实验归档 SHA-256 不可变封印防篡改。
- **出版级制图（[docs/figure-aesthetics-guide.md](docs/figure-aesthetics-guide.md)）：** 原生 LaTeX TikZ 概念图 + 解耦 Matplotlib 实验图 + 10 项 Oral 级视觉检查清单 + 至少 2 轮 300 DPI PNG 巡检。
- **分节再全篇写论文（[docs/section-by-section-writing.md](docs/section-by-section-writing.md)）：** 先审计附录证明 -> 程序化生成表格（`\caption` 严格置于 `\begin{tabular}` 之上） -> 按依赖顺序逐节打磨正文 -> 标题与摘要最后定稿 -> `paper-audit` 审计。
- **科学诚信红线（[docs/research-integrity.md](docs/research-integrity.md)）：** 诚实输出 `verified_draft`、`negative_result` 或 `incomplete_budget_stop` 三类一等发布包。

---

## 示例回放与测试验证

```bash
pytest -v
# 或零依赖标准库测试：
python3 -m unittest discover -s tests -v
```

## 开源协议

MIT License — 详见 [LICENSE](LICENSE)。
