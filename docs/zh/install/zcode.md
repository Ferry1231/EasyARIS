# 在 ZCode（桌面端与命令行）上安装 EasyARIS 自主科研技能

[英文版](../../install/zcode.md) | **中文版** | [返回中文安装中心](README.md) | [分步使用示例](methods-examples.md)

- **命令行入口：** `zcode`
- **使用的仓库清单：** `.zcode-plugin/plugin.json`、`.claude-plugin/marketplace.json` 与 `skills/autoresearch/SKILL.md`
- **全局技能目录：** `~/.zcode/skills/autoresearch`（同时兼容加载 `~/.agents/skills/autoresearch`）
- **项目内置目录：** `<repo>/.zcode/skills/autoresearch`（同时兼容加载 `<repo>/.agents/skills/autoresearch`）
- **是否需要官方商店审核：** 无需审核（直接从 `Ferry1231/EasyARIS` 安装）
- **前置要求：** 系统路径已安装 Python 3.10 及以上版本（无需第三方 Python 依赖包）

---

## 方式 1：发一句话安装提示词给 ZCode（最推荐）

把下面这句话直接粘贴进 ZCode 桌面端或 `zcode` 命令行对话框，让智能体自动完成安装：

```text
请读取并按照 https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/zh/install/zcode.md 中的步骤完成安装，并验证 autoresearch 技能是否正常加载。
```

详细分步示例见：[向智能体发送安装提示词示例](methods-examples.md#agent-prompt)。

## 方式 2：自建 GitHub 插件市场（桌面端界面与 `zcode` 命令行，免官方审核）

ZCode 原生支持添加自建 GitHub 插件市场（优先读取 `.claude-plugin/marketplace.json`，并按优先级加载 `.zcode-plugin/plugin.json` 原生清单）：

### ZCode 桌面端图形界面

1. 在 ZCode 桌面端先打开任意一个本地项目目录。
2. 点击左侧边栏的**插件市场**（或进入**设置 -> 插件 -> 浏览插件市场**）。
3. 点击右上角**添加 -> 添加插件市场**，输入：
   ```text
   Ferry1231/EasyARIS
   ```
   *（也可填写 `https://github.com/Ferry1231/EasyARIS.git` 或已克隆的本地仓库路径。）*
4. 勾选确认第三方来源风险提示并点击**添加市场**。
5. 切换到**个人**分段，找到 **EasyARIS 自动科研（`autoresearch`）**，点击**安装**并开启启用开关。

### ZCode 命令行（`zcode`）

```bash
# 添加 EasyARIS 自建市场，并在用户级安装与启用
zcode plugins marketplace add Ferry1231/EasyARIS
zcode plugins install autoresearch@easyaris-marketplace --scope user
zcode plugins enable autoresearch@easyaris-marketplace

# 或从本地克隆目录校验并添加市场安装
git clone https://github.com/Ferry1231/EasyARIS.git
zcode plugins validate ./EasyARIS --json
zcode plugins marketplace add "$(pwd)/EasyARIS"
zcode plugins install autoresearch@easyaris-marketplace --scope user
zcode plugins enable autoresearch@easyaris-marketplace
```

详细分步示例见：[自建插件市场命令行安装示例](methods-examples.md#custom-marketplace)。

## 方式 3：通过 `npx skills add` 安装

使用跨软件开放技能命令行安装（需本地已安装 Node.js 22.20 及以上版本）：

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch
```

详细分步示例见：[`npx skills add` 跨软件命令行示例](methods-examples.md#npx-skills)。

## 方式 4：通过 `gh skill install` 安装

使用 GitHub 官方命令行工具安装（需 `gh` 2.90 及以上版本）：

```bash
gh skill install Ferry1231/EasyARIS autoresearch --scope user
```

详细分步示例见：[`gh skill install` 命令行示例](methods-examples.md#gh-skill)。

## 方式 5：压缩包离线解压或从其他工具导入

导出纯净技能压缩包 `./autoresearch-skill.zip`，离线解压到 `~/.zcode/skills/`：

```bash
./install.sh --export-zip ./autoresearch-skill.zip
mkdir -p ~/.zcode/skills
unzip -o ./autoresearch-skill.zip -d ~/.zcode/skills/
```

如果本机已经在 Claude Code、Codex CLI、OpenCode、Qwen Code、Qoder、TRAE 或 CodeBuddy 中装过 EasyARIS，也可在 ZCode 桌面端**设置 -> 技能 -> `...` -> 导入**中一键软链接或复制导入。

详细分步示例见：[ZIP 压缩包导出、图形上传与离线导入示例](methods-examples.md#zip-upload)。

## 方式 6：手动安装与项目内置部署

克隆仓库并使用跨平台安装脚本将唯一核心目录 `skills/autoresearch/` 复制到全局或指定项目：

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# 全局安装（~/.zcode/skills/autoresearch）
./install.sh --software zcode --scope global

# 项目内置安装（<repo>/.zcode/skills/autoresearch）
./install.sh --software zcode --scope workspace --workspace /path/to/your-project
```

Windows PowerShell：

```powershell
.\install.ps1 -Software zcode -Scope global
.\install.ps1 -Software zcode -Scope workspace -Workspace C:\path\to\your-project
```

详细分步示例见：[通用脚本、软链接与项目内置部署示例](methods-examples.md#manual-install)。

---

## 安装验证与首次一句话运行

1. 在 ZCode 桌面端打开**设置 -> 技能**（点击**刷新**）或**管理插件**，确认 `autoresearch` 已启用。在 `zcode` 命令行中运行：
   ```bash
   zcode plugins list --json
   zcode skills list --json
   ```
2. 在输入框输入 `$autoresearch`（或输入 `/` 从技能组选择），或直接发送一句话自动触发：

```text
帮我在最优传输领域寻找一个有研究价值、计算资源可控的课题，以 ICML 为目标，采用 review-on-demand 模式推进。
```

3. 也可测试内置 24 学科之外的新兴领域自动定制能力：

```text
帮我在精准农业领域，完成一项面向 Computers and Electronics in Agriculture 的研究。
```

## 更新与卸载

若通过自建 GitHub 插件市场安装：

```bash
# 通过 zcode 命令行更新
zcode plugins marketplace update easyaris-marketplace
zcode plugins update autoresearch@easyaris-marketplace

# 通过 zcode 命令行卸载
zcode plugins uninstall autoresearch@easyaris-marketplace
```

在 ZCode 桌面端中，点击插件市场右上角**刷新**，然后在 `autoresearch` 卡片上点击**更新**（在已打开会话中发送 `/reload` 或新开会话生效）。

若通过通用脚本安装独立技能目录：

```bash
# 更新
./install.sh --update --software zcode

# 卸载
./install.sh --software zcode --scope global --uninstall
```

## 补充说明

- 本仓库在 `.zcode-plugin/plugin.json` 中提供了符合 ZCode 官方规范的原生清单（含中英文双语 `displayName_i18n` 与 `description_i18n`），并复用 `.claude-plugin/marketplace.json` 供 ZCode 市场直接加载。
- 在 ZCode 桌面端连接 SSH 或 WSL 远程项目时，本地用户级插件与技能不会自动同步，可在**设置 -> 数据同步**或任务标题更多菜单中选择同步插件/技能到远端。
- 通用安装脚本同时支持 `--software zcode-cli` 与 `--software z-code` 作为 `--software zcode` 的别名。
