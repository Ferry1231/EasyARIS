# 在 Cursor 中安装 EasyARIS 自主科研技能

[英文版](../../install/cursor.md) | **中文版** | [返回安装中心](README.md)

- **本仓库内置清单：** `.cursor-plugin/plugin.json` 与 `skills/autoresearch/SKILL.md`
- **全局技能路径：** `~/.cursor/skills/autoresearch`
- **项目内置路径：** `<repo>/.cursor/skills/autoresearch`
- **是否需要官方市场审核：** 否（全部基于 `Ferry1231/EasyARIS` 自建市场或直装）
- **运行前置条件：** 系统已安装 Python 3.10 及以上版本（零第三方 Python 依赖）

---

## 方式 1：将安装提示词直接发送给 Cursor

将下面这句话直接发给 Cursor，由智能体自动抓取指南并完成安装：

```text
请获取并严格按照 https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/zh/install/cursor.md 中的步骤，为我安装 EasyARIS autoresearch 科研技能。
```

## 方式 2：通过 `npx skills add` 安装

使用跨宿主开放技能命令行安装（需本地已安装 Node.js 18 及以上版本）：

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a cursor
```

## 方式 3：通过 `gh skill install` 安装

使用 GitHub 官方命令行直接安装（需 `gh` 2.90 及以上版本）：

```bash
gh skill install Ferry1231/EasyARIS autoresearch --agent cursor --scope user
```

若仅需安装到当前代码仓库，将 `--scope user` 替换为 `--scope repo` 即可。

## 方式 4：压缩包导入（图形界面上传）

在离线环境中可导出 `./autoresearch-skill.zip`，解压至 `~/.cursor/skills/` 或 `<repo>/.cursor/skills/`。

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

## 方式 5：手动安装与项目内置部署

克隆仓库后，通过通用脚本将唯一源目录 `skills/autoresearch/` 部署到全局路径或单个研究项目中：

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# 全局安装（~/.cursor/skills/autoresearch）
./install.sh --host cursor --scope global

# 项目内置安装（<repo>/.cursor/skills/autoresearch）
./install.sh --host cursor --scope workspace --workspace /你的研究项目路径
```

Windows PowerShell 命令：

```powershell
.\install.ps1 -HostName cursor -Scope global
.\install.ps1 -HostName cursor -Scope workspace -Workspace C:\path\to\your-project
```

---

## 验证安装与首次一句话启动

1. 在 Cursor 对话窗口中输入 `/autoresearch`（或询问当前识别到的技能列表），确认 `autoresearch` 已启用。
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
./install.sh --host cursor --scope global --uninstall
```

## 宿主专属说明

- Cursor 同时支持从 `~/.cursor/skills/`（或 `<repo>/.cursor/skills/`）以及通用目录 `<repo>/.agents/skills/` 加载技能。
- 仓库根目录已内置 `.cursor-plugin/plugin.json` 清单，无需等待官方市场审核即可直接部署使用。
