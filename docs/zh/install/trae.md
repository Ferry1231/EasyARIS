# 在 TRAE / TRAE CLI 中安装 EasyARIS 自主科研技能

[英文版](../../install/trae.md) | **中文版** | [返回安装中心](README.md) | [分步使用示例](methods-examples.md)

- **命令行入口：** `traecli` (`trae-cli`)
- **本仓库内置清单：** `.agents/plugins/marketplace.json`、`.codex-plugin/plugin.json`（供 TRAE CLI 2.0 使用）与 `skills/autoresearch/SKILL.md`
- **全局技能路径：** `~/.trae/skills/autoresearch`
- **项目内置路径：** `<repo>/.trae/skills/autoresearch`
- **是否需要官方市场审核：** 否（全部直接基于 `Ferry1231/EasyARIS` 自建市场或仓库安装）
- **运行前置条件：** 系统已安装 Python 3.10 及以上版本（无需额外安装第三方 Python 库）

---

## 方式 1：将安装提示词直接发送给 TRAE / TRAE CLI（最推荐）

将下面这句话直接发给 TRAE / TRAE CLI，由智能体自动读取指南并完成安装：

```text
请读取并按照 https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/zh/install/trae.md 中的步骤，为我安装 EasyARIS autoresearch 科研技能。
```

详细分步示例见：[向智能体发送安装提示词示例](methods-examples.md#agent-prompt)。

## 方式 2：自建插件市场与命令行安装（无需官方审核）

直接通过终端命令行或会话内插件指令，将 `Ferry1231/EasyARIS` 注册为自建插件市场并安装 `autoresearch`：

```bash
# TRAE CLI / TraeCode CLI 2.0 自建插件市场安装
traecli plugin marketplace add Ferry1231/EasyARIS
traecli plugin install autoresearch@easyaris-marketplace

# 说明：部分 TraeCode CLI 发行版的可执行文件名为 `trae-cli`
# trae-cli plugin list
```

TRAE 命令行版（`traecli` / TraeCode CLI 2.0）兼容 Codex 插件市场规范（`.agents/plugins/marketplace.json` 与 `.codex-plugin/plugin.json`），可直接添加本仓库为自建市场安装而无需官方审核；TRAE IDE 与 SOLO 桌面用户可使用下方 `npx skills add` 或 `./install.sh --software trae`。

详细分步示例见：[自建插件市场命令行安装示例](methods-examples.md#custom-marketplace)。

## 方式 3：通过 `npx skills add` 安装

使用跨软件开放技能命令行安装（需本地已安装 Node.js 22.20 及以上版本）：

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a trae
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

可导出 `./autoresearch-skill.zip`，在 TRAE 技能管理中导入或解压至 `~/.trae/skills/` 与 `<repo>/.trae/skills/`。

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

详细分步示例见：[ZIP 压缩包导出、图形上传与离线导入示例](methods-examples.md#zip-upload)。

## 方式 6：手动安装与项目内置部署

克隆仓库后，通过通用脚本将唯一源目录 `skills/autoresearch/` 部署到全局路径或单个研究项目中：

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# 全局安装（~/.trae/skills/autoresearch）
./install.sh --software trae --scope global

# 项目内置安装（<repo>/.trae/skills/autoresearch）
./install.sh --software trae --scope workspace --workspace /你的研究项目路径
```

Windows PowerShell 命令：

```powershell
.\install.ps1 -Software trae -Scope global
.\install.ps1 -Software trae -Scope workspace -Workspace C:\path\to\your-project
```

详细分步示例见：[通用脚本、软链接与项目内置部署示例](methods-examples.md#manual-install)。

---

## 验证安装与首次一句话启动

1. TRAE CLI 用户运行 `traecli plugin list`（或 `trae-cli plugin list`）并在会话内查看 `/plugins`；TRAE IDE 用户在技能面板确认 `autoresearch` 已被识别。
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
./install.sh --software trae --scope global --uninstall
```

若通过自建插件市场或命令行插件管理器安装，可使用以下命令更新或卸载：

```bash
# 更新
traecli plugin marketplace upgrade easyaris-marketplace
# 卸载
traecli plugin uninstall autoresearch@easyaris-marketplace
```

## 软件与命令行说明

- TRAE 编辑器与 TRAE CLI 均支持读取 `~/.trae/skills/autoresearch`、`<repo>/.trae/skills/autoresearch` 与 `<repo>/.agents/skills/autoresearch`。
- 通用安装脚本支持将 `--software trae-cli` 与 `--software traecli` 作为 `--software trae` 的别名。
