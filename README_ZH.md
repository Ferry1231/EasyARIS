# `autoresearch-skill` — 订阅优先、跨宿主的自主科研 Skill 与本地确定性验证工具箱

[English (README.md)](README.md) | **中文文档**

> **只需要一句话——“帮我在 xxx，并完成一项面向 xxx 的研究”——就能用你已有的 AI 订阅驱动端到端、可审计的科学研究工作流：无需天价 API 账单、不强迫填写繁琐配置表、绝不编造引用或靠模拟“Strong Accept / Oral”绕过硬门控。**

`autoresearch-skill` 将渐进式披露的 **Open Agent Skill**（`skills/autoresearch/SKILL.md`）与**零第三方依赖的 Python 3.10+ 标准库确定性路由/门控/多轨道引擎**（`skills/autoresearch/scripts/ar_cli.py`）结合在一起。由 **Agent 本身驱动科研探索与问题求解**，而内置的 **24 个一级学科（Domain）× 97 个顶会/顶刊（Venue）模式指南**（支持用户随时自定义扩展）负责精准校准不同学科与期刊会议的研究风格、推进规范、验证门控与写作节奏。

---

## 核心特色

- **一句话极简启动（四级粒度自动识别）：** 无论你现在处于 `Domain（大领域）-> Direction（研究方向）-> Topic（具体课题）-> Idea（具体方案）` 哪一层，只需输入一句自然语言，系统自动推断入口模式、人类参与模式、Idea 推进策略以及对应的学科与会议/期刊风格手册。
- **Agent 驱动探索，Domain 指引风格：** 24 个一级学科不是死板脚本，而是帮助 Agent 遵循各学科独特的研究推进习惯与严谨度门槛；真正的选题发散、证明推演与实验攻坚由 Agent 自主完成。
- **订阅优先，零强制第三方依赖：** 原生适配 Codex、Claude Code、Google Antigravity、TRAE、DeepSeek Harness (`dsh`) 与 WorkBuddy；全部核心脚本仅依赖 Python 3.10+ 标准库。
- **支持用户扩展的一等自定义模式：** 通过 `ar_cli.py catalog add-domain` / `add-venue` 一键注册自定义领域与期刊/会议，自动接入一句话推断并**自动生成完整的模式引导 `.md` 手册**。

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

各宿主安装指南：[Codex](docs/install/codex.md) · [Claude Code](docs/install/claude-code.md) · [Antigravity](docs/install/antigravity.md) · [TRAE](docs/install/trae.md) · [DeepSeek Harness (`dsh`)](docs/install/dsh.md) · [WorkBuddy](docs/install/workbuddy.md) ｜ 诚实实测状态矩阵：[docs/compatibility.md](docs/compatibility.md)

### 2. 四级粒度一句话直接启动

| 粒度层级 | 一句话示例 | 自动推断配置 |
| :--- | :--- | :--- |
| **Domain** (`domain-driven`) | `帮我在人工智能领域，并完成一项面向 NeurIPS 的研究` | `domain-driven` · `review-on-demand` · `adaptive` · AI / NeurIPS |
| **Direction** (`direction-driven`) | `帮我在计算机系统的 LLM 推理系统方向，完成一项面向 OSDI 的研究` | `direction-driven` · `review-on-demand` · `adaptive` · 计算机系统 / OSDI |
| **Topic** (`topic-driven`) | `帮我在 LLM 推理系统中研究 KV Cache 管理问题，面向 OSDI` | `topic-driven` · `review-on-demand` · `multi-candidate` · 计算机系统 / OSDI |
| **Idea** (`idea-driven`) | `基于访问模式预测的动态 KV Cache 缓存调度，面向 OSDI` | `idea-driven` · `review-on-demand` · `focused` · 计算机系统 / OSDI |

更多四级粒度示例见 [examples/quickstart_prompts.md](examples/quickstart_prompts.md)。

### 3. 本地 CLI 快速体验

```bash
# 体验一句话自动推断
python3 skills/autoresearch/scripts/ar_cli.py infer \
  --prompt "帮我在运筹学的最优传输方向，完成一项面向 Mathematical Programming 的研究"

# 一句话初始化标准化研究工作区
python3 skills/autoresearch/scripts/ar_cli.py init \
  --workspace ./my_research --prompt "帮我在人工智能领域，并完成一项面向 NeurIPS 的研究"

# 查看全部 24 个领域与 97 个会议/期刊，或添加你自己的自定义模式
python3 skills/autoresearch/scripts/ar_cli.py catalog list-domains
python3 skills/autoresearch/scripts/ar_cli.py catalog list-venues --domain computer-systems
python3 skills/autoresearch/scripts/ar_cli.py catalog add-domain --from-json examples/custom_mode_example/custom_domain_spec.json
python3 skills/autoresearch/scripts/ar_cli.py catalog add-venue --from-json examples/custom_mode_example/custom_venue_spec.json
```

---

## 三大核心使用模式矩阵

完整说明见 [docs/modes-and-domains.md](docs/modes-and-domains.md)：

| 模式维度 | 可选模式 | 核心机制 |
| :--- | :--- | :--- |
| **1. 用户入口模式 (`entry_mode`)** | **`domain-driven`**（一级学科大领域）<br>**`direction-driven`**（具体研究方向/子领域）<br>**`topic-driven`**（具体研究课题/问题）<br>**`idea-driven`**（已有具体核心方法/假设） | 对应 `Domain -> Direction -> Topic -> Idea` 四级颗粒度，自动调整 `SCOUT/SELECT` 的发散宽度与起跑位置。 |
| **2. 人类参与模式 (`mode`)** | **`guided`**（关键节点人工审批）<br>**`review-on-demand`**（默认，自动推进+里程碑检查点）<br>**`autonomous`**（硬预算内无人值守自跑） | 平衡人工把关与省心程度，断线后随时通过 `ar_cli.py state resume` 无损续跑。 |
| **3. Idea 推进模式 (`progression_mode`)** | **`focused`**（聚焦单一 Idea 持续深入）<br>**`multi-candidate`**（同时探索多方向，按早期证据淘汰弱项）<br>**`adaptive`**（先多路探索，再集中资源攻克最优方向）<br>**`portfolio`**（同时维护多个独立子研究项目 `tracks/<id>/`） | 由 `ar_cli.py track` 确定性管理轨道登记、客观早期评分、剪枝淘汰、收敛聚焦与独立子工作区管理；所有被淘汰轨道诚实留档在 `release/limitations.md`。 |

---

## 24 个一级学科（Domain）× 97 个会议/期刊风格指南

每个领域均配有独立的研究与推进风格手册（`skills/autoresearch/references/domains/<id>.md`），每个会议/期刊均配有独立的证据标尺、写作节奏与常见拒稿防雷指南（`skills/autoresearch/references/venues/<domain>/<venue>.md`）：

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

## 示例与测试验证

- 使用示例与自定义模式示例：[examples/](examples/README.md)
- 自动化测试套件与离线回放夹具（`tests/fixtures/`）：
  ```bash
  pytest -v
  python3 -m unittest discover -s tests -v
  ```

## 开源协议

MIT License — 详见 [LICENSE](LICENSE)。
