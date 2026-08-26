---
name: agent-dev-guide
description: AI Agent 开发架构选型与避坑指南。覆盖四大架构模式（ReAct/Plan-and-Execute/Multi-Agent/Reflection）、框架选型决策树、LLM 模型选型、记忆管理方案、以及 16+ 个 Agent 特有陷阱的详细案例。当用户要开发 AI Agent、选择 Agent 框架/模型、设计记忆与工具调用、或排查 Agent 开发中的坑时使用。核心认知：Agent 是"概率性编程"，必须设计容错与兜底，且 Agent 不会取代判断力，只会放大判断力。
whenToUse: 当用户要开发 AI Agent、选 Agent 架构/框架/模型、设计记忆与工具调用、或排查 Agent 开发中的坑时使用。
metadata:
  appendix: G
  source: 《Vibe Coding 工程落地手册》附录 G
user-invocable: true
---

# 附录 G：AI Agent 开发架构选型与避坑指南

> 本 skill 是《Vibe Coding 工程落地手册》附录 G 的落地工具。
> Agent 开发与传统的 Web/后端开发有本质区别——传统开发是"确定性编程"（if-then-else），Agent 开发是"概率性编程"（LLM 的不可预测性）。

## 何时使用本 skill

| 你的状态 | 用法 |
|---|---|
| 想搞清楚 Agent 和传统程序的区别 | 看 [核心认知](#g1-agent-的核心认知) |
| 不知道该选哪种 Agent 架构 | 走 [架构模式决策](#g12-四大架构模式与选型) |
| 要选 Agent 框架 / LLM 模型 | 查 [框架选型](#g2-框架选型速查) / [模型选型](#g3-llm-模型选型速查) |
| 设计记忆、工具、部署 | 见 references 的 memory / framework / llm / mcp 文件 |
| 踩坑了 / 想提前避坑 | 看 [23 个陷阱案例](references/pitfall-cases.md) |

---

## G.1 Agent 的核心认知

### 传统程序 vs AI Agent

| 维度 | 传统程序 | AI Agent |
|---|---|---|
| 决策方式 | 确定性规则（if/else） | 概率性推理（LLM 生成） |
| 输入输出 | 严格结构化（类型约束） | 自然语言（需解析/校验） |
| 执行路径 | 预定义、可预测 | 动态生成、不可完全预测 |
| 错误模式 | 崩溃/抛出异常 | "幻觉"（看似合理但错误） |
| 调试方式 | 断点/日志/单步执行 | 追踪思考链（Chain-of-Thought） |
| 测试方式 | 单元测试（确定性断言） | 评估（Evaluation，概率性指标） |
| 状态管理 | 变量/数据库 | 记忆（Memory）+ 工具状态 |

> **核心认知**：Agent 不是"更聪明的 API"，而是"有自主决策能力的系统"。你必须接受"它有时会做错"，并设计容错和兜底机制。

---

## G.1.2 四大架构模式与选型

| 模式 | 一句话说明 | 适用场景 | 代表框架 |
|---|---|---|---|
| **ReAct**（推理+行动） | 思考→行动→观察循环 | 单轮/多轮工具调用、客服机器人 | LangChain ReAct、OpenAI Function Calling |
| **Plan-and-Execute**（计划+执行） | 先规划再逐步执行 | 复杂多步骤任务、行程规划、报告生成 | LangChain Plan-and-Execute |
| **Multi-Agent**（多 Agent 协作） | 协调者 + 多个专家 | 复杂决策、多领域协作 | AutoGen、CrewAI、MetaGPT |
| **Reflection**（反思迭代） | 生成→反思→修改循环 | 内容/代码生成、质量要求高的任务 | LangChain Reflection、Self-Refine |

### 模式选型决策树

```
我的 Agent 需要处理什么类型的问题？
 ├─ 简单问答/单工具调用 → ReAct
 ├─ 复杂多步骤任务（可分解） → Plan-and-Execute
 ├─ 需要多个"专家"协作 → Multi-Agent
 ├─ 生成类任务（写作/代码/设计） → Reflection
 └─ 不确定 → 从 ReAct 开始，逐步演进
```

---

## G.2 框架选型速查

### 框架选型决策树

```
我要开发一个 Agent
 ├─ 需要可视化编排/低代码快速上线？ → 是 → Dify / Coze
 ├─ 以 RAG/知识库为核心？ → 是 → LlamaIndex
 ├─ 需要多 Agent 协作？ → 是 → CrewAI / AutoGen
 ├─ 需要复杂状态机/循环工作流？ → 是 → LangGraph
 ├─ 编程/代码 Agent 场景（对标 Claude Code）？ → 是 → DeepSeek Harness
 ├─ 微软/.NET 生态？ → 是 → Semantic Kernel
 └─ 默认 → LangChain
```

### 框架一句话速览

| 框架 | 定位 |
|---|---|
| LangChain | 通用 Agent、生态最大、快速原型 |
| LlamaIndex | RAG 能力最强、知识库问答 |
| AutoGen | 多 Agent 协作、微软背书 |
| CrewAI | 多 Agent 工作流、角色清晰、上手快 |
| Dify / Coze | 低代码/无代码 Agent 平台 |
| LangGraph | 复杂状态机、循环工作流 |
| Semantic Kernel | 微软/.NET 生态 |
| DeepSeek Harness | 代码 Agent、插件化、模型无关、MIT 开源 |

完整框架对比表、按场景推荐、详细决策树见 [`references/framework-comparison.md`](references/framework-comparison.md)。

---

## G.3 LLM 模型选型速查

### 选型维度

任务复杂度 / 响应速度 / 成本敏感 / 数据隐私 / 多模态 / 工具调用

### 一句话定位

| 模型 | 定位 |
|---|---|
| GPT-4o | 通用最强、工具调用最稳定 |
| Claude 3.5 Sonnet | 长文本、代码强、安全性高 |
| Gemini 2.0 | 多模态、免费额度大 |
| 通义千问 / 文心 / GLM | 国内中文场景、访问快、价格低 |
| DeepSeek-V3 | 代码/推理强、性价比极高 |
| Kimi | 超长上下文（200 万字符） |
| Llama 3 | 私有化部署、数据不出域 |

完整模型对比表、按场景推荐、分层调用策略见 [`references/llm-comparison.md`](references/llm-comparison.md)。

---

## G.4 组件选型速查

| 组件 | 内容 | 详细 |
|---|---|---|
| 记忆（Memory） | 8 种方案 + 推荐组合 + 向量库选型 | [memory-management.md](references/memory-management.md) |
| 工具调用 / MCP | Function Calling / LangChain Tools / MCP 协议详解 | [mcp-guide.md](references/mcp-guide.md) |

> MCP 是工具调用的标准化协议（"AI 的 USB-C 接口"）。工具数量 >10、跨团队协作、或安全隔离需求强时优先考虑。完整架构、选型矩阵、开发入门与避坑指南见 [`references/mcp-guide.md`](references/mcp-guide.md)。

---

## G.7 Agent 开发 Checklist（精简）

### 开发前
- [ ] 明确 Agent 边界（能做什么 / 不能做什么必须文档化）
- [ ] 设计评估体系（100+ 评估用例，覆盖正常/边界/异常）
- [ ] 选择模型和框架，确认 Function Calling 稳定性
- [ ] 设计安全策略（数据权限边界、敏感操作人工确认、Prompt 注入防御）

### 开发中
- [ ] Prompt 版本管理（Git 管理，和代码一起 Code Review）
- [ ] 工具设计（描述清晰、参数明确、返回值规范、工具层独立权限校验）
- [ ] 错误处理（LLM 失败降级 / 工具失败明确告知 / 超时异步化）
- [ ] 日志记录（完整思考链 + Token 消耗 + 响应时间）

### 上线前
- [ ] 评估通过 + 对抗性测试 + 长时运行测试
- [ ] 安全审计（Prompt 注入 / 越权 / 诱导危险操作）
- [ ] 性能测试（并发 / Token 基准 / P99）
- [ ] 兜底方案（转人工触发条件、模型不可用返回、数据不一致补偿）

### 上线后
- [ ] 监控核心指标（准确率 / 满意度 / Token 成本 / 响应时间）
- [ ] 收集 Bad Case，每周 Review，更新评估集
- [ ] 定期迭代（每 2 周小版本 Prompt 优化，每 2 个月大版本升级）

---

## 与其他附录的关系

- Agent 选型是"技术选型"的特化场景 → 附录 F（`tech-stack-selector`）的四维框架同样适用；
- Agent 的"幻觉"风险更高 → 附录 E（`ai-hallucination-guard`）的验证法要重点用；
- Agent 的 Prompt 也要版本管理 → 附录 B（`vibe-prompt-templates`）的版本管理脚本；
- 技术债的"概率性代码"更难识别 → 附录 D（`tech-debt-audit`）。
