# 在 Claude Code 中安装 EasyARIS 自主科研技能

[英文版](../../install/claude-code.md) | **中文版** | [返回安装中心](README.md) | [分步使用示例](methods-examples.md)

- **命令行入口：** `claude`
- **本仓库内置清单：** `.claude-plugin/marketplace.json` 与 `.claude-plugin/plugin.json`（同时内置 `critical-reviewer` 与 `independent-verifier` 独立盲审子代理）
- **全局技能路径：** `~/.claude/skills/autoresearch`
- **项目内置路径：** `<repo>/.claude/skills/autoresearch`
- **是否需要官方市场审核：** 否（全部直接基于 `Ferry1231/EasyARIS` 自建市场或仓库安装）
- **运行前置条件：** 系统已安装 Python 3.10 及以上版本（无需额外安装第三方 Python 库）

---

## 方式 1：将安装提示词直接发送给 Claude Code（最推荐）

将下面这句话直接发给 Claude Code，由智能体自动读取指南并完成安装：

```text
请读取并按照 https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/zh/install/claude-code.md 中的步骤，为我安装 EasyARIS autoresearch 科研技能。
```

详细分步示例见：[向智能体发送安装提示词示例](methods-examples.md#agent-prompt)。

## 方式 2：自建插件市场与命令行安装（无需官方审核）

直接通过终端命令行或会话内插件指令，将 `Ferry1231/EasyARIS` 注册为自建插件市场并安装 `autoresearch`：

```bash
# 终端命令行直接安装（非交互式 Claude Code CLI）
claude plugin marketplace add Ferry1231/EasyARIS
claude plugin install autoresearch@easyaris-marketplace

# 或在 Claude Code 交互式会话内输入
/plugin marketplace add Ferry1231/EasyARIS
/plugin install autoresearch@easyaris-marketplace
```

给 `claude plugin install` 追加 `--scope project` 或 `--scope local` 可限定为当前项目生效；也可用 `claude --plugin-dir ./EasyARIS` 在单次终端会话中直接加载本地克隆目录。

详细分步示例见：[自建插件市场命令行安装示例](methods-examples.md#custom-marketplace)。

## 方式 3：本地原生插件安装（技能与独立盲审子代理）

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS
./install.sh --software claude-code --scope global --install-plugin
```

将技能安装至 `~/.claude/skills/autoresearch`，并把包含 `agents/critical-reviewer.md` 与 `agents/independent-verifier.md` 的插件包安装至 `~/.claude/plugins/autoresearch`。

详细分步示例见：[通用脚本、软链接与项目内置部署示例](methods-examples.md#manual-install)。

## 方式 4：通过 `npx skills add` 安装

使用跨软件开放技能命令行安装（需本地已安装 Node.js 22.20 及以上版本）：

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a claude-code
```

详细分步示例见：[`npx skills add` 跨软件命令行示例](methods-examples.md#npx-skills)。

## 方式 5：通过 `gh skill install` 安装

使用 GitHub 官方命令行直接安装（需 `gh` 2.90 及以上版本）：

```bash
gh skill install Ferry1231/EasyARIS autoresearch --agent claude-code --scope user
```

若仅需安装到当前代码仓库，将 `--scope user` 替换为 `--scope repo` 即可。

详细分步示例见：[`gh skill install` 命令行示例](methods-examples.md#gh-skill)。

## 方式 6：上传压缩包导入（图形界面）

如需在离线环境或团队内部图形化分发技能包，可导出纯净压缩包。

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

详细分步示例见：[ZIP 压缩包导出、图形上传与离线导入示例](methods-examples.md#zip-upload)。

## 方式 7：手动安装与项目内置部署

克隆仓库后，通过通用脚本将唯一源目录 `skills/autoresearch/` 部署到全局路径或单个研究项目中：

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# 全局安装（~/.claude/skills/autoresearch）
./install.sh --software claude-code --scope global

# 项目内置安装（<repo>/.claude/skills/autoresearch）
./install.sh --software claude-code --scope workspace --workspace /你的研究项目路径
```

Windows PowerShell 命令：

```powershell
.\install.ps1 -Software claude-code -Scope global
.\install.ps1 -Software claude-code -Scope workspace -Workspace C:\path\to\your-project
```

详细分步示例见：[通用脚本、软链接与项目内置部署示例](methods-examples.md#manual-install)。

---

## 验证安装与首次一句话启动

1. 在终端运行 `claude plugin list`，或启动会话后输入 `/skills`（或 `/plugin`）确认 `autoresearch` 已启用。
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
./install.sh --software claude-code --scope global --uninstall
```

若通过自建插件市场或命令行插件管理器安装，可使用以下命令更新或卸载：

```bash
# 更新
claude plugin update autoresearch@easyaris-marketplace
# 卸载
claude plugin uninstall autoresearch@easyaris-marketplace
```

## 软件与命令行说明

- 盲审隔离可直接调用内置的 `critical-reviewer` 与 `independent-verifier` 独立子代理，也可使用全新非交互式命令行会话（`claude -p "..."`）执行。
- 随时可在本地运行 `claude plugin validate ./EasyARIS` 校验本仓库的 `.claude-plugin/` 插件清单。
