# 在 Qoder CN（国内版）上安装 EasyARIS 自主科研技能

[英文版](../../install/qoder-cn.md) | **中文版** | [返回中文安装中心](README.md) | [分步使用示例](methods-examples.md)

> **关于 Qoder CN：** Qoder CN（`qoder.cn`，原阿里云通义灵码升级）与国际版 Qoder 共享同一套 `.qoder-plugin/` 插件清单规范，但命令行入口（`qodercn`，早期版本为 `qoderclicn`）与用户配置根目录（`~/.qoder-cn/`）相互独立。如使用国际版（`qoder.com`），请查阅 [Qoder 国际版安装指南](qoder.md)。

- **命令行入口：** `qodercn`（`qoderclicn`）
- **使用的仓库清单：** `.qoder-plugin/marketplace.json`、`.qoder-plugin/plugin.json` 与 `skills/autoresearch/SKILL.md`
- **全局技能目录：** `~/.qoder-cn/skills/autoresearch`
- **项目内置目录：** `<repo>/.qoder/skills/autoresearch`（同时兼容加载 `<repo>/.agents/skills/autoresearch`）
- **是否需要官方商店审核：** 无需审核（直接从 `Ferry1231/EasyARIS` 安装）
- **前置要求：** 系统路径已安装 Python 3.10 及以上版本（无需第三方 Python 依赖包）

---

## 方式 1：发一句话安装提示词给 Qoder CN（最推荐）

把下面这句话直接粘贴进 Qoder CN IDE 或 Qoder CN CLI 对话框，让智能体自动完成安装：

```text
请读取并按照 https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/zh/install/qoder-cn.md 中的步骤完成安装，并验证 autoresearch 技能是否正常加载。
```

详细分步示例见：[向智能体发送安装提示词示例](methods-examples.md#agent-prompt)。

## 方式 2：自建 GitHub 插件市场与原生 Qoder CN 命令行插件（免官方审核）

使用 Qoder CN 命令行（`qodercn`；旧版 CLI 请替换为 `qoderclicn`）安装：

```bash
# 方式 A：通过自建 GitHub 插件市场安装
qodercn plugins marketplace add https://github.com/Ferry1231/EasyARIS.git
qodercn plugins install autoresearch@easyaris-marketplace

# 方式 B：从本地克隆目录安装，或单次会话加载测试（国内网络访问 GitHub 较慢时推荐）
git clone https://github.com/Ferry1231/EasyARIS.git
qodercn plugins install ./EasyARIS
# 临时加载测试（不写入已安装列表）：
qodercn --plugin-dir ./EasyARIS
```

在交互式 Qoder CN CLI 中执行 `/plugins reload`（或用 `/quit` 退出后重新运行 `qodercn`）即可生效。Qoder CN IDE 与 QoderWork CN 桌面端同样支持在界面 **Extensions -> Plugins -> Add Plugins -> Upload Plugin** 中导入本地目录或压缩包。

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

## 方式 5：导出压缩包图形界面导入（国内内网 / 离线环境）

若访问 GitHub 受限，可先导出 `./autoresearch-skill.zip`，再于 Qoder CN IDE / QoderWork CN 上传或解压至 `~/.qoder-cn/skills/`：

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

详细分步示例见：[ZIP 压缩包导出、图形上传与离线导入示例](methods-examples.md#zip-upload)。

## 方式 6：手动安装与项目内置部署

克隆仓库并使用跨平台安装脚本将唯一核心目录 `skills/autoresearch/` 复制到全局或指定项目：

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# 全局安装（~/.qoder-cn/skills/autoresearch）
./install.sh --software qoder-cn --scope global

# 项目内置安装（<repo>/.qoder/skills/autoresearch）
./install.sh --software qoder-cn --scope workspace --workspace /path/to/your-project
```

Windows PowerShell：

```powershell
.\install.ps1 -Software qoder-cn -Scope global
.\install.ps1 -Software qoder-cn -Scope workspace -Workspace C:\path\to\your-project
```

详细分步示例见：[通用脚本、软链接与项目内置部署示例](methods-examples.md#manual-install)。

---

## 安装验证与首次一句话运行

1. 运行 `qodercn plugins validate ./EasyARIS` 或 `qodercn plugins list`（或在会话中输入 `/plugins`、`/skills`），确认 `autoresearch` 已启用。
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
./install.sh --software qoder-cn --scope global --uninstall
```

若通过自建 GitHub 市场或 Qoder CN CLI 插件管理器安装：

```bash
# 更新
qodercn plugins marketplace update easyaris-marketplace
qodercn plugins update autoresearch@easyaris-marketplace

# 卸载
qodercn plugins uninstall autoresearch@easyaris-marketplace
```

## 补充说明

- Qoder CN 与国际版共享 `.qoder-plugin/plugin.json` 与 `.qoder-plugin/marketplace.json`，同时用户级目录隔离在 `~/.qoder-cn/`（可通过 `QODERCN_CONFIG_DIR` 或 `QODERCN_CLI_HOME` 覆盖）。
- 项目级目录仍默认读取 `<repo>/.qoder/skills/` 与 `<repo>/.agents/skills/`，团队仓库内置一份即可同时兼容国际版与国内版。
- 通用安装脚本支持 `--software qodercn` 与 `--software qoderclicn` 作为 `--software qoder-cn` 的别名。
