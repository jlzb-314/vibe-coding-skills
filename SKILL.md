---
name: dsh-vibe-coding-skills
description: Vibe Coding 软件工程方法论 Skill 集合的索引。当用户想了解本集合包含哪些 skill、或需要确定该用哪个 skill 解决当前软件工程问题时使用。集合覆盖从想法到上线的 8 个 skill：决策树（A）、Prompt 模板（B）、案例库（C）、技术债审计（D）、AI 幻觉验证（E）、技术选型（F）、Agent 开发（G）、边界重划（H）。
whenToUse: 当用户想了解本集合有哪些 skill、或需要确定该用哪个 skill 解决当前问题时使用。
metadata:
  appendix: index
  source: 《Vibe Coding 工程落地手册》
user-invocable: true
---

# dsh-vibe-coding-skills：Vibe Coding 工程方法论 Skill 集合

> 基于《Vibe Coding 工程落地手册》的 8 个 DeepSeek Harness Skill，覆盖软件工程全流程——从需求分析、架构设计到质量保障、Agent 开发。

## 何时使用

当你不确定该用哪个 skill 时，先看下面这张索引表，再进入对应的 skill。

## Skill 清单

| Skill | 附录 | 用途 |
|---|---|---|
| `vibe-decision-tree` | A | 软件工程决策树（项目/技术/故障/依赖） |
| `vibe-prompt-templates` | B | 七阶段 AI 协作 Prompt 模板库 |
| `vibe-case-studies` | C | 10 个崩盘案例复盘 |
| `tech-debt-audit` | D | 技术债识别、分类、量化与偿还 |
| `ai-hallucination-guard` | E | AI 幻觉识别与验证（五步验证法） |
| `tech-stack-selector` | F | 技术选型决策树与对比表 |
| `agent-dev-guide` | G | Agent 开发架构选型与避坑指南 |
| `architecture-boundary-analysis` | H | 全景边界重划式分析 |

## 目录结构

每个 skill 位于 `dsh-vibe-coding-skills/<skill-name>/` 下：

```
dsh-vibe-coding-skills/<skill-name>/
├── SKILL.md          # 主文件（工作流 / 决策框架）
└── references/       # 详细版资料（按需加载）
```

本集合是纯 Markdown skill，无 API Key 依赖，开箱即用。

## 集合元数据

- 插件元数据：`dsh-vibe-coding-skills/plugin.yaml`
- 完整说明：根目录 `README.md`
