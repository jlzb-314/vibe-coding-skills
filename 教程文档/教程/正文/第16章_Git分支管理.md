# 第16章 Git 分支管理与协作规范

> 本章对应大纲第16章。完整六段模板：目标 / 核心讲解 / IRA 脱敏案例 / AI 协作提示词 / 练习任务 / 常见误区。

---

## 一、本章目标

学完本章你能：

1. 说清即使单人开发，为什么也需要分支规范 + 有意义的 commit + 版本标签。
2. 用简化的 Git Flow（main / develop / feature / hotfix）管理增量。
3. 用 Conventional Commits 写"项目历史"而非"垃圾堆"。
4. 用 PR 模板强迫自己"最后一次审查"，并用 AI 生成工作流配置。

---

## 二、核心讲解

### 2.1 错误 Git 用法

```bash
git commit -m "init" / "update" / "fix"
# 问题：无分支（改坏无退路）、message 无意义、无审查、无版本标签
```

### 2.2 推荐分支模型（简化 Git Flow）

```
main                    # 生产分支，永远可部署
  ├── develop           # 开发分支，每日构建从这里打
  │     ├── feature/register
  │     ├── feature/appointment
  │     └── feature/payment
  └── hotfix/fix-login  # 从 main 切出，修复后合并回 main+develop
```

**分支命名**：

```
feature/{功能}     例：feature/user-registration
bugfix/{bug}       例：bugfix/login-error
hotfix/{问题}      例：hotfix/security-patch
refactor/{重构}    例：refactor/extract-validation
docs/{文档}        例：docs/update-api-doc
```

### 2.3 Commit Message 规范（Conventional Commits）

```
格式：<type>(<scope>): <subject>
type：feat / fix / docs / style / refactor / test / chore / perf / ci
scope（可选）：影响的模块，如 auth、collection、api
subject：祈使句、小写、无句号、<50字符

示例：
feat(collection): add SimHash date-bucket dedup
fix(queue): set auto_offset_reset to earliest
docs(api): update delivery endpoint params
refactor(spider_risk): extract normalize_publish_time
```

**Commit 模板**（含为什么/副作用/关联）：

```
# <type>(<scope>): <subject>
# - 为什么做这个变更？
# - 解决了什么问题？
# - 有什么副作用？
# - 关联：Closes #123 / BREAKING CHANGE: ...
```

### 2.4 Pull Request 规范（强迫最后审查）

即使是单人项目，也用 PR 合并——这逼你做"最后一次审查"。PR 模板含：变更类型、变更描述、关联需求、测试情况、检查清单（lint 通过 / 无 debugger / 无硬编码密钥 / 文档同步 / Migration 已含）、部署注意。

### 2.5 用 AI 生成 Git 工作流

```
## 角色：Git 工作流工程师
## 团队：1人；仓库：Git 平台；部署：CI 自动部署
## 任务：生成分支保护规则 + PR 模板 + Commit 规范 + CI 工作流
## 约束：单人也要像团队一样严格；必须含"如何回滚"与"如何安全实验新功能(feature分支)"
```

---

## 三、IRA 脱敏案例

IRA 项目遵循同样的规范：所有功能在 `feature/*` 分支开发，合并前跑 `tests/` 下真实集成测试（Kafka/Redis/Neo4j/Milvus/OAuth 真环境，缺失即 skip 绝不 mock）；commit 用 Conventional Commits，如 `fix(collection): correct cross-day dedup in SimHashDedup`；测试脚本（如 SP-F-09/10）随代码一起提交，不删除。

> IRA 纪律：AI 生成的代码必须过 PR 审查 + 测试全绿才合并，且"测试脚本保留不删"——这把第10章 DoD、第11章单测、第16章规范串成了闭环。

---

## 四、AI 协作提示词模板

（见 2.5 Git 工作流 Prompt；再加一条 commit 辅助）

```
## 角色：提交信息助手
## 变更：我改了【文件列表】，做了【一句话描述】
## 任务：按 Conventional Commits 生成 commit message（含 body 说明为什么/副作用）
```

---

## 五、练习任务

1. 给你最近 3 个 "update/fix" 提交，重写为 Conventional Commits 风格。
2. 为你的项目建 PR 模板与分支保护规则（main 禁直接推）。
3. 用上面 Prompt 让 AI 生成 Git 工作流，再核对"回滚说明"是否清晰。

---

## 六、常见误区

- **误区1：全是 main 直接推**。改坏无退路。
- **误区2：message 写"fix"**。3 个月后不知改了啥。
- **误区3：AI 代码直接提交不审查**。漏掉坏味道与隐患。
- **误区4：无版本标签**。不知哪个 commit 对应线上版本。

---

## 本章小结

Git 规范是"项目历史"也是"安全网"。简化 Git Flow（main/develop/feature/hotfix）+ Conventional Commits + PR 最后审查，让单人开发也有团队级的纪律。IRA 的"feature 分支 + 真环境测试 + 保留测试脚本 + 规范 commit"把第10/11/16 章串成闭环——这正是 AI 时代"人最后把关"的工程化体现。
