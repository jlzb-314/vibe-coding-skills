# Agent 框架详细对比

> 本文件是 `SKILL.md` 附录 G 的展开版，提供 Agent 开发框架的完整对比、按场景推荐与选型决策树。

---

## 1. 主流框架全面对比

| 框架 | 适用场景 | 核心优势 | 主要劣势 | AI 友好度 | 国内生态 |
|---|---|---|---|---|---|
| **LangChain** | 通用 Agent、快速原型、学习入门 | 生态最庞大、文档最丰富、集成最多、社区最大 | 抽象过度、代码臃肿、版本迭代快（有 Breaking Change）、调试困难 | 训练数据极丰富，但 AI 常生成过时的 v0.1 语法 | 极佳，国内教程最多 |
| **LlamaIndex** | RAG、知识库问答、文档处理 | RAG 能力最强、索引系统完善、数据连接器丰富 | Agent 能力弱于 LangChain、学习曲线较陡、非 RAG 场景过度设计 | RAG 相关代码生成质量高 | 很好，RAG 领域首选 |
| **AutoGen** | 多 Agent 协作、模拟团队、复杂工作流 | 多 Agent 对话机制强大、微软背书、研究前沿 | 配置复杂、调试困难、生产就绪度不如 LangChain、文档较散 | AI 生成多 Agent 配置易出错，需人工验证对话流 | 一般，国内使用较少 |
| **CrewAI** | 多 Agent 工作流、角色扮演、业务流程自动化 | 角色定义直观、工作流清晰、Pythonic、快速上手 | 生态较新、功能不如 AutoGen 丰富、企业级功能待完善 | 角色和任务定义代码清晰，AI 生成质量高 | 增长中，国内社区活跃 |
| **Dify** | 低代码/无代码 Agent 搭建、快速上线、可视化编排 | 可视化界面、开箱即用、部署简单、支持工作流 | 灵活性受限、复杂逻辑难以实现、厂商锁定、自托管资源占用高 | 配置型平台，AI 辅助生成 Prompt 和配置 | 极佳，国内低代码 Agent 首选 |
| **Coze/扣子** | 国内生态 Bot、微信/飞书集成、快速上线 | 国内平台集成好、插件丰富、免费额度大 | 平台锁定、导出困难、自定义受限、数据隐私顾虑 | 配置型，AI 生成 Prompt 质量高 | 极佳，字节跳动生态 |
| **LangGraph** | 复杂状态机、循环工作流、精细化控制 | 状态管理强大、支持循环/条件分支、与 LangChain 生态集成 | 学习曲线陡、配置复杂、小项目过度设计 | 图结构配置易出错，需人工验证状态流转 | 增长中 |
| **Semantic Kernel** | 微软生态、.NET 开发者、企业集成 | 微软官方、与 Azure/OpenAI 集成好、多语言（C#/Python/Java） | 生态不如 LangChain、国内社区小、C# 版本最成熟 | 训练数据较少，AI 常生成不准确的 SK 语法 | 一般，微软生态用户 |
| **Haystack** | 企业级搜索、RAG Pipeline、文档处理 | Pipeline 设计优雅、企业级功能完善、支持多种检索器 | 社区不如 LangChain/LlamaIndex、国内生态弱 | 训练数据较少 | 较弱 |
| **DeepSeek Harness** | 代码智能体、编程 Agent、自动化工作流、对标 Claude Code | 一切皆插件（Cordis 内核）、模型无关（40+ 提供商）、全程轨迹追踪（Trajectory）、4 种运行模式、MIT 开源 | 开发者预览版（API 可能变动）、TypeScript 生态、国内文档待完善、插件生态早期 | 训练数据快速增长但较新，需注意版本兼容性 | 极佳，国内热度最高 |
| **Smolagents** | 轻量级 Agent、代码执行型 Agent、研究实验 | 极简设计、支持 CodeAgent、Hugging Face 生态 | 功能简单、生产功能待完善、企业级功能少 | 较新框架，AI 训练数据少 | 较弱 |

---

## 2. 按场景推荐框架

| 场景 | 推荐框架 | 备选 | 不推荐 |
|---|---|---|---|
| 快速原型/MVP | LangChain + Streamlit/Gradio | Dify / DeepSeek Harness | AutoGen（过度复杂） |
| 知识库问答/RAG | LlamaIndex | LangChain + 自建 RAG | 纯 LangChain（RAG 能力弱于 LlamaIndex） |
| 多 Agent 协作 | CrewAI | AutoGen | LangChain（多 Agent 支持弱） |
| 低代码上线 | Dify | Coze | 纯代码框架（开发周期长） |
| 企业级/微软生态 | Semantic Kernel | LangChain | CrewAI（企业功能不足） |
| 复杂状态机工作流 | LangGraph | 自建状态机 | 普通 LangChain Agent（无循环支持） |
| 研究/实验 | Smolagents | AutoGen | Dify（不够灵活） |
| 微信/飞书 Bot | Coze | Dify + 自建 Webhook | 海外框架（国内集成差） |
| 代码智能体（对标 Claude Code） | DeepSeek Harness | Claude Code / Cursor | — |

---

## 3. 框架选型决策树（完整版）

```
我要开发一个 Agent
    │
    ▼
[?] 是否需要可视化编排/低代码快速上线？
    ├─ 是 → Dify / Coze
    ▼ 否
[?] 是否以 RAG/知识库为核心？
    ├─ 是 → LlamaIndex
    ▼ 否
[?] 是否需要多 Agent 协作？
    ├─ 是 → CrewAI / AutoGen
    │         ├─ 快速上手 → CrewAI
    │         └─ 研究/复杂场景 → AutoGen
    ▼ 否
[?] 是否需要复杂状态机/循环工作流？
    ├─ 是 → LangGraph
    ▼ 否
[?] 是否编程/代码 Agent 场景（对标 Claude Code）？
    ├─ 是 → DeepSeek Harness
    │         ├─ 需要插件化定制 → DeepSeek Harness
    │         └─ 开箱即用 → Claude Code / Cursor
    ▼ 否
[?] 是否微软/.NET 生态？
    ├─ 是 → Semantic Kernel
    ▼ 否
    ========================
    → 默认推荐：LangChain
    ========================
```

---

## 4. 选型决策要点

1. **从 ReAct 开始**：不确定时先用 LangChain + ReAct 跑通，再按需演进；
2. **RAG 优先 LlamaIndex**：纯 LangChain 的 RAG 能力弱于 LlamaIndex；
3. **多 Agent 优先 CrewAI**：比 AutoGen 更 Pythonic、上手更快；
4. **低代码优先 Dify/Coze**：国内快速上线首选，但注意厂商锁定；
5. **代码 Agent 关注 DeepSeek Harness**：MIT 开源、插件化、模型无关，但注意是预览版（锁版本）；
6. **国内合规**：海外框架（LangChain 等）本身可用，但底层模型要接国内合规模型。
