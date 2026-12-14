# LarkOps

**把飞书多维表格变成 AI 研发指挥部。**

> 别再追着 Claude Code / Codex / Cursor 改代码。  
> 给它一张任务网：主任务管结果，子任务管交付，BUG 管缺陷，文档管证据，规范管决策。

![LarkOps architecture](assets/architecture.svg)

[![Version](https://img.shields.io/badge/version-0.1.0-black)](VERSION)
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Skill](https://img.shields.io/badge/Agent%20Skill-Claude%20Code%20%7C%20Codex%20%7C%20Cursor-111)](SKILL.md)

---

## 为什么是 LarkOps

AI 写代码越来越快，但项目还是会乱：

- 需求在聊天里，任务在脑子里，BUG 在截图中，文档在 Downloads 里；
- 同一个问题改了三遍，没人记得上一版为什么失败；
- AI 说“已完成”，但你没有证据；
- 项目越做越大，上下文一丢，连“下一步做什么”都要重新问。

LarkOps 不是再做一个看板，而是把**项目运转的五个对象**放进同一张关系网：

```text
项目总账（主任务：结果）
  ├── 子任务（交付物）
  │     ├── 文档库（方案 / 证据 / 测试报告）
  │     └── BUG（缺陷 / 回归）
  ├── 文档库（主任务级方案）
  └── 规范与定义（决策 / 门禁 / 字段约定）
```

这张网在飞书多维表格里，AI 能读、能写、能回读；人也能一眼看懂。

## 这不是“模板”，是跑出来的

LarkOps 来自一个真实产品项目：**相册归位 / Looki**（macOS 本地 AI 照片整理）。

截至 2026-12-14，这个 Base 里已经有：

| 表 | 记录数 | 作用 |
|---|---:|---|
| 项目总账 | 34 | 26 个主任务，从 V1 到 V1.1 |
| 子任务 | 457 | 需求、设计、开发、测试、运营 |
| BUG | 151 | 真机缺陷、回归、技术封存 |
| 文档库 | 333 | 方案、调研、测试报告、复盘 |
| 规范与定义 | 74 | 字段、门禁、话术、设计基准 |

它不是“先写方法论再找案例”，而是**先在一个会踩坑的项目里跑出来，再抽成 Skill**。

## 五张表

| 表 | 一句话 | 关键字段 |
|---|---|---|
| 项目总账 | 这个项目为什么做、做到什么算完 | 编号、名字、一句话、验收标准、阶段、优先级、子任务明细 |
| 子任务 | 谁在什么时候交付什么 | 编号、子任务、上级子任务、状态、类型、处置、证据、V1阻断 |
| BUG | 哪里坏了、怎么复现、修了没有 | 编号、严重度、复现步骤、根因、修复版本、关联子任务 |
| 文档库 | 证据在哪、最新版是哪一版 | 文档、类型、状态、版本、关联任务编号、在线链接 |
| 规范与定义 | 我们约定怎么做事 | 编号、名称、类别、版本、适用范围、正文/链接 |

完整字段见 [`references/five-tables.md`](references/five-tables.md)。

## 三条回路

### 每日 10 分钟

1. 只看 `进行中` 和 `P0/P1 待开始`。
2. 选一个最低编号、无阻塞的 P0，设为进行中。
3. 做完先写证据，再改状态。
4. 新问题建 BUG 或子任务，不塞进当前任务。
5. 日终回执：哪张表、几条、rev 多少。

### 每周 30 分钟

1. 扫 `进行中` 超过 7 天的子任务：拆、降级、封存。
2. 扫没有验收标准的 `待开始`：补或删。
3. 扫 BUG：P0/P1 清零，重复合并。
4. 更新主任务的阶段、证据、最近更新。
5. 把新坑写进 `规范与定义`。

### 发布门禁

`设计门禁 → 开发门禁 → 测试门禁 → 发布门禁 → 复盘门禁`

P0/P1 BUG 不清零，不发布；没有回滚方案，不发布；没有复盘，不算完成。

## 竞品调研流水线（Q/R/S/T）

LarkOps 还内置一条“全量竞品调研”流水线：

| 阶段 | 产出 | 工具 |
|---|---|---|
| Q | 官网/商店页素材、卖点矩阵 | Crawl4AI |
| R | 价格、免费档、试用、设备、购买路径 | Playwright + Jina Reader |
| S | 评论原声、渠道地图、售卖方案 | MCP Filesystem + customer-research |
| T | 独家优势、免费体验、技术差距、调整建议 | 综合 Q/R/S + 当前代码 |

**缺工具先装，不要跳过。** Jina 不可达时，用 Playwright 正文降级，并在报告里注明；不能把降级结果冒充 Jina 输出。

## 快速开始（10 分钟）

1. 在飞书里新建一个多维表格，按 [`templates/base-schema.json`](templates/base-schema.json) 建五张表。
2. 把 [`examples/photo-organizer.md`](examples/photo-organizer.md) 当样例，建第一条主任务。
3. 用 [`scripts/task_tree.py`](scripts/task_tree.py) 从 `plan.json` 生成 `main.json` 和 `subtasks.json`。
4. 用 lark-cli 写入：

```bash
lark-cli base +record-upsert \
  --base-token "$BASE_TOKEN" \
  --table-id "$MAIN_TABLE_ID" \
  --json @main.json \
  --as user --format json

lark-cli base +record-batch-create \
  --base-token "$BASE_TOKEN" \
  --table-id "$SUBTASK_TABLE_ID" \
  --json @subtasks.json \
  --as user --format json
```

5. 每天跑“每日 10 分钟”；7 天后，你会知道它值不值。

完整命令见 [`SKILL.md`](SKILL.md) 的「lark-cli 速查」。

## 版本

| 版本 | 日期 | 变更 |
|---|---|---|
| 0.1.0 | 2026-12-14 | 首个可用版：五表、任务树、状态机、门禁、Q/R/S/T、版本化 |

版本规则见 [`references/versioning.md`](references/versioning.md)。

## 适合谁

- 一个人 + 多个 AI Agent 的独立开发者；
- 2-10 人小团队，已经有飞书，但项目数据散落；
- 想把“项目管理”从聊天记录变成可复用资产的人；
- 做 Vibe Coding，但不想每次都从零解释上下文的人。

不适合：只想要一个待办清单的人；不愿写验收标准的人；把 Base 当 Excel 用的人。

## Roadmap

- **v0.2**：`larkops audit`——扫描 Base 里的孤儿任务、无证据完成、重复 BUG。
- **v0.3**：`larkops report`——自动生成周报/版本复盘。
- **v0.4**：多项目模板与团队权限。
- **v1.0**：可插拔的 Agent 适配层（Claude Code / Codex / Cursor）。

## 关于老杨

前美团产品经理，十年产品经验。现在用 AI + 飞书 Base 做自己的产品，也接管理咨询和软件定制开发。

**自媒体矩阵：**

- 公众号：**跟着老杨探索创新&谋幸福**
- 小红书：**跟着老杨探索创新&谋幸福！**
- 视频号：**跟着老杨探索创新&谋幸福**
- 抖音：**跟着老杨谋幸福！**
- B站：**跟着老杨谋幸福**
- 微信：**OMG_European**（加好友请备注来意）

如果 LarkOps 帮你少丢一次上下文，欢迎 Star；也欢迎把它改成你自己的研发指挥部。

## License

MIT。见 [`LICENSE`](LICENSE)。

> 说明：LarkOps 是个人开源项目，不是飞书/字节跳动官方产品。飞书、Lark、多维表格是其各自权利人的商标。
