# 在 Claude Code 中安装 EasyARIS 自主科研技能

[英文版](../../install/claude-code.md) | **中文版** | [返回安装中心](README.md)

- **本仓库内置清单：** `.claude-plugin/marketplace.json` 与 `.claude-plugin/plugin.json`（同时内置 `critical-reviewer` 与 `independent-verifier` 独立盲审子代理）
- **全局技能路径：** `~/.claude/skills/autoresearch`
- **项目内置路径：** `<repo>/.claude/skills/autoresearch`
- **是否需要官方市场审核：** 否（全部基于 `Ferry1231/EasyARIS` 自建市场或直装）
- **运行前置条件：** 系统已安装 Python 3.10 及以上版本（零第三方 Python 依赖）

---

## 方式 1：自建插件市场安装（推荐，无需官方审核）

直接将 `Ferry1231/EasyARIS` 添加为自建 GitHub 插件市场并安装 `autoresearch`：

```bash
/plugin marketplace add Ferry1231/EasyARIS
/plugin install autoresearch@easyaris-marketplace
```

## 方式 2：本地原生插件安装（技能与独立盲审子代理）

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS
./install.sh --host claude-code --scope global --install-plugin
```

将技能安装至 `~/.claude/skills/autoresearch`，并把包含 `agents/critical-reviewer.md` 与 `agents/independent-verifier.md` 的完整插件包安装至 `~/.claude/plugins/autoresearch`。

## 方式 3：将安装提示词直接发送给 Claude Code

将下面这句话直接发给 Claude Code，由智能体自动抓取指南并完成安装：

```text
请获取并严格按照 https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/zh/install/claude-code.md 中的步骤，为我安装 EasyARIS autoresearch 科研技能。
```

## 方式 4：通过 `npx skills add` 安装

使用跨宿主开放技能命令行安装（需本地已安装 Node.js 18 及以上版本）：

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a claude-code
```

## 方式 5：通过 `gh skill install` 安装

使用 GitHub 官方命令行直接安装（需 `gh` 2.90 及以上版本）：

```bash
gh skill install Ferry1231/EasyARIS autoresearch --agent claude-code --scope user
```

若仅需安装到当前代码仓库，将 `--scope user` 替换为 `--scope repo` 即可。

## 方式 6：压缩包导入（图形界面上传）

如需在离线环境或团队内部图形化分发技能包，可导出纯净压缩包。

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

## 方式 7：手动安装与项目内置部署

克隆仓库后，通过通用脚本将唯一源目录 `skills/autoresearch/` 部署到全局路径或单个研究项目中：

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# 全局安装（~/.claude/skills/autoresearch）
./install.sh --host claude-code --scope global

# 项目内置安装（<repo>/.claude/skills/autoresearch）
./install.sh --host claude-code --scope workspace --workspace /你的研究项目路径
```

Windows PowerShell 命令：

```powershell
.\install.ps1 -HostName claude-code -Scope global
.\install.ps1 -HostName claude-code -Scope workspace -Workspace C:\path\to\your-project
```

---

## 验证安装与首次一句话启动

1. 重新启动 Claude Code 会话，输入 `/skills`（或询问已加载的技能列表），确认 `autoresearch` 已就绪。
2. 使用一句话直接启动科研流程：

```text
帮我在计算机系统的 LLM 推理系统方向，完成一项面向 OSDI 的研究。
```

3. 或尝试内置 24 个学科之外的领域，体验自动定制模板与引导手册：

```text
帮我在精准农业领域研究作物病害光谱监测，面向 Computers and Electronics in Agriculture。
```

## 更新与卸载

```bash
# 卸载通过通用脚本安装的本地目录副本
./install.sh --host claude-code --scope global --uninstall
```

若通过自建插件市场安装，可使用以下命令更新或卸载：

```bash
# 更新
/plugin update autoresearch@easyaris-marketplace
# 卸载
/plugin uninstall autoresearch@easyaris-marketplace
```

## 宿主专属说明

- 盲审隔离可直接调用内置的 `critical-reviewer` 与 `independent-verifier` 独立子代理，也可使用全新无头会话（`claude -p "..."`）执行。
- 由于仓库根目录自带 `.claude-plugin/marketplace.json`，无需等待官方商店审核即可直接作为自建插件市场使用。
