# 在 MiniMax Code（桌面端与 `mcode` 命令行）上安装 EasyARIS 自主科研技能

[英文版](../../install/minimax-code.md) | **中文版** | [返回中文安装中心](README.md) | [分步使用示例](methods-examples.md)

- **命令行入口：** `mcode`
- **使用的仓库清单：** `.minimax-plugin/plugin.json`（Plugin V1 规范）、`.claude-plugin/marketplace.json`、`assets/readme/logo.png` 与 `skills/autoresearch/SKILL.md`
- **全局技能目录：** `~/.agents/skills/autoresearch`（MiniMax Code 同时自动扫描 `~/.claude/skills/` 与 `~/.codex/skills/`）
- **项目内置目录：** `<repo>/.minimax/skills/autoresearch`（同时兼容加载 `<repo>/.agents/skills/autoresearch` 与 `<repo>/.claude/skills/autoresearch`）
- **本地插件包目录（`mcode` 命令行与桌面端共用）：** `~/.minimax/plugins/autoresearch`（或环境变量 `MINIMAX_DATA_DIR` 下的 `plugins/autoresearch`）
- **是否需要官方商店审核：** 无需审核（直接从 `Ferry1231/EasyARIS` 安装）
- **前置要求：** 系统路径已安装 Python 3.10 及以上版本（无需第三方 Python 依赖包）

---

## 方式 1：发一句话安装提示词给 MiniMax Code（最推荐）

把下面这句话直接粘贴进 MiniMax Code 桌面端或 `mcode` 终端交互界面，让智能体自动完成安装：

```text
请读取并按照 https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/zh/install/minimax-code.md 中的步骤完成安装，并验证 autoresearch 技能是否正常加载。
```

详细分步示例见：[向智能体发送安装提示词示例](methods-examples.md#agent-prompt)。

## 方式 2：原生 MiniMax Plugin V1 插件（桌面端自建市场与 `mcode` 本地插件，免官方审核）

本仓库已按 MiniMax 官方 `plugin-v1.schema.json` 严格配置 `.minimax-plugin/plugin.json`，并配套提供 `.claude-plugin/marketplace.json`：

### 路径 A：MiniMax Code 桌面端添加自建市场

1. 打开 MiniMax Code 桌面端，点击左侧导航栏的**插件**面板。
2. 选择**添加市场**，输入：
   ```text
   Ferry1231/EasyARIS
   ```
3. 找到 **EasyARIS AutoResearch（`autoresearch`）** 并点击**安装**。

*（桌面端自定义市场入口随版本逐步灰度开放；若当前版本尚未出现该按钮，请直接使用下方路径 B。）*

### 路径 B：`mcode` 命令行与桌面端本地插件包（自动发现即生效）

`mcode` 会自动扫描当前配置数据目录下的 `plugins/` 子目录（默认为 `~/.minimax/plugins/`，可通过 `mcode plugin marketplace list` 查看实际路径）。使用 `--install-plugin` 即可一键生成纯净的本地 V1 插件包：

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# 生成纯净本地 V1 插件包（~/.minimax/plugins/autoresearch）
# 同时安装全局独立技能副本（~/.agents/skills/autoresearch）
./install.sh --software minimax-code --scope global --install-plugin

# 在 mcode 命令行查看并启用本地插件
mcode plugin marketplace list
mcode plugin list --available --marketplace local
mcode plugin enable autoresearch@local
```

在 `mcode` 交互界面中输入 `/plugins`，按 `Ctrl+R` 刷新本地插件目录，按空格键即可启停 `autoresearch`。

*（说明：`mcode plugin add` 目前仅面向官方目录 `@official`，不直接接收 GitHub 网址；放入 `~/.minimax/plugins/` 的规范插件包会自动识别为已安装的 `@local` 本地插件。）*

详细分步示例见：[自建插件市场命令行安装示例](methods-examples.md#custom-marketplace)。

## 方式 3：通过 `npx skills add` 安装

使用跨软件开放技能命令行安装到 `.agents/skills/` 或 `~/.agents/skills/`（需本地已安装 Node.js 22.20 及以上版本）：

```bash
# 当前项目生效（.agents/skills/autoresearch）
npx skills add Ferry1231/EasyARIS --skill autoresearch

# 所有项目全局生效（~/.agents/skills/autoresearch）
npx skills add Ferry1231/EasyARIS --skill autoresearch -g
```

详细分步示例见：[`npx skills add` 跨软件命令行示例](methods-examples.md#npx-skills)。

## 方式 4：通过 `gh skill install` 安装

使用 GitHub 官方命令行工具安装（需 `gh` 2.90 及以上版本）：

```bash
gh skill install Ferry1231/EasyARIS autoresearch --scope user
```

详细分步示例见：[`gh skill install` 命令行示例](methods-examples.md#gh-skill)。

## 方式 5：导出压缩包离线导入

导出纯净技能压缩包 `./autoresearch-skill.zip`，解压到 `~/.agents/skills/`（全局）或 `<repo>/.minimax/skills/`（当前项目）：

```bash
./install.sh --export-zip ./autoresearch-skill.zip
mkdir -p ~/.agents/skills
unzip -o ./autoresearch-skill.zip -d ~/.agents/skills/
```

详细分步示例见：[ZIP 压缩包导出、图形上传与离线导入示例](methods-examples.md#zip-upload)。

## 方式 6：手动安装与项目内置部署

克隆仓库并通过跨平台通用安装脚本部署：

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# 全局独立技能（~/.agents/skills/autoresearch）
./install.sh --software minimax-code --scope global

# 全局技能 + 本地 MiniMax V1 插件包（~/.minimax/plugins/autoresearch）
./install.sh --software minimax-code --scope global --install-plugin

# 项目内置安装（<repo>/.minimax/skills/autoresearch）
./install.sh --software minimax-code --scope workspace --workspace /path/to/your-project
```

Windows PowerShell：

```powershell
.\install.ps1 -Software minimax-code -Scope global -InstallPlugin
.\install.ps1 -Software minimax-code -Scope workspace -Workspace C:\path\to\your-project
```

详细分步示例见：[通用脚本、软链接与项目内置部署示例](methods-examples.md#manual-install)。

---

## 安装验证与首次一句话运行

1. 新开一次 `mcode` 会话（或 MiniMax Code 桌面端任务），输入 `/skills`（查看独立技能）或 `/plugins`（查看本地 V1 插件）并按 `Ctrl+R` 刷新，确认 `autoresearch` 已启用。
2. 直接输入 `/autoresearch`（或以插件方式加载后在输入框通过 `@` 选中 EasyARIS AutoResearch），或直接发送一句话自动触发：

```text
帮我在最优传输领域寻找一个有研究价值、计算资源可控的课题，以 ICML 为目标，采用 review-on-demand 模式推进。
```

3. 也可测试内置 24 学科之外的新兴领域自动定制能力：

```text
帮我在精准农业领域，完成一项面向 Computers and Electronics in Agriculture 的研究。
```

## 更新与卸载

```bash
# 自动更新全局技能副本与本地 MiniMax V1 插件包
./install.sh --update --software minimax-code --install-plugin

# 或使用内置自更新命令（同步刷新 ~/.minimax/plugins/autoresearch/skills/autoresearch）
easyaris update --all-installed

# 卸载技能副本与本地 MiniMax V1 插件包
./install.sh --software minimax-code --scope global --install-plugin --uninstall
```

若通过 MiniMax Code 桌面端自建市场安装，直接在**插件**面板刷新并更新即可。

## 补充说明

- `.minimax-plugin/plugin.json` 严格遵循 MiniMax Plugin V1 规范（`schemaVersion: 1`、纯 ASCII 相对路径、`assets/readme/logo.png` 512×512 PNG 图标、`skills: ["skills/autoresearch/SKILL.md"]`、无软链接）。
- MiniMax Code 桌面端与 `mcode` 命令行共用同一数据目录（默认 `~/.minimax`，支持 `MINIMAX_DATA_DIR` 或 `--profile <名称>` 覆盖），放入 `~/.minimax/plugins/autoresearch` 后两端均可直接发现。
- 若不希望 `/skills` 列表中同时出现重复入口，建议在独立技能目录与本地插件包之间二选一启用即可。
- 通用安装脚本同时支持 `--software minimax` 与 `--software mcode` 作为 `--software minimax-code` 的别名。
