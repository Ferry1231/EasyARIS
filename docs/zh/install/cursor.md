# 在 Cursor 中安装 EasyARIS 自主科研技能

[英文版](../../install/cursor.md) | **中文版** | [返回安装中心](README.md)

- **命令行入口：** `cursor-agent` (`agent`)
- **本仓库内置清单：** `.cursor-plugin/marketplace.json`、`.cursor-plugin/plugin.json` 与 `skills/autoresearch/SKILL.md`
- **全局技能路径：** `~/.cursor/skills/autoresearch`
- **项目内置路径：** `<repo>/.cursor/skills/autoresearch`
- **是否需要官方市场审核：** 否（全部直接基于 `Ferry1231/EasyARIS` 自建市场或仓库安装）
- **运行前置条件：** 系统已安装 Python 3.10 及以上版本（无需额外安装第三方 Python 库）

---

## 方式 1：自建插件市场与命令行安装（推荐，无需官方审核）

直接通过终端命令行或会话内插件指令，将 `Ferry1231/EasyARIS` 注册为自建插件市场并安装 `autoresearch`：

```bash
# 通过 Cursor 命令行（cursor-agent）注册本仓库为自建市场
cursor-agent plugin marketplace add https://github.com/Ferry1231/EasyARIS

# 随后启动 Cursor 命令行并在插件市场标签页中完成安装
cursor-agent
# 在 cursor-agent 会话中输入 /plugin -> 市场 -> EasyARIS AutoResearch -> autoresearch
```

Cursor 编辑器用户也可在设置页面选择从 GitHub 仓库导入 `https://github.com/Ferry1231/EasyARIS`（由根目录 `.cursor-plugin/marketplace.json` 驱动）。在非交互式命令行模式 `cursor-agent --print` 下，推荐配合下方方式将技能直接安装到 `~/.cursor/skills/autoresearch` 或 `<repo>/.cursor/skills/autoresearch` 以确保稳定加载。

## 方式 2：将安装提示词直接发送给 Cursor

将下面这句话直接发给 Cursor，由智能体自动读取指南并完成安装：

```text
请读取并按照 https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/zh/install/cursor.md 中的步骤，为我安装 EasyARIS autoresearch 科研技能。
```

## 方式 3：通过 `npx skills add` 安装

使用跨软件开放技能命令行安装（需本地已安装 Node.js 18 及以上版本）：

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a cursor
```

## 方式 4：通过 `gh skill install` 安装

使用 GitHub 官方命令行直接安装（需 `gh` 2.90 及以上版本）：

```bash
gh skill install Ferry1231/EasyARIS autoresearch --agent cursor --scope user
```

若仅需安装到当前代码仓库，将 `--scope user` 替换为 `--scope repo` 即可。

## 方式 5：上传压缩包导入（图形界面）

在离线环境中可导出 `./autoresearch-skill.zip`，解压至 `~/.cursor/skills/` 或 `<repo>/.cursor/skills/`。

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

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

---

## 验证安装与首次一句话启动

1. 打开 Cursor 编辑器对话窗或在终端运行 `cursor-agent`，输入 `/autoresearch`（或询问当前识别到的技能列表），确认 `autoresearch` 已启用。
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
# 更新
cursor-agent plugin marketplace add https://github.com/Ferry1231/EasyARIS
# 卸载
# 可在 cursor-agent 的 `/plugin` 面板卸载，或删除 ~/.cursor/skills/autoresearch
```

## 软件与命令行说明

- Cursor 编辑器与 Cursor 命令行（`cursor-agent` / `agent`）均支持读取 `~/.cursor/skills/`、`<repo>/.cursor/skills/` 与 `<repo>/.agents/skills/`。
- 通用安装脚本支持将 `--software cursor-agent` 作为 `--software cursor` 的别名直接调用。
