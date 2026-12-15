# `autoresearch-skill` — 订阅优先、跨宿主的自主科研 Skill 与本地确定性验证工具箱

[English (README.md)](README.md) | **中文文档**

> **用你已经付费的 AI 订阅完成端到端、可审计的科学研究工作流——无需天价 API 账单，杜绝编造引用与数字，绝不靠模拟审稿分数（“Strong Accept / Oral”）绕过硬性验证门控。**

`autoresearch-skill` 将遵循 Open Agent Skills 标准的渐进式披露核心技能（`skills/autoresearch/SKILL.md`）与**零第三方依赖的 Python 3.10+ 标准库确定性验证引擎**（`skills/autoresearch/scripts/ar_cli.py`）结合在一起。你可以只输入一个宽泛的研究领域，系统即可在严格的状态机与科学诚信门控下，推进选题侦察、文献核查、数学证明、确定性代码实验、盲审批判、出版级 TikZ/Matplotlib 制图与分节论文写作，最终输出经 SHA-256 封印的可验证成果包——或者一份同样诚实透明的**阴性结果 / 预算停止报告**。

---

## 核心特色

- **订阅优先，拒绝高额 API 费用：** 原生适配 ChatGPT/Codex、Claude Code、Google Antigravity、TRAE、DeepSeek Harness (`dsh`) 与 WorkBuddy（涵盖 App、IDE 与 CLI 形态），直接使用现有订阅额度。
- **零强制依赖的本地确定性工具链：** `skills/autoresearch/scripts/` 下全部 10 个核心模块仅依赖 **Python 3.10+ 标准库**（`pyproject.toml` 零必需运行时依赖），在任意沙箱或终端开箱即用；`pdflatex`、`pdftoppm`、`matplotlib`、`sympy`、`pytest` 等可选工具由 `ar_cli.py probe` 自动探测并优雅降级。
- **单一事实来源（Single Source of Truth）：** 所有研究逻辑与脚本仅维护在 `skills/autoresearch/` 一处，`plugins/` 下各宿主目录仅包含薄包装层，零逻辑重复。

---

## 60 秒快速上手

### 1. 一键安装到你的 AI 宿主（macOS / Linux / Windows）

```bash
# macOS / Linux（无参数运行 `./install.sh` 可打开交互式菜单）
./install.sh --host codex --scope global                         # ~/.agents/skills/autoresearch
./install.sh --host claude-code --scope global --install-plugin  # Skill + 独立盲审/验证子代理插件
./install.sh --host antigravity --scope global                   # ~/.gemini/config/skills/autoresearch
./install.sh --host trae --scope global                          # ~/.trae/skills/autoresearch
./install.sh --host dsh --scope global                           # ~/.agents/skills/autoresearch + dsh 配置指引
./install.sh --host workbuddy --scope global                     # ~/.workbuddy/skills/autoresearch
./install.sh --export-zip ./autoresearch-skill.zip               # 导出纯净 .zip 用于 UI“上传 Skill”
```

Windows PowerShell：
```powershell
.\install.ps1 -HostName codex -Scope global
.\install.ps1 -HostName claude-code -Scope global -InstallPlugin
.\install.ps1 -ExportZip .\autoresearch-skill.zip
```

各宿主详细安装与调用指南（覆盖 GUI App / IDE / CLI）：
- [Codex](docs/install/codex.md) · [Claude Code](docs/install/claude-code.md) · [Antigravity](docs/install/antigravity.md) · [TRAE](docs/install/trae.md) · [DeepSeek Harness (`dsh`)](docs/install/dsh.md) · [WorkBuddy](docs/install/workbuddy.md)
- 诚实兼容性与实测状态矩阵：[docs/compatibility.md](docs/compatibility.md)

### 2. 三输入极简启动契约

在任意宿主中触发 skill（例如 Codex 中 `$autoresearch`，Antigravity 中 `/autoresearch` 或配合 `/goal` 过夜运行）：

```text
研究领域：紧区间上多项式正性下界与 SOS 证书的精确饱和间隙分析
领域配置：ml-theory-ot
人类参与模式：review-on-demand（可选 guided / autonomous）
```

### 3. 直接使用本地确定性 CLI

```bash
# 探测本地系统、CPU/GPU、TeX/TikZ 与可选 Python 包
python3 skills/autoresearch/scripts/ar_cli.py probe

# 初始化标准化可审计研究工作区
python3 skills/autoresearch/scripts/ar_cli.py init \
  --workspace ./my_research --project-id my-study --profile ml-theory-ot --mode review-on-demand

# 校验主张账本、自动传递假设变更导致的 stale 标记、核查引用与运行封印
python3 skills/autoresearch/scripts/ar_cli.py validate --workspace ./my_research --propagate-stale

# 可选安装全局 CLI 命令（依旧零第三方依赖）
pip install -e .
autoresearch-kit --help
```

---

## 十一态研究闭环与三种人类监督模式

```text
INIT ─► SCOUT ─► SELECT ─► SPECIFY ─► RED_TEAM ─► EXECUTE ─► VERIFY ─► DECIDE
                    ▲         ▲          │           ▲          │        │
                    └─────────┴──────────┘           └──────────┘        ├──► WRITE_MODULAR ─► POLISH_WHOLE ─► PACKAGE ─► STOP
                                 （假设收窄 / 选题转向）                     ├──► PACKAGE（诚实阴性结果报告）
                                                                         └──► STOP（预算耗尽 / 阻塞优雅终止）
```

| 人类参与模式 | 运作方式 |
| :--- | :--- |
| `guided` | 在选题定案（`SELECT`）、重大方向转向以及最终打包（`PACKAGE`）前自动暂停等待人工审批。 |
| `review-on-demand`（默认） | 自主推进各阶段，在关键里程碑自动生成简明 `checkpoints/CP_*.md` 检查点，随时可审阅或介入纠偏。 |
| `autonomous` | 在授权的轮次、时长与运行次数预算内端到端运行，仅在预算耗尽、权限不足或不可替代外部阻塞时优雅收尾。 |

---

## 四大内置学科配置（Domain Profiles）

| 学科配置 | 说明文件 | 核心防呆与验证门控 |
| :--- | :--- | :--- |
| **数学与极值组合** | [math-combinatorics.md](skills/autoresearch/references/profiles/math-combinatorics.md) | 旗代数（Flag Algebras）、对称约化校核、零求解器 `python3 -S` 精确有理数（`Fraction`）证书重放、严格同定义文献对比。 |
| **机器学习理论与最优传输** | [ml-theory-ot.md](skills/autoresearch/references/profiles/ml-theory-ot.md) | 上下界同函数类一致核查、平凡/静态解析基线测试、SOS/SDP 强对偶 Slater 条件、结构存储与定精度耗时分离。 |
| **理论物理与高能物理** | [theo-hep-physics.md](skills/autoresearch/references/profiles/theo-hep-physics.md) | 符号 EFT/散射振幅/RG 流、量纲分析、规范/洛伦兹/离散对称性、Ward 恒等式、弱耦合/经典/大 $N$ 极限核查。 |
| **计算机与 AI 系统** | [cs-ai-systems.md](skills/autoresearch/references/profiles/cs-ai-systems.md) | 零泄漏 train/val/test 划分、算力与 token 匹配的强基线、多种子置信区间与统计检验、消融与错误分析。 |

---

## 出版级视觉工坊 & 分节到全篇的两段式论文流水线

- **Figure Studio（[docs/figure-aesthetics-guide.md](docs/figure-aesthetics-guide.md)）：**
  - 概念图 / Teaser / 算法架构图严格路由至**原生 LaTeX TikZ**（`tikz_teaser_starter.tex`，与正文同字体，拒绝用 Matplotlib 画文字堆砌圆角框）。
  - 数值实验图严格路由至**解耦的出版级 Matplotlib**（`matplotlib_pub_style.py`，色盲友好 Okabe–Ito 配色，`pdf.fonttype=42`，仅读取已封印的 `runs/*/plot_data/`）。
  - 强制执行 **10 项 Oral 级视觉检查清单**，并通过 `ar_cli.py fig-render` 完成至少 **2 轮 300 DPI PNG 闭环巡检**。
- **分节优化后再全篇精修（[docs/section-by-section-writing.md](docs/section-by-section-writing.md)）：**
  - 先锁定 `macros.tex` 与允许入文主张（Unit 0） -> 先写完并逐行审计附录证明（Unit 1） -> 由封印数据程序化生成表格（`\caption` 严格置于 `\begin{tabular}` 之上，零代码变量名泄漏）与图表（Unit 2） -> 按依赖顺序逐节打磨正文，**标题与摘要最后定稿**（Unit 3） -> 全篇微排版与 `ar_cli.py paper-audit` 检查，禁止缩字体/缩边距/负 `\vspace` 黑魔法（Unit 4）。

---

## 六条不可违背的科学诚信红线

完整政策见 [docs/research-integrity.md](docs/research-integrity.md)：
1. 严禁编造文献引用、求解器运行结果、证明步骤或实验数字。
2. 严禁使用模拟审稿打分（如 `"Strong Accept / Oral"`）绕过硬性验证门控（G0–G7）。
3. 严禁覆盖已封印实验归档（`runs/<run-id>/` 配备不可变 SHA-256 清单与篡改检测）。
4. 严禁隐瞒阴性结果或失败门控；假设变更自动沿依赖图传递 `stale` 标记，诚实降级或转向。
5. 未经用户明确授权，绝不自动向会议/期刊/arXiv 投稿或外泄私有数据。
6. 未在当前环境实际运行的第三方宿主，在 [docs/compatibility.md](docs/compatibility.md) 中如实标注为待本地实测，绝不虚标兼容。

---

## 示例回放与测试验证

- [`examples/replay_negative_gate/`](examples/replay_negative_gate/)：离线回放——验证即使存在 `"Strong Accept / Oral"` 模拟评分，未证明定理与未关闭 `blocker` 仍会被 `state_manager.py` 硬性拦截，直至诚实降级为 `negative_result`。
- [`examples/replay_stale_claim/`](examples/replay_stale_claim/)：离线回放——验证核心假设 `ASM-001` 从 v1 收窄至 v2 后，`ledger_validator.py --propagate-stale` 自动将全部下游引理、定理与实验标记为 `stale: true`。
- [`examples/smoke_math_project/`](examples/smoke_math_project/)：端到端真实冒烟项目——以零依赖 `python3 -S` 精确有理数（`fractions.Fraction`）完整证明并验证 $f(x)=x^2$ 在 $[-1,1]$ 上偶数阶 $-1/(r-1)$、奇数阶 $-1/r$ 的 Bernstein 精确饱和间隙与 2 阶 SOS 零间隙证书，全程通过封印、盲审包构建、`paper-audit` 与 SHA-256 `release/` 打包。

运行完整测试套件（同时支持 `pytest` 与零依赖 `unittest`）：
```bash
pytest -v
# 或零依赖标准库模式：
python3 -m unittest discover -s tests -v
```

## 开源协议

MIT License — 详见 [LICENSE](LICENSE)。
