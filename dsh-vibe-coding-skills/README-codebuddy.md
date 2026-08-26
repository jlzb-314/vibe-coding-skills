# DSH Vibe Coding Skills — CodeBuddy 安装指南

本目录是 DSH（Decision Support Harness）团队沉淀的 **8 个 AI 编码技能包**，已按 CodeBuddy 官方 skill 规范改造成可直接安装的格式。

## 兼容性说明

- 每个 skill 均为标准结构：`<skill-name>/SKILL.md`（YAML frontmatter 含 `name` + `description`）+ `references/`（参考文档）+ `scripts/`（可选工具脚本）
- 8 个 skill 已通过 CodeBuddy 官方校验器 `quick_validate.py`，全部输出 `Skill is valid!`
- `plugin.yaml` 为 DSH 插件元数据，仅供 DSH 生态使用；CodeBuddy 安装时只需各 skill 目录本身，无需此文件

## 技能清单

| Skill | 用途 |
|---|---|
| `agent-dev-guide` | 向导 Agent 开发：MCP、记忆管理、模型选型、避坑 |
| `ai-hallucination-guard` | 防 AI 幻觉：代码验证与命令核查清单 |
| `architecture-boundary-analysis` | 架构边界分析：职责划分、分层边界审查 |
| `tech-debt-audit` | 技术债审计：债务识别、分级与整改建议 |
| `tech-stack-selector` | 技术栈选型：后端/前端/数据库/云/中间件评估 |
| `vibe-case-studies` | Vibe Coding 实战案例库（10 个反面案例） |
| `vibe-decision-tree` | Vibe Coding 决策树：全过程检查清单 |
| `vibe-prompt-templates` | 高质量 Prompt 模板库 + 版本管理脚本 |

## 安装方法

### 方式一：一键脚本（推荐）

```powershell
# 安装到用户级 ~\.codebuddy\skills\（所有项目可用）
.\install.ps1

# 安装到当前项目
.\install.ps1 -Scope project

# 安装到指定项目
.\install.ps1 -Scope project -ProjectPath D:\myproject

# 从 dist\*.zip 解压安装
.\install.ps1 -FromZip
```

### 方式二：手动解压 zip

`dist\` 下已打包好产物：

- **8 个独立 zip**：如 `agent-dev-guide.zip`，每个直接解压即可
- **合集包** `dsh-vibe-coding-skills-collection.zip`：解压后得到 8 个 skill 目录

安装位置（任选其一）：

```text
用户级：C:\Users\<你的用户名>\.codebuddy\skills\<skill-name>\
项目级：<你的项目>\.codebuddy\skills\<skill-name>\
```

解压后目录结构示例：

```text
~\.codebuddy\skills\
├── agent-dev-guide\
│   ├── SKILL.md
│   └── references\...
├── ai-hallucination-guard\
│   ├── SKILL.md
│   └── references\...
└── ...（共 8 个）
```

### 方式三：直接复制源码目录

把本目录下任意 `skill-name\` 文件夹整体复制到上述 skills 目录即可。

## 验证与使用

1. **重启** CodeBuddy（或执行 `Developer: Reload Window`）
2. 新开会话，输入"列出可用 skill"或"查看技能"，应能看到 8 个技能
3. 使用时直接描述任务即可，CodeBuddy 会根据 `description` 自动匹配并加载对应 skill

## 卸载

```powershell
Remove-Item "$HOME\.codebuddy\skills\<skill-name>" -Recurse -Force
```

## 重新打包

如需修改后重新打包：

```powershell
# 需要 CodeBuddy 内置的 skill-creator 脚本路径（按实际安装位置调整）
$env:PYTHONUTF8 = "1"
python "C:\Users\<你的用户名>\.vscode\extensions\tencent-cloud.coding-copilot-*\out\extension\builtin\skill-creator\scripts\package_skill.py" <skill-name> .\dist
```
