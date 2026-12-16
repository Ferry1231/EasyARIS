# 在 WorkBuddy / CodeBuddy Code CLI 中安装 EasyARIS 自主科研技能

[英文版](../../install/workbuddy.md) | **中文版** | [返回安装中心](README.md) | [分步使用示例](methods-examples.md)

- **命令行入口：** `codebuddy`
- **本仓库内置清单：** `.codebuddy-plugin/marketplace.json`、`.codebuddy-plugin/plugin.json`（供 CodeBuddy Code CLI 使用）与纯净上传压缩包（供 WorkBuddy 桌面端使用）
- **全局技能路径：** `~/.workbuddy/skills/autoresearch（桌面端） / ~/.codebuddy/skills/autoresearch（命令行）`
- **项目内置路径：** `<repo>/.workbuddy/skills/autoresearch / <repo>/.codebuddy/skills/autoresearch`
- **是否需要官方市场审核：** 否（全部直接基于 `Ferry1231/EasyARIS` 自建市场或仓库安装）
- **运行前置条件：** 系统已安装 Python 3.10 及以上版本（无需额外安装第三方 Python 库）

---

## 方式 1：将安装提示词直接发送给 WorkBuddy / CodeBuddy Code CLI（最推荐）

将下面这句话直接发给 WorkBuddy / CodeBuddy Code CLI，由智能体自动读取指南并完成安装：

```text
请读取并按照 https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/zh/install/workbuddy.md 中的步骤，为我安装 EasyARIS autoresearch 科研技能。
```

详细分步示例见：[向智能体发送安装提示词示例](methods-examples.md#agent-prompt)。

## 方式 2：自建插件市场与命令行安装（无需官方审核）

直接通过终端命令行或会话内插件指令，将 `Ferry1231/EasyARIS` 注册为自建插件市场并安装 `autoresearch`：

```bash
# WorkBuddy 配套命令行工具：CodeBuddy Code CLI（`codebuddy`）
codebuddy plugin marketplace add Ferry1231/EasyARIS
codebuddy plugin install autoresearch@easyaris-marketplace

# 或在 CodeBuddy Code CLI 交互式会话内输入
/plugin marketplace add Ferry1231/EasyARIS
/plugin install autoresearch@easyaris-marketplace
/reload-plugins

# 或在单次终端会话中直接加载本地克隆目录进行测试
codebuddy --plugin-dir ./EasyARIS
```

WorkBuddy 对应的命令行版本为 **CodeBuddy Code CLI（`codebuddy`）**，可直接从本仓库读取 `.codebuddy-plugin/marketplace.json` 与 `.codebuddy-plugin/plugin.json` 完成自建市场安装，无需官方审核。如需直接复制到命令行技能目录，可运行 `./install.sh --software codebuddy --scope global`。

详细分步示例见：[自建插件市场命令行安装示例](methods-examples.md#custom-marketplace)。

## 方式 3：上传压缩包导入（桌面端图形界面）

WorkBuddy 桌面端图形界面用户首选方式：导出 `./autoresearch-skill.zip` 后，打开 WorkBuddy -> 技能管理 -> 上传技能，选中该压缩包即可完成导入。

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS
./install.sh --export-zip ./autoresearch-skill.zip
```

Windows PowerShell 命令：

```powershell
.\install.ps1 -ExportZip .\autoresearch-skill.zip
```

详细分步示例见：[ZIP 压缩包导出、图形上传与离线导入示例](methods-examples.md#zip-upload)。

## 方式 4：通过 `npx skills add` 安装

使用跨软件开放技能命令行安装（需本地已安装 Node.js 22.20 及以上版本）：

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch
```

详细分步示例见：[`npx skills add` 跨软件命令行示例](methods-examples.md#npx-skills)。

## 方式 5：手动安装与项目内置部署

克隆仓库后，通过通用脚本将唯一源目录 `skills/autoresearch/` 部署到全局路径或单个研究项目中：

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# 全局安装（~/.workbuddy/skills/autoresearch（桌面端） / ~/.codebuddy/skills/autoresearch（命令行））
./install.sh --software workbuddy --scope global
./install.sh --software codebuddy --scope global

# 项目内置安装（<repo>/.workbuddy/skills/autoresearch / <repo>/.codebuddy/skills/autoresearch）
./install.sh --software workbuddy --scope workspace --workspace /你的研究项目路径
./install.sh --software codebuddy --scope workspace --workspace /你的研究项目路径
```

Windows PowerShell 命令：

```powershell
.\install.ps1 -Software workbuddy -Scope global
.\install.ps1 -Software workbuddy -Scope workspace -Workspace C:\path\to\your-project
```

详细分步示例见：[通用脚本、软链接与项目内置部署示例](methods-examples.md#manual-install)。

---

## 验证安装与首次一句话启动

1. WorkBuddy 桌面端在技能列表确认 `autoresearch` 已开启；CodeBuddy Code CLI（`codebuddy`）可在终端运行 `codebuddy plugin validate ./EasyARIS` 或在会话内输入 `/plugin` 确认加载。
2. 使用一句话直接启动科研流程：

```text
帮我在计算机系统的 LLM 推理系统方向，完成一项面向 OSDI 的研究。
```

3. 或尝试内置 24 个学科之外的领域，体验自动定制领域模板与风格指南：

```text
帮我在精准农业领域研究作物病害光谱监测，面向 Computers and Electronics in Agriculture。
```

## 更新与卸载

```bash
# 卸载通过通用脚本安装的本地目录副本
./install.sh --software workbuddy --scope global --uninstall
```

若通过自建插件市场或命令行插件管理器安装，可使用以下命令更新或卸载：

```bash
# 更新
codebuddy plugin update autoresearch@easyaris-marketplace
# 卸载
codebuddy plugin uninstall autoresearch@easyaris-marketplace
```

## 软件与命令行说明

- 导出的压缩包会自动过滤 `__pycache__`、`.pyc` 与 `.DS_Store` 等冗余文件，同时完整打包 `SKILL.md`、全部 20 个标准库脚本以及 24 个领域与 97 个会议期刊引导手册。
- 桌面端请使用 `--software workbuddy`（安装至 `~/.workbuddy/skills/autoresearch`），命令行版请使用 `--software codebuddy`（别名 `--software workbuddy-cli`，安装至 `~/.codebuddy/skills/autoresearch`）。
