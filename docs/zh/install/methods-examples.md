# 各安装方式分步使用示例（提示词、命令行、压缩包上传与手动部署）

[英文版](../../install/methods-examples.md) | **中文版** | [返回安装中心](README.md)

本手册为 EasyARIS（`Ferry1231/EasyARIS`）支持的 **7 种安装方式** 分别提供完整的端到端分步操作示例（包括前置检查、执行命令、界面点击路径、验证方法与更新卸载）。

> **重要提示：** 每款软件只需**任选一种**安装方式，切勿同时叠加原生插件与 `npx skills add`，以免出现重复的 `autoresearch` 技能条目。无论采用哪种方式，核心技能源目录均为 `skills/autoresearch/`，且仅依赖系统已安装的 **Python 3.10 及以上版本**（核心校验脚本全部仅用 Python 标准库）。

## 快速导航

| 序号 | 安装方式 | 适用人群与场景 | 跳转示例 |
| :-: | :--- | :--- | :--- |
| **1** | **向智能体发送安装提示词（最推荐）** | 零门槛、无需记忆路径与命令，直接让智能体读取指南并代为完成安装 | [示例 1](#agent-prompt) |
| **2** | **自建 GitHub 插件市场命令行** | Claude Code、Codex、Cursor / Grok Build、Factory Droid、Copilot CLI、Qoder / Qoder CN、TRAE CLI、CodeBuddy CLI | [示例 2](#custom-marketplace) |
| **3** | **从 GitHub 安装原生插件或扩展** | Antigravity、DeepSeek Harness（`dsh`）、Devin CLI、Gemini CLI、Kimi Code、OpenCode、Pi、Qwen Code、Hermes Agent、Muse、中国科大词元工坊（USTC TokenWorks） | [示例 3](#direct-cli) |
| **4** | **`npx skills add` 跨软件命令行** | 已安装 Node.js 22.20 及以上，希望用一条命令安装到多款软件 | [示例 4](#npx-skills) |
| **5** | **`gh skill install`（GitHub 命令行）** | 已登录 `gh` 2.90 及以上版本的开发者（支持 `--scope user\|repo`） | [示例 5](#gh-skill) |
| **6** | **ZIP 压缩包图形界面上传与离线导入** | WorkBuddy 桌面端、Qoder / Qoder CN 编辑器上传插件、桌面/网页上传界面、离线内网机器 | [示例 6](#zip-upload) |
| **7** | **通用脚本、软链接与项目内置部署** | 交互式菜单、软链接自动跟随更新、团队共享研究仓库、自定义路径 | [示例 7](#manual-install) |

---

<a id="agent-prompt"></a>
## 一、向智能体发送安装提示词（最推荐）

**为什么最推荐这种方式？** 你不需要记住任何目录位置、插件市场命令或各软件的参数差异。把一句话发给当前正在用的 AI 编程软件，智能体会自动读取对应软件的官方适配指南、征求权限确认、完成安装并验证是否生效。

### 分步示例

1. **打开你常用的 AI 编程软件**（例如 Claude Code、Codex、Antigravity、Cursor / Grok Build、Gemini CLI、Qoder / Qoder CN、WorkBuddy 或 TRAE）。
2. **新建一个空白对话，直接粘贴下面这段通用安装提示词：**

```text
请读取 https://github.com/Ferry1231/EasyARIS 的中文 README 和当前软件对应的安装指南，
为我安装 EasyARIS 的 autoresearch 自主科研技能，并验证技能已正确加载。
涉及系统权限或写入全局目录前请先征求我的同意。
```

*（如果想直接指定某一款软件的安装指南——例如 Claude Code，也可以直接贴对应文档的原始链接：）*

```text
请读取并按照 https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/zh/install/claude-code.md 中的步骤，为我安装 EasyARIS autoresearch 科研技能。
```

3. **接下来智能体会自动执行以下动作：**
   - 读取仓库中的 `README_ZH.md` 以及 `docs/zh/install/<对应软件>.md`。
   - 根据当前软件形态，执行原生自建市场命令或将 `skills/autoresearch/` 部署到对应技能目录。
   - 在执行终端命令或写入 `~/.claude/`、`~/.qoder-cn/` 等全局目录前向你发起权限确认。
   - 检查本机 Python 3.10 及以上版本，并确认 `autoresearch` 已进入技能列表。
4. **验证并一句话开启研究：**
   - 若所用软件在启动时缓存技能列表，请新开一个对话或重载插件，然后直接发送：

```text
帮我在计算机系统的 LLM 推理系统方向，完成一项面向 OSDI 的研究。
```

> **内网或受限网络提示：** 若智能体无法直接访问 GitHub，可先手动把仓库克隆到本地 `./EasyARIS`，再对智能体说：“请读取本地 `./EasyARIS/docs/zh/install/<你的软件>.md`，并将这个目录中的 `autoresearch` 技能安装到当前软件中。”

---

<a id="custom-marketplace"></a>
## 二、自建 GitHub 插件市场命令行（无需官方审核）

EasyARIS 仓库根目录已内置 **7 套自建插件市场清单**（`.claude-plugin/`、`.agents/plugins/`、`.cursor-plugin/`、`.github/plugin/`、`.grok-plugin/`、`.codebuddy-plugin/`、`.qoder-plugin/`）。所有自建市场的目录名均为 `easyaris-marketplace`，插件名均为 `autoresearch`。

### 示例 2A：Claude Code（`claude`）

```bash
# 1. 确认本机已安装 Python 3.10+ 与 claude 命令行
python3 --version
claude --version

# 2. 注册 EasyARIS 为自建 GitHub 插件市场
claude plugin marketplace add Ferry1231/EasyARIS

# 3. 安装 autoresearch 插件（默认用户全局；加 --scope project 可限定当前仓库）
claude plugin install autoresearch@easyaris-marketplace

# 4. 验证插件与独立盲审子代理已加载
claude plugin list
```

预期结果：
- `claude plugin list` 中出现已启用的 `autoresearch@easyaris-marketplace`。
- 启动 `claude` 交互会话后，输入 `/skills` 可看到 `autoresearch`，输入 `/agents` 可看到内置的 `critical-reviewer` 与 `independent-verifier` 盲审子代理。

### 示例 2B：Grok Build CLI（`grok`，必须带 `--trust`）

```bash
# 1. 注册自建插件市场
grok plugin marketplace add Ferry1231/EasyARIS

# 2. 安装时必须追加 --trust（否则只记录元数据而不启用技能与工作流）
grok plugin install autoresearch@easyaris-marketplace --trust

# 3. 核查信任状态与实际已加载技能
grok plugin list
grok inspect
```

### 示例 2C：Qoder 国际版（`qoder`）与 Qoder CN 国内版（`qodercn`）

```bash
# Qoder 国际版（qoder.com）
qoder plugins marketplace add https://github.com/Ferry1231/EasyARIS.git
qoder plugins install autoresearch@easyaris-marketplace
qoder plugins list

# Qoder CN 国内版（qoder.cn，原通义灵码升级）
qodercn plugins marketplace add https://github.com/Ferry1231/EasyARIS.git
qodercn plugins install autoresearch@easyaris-marketplace
qodercn plugins list
```

### 示例 2D：ZCode（`zcode`）与 MiniMax Code（`mcode`）

```bash
# ZCode 命令行（自动读取 .claude-plugin/marketplace.json 与 .zcode-plugin/plugin.json）
zcode plugins marketplace add Ferry1231/EasyARIS
zcode plugins install autoresearch@easyaris-marketplace --scope user
zcode plugins enable autoresearch@easyaris-marketplace
zcode plugins list --json

# MiniMax Code 命令行（自动生成纯净 V1 插件包至 ~/.minimax/plugins/autoresearch）
git clone https://github.com/Ferry1231/EasyARIS.git && cd EasyARIS
./install.sh --software minimax-code --scope global --install-plugin
mcode plugin list --available --marketplace local
mcode plugin enable autoresearch@local
```

在 **ZCode 桌面端** 中，点击**插件市场 -> 添加 -> 添加插件市场**并输入 `Ferry1231/EasyARIS`；在 **MiniMax Code 桌面端** 中，打开**插件 -> 添加市场**并输入 `Ferry1231/EasyARIS`（或直接复用 `~/.minimax/plugins/autoresearch` 本地 V1 插件包）。

### 更新与卸载（自建市场方式）

```bash
# 更新到 EasyARIS 最新提交
claude plugin update autoresearch@easyaris-marketplace
# ZCode 命令行更新：
zcode plugins marketplace update easyaris-marketplace && zcode plugins update autoresearch@easyaris-marketplace
# Grok Build CLI 更新：
grok plugin update autoresearch@easyaris-marketplace
# Qoder / Qoder CN 更新：
qoder plugins update autoresearch@easyaris-marketplace

# 卸载插件
claude plugin uninstall autoresearch@easyaris-marketplace
```

---

<a id="direct-cli"></a>
## 三、从 GitHub 安装原生插件或扩展命令行

**Antigravity（`agy`）**、**Gemini CLI（`gemini`）**、**Qwen Code（`qwen`）**、**Devin CLI（`devin`）**、**Kimi Code（`kimi`）**、**Pi（`pi`）** 与 **Hermes Agent（`hermes`）** 支持直接通过仓库地址安装，无需先注册市场。

### 示例 3A：Gemini CLI（`gemini`）

```bash
# 1. 直接从 GitHub 安装（自动读取根目录 gemini-extension.json、GEMINI.md 与 skills/）
gemini extensions install https://github.com/Ferry1231/EasyARIS

# 若尚未发布 GitHub 发行标签，可显式指定主分支：
gemini extensions install https://github.com/Ferry1231/EasyARIS --ref=main

# 2. 检查扩展是否已启用
gemini extensions list

# 3. 进入你的研究工作目录并启动 Gemini CLI
cd /你的研究项目路径
gemini
```

### 示例 3B：Qwen Code（`qwen`）

```bash
# 1. 直接从 GitHub 安装（自动读取根目录 qwen-extension.json）
qwen extensions install https://github.com/Ferry1231/EasyARIS

# 2. 检查扩展列表
qwen extensions list

# 3. 启动 Qwen Code 并查看技能
qwen
# 在会话内输入 `/skills`，确认显示 EasyARIS AutoResearch（/autoresearch:autoresearch）
```

### 示例 3C：本地克隆与实时软链接调试

如果希望本地直接 `git pull` 同步更新或自定义修改：

```bash
git clone https://github.com/Ferry1231/EasyARIS.git

# Gemini CLI 本地软链接：
gemini extensions link ./EasyARIS

# Qwen Code 本地软链接：
(cd EasyARIS && qwen extensions link .)

# Antigravity 直接安装：
agy plugin install https://github.com/Ferry1231/EasyARIS
```

### 示例 3D：中国科大词元工坊（USTC TokenWorks）与 DeepSeek Harness（`dsh`）

仓库根目录的 `package.json`、`cordis.patch.yml` 与 `plugins/dsh/index.js` 已提供零依赖、免编译的原生 Cordis 组合包插件：

```bash
# 中国科大词元工坊桌面端（图形界面）：
# 1. 在左侧栏打开「插件 -> 添加插件」
# 2. 在顶部「包名、GitHub 仓库地址或本地目录路径」栏粘贴：
#    https://github.com/Ferry1231/EasyARIS
#    （下方安装源保持默认 npm 官方源或大陆镜像，切勿填进「自定义地址」栏）
# 3. 点击安装并按提示重启词元工坊

# DeepSeek Harness (dsh) 命令行：
dsh plugin add github:Ferry1231/EasyARIS

# 或通过通用脚本部署至词元工坊独立技能目录：
./install.sh --software tokenworks --scope global
```

---

<a id="npx-skills"></a>
## 四、跨软件命令行：`npx skills add`

通过开放技能命令行工具（`vercel-labs/skills`），用统一命令快速把 `autoresearch` 安装到当前项目或指定软件中。

### 前置检查

```bash
# 检查 Node.js 版本（需要 Node.js 22.20 及以上）
node -v
# 预期输出示例：v22.20.0 或更高版本

# 检查 Python 版本（需要 Python 3.10 及以上）
python3 --version
```

### 分步示例

1. **安装到当前研究项目**（适合让单个论文或实验仓库自包含）：

```bash
# 先进入你的研究项目目录
cd /你的研究项目路径

# 将 EasyARIS autoresearch 安装到当前项目
npx skills add Ferry1231/EasyARIS --skill autoresearch
```

2. **全局安装并指定具体软件**（在所有项目中生效，追加 `-g`）：

```bash
# 示例：全局安装到 Claude Code
npx skills add Ferry1231/EasyARIS --skill autoresearch -a claude-code -g

# 示例：全局安装到 Cursor / Gemini CLI / Qwen Code
npx skills add Ferry1231/EasyARIS --skill autoresearch -a cursor -g
npx skills add Ferry1231/EasyARIS --skill autoresearch -a gemini-cli -g
npx skills add Ferry1231/EasyARIS --skill autoresearch -a qwen-code -g
```

3. **验证是否生效：**
   - 核对终端输出的目标路径中已存在 `SKILL.md` 与 `scripts/ar_cli.py`（例如 `.agents/skills/autoresearch/SKILL.md` 或 `~/.claude/skills/autoresearch/SKILL.md`）。
   - 在软件中发送：“请列出当前可用的技能，并确认 `autoresearch` 已加载。”

> **说明：** `npx skills add` 安装的是跨软件通用的技能说明、20 个纯标准库脚本、24 个学科指南与 97 个顶会顶刊指南，不会自动附加某款软件独有的原生插件扩展（如 Claude Code 的独立盲审子代理文件）。如需原生扩展，优先使用方式 1 或方式 2。

---

<a id="gh-skill"></a>
## 五、GitHub 官方命令行：`gh skill install`

如果你日常已使用 GitHub CLI（`gh`），可直接通过官方技能命令拉取并安装。

### 前置检查

```bash
# 需要 gh 2.90 及以上版本，且已完成 GitHub 登录认证
gh --version
gh auth status
```

### 分步示例

```bash
# 1. 为当前用户全局安装（示例：Claude Code）
gh skill install Ferry1231/EasyARIS autoresearch --agent claude-code --scope user

# 或仅安装到当前 Git 代码仓库（适合课题组协作仓库）
cd /你的研究项目路径
gh skill install Ferry1231/EasyARIS autoresearch --scope repo

# 其他常用 --agent 目标：
gh skill install Ferry1231/EasyARIS autoresearch --agent cursor --scope user
gh skill install Ferry1231/EasyARIS autoresearch --agent gemini-cli --scope user
gh skill install Ferry1231/EasyARIS autoresearch --agent github-copilot --scope user
```

### 安装后验证

```bash
# 验证安装目录中的本地校验工具是否可正常调用
#（请将路径替换为 gh 终端提示的实际安装路径）
python3 ~/.claude/skills/autoresearch/scripts/ar_cli.py --help
```

---

<a id="zip-upload"></a>
## 六、ZIP 压缩包图形界面上传与离线导入

适用于带有图形化**上传技能 / 上传插件**入口的桌面端或编辑器（如 **WorkBuddy 桌面端**、**Qoder / Qoder CN 编辑器**、**Codex 桌面/网页上传界面**），以及内网离线电脑迁移部署。

### 第 1 步：导出纯净技能压缩包

EasyARIS 内置的导出工具会自动剔除 `__pycache__/`、`*.pyc` 与 `.DS_Store`，只打包 `autoresearch/SKILL.md`、20 个标准库脚本、24 个学科与 97 个会议期刊指南：

**macOS / Linux：**

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS
./install.sh --export-zip ./autoresearch-skill.zip

# 可选：上传前检查压缩包内部目录结构
unzip -l ./autoresearch-skill.zip | head -n 20
```

**Windows PowerShell：**

```powershell
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS
.\install.ps1 -ExportZip .\autoresearch-skill.zip
```

生成的压缩包顶层目录结构如下：

```text
autoresearch/
├── SKILL.md
├── registry/
│   ├── domains.json
│   └── venues.json
├── references/
│   ├── domains/ （24 份一级学科风格指南）
│   └── venues/  （97 份会议期刊指南）
├── scripts/     （20 个 Python 纯标准库校验模块）
└── assets/      （模板与科研配色方案）
```

### 第 2 步：在软件界面上传或离线解压

#### 示例 6A：WorkBuddy 桌面端图形界面上传

1. 打开 **WorkBuddy 桌面端**。
2. 进入左侧菜单 **技能管理**（或 **设置 -> 技能**）。
3. 点击 **上传技能** / **导入压缩包**（`Upload Skill`）。
4. 选中刚才生成的 `./autoresearch-skill.zip` 并确认导入。
5. 在技能列表中确认 **`autoresearch`** 开关处于**已启用**状态。
6. 新建对话，输入测试句：“确认 `autoresearch` 技能已启用，并帮我推断以下任务的研究配置：在 LLM 推理系统中研究 KV Cache 调度，目标 OSDI。”

#### 示例 6B：Qoder / Qoder CN 编辑器图形界面导入

1. 打开 **Qoder（国际版）** 或 **Qoder CN（国内版）** 编辑器。
2. 打开 **扩展（`Extensions`）** -> **插件（`Plugins`）** -> **添加插件（`Add Plugins`）** -> **上传插件（`Upload Plugin`）**。
3. 若编辑器插件入口要求完整插件结构（同时含 `.qoder-plugin/plugin.json` 与 `skills/`），可将克隆目录（去除 `.git/`）整体打包上传；若使用技能导入入口，直接上传 `./autoresearch-skill.zip` 即可。
4. 重载窗口或在集成终端内运行 `/plugins reload` 使其生效。

#### 示例 6C：离线 / 内网机器手动解压导入

1. 将 `./autoresearch-skill.zip` 拷贝到离线工作站（U 盘或内网文件共享）。
2. 解压至所用软件的全局或项目技能目录，确保 `SKILL.md` 位于 `<技能根目录>/autoresearch/SKILL.md`：

```bash
# 示例：导入到 Claude Code 全局技能目录（~/.claude/skills/）
mkdir -p ~/.claude/skills
unzip -o ./autoresearch-skill.zip -d ~/.claude/skills/

# 示例：导入到 Qoder CN 全局技能目录（~/.qoder-cn/skills/）
mkdir -p ~/.qoder-cn/skills
unzip -o ./autoresearch-skill.zip -d ~/.qoder-cn/skills/

# 示例：导入到通用项目内置技能目录（.agents/skills/）
mkdir -p /你的研究项目路径/.agents/skills
unzip -o ./autoresearch-skill.zip -d /你的研究项目路径/.agents/skills/
```

3. 在离线环境下直接验证脚本运行正常：

```bash
python3 ~/.claude/skills/autoresearch/scripts/ar_cli.py infer \
  --prompt "帮我在最优传输方向研究稀疏平方和上界，目标 ICML" --brief
```

### 第 3 步：压缩包方式如何升级

在联网机器上拉取最新 `EasyARIS` 仓库后，重新运行 `./install.sh --export-zip ./autoresearch-skill.zip`，再于图形界面重新上传或执行 `unzip -o` 覆盖旧目录即可。

---

<a id="manual-install"></a>
## 七、通用脚本、软链接与项目内置手动部署

仓库自带纯标准库实现的跨平台安装脚本（[`install.sh`](../../../install.sh)、[`install.ps1`](../../../install.ps1) 与 [`installers/install_skill.py`](../../../installers/install_skill.py)），完整覆盖 23 款软件，支持试运行预览、软链接同步与一键卸载。

### 示例 7A：交互式编号菜单（新手友好）

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# 启动交互式菜单，按提示输入数字即可完成软件选择、作用域与模式配置
./install.sh
```

Windows PowerShell：

```powershell
.\install.ps1
```

### 示例 7B：先试运行预览（`--dry-run`），确认无误后再全局安装

```bash
# 1. 试运行：只打印目标路径，不写入任何文件
./install.sh --software claude-code --scope global --dry-run

# 2. 执行实际全局安装
./install.sh --software claude-code --scope global

# 可选（Claude Code）：同步部署内置盲审子代理插件包
./install.sh --software claude-code --scope global --install-plugin

# 一次命令同时安装到多款软件
./install.sh --software "cursor,gemini-cli,qoder-cn" --scope global
```

### 示例 7C：软链接模式（`git pull` 即刻生效）

适合希望随时同步仓库最新更新的用户，无需每次重新复制文件：

```bash
./install.sh --software antigravity --scope global --mode symlink

# 日后只需拉取仓库更新即可立即生效：
cd /你的路径/EasyARIS && git pull
```

### 示例 7D：项目内置部署（适合团队或实验室共享仓库）

将技能随论文或实验代码库一同提交，组内成员拉取代码后无需单独配置即可开箱使用：

```bash
# 安装到通用跨软件目录：<你的研究仓库>/.agents/skills/autoresearch
./install.sh --software agents --scope workspace --workspace /你的研究项目路径

# 或安装到指定软件的项目技能目录（例如 .cursor/skills/autoresearch）
./install.sh --software cursor --scope workspace --workspace /你的研究项目路径
```

### 示例 7E：干净卸载

```bash
# 卸载全局目录副本
./install.sh --software claude-code --scope global --uninstall

# 卸载项目内置目录副本
./install.sh --software cursor --scope workspace --workspace /你的研究项目路径 --uninstall
```

---

## 通用安装后验证清单（全部 7 种方式适用）

完成任意一种方式的安装后，建议顺手做两步快速自检：

1. **本地命令行烟测（不消耗大模型额度）：**

```bash
# 将路径替换为你的实际安装目录（或在 EasyARIS 仓库内直接运行 ./easyaris）
python3 <已安装的技能路径>/scripts/ar_cli.py infer \
  --prompt "帮我在最优传输方向找一个计算可控的课题，目标 ICML。" --brief
```

正常情况下会输出结构化 JSON，自动识别出 `domain: operations-research`、`venue: icml`、`entry_mode: direction-driven` 与 `mode: review-on-demand`。

2. **在 AI 编程软件中输入一句话启动科研：**

```text
帮我在计算机系统的 LLM 推理系统方向研究 KV Cache 调度，目标 OSDI，采用 review-on-demand 模式。
```

安装完成后如需查阅本地简洁命令行 `easyaris`、阶段进度审查面板与虚拟环境自动配置，请参阅 [命令行使用与阶段审查指南](../cli-guide.md)。
