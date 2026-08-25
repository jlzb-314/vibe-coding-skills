# 云厂商映射表

> 本文件是 `SKILL.md` 附录 F 的展开版，提供主流云厂商的托管服务映射表。
> 用途：选型时快速确认"我想用的技术，这家云有没有托管服务"，避免自建运维负担。
> 铁律：**私有化/内网场景优先自建或离线制品，公有云场景优先托管服务。**

---

## 1. 主流云厂商速览

| 云厂商 | 一句话定位 | 适合场景 |
|---|---|---|
| AWS | 服务最全、生态最大 | 全球化、企业级 |
| Azure | 微软生态、企业集成 | .NET/Windows 企业、混合云 |
| GCP | 数据/AI 强 | 数据分析、ML、K8s |
| 阿里云 | 国内生态最全 | 国内业务、合规 |
| 腾讯云 | 微信生态/音视频强 | 社交、音视频、小程序 |

---

## 2. 托管服务映射表

> 表内为各云厂商对应服务的**通用名**（各家命名略有差异，选型时以官方最新文档为准）。

| 能力 | AWS | Azure | GCP | 阿里云 | 腾讯云 |
|---|---|---|---|---|---|
| 计算（VM） | EC2 | Virtual Machines | Compute Engine | ECS | CVM |
| 容器/K8s | EKS | AKS | GKE | ACK | TKE |
| Serverless | Lambda | Functions | Cloud Functions | 函数计算 | 云函数 |
| 对象存储 | S3 | Blob Storage | Cloud Storage | OSS | COS |
| 关系库 PG | RDS (PostgreSQL) | Database for PostgreSQL | Cloud SQL | RDS PostgreSQL | 云数据库 PostgreSQL |
| 关系库 MySQL | RDS (MySQL) | Database for MySQL | Cloud SQL | RDS MySQL | 云数据库 MySQL |
| 文档库 | DocumentDB | Cosmos DB | Firestore | MongoDB 版 | MongoDB 版 |
| 缓存 Redis | ElastiCache | Cache for Redis | Memorystore | 云数据库 Redis | 云数据库 Redis |
| 消息队列 | SQS/MSK(Kafka) | Service Bus/Event Hubs | Pub/Sub | 消息队列 RocketMQ/Kafka | CMQ/TDMQ |
| 搜索引擎 | OpenSearch Service | Azure AI Search | Vertex AI Search | Elasticsearch | Elasticsearch |
| 向量库 | OpenSearch/Bedrock | AI Search | Vertex AI Vector Search | DashVector | 向量数据库 |
| 图库 | Neptune | Cosmos DB (Gremlin) | — | 图数据库 GDB | — |
| 密钥管理 | KMS/Secrets Manager | Key Vault | Secret Manager | KMS | 密钥管理系统 |

---

## 3. 选型决策要点

1. **合规优先**：国内业务数据需境内存储 → 优先阿里云/腾讯云；
2. **生态绑定**：微软全家桶 → Azure；数据/AI 密集型 → GCP；全球化企业 → AWS；
3. **托管 vs 自建**：能用托管就用托管（省运维），但注意 vendor lock-in 与成本；
4. **私有化/内网场景**：无云可依赖，组件越少越稳（pgvector 替代独立向量库）；
5. **密钥管理**：无论选哪家云，密钥都走 KMS/Secret Manager，绝不硬编码。

---

## 4. 选型留痕

云厂商选型同样写 ADR，重点记录：
- 合规约束（数据存储地域、行业准入）；
- 成本结构（托管费用 vs 自建人力）；
- 迁移成本（vendor lock-in 程度）；
- 何时重评（业务出海、数据量跨越量级、合规政策变化）。
