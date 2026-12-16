# 在 Qoder（国际版）上安装 EasyARIS 自主科研技能

[英文版](../../install/qoder.md) | **中文版** | [返回中文安装中心](README.md) | [分步使用示例](methods-examples.md)

> **如果你使用的是中国大陆版 Qoder CN（`qoder.cn`，原通义灵码升级）？** 请查看专属指南：[Qoder CN 中文安装指南](qoder-cn.md)（命令行 `qodercn`、目录 `~/.qoder-cn/skills/`）。

- **命令行入口：** `qoder`（`qodercli`）
- **使用的仓库清单：** `.qoder-plugin/marketplace.json`、`.qoder-plugin/plugin.json` 与 `skills/autoresearch/SKILL.md`
- **全局技能目录：** `~/.qoder/skills/autoresearch`
- **项目内置目录：** `<repo>/.qoder/skills/autoresearch`（同时兼容加载 `<repo>/.agents/skills/autoresearch`）
- **是否需要官方商店审核：** 无需审核（直接从 `Ferry1231/EasyARIS` 安装）
- **前置要求：** 系统路径已安装 Python 3.10 及以上版本（无需第三方 Python 依赖包）

---

## 方式 1：发一句话安装提示词给 Qoder（最推荐）

把下面这句话直接粘贴进 Qoder IDE 或 Qoder CLI 对话框，让智能体自动完成安装：

```text
请读取并按照 https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/zh/install/qoder.md 中的步骤完成安装，并验证 autoresearch 技能是否正常加载。
```

详细分步示例见：[向智能体发送安装提示词示例](methods-examples.md#agent-prompt)。

## 方式 2：自建 GitHub 插件市场与原生命令行插件（免官方审核）

使用 Qoder 命令行（`qoder` / `qodercli`）直接从本仓库添加自建市场或本地目录安装：

```bash
# 方式 A：通过自建 GitHub 插件市场安装
qoder plugins marketplace add https://github.com/Ferry1231/EasyARIS.git
qoder plugins install autoresearch@easyaris-marketplace

# 方式 B：从本地克隆目录安装，或单次会话加载测试
git clone https://github.com/Ferry1231/EasyARIS.git
qoder plugins install ./EasyARIS
# 临时加载测试（不写入已安装列表）：
qoder --plugin-dir ./EasyARIS
```

在交互式 Qoder CLI 会话中执行 `/plugins reload`（或重启会话）即可立即生效。Qoder IDE / 桌面端共享同一套 `.qoder-plugin/plugin.json` 规范，也可在界面 **Extensions -> Plugins -> Add Plugins -> Upload Plugin** 中导入本地插件目录或压缩包。

详细分步示例见：[自建插件市场命令行安装示例](methods-examples.md#custom-marketplace)。

## 方式 3：通过 `npx skills add` 安装

使用通用开放技能命令行快速安装（需 Node.js 22.20 及以上版本）：

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch
```

详细分步示例见：[`npx skills add` 跨软件命令行示例](methods-examples.md#npx-skills)。

## 方式 4：通过 `gh skill install` 安装

使用 GitHub 官方命令行工具安装（需 `gh` 2.90 及以上版本）：

```bash
gh skill install Ferry1231/EasyARIS autoresearch --scope repo
```

详细分步示例见：[`gh skill install` 命令行示例](methods-examples.md#gh-skill)。

## 方式 5：导出压缩包图形界面导入

导出标准技能压缩包 `./autoresearch-skill.zip`，用于 Qoder IDE 界面上传或离线解压至 `~/.qoder/skills/`：

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

详细分步示例见：[ZIP 压缩包导出、图形上传与离线导入示例](methods-examples.md#zip-upload)。

## 方式 6：手动安装与项目内置部署

克隆仓库并使用跨平台安装脚本将唯一核心目录 `skills/autoresearch/` 复制到全局或指定项目：

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# 全局安装（~/.qoder/skills/autoresearch）
./install.sh --software qoder --scope global

# 项目内置安装（<repo>/.qoder/skills/autoresearch）
./install.sh --software qoder --scope workspace --workspace /path/to/your-project
```

Windows PowerShell：

```powershell
.\install.ps1 -Software qoder -Scope global
.\install.ps1 -Software qoder -Scope workspace -Workspace C:\path\to\your-project
```

详细分步示例见：[通用脚本、软链接与项目内置部署示例](methods-examples.md#manual-install)。

---

## 安装验证与首次一句话运行

1. 运行 `qoder plugins validate ./EasyARIS` 或 `qoder plugins list`（或在会话中输入 `/plugins`、`/skills`），确认 `autoresearch` 已启用。
2. 直接发送一句话启动科研任务：

```text
帮我在计算机系统的 LLM 推理系统方向，完成一项面向 OSDI 的研究。
```

3. 也可测试内置 24 学科之外的新兴领域自动定制能力：

```text
帮我在精准农业领域，完成一项面向 Computers and Electronics in Agriculture 的研究。
```

## 更新与卸载

```bash
# 卸载通过通用脚本安装的目录副本
./install.sh --software qoder --scope global --uninstall
```

若通过自建 GitHub 市场或命令行插件管理器安装：

```bash
# 更新
qoder plugins marketplace update easyaris-marketplace
qoder plugins update autoresearch@easyaris-marketplace

# 卸载
qoder plugins uninstall autoresearch@easyaris-marketplace
```

## 补充说明

- 本仓库严格按照 Qoder 插件规范将清单置于 `.qoder-plugin/plugin.json`（不放在根目录），并配套提供 `.qoder-plugin/marketplace.json`。
- 如本机配置了 `QODER_CONFIG_DIR` 或 `QODER_CLI_HOME`，Qoder 将按该配置目录而非 `~/.qoder` 读取技能。
- 通用安装脚本支持将 `--software qodercli` 作为 `--software qoder` 的别名使用。
