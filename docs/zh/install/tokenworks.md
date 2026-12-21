# 在中国科大词元工坊（USTC TokenWorks）中安装 EasyARIS 自主科研技能

[英文版](../../install/tokenworks.md) | **中文版** | [返回安装中心](README.md) | [分步使用示例](methods-examples.md)

- **命令行入口：** 桌面图形端（`https://tokenworks.ustc.edu.cn/`，0.2.201 及以上 / 0.3.3 基于 DeepSeek Harness 官方桌面底座；支持 Windows 10/11、macOS 15+ Apple 芯片、Linux x64 AppImage；通用安装脚本目标 `tokenworks`）
- **本仓库内置清单：** `package.json`（含 `dsh.bundle`）、`cordis.patch.yml`、`plugins/dsh/index.js`、`locale/en.json`、`locale/zh.json` 与 `skills/autoresearch/SKILL.md`
- **词元工坊独立用户技能路径：**
  - Windows：`%APPDATA%\tokenworks-desktop-harness\skills\autoresearch`
  - macOS：`~/Library/Application Support/tokenworks-desktop-harness/skills/autoresearch`
  - Linux：`~/.config/tokenworks-desktop-harness/skills/autoresearch`
- **跨软件共享全局路径：** `~/.agents/skills/autoresearch`
- **项目内置路径：** `<repo>/.dsh/skills/autoresearch`（最高优先级）或 `<repo>/.agents/skills/autoresearch`
- **是否需要官方市场审核：** 否（直接通过词元工坊「插件」页从 `Ferry1231/EasyARIS` 安装或本地导入）
- **运行前置条件：** 词元工坊 0.2.201 及以上版本（安装包已随包内置 Python 3.12 与 Node.js 24，统一身份认证登录，无需额外 API Key 或第三方 Python 库）

---

## 方式 1：将安装提示词直接发送给词元工坊（最推荐）

将下面这句话直接发给词元工坊，由智能体自动读取指南并完成安装：

```text
请读取并按照 https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/zh/install/tokenworks.md 中的步骤，为我安装 EasyARIS autoresearch 科研技能。
```

详细分步示例见：[向智能体发送安装提示词示例](methods-examples.md#agent-prompt)。

## 方式 2：在词元工坊「插件」页直接安装原生零构建插件（推荐图形界面方式）

词元工坊原生支持从 GitHub 仓库或本地目录安装 Cordis 组合包插件。EasyARIS 根目录已提供零依赖、免编译的原生插件入口（`package.json` + `cordis.patch.yml` + `plugins/dsh/index.js`）：

1. 确认 **设置 → 通用设置 → 允许安装和创建插件** 已开启（0.2.201 起默认开启）。
2. 在左侧栏打开 **插件 → 添加插件**。
3. 在顶部的 **「包名、GitHub 仓库地址或本地目录路径」** 输入框中粘贴仓库地址：

```text
https://github.com/Ferry1231/EasyARIS
```

*（也支持输入 `github:Ferry1231/EasyARIS`，或先克隆仓库后直接粘贴本地 `EasyARIS` 文件夹的绝对路径。）*

4. 下方安装源保持默认 npm 官方源或大陆镜像即可——**切勿**将 GitHub 仓库地址填进「自定义地址」栏（该栏仅用于 npm 镜像源）。
5. 点击安装并按提示重启词元工坊。插件会自动通过 `ctx.skills` 注册 `autoresearch` 技能（随包优先级 `600`），并自动挂载随包脚本、24 个学科风格指南与模板目录。

详细分步示例见：[从 GitHub 安装原生插件命令行示例](methods-examples.md#direct-cli)。

## 方式 3：通过「技能 → 导入文件夹」或 `npx skills add` 安装

### 图形界面直接导入技能文件夹

1. 先将 EasyARIS 仓库克隆或下载到本机。
2. 在词元工坊左侧栏打开 **技能 → 导入文件夹**。
3. 选中仓库内的 `skills/autoresearch` 文件夹即可立即导入并启用。

### 或通过 `npx skills add` 安装到全局共享目录

词元工坊的 DeepSeek Harness 底座同时自动扫描 `~/.agents/skills/`（需本地已安装 Node.js 22.20 及以上版本）：

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch
```

详细分步示例见：[`npx skills add` 跨软件命令行示例](methods-examples.md#npx-skills)。

## 方式 4：通过 `gh skill install` 安装

使用 GitHub 官方命令行安装至当前研究项目目录（`.agents/skills/autoresearch`，需 `gh` 2.90 及以上版本）：

```bash
gh skill install Ferry1231/EasyARIS autoresearch --scope repo
```

详细分步示例见：[`gh skill install` 命令行示例](methods-examples.md#gh-skill)。

## 方式 5：导出 ZIP 压缩包离线导入

离线环境下可先导出 `./autoresearch-skill.zip`，解压出其中的 `autoresearch/` 目录，再在词元工坊左侧栏点击 **技能 → 导入文件夹** 选择该目录：

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

详细分步示例见：[ZIP 压缩包导出、图形上传与离线导入示例](methods-examples.md#zip-upload)。

## 方式 6：手动安装与项目内置部署（通用脚本）

克隆仓库后，使用通用脚本一键部署到词元工坊独立数据目录，或部署到单个研究项目目录（`<repo>/.dsh/skills/autoresearch`）：

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# 全局安装到词元工坊独立数据目录（tokenworks-desktop-harness/skills/autoresearch）
./install.sh --software tokenworks --scope global

# 项目内置安装（<repo>/.dsh/skills/autoresearch，最高优先级）
./install.sh --software tokenworks --scope workspace --workspace /你的研究项目路径
```

Windows PowerShell 命令：

```powershell
.\install.ps1 -Software tokenworks -Scope global
.\install.ps1 -Software tokenworks -Scope workspace -Workspace C:\path\to\your-project
```

详细分步示例见：[通用脚本、软链接与项目内置部署示例](methods-examples.md#manual-install)。

---

## 验证安装与首次一句话启动

1. 在左侧栏打开 **插件** 或 **技能** 页面，确认 **EasyARIS 自主科研（AutoResearch）**（`autoresearch`）已显示并处于启用状态。
2. 新建或选择一个独立研究工作区文件夹；建议在输入框上方切换至 **科研模式**，并保持默认的 **工作区内修改** 权限。
3. 确认左下角显示绿点 **校园网**（校外请先连接 iWAN 或 5G 校园网），随后输入 `/autoresearch` 或直接发送一句话启动科研：

```text
帮我在计算机系统的 LLM 推理系统方向，完成一项面向 OSDI 的研究。
```

4. 也可以测试内置 24 个学科之外的新领域，体验自动定制领域规范与会议模板：

```text
帮我在精准农业领域研究作物病害光谱监测，面向 Computers and Electronics in Agriculture。
```

## 更新与卸载

- **通过原生插件安装（方式 2）：** 直接在词元工坊左侧栏 **插件** 页进行更新、停用或卸载（发布新版本后亦可重新添加 `https://github.com/Ferry1231/EasyARIS`）。
- **通过技能目录部署（方式 3 至 6）：**

```bash
# 一键检查并更新本机全部软件（含词元工坊）中的技能副本
easyaris update --all-installed

# 或在本地克隆仓库内拉取并刷新词元工坊副本
./install.sh --update --software tokenworks

# 卸载通过通用脚本安装的本地目录副本
./install.sh --software tokenworks --scope global --uninstall
```

## 词元工坊专属说明

- **独立数据目录隔离（0.2.205 及以上）：** 词元工坊不再读取全局 `DSH_HOME`，而是使用独立的 `tokenworks-desktop-harness` 数据目录，与本机另装的原版 DeepSeek Harness 互不干扰。如需自定义路径，可设置 `TOKENWORKS_DATA_DIR` 或在安装时传入 `--target-dir <路径>`。
- **零构建免授权安装：** 仓库根目录 `package.json` 指向纯 ESM 零依赖脚本 `plugins/dsh/index.js`，不含 `prepare` 编译脚本，因此在词元工坊插件页粘贴 GitHub 地址即可直接安装，不会触发 pnpm 构建审批拦截，也无需手动编译 TypeScript。
- **随包环境开箱即用：** 词元工坊自带 Python 3.12 与 Node.js 24，EasyARIS 的确定性命令行脚本（`ar_cli.py`）无需额外安装系统环境即可运行。
- **安全模式与插件防护（0.3.2 及以上）：** 若自装插件出现异常，词元工坊会自动跳过并停用，亦可通过安全模式排查，不影响已有会话与工作区资料。
