# 在 Grok Build CLI 中安装 EasyARIS 自主科研技能

[英文版](../../install/grok-build.md) | **中文版** | [返回安装中心](README.md) | [分步使用示例](methods-examples.md)

- **命令行入口：** `grok`
- **本仓库内置清单：** `.grok-plugin/marketplace.json`、`.grok-plugin/plugin.json` 与 `.grok-plugin/plugin-index.json`（同时在根目录提供 `.cursor-plugin/` 以兼容 Grok Build 桌面端）
- **全局技能路径：** `~/.grok/skills/autoresearch`
- **项目内置路径：** `<repo>/.grok/skills/autoresearch`
- **是否需要官方市场审核：** 否（全部直接基于 `Ferry1231/EasyARIS` 自建市场或仓库安装）
- **运行前置条件：** 系统已安装 Python 3.10 及以上版本（无需额外安装第三方 Python 库）

> **关于 Cursor 更名为 Grok Build 的说明：** 2026 年 11 月 30 日，SpaceXSI 将 Cursor 桌面端更名为 **Grok Build**，并将原 `agent` 与 `grok` 命令行工具整合为 Grok Build 2.0。终端命令行 `grok` 优先读取 `.grok-plugin/`（同时也兼容 `.cursor-plugin/` 与 `.claude-plugin/`）；如果你使用的是 Grok Build 桌面端、代理窗口或 Grok Bot，请参阅 [Cursor / Grok Build 桌面端安装指南](cursor.md)。

---

## 方式 1：将安装提示词直接发送给 Grok Build CLI（最推荐）

将下面这句话直接发给 Grok Build CLI，由智能体自动读取指南并完成安装：

```text
请读取并按照 https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/zh/install/grok-build.md 中的步骤，为我安装 EasyARIS autoresearch 科研技能。
```

详细分步示例见：[向智能体发送安装提示词示例](methods-examples.md#agent-prompt)。

## 方式 2：自建插件市场与命令行安装（无需官方审核）

直接通过终端命令行或会话内 `/marketplace` 界面，将 `Ferry1231/EasyARIS` 注册为自建插件市场并安装 `autoresearch`。**注意：安装包含技能与工作流的插件时必须加上 `--trust` 参数，否则 Grok Build 命令行仅记录插件元数据而不会启用其中的技能。**

```bash
# 方式 A：通过 Grok Build CLI 自建插件市场安装（必须加 --trust）
grok plugin marketplace add Ferry1231/EasyARIS
grok plugin install autoresearch@easyaris-marketplace --trust

# 方式 B：直接从 GitHub 仓库安装插件
grok plugin install Ferry1231/EasyARIS --trust

# 方式 C：仅对当前研究仓库生效的项目级安装
grok plugin install autoresearch@easyaris-marketplace --scope project --trust
```

本仓库同时内置了可选的 `.grok-plugin/plugin-index.json`，用于在 `/marketplace` 终端交互界面中直接展示技能预览信息，并支持 `grok plugin sync` 一键同步。

详细分步示例见：[自建插件市场命令行安装示例](methods-examples.md#custom-marketplace)。

## 方式 3：通过 `npx skills add` 安装

使用跨软件开放技能命令行安装（需本地已安装 Node.js 22.20 及以上版本）：

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch
```

详细分步示例见：[`npx skills add` 跨软件命令行示例](methods-examples.md#npx-skills)。

## 方式 4：通过 `gh skill install` 安装

使用 GitHub 官方命令行直接安装（需 `gh` 2.90 及以上版本）：

```bash
gh skill install Ferry1231/EasyARIS autoresearch --scope repo
```

若仅需安装到当前代码仓库，将 `--scope user` 替换为 `--scope repo` 即可。

详细分步示例见：[`gh skill install` 命令行示例](methods-examples.md#gh-skill)。

## 方式 5：上传压缩包导入（图形界面）

在离线环境中可导出 `./autoresearch-skill.zip` 并解压到 `~/.grok/skills/`。

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

详细分步示例见：[ZIP 压缩包导出、图形上传与离线导入示例](methods-examples.md#zip-upload)。

## 方式 6：手动安装与项目内置部署

克隆仓库后，通过通用脚本将唯一源目录 `skills/autoresearch/` 部署到全局路径或单个研究项目中：

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# 全局安装（~/.grok/skills/autoresearch）
./install.sh --software grok-build --scope global

# 项目内置安装（<repo>/.grok/skills/autoresearch）
./install.sh --software grok-build --scope workspace --workspace /你的研究项目路径
```

Windows PowerShell 命令：

```powershell
.\install.ps1 -Software grok-build -Scope global
.\install.ps1 -Software grok-build -Scope workspace -Workspace C:\path\to\your-project
```

详细分步示例见：[通用脚本、软链接与项目内置部署示例](methods-examples.md#manual-install)。

---

## 验证安装与首次一句话启动

1. 运行 `grok plugin list` 与 `grok inspect`，确认 `autoresearch` 已出现在信任插件与已加载技能列表中（如果状态显示未信任，重新执行带 `--trust` 的安装命令即可）。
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
./install.sh --software grok-build --scope global --uninstall
```

若通过自建插件市场或命令行插件管理器安装，可使用以下命令更新或卸载：

```bash
# 更新
grok plugin update autoresearch@easyaris-marketplace
# 或刷新自建市场缓存
grok plugin marketplace update easyaris-marketplace
# 卸载
grok plugin uninstall autoresearch@easyaris-marketplace
```

## 软件与命令行说明

- 仓库根目录已配备独立的 `.grok-plugin/marketplace.json`、`.grok-plugin/plugin.json` 与 `.grok-plugin/plugin-index.json` 清单，无需官方商店审核即可直接通过命令行自建市场安装与终端预览。
- `grok` 命令行同时也兼容本仓库根目录的 `.cursor-plugin/` 与 `.claude-plugin/` 清单。
