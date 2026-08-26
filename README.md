# dsh-vibe-coding-skills

基于《Vibe Coding 工程落地手册》构建的 DeepSeek Harness（DSH）Skill 集合，覆盖软件工程全流程——从需求分析、架构设计到质量保障、Agent 开发。

## 插件元数据

`dsh-vibe-coding-skills/` 目录下的 [`plugin.yaml`](dsh-vibe-coding-skills/plugin.yaml) 声明本集合的插件元数据：

| 项目 | 值 |
|---|---|
| 插件名 | `dsh-vibe-coding-skills` |
| 版本 | `1.0.0` |
| 支持的 DSH 版本 | `0.1.x`（开发者预览版） |
| 运行时依赖 | DeepSeek Harness `>=0.1.0` |
| 脚本依赖 | Python `>=3.10`（仅 Prompt 版本管理脚本） |
| 安装 | `dsh plugin --profile <name> add github:jlzb-314/vibe-coding-skills` |

## Skill 清单（8 个）

| Skill | 附录 | 说明 |
|---|---|---|
| `vibe-decision-tree` | A | 软件工程决策树（项目/技术/故障/依赖） |
| `vibe-prompt-templates` | B | 七阶段 AI 协作 Prompt 模板库 |
| `vibe-case-studies` | C | 10 个崩盘案例复盘 |
| `tech-debt-audit` | D | 技术债务识别、分类、量化与偿还 |
| `ai-hallucination-guard` | E | AI 幻觉识别与验证（五步验证法） |
| `tech-stack-selector` | F | 技术选型决策树与对比表 |
| `agent-dev-guide` | G | Agent 开发架构选型与避坑指南 |
| `architecture-boundary-analysis` | H | 全景边界重划式分析（行业基线 + 隐性关系 + 验证闭环） |

---

# dsh-skill-agent-dev-guide（附录 G）

你让AI写Agent，但谁来教AI怎么写Agent？
一个基于《Vibe Coding工程落地手册》附录G构建的 DeepSeek Harness Skill，
覆盖Agent架构模式、框架选型、模型选型、组件选型、避坑指南和完整开发Checklist。
一句话说明
当你对DSH说"我要开发一个Agent"时，这个Skill自动加载，给你完整的工程化指导——不是碎片化的代码片段，而是系统化的决策框架。
为什么需要这个Skill
开发Agent和开发传统软件有本质区别：
表格
传统开发	Agent开发
确定性（if/else）	概率性（LLM推理）
错误=崩溃	错误="看起来对但其实是幻觉"
调试=断点	调试=追踪思考链
测试=断言	测试=评估（Evaluation）
大多数Agent项目失败，不是因为代码写错了，而是因为：
选错了架构模式（该用Multi-Agent的用了单Agent）
选错了模型（该用GPT-4o的用了GPT-3.5，工具调用不稳定）
没做评估就上线（Demo完美，真实用户一问就崩）
没设防循环机制（Agent陷入无限思考，Token账单爆炸）
没做权限隔离（Agent成了数据泄露通道）
这个Skill就是来解决这些"非代码"问题的。
核心能力（7大模块）
plain
用户说："我要开发一个Agent"
    |
    ▼
【架构诊断】--> 推荐 ReAct / Plan-and-Execute / Multi-Agent / Reflection / DSH Plugin
    |
    ▼
【框架选型】--> 从 LangChain / LlamaIndex / CrewAI / AutoGen / Dify / Coze / LangGraph 中推荐
    |
    ▼
【模型选型】--> 从 GPT-4o / Claude 3.5 / 通义千问 / DeepSeek-V3 / Kimi 中推荐 + 成本优化策略
    |
    ▼
【组件选型】--> 记忆方案 / 向量数据库 / 工具调用协议 / Prompt管理
    |
    ▼
【避坑扫描】--> 自动检测16个常见陷阱 + 4个DSH特有陷阱
    |
    ▼
【Checklist验证】--> 开发前/中/上线前/上线后的完整检查清单
    |
    ▼
【参考资料】--> 10个框架详细对比 / 10个模型详细对比 / 16个陷阱案例
安装
bash
dsh plugin --profile web add github:jlzb-314/vibe-coding-skills
使用方式
方式1：自动触发（推荐）
安装后，在DSH中讨论以下话题时自动加载：
"我要开发一个Agent"
"该选什么Agent框架"
"该用什么LLM模型"
"Agent怎么部署"
"Agent幻觉怎么办"
"LangChain和CrewAI哪个好"
"RAG用什么向量数据库"
...（共20+触发关键词）
方式2：手动调用
plain
/skill:agent-dev-guide
方式3：工具级调用（高级）
JavaScript
// 框架选型
ctx.tools["framework-selector"].invoke({
  scenario: "rag",
  teamSize: 3,
  timeline: "2 weeks"
});

// 避坑扫描
ctx.tools["pitfall-detector"].invoke({
  promptLength: 2000,
  hasToolDescriptions: true,
  hasFallback: false,
  isDSH: true
});
与其他DSH Skill的区别
表格
Skill	解决什么问题	这个Skill解决什么问题
dsh-agent-teams	多Agent怎么对话协作	Agent整体架构怎么选
conservative-code-edits	代码修改要保守	Agent开发全流程怎么管
function-testing	函数怎么测试	Agent评估体系怎么建
TsienHsueShen	工程控制论方法论	Agent工程落地的实操指南
本Skill	—	从"想做个Agent"到"Agent稳定上线"的完整决策支持
内容来源
本Skill内容提取自《Vibe Coding工程落地手册》附录G：
G.1 Agent架构四大模式（ReAct / Plan-and-Execute / Multi-Agent / Reflection）
G.2 10个主流框架全面对比 + 选型决策树
G.3 10个LLM模型全面对比 + 分层成本优化策略
G.4 核心组件选型（Memory / Tool / 向量库 / Prompt管理）
G.5 部署与运维方案
G.6 16个避坑陷阱 + 4个DSH特有陷阱
G.7 完整开发Checklist（开发前/中/上线前/上线后）
适用人群
DSH新手：第一次用DSH开发Agent，不知道从何下手
框架选择困难症：LangChain / CrewAI / AutoGen / Dify 不知道该选哪个
模型成本焦虑：担心Token费用失控，需要分层调用策略
Agent项目踩坑者：Agent上线后幻觉严重、陷入循环、数据泄露
技术管理者：需要给团队建立Agent开发的标准工程规范
路线图
[x] v1.0.0 核心Skill + 4个工具（框架选型/模型选型/避坑检测/Checklist验证）
[ ] v1.1.0 增加交互式决策树（用户回答几个问题，自动推荐完整技术栈）
[ ] v1.2.0 增加案例库引用（10个真实崩盘案例的详细复盘）
[ ] v2.0.0 与附录A-F的Skill联动（从Agent开发扩展到全栈工程）
License
MIT
AI可以生成Agent代码，但AI不会替你判断"这个Agent该不该用Multi-Agent架构"。
这个Skill，就是来做那个判断的。