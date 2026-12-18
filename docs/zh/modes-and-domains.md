# 使用模式、四级研究起点与 24 个学科风格目录

[英文版](../modes-and-domains.md) | **中文版**

EasyARIS 将**研究起点**（`entry_mode`）、**人类参与程度**（`mode`）、**方案推进策略**（`progression_mode`）以及**学科与期刊会议风格**（`domain_id` 与 `venue_id`）划分为相互独立的配置维度，但在实际使用时**只需要输入一句话**即可全部自动推断并启动。

> **核心设计理念：** 真正驱动文献调研、假设提出、证明推导与实验验证的是**智能体本身**。内置的 24 个一级学科指南、97 个会议期刊指南以及自动生成的定制领域指南，**仅用于校准**各学科的研究规范、审稿严谨度、基线要求与论文写作格式，**绝不限制文献检索范围**。即便你指定了目标投稿会议或期刊（例如 `ICML`、`OSDI`、`PRL`），文献检索始终保持**全网跨载体无限制**（`literature_search_scope: "all_venues_and_preprints"`），覆盖互联网上所有相关会议、同行评审期刊、研讨会、专著及预印本平台（如 `arXiv`、`OpenReview`、`bioRxiv`、`medRxiv`、`chemRxiv`、`SSRN`、`IACR ePrint`、`HAL` 等），除非你明确要求只检索单一会议。

---

## 一、一句话直接启动

绝不要求用户填写繁琐的配置表单。无论你的研究起点有多宽泛或具体，只需一句自然语言即可启动（可使用简洁的 `easyaris` / `./easyaris` 或直接调用 `python3 skills/autoresearch/scripts/ar_cli.py`）：

```bash
# 仅预览自动推断结果（不写入磁盘文件）
easyaris infer "帮我在计算机系统的 LLM 推理系统方向，完成一项面向 OSDI 的研究"

# 一句话直接初始化工作区（自动定制未内置领域、绑定模板并配置工作区虚拟环境）
easyaris start "帮我研究大模型推理的 KV Cache 压缩，面向 ICML，用 ./icml2026.zip 模板" -w ./my_research
```

### 一句话指定会议模板与分层自动补齐环境

- **会议 LaTeX 模板自动绑定（`easyaris template`）：** 可在提示词中直接给出本地压缩包、目录、`.tex` 文件路径、会议模板名（如 `IEEEtran`、`acmart`、`NeurIPS`、`ICML`）或模板链接。本地模板与本机已装 TeX 类自动接入 `manuscript/`；本机缺失官方样式包时自动生成同单双栏与页数结构的起步模板；涉及联网拉取外部模板链接时，必须先向你确认一次（`--allow-network`）再下载。
- **工作区隔离环境自动补齐（`easyaris env` / `ar_cli.py setup-env`）：** 检测到缺失的 Python 科学计算包（`numpy`、`scipy`、`matplotlib`、`pytest`、按学科所需的 `sympy`/`cvxpy`/`z3-solver`，以及缺失 `pdftoppm` 时用于 300 DPI 图像质检的 `pypdfium2`）默认**自动安装在工作区隔离的 `<workspace>/.venv`** 内，绝不污染系统全局 Python。凡涉及系统包管理器（`sudo`、`apt`、`brew`、`winget`、TeX Live 或 Tectonic）的安装命令绝不静默执行，均会先列出明确方案征求一次同意；若拒绝或离线则平滑降级。

---

## 二、维度一：四级研究起点（一级学科 -> 研究方向 -> 具体课题 -> 具体方案）

| 一级学科 | 研究方向 | 具体课题 | 具体方案与核心思路 |
| :--- | :--- | :--- | :--- |
| 人工智能 | 多模态大模型 | 视觉幻觉 | 基于跨模态一致性的幻觉抑制方法 |
| 人工智能 | 智能体 | 持续学习 | 基于历史交互反馈的自适应经验选择 |
| 数学 | 组合数学 | 极值超图理论 | 利用稀疏平方和证书改进特定超图的密度上界 |
| 理论物理 | 量子信息 | 量子纠缠度量 | 构造特定量子态纠缠度的可计算上下界 |
| 计算机系统 | 大模型推理系统 | 键值缓存管理 | 基于访问模式预测的动态缓存调度 |
| 运筹学 | 最优传输 | 多边际鞅最优传输 | 基于链式稀疏平方和的数据驱动可认证界 |

### 各研究起点对流程的自适应调节

| 起点模式 | 研究起点 | 前期调研与选题阶段的策略 | 默认推进策略 |
| :--- | :--- | :--- | :--- |
| **`domain-driven`** | 起点 1：宽泛的一级学科 | 结合学科与目标期刊风格，探索高潜力研究方向与课题，先做轻量基线与算力可行性筛查再收敛。 | `adaptive` |
| **`direction-driven`** | 起点 2：明确的研究方向或子领域 | 跳过大类学科发散，直接在该方向内梳理 3 至 6 个切入点明确的开放问题与初步方案，并核查最接近的已有文献。 | `adaptive` |
| **`topic-driven`** | 起点 3：明确的具体研究课题 | 直接围绕该课题提出 2 至 4 个相互竞争的技术或证明方案，依据早期客观证据快速优胜劣汰。 | `multi-candidate` |
| **`idea-driven`** | 起点 4：已有具体方法或证明思路 | 不再做无关发散，直接针对你的方案开展新颖性核查与简单基线对比，快速进入方案细化与独立盲审预检。 | `focused` |

---

## 三、维度二：人类参与模式（`mode`）

| 参与模式 | 交互与检查点机制 | 适用场景 |
| :--- | :--- | :--- |
| **`guided`** | 输出 `checkpoints/CP_*.md` 并在选题定案后、重大转向或淘汰分支前、最终打包前**主动暂停等待人工确认**。 | 高难度理论推导，或研究者希望深度把控每一步方向的课题。 |
| **`review-on-demand`**（默认） | 自主推进流程，同时在选题、方案定型、验证与打包节点自动输出简洁的阶段性摘要，用户随时可介入调整。 | 日常科研默认推荐：省心且全程透明可控。 |
| **`autonomous`** | 在预设预算上限（`max_rounds`、`max_wall_seconds`、`max_execution_runs`）内无人值守自动运行，仅遇预算耗尽、权限不足或外部阻塞时停止。 | 夜间长时间自主探索，全程由本地校验规则兜底。 |

---

## 四、维度三：方案推进模式（`progression_mode`）

由 `ar_cli.py track` 依据 `tracks/tracks.json` 进行状态管理：

| 推进策略 | 工作方式 | 命令行流程 |
| :--- | :--- | :--- |
| **`focused`** | 锁定单一研究分支（`TRK-001`）持续深入直至完稿。 | `track add`（限制仅允许 1 条活跃分支） |
| **`multi-candidate`** | 同时探索多个候选方案，严格依据早期客观证伪与基线实验结果淘汰较弱方向。 | `track add` -> `track score` -> `track prune` |
| **`adaptive`** | 前期在有限预算内多路探索并客观评估、淘汰弱项，随后调用 `track focus` 将全部剩余资源集中于最优方向。 | `track add` -> `track score` -> `track prune` -> `track focus` |
| **`portfolio`** | 在 `tracks/<track-id>/` 下并行维护多个完全独立的研究子项目，各自拥有独立的状态记录、结论清单、实验运行记录与发布包。 | `track add` -> `track init-subproject` |

---

## 五、未内置领域与期刊会议自动识别及定制机制

当提示词涉及内置 24 个一级学科之外的领域（例如精准农业、天体生物学、计算考古学、食品科学、航空航天推进、计算法学等），或指定的会议期刊不在 97 个内置列表中（例如 `Computers and Electronics in Agriculture`、`AAAI`、`CoRL`）时：

1. **准确识别而不误判：** `ar_cli.py infer` 不会静默回退到人工智能学科，而是明确标记 `domain_in_catalog: false` 与/或 `venue_in_catalog: false`，提取出目标领域与期刊名称，并根据语义匹配最合适的研究范式模板（形式化分析型、工程系统仿真型、自然实证计算型或人文社科计算型）。
2. **初始化自动生成专属配置与风格指南：** 运行 `ar_cli.py init --prompt "..."` 时，系统自动在 `<workspace>/.autoresearch/custom_registry/` 下生成完整的自定义领域与期刊配置文件以及 `.md` 风格指南（不改动全局技能安装目录），并自动写入 `research.yaml` 与 `state.json["mode_guides"]`。
3. **初始化阶段智能体完善细化：** 在进入正式调研阶段之前，智能体会先阅读这份自动生成的初始指南，结合该学科真实研究范式补充代表性基线、核心评测指标、严谨度标准与真实投稿要求（严禁编造文献引用），并向用户简明汇报定制结果。

### 手动注册可跨项目复用的自定义模式

如需将自定义领域或期刊注册为全局或团队共享模式，可直接运行：

```bash
python3 skills/autoresearch/scripts/ar_cli.py catalog add-domain --from-json examples/custom_mode_example/custom_domain_spec.json
python3 skills/autoresearch/scripts/ar_cli.py catalog add-venue --from-json examples/custom_mode_example/custom_venue_spec.json
```

完整演示见 [自定义模式中文示例](../../examples/custom_mode_example/README_ZH.md)。

---

## 六、内置 24 个一级学科与 97 个顶会顶刊总览

| 序号 | 领域标识 | 一级学科 | 内置会议与期刊选项 |
| :-: | :--- | :--- | :--- |
| 1 | `mathematics` | 数学 | `annals-of-mathematics`, `jams`, `inventiones`, `advances-in-mathematics` |
| 2 | `physics` | 理论与计算物理 | `prl`, `jhep`, `prd`, `jcp-physics` |
| 3 | `artificial-intelligence` | 人工智能 | `neurips`, `icml`, `iclr`, `acl`, `cvpr` |
| 4 | `computer-systems` | 网络与计算机系统 | `osdi`, `sosp`, `sigcomm`, `nsdi` |
| 5 | `data-mining-databases` | 数据挖掘与数据库 | `sigmod`, `vldb`, `kdd`, `icde` |
| 6 | `algorithms-learning-theory` | 算法与学习理论 | `stoc`, `focs`, `soda`, `colt` |
| 7 | `operations-research` | 运筹学与优化 | `operations-research`, `management-science`, `mathematical-programming`, `siam-jopt` |
| 8 | `statistics-causal-inference` | 统计学与因果推断 | `annals-of-statistics`, `jasa`, `jrssb`, `biometrika` |
| 9 | `numerical-analysis` | 计算数学与数值分析 | `siam-jnum`, `siam-sisc`, `math-comp`, `numerische-mathematik` |
| 10 | `information-theory-communications` | 信息论与通信理论 | `ieee-tit`, `isit`, `ieee-jsac`, `ieee-tcom` |
| 11 | `control-theory` | 控制理论 | `ieee-tac`, `automatica`, `siam-jco`, `cdc` |
| 12 | `pl-software-engineering` | 程序语言与软件工程 | `popl`, `pldi`, `icse`, `fse` |
| 13 | `formal-methods` | 形式化验证与自动推理 | `cav`, `lics`, `itp`, `tacas` |
| 14 | `cryptography-security` | 密码学与安全 | `crypto`, `eurocrypt`, `ieee-sp`, `ccs` |
| 15 | `computational-economics` | 计算经济学与博弈论 | `acm-ec`, `econometrica`, `games-econ-behavior`, `wine` |
| 16 | `computational-finance` | 计算金融 | `mathematical-finance`, `finance-and-stochastics`, `siam-jfm`, `journal-of-finance` |
| 17 | `computer-graphics` | 计算机图形学 | `siggraph`, `tog`, `eurographics`, `ieee-tvcg` |
| 18 | `chemistry-materials` | 计算化学与材料科学 | `jctc`, `jcp-chem`, `npj-computational-materials`, `jacs` |
| 19 | `computational-biology-medicine` | 计算生物学与医学 | `nature-methods`, `nature-medicine`, `ismb-bioinformatics`, `recomb` |
| 20 | `computational-neuroscience` | 计算神经科学 | `nature-neuroscience`, `plos-comp-bio`, `journal-of-neuroscience`, `neural-computation` |
| 21 | `eda-architecture` | 芯片设计与计算机体系结构 | `isca`, `micro`, `asplos`, `dac` |
| 22 | `robotics-engineering` | 机器人与工程仿真 | `rss`, `icra`, `ijrr`, `ieee-tro` |
| 23 | `earth-space-sciences` | 计算地球与空间科学 | `james`, `grl`, `apj`, `gmd` |
| 24 | `computational-social-science` | 计算社会科学与人文 | `pnas`, `nature-human-behaviour`, `icwsm`, `cscw` |
