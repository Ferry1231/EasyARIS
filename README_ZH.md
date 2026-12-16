# EasyARIS（`autoresearch-skill`）— 订阅优先、跨宿主的自主科研技能与本地确定性验证工具箱

[英文文档](README.md) | **中文文档**

> **只需要一句话——“帮我在某领域，完成一项面向某期刊或会议的研究”——就能用你已有的订阅制智能体驱动端到端、可审计的科学研究工作流：无需高额接口账单、无需填写繁琐配置表、绝不编造引用、也绝不容许靠模拟评分绕过硬门控。**

EasyARIS 将渐进式披露的开放技能规范（`skills/autoresearch/SKILL.md`）与零第三方依赖的 Python 3.10+ 标准库确定性路由、验证与多轨道引擎（`skills/autoresearch/scripts/ar_cli.py`）结合在一起。由**智能体本身驱动科研探索、假设提出与技术攻坚**，内置 **24 个一级学科 × 97 个顶会与顶刊模式指南**用于校准各领域的研究风格与严谨度门槛；若用户提出的领域或期刊会议不在内置目录中，系统还会**自动识别并为其生成定制化模板与引导手册**。

---

## 核心优势

- **一句话零门槛启动（四级粒度自动识别）：** 无论你当前处于大领域、研究方向、具体课题还是具体方案哪一层，只需输入一句自然语言，系统自动推断入口模式、人类参与模式、推进策略以及学科与期刊会议风格手册，同时允许通过参数自由覆盖。
- **内置目录外领域与期刊会议自动定制：** 当用户提示词蕴含的领域不在内置 24 个一级学科中（例如精准农业、天体生物学、计算考古学、食品科学等），或目标会议期刊不在 97 个内置目录中时，系统不再错误回退到默认领域，而是自动识别并在工作区 `<workspace>/.autoresearch/custom_registry/` 下生成专属领域配置与模式引导文档。
- **全面覆盖 18 款主流编程智能体宿主（纯自建市场与直装，无需官方审核）：** 仓库根目录直接内置各宿主自建插件市场与原生插件清单，同时支持提示词安装、`npx skills add`、`gh skill install`、压缩包图形界面导入以及手动/项目内置安装七种方式。
- **零强制第三方 Python 依赖：** 全部 14 个核心模块仅依赖 Python 3.10+ 标准库，可选工具（`pdflatex`、`pdftoppm`、`matplotlib`、`sympy`、`pytest`）在启动时自动探测并优雅降级。

---

## 安装中心（覆盖 18 款宿主 · 支持 7 种安装方式）

为了保持首页简洁清晰，本项目不把所有软件的安装命令堆砌在首页，而是为每一款宿主单独编写了详细的中文安装文档，按宿主能力完整覆盖自建插件市场、原生插件直装、发送安装提示词、命令行工具安装、压缩包导入与手动部署。

- **7 种安装方式总览与 18 款宿主索引矩阵：** [中文安装中心](docs/zh/install/README.md)
- **诚实兼容性与实测状态矩阵：** [兼容性说明](docs/zh/compatibility.md)

### 跨宿主通用快速命令

```bash
# 1. 通用技能命令行安装
npx skills add Ferry1231/EasyARIS --skill autoresearch

# 2. GitHub 命令行技能安装（需 gh v2.90 及以上版本）
gh skill install Ferry1231/EasyARIS autoresearch --scope user

# 3. 本仓库跨平台通用安装脚本（支持 macOS / Linux / Windows）
./install.sh --host claude-code --scope global --install-plugin
./install.sh --export-zip ./autoresearch-skill.zip
```

### 各宿主独立安装文档（覆盖桌面端、编辑器与命令行版本）

- **支持自建插件市场命令行安装（无需官方审核）：** [Claude Code](docs/zh/install/claude-code.md) · [Codex](docs/zh/install/codex.md) · [Cursor / `cursor-agent`](docs/zh/install/cursor.md) · [Factory Droid](docs/zh/install/factory-droid.md) · [GitHub Copilot CLI](docs/zh/install/github-copilot.md) · [Grok Build CLI](docs/zh/install/grok-build.md) · [TRAE / `traecli`](docs/zh/install/trae.md) · [WorkBuddy / `codebuddy`](docs/zh/install/workbuddy.md)
- **支持直接从 GitHub 命令行安装原生插件或扩展：** [Antigravity（`agy`）](docs/zh/install/antigravity.md) · [Devin CLI（`devin`）](docs/zh/install/devin.md) · [Gemini CLI（`gemini`）](docs/zh/install/gemini-cli.md) · [Kimi Code（`kimi`）](docs/zh/install/kimi-code.md) · [OpenCode（`opencode`）](docs/zh/install/opencode.md) · [Pi（`pi`）](docs/zh/install/pi.md) · [Qwen Code（`qwen`）](docs/zh/install/qwen-code.md) · [Hermes Agent（`hermes`）](docs/zh/install/hermes.md) · [Muse（`muse`）](docs/zh/install/muse.md)
- **命令行技能目录与桥接宿主：** [DeepSeek Harness（`dsh`）](docs/zh/install/dsh.md)（桌面端图形界面压缩包导入另见 [WorkBuddy](docs/zh/install/workbuddy.md)）

---

## 60 秒快速上手

### 1. 四级粒度与目录外领域一句话启动

| 粒度层级 | 一句话示例 | 自动推断配置 |
| :--- | :--- | :--- |
| **一级学科**（`domain-driven`） | `帮我在人工智能领域，并完成一项面向 NeurIPS 的研究` | `domain-driven` · `review-on-demand` · `adaptive` · 人工智能 / NeurIPS |
| **研究方向**（`direction-driven`） | `帮我在计算机系统的 LLM 推理系统方向，完成一项面向 OSDI 的研究` | `direction-driven` · `review-on-demand` · `adaptive` · 计算机系统 / OSDI |
| **具体课题**（`topic-driven`） | `帮我在 LLM 推理系统中研究 KV Cache 管理问题，面向 OSDI` | `topic-driven` · `review-on-demand` · `multi-candidate` · 计算机系统 / OSDI |
| **具体方案**（`idea-driven`） | `基于访问模式预测的动态 KV Cache 缓存调度，面向 OSDI` | `idea-driven` · `review-on-demand` · `focused` · 计算机系统 / OSDI |
| **目录外领域自动定制** | `帮我在精准农业领域研究作物病害光谱监测，面向 Computers and Electronics in Agriculture` | `topic-driven` · `review-on-demand` · `multi-candidate` · 自动生成精准农业领域与目标期刊引导手册 |

更多中文示例见 [四级粒度快捷提示词示例](examples/quickstart_prompts_zh.md)。

### 2. 本地确定性命令行快速体验

```bash
# 体验一句话自动推断（含目录外领域识别标记）
python3 skills/autoresearch/scripts/ar_cli.py infer \
  --prompt "帮我在运筹学的最优传输方向，完成一项面向 Mathematical Programming 的研究"

# 一句话初始化工作区（遇到目录外领域或期刊时自动生成定制模板与引导手册）
python3 skills/autoresearch/scripts/ar_cli.py init \
  --workspace ./my_research \
  --prompt "帮我在精准农业领域研究作物病害光谱监测，面向 Computers and Electronics in Agriculture"

# 浏览内置 24 个一级学科与 97 个会议期刊，或显式添加可复用自定义模式
python3 skills/autoresearch/scripts/ar_cli.py catalog list-domains
python3 skills/autoresearch/scripts/ar_cli.py catalog list-venues --domain computer-systems
python3 skills/autoresearch/scripts/ar_cli.py catalog add-domain --from-json examples/custom_mode_example/custom_domain_spec.json
python3 skills/autoresearch/scripts/ar_cli.py catalog add-venue --from-json examples/custom_mode_example/custom_venue_spec.json
```

---

## 三大核心使用模式矩阵

完整说明见 [使用模式与 24 个领域目录指南](docs/zh/modes-and-domains.md)：

| 模式维度 | 可选模式 | 核心机制 |
| :--- | :--- | :--- |
| **1. 用户入口模式**（`entry_mode`） | **`domain-driven`**（一级学科大领域）<br>**`direction-driven`**（具体研究方向与子领域）<br>**`topic-driven`**（具体研究课题与问题）<br>**`idea-driven`**（已有具体核心方法与假设） | 对应“一级学科 -> 研究方向 -> 具体课题 -> 具体方案”四级颗粒度，自动调整侦察发散宽度与起跑位置。 |
| **2. 人类参与模式**（`mode`） | **`guided`**（关键节点暂停人工审批）<br>**`review-on-demand`**（默认，自动推进并输出里程碑检查点）<br>**`autonomous`**（在硬预算内无人值守全自动运行） | 平衡人工把关与省心程度，中断后随时通过 `ar_cli.py state resume` 从磁盘无损续跑。 |
| **3. 方案推进模式**（`progression_mode`） | **`focused`**（聚焦单一方案持续深入）<br>**`multi-candidate`**（同时探索多方向，按早期客观证据淘汰弱项）<br>**`adaptive`**（先多路探索，再集中资源攻克最优方向）<br>**`portfolio`**（同时维护多个独立子研究项目） | 由 `ar_cli.py track` 确定性管理轨道登记、客观早期评分、剪枝淘汰、收敛聚焦与独立子工作区管理；被淘汰轨道诚实留档。 |

---

## 24 个一级学科 × 97 个顶会顶刊风格指南（支持自动定制扩展）

每个内置一级学科均配有独立的研究与推进风格手册（`skills/autoresearch/references/domains/<id>.md`），每个会议与期刊均配有独立的证据标尺、写作节奏与常见拒稿防雷指南（`skills/autoresearch/references/venues/<domain>/<venue>.md`）；遇到未收录领域或期刊时，初始化阶段会自动定制生成对应的配置文件与引导文档：

1. **数学**：Annals of Mathematics · JAMS · Inventiones Mathematicae · Advances in Mathematics
2. **理论与计算物理**：PRL · JHEP · PRD · JCP
3. **人工智能**：NeurIPS · ICML · ICLR · ACL · CVPR
4. **网络与计算机系统**：OSDI · SOSP · SIGCOMM · NSDI
5. **数据挖掘与数据库**：SIGMOD · PVLDB/VLDB · KDD · ICDE
6. **算法与学习理论**：STOC · FOCS · SODA · COLT
7. **运筹学与优化**：Operations Research · Management Science · Mathematical Programming · SIOPT
8. **统计学与因果推断**：Annals of Statistics · JASA · JRSS-B · Biometrika
9. **计算数学与数值分析**：SINUM · SISC · Mathematics of Computation · Numerische Mathematik
10. **信息论与通信理论**：IEEE TIT · ISIT · IEEE JSAC · IEEE TCOM
11. **控制理论**：IEEE TAC · Automatica · SICON · IEEE CDC
12. **程序语言与软件工程**：POPL · PLDI · ICSE · FSE
13. **形式化验证与自动推理**：CAV · LICS · ITP · TACAS
14. **密码学与安全**：CRYPTO · EUROCRYPT · IEEE S&P · ACM CCS
15. **计算经济学与博弈论**：ACM EC · Econometrica · GEB · WINE
16. **计算金融**：Mathematical Finance · Finance & Stochastics · SIFIN · Journal of Finance
17. **计算机图形学**：SIGGRAPH · ACM TOG · Eurographics · IEEE TVCG
18. **计算化学与材料科学**：JCTC · J. Chem. Phys. · npj Computational Materials · JACS
19. **计算生物学与医学**：Nature Methods · Nature Medicine · ISMB/Bioinformatics · RECOMB
20. **计算神经科学**：Nature Neuroscience · PLOS Comp. Biol. · J. Neurosci. · Neural Computation
21. **芯片设计与计算机体系结构**：ISCA · MICRO · ASPLOS · DAC
22. **机器人与工程仿真**：RSS · ICRA · IJRR · IEEE T-RO
23. **计算地球与空间科学**：JAMES · GRL · ApJ · GMD
24. **计算社会科学与人文**：PNAS · Nature Human Behaviour · ICWSM · CSCW

自定义模式扩展实例见 [自定义模式中文示例](examples/custom_mode_example/README_ZH.md)。

---

## 十一态硬门控、出版级视觉工坊与两段式论文流水线

- **硬门控防作弊（`state_manager.py` / `ledger_validator.py` / `archive_sealer.py` / `handoff_builder.py`）：** 理论状态与实验状态彻底解耦；假设变更自动沿依赖图传播过期标记；盲审脱敏剥离作者吹捧与模拟打分；实验归档采用 SHA-256 不可变封印防篡改。
- **出版级制图指南：** [科研配图美学与质检指南](docs/zh/figure-aesthetics-guide.md) — 原生 LaTeX TikZ 概念图与解耦 Matplotlib 实验图结合，执行 10 项出版级视觉清单与至少 2 轮 300 DPI 图片巡检。
- **两段式论文写作：** [分节起草与全篇精修指南](docs/zh/section-by-section-writing.md) — 先审计附录证明，再程序化生成表格，按依赖顺序逐节起草正文，最后定稿标题与摘要并执行确定性论文审计。
- **科学诚信红线：** [科研诚信与披露规范](docs/zh/research-integrity.md) — 诚实输出通过验证的初稿、阴性结果报告或预算耗尽中止包三类一等交付物。

---

## 示例与自动化测试验证

- 中文示例总览：[中文示例目录](examples/README_ZH.md)
- 自动化测试套件与离线回放夹具（`tests/fixtures/`）：
  ```bash
  pytest -v
  python3 -m unittest discover -s tests -v
  ```

## 开源协议

采用 MIT 开源协议，详见 [LICENSE](LICENSE)。
