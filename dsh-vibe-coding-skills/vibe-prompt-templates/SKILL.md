---
name: vibe-prompt-templates
description: AI 协作提示词模板库，覆盖 Vibe Coding 全流程七个阶段：需求分析、架构设计、后端代码生成、前端代码生成、测试用例、代码审查、监控配置。当用户需要向 AI 下达强约束型任务（要求 AI 先给设计理由/假设清单、再写代码，而非直接给代码）时使用。每个模板都含"角色/背景/任务/约束/人工校验点"五要素，并遵循一条铁律：先列假设与异常，人确认后再写代码。
whenToUse: 当用户需要向 AI 下达强约束型任务、复用各阶段 Prompt 模板、或管理 Prompt 版本时使用。
metadata:
  appendix: B
  source: 《Vibe Coding 工程落地手册》附录 B
user-invocable: true
---

# 附录 B：AI 协作提示词模板库

> 本 skill 是《Vibe Coding 工程落地手册》附录 B 的落地工具，把分散在各章的提示词模板收敛为按阶段组织的可复用模板。
>
> **一条通用铁律**：所有模板都要求 AI **先给"设计理由 / 假设清单"，人确认后再写代码**。理由经不起推敲，就是幻觉信号。

## 何时使用本 skill

| 你正处于的阶段 | 用哪个模板 | 对应章节 |
|---|---|---|
| 梳理用户/干系人/优先级/验收标准 | [需求分析](references/requirement-analysis.md) | 第1/2/3/8章 |
| 划模块边界/技术选型/数据建模/排期 | [架构设计](references/architecture-design.md) | 第4/5/6/9章 |
| 生成后端代码（含契约/容错/非功能） | [后端代码](references/backend-code.md) | 第7/7.5/12章 |
| 生成前端代码（契约驱动） | [前端代码](references/frontend-code.md) | 第7章 |
| 生成测试用例 | [测试用例](references/testing.md) | 第11章 |
| 审查 AI 代码 / 重构 | [代码审查](references/code-review.md) | 第11.5章 |
| 配置日志/指标/告警 | [监控配置](references/monitoring.md) | 第13章 |

## 模板的五个要素

每个模板都按以下结构组织，缺一不可：

| 要素 | 含义 |
|---|---|
| 角色 | 让 AI 扮演的具体身份（如"资深代码审查员"） |
| 背景 | 你提供的项目上下文（AI 无法自行推断的业务约束） |
| 任务 | 明确要 AI 产出的东西（结构化、可校验） |
| 约束 | 强约束，逼迫 AI 给"设计理由"而非只给代码 |
| 人工校验点 | AI 输出后你必须逐条核对的 checklist |

## 核心铁律：先列假设与异常，再写代码

所有模板的底层逻辑是同一条工作流：

```
人定义意图 → AI 列假设与异常清单 → 人确认/修正 → AI 生成草案 → 人评审 → AI 优化细节
```

**关键**：AI 必须先显式列出"我做了哪些假设""哪些异常路径我没覆盖"，人确认后再动笔。这一步卡住 90% 的幻觉。

## 各阶段模板速览

| 场景 | 一句话要点 |
|---|---|
| 破除裸代码（开篇） | 先列假设与异常，再写代码 |
| 三明治工作流（第0章） | 约束由我定，你出草案，我评审 |
| 验收标准（第3章） | 可量化/场景化，禁虚词，含异常场景 |
| 架构边界（第4章） | 列概念 → 聚上下文 → 画依赖 → 标通信方式 |
| 技术选型（第5章） | 给候选 + 取舍矩阵，不直接给最优解 |
| API 契约（第7章） | 先锁契约，再分别生成前后端 |
| 容错（第7.5章） | 校验/超时/重试/降级，禁 mock 假数据 |
| 测试（第11章） | 正常/边界/异常三场景，标守护哪条 AC |
| 审查（第11.5章） | 扮挑剔 reviewer，标严重度，人定是否改 |
| 非功能（第12章） | 参数化/脱敏/密钥外置/红线内建 |
| ADR（第16.5章） | 背景/决策/依据/备选，依据人填 |

## Prompt 版本管理

需求迭代时，Prompt 本身也需要版本控制。用 [`scripts/prompt-version-manager.py`](scripts/prompt-version-manager.py) 管理模板文件的版本：

```bash
python scripts/prompt-version-manager.py init          # 初始化版本仓库
python scripts/prompt-version-manager.py save "v1 初版" # 保存当前版本
python scripts/prompt-version-manager.py list          # 查看版本历史
python scripts/prompt-version-manager.py diff v1 v2    # 对比两个版本
```

## 与其他附录的关系

- 决策时该问什么问题 → 附录 A（`vibe-decision-tree`）；
- 模板没用好导致的崩盘案例 → 附录 C（`vibe-case-studies`）；
- 模板产出的代码累积的技术债 → 附录 D（`tech-debt-audit`）；
- 模板得到的 AI 答案如何验证真伪 → 附录 E（`ai-hallucination-guard`）。
