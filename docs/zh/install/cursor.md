# 在 Cursor / Grok Build 桌面端中安装 EasyARIS 自主科研技能

[英文版](../../install/cursor.md) | **中文版** | [返回安装中心](README.md) | [分步使用示例](methods-examples.md)

- **命令行入口：** `cursor-agent`（`agent`，在 Grok Build 2.0 中已整合进 `grok`）
- **本仓库内置清单：** `.cursor-plugin/marketplace.json`、`.cursor-plugin/plugin.json` 与 `skills/autoresearch/SKILL.md`
- **全局技能路径：** `~/.cursor/skills/autoresearch`
- **项目内置路径：** `<repo>/.cursor/skills/autoresearch`
- **是否需要官方市场审核：** 否（全部直接基于 `Ferry1231/EasyARIS` 自建市场或仓库安装）
- **运行前置条件：** 系统已安装 Python 3.10 及以上版本（无需额外安装第三方 Python 库）

> **关于 Cursor 更名为 Grok Build 的重要说明：** 2026 年 11 月 30 日，SpaceXSI 将 Cursor 桌面端正式更名为 **Grok Build**，并将旧版 Cursor 命令行（`agent` / `cursor-agent`）与 Grok 命令行统一整合为 Grok Build 2.0。但根据官方最新插件规范，**Grok Build 桌面端、代理窗口与 Grok Bot 仍然强制读取 `.cursor-plugin/plugin.json` 与 `.cursor-plugin/marketplace.json`**，因此 EasyARIS 在仓库根目录同时保留并维护 `.cursor-plugin/` 与 `.grok-plugin/`。如果你正在使用新版终端命令行 `grok`，可直接查阅 [Grok Build CLI 安装指南](grok-build.md)。

---

## 方式 1：将安装提示词直接发送给 Cursor / Grok Build 桌面端（最推荐）

将下面这句话直接发给 Cursor 或 Grok Build 桌面端，由智能体自动读取指南并完成安装：

```text
请读取并按照 https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/zh/install/cursor.md 中的步骤，为我安装 EasyARIS autoresearch 科研技能。
```

详细分步示例见：[向智能体发送安装提示词示例](methods-examples.md#agent-prompt)。

## 方式 2：自建插件市场与命令行安装（无需官方审核）

直接通过编辑器市场导入、旧版 Cursor 命令行或新版 Grok Build 命令行，将 `Ferry1231/EasyARIS` 注册为自建插件市场并安装 `autoresearch`：

```bash
# 方式 A：在 Grok Build 2.0 终端命令行（原 Cursor CLI）中安装（必须加 --trust）
grok plugin marketplace add Ferry1231/EasyARIS
grok plugin install autoresearch@easyaris-marketplace --trust

# 方式 B：在经典 Cursor 命令行（cursor-agent / agent）中注册本仓库为自建市场
cursor-agent plugin marketplace add https://github.com/Ferry1231/EasyARIS

# 随后启动 Cursor 命令行并在插件市场标签页中完成安装
cursor-agent
# 在 cursor-agent 会话中输入 /plugin -> 市场 -> EasyARIS AutoResearch -> autoresearch
```

Grok Build 桌面端与 Cursor 编辑器用户也可在设置页面选择从 GitHub 仓库导入 `https://github.com/Ferry1231/EasyARIS`（由根目录 `.cursor-plugin/marketplace.json` 与 `.cursor-plugin/plugin.json` 驱动）。在非交互式命令行模式 `cursor-agent --print` 下，推荐配合下方方式将技能直接安装到 `~/.cursor/skills/autoresearch` 或 `<repo>/.cursor/skills/autoresearch` 以确保稳定加载。

详细分步示例见：[自建插件市场命令行安装示例](methods-examples.md#custom-marketplace)。

## 方式 3：通过 `npx skills add` 安装

使用跨软件开放技能命令行安装（需本地已安装 Node.js 22.20 及以上版本）：

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a cursor
```

详细分步示例见：[`npx skills add` 跨软件命令行示例](methods-examples.md#npx-skills)。

## 方式 4：通过 `gh skill install` 安装

使用 GitHub 官方命令行直接安装（需 `gh` 2.90 及以上版本）：

```bash
gh skill install Ferry1231/EasyARIS autoresearch --agent cursor --scope user
```

若仅需安装到当前代码仓库，将 `--scope user` 替换为 `--scope repo` 即可。

详细分步示例见：[`gh skill install` 命令行示例](methods-examples.md#gh-skill)。

## 方式 5：上传压缩包导入（图形界面）

在离线环境中可导出 `./autoresearch-skill.zip`，解压至 `~/.cursor/skills/` 或 `<repo>/.cursor/skills/`。

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

详细分步示例见：[ZIP 压缩包导出、图形上传与离线导入示例](methods-examples.md#zip-upload)。

## 方式 6：手动安装与项目内置部署

克隆仓库后，通过通用脚本将唯一源目录 `skills/autoresearch/` 部署到全局路径或单个研究项目中：

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# 全局安装（~/.cursor/skills/autoresearch）
./install.sh --software cursor --scope global

# 项目内置安装（<repo>/.cursor/skills/autoresearch）
./install.sh --software cursor --scope workspace --workspace /你的研究项目路径
```

Windows PowerShell 命令：

```powershell
.\install.ps1 -Software cursor -Scope global
.\install.ps1 -Software cursor -Scope workspace -Workspace C:\path\to\your-project
```

详细分步示例见：[通用脚本、软链接与项目内置部署示例](methods-examples.md#manual-install)。

---

## 验证安装与首次一句话启动

1. 打开 Cursor / Grok Build 桌面端对话窗或在终端运行 `cursor-agent` / `grok inspect`，输入 `/autoresearch`（或询问当前识别到的技能列表），确认 `autoresearch` 已启用。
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
./install.sh --software cursor --scope global --uninstall
```

若通过自建插件市场或命令行插件管理器安装，可使用以下命令更新或卸载：

```bash
# 更新（经典 Cursor CLI）
cursor-agent plugin marketplace add https://github.com/Ferry1231/EasyARIS
# 更新（Grok Build 2.0 CLI）
grok plugin update autoresearch@easyaris-marketplace
# 卸载
# 可在 `/plugin` 面板卸载，运行 `grok plugin uninstall autoresearch@easyaris-marketplace`，或删除 ~/.cursor/skills/autoresearch
```

## 软件与命令行说明

- **为什么同时保留 `.cursor-plugin/` 与 `.grok-plugin/`？** Grok Build 桌面端、代理窗口、Grok Bot 以及经典 Cursor 版本明确依赖 `.cursor-plugin/` 清单，而终端版 Grok Build CLI 主要读取 `.grok-plugin/`；两套清单均指向同一份核心技能目录 `skills/autoresearch/`，互不冲突。
- Cursor / Grok Build 桌面端与命令行均支持读取 `~/.cursor/skills/`、`<repo>/.cursor/skills/` 与 `<repo>/.agents/skills/`。
- 通用安装脚本支持将 `--software cursor-agent` 作为 `--software cursor` 的别名直接调用。
