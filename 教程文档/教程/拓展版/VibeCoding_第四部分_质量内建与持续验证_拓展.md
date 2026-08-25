# 第四部分：质量内建与持续验证能力（从"能跑就行"到"可靠可用"）

> **核心认知**：AI生成的代码"能跑"不等于"可用"。在AI时代，质量保障不是"最后找测试人员测一遍"，而是**从写第一行代码开始，就把质量意识植入开发流程**。你的角色从"写代码的人"变成"定义质量标准并监督AI执行的人"。

---

## 第11章 单元测试思维（不一定要会写，但要懂逻辑）

### 11.1 为什么"懂测试逻辑"比"会写测试代码"更重要

零基础者面对单元测试时，往往有两个极端：

**极端1：完全不做测试**
```
"AI生成的代码看起来没问题，我就不写测试了。"
→ 结果：上线后bug频发，每次修复都引入新bug，陷入"打地鼠"循环。
```

**极端2：盲目追求测试覆盖率**
```
"我要达到100%覆盖率！"
→ 结果：写了大量无意义的测试（如测试getter/setter），浪费时间，
        真正该测的边界条件反而没覆盖。
```

**正解**：在Vibe Coding中，你不需要手写每一行测试代码，但**你必须知道"测什么""怎么算测够了"**。测试用例的设计是战略问题，测试代码的编写是战术问题——战略必须你来做，战术可以交给AI。

---

### 11.2 测试用例设计的"三大场景"

任何功能，至少要从三个维度设计测试用例：

```
┌─────────────────────────────────────────────────────────────┐
│                    测试用例设计三维模型                      │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│         ┌─────────────┐                                    │
│         │  正常值场景  │  → "一切按预期进行"                │
│         │ (Normal)    │  → 验证核心功能是否work            │
│         └──────┬──────┘                                    │
│                │                                            │
│    ┌───────────┼───────────┐                               │
│    │           │           │                               │
│    ▼           ▼           ▼                               │
│ ┌───────┐  ┌───────┐  ┌───────┐                          │
│ │边界值 │  │边界值 │  │ 异常值 │                          │
│ │ (Min) │  │ (Max) │  │(Error)│                          │
│ └───────┘  └───────┘  └───────┘                          │
│                                                             │
│ 边界值：刚好在规则边缘的数据                                 │
│ 异常值：明显违反规则的数据                                   │
└─────────────────────────────────────────────────────────────┘
```

#### 场景1：正常值（Happy Path）

**目的**：验证功能在理想情况下是否按预期工作。

```javascript
// 示例：用户注册功能的正常值测试
// 测试：使用完全符合规则的数据注册
const validUser = {
    email: 'zhangsan@company.com',
    password: 'Hello123!',
    phone: '13800138000'
};

// 预期结果：
// 1. 返回201 Created
// 2. 数据库新增一条用户记录
// 3. 密码是加密存储的（不是明文）
// 4. 发送了验证邮件
```

**常见错误**：只测一组正常值。应该至少测3组不同的正常值（如不同的邮箱域名、不同的密码组合），确保没有"碰巧通过"的情况。

#### 场景2：边界值（Boundary Values）

**目的**：验证系统在"规则边缘"的表现。很多bug恰恰出现在"刚好满足条件"或"刚好不满足条件"的地方。

```javascript
// 示例：密码长度要求8-32位

// 下边界：刚好8位（应该通过）
{ password: 'Abcdef1!' }  // 8位，包含大小写+数字+特殊字符

// 下边界-1：7位（应该失败）
{ password: 'Abcdef1' }   // 7位，应该返回"密码至少8位"

// 上边界：刚好32位（应该通过）
{ password: 'Abcdef1!Abcdef1!Abcdef1!!' }  // 32位

// 上边界+1：33位（应该失败）
{ password: 'Abcdef1!Abcdef1!Abcdef1!!!' }  // 33位

// 其他边界：
// - 备注字段最大200字：测200字通过，201字失败
// - 手机号：测11位正确格式通过，10位/12位失败
// - 金额：测0.01元通过，0元失败（如果要求>0）
```

> **关键原则**：边界值测试不是"随便测几个错误值"，而是**精确地测"规则边界±1"**。如果你要求密码8位以上，7位和8位都必须测——这是两个不同的测试用例。

#### 场景3：异常值（Error Cases）

**目的**：验证系统在面对"明显错误输入"时，不会崩溃，而是给出合理的错误响应。

```javascript
// 示例：各种异常输入

// 类型错误
{ email: 12345 }           // 传数字而不是字符串
{ email: null }            // 传null
{ email: undefined }       // 传undefined

// 格式错误
{ email: 'not-an-email' }  // 不符合邮箱格式
{ email: '' }              // 空字符串
{ phone: '1380013800a' }   // 包含字母

// 注入攻击
{ email: "'; DROP TABLE users; --" }  // SQL注入尝试
{ name: '<script>alert(1)</script>' }  // XSS尝试

// 超大输入
{ remark: 'a'.repeat(10000) }  // 超长字符串，测试系统是否崩溃

// 并发异常
// 两个请求同时提交相同邮箱注册
// 预期：只有一个成功，另一个返回"邮箱已注册"
```

---

### 11.3 测试金字塔：不同层次的测试分工

```
                    ▲
                   /│                  / │ \      E2E测试（端到端）
                 /  │  \     · 模拟真实用户操作
                /   │   \    · 覆盖核心业务流程
               /────┼────\   · 数量少，运行慢，维护成本高
              /     │     \  · 价值：验证"系统整体能work"
             /──────┼──────            /       │       \  集成测试
           /        │        \ · 测试模块间协作
          /         │         \· 如：API+数据库+缓存一起测
         /──────────┼──────────\· 数量中等，运行较快
        /           │           \· 价值：验证"模块拼起来能work"
       /            │                  /─────────────┼─────────────\  单元测试
     /              │              \ · 测试单个函数/组件
    /               │               \· 数量多，运行极快
   /────────────────┼────────────────\· 价值：验证"每个零件能work"
  /                 │                 
数量：多 ─────────────────────────────→ 少
速度：快 ─────────────────────────────→ 慢
成本：低 ─────────────────────────────→ 高
```

#### 各层测试的职责

| 测试类型 | 测什么 | 谁写 | 运行频率 | AI能帮你做什么 |
|---------|-------|------|---------|--------------|
| **单元测试** | 单个函数/方法的输入输出 | 开发者 | 每次提交前 | 生成测试代码框架，但你必须定义测试用例 |
| **集成测试** | 模块间协作（API+DB+外部服务） | 开发者 | 每日构建 | 生成API测试脚本，但你必须定义场景 |
| **E2E测试** | 完整用户操作流程 | QA/开发者 | 发布前 | 生成测试脚本，但你必须定义用户路径 |

> **Vibe Coding中的测试策略**：
> - 单元测试：让AI生成，你审查测试用例是否覆盖三大场景
> - 集成测试：让AI生成API测试，你审查是否覆盖了事务和并发
> - E2E测试：让AI生成，你审查是否覆盖了核心业务流程

---

### 11.4 用AI生成测试用例，但人工评审覆盖场景

#### Prompt模板：测试用例生成

```markdown
## 角色：测试工程师

## 背景
我正在为一个【在线预约平台】的【预约创建】功能生成测试用例。

## 功能描述
POST /api/v1/appointments 接口，接收以下参数：
- service_type_id: UUID（必填）
- provider_id: UUID（必填）
- date: String, 格式YYYY-MM-DD（必填，不能是过去日期）
- time_slot: String, 格式"HH:MM-HH:MM"（必填）
- address: Object（必填，包含province/city/district/detail）
- remark: String（选填，最大200字）
- contact_phone: String（必填，中国大陆手机号）

## 业务规则
1. 同一时间段同一provider只能有一个预约
2. date不能早于今天，不能晚于30天后
3. time_slot必须在provider的可用时间段内
4. contact_phone必须通过格式校验

## 任务
请为这个功能生成完整的测试用例，要求：

1. **正常值场景**：至少5组不同的有效输入组合
2. **边界值场景**：
   - date的边界：今天、30天后、昨天、31天后
   - time_slot的边界：provider可用时间段的第一个、最后一个
   - remark的边界：空字符串、1个字、200字、201字
   - contact_phone的边界：正确的11位、10位、12位、带区号
3. **异常值场景**：
   - 所有必填字段缺失/null/undefined/空字符串
   - 字段类型错误（如date传数字、address传字符串）
   - SQL注入、XSS攻击向量
   - 并发场景：两个请求同时预约同一时间段
4. **每个测试用例必须包含**：
   - 用例编号
   - 测试目的（一句话）
   - 输入数据（具体值）
   - 预期结果（状态码 + 响应体关键字段）
   - 属于哪个场景（正常/边界/异常）

## 输出格式
Markdown表格，按场景分组。
```

#### 人工评审 checklist

AI生成测试用例后，逐条检查：

- [ ] **正常值是否足够多样？** AI可能只生成3组相似的数据——你需要补充不同服务类型、不同时间段、不同地址格式的组合
- [ ] **边界值是否精确？** 如"密码长度"的边界，AI可能测"7位"和"9位"，但漏了"刚好8位"
- [ ] **异常值是否包含"类型错误"？** AI容易遗漏"传了数字而不是字符串""传了数组而不是对象"这类类型错误
- [ ] **并发场景是否覆盖？** AI很少主动生成并发测试——这是最容易遗漏的
- [ ] **业务规则是否全部覆盖？** 对照需求文档，检查每条业务规则是否至少有一个测试用例
- [ ] **测试用例是否可独立运行？** 每个测试用例不应该依赖其他测试用例的执行顺序或副作用

---

### 11.5 让AI生成测试代码的约束

#### Prompt模板：单元测试代码生成

```markdown
## 角色：单元测试开发工程师

## 背景
我需要为以下函数生成单元测试。

## 被测函数
[粘贴你的函数代码]

## 已确定的测试用例
[粘贴你人工评审过的测试用例列表]

## 任务
请使用Jest生成单元测试代码，要求：
1. 每个测试用例对应一个test()块，用例编号作为测试名
2. 使用describe()按场景分组（正常值/边界值/异常值）
3. 每个测试必须包含：准备数据 → 执行被测函数 → 断言结果
4. 对于异步函数，使用async/await + expect().rejects
5. 对于数据库操作，使用jest.mock()模拟数据库层
6. 测试之间必须独立，不能共享状态

## 约束
- 不要修改被测函数的逻辑
- 如果测试用例需要mock外部依赖，请一并生成mock代码
- 每个测试必须有明确的断言，不能只是"console.log结果"
- 生成完成后，统计测试覆盖率（行覆盖率、分支覆盖率）
```

> **关键原则**：测试代码也是代码，也需要维护。如果AI生成的测试代码过于复杂、难以阅读，宁可简化测试用例，也不要为了"覆盖率数字"写一堆看不懂的测试。

---

## 第11.5章 代码审查（Code Review）与重构意识

### 11.5.1 为什么AI生成的代码更需要审查

传统代码审查是"人审查人写的代码"。在Vibe Coding中，是"人审查AI写的代码"——这反而更需要严格，因为：

1. **AI不会为自己的代码负责**：AI生成完代码就"忘"了，不会考虑3个月后的维护成本
2. **AI倾向于"过度实现"**：为了"看起来专业"，AI可能引入不必要的设计模式、抽象层、依赖库
3. **AI的"一致性"是假象**：同一个会话中，AI可能在第10行用`user_id`，在第50行用`userId`，在第100行用`uid`
4. **AI不知道你的团队规范**：命名风格、目录结构、错误处理方式，AI只能猜

**代码审查不是"找bug"，而是"确保这段代码在未来3个月内，你和你的团队还能看懂、还能修改"**。

---

### 11.5.2 Review Checklist：系统性审查框架

#### 维度1：可读性（Readability）

```markdown
□ 命名是否达意？
  → 函数名是否描述了"做什么"，而不是"怎么做"？
  → 变量名是否自解释？（如：用`remainingCapacity`而不是`x`）
  → 布尔变量是否以is/has/should开头？（如：`isValid`而不是`valid`）

□ 函数是否单一职责？
  → 一个函数是否只做一件事？
  → 如果函数注释超过3行，说明它可能做了太多事

□ 代码是否自解释？
  → 好的代码不需要太多注释——命名和结构本身就说明了意图
  → 复杂的业务逻辑是否有注释说明"为什么这样做"（不是"做了什么"）

□ 格式是否一致？
  → 缩进、换行、引号风格是否统一？
  → AI可能在同一段代码里混用单引号和双引号
```

#### 维度2：正确性（Correctness）

```markdown
□ 异常路径是否处理？
  → 每个异步操作是否有try/catch？
  → 每个外部调用是否有超时设置？
  → 数据库操作失败时，事务是否回滚？

□ 边界条件是否覆盖？
  → 空数组、空对象、null、undefined是否被处理？
  → 最大值、最小值是否被限制？

□ 并发安全？
  → 多个用户同时操作同一资源时，结果是否正确？
  → 是否有竞态条件（Race Condition）？

□ 数据一致性？
  → 关联表的数据是否同步更新？
  → 缓存和数据库是否一致？
```

#### 维度3：可维护性（Maintainability）

```markdown
□ 是否有重复代码？
  → 同样的逻辑出现了3次以上 → 提取为公共函数
  → AI特别喜欢复制粘贴，注意识别"长得差不多"的代码块

□ 耦合度是否过高？
  → 一个函数是否依赖了太多外部模块？
  → 修改A模块时，是否需要同时修改B、C、D模块？

□ 是否有硬编码？
  → 魔法数字（如`if (status === 3)` → 改成枚举`Status.CONFIRMED`）
  → 魔法字符串（如`if (role === "admin")` → 改成常量`ROLE_ADMIN`）
  → API地址、超时时间、重试次数是否 configurable？

□ 是否引入了不必要的依赖？
  → AI可能为了一个小功能引入一个庞大的库
  → 检查package.json，问："这个依赖真的有必要吗？"
```

#### 维度4：安全性（Security）

```markdown
□ 输入是否净化？
  → 用户输入是否经过校验和转义？
  → 是否有SQL注入风险？（检查字符串拼接SQL）
  → 是否有XSS风险？（检查直接渲染用户输入）

□ 敏感信息是否泄露？
  → 日志中是否打印了密码、Token、密钥？
  → 错误响应中是否暴露了内部路径或数据库结构？

□ 权限校验是否完整？
  → 每个需要权限的接口是否都校验了？
  → 校验逻辑是否在服务端（不能只在客户端校验）？
```

---

### 11.5.3 用AI辅助Review

#### Prompt模板：AI辅助代码审查

```markdown
## 角色：资深代码审查工程师

## 背景
我需要你审查以下AI生成的代码。

## 被审查代码
[粘贴代码，建议一次不超过200行]

## 项目上下文
- 这是一个【在线预约平台】的【预约创建】功能
- 技术栈：Node.js + Express + PostgreSQL
- 团队规范：使用async/await，不使用回调；使用camelCase命名

## 审查维度
请从以下维度进行审查，每个维度给出：
1. 问题描述（如果有）
2. 严重程度（致命/严重/警告/建议）
3. 具体代码位置（行号）
4. 修复建议（给出修改后的代码片段）

审查维度：
- 可读性：命名、注释、结构
- 正确性：异常处理、边界条件、并发安全
- 可维护性：重复代码、耦合度、硬编码
- 安全性：SQL注入、XSS、敏感信息泄露
- 性能：N+1查询、全表扫描、内存泄漏

## 约束
- 不要只列问题，必须给出具体的修复代码
- 如果代码没有问题，明确说"该维度通过审查"
- 优先指出"致命"和"严重"级别的问题
- 审查意见必须可执行（不要说"代码质量有待提高"这种空话）
```

#### AI审查后，你必须人工复核的点

- [ ] **AI是否"过度挑剔"？** AI可能为了"看起来专业"而提出大量无关紧要的修改建议——你需要判断哪些是真正影响质量的
- [ ] **AI是否遗漏了业务逻辑错误？** AI擅长语法和风格审查，但不擅长发现"这段代码不符合业务规则"
- [ ] **AI的修复建议是否引入了新的问题？** AI给出的修复代码可能解决了A问题但引入了B问题——必须人工验证
- [ ] **是否符合团队实际情况？** AI可能建议引入某个设计模式，但你的项目规模根本不需要

---

### 11.5.4 重构的信号：什么时候必须重构

重构不是"把代码写得更漂亮"，而是**"在不改变外部行为的前提下，改善内部结构，让未来的修改更容易"**。

#### 必须立即重构的信号

| 信号 | 示例 | 不重构的后果 |
|-----|------|------------|
| **函数超过50行** | 一个函数里既有校验、又有数据库操作、又有通知发送 | 修改时容易牵一发而动全身 |
| **嵌套超过3层** | `if`里面套`if`再套`try`再套`if` | 逻辑难以跟踪，bug隐藏深 |
| **重复代码出现3次以上** | 同样的校验逻辑散落在5个接口里 | 改规则时需要改5处，容易漏 |
| **一个函数有5个以上参数** | `createOrder(userId, productId, qty, price, discount, tax, shipping...)` | 参数顺序容易错，难以扩展 |
| **注释比代码还多** | 为了解释代码而写大量注释 | 说明代码本身不够自解释 |
| **修改一个bug引入3个新bug** | 修好了登录问题，发现注册也坏了 | 耦合度过高，模块间依赖混乱 |
| **AI生成代码的"坏味道"** | 见下表 | — |

#### AI生成代码的常见"坏味道"

| 坏味道 | 示例 | 重构方向 |
|-------|------|---------|
| **神秘命名** | `processData()`, `handleRequest()` | 改成`validateAndCreateAppointment()` |
| **长函数** | 一个函数100行，做5件事 | 拆成5个函数，每个做1件事 |
| **重复代码** | 每个API接口都写一遍参数校验 | 提取为中间件或校验函数 |
| **数据泥团** | `province`, `city`, `district`, `detail` 作为4个独立参数传来传去 | 封装为`Address`对象 |
| **过度设计** | 为了一个小功能引入抽象工厂+策略模式+依赖注入 | 简化，先用简单方式实现 |
| **注释掉的代码** | `// const oldLogic = ...` | 删除，Git会帮你记住历史 |
| **魔术数字/字符串** | `if (status === 3)` | 改成`if (status === AppointmentStatus.CONFIRMED)` |
| **上帝对象** | 一个类/对象包含了所有功能 | 按职责拆分为多个小类/模块 |

---

### 11.5.5 重构的节奏：小步快跑

```markdown
## 重构黄金法则

□ 重构前：确保有测试覆盖
  → 没有测试的重构 = 盲人走钢丝
  → 如果测试不足，先补测试，再重构

□ 重构时：一次只改一个地方
  → 不要同时改命名、拆函数、改接口——这样出错时不知道是哪步导致的
  → 每改一步，运行测试，确认通过后再进行下一步

□ 重构后：代码行为必须不变
  → 重构不是加功能，也不是改bug
  → 如果重构后测试失败了，说明重构引入了bug，回滚

□ 重构时机：
  → 添加新功能前："如果要在这个地方加功能，先把它整理干净"
  → 修复bug后："为什么这里容易出bug？结构是否有问题？"
  → Code Review时："这段代码虽然能跑，但维护成本太高"
  → 不是："今天有空，重构一下吧"（没有明确目标的重构是浪费时间）
```

---

## 第12章 非功能性需求（性能/安全/可维护性）

### 12.1 为什么必须在Prompt中"主动提出"非功能性需求

AI生成代码时，默认只满足**功能性需求**（"这个功能能做"）。非功能性需求（性能、安全、可维护性）除非你在Prompt中明确要求，否则AI几乎**不会主动考虑**。

这是AI的"成本最小化"本能：生成满足功能需求的最短代码，比生成考虑各种非功能场景的健壮代码"更省力"。

**后果**：
- 性能：没有索引的数据库查询，全表扫描，响应时间随数据量线性增长
- 安全：明文存储密码，SQL注入漏洞，XSS漏洞，敏感信息泄露
- 可维护性：硬编码配置，没有日志，没有错误处理，没有文档

> **关键原则**：非功能性需求不是"锦上添花"，而是**"系统能在线上稳定运行的底线"**。你必须在Prompt中明确要求，并在审查时逐项检查。

---

### 12.2 性能：教AI考虑索引、缓存、分页

#### 数据库性能

```markdown
## 数据库性能检查表

□ 查询是否有索引？
  → AI生成的查询：SELECT * FROM appointments WHERE provider_id = 'xxx'
  → 你必须检查：provider_id 是否有索引？
  → 如果没有，数据量超过1万条后查询时间会急剧上升

□ 是否避免了N+1查询？
  → AI可能生成：先查用户列表，再循环查每个用户的订单
  → 正解：使用JOIN或批量查询，一次查出所有数据

□ 是否使用了分页？
  → AI可能生成：SELECT * FROM orders WHERE user_id = 'xxx'
  → 如果用户有10万条订单，这个查询会拖垮系统
  → 正解：LIMIT + OFFSET 或 Cursor-based 分页

□ 是否避免了SELECT *？
  → AI喜欢写SELECT *，但只返回需要的字段能减少IO

□ 大表操作是否分批进行？
  → 更新100万条记录时，AI可能生成一个UPDATE语句
  → 正解：分批更新，每批1000条，避免锁表时间过长
```

#### 缓存策略

```javascript
// AI默认不会加缓存——你必须要求

// ❌ AI可能生成的代码（每次都查数据库）
app.get('/api/v1/service-types', async (req, res) => {
    const types = await db.query('SELECT * FROM service_types');
    res.json(types);
});

// ✅ 你要求AI加入缓存后的代码
const CACHE_TTL = 300; // 5分钟，服务类型不常变

app.get('/api/v1/service-types', async (req, res) => {
    const cacheKey = 'service_types:all';
    let types = await redis.get(cacheKey);

    if (!types) {
        types = await db.query('SELECT * FROM service_types');
        await redis.setex(cacheKey, CACHE_TTL, JSON.stringify(types));
    } else {
        types = JSON.parse(types);
    }

    res.json(types);
});
```

> **缓存的Prompt模板**：
> ```
> 请在以下场景中加入Redis缓存：
> - 读多写少的数据（如服务类型列表、城市列表）
> - 缓存TTL设置为5分钟
> - 数据更新时主动失效缓存
> - 缓存击穿保护：使用互斥锁防止缓存失效时大量请求同时查数据库
> ```

---

### 12.3 安全：主动防御，不要被动依赖

#### 安全审查清单

```markdown
## 安全审查清单（每次生成代码后必须过一遍）

### 认证与授权
□ 密码是否加密存储？
  → 禁止：明文存储、MD5、SHA1（都可被彩虹表破解）
  → 要求：bcrypt/argon2，带salt，迭代次数≥10

□ JWT密钥是否安全？
  → 禁止：硬编码在代码里、存在localStorage
  → 要求：存在环境变量，HttpOnly Cookie，设置过期时间

□ 权限校验是否在服务端？
  → 禁止：只在客户端隐藏按钮，服务端不校验
  → 要求：每个敏感接口都校验用户身份和权限

□ 是否有防暴力破解？
  → 登录失败5次后锁定账户15分钟
  → 或：登录失败3次后要求验证码

### 输入安全
□ SQL注入防护
  → 禁止：字符串拼接SQL
  → 要求：参数化查询或ORM

□ XSS防护
  → 禁止：直接渲染用户输入到HTML
  → 要求：转义HTML特殊字符，或使用前端框架的自动转义

□ CSRF防护
  → 要求：使用CSRF Token，或SameSite Cookie

□ 文件上传安全
  → 限制文件类型（白名单，不是黑名单）
  → 限制文件大小
  → 上传后重命名，不保留原始文件名
  → 存储在非Web目录，通过程序读取

### 数据安全
□ 敏感信息是否脱敏？
  → 日志中不打印：密码、Token、银行卡号、身份证号
  → API响应中不返回：密码哈希、内部ID、数据库结构

□ 是否使用HTTPS？
  → 生产环境必须全站HTTPS
  → HSTS头设置

□ 依赖库是否有已知漏洞？
  → 定期运行 npm audit / pip audit
  → 关注CVE公告
```

---

### 12.4 认证与授权：AI经常生成不安全的代码

AI生成的认证代码是**安全重灾区**。因为AI的训练数据包含大量过时的、不安全的示例代码。

#### AI常见的认证错误

| 错误 | AI生成的代码 | 问题 | 正解 |
|-----|------------|------|------|
| **明文存储密码** | `password: '123456'` | 数据库泄露=所有密码泄露 | `password_hash: bcrypt.hash('123456')` |
| **JWT存在localStorage** | `localStorage.setItem('token', jwt)` | XSS攻击可直接窃取 | `HttpOnly Cookie` |
| **没有过期时间** | `jwt.sign({userId}, secret)` | Token永久有效，泄露后永久危险 | `jwt.sign({userId}, secret, {expiresIn: '1h'})` |
| **没有刷新机制** | 用户每1小时重新登录 | 体验差 | 使用Refresh Token机制 |
| **权限只在客户端校验** | 前端隐藏"删除"按钮 | 用户直接调API就能删除 | 服务端每个接口都校验权限 |
| **CORS配置过于宽松** | `app.use(cors({origin: '*'}))` | 任何网站都能调你的API | 白名单：`origin: ['https://myapp.com']` |

#### 安全的认证流程（供Prompt参考）

```markdown
## 请实现以下安全的认证流程：

### 注册
1. 接收：email, password
2. 校验：email格式、password强度（8位+大小写+数字）
3. 检查：email是否已存在（防枚举：已存在也返回通用错误）
4. 存储：bcrypt(password, saltRounds=12)
5. 响应：201 + 通用成功消息（不暴露用户ID）

### 登录
1. 接收：email, password
2. 查询：根据email查用户（不存在也继续，防止时序攻击）
3. 校验：bcrypt.compare(password, hash)
4. 生成：Access Token (JWT, 15分钟) + Refresh Token (随机字符串, 7天)
5. 存储：Refresh Token 到数据库（支持撤销）
6. 响应：HttpOnly Cookie设置Access Token，Body返回Refresh Token

### 访问受保护资源
1. 从Cookie读取Access Token
2. 验证JWT签名和过期时间
3. 从JWT payload读取userId
4. 查询用户权限
5. 校验是否有权访问该资源
6. 通过则执行，否则返回403

### Token刷新
1. 接收：Refresh Token（从Header或Body）
2. 校验：Refresh Token是否在数据库且未过期
3. 生成：新的Access Token + 新的Refresh Token
4. 失效：旧的Refresh Token
5. 响应：新的Token组合

### 登出
1. 从Cookie清除Access Token
2. 从数据库删除Refresh Token
3. 可选：把Access Token加入黑名单（直到自然过期）
```

---

### 12.5 可维护性：代码是写给人看的

#### 可维护性检查表

```markdown
□ 配置外置
  → 数据库连接串、API密钥、超时时间 → 环境变量或配置文件
  → 禁止硬编码在代码里

□ 日志规范
  → 使用结构化日志（JSON格式），包含：timestamp, level, message, request_id, user_id
  → 不同级别：DEBUG（开发）, INFO（正常流程）, WARN（可恢复异常）, ERROR（需处理）
  → 禁止：console.log（无法分级、无法收集）

□ 错误处理统一
  → 统一的错误响应格式（见第7.5.3章）
  → 统一的错误码体系
  → 错误信息对用户友好，但详细错误在日志中记录

□ 文档同步
  → 每个函数如果有复杂逻辑，必须有JSDoc注释
  → API变更时，接口文档同步更新
  → 架构变更时，ADR同步更新

□ 版本管理
  → API版本化（/api/v1/...）
  → 数据库Migration版本化
  → 发布版本标签（Git Tag）
```

---

### 12.6 在Prompt中明确要求非功能性需求

#### 性能要求的Prompt模板

```markdown
## 性能要求（必须在代码中体现）

1. 所有数据库查询必须：
   - 使用索引字段作为查询条件（如：WHERE user_id = ?）
   - 避免SELECT *，只查询需要的字段
   - 列表查询必须分页（默认pageSize=20，最大pageSize=100）

2. 外部API调用必须：
   - 设置超时（默认5秒，最多10秒）
   - 实现重试机制（最多3次，指数退避）
   - 实现熔断保护（连续失败5次后熔断60秒）

3. 静态数据必须：
   - 使用缓存（Redis，TTL=5分钟）
   - 缓存失效时加互斥锁，防止缓存击穿
```

#### 安全要求的Prompt模板

```markdown
## 安全要求（必须在代码中体现）

1. 所有用户输入必须：
   - 校验类型和格式（使用Joi/Yup/Zod等校验库）
   - 净化后使用（防SQL注入、XSS）
   - 限制长度（防止缓冲区溢出和DoS）

2. 所有敏感操作必须：
   - 在服务端校验权限（不能只在客户端校验）
   - 记录操作日志（who, what, when, result）
   - 使用事务保证数据一致性

3. 密码和Token必须：
   - 密码使用bcrypt存储（saltRounds≥12）
   - JWT使用HttpOnly Cookie，设置过期时间
   - 不在日志中打印任何Token或密码

4. CORS配置必须：
   - 使用白名单，禁止origin: '*'
```

---

## 第13章 监控、告警与可观测性设计

### 13.1 为什么"上线后排查问题的唯一依靠"是日志和监控

系统上线后，你不可能随时盯着屏幕看。当用户说"我预约失败了"时，你需要能回答：
- 什么时候失败的？
- 哪个接口失败了？
- 失败原因是什么？（参数错误？数据库挂了？第三方超时？）
- 影响了多少用户？
- 是第一次出现还是批量出现？

如果没有监控和日志，这些问题你只能**猜测**。而猜测的修复往往是"治标不治本"的。

---

### 13.2 结构化日志：让AI在关键节点打印统一格式的日志

#### 什么是结构化日志

```javascript
// ❌ 非结构化日志（AI默认生成的）
console.log('用户登录成功');
console.log('订单创建失败');
// 问题：无法搜索、无法聚合、无法分析

// ✅ 结构化日志（你必须要求AI生成的）
logger.info({
    event: 'user_login_success',
    user_id: 'uuid',
    ip: '192.168.1.1',
    user_agent: 'Mozilla/5.0...',
    timestamp: '2026-08-21T10:30:00.123Z',
    request_id: 'req_abc123',
    duration_ms: 45
});

logger.error({
    event: 'order_create_failed',
    user_id: 'uuid',
    order_id: 'ord_xyz789',
    error_code: 'PAYMENT_TIMEOUT',
    error_message: 'Payment gateway timeout after 5000ms',
    request_id: 'req_abc123',
    timestamp: '2026-08-21T10:30:00.123Z',
    duration_ms: 5023,
    context: {
        provider_id: 'prov_123',
        amount: 199.00,
        payment_method: 'wechat'
    }
});
```

#### 日志规范模板

```markdown
## 日志规范

### 必须包含的字段
- timestamp: ISO 8601格式，带时区
- level: DEBUG/INFO/WARN/ERROR/FATAL
- event: 事件类型，用snake_case（如：user_login, order_created）
- request_id: 全链路追踪ID，一个请求的所有日志共享同一个ID
- service: 服务名（如：appointment-service）
- environment: 环境（dev/staging/prod）

### 不同事件的字段要求

【用户认证事件】
- user_id（脱敏：只记录前8位）
- ip
- user_agent
- auth_method（password/wechat/google）
- success（true/false）
- fail_reason（失败时记录，如：invalid_password）

【业务操作事件】
- user_id
- entity_type（appointment/order/payment）
- entity_id
- action（create/update/delete）
- before_state（变更前状态）
- after_state（变更后状态）

【外部调用事件】
- target_service（如：sms_provider）
- target_endpoint（如：/send）
- success
- status_code
- duration_ms
- error_message（失败时）

【系统事件】
- memory_usage_mb
- cpu_usage_percent
- active_connections
- queue_depth
```

#### 关键节点的日志要求

```markdown
## 必须在以下节点打印日志

□ 请求入口
  → INFO: request_received（记录URL、Method、IP、RequestID）

□ 请求出口
  → INFO: request_completed（记录StatusCode、Duration、ResponseSize）
  → ERROR: request_failed（如果StatusCode≥500，记录错误详情）

□ 数据库操作
  → DEBUG: db_query_executed（记录SQL、Duration、RowsAffected）
  → WARN: db_query_slow（如果Duration>100ms）
  → ERROR: db_query_failed（记录错误和SQL）

□ 外部API调用
  → INFO: external_api_call（记录Target、Endpoint、RequestSize）
  → INFO: external_api_response（记录StatusCode、Duration）
  → ERROR: external_api_failed（记录Error、RetryCount）

□ 业务状态变更
  → INFO: appointment_status_changed（记录ID、From、To、Trigger）
  → INFO: payment_received（记录OrderID、Amount、Method）

□ 异常捕获
  → ERROR: unhandled_exception（记录StackTrace、Context、RequestID）
  → FATAL: service_crash（记录Reason、LastRequest、MemoryDump）
```

---

### 13.3 指标（Metrics）：不止监控CPU内存

#### 业务指标 vs 系统指标

| 类型 | 指标示例 | 为什么重要 |
|-----|---------|-----------|
| **系统指标** | CPU使用率、内存使用率、磁盘IO、网络延迟 | 告诉你"机器是否健康" |
| **应用指标** | 请求QPS、响应时间P99、错误率、GC频率 | 告诉你"程序是否健康" |
| **业务指标** | 订单成功率、支付转化率、预约取消率、用户注册数 | 告诉你"业务是否健康" |

> **关键洞察**：系统指标健康 ≠ 业务指标健康。CPU可能只有10%，但订单成功率可能只有50%（因为支付接口一直超时）。**必须同时监控三层指标**。

#### 业务指标设计示例

```markdown
## 预约平台核心指标

### 成功率指标
- appointment_create_success_rate（预约创建成功率）
  → 计算：成功创建的预约数 / 总提交数
  → 告警：< 95% 触发P1告警

- payment_success_rate（支付成功率）
  → 计算：支付成功数 / 发起支付数
  → 告警：< 90% 触发P0告警

### 转化率指标
- appointment_to_payment_rate（预约到支付转化率）
  → 计算：完成支付的预约 / 总预约数
  → 用于发现"用户预约了但不付款"的问题

- provider_response_rate（服务提供者响应率）
  → 计算：服务者在15分钟内确认的预约 / 总待确认预约
  → 用于发现"服务者不接单"的问题

### 体验指标
- api_response_time_p99（API响应时间P99）
  → 99%的请求响应时间 < 此值
  → 告警：> 1000ms 触发P1告警

- error_rate_5xx（5xx错误率）
  → 计算：5xx响应数 / 总响应数
  → 告警：> 1% 触发P0告警

### 容量指标
- concurrent_users（并发用户数）
- queue_depth（消息队列堆积深度）
- db_connection_pool_usage（数据库连接池使用率）
```

---

### 13.4 分布式追踪（Traces）：一个请求经过了哪些节点

当系统拆成多个服务后，一个用户请求可能经过：API网关 → 认证服务 → 预约服务 → 数据库 → 通知服务 → 短信API。

如果用户说"我预约失败了"，你需要知道**失败发生在哪个环节**。

#### 追踪原理

```
用户请求
    │
    ▼ 生成 TraceID: abc123
┌─────────────┐
│  API Gateway │  Span: gateway (duration: 5ms)
└──────┬──────┘
       │ 传递 TraceID: abc123
       ▼
┌─────────────┐
│ Auth Service │  Span: auth (duration: 15ms)
└──────┬──────┘
       │ 传递 TraceID: abc123
       ▼
┌─────────────┐
│ Appointment  │  Span: appointment (duration: 120ms)
│   Service    │    ├─ Span: db_query (duration: 45ms)
└──────┬──────┘    ├─ Span: cache_lookup (duration: 5ms)
       │            └─ Span: validate_slot (duration: 30ms)
       │ 传递 TraceID: abc123
       ▼
┌─────────────┐
│ Notification │  Span: notification (duration: 200ms) ← 这里最慢！
│   Service    │    ├─ Span: email_send (duration: 50ms)
└─────────────┘    └─ Span: sms_send (duration: 150ms) ← 短信服务慢

TraceID: abc123 总耗时：340ms
瓶颈：sms_send (150ms)
```

#### 在代码中注入追踪

```javascript
// 使用OpenTelemetry或类似框架
const tracer = require('./tracer');

app.post('/api/v1/appointments', async (req, res) => {
    // 从请求头获取TraceID，或生成新的
    const parentSpan = tracer.getCurrentSpan();

    const span = tracer.startSpan('create_appointment', {
        parent: parentSpan,
        attributes: {
            'user.id': req.user.id,
            'provider.id': req.body.provider_id,
            'service.type': req.body.service_type_id
        }
    });

    try {
        // 数据库操作（自动创建子Span）
        const appointment = await db.transaction(async (trx) => {
            return await createAppointment(req.body, trx);
        });

        // 通知服务（自动创建子Span）
        await sendNotification(appointment);

        span.setStatus({ code: SpanStatusCode.OK });
        res.status(201).json(appointment);
    } catch (error) {
        span.setStatus({
            code: SpanStatusCode.ERROR,
            message: error.message
        });
        span.recordException(error);
        res.status(500).json({ error: error.message });
    } finally {
        span.end();
    }
});
```

---

### 13.5 告警分级：P0/P1/P2，什么情况下才值得叫醒工程师

不是所有异常都需要立即处理。告警分级帮助你**把有限的注意力投入到最重要的事情上**。

#### 告警分级标准

| 级别 | 名称 | 响应时间 | 典型场景 | 通知方式 |
|-----|------|---------|---------|---------|
| **P0** | 紧急 | 15分钟内 | 系统完全不可用、支付失败、数据丢失、安全事件 | 电话+短信+邮件+钉钉 |
| **P1** | 高 | 1小时内 | 核心功能受损、性能严重下降、错误率飙升 | 短信+邮件+钉钉 |
| **P2** | 中 | 4小时内 | 非核心功能异常、轻微性能下降 | 邮件+钉钉 |
| **P3** | 低 | 24小时内 | 优化建议、容量预警、日志异常 | 邮件 |

#### 告警设计原则

```markdown
## 好的告警标准

□ 可行动（Actionable）
  → 收到告警后，你知道该做什么
  → 反例："CPU使用率80%" → 你该做什么？扩容？优化代码？还是只是正常的业务高峰？
  → 正例："支付成功率<90%，持续5分钟，影响约200笔订单" → 立即检查支付网关状态

□ 有上下文（Contextual）
  → 告警包含足够的信息，不需要你再查日志
  → 正例："订单服务Error率升高，TraceID: abc123, 错误: DB连接超时, 影响用户: 15人"

□ 有分级（Graded）
  → 同一个问题，不同严重程度不同级别
  → 例：1个5xx错误 → P3；5xx错误率>1% → P1；系统完全不可用 → P0

□ 可收敛（Converged）
  → 相同问题的多个告警应该合并为一条
  → 反例：100台服务器同时告警"CPU高" → 你应该收到1条"集群CPU高"，而不是100条

□ 有恢复通知
  → 问题恢复后，应该收到"已恢复"通知
  → 避免：半夜被叫醒处理问题，处理完不知道是否已经恢复，只能等到天亮确认
```

#### 常见告警规则示例

```yaml
# 示例：Prometheus Alertmanager 规则

# P0: 系统完全不可用
- alert: ServiceDown
  expr: up{job="appointment-service"} == 0
  for: 1m
  labels:
    severity: p0
  annotations:
    summary: "预约服务完全不可用"
    description: "服务已连续1分钟无响应，请立即检查"

# P0: 支付成功率暴跌
- alert: PaymentSuccessRateCritical
  expr: rate(payment_success_count[5m]) / rate(payment_total_count[5m]) < 0.9
  for: 2m
  labels:
    severity: p0
  annotations:
    summary: "支付成功率低于90%"
    description: "过去5分钟支付成功率{{ $value | humanizePercentage }}，预计影响{{ $value }}笔订单"

# P1: API响应时间恶化
- alert: APIResponseTimeHigh
  expr: histogram_quantile(0.99, rate(http_request_duration_seconds_bucket[5m])) > 1
  for: 5m
  labels:
    severity: p1
  annotations:
    summary: "API P99响应时间超过1秒"
    description: "服务{{ $labels.service }}的P99响应时间为{{ $value }}s"

# P1: 错误率升高
- alert: ErrorRateHigh
  expr: rate(http_requests_total{status=~"5.."}[5m]) / rate(http_requests_total[5m]) > 0.01
  for: 3m
  labels:
    severity: p1
  annotations:
    summary: "5xx错误率超过1%"
    description: "过去5分钟5xx错误率为{{ $value | humanizePercentage }}"

# P2: 数据库连接池紧张
- alert: DBConnectionPoolHigh
  expr: db_connection_pool_usage > 0.8
  for: 10m
  labels:
    severity: p2
  annotations:
    summary: "数据库连接池使用率超过80%"
    description: "当前使用率{{ $value | humanizePercentage }}，建议关注是否需要扩容"

# P3: 磁盘空间预警
- alert: DiskSpaceLow
  expr: (node_filesystem_avail_bytes / node_filesystem_size_bytes) < 0.2
  for: 1h
  labels:
    severity: p3
  annotations:
    summary: "磁盘空间不足20%"
    description: "{{ $labels.instance }}的{{ $labels.device }}分区剩余空间不足"
```

---

### 13.6 用AI辅助生成监控配置

#### Prompt模板：监控与告警配置生成

```markdown
## 角色：SRE工程师

## 背景
我正在为一个【在线预约平台】配置监控和告警。

## 系统架构
- API服务：Node.js + Express，部署在Docker中
- 数据库：PostgreSQL
- 缓存：Redis
- 外部依赖：微信支付API、短信服务API

## 核心业务流程
1. 用户浏览服务 → 查询服务类型列表
2. 用户提交预约 → 创建预约记录 + 锁定时间段
3. 用户支付 → 调用微信支付API
4. 支付成功 → 更新预约状态 + 发送通知

## 任务
请帮我设计完整的监控方案，包括：

1. **日志规范**：
   - 定义必须记录的日志事件（至少10个）
   - 每个事件的字段要求
   - 日志级别分配

2. **业务指标**：
   - 定义至少8个核心业务指标
   - 每个指标的计算公式
   - 每个指标的告警阈值

3. **告警规则**：
   - 至少6条告警规则（覆盖P0/P1/P2）
   - 每条规则的触发条件、持续时长、通知方式
   - 告警文案模板（包含上下文信息）

4. **仪表盘设计**：
   - 定义一个Grafana仪表盘的关键面板（至少6个）
   - 每个面板的指标、图表类型、刷新频率

## 输出格式
按"日志规范""业务指标""告警规则""仪表盘设计"四个章节输出，使用Markdown表格和YAML代码块。
```

#### AI输出后，你必须人工调整的点

- [ ] **阈值是否合理？** AI可能设置"CPU>50%就告警"——这在业务高峰期会频繁误报，应该根据历史数据设定基线
- [ ] **是否遗漏了业务指标？** AI可能只给系统指标——你需要补充"预约成功率""支付转化率"等业务指标
- [ ] **告警是否过于敏感？** AI可能给每个错误都配P0告警——导致"告警疲劳"，真正重要的告警被淹没
- [ ] **上下文信息是否足够？** AI生成的告警文案可能缺少TraceID、影响范围等关键信息

---

> **第四部分结语**：质量不是"测出来的"，而是"设计出来的"。在Vibe Coding中，你的核心工作不是"写测试代码"，而是"定义测什么、怎么算测够了、什么情况下必须告警"。AI可以帮你生成测试脚本、监控配置、日志代码，但**质量标准的制定权必须牢牢掌握在你手中**——因为AI不知道你的业务有多重要，也不知道一个线上故障可能意味着多少损失。
