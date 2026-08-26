# MCP（Model Context Protocol）架构详解

> 本文件是 `SKILL.md` 附录 G 的展开版，详解 MCP 协议及其在 Agent 开发中的应用。
> 核心认知：MCP 不是"又一个工具调用框架"，而是 **AI 与外部世界通信的"USB-C 接口"**——统一、标准化、即插即用。

---

## 1. 什么是 MCP

MCP（Model Context Protocol）是 Anthropic 于 2024 年 11 月推出的**开放标准协议**，定义 AI 模型如何与外部工具、数据源、服务进行标准化通信。到 2026 年，MCP 已被 OpenAI、Google、微软等主流厂商支持，成为 Agent 开发的**事实标准基础设施**。

```
MCP 架构：Client-Server 模型

   AI Agent (Client)          MCP Protocol          MCP Server (Tool/Data/Service)
   ├─ LLM                     ◄────────────────►    ├─ Database
   ├─ Memory                  JSON-RPC 2.0            ├─ API
   ├─ Planner                 over stdio/HTTP/SSE     ├─ File System
   └─ ...                                             └─ Browser

   一个 Client 可以连接多个 Server：
   Agent ──► MCP Server A (PostgreSQL)
        ──► MCP Server B (GitHub API)
        ──► MCP Server C (Slack)
        ──► MCP Server D (本地文件系统)
```

---

## 2. MCP vs Function Calling vs LangChain Tools

| 维度 | Function Calling | LangChain Tools | MCP |
|---|---|---|---|
| 本质 | 模型原生能力 | 框架封装层 | **开放协议标准** |
| 厂商锁定 | 强（OpenAI 格式 vs Claude 格式不兼容） | 中（绑定 LangChain 生态） | **无**（任何模型、任何框架都支持） |
| 工具发现 | 手动定义，硬编码在 Prompt 中 | 框架注册，代码层面管理 | **动态发现**（Server 自动暴露能力清单） |
| 上下文传递 | 手动组装参数 | 框架自动处理 | **标准化 Schema**（JSON Schema 自动校验） |
| 安全性 | 依赖开发者实现 | 依赖框架实现 | **内置权限控制**（Server 端可限制操作范围） |
| 生态互通 | 无（各玩各的） | LangChain 生态内互通 | **跨框架/跨语言/跨厂商互通** |
| 调试体验 | 差（黑盒） | 中（LangSmith 追踪） | **优**（MCP Inspector 可视化调试） |
| 国内支持 | OpenAI 需代理，通义千问原生支持 | 成熟 | **2025 下半年国内厂商陆续支持** |

---

## 3. MCP 的核心优势

**1. 一次开发，到处使用**：开发一个"查询 PostgreSQL"的 MCP Server，LangChain、LlamaIndex、DeepSeek Harness、Claude Desktop、Cursor、自写 Python 脚本都能用。传统方式需为每个框架写适配代码，MCP 方式写一次，所有 Client 自动兼容。

**2. 动态工具发现（Tool Discovery）**：Agent 连接 Server 时，Server 自动返回能力清单，模型根据当前任务动态选择需要的工具（避免工具太多时模型"遗忘"）。

**3. 双向通信（非单向调用）**：Agent 可调用 Server 工具，Server 也可主动推送更新（如 Schema 变更通知）、请求 Agent 补充信息。

---

## 4. MCP 的三种 Server 类型

| 类型 | 说明 | 示例 |
|---|---|---|
| Stdio Server | 本地进程，通过标准输入输出通信 | 本地文件操作、本地数据库查询 |
| SSE Server | 远程 HTTP 服务，Server-Sent Events | 远程 API、云服务 |
| Streamable HTTP | 流式 HTTP，支持双向通信 | 实时数据流、WebSocket 替代方案 |

---

## 5. MCP 在 Agent 开发中的应用场景

**场景 1：统一数据访问层**——企业有 10 个数据源（MySQL/PostgreSQL/MongoDB/ES/Snowflake/Salesforce/SAP/自研 API/GitHub/Slack），传统方式为每个数据源写适配器，MCP 方式每个数据源封装一个 Server，Agent 统一通过 MCP 协议访问。

**场景 2：安全隔离**——Agent 需访问生产数据库，传统方式是把密码给 Agent（危险）。MCP 方式：Server 部署在独立安全区，只暴露"只读查询"，内部做 SQL 审计和敏感字段脱敏，Agent 永远接触不到真实密码。

**场景 3：跨团队协作**——团队 A 开发"财务查询"Server，团队 B 开发"销售查询"Server，团队 C 的 Agent 直接连接两个 Server，无需 A/B 改代码适配 C 的框架。

---

## 6. MCP 与现有框架的集成

| 框架 | MCP 支持状态 | 集成方式 |
|---|---|---|
| LangChain | 官方支持 | langchain-mcp-adapters 包，Server 作为 Tool 使用 |
| LlamaIndex | 官方支持 | llama-index-tools-mcp 包 |
| DeepSeek Harness | 社区支持 | 通过插件系统接入，需社区贡献适配层 |
| CrewAI | 官方支持 | 原生集成 MCP |
| OpenAI | 原生支持 | Assistants API 支持 MCP 工具 |
| Claude | 原生支持 | Claude Desktop 内置，Claude Code 原生支持 |
| 通义千问 | 部分支持 | 2025Q4 开始支持，功能待完善 |
| Cursor | 原生支持 | 编辑器内直接配置 MCP Server |
| Windsurf | 原生支持 | AI IDE 内置 MCP 市场 |

---

## 7. MCP 开发入门

### Step 1：安装 MCP SDK

```bash
# Python
pip install mcp

# TypeScript
npm install @modelcontextprotocol/sdk
```

### Step 2：开发一个简单的 MCP Server（Python 示例）

```python
from mcp.server import Server
from mcp.types import TextContent

app = Server("my-data-server")

@app.call_tool()
async def query_database(sql: str) -> list[TextContent]:
    # 安全检查：只允许 SELECT
    if not sql.strip().upper().startswith("SELECT"):
        return [TextContent(type="text", text="Error: 仅支持SELECT查询")]
    result = await db.execute(sql)
    return [TextContent(type="text", text=str(result))]

if __name__ == "__main__":
    app.run(transport="stdio")
```

### Step 3：在 Agent 中连接 MCP Server

```python
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

server_params = StdioServerParameters(
    command="python", args=["my_data_server.py"], env=None
)

async with stdio_client(server_params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()
        tools = await session.list_tools()
        print(f"可用工具: {[t.name for t in tools.tools]}")
        result = await session.call_tool(
            "query_database",
            arguments={"sql": "SELECT COUNT(*) FROM users"},
        )
        print(result)
```

---

## 8. MCP 的避坑指南

| 陷阱 | 问题 | 解决方案 |
|---|---|---|
| Server 性能瓶颈 | 一个 Server 被多个 Agent 同时连接，响应变慢 | 部署多个 Server 实例，负载均衡 |
| Schema 变更不同步 | 表结构变了，Server 还在暴露旧字段 | 启动时自动刷新 Schema，或监听 DDL 事件 |
| 权限粒度太粗 | 只有"读"和"写"两种权限 | 在 Server 内部实现行级/字段级权限过滤 |
| 错误信息泄露 | 返回的数据库错误含敏感信息（表名/字段名） | 错误脱敏，只返回"查询失败"，详情记 Server 本地日志 |
| 长连接超时 | SSE 长时间无通信被中间件断开 | 实现心跳机制，或改用 Streamable HTTP |
| 工具描述不清晰 | tool description 太简单，Agent 选错工具 | 遵循"5W1H"：What/When/Why/Who/Where/How |
| 版本兼容性 | 协议升级（v1.0→v1.1），旧 Server 不兼容 | 声明 protocolVersion，Client 协商兼容版本 |
| 国内网络问题 | Server 部署海外，国内访问慢 | 国内部署镜像，或改用 stdio 模式（本地进程） |

---

## 9. MCP 选型建议

| 场景 | 推荐方案 | 不推荐 |
|---|---|---|
| 工具数量 <5，团队内部使用 | Function Calling（简单直接） | MCP（过度设计） |
| 工具数量 >10，跨团队协作 | **MCP**（标准化、可复用） | 各团队各自封装 |
| 需要动态发现工具能力 | **MCP**（自动暴露 Schema） | 硬编码工具列表 |
| 安全要求高（金融/医疗） | **MCP**（Server 端隔离 + 审计） | 直接把 DB 密码给 Agent |
| 已有 LangChain/LlamaIndex 项目 | **MCP**（渐进式接入，不改现有代码） | 推倒重来 |
| 国内项目，网络敏感 | Stdio 模式 MCP（本地进程） | SSE 模式（需稳定网络） |
| 快速原型验证 | Function Calling（最快） | MCP（需额外开发 Server） |
