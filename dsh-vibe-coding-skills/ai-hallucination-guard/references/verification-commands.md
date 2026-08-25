# 各语言验证命令速查

> 本文件是 `SKILL.md` 附录 E 的展开版，提供五步验证法的详细清单、各语言/生态的快速验证命令、工具书签与追问话术。

---

## 目录

- [1. 五步验证法详细清单](#1-五步验证法详细清单)
- [2. 各语言/生态快速验证命令](#2-各语言生态快速验证命令)
- [3. 验证工具书签](#3-验证工具书签)
- [4. 追问 AI 的验证话术](#4-追问-ai-的验证话术)

---

## 1. 五步验证法详细清单

### 步骤 1：存在性验证——"这个东西真的存在吗？"

- [ ] **库/包名** → 去 npm/pypi/maven 搜索确认；红旗：名字带"Pro""Plus""Advanced"但搜不到；名字和知名库只差几个字母（`lodash` vs `loadsh`）；
- [ ] **API 端点** → 去官方 API 文档搜索；红旗：URL 路径和官方不一致；HTTP 方法和官方推荐不一致；
- [ ] **配置项** → 去官方配置文档核对；红旗：配置项名和官方不一致；配置值不在官方枚举范围内；
- [ ] **语法/函数** → 去官方语言文档核对；红旗：函数参数数量和官方不一致；方法名在目标版本中不存在。

### 步骤 2：时效性验证——"这个方案现在还适用吗？"

- [ ] **技术版本** → 查官方文档"当前稳定版本"；红旗：AI 推荐的版本落后稳定版 ≥2 个主版本；使用已弃用语法（如 Python 2 的 print 语句）；
- [ ] **最佳实践** → 搜索"【技术名】 best practices 2026"；红旗：AI 方案与社区最新推荐明显冲突（如 ES6 后仍推荐 `var`）；
- [ ] **安全建议** → 搜索"【技术名】 security advisory"；红旗：推荐的配置存在已知 CVE（如 `crypto.createHash('md5')`）。

### 步骤 3：一致性验证——"这段代码内部逻辑自洽吗？"

- [ ] **命名一致性** → 同一概念是否用了不同命名？（第 10 行 `userId`，第 50 行 `user_id`，第 100 行 `uid`）
- [ ] **类型一致性** → 同一变量在不同地方类型是否一致？（声明 string，内部按 number 处理）
- [ ] **逻辑一致性** → 条件判断和后续处理是否匹配？（`if (isValid)` 后却执行错误处理）
- [ ] **依赖一致性** → 导入的模块和实际使用的模块是否一致？（import A，却用 B 的方法）
- [ ] **版本一致性** → `package.json` 版本和代码里用的 API 是否匹配？（依赖 express@4.x，却用 5.x 才有的 API）

### 步骤 4：边界验证——"异常情况和边界条件处理了吗？"

- [ ] **空值处理** → 每个可能为 null/undefined 的变量是否被处理？（直接访问 `obj.property` 不判空）
- [ ] **空集合** → 数组/列表为空时的处理？（`arr[0]` 或 `arr.map()` 前不判断 `arr.length`）
- [ ] **最大值/最小值** → 数值达到上限时的处理？（自增 ID 达 MAX_INT、字符串超长）
- [ ] **并发场景** → 多请求同时操作同一资源？（先读后写、无锁/事务）
- [ ] **超时/中断** → 外部调用超时、用户取消请求？（`await fetch(url)` 无超时设置）

### 步骤 5：可执行验证——"这段代码真的能跑吗？"

- [ ] **最小可运行示例** → 把核心逻辑复制到新文件运行；红旗：缺 import/依赖声明、引用未定义变量/函数；
- [ ] **依赖安装** → 尝试安装 AI 推荐的依赖；红旗：`npm install` 报 "package not found"、peer dependency 冲突；
- [ ] **编译/解释** → 运行编译器或解释器；红旗：语法错误、类型错误、用了目标环境不支持的语法；
- [ ] **单元测试** → 为 AI 生成的函数写最简单的测试；红旗：正确输入下测试仍无法通过。

---

## 2. 各语言/生态快速验证命令

### JavaScript / Node.js

```bash
# 验证 npm 包是否存在
npm view <package-name> versions
# 报错 "404 Not Found" → 包不存在，AI 幻觉

# 验证 Node.js 内置模块 API
node -e "console.log(require('http').createServer)"
# 输出 undefined → API 不存在

# 验证语法（快速编译检查）
node --check your-file.js

# 验证 TypeScript 类型
npx tsc --noEmit --skipLibCheck your-file.ts
# 有类型错误 → AI 生成的类型声明有问题
```

### Python

```bash
# 验证 Python 包是否存在（新版 pip 无 search，建议直接查 pypi.org）
pip index versions <package-name>

# 验证模块可导入 + 某函数是否存在
python -c "import <module>; print(hasattr(<module>, '<func>'))"
# 输出 False → 函数不存在

# 验证语法
python -m py_compile your-file.py
```

### SQL

```bash
# 验证 SQL 语法（PostgreSQL）
psql -c "EXPLAIN <your-sql>"
# 报错 → SQL 语法有问题

# MySQL
mysql -e "EXPLAIN <your-sql>"
```

### Docker / 镜像

```bash
# 验证 Docker 镜像是否存在
docker pull <image-name>:<tag>
# 报错 "not found" → 镜像不存在
```

### 正则表达式

```bash
# 验证正则是否按预期匹配
node -e "console.log(/your-regex/.test('test-string'))"
# 结果与 AI 说法不一致 → 正则可能有问题
```

### 通用

```bash
# 验证某命令/工具是否存在
command -v <tool-name>
# 无输出 → 工具不存在
```

---

## 3. 验证工具书签

| 用途 | 地址 |
|---|---|
| npm 包查询 | https://www.npmjs.com/ |
| Python 包查询 | https://pypi.org/ |
| Docker 镜像查询 | https://hub.docker.com/ |
| Node.js 文档 | https://nodejs.org/docs/ |
| MDN Web 文档 | https://developer.mozilla.org/ |
| PostgreSQL 文档 | https://www.postgresql.org/docs/ |
| Stack Overflow 趋势 | https://survey.stackoverflow.co/ |
| CVE 漏洞查询 | https://cve.mitre.org/ |

---

## 4. 追问 AI 的验证话术

- "你提到的【X】，能给出官方文档的链接吗？"
- "【X】这个 API 在【Y 版本】中是否可用？"
- "如果【Z 条件】不满足，这段代码会怎么处理？"
- "这个方案在【高并发/大数据量/低带宽】场景下表现如何？"
- "除了这个方案，还有什么替代方案？各自的优缺点是什么？"
- "这个配置的安全风险是什么？有没有已知的 CVE？"

---

## 日常习惯养成

- [ ] 看到 AI 给出的具体版本号 → 去官网核对
- [ ] 看到 AI 给出的 API 路径 → 去官方文档核对
- [ ] 看到 AI 给出的配置项 → 去官方配置参考核对
- [ ] 看到 AI 给出的"最佳实践" → 搜索最新社区讨论
- [ ] 看到 AI 生成的代码 → 先读一遍，确保理解每行逻辑
- [ ] 看到 AI 说"这是标准做法" → 追问"哪个标准？来源是什么？"
