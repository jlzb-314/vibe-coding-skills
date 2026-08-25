# 第五部分：工程化落地实操（从"设计图纸"到"生产环境"）

> **核心认知**：AI可以帮你生成业务代码，但AI不会替你搭建开发环境、管理数据库变更、配置部署流程、规范团队协作。工程化落地是"让代码从个人电脑走向生产环境"的必经之路，也是区分"玩具项目"和"真实产品"的分水岭。

---

## 第14章 标准目录结构与环境隔离

### 14.1 为什么"目录结构"是工程化的起点

零基础者用AI生成代码时，常见的目录结构是这样的：

```
project/
├── app.py              ← 所有后端代码塞在一个文件
├── index.html          ← 前端代码
├── style.css           ← 样式
├── script.js           ← 前端逻辑
├── database.sql        ← 建表语句
└── README.md           ← 可能都没有
```

这个结构的问题：
- **没有环境隔离**：开发配置和生产配置混在一起
- **没有模块化**：所有代码平铺，找不到该去哪改
- **没有测试位置**：测试代码放哪？不知道
- **没有构建脚本**：怎么打包、怎么部署？没有文档
- **没有依赖管理**：第三方库版本？没有记录

**标准目录结构**不是"为了好看"，而是**"为了让人（包括3个月后的你自己）能快速理解项目、定位文件、安全修改"**。

---

### 14.2 推荐目录结构（全栈项目）

```
my-project/
├── README.md                    # 项目说明（见第16.5章）
├── LICENSE                      # 开源协议（如适用）
├── .gitignore                   # Git忽略规则
├── .env.example                 # 环境变量模板（不含真实密钥）
├── docker-compose.yml           # 本地开发环境编排
├── Makefile                     # 常用命令封装
│
├── docs/                        # 项目文档
│   ├── architecture/            # 架构文档
│   │   ├── system-overview.md
│   │   └── data-model.md
│   ├── api/                     # API文档
│   │   └── openapi.yaml         # OpenAPI/Swagger规范
│   ├── adr/                     # 架构决策记录
│   │   └── 001-database-selection.md
│   └── runbook/                 # 运维手册
│       └── incident-response.md
│
├── scripts/                     # 脚本工具
│   ├── setup.sh                 # 一键初始化开发环境
│   ├── migrate.sh               # 数据库迁移脚本
│   └── backup.sh                # 数据备份脚本
│
├── backend/                     # 后端服务
│   ├── package.json             # Node.js依赖（或其他语言对应文件）
│   ├── .env.example             # 后端环境变量模板
│   ├── Dockerfile               # 后端容器化
│   ├── jest.config.js           # 测试配置
│   ├── eslint.config.js         # 代码规范
│   │
│   ├── src/
│   │   ├── config/              # 配置管理
│   │   │   ├── index.js         # 配置入口（按环境加载）
│   │   │   ├── development.js   # 开发环境配置
│   │   │   ├── production.js    # 生产环境配置
│   │   │   └── test.js          # 测试环境配置
│   │   │
│   │   ├── app.js               # 应用入口（Express/Fastify等）
│   │   ├── server.js            # 服务启动脚本
│   │   │
│   │   ├── routes/              # 路由层（API入口）
│   │   │   ├── index.js         # 路由聚合
│   │   │   ├── auth.routes.js   # 认证路由
│   │   │   ├── appointment.routes.js
│   │   │   └── payment.routes.js
│   │   │
│   │   ├── controllers/         # 控制层（处理HTTP请求/响应）
│   │   │   ├── auth.controller.js
│   │   │   ├── appointment.controller.js
│   │   │   └── payment.controller.js
│   │   │
│   │   ├── services/            # 业务逻辑层（核心业务规则）
│   │   │   ├── auth.service.js
│   │   │   ├── appointment.service.js
│   │   │   └── notification.service.js
│   │   │
│   │   ├── models/              # 数据模型层（ORM/数据库交互）
│   │   │   ├── index.js         # 模型关联定义
│   │   │   ├── user.model.js
│   │   │   ├── appointment.model.js
│   │   │   └── payment.model.js
│   │   │
│   │   ├── middleware/          # 中间件（横切关注点）
│   │   │   ├── auth.middleware.js      # JWT校验
│   │   │   ├── error.middleware.js     # 统一错误处理
│   │   │   ├── logger.middleware.js    # 请求日志
│   │   │   ├── rate-limit.middleware.js # 限流
│   │   │   └── validate.middleware.js  # 参数校验
│   │   │
│   │   ├── utils/               # 工具函数（纯函数，无副作用）
│   │   │   ├── logger.js        # 日志封装
│   │   │   ├── hash.js          # 加密工具
│   │   │   ├── date.js          # 日期处理
│   │   │   └── response.js      # 统一响应格式
│   │   │
│   │   └── jobs/                # 定时任务/后台作业
│   │       └── reminder.job.js  # 预约提醒
│   │
│   ├── tests/
│   │   ├── unit/                # 单元测试（按模块对应）
│   │   │   ├── services/
│   │   │   └── utils/
│   │   ├── integration/         # 集成测试
│   │   │   ├── auth.test.js
│   │   │   └── appointment.test.js
│   │   └── setup.js             # 测试环境初始化
│   │
│   └── migrations/              # 数据库迁移脚本（见第14.5章）
│       ├── 001_create_users.sql
│       ├── 002_create_appointments.sql
│       └── 003_add_user_index.sql
│
├── frontend/                    # 前端应用
│   ├── package.json
│   ├── .env.example
│   ├── Dockerfile
│   ├── vite.config.ts           # 构建工具配置
│   ├── tsconfig.json
│   │
│   ├── public/                  # 静态资源
│   │   └── favicon.ico
│   │
│   ├── src/
│   │   ├── main.tsx             # 应用入口
│   │   ├── App.tsx
│   │   │
│   │   ├── api/                 # API客户端封装
│   │   │   ├── client.ts        # Axios/Fetch封装（含拦截器）
│   │   │   ├── auth.api.ts
│   │   │   └── appointment.api.ts
│   │   │
│   │   ├── components/          # 通用组件（原子/分子级）
│   │   │   ├── Button/
│   │   │   ├── Input/
│   │   │   └── Modal/
│   │   │
│   │   ├── pages/               # 页面级组件
│   │   │   ├── Home/
│   │   │   ├── Login/
│   │   │   ├── Register/
│   │   │   ├── AppointmentCreate/
│   │   │   └── AppointmentList/
│   │   │
│   │   ├── hooks/               # 自定义React Hooks
│   │   │   ├── useAuth.ts
│   │   │   └── useAppointment.ts
│   │   │
│   │   ├── stores/              # 状态管理
│   │   │   └── auth.store.ts
│   │   │
│   │   ├── types/               # TypeScript类型定义
│   │   │   ├── api.types.ts
│   │   │   └── model.types.ts
│   │   │
│   │   └── utils/               # 前端工具函数
│   │       ├── format.ts        # 日期/金额格式化
│   │       └── validator.ts     # 表单校验
│   │
│   └── tests/
│       ├── unit/
│       └── e2e/
│           └── appointment.spec.ts
│
└── infra/                       # 基础设施配置
    ├── docker/
    │   ├── nginx.conf           # Nginx反向代理配置
    │   └── postgres.conf        # 数据库配置
    ├── k8s/                     # Kubernetes配置（如需要）
    └── terraform/               # 基础设施即代码（如需要）
```

> **关键原则**：目录结构反映**架构分层**。`routes` → `controllers` → `services` → `models` 的依赖方向是单向的，上层可以调用下层，下层不能调用上层。

---

### 14.3 环境隔离：开发/测试/生产

#### 为什么必须隔离

```markdown
## 环境隔离的核心原因

□ 配置不同
  → 开发环境：数据库在本地Docker，日志级别DEBUG
  → 测试环境：数据库在内存/测试实例，使用Mock外部服务
  → 生产环境：数据库在云RDS，日志级别WARN，开启监控

□ 数据隔离
  → 开发环境可以随便删数据、造测试数据
  → 生产环境的数据是真实的、敏感的、不能丢的

□ 风险隔离
  → 开发环境的bug只影响你自己
  → 生产环境的bug影响真实用户和收入

□ 行为差异
  → 开发环境：发送短信打印到控制台
  → 生产环境：真实调用短信API
  → 如果不隔离，开发时可能误发真实短信
```

#### 环境配置管理

```javascript
// backend/src/config/index.js
const env = process.env.NODE_ENV || 'development';

const configs = {
    development: {
        port: 3000,
        database: {
            host: 'localhost',
            port: 5432,
            name: 'appointment_dev'
        },
        redis: {
            host: 'localhost',
            port: 6379
        },
        logLevel: 'debug',
        smsProvider: {
            enabled: false,           // 开发环境不发真实短信
            mock: true                // 打印到控制台
        },
        paymentProvider: {
            enabled: true,
            sandbox: true             // 使用沙箱环境
        }
    },

    test: {
        port: 3001,
        database: {
            host: 'localhost',
            port: 5432,
            name: 'appointment_test'
        },
        logLevel: 'error',           // 测试环境只打错误日志，减少噪音
        smsProvider: { mock: true },
        paymentProvider: { mock: true }
    },

    production: {
        port: process.env.PORT || 80,
        database: {
            host: process.env.DB_HOST,      // 从环境变量读取，不硬编码
            port: process.env.DB_PORT || 5432,
            name: process.env.DB_NAME,
            user: process.env.DB_USER,
            password: process.env.DB_PASSWORD,
            ssl: { rejectUnauthorized: false }  // 生产环境必须SSL
        },
        redis: {
            host: process.env.REDIS_HOST,
            port: process.env.REDIS_PORT || 6379,
            password: process.env.REDIS_PASSWORD
        },
        logLevel: 'warn',
        smsProvider: {
            enabled: true,
            mock: false,
            apiKey: process.env.SMS_API_KEY,    // 密钥从环境变量读取
            apiSecret: process.env.SMS_API_SECRET
        },
        paymentProvider: {
            enabled: true,
            sandbox: false,
            appId: process.env.WECHAT_PAY_APPID,
            mchId: process.env.WECHAT_PAY_MCHID,
            apiKey: process.env.WECHAT_PAY_APIKEY
        },
        sentry: {
            dsn: process.env.SENTRY_DSN         // 错误监控
        }
    }
};

module.exports = configs[env];
```

#### 环境变量管理规范

```markdown
## .env.example（模板文件，提交到Git）

# 应用基础配置
NODE_ENV=development
PORT=3000

# 数据库
DB_HOST=localhost
DB_PORT=5432
DB_NAME=appointment_dev
DB_USER=postgres
DB_PASSWORD=your_password

# Redis
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_PASSWORD=

# 外部服务（开发环境可留空，使用Mock）
SMS_API_KEY=
SMS_API_SECRET=
WECHAT_PAY_APPID=
WECHAT_PAY_MCHID=
WECHAT_PAY_APIKEY=

# 监控
SENTRY_DSN=

## .env（真实文件，不提交到Git，加入.gitignore）

# 本地开发时复制 .env.example 为 .env，填入真实值
# 生产环境由部署平台（如Docker/K8s/云函数）注入
```

---

### 14.4 用AI辅助生成项目脚手架

#### Prompt模板：项目初始化

```markdown
## 角色：全栈项目脚手架生成器

## 背景
我需要初始化一个【在线预约平台】的全栈项目。

## 技术栈
- 后端：Node.js + Express + TypeScript + Prisma ORM + PostgreSQL
- 前端：React + TypeScript + Vite + TailwindCSS
- 部署：Docker + Docker Compose

## 任务
请帮我生成完整的项目脚手架，包括：

1. **目录结构**：按照第14章推荐的标准目录结构创建所有目录和空文件
2. **配置文件**：
   - package.json（前后端各一个，包含常用scripts）
   - tsconfig.json（前后端各一个）
   - .gitignore（根目录+前后端各一个）
   - .env.example（前后端各一个）
   - docker-compose.yml（包含Postgres、Redis、后端、前端服务）
3. **后端基础代码**：
   - 应用入口（Express实例配置、中间件挂载）
   - 统一错误处理中间件
   - 请求日志中间件
   - 环境配置加载模块
   - 数据库连接模块（Prisma Client封装）
4. **前端基础代码**：
   - 应用入口（React根组件）
   - API客户端封装（Axios实例，含请求拦截器加Token、响应拦截器统一错误处理）
   - 路由配置（React Router）
5. **文档模板**：
   - README.md（含安装、运行、部署说明）
   - docs/adr/001-technology-stack.md（技术选型ADR模板）

## 约束
- 代码必须遵循标准工程规范（错误处理、日志、配置外置）
- 不要生成业务逻辑代码（如注册、预约），只生成脚手架
- 所有配置必须支持环境变量覆盖
- 必须包含开发环境（docker-compose up 一键启动）
```

#### AI生成后，你必须人工检查的点

- [ ] **目录结构是否符合你的项目规模？** AI可能生成过于复杂的目录（如k8s/、terraform/）——MVP阶段不需要就删掉
- [ ] **环境变量是否完整？** 对照你的技术选型，检查是否遗漏了某些服务的配置项
- [ ] **Docker配置是否正确？** 端口映射、数据卷挂载、网络配置是否合理
- [ ] **Gitignore是否遗漏？** 确保.env、node_modules、日志文件、构建产物都在忽略列表中
- [ ] **依赖版本是否锁定？** AI可能生成不带版本号或带latest的依赖——生产环境必须锁定版本

---

## 第14.5章 数据库Schema变更管理（Migration）

### 14.5.1 为什么不能直接改生产数据库

这是零基础者最容易犯的错误：

```sql
-- ❌ 错误做法：直接在生产数据库执行
ALTER TABLE appointments ADD COLUMN cancel_reason VARCHAR(500);

-- 问题：
-- 1. 如果appointments表有1000万条记录，这个操作会锁表数分钟，期间所有查询阻塞
-- 2. 如果新加的字段有NOT NULL约束但没有默认值，已有数据会失败
-- 3. 如果改错了，怎么回滚？没有记录，不知道之前是什么状态
-- 4. 其他开发者怎么知道数据库结构变了？他们的本地数据库还是旧的
-- 5. CI/CD流水线怎么自动执行这个变更？
```

**数据库Migration** 就是解决这些问题的方案：
- **版本化**：每个变更都是一个脚本，有编号、有记录、可追踪
- **可回滚**：每个变更都有对应的"回滚脚本"，改错了能恢复
- **可自动化**：CI/CD流水线可以自动执行Migration
- **团队协作**：所有开发者共享同一套变更脚本，本地数据库保持同步

---

### 14.5.2 Migration脚本的管理规范

#### 命名规范

```
migrations/
├── 001_create_users_table.sql           # 创建表
├── 002_create_appointments_table.sql    # 创建表
├── 003_add_user_email_index.sql         # 加索引
├── 004_add_appointment_status_enum.sql  # 改字段类型
├── 005_add_payment_table.sql            # 创建表
└── 006_add_appointment_cancel_reason.sql # 加字段

命名规则：{序号}_{动作}_{对象}.sql
- 序号：3位数字，不足补零，必须递增且唯一
- 动作：create/add/modify/remove/rename
- 对象：表名或字段名
```

#### 每个Migration文件的结构

```sql
-- migrations/006_add_appointment_cancel_reason.sql

-- ============================================
-- UP：执行变更
-- ============================================
-- 说明：为appointments表增加cancel_reason字段，用于记录取消原因
-- 作者：张三
-- 日期：2026-08-21
-- 关联需求：US-045 用户取消预约需填写原因

ALTER TABLE appointments 
ADD COLUMN cancel_reason VARCHAR(500) NULL;  -- 注意：新字段先允许NULL，后续再改

-- 如果需要填充默认值，单独执行UPDATE（避免锁表时间过长）
-- UPDATE appointments SET cancel_reason = '' WHERE status = 'cancelled';

-- 添加注释（PostgreSQL）
COMMENT ON COLUMN appointments.cancel_reason IS '预约取消原因，用户填写';

-- ============================================
-- DOWN：回滚变更
-- ============================================
-- 注意：回滚脚本必须和UP脚本一一对应，能恢复到变更前的状态

-- ALTER TABLE appointments DROP COLUMN cancel_reason;
```

> **关键原则**：每个Migration必须包含UP（执行）和DOWN（回滚）两部分。DOWN脚本虽然在生产环境很少执行，但在开发环境调试、测试环境重置时非常有用。

---

### 14.5.3 向前兼容与向后兼容

当你修改数据库结构时，必须考虑**"应用代码和数据库结构不同步"**的情况：

```
场景：你修改了数据库结构，但应用代码还没全部更新

时间线：
T0: 应用代码v1.0 + 数据库v1.0  ← 正常运行
    │
T1: 执行Migration，数据库升级到v1.1
    │
T2: 应用代码v1.0 + 数据库v1.1  ← 危险！代码可能不兼容新结构
    │
T3: 应用代码升级到v1.1
    │
T4: 应用代码v1.1 + 数据库v1.1  ← 正常运行
```

在T2时刻，如果你的代码还在读旧字段、写旧字段，就会报错。这就是**兼容性问题**。

#### 安全变更顺序

```markdown
## 安全的数据库变更策略

### 1. 加字段（最安全）
□ 先加字段，允许NULL或有默认值
  → 旧代码不感知新字段，继续正常运行
  → 新代码可以读写新字段

□ 等所有代码都升级后，再改约束（如改为NOT NULL）
  → 这是第二次Migration

### 2. 改字段（需要谨慎）
□ 不要直接ALTER COLUMN改类型/长度
  → 风险：旧代码可能写入不符合新规则的数据

□ 正确做法：
  1. 加一个新字段（新规则）
  2. 双写：新代码同时写入旧字段和新字段
  3. 数据迁移：把旧字段数据迁移到新字段
  4. 切换读：代码开始从新字段读取
  5. 删除旧字段（等稳定后再执行）

### 3. 删字段（最危险）
□ 永远不要直接删字段

□ 正确做法：
  1. 先在代码中停止使用该字段（确保没有读写）
  2. 部署新代码
  3. 观察一段时间，确认无误
  4. 再执行Migration删除字段

### 4. 加索引（注意锁表）
□ 小表（<10万条）：直接CREATE INDEX

□ 大表（>100万条）：使用CONCURRENTLY（PostgreSQL）或pt-online-schema-change（MySQL）
  → 避免锁表导致查询阻塞

### 5. 删索引（安全）
□ 直接DROP INDEX即可
  → 但先确认没有查询在使用该索引（通过查询日志分析）
```

---

### 14.5.4 大数据量表的结构变更：零停机迁移

当表数据量很大时（百万级以上），普通的ALTER TABLE会锁表，导致服务不可用。

#### 方案：在线Schema变更

```sql
-- PostgreSQL: 使用CONCURRENTLY创建索引（不锁表）
CREATE INDEX CONCURRENTLY idx_appointments_provider_date 
ON appointments(provider_id, date);

-- 注意：CONCURRENTLY不能在事务块中执行
-- 注意：CONCURRENTLY会花费更多时间，但不会阻塞读写

-- MySQL: 使用pt-online-schema-change工具
-- pt-online-schema-change --   --alter "ADD COLUMN cancel_reason VARCHAR(500)" --   --execute --   D=appointment_db,t=appointments
```

#### 方案：影子表（Shadow Table）

```sql
-- 适用于复杂的表结构变更（如拆分字段、改主键类型）

-- 步骤1：创建新表（新结构）
CREATE TABLE appointments_v2 (
    id UUID PRIMARY KEY,           -- 从SERIAL改为UUID
    provider_id UUID NOT NULL,
    customer_id UUID NOT NULL,
    service_type_id UUID NOT NULL,
    date DATE NOT NULL,
    time_slot VARCHAR(20) NOT NULL,
    status appointment_status NOT NULL,
    cancel_reason VARCHAR(500),    -- 新字段
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- 步骤2：创建触发器，让旧表的写入同步到新表
CREATE OR REPLACE FUNCTION sync_appointments_v2()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO appointments_v2 (id, provider_id, customer_id, ...)
    VALUES (gen_random_uuid(), NEW.provider_id, NEW.customer_id, ...);
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER appointments_sync_trigger
AFTER INSERT ON appointments
FOR EACH ROW EXECUTE FUNCTION sync_appointments_v2();

-- 步骤3：批量迁移历史数据（分批进行，避免锁表）
-- 使用脚本分批INSERT INTO appointments_v2 SELECT ... LIMIT 1000 OFFSET ...

-- 步骤4：切换应用到新表
-- 修改代码，读写appointments_v2

-- 步骤5：验证无误后，删除旧表和触发器（几天后）
-- DROP TABLE appointments;
-- DROP TRIGGER appointments_sync_trigger;
```

> **关键原则**：大数据量表的变更必须**"先双写、后切换、再删除"**，永远不要直接改生产表结构。

---

### 14.5.5 用AI辅助生成Migration

#### Prompt模板：Migration生成

```markdown
## 角色：数据库迁移工程师

## 背景
我需要为【在线预约平台】的数据库变更生成Migration脚本。

## 当前数据库状态
[粘贴当前的ER图或表结构]

## 变更需求
1. 为appointments表增加cancel_reason字段（VARCHAR(500)，可选）
2. 为appointments表的provider_id+date字段增加联合索引
3. 将users表的phone字段从VARCHAR(20)改为VARCHAR(50)（支持国际号码）

## 已知约束
- 数据库：PostgreSQL 15
- appointments表当前约50万条记录
- users表当前约10万条记录
- 系统需要7x24小时运行，不能长时间锁表

## 任务
请为每个变更生成Migration脚本，要求：

1. 每个变更一个独立的Migration文件
2. 文件命名遵循规范：{序号}_{动作}_{对象}.sql
3. 每个文件包含UP和DOWN两部分
4. 包含注释说明：变更目的、作者、日期、关联需求
5. 对于可能锁表的操作，提供替代方案（如CONCURRENTLY）
6. 标注兼容性风险（向前兼容/向后兼容）

## 输出格式
每个Migration文件一个代码块，包含文件名和完整SQL内容。
```

#### AI生成后，你必须人工检查的点

- [ ] **是否考虑了锁表风险？** AI可能直接生成`CREATE INDEX`而不是`CREATE INDEX CONCURRENTLY`
- [ ] **默认值是否合理？** 新增NOT NULL字段时，AI可能遗漏DEFAULT值，导致已有数据插入失败
- [ ] **回滚脚本是否完整？** AI可能生成UP很详细，但DOWN只是注释掉的`-- DROP...`——确保DOWN真的能回滚
- [ ] **外键约束是否处理？** 删表/改字段时，如果有外键引用，需要先删外键或处理引用
- [ ] **数据迁移脚本是否独立？** 大数据量迁移应该单独写脚本，不要在Migration里做全表UPDATE

---

## 第15章 部署流水线与回滚策略

### 15.1 为什么"能手动部署"不等于"会部署"

很多零基础者的部署流程是这样的：

```bash
# ❌ 错误的手动部署流程
ssh root@my-server
# 输入密码（明文传输，不安全）
cd /var/www/app
git pull origin main
npm install
# 发现依赖安装失败
# 手动修修修
node server.js &
# 退出SSH，祈祷服务还在运行
```

**问题**：
- 没有版本控制：不知道部署的是哪个版本
- 没有自动化：每次都要手动操作，容易出错
- 没有健康检查：服务是否启动成功？不知道
- 没有回滚：如果新版本有问题，怎么回到旧版本？
- 没有日志收集：服务挂了，日志在哪？

**部署流水线（Deployment Pipeline）** 的核心目标是：**让部署变得可重复、可验证、可回滚**。

---

### 15.2 最小可用的部署流水线（MVP阶段）

对于个人项目或小团队，不需要复杂的CI/CD平台。以下是一个**最小可用但足够安全**的部署流水线：

```
开发者提交代码
    │
    ▼
GitHub/GitLab 触发 Webhook
    │
    ▼
CI服务器（GitHub Actions / 自建Runner）
    │
    ├──→ 拉取代码
    ├──→ 安装依赖
    ├──→ 运行单元测试
    ├──→ 运行集成测试
    ├──→ 构建Docker镜像
    ├──→ 推送镜像到镜像仓库
    │
    ▼
部署到Staging环境（预发布）
    │
    ├──→ 运行数据库Migration
    ├──→ 启动新容器
    ├──→ 健康检查（HTTP 200？）
    ├──→ 运行E2E测试
    │
    ▼ 手动确认
部署到Production环境（生产）
    │
    ├──→ 运行数据库Migration
    ├──→ 蓝绿部署 / 滚动更新
    ├──→ 健康检查
    ├──→ 监控观察（5分钟）
    │
    ▼ 发现问题？
    ├─ 是 → 自动回滚到上一版本
    └─ 否 → 部署完成
```

---

### 15.3 GitHub Actions 配置示例

```yaml
# .github/workflows/deploy.yml

name: Deploy Pipeline

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest

    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_PASSWORD: test
          POSTGRES_DB: appointment_test
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 5432:5432

      redis:
        image: redis:7
        ports:
          - 6379:6379

    steps:
      - uses: actions/checkout@v4

      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'

      - name: Install dependencies
        run: npm ci  # 使用ci而不是install，确保锁定版本

      - name: Run linter
        run: npm run lint

      - name: Run unit tests
        run: npm run test:unit
        env:
          NODE_ENV: test
          DB_HOST: localhost
          DB_PORT: 5432
          DB_NAME: appointment_test
          DB_PASSWORD: test

      - name: Run integration tests
        run: npm run test:integration
        env:
          NODE_ENV: test
          DB_HOST: localhost
          DB_PORT: 5432
          DB_NAME: appointment_test
          DB_PASSWORD: test
          REDIS_HOST: localhost
          REDIS_PORT: 6379

  build:
    needs: test  # 测试通过后才构建
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v4

      - name: Build Docker image
        run: |
          docker build -t appointment-api:${{ github.sha }} .
          docker tag appointment-api:${{ github.sha }} appointment-api:latest

      - name: Push to registry
        run: |
          echo ${{ secrets.DOCKER_PASSWORD }} | docker login -u ${{ secrets.DOCKER_USERNAME }} --password-stdin
          docker push appointment-api:${{ github.sha }}
          docker push appointment-api:latest

  deploy-staging:
    needs: build
    runs-on: ubuntu-latest
    environment: staging  # 需要手动审批（可选）

    steps:
      - uses: actions/checkout@v4

      - name: Deploy to staging
        run: |
          ssh ${{ secrets.STAGING_SSH }} "
            cd /opt/appointment &&
            docker pull appointment-api:${{ github.sha }} &&
            docker-compose -f docker-compose.staging.yml up -d api &&
            docker-compose exec api npm run migrate:up &&
            sleep 5 &&
            curl -f http://localhost:3000/health || exit 1
          "

  deploy-production:
    needs: deploy-staging
    runs-on: ubuntu-latest
    environment: production  # 必须手动审批

    steps:
      - uses: actions/checkout@v4

      - name: Deploy to production (Blue-Green)
        run: |
          ssh ${{ secrets.PROD_SSH }} "
            cd /opt/appointment &&
            # 拉取新镜像
            docker pull appointment-api:${{ github.sha }} &&

            # 运行数据库迁移（先执行，再切换流量）
            docker-compose -f docker-compose.prod.yml run --rm api npm run migrate:up &&

            # 启动新版本（Green）
            docker-compose -f docker-compose.prod.yml up -d api-green &&
            sleep 10 &&

            # 健康检查
            curl -f http://localhost:3001/health || exit 1 &&

            # 切换流量到Green（修改Nginx upstream）
            cp nginx.green.conf nginx.conf &&
            nginx -s reload &&

            # 观察5分钟
            sleep 300 &&
            curl -f http://localhost/health || (
              # 回滚：切回Blue
              cp nginx.blue.conf nginx.conf &&
              nginx -s reload &&
              exit 1
            ) &&

            # 停止旧版本（Blue）
            docker-compose -f docker-compose.prod.yml stop api-blue
          "
```

---

### 15.4 回滚策略：当部署出错时怎么办

#### 回滚的三种场景

| 场景 | 回滚对象 | 方法 | 耗时 |
|-----|---------|------|------|
| **代码回滚** | 应用代码 | 重新部署上一版本的Docker镜像 | 1-5分钟 |
| **配置回滚** | 环境变量/配置 | 恢复上一版本的配置文件 | 秒级 |
| **数据库回滚** | 数据库结构 | 执行DOWN Migration | 取决于数据量 |

#### 代码回滚（最常用）

```bash
# 使用Git回滚到上一版本
git log --oneline -5  # 查看最近5个提交
# 输出：
# abc1234 (HEAD -> main) feat: add cancel reason
# def5678 fix: payment timeout handling
# ghi9012 (tag: v1.2.0) release: v1.2.0
# jkl3456 feat: email notification

# 方式1：回滚到上一个tag（推荐）
git checkout v1.2.0
docker build -t appointment-api:rollback .
docker-compose up -d api

# 方式2：revert特定提交（保留历史）
git revert abc1234 --no-edit  # 自动创建一个新提交，撤销abc1234的变更
git push origin main
# CI/CD会自动部署新版本（即回滚后的版本）
```

#### 数据库回滚（最危险，最少用）

```bash
# ⚠️ 警告：数据库回滚可能导致数据丢失！
# 只有在"新Migration没有写入新数据"时才能安全回滚

# 查看Migration历史
npm run migrate:status
# 输出：
# 006_add_appointment_cancel_reason  [UP]
# 005_add_payment_table              [UP]
# 004_add_appointment_status_enum    [UP]

# 回滚最后一个Migration
npm run migrate:down  # 执行006的DOWN脚本

# 如果需要回滚多个
npm run migrate:down
npm run migrate:down
```

> **关键原则**：数据库回滚是"最后手段"。更好的做法是**"代码回滚 + 数据库保持新结构（但代码不读写新字段）"**。这样即使新字段空着，也不会影响旧代码运行。

#### 蓝绿部署（零停机回滚）

```
当前状态：
┌─────────┐     ┌─────────┐
│  Nginx  │────→│  Blue   │  ← 当前运行版本v1.2.0
│ (流量入口)│     │ (v1.2.0)│
└─────────┘     └─────────┘

部署新版本：
┌─────────┐     ┌─────────┐
│  Nginx  │────→│  Blue   │  ← 继续服务
│ (流量入口)│     │ (v1.2.0)│
└─────────┘     └─────────┘
                      │
                      ▼
                ┌─────────┐
                │  Green  │  ← 启动新版本v1.3.0
                │ (v1.3.0)│     但不接收流量
                └─────────┘

健康检查通过后切换流量：
┌─────────┐     ┌─────────┐
│  Nginx  │────→│  Blue   │  ← 停止接收流量，但不停止
│ (流量入口)│     │ (v1.2.0)│
└─────────┘     └─────────┘
                      │
                      ▼
                ┌─────────┐
                │  Green  │  ← 接收所有流量
                │ (v1.3.0)│
                └─────────┘

如果发现问题，秒级回滚：
┌─────────┐     ┌─────────┐
│  Nginx  │────→│  Blue   │  ← 切回流量
│ (流量入口)│     │ (v1.2.0)│
└─────────┘     └─────────┘
                      │
                      ▼
                ┌─────────┐
                │  Green  │  ← 停止
                │ (v1.3.0)│
                └─────────┘
```

---

### 15.5 用AI辅助生成部署配置

#### Prompt模板：部署流水线生成

```markdown
## 角色：DevOps工程师

## 背景
我需要为一个【在线预约平台】配置部署流水线。

## 技术栈
- 后端：Node.js + Express，Docker化
- 前端：React + Vite，Docker化
- 数据库：PostgreSQL 15（云RDS）
- 缓存：Redis（云托管）
- 部署目标：单台云服务器（Ubuntu 22.04）+ Nginx反向代理

## 当前部署方式（手动，有问题）
1. SSH登录服务器
2. git pull
3. npm install
4. pm2 restart

## 目标
1. 实现自动化部署（GitHub Actions）
2. 实现蓝绿部署（零停机）
3. 实现自动回滚（健康检查失败时）
4. 实现数据库Migration自动执行
5. 实现部署通知（成功/失败发送到钉钉/邮件）

## 任务
请帮我生成完整的部署配置，包括：
1. GitHub Actions工作流文件（.github/workflows/deploy.yml）
2. Docker Compose配置（docker-compose.yml + docker-compose.prod.yml）
3. Nginx配置（nginx.conf + 蓝绿切换脚本）
4. 健康检查端点（/health）的代码示例
5. 部署脚本（deploy.sh）
6. 回滚脚本（rollback.sh）

## 约束
- 必须包含环境变量的安全管理（不泄露密钥）
- 必须包含数据库Migration的"先执行、后切换流量"顺序
- 必须包含健康检查失败时的自动回滚逻辑
- 必须考虑单服务器资源限制（不能同时跑两个完整实例）
```

#### AI生成后，你必须人工检查的点

- [ ] **密钥管理是否安全？** 检查是否有硬编码的密码、API Key——所有密钥必须通过GitHub Secrets或环境变量注入
- [ ] **健康检查是否可靠？** 健康检查不能只是"返回200"，应该检查数据库连接、关键依赖是否可用
- [ ] **回滚逻辑是否完整？** AI可能只写了"如果失败则回滚"，但没有写具体怎么回滚——确保有明确的回滚步骤
- [ ] **资源限制是否考虑？** 单服务器蓝绿部署需要足够内存——AI可能忽略这一点
- [ ] **通知配置是否可配？** 钉钉Webhook、邮件服务器配置应该从环境变量读取

---

## 第16章 Git分支管理与协作规范

### 16.1 为什么即使是单人开发也需要分支规范

很多零基础者的Git使用是这样的：

```bash
# ❌ 错误的Git使用方式
git init
git add .
git commit -m "init"
# 写了一些代码
git add .
git commit -m "update"
# 又写了一些代码
git add .
git commit -m "fix"
# 发现之前改错了，想回退，但commit message都是"update"，不知道哪个是哪个
```

**问题**：
- 没有分支：所有代码都在main上，改坏了没有退路
- commit message无意义："update""fix""修改"——3个月后你完全不知道这些提交做了什么
- 没有代码审查：AI生成的代码直接提交，没有检查
- 没有版本标签：不知道哪个commit对应线上版本

---

### 16.2 推荐分支模型（简化版Git Flow）

对于个人项目或小团队，不需要完整的Git Flow，但需要以下分支：

```
main                    # 生产分支，永远可部署
  │
  ├── develop           # 开发分支，每日构建从这里打
  │     │
  │     ├── feature/register      # 功能分支：用户注册
  │     │     → 开发完成 → PR → Code Review → 合并到develop
  │     │
  │     ├── feature/appointment   # 功能分支：预约提交
  │     │     → 开发完成 → PR → Code Review → 合并到develop
  │     │
  │     └── feature/payment       # 功能分支：支付
  │           → 开发完成 → PR → Code Review → 合并到develop
  │
  └── hotfix/fix-login-bug      # 热修复分支：紧急修复线上bug
        → 从main切出 → 修复 → PR → 合并到main + develop
```

#### 分支命名规范

```markdown
## 分支命名规则

feature/{功能描述}       # 新功能
  例：feature/user-registration
  例：feature/appointment-cancel

bugfix/{bug描述}         # Bug修复（非紧急）
  例：bugfix/login-error-message
  例：bugfix/payment-timeout

hotfix/{问题描述}        # 紧急线上修复
  例：hotfix/fix-database-connection
  例：hotfix/security-patch-sql-injection

refactor/{重构描述}      # 代码重构（无功能变更）
  例：refactor/extract-validation-middleware

docs/{文档描述}          # 文档更新
  例：docs/update-api-documentation
```

---

### 16.3 Commit Message 规范

好的commit message是"项目历史"，坏的commit message是"垃圾堆"。

#### Conventional Commits 规范

```markdown
## 格式：<type>(<scope>): <subject>

## type（必须）
feat:     新功能
fix:      Bug修复
docs:     文档更新
style:    代码格式（不影响功能，如空格、分号）
refactor: 代码重构（既不是feat也不是fix）
test:     测试相关
chore:    构建过程/辅助工具/依赖更新
perf:     性能优化
ci:       CI/CD配置

## scope（可选）
表示影响的模块，如：auth, appointment, payment, api, ui

## subject（必须）
- 使用祈使句，现在时（"Add"而不是"Added"）
- 首字母小写
- 不加句号
- 不超过50个字符

## 示例
feat(auth): add JWT refresh token mechanism
fix(appointment): resolve race condition in slot booking
docs(api): update appointment endpoint parameters
refactor(payment): extract payment gateway adapter
test(auth): add unit tests for password validation
chore(deps): upgrade express to v4.19
```

#### Commit Message 模板

```bash
# 配置Git使用模板
git config --global commit.template ~/.gitmessage

# ~/.gitmessage 内容：
# <type>(<scope>): <subject>
#
# <body>
# - 为什么做这个变更？
# - 解决了什么问题？
# - 有什么副作用？
#
# <footer>
# - 关联的Issue：Closes #123
# - 破坏性变更：BREAKING CHANGE: 接口返回格式从XML改为JSON
```

---

### 16.4 Pull Request（合并请求）规范

即使是单人项目，也建议用PR（或Merge Request）来合并代码——这强迫你做**最后一次审查**。

#### PR模板

```markdown
<!-- .github/pull_request_template.md -->

## 变更类型
- [ ] 新功能（feat）
- [ ] Bug修复（fix）
- [ ] 文档更新（docs）
- [ ] 代码重构（refactor）
- [ ] 性能优化（perf）
- [ ] 测试相关（test）
- [ ] 其他（chore）

## 变更描述
<!-- 一句话描述这个PR做了什么 -->

## 关联需求
<!-- 关联的用户故事或Issue -->
Fixes #123
Relates to US-045

## 测试情况
- [ ] 本地测试通过
- [ ] 单元测试通过
- [ ] 集成测试通过
- [ ] 手动验证通过（描述验证步骤）

## 检查清单
- [ ] 代码遵循项目规范（lint通过）
- [ ] 没有console.log/debugger残留
- [ ] 敏感信息没有硬编码
- [ ] 文档已同步更新
- [ ] 数据库Migration已包含（如需要）

## 截图（如适用）
<!-- UI变更时提供截图 -->

## 部署注意
<!-- 上线前需要特别处理的事项 -->
- [ ] 需要执行数据库Migration
- [ ] 需要更新环境变量
- [ ] 需要通知其他团队成员
```

---

### 16.5 用AI辅助生成Git工作流

#### Prompt模板：Git工作流配置

```markdown
## 角色：Git工作流工程师

## 背景
我需要为一个【在线预约平台】配置Git工作流。

## 团队情况
- 开发者：1人（你自己）
- 仓库：GitHub
- 部署：GitHub Actions自动部署到云服务器

## 任务
请帮我生成完整的Git工作流配置，包括：

1. **分支保护规则**（GitHub设置说明）
   - main分支：禁止直接推送，必须通过PR合并
   - develop分支：禁止直接推送，必须通过PR合并
   - PR必须通过CI检查才能合并

2. **PR模板**（.github/pull_request_template.md）

3. **Commit Message规范说明**（CONTRIBUTING.md中的相关章节）

4. **GitHub Actions工作流**
   - 提交到feature分支时：运行lint + 单元测试
   - 提交PR到develop时：运行全部测试 + 构建检查
   - 合并到develop时：自动部署到Staging
   - 合并到main时：自动部署到Production（需要手动审批）

5. **版本标签策略**
   - 什么时候打tag？
   - tag命名规范（Semantic Versioning）
   - 如何生成CHANGELOG？

## 约束
- 虽然是单人项目，但规范必须像团队项目一样严格
- 必须包含"如何回滚到上一个版本"的操作说明
- 必须包含"如何在开发过程中安全地实验新功能"的说明（feature分支的使用）
```

---

## 第16.5章 文档工程——代码之外的工程资产

### 16.5.1 为什么"文档"是工程化最容易被忽视的一环

代码是写给机器执行的，文档是写给人看的。在Vibe Coding时代，文档的重要性被进一步放大：

- **AI生成的代码需要解释**：3个月后，你看着AI生成的200行函数，如果没有文档，你可能比看别人的代码还懵
- **团队协作需要共识**：即使是单人项目，"现在的你"和"3个月后的你"也是两个人
- **运维需要操作手册**：上线后出了问题，值班人员（可能就是你自己）需要知道怎么排查
- **交接需要上下文**：如果有一天你要把项目交给别人，文档是唯一的知识传递载体

---

### 16.5.2 README驱动开发

README不是项目完成后再写的"说明书"，而是**项目开始时就应该存在的"设计文档"**。

#### README的标准结构

```markdown
# 在线预约平台

> 一句话描述项目：一个面向家政服务行业的在线预约与管理系统。

## 🚀 快速开始（5分钟跑起来）

### 前置要求
- Docker 20.10+
- Docker Compose 2.0+
- Node.js 20+（如不使用Docker）

### 一键启动
```bash
git clone https://github.com/yourname/appointment-platform.git
cd appointment-platform
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env
docker-compose up -d
# 访问 http://localhost:3000
```

## 📋 项目介绍

### 背景
[为什么要做这个项目？解决了什么问题？目标用户是谁？]

### 核心功能
- [x] 用户注册与认证（邮箱+密码+邮件验证）
- [x] 服务类型浏览与搜索
- [x] 在线预约（选择日期/时间段/填写信息）
- [x] 支付集成（微信支付）
- [x] 预约状态管理（待确认/已确认/已完成/已取消）
- [x] 通知服务（短信+邮件）
- [ ] 服务提供者管理后台（开发中）
- [ ] 数据分析报表（规划中）

### 技术栈
| 层级 | 技术 | 版本 |
|-----|------|------|
| 前端 | React + TypeScript + Vite + TailwindCSS | React 18 |
| 后端 | Node.js + Express + TypeScript | Node 20 |
| ORM | Prisma | 5.x |
| 数据库 | PostgreSQL | 15 |
| 缓存 | Redis | 7 |
| 部署 | Docker + Docker Compose | — |

## 🏗️ 架构概览

### 系统架构图
[插入架构图，或用Mermaid语法描述]

```mermaid
graph LR
    A[用户浏览器] --> B[Nginx]
    B --> C[React前端]
    B --> D[Express后端]
    D --> E[(PostgreSQL)]
    D --> F[(Redis)]
    D --> G[微信支付API]
    D --> H[短信服务API]
```

### 数据模型
[插入ER图，或链接到docs/data-model.md]

## 📁 目录结构
[简要说明主要目录的用途]

## 🔧 开发指南

### 本地开发（不使用Docker）
```bash
# 后端
cd backend
npm install
npm run dev  # 启动开发服务器，带热重载

# 前端
cd frontend
npm install
npm run dev  # 启动开发服务器
```

### 运行测试
```bash
# 单元测试
npm run test:unit

# 集成测试
npm run test:integration

# E2E测试
npm run test:e2e
```

### 代码规范
```bash
# 运行代码检查
npm run lint

# 自动修复
npm run lint:fix
```

## 🗃️ 数据库

### Migration
```bash
# 执行Migration
npm run migrate:up

# 回滚Migration
npm run migrate:down

# 查看Migration状态
npm run migrate:status
```

### 数据种子（开发环境）
```bash
npm run seed  # 填充测试数据
```

## 🚀 部署

### 环境要求
- Ubuntu 22.04 LTS
- Docker 20.10+
- 4GB RAM / 2核 CPU（最低配置）

### 部署步骤
[链接到docs/deployment.md]

### 环境变量
[链接到docs/environment-variables.md，或列出关键变量]

## 📚 文档索引

| 文档 | 说明 |
|-----|------|
| [docs/architecture/system-overview.md](docs/architecture/system-overview.md) | 系统架构设计 |
| [docs/architecture/data-model.md](docs/architecture/data-model.md) | 数据模型文档 |
| [docs/api/openapi.yaml](docs/api/openapi.yaml) | API接口规范 |
| [docs/adr/](docs/adr/) | 架构决策记录 |
| [docs/runbook/incident-response.md](docs/runbook/incident-response.md) | 故障响应手册 |

## 🤝 贡献指南
[如何提交PR、Commit Message规范、Code Review流程]

## 📄 许可证
MIT License
```

---

### 16.5.3 架构决策记录（ADR）

**为什么选技术A而不是B？** 这个问题在项目初期似乎"显而易见"，但3个月后，当有人问"我们为什么不用MongoDB？"时，你可能已经忘了当时的考虑。

ADR就是**"把当时的思考过程写下来"**。

#### ADR模板

```markdown
# ADR-001: 数据库选择 PostgreSQL

## 状态
- [x] 已接受（Accepted）
- [ ] 已废弃（Superseded by ADR-005）
- [ ] 已拒绝（Rejected）

## 背景
项目需要一个关系型数据库来存储预约记录、用户信息和服务配置。
我们需要在以下选项中做出选择。

## 考虑的选项

### 选项1：PostgreSQL
- 优点：功能丰富（JSONB、全文搜索、复杂查询）、开源免费、ACID事务
- 缺点：水平扩展相对复杂、写入性能不如MySQL在某些场景

### 选项2：MySQL
- 优点：社区庞大、云厂商支持好、主从复制成熟
- 缺点：复杂查询支持较弱、JSON功能不如PostgreSQL

### 选项3：MongoDB
- 优点：Schema灵活、水平扩展容易、适合非结构化数据
- 缺点：事务支持较弱（4.0+有所改善）、团队不熟悉

## 决策
选择 **PostgreSQL**。

## 理由
1. **业务适配**：预约系统有复杂的关系查询（用户-预约-服务类型-时间段），
   需要强事务支持（创建预约+锁定时间段必须原子性），PostgreSQL更适合。
2. **团队熟悉**：团队已有PostgreSQL使用经验，开发效率高。
3. **功能需求**：需要使用JSONB存储灵活的地址信息，PostgreSQL的JSONB支持成熟。
4. **生态**：Prisma ORM对PostgreSQL支持最好。

## 后果

### 正向
- 开发效率高，数据一致性强
- 可以利用PostgreSQL的高级功能（窗口函数、CTE）

### 负向
- 如果数据量增长到亿级，可能需要考虑分库分表或引入NoSQL辅助
- 团队需要学习PostgreSQL的特有功能（如EXPLAIN ANALYZE）

## 何时重新评估
- 当单日预约量超过100万时
- 当需要多地域部署、数据就近访问时
- 当团队引入有MongoDB经验的开发者时

## 参考
- [PostgreSQL vs MySQL: A 360-degree comparison](https://example.com)
- 团队内部讨论记录：2026-08-15 技术选型会议
```

#### ADR的管理规范

```markdown
## ADR管理规则

□ 编号连续
  → ADR-001, ADR-002, ADR-003...
  → 不跳号、不重复

□ 文件命名
  → docs/adr/001-database-selection.md
  → docs/adr/002-cache-strategy.md

□ 状态及时更新
  → 如果之前的决策被推翻，原ADR标记为"Superseded by ADR-XXX"
  → 新ADR中引用被替代的ADR

□ 定期回顾
  → 每季度回顾一次所有ADR
  → 检查"何时重新评估"的条件是否触发

□ 必须包含
  → 背景（为什么需要做决策）
  → 选项（至少2个，说明优缺点）
  → 决策（明确选择）
  → 理由（为什么选这个）
  → 后果（正向和负向）
  → 何时重新评估（决策不是永久的）
```

---

### 16.5.4 操作手册（Runbook）

Runbook是**"上线后出了问题，值班人员该按什么步骤排查"**的文档。它假设读者是半夜被叫醒、脑子不太清醒的工程师，所以必须**步骤清晰、命令可复制、判断明确**。

#### Runbook模板：服务不可用

```markdown
# Runbook: 预约服务不可用

## 症状
- 用户反馈无法打开网站/提交预约
- 监控告警：ServiceDown 或 5xx错误率升高
- 健康检查接口返回非200

## 紧急程度
- P0：服务完全不可用，立即处理

## 排查步骤（按顺序执行）

### 步骤1：确认服务状态（1分钟）
```bash
# SSH登录服务器
ssh user@server-ip

# 检查容器状态
docker-compose -f docker-compose.prod.yml ps

# 预期输出：
# api-green    Up 2 hours
# nginx        Up 2 hours
# postgres     Up 3 days

# 如果api-green是Exited或Restarting，进入步骤2
# 如果所有容器都Up但健康检查失败，进入步骤3
```

### 步骤2：查看容器日志（2分钟）
```bash
# 查看最近50行日志
docker-compose -f docker-compose.prod.yml logs --tail=50 api-green

# 常见错误及处理：
# - "Error: connect ECONNREFUSED postgres:5432" → 检查数据库容器
# - "Error: listen EADDRINUSE" → 端口冲突，检查是否有旧进程未退出
# - "FATAL: password authentication failed" → 数据库密码错误，检查.env
# - "Module not found" → 依赖问题，尝试重新构建镜像
```

### 步骤3：检查数据库连接（2分钟）
```bash
# 测试数据库连接
docker-compose -f docker-compose.prod.yml exec postgres psql -U dbuser -d appointment_db -c "SELECT 1"

# 如果连接失败：
# 1. 检查PostgreSQL容器状态：docker-compose ps postgres
# 2. 检查磁盘空间：df -h（如果满了，PostgreSQL会停止写入）
# 3. 检查连接数：SELECT count(*) FROM pg_stat_activity;
```

### 步骤4：检查资源使用（1分钟）
```bash
# CPU和内存
docker stats --no-stream

# 磁盘空间
df -h

# 如果资源耗尽：
# - CPU 100%：可能是死循环或大量请求，考虑重启服务或扩容
# - 内存耗尽：检查是否有内存泄漏，考虑重启
# - 磁盘满：清理日志（/var/log）或扩容
```

### 步骤5：回滚到上一版本（如果以上无法解决，5分钟）
```bash
# 执行回滚脚本
./scripts/rollback.sh

# 回滚后验证
curl -f http://localhost/health
echo "回滚完成，服务状态： $?"
```

## 升级路径
- 如果回滚后服务恢复 → 记录问题，白天排查根因
- 如果回滚后仍不可用 → 联系基础设施团队，检查服务器/网络
- 如果数据库损坏 → 执行数据恢复流程（见Runbook: 数据库恢复）

## 相关Runbook
- [数据库恢复](runbook-database-recovery.md)
- [支付服务异常](runbook-payment-failure.md)
- [性能问题排查](runbook-performance-issue.md)

## 历史记录
| 日期 | 问题 | 根因 | 解决方式 | 改进措施 |
|-----|------|------|---------|---------|
| 2026-08-20 | 服务502 | Nginx配置错误，upstream指向已停止的容器 | 回滚Nginx配置 | 增加Nginx配置检查到CI |
| 2026-08-18 | 数据库连接失败 | 连接池耗尽，未释放 | 重启服务 | 增加连接池监控和告警 |
```

---

### 16.5.5 用AI辅助生成文档

#### Prompt模板：README生成

```markdown
## 角色：技术文档工程师

## 背景
我需要为一个【在线预约平台】生成项目README。

## 项目信息
- 项目名：在线预约平台
- 一句话描述：面向家政服务行业的在线预约与管理系统
- 技术栈：React + TypeScript + Node.js + Express + PostgreSQL + Redis + Docker
- 核心功能：用户注册、服务浏览、在线预约、微信支付、短信通知
- 部署方式：Docker Compose
- 目标用户：家政服务公司和他们的客户

## 任务
请生成一份完整的README.md，要求：

1. **快速开始**：5分钟内能让一个新开发者跑起项目
2. **项目介绍**：背景、核心功能（用checkbox标注完成状态）、技术栈表格
3. **架构概览**：系统架构图（用Mermaid语法）、数据模型链接
4. **目录结构**：说明主要目录用途
5. **开发指南**：本地开发步骤、测试命令、代码规范
6. **部署说明**：环境要求、部署步骤、关键环境变量
7. **文档索引**：链接到其他文档（API文档、ADR、Runbook）

## 约束
- 语言：中文
- 风格：简洁实用，不要过多营销性描述
- 代码块必须可执行（不要写伪代码）
- 必须包含"常见问题"章节（至少3个常见问题及解答）
```

#### Prompt模板：Runbook生成

```markdown
## 角色：SRE文档工程师

## 背景
我需要为【在线预约平台】生成故障排查手册（Runbook）。

## 系统架构
- API服务：Node.js + Express，Docker容器
- 数据库：PostgreSQL，Docker容器
- 缓存：Redis，Docker容器
- 反向代理：Nginx
- 部署：单台云服务器，Ubuntu 22.04

## 已知风险点
1. 数据库连接池可能耗尽
2. 第三方支付API可能超时
3. 磁盘空间可能被日志占满
4. 容器可能意外退出

## 任务
请生成以下Runbook（每个一个Markdown文件）：

1. **服务不可用**：从症状确认到回滚的完整步骤
2. **数据库连接失败**：连接池、磁盘空间、认证错误的排查
3. **支付失败**：从API超时到订单状态不一致的处理
4. **性能问题**：响应时间慢、CPU/内存高的排查

## 要求
- 每个步骤必须包含可复制的命令
- 每个步骤标注预计耗时
- 包含"如果这一步无法解决，下一步做什么"的判断逻辑
- 包含"何时应该升级（联系更高级别支持）"的明确标准
- 包含历史记录表格模板

## 输出格式
每个Runbook一个Markdown文件，包含：标题、症状、紧急程度、排查步骤、升级路径、相关Runbook、历史记录。
```

---

> **第五部分结语**：工程化落地是"最后一公里"，也是最容易被忽视的一公里。AI可以帮你写业务代码，但不会替你配置Docker、管理数据库版本、设置部署流水线、编写操作手册。这些"脏活累活"恰恰是区分"能跑的项目"和"能用的产品"的关键。记住：用户不会关心你的代码是不是AI写的，用户只关心系统是否稳定、响应是否快速、问题是否能被及时解决。
