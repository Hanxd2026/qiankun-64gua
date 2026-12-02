---
doc_id: QY-DOC-05
title: 标准任务单模板
version: 1.0.3
date: 2026-11-30
status: REVIEW_PENDING
owner: DSH
reviewer: GPT
approver: 用户
scope: 任务单模板
---

# 标准任务单模板

> 本文件定义**任务单**这一唯一合法开工凭证的结构。与 `02_WORKFLOW.md`（流程）、`03_PERMISSION_POLICY.md`（权限）、`07_ACCEPTANCE_POLICY.md`（验收）冲突时，流程与权限以上述文件为准；本文件只负责「任务单怎么写」。

## 1. 用途与使用时机

**任何正式任务在开工前必须先有任务单；没有任务单不得写代码、不得建数据、不得出设计稿、不得剪片、不得建游戏工程。**

| 场景 | 是否必须建任务单 | 说明 |
|---|---|---|
| 新建/修改任何文件（含文档自身） | 必须 | 文档修订也走任务单，只读盘点除外 |
| 产出数据版本（卦表、文案、素材清单） | 必须 | 数据变更须可回溯到 task_id |
| 视觉稿、动画、视频、游戏原型 | 必须 | 含探索性原型，先建 BACKLOG 再升 SPEC_READY |
| 只读调研、盘点、评估 | 建议 | 可先用 BACKLOG 记录，产出即封存 |
| 一次性口头答疑、不落盘 | 不需要 | 一旦落盘即升级为任务 |

任务单的三个作用：① 把「要做什么」固定成可审查的文字；② 把「允许写哪里」限制在 `write_scope` 内；③ 让审查与验收有可对照的基准。**聊天记录、口头约定、临时消息一律不构成任务依据。**

## 2. 文件命名与编号

- 任务单正文落盘：`docs/tasks/<task_id>.md`（一任务一文件）。
- 任务登记簿：`docs/tasks/REGISTRY.md`，每行一条（task_id / 标题 / 状态 / 责任人 / 更新时间），随状态变更同步。
- `task_id` 规则：`QY-<域>-<三位序号>`，序号从 `001` 起、单域内不复用、不复用已归档编号。

| 域代码 | 含义 | 典型产物 |
|---|---|---|
| FRM | 框架（文档、流程、模板、测试器） | 本文件、`tests/validate_framework.py` |
| VIS | 视觉（设计规范、视觉稿、组件） | `design/` 下规范与稿 |
| DAT | 数据（卦表、知识条目、校验） | `data/` 下数据与校验脚本 |
| ANI | 动画（分镜、动效、导出） | `animation/` 工程与导出 |
| VID | 视频（模板、成片、剪辑记录） | `video/` 成片与制作记录 |
| GAM | 游戏（互动学习原型、关卡） | `game/` 原型 |
| WEB | 网站联动（与现有站点对接） | 接口约定、联动脚本（**不直接改生产**） |
| OPS | 运维（环境、备份、发布、清理） | 运维记录、回滚方案 |

命名禁止：空格、版本号后缀（`_v2`、`_final`、`_new`）。任务单与代码/资产文件用 ASCII 文件名；面向人的报告允许中文文件名，但必须登记在 `reports/README.md` 索引中。版本由 frontmatter/字段记录，不靠文件名区分。

## 3. 任务状态枚举

**以下 8 个状态不得增删、不得改名、不得自造同义词**（如禁止写 `DONE`、`WIP`、`待办`）：

`BACKLOG` / `SPEC_READY` / `APPROVAL_PENDING` / `IMPLEMENTING` / `REVIEW_PENDING` / `ACCEPTED` / `HOLD` / `REJECTED`

| 从 | 到 | 触发条件 | 必须存在的产物 | 谁能改状态 |
|---|---|---|---|---|
| BACKLOG | SPEC_READY | 第 4 节必填字段（除结果/审查/批准）全部填齐，开工前清单通过 | 任务单 v1.0 | DSH 提交，GPT 确认 |
| SPEC_READY | APPROVAL_PENDING | 任务触碰生产、跨权限域、或用户要求预审 | 任务单 + 影响与风险段 | GPT 置位 |
| SPEC_READY | IMPLEMENTING | 仅限 `02` §9 低风险文档修正（须注明依据），或用户已当场批准 | 任务单 + 例外依据/批准记录 | DSH（例外）/ 用户（批准） |
| APPROVAL_PENDING | IMPLEMENTING | 用户批准 | 批准状态=已批准 + 日期 | 用户 |
| IMPLEMENTING | REVIEW_PENDING | 预期输出齐备 + 测试证据齐备 + 提交前清单通过 | 任务单（补完执行结果/测试证据）+ 证据文件 | DSH |
| REVIEW_PENDING | ACCEPTED | 审查结论 PASS **且** 用户 L3 批准 | 审查单（`06` 格式）+ 批准记录 | 用户（GPT 出结论，无权置 ACCEPTED） |
| REVIEW_PENDING | IMPLEMENTING | 审查 FAIL/HOLD 且判定为可修 | 审查单 + Finding 清单 | GPT |
| 任意 | HOLD | 前置条件缺失、越界嫌疑、等待用户决策 | HOLD 原因 + 解除条件 | GPT 或用户 |
| HOLD | 原状态 | 解除条件满足且留证 | 解除证据 | GPT 确认后由 DSH 恢复 |
| 任意 | REJECTED | 目标不成立、超出章程范围、用户否决 | 驳回理由 | 用户（GPT 可建议，DSH 无权） |

**硬约束**：DSH 不得自行置 `ACCEPTED`；DSH 不得把审查结论写成 `PASS`；`HOLD` 不是「暂停一下」的口语，必须写明解除条件。

## 4. 任务单字段表

必填 = 提交 `SPEC_READY` 前必须非空；带 † 的字段在 `IMPLEMENTING → REVIEW_PENDING` 前必须补完。

| 字段名 | 必填 | 填写要求 | 示例 |
|---|---|---|---|
| `task_id` | 是 | 按第 2 节规则，与文件名一致 | `QY-DAT-002` |
| 来源 / 交办文件 | 是 | `用户`，或 GPT 命令/正式文件编号（见 `docs/gpt/REGISTRY.md`）；命令类任务必填 | `用户`；或 `QY-COLLAB-001` |
| 任务目标 | 是 | 一句话 + 可观察的成功状态；不超过 3 句，不写实现方案 | 产出六十四卦数据 v0.2，字段齐全且通过校验器 |
| 输入资料 | 是 | 逐条列 路径 + 版本 + 哈希（sha256 前 12 位即可）；无输入写「无」 | `data/64gua_v0.1.json` v0.1 sha256 `a1b2c3d4e5f6` |
| 执行范围 | 是 | 说明做什么，并显式给出 `write_scope`（允许写入的路径前缀，多个用 `;` 分隔）；**只写相对项目根的路径** | `write_scope: data/64gua_v0.2.json; reports/` |
| 禁止事项 | 是 | 至少 2 条：明确禁改的文件/目录、禁止的外部动作 | 禁止修改 `docs/`；禁止访问生产站点 |
| 预期输出 | 是 | 文件清单（路径 + 格式）逐条列出；不写「相关文件若干」 | `data/64gua_v0.2.json`（json）、`reports/` 校验日志（txt） |
| 验收条件 | 是 | ≥3 条、可判定、可复现；每条给判定方式。**禁止「效果好」「高级」「自然」等主观词** | 校验器退出码为 0；64 条卦记录字段无缺失 |
| 执行结果 † | 是 | 完成后填：实际产出清单 + 与预期的差异（无差异写「无」） | 产出 2 个文件；差异：未生成缩略图（见风险） |
| 测试证据 † | 是 | 命令全文 + 退出码 + 输出摘要（≤5 行）+ 证据文件路径 | `python tests/validate_framework.py` → 0；`reports/2026-11-30_validate.log` |
| 交付 commit † | 是 | 完整 40 位 SHA + commit URL（推送后回填）；短 SHA 无效 | `0c9570cac08551b94f9f8a8551bb2dc44f4fa5b9` |
| GPT 审查意见 † | 是 | 结论枚举 `PASS/FAIL/HOLD/UNKNOWN` + 问题编号清单；未审即写 `UNKNOWN（尚未审查）` | `UNKNOWN（尚未审查）` |
| 用户批准状态 † | 是 | `未提交/待批准/已批准/已驳回` + 日期（未提交则写「—」） | 未提交 — |
| 状态 | 是 | 第 3 节枚举之一 | `REVIEW_PENDING` |
| 责任人 | 是 | 执行人；多人时写明主责人 | DSH |
| 审查人 | 是 | 默认 GPT；不得由责任人兼任 | GPT |
| 依赖任务 | 是 | 前置 task_id 列表；无则写「无」 | `QY-FRM-001` |
| 风险与回滚 | 是 | 至少 1 条真实风险 + 回滚动作（撤销哪些文件、如何恢复） | 数据覆盖旧版 → 回滚：从 `data/backup/` 还原 |
| 版本/日期 | 是 | 任务单版本（1.0.0 起）+ 日期；每次实质修改 +0.1.0 | 1.0.0 / 2026-11-30 |

## 5. 完整已填样例

以下为可直接复制为 `docs/tasks/QY-FRM-001.md` 的完整任务单（真实示例，非虚构结论）。

```markdown
---
task_id: QY-FRM-001
title: 项目框架搭建（QY-TEAM-001 交付）
version: 1.0.0
date: 2026-11-30
status: REVIEW_PENDING
owner: DSH
reviewer: GPT
depends_on: 无
---

## 1. 任务目标

在项目根建立一套可长期协作的框架文档与自测器，使后续产品任务有明确的任务单、审查与验收依据。成功状态：`docs/` 11 份文档 + `README.md` + `tests/validate_framework.py` 全部落盘，校验器退出码 0。

## 2. 输入资料

| 路径 | 版本 | sha256（前 12 位） |
|---|---|---|
| 用户执行令 QY-TEAM-001（会话内文本，未落盘） | v1.0 | — |
| `D:\AI 易经大数据决策系统\qiankun-youshu\`（只读参考） | git HEAD `5e71bf43b831` | — |
| `D:\ai-output\乾坤有数\视觉Brief-六十四卦动画-2026-11-01.md` | 2026-11-01 | `42145e946b70` |
| `D:\ai-output\乾坤有数\交付稿-十二消息卦-脚本与规格-2026-11-30.md` | 2026-11-30 | `c0f27008099b` |
| `D:\ai-output\乾坤有数\游戏\data\64gua.json`（只读候选） | 2026-11-30 21:12 | `130497844690` |

> 输入资料未给版本/哈希者，本任务单如实标注「未标注」，不代填。

## 3. 执行范围

- 做什么：新建 `README.md`、`docs/` 下 11 份文档、`tests/validate_framework.py`、各目录占位 `README.md`。
- `write_scope: README.md; docs/**; tests/**; reports/**; data/README.md; design/README.md; animation/README.md; video/README.md; game/README.md`

## 4. 禁止事项

1. 禁止修改 `D:\AI 易经大数据决策系统\qiankun-youshu\` 下任何文件；禁止修改 `D:\ai-output\乾坤有数\` 下任何文件。
2. 禁止写入 D:、E: 盘；禁止部署、禁止对外发布、禁止建站。
3. 禁止新建六十四卦数据文件（本阶段只定标准，不产数据）。
4. 禁止在文档中把未审查结论写成 PASS。

## 5. 预期输出

| 路径 | 格式 | 说明 |
|---|---|---|
| `README.md` | md | 框架入口 |
| `docs/00_PROJECT_CHARTER.md` … `docs/10_DATA_STANDARD.md` | md | 11 份文档 + 索引 |
| `tests/validate_framework.py` | py | 框架一致性校验器 |
| `docs/tasks/REGISTRY.md` + `docs/tasks/QY-FRM-001.md` | md | 任务登记簿与任务单 |
| `reports/00_环境审计报告_2026-11-30.md`、`01_框架验收包_2026-11-30.md`、`02_文件清单与基线_2026-11-30.md`、`reports/_baseline.json` | md/json | 审计、验收包、文件清单、基线 |

## 6. 验收条件

1. `docs/` 下 11 份文档 + `README.md` 存在，且每份文档有完整 frontmatter（九个键齐全）。
2. 全部文档标题与 `docs/README.md` 索引表逐条对应，无缺项、无多余项。
3. 全部文档状态为 `REVIEW_PENDING`，不存在 `ACCEPTED`。
4. 校验器 `tests/validate_framework.py` 退出码为 0。
5. 校验器对「删除任一必填 frontmatter 键」的负向用例报错（退出码 1）。
6. 框架目录内无 D:/E: 盘路径出现在「写入目标」位置。
7. 全部文档末尾有「变更记录」表与签署行。

## 7. 执行结果

实际产出：`README.md` 1 份；`docs/` 11 份 + `docs/README.md` 1 份 + `docs/tasks/` 2 份；7 个目录占位 `README.md`；`tests/validate_framework.py` 1 份；`reports/` 下 00/00b/01/02/03/04 + `_baseline.json` + 校验日志（复审报告 03b 已生成：`reports/03b_独立复核-复审_2026-11-30.md`）。
与预期差异：`reports/03_独立复核` 为附加产物（独立核实，非原计划），其余无差异。

## 8. 测试证据

- 命令：`& 'D:\Program Files\Python314\python.exe' tests\validate_framework.py --log reports\validate_framework_2026-11-30.log`
- 退出码：`0`
- 输出摘要：`CHECK required_files OK 23 个文件齐全` / `CHECK frontmatter OK 21/21 通过` / `CHECK secrets OK 未发现明文凭据特征` / `RESULT: PASS (0 failures, 9 checks)`
- 负向自测：`--self-test` → `SELF-TEST: PASS (缺失 frontmatter 键可被检出)`
- 证据文件：`reports/validate_framework_2026-11-30.log`

## 9. GPT 审查意见

`UNKNOWN（尚未审查）` — 审查单待建，问题清单编号待出。

## 10. 用户批准状态

`未提交`（—）

## 11. 风险与回滚

- 风险 1：文档间规则冲突（如状态枚举与流程文档不一致）。回滚/处置：登记到 `08_CURRENT_STATUS.md` 未决事项，由 GPT 裁决后统一改一处。
- 风险 2：框架建在会话工作区，最终落点未定（决策项 QY-D-01）。回滚/处置：纯文件移动，正文全部相对路径，搬迁不改内容。
- 回滚动作：整体删除 `qiankun-64gua/` 即可回到开工前状态（本任务零侵入既有路径）。
```

## 6. 填写检查清单

**开工前（5 条，全部为「是」才可进 IMPLEMENTING）**

1. `task_id` 已按第 2 节规则分配，且未与已有任务重号。
2. 任务目标可被第三方复述，且不含实现方案与效果承诺。
3. `write_scope` 已写出，且每个待写文件都落在某个前缀内（无前缀覆盖 → 不通过）。
4. 禁止事项已明确写出「不能改哪些既有路径」。
5. 验收条件 ≥3 条，每条都能用命令或肉眼比对判定，无主观词。

**提交前（6 条，全部为「是」才可进 REVIEW_PENDING）**

1. 执行结果已填「实际产出 + 与预期差异」，差异为空也写「无」。
2. 测试证据含命令、退出码、输出摘要、证据文件路径四项，缺一不可。
3. 复跑同一命令得到同一退出码（可复现性）。
4. 实际写入文件全部在 `write_scope` 内；越界写入须在差异中主动披露。
5. GPT 审查意见字段已填，未审查时如实写 `UNKNOWN（尚未审查）`，未伪造 PASS。
6. 任务单版本号与日期已更新，`REGISTRY.md` 同步到当前状态。

## 7. 反例（禁止这样写）

| 反例 | 错误点 | 正确写法 |
|---|---|---|
| 验收条件写「页面效果高级、观感自然」 | 主观、不可判定，审查与验收无法对齐 | 「手机 375×667 下正文最小字号 ≥16px；首屏 1 秒内可读出卦名」 |
| 不写 `write_scope`，只写「改一下相关文件」 | 无边界 → 无法判断是否越界，回滚范围不明 | `write_scope: game/prototype/**; reports/` |
| 未经审查就把 GPT 审查意见填成 `PASS` | 伪造审查结论，等于绕过独立验收 | `UNKNOWN（尚未审查）`，PASS 只能由 GPT 在审查单中给出 |
| 用聊天记录/截图代替任务单 | 无版本、无责任人、无验收口径，无法回溯 | 落盘 `docs/tasks/<task_id>.md` 并在 `REGISTRY.md` 登记 |
| 一次任务单里塞 5 件不相干的事 | 范围不可控，验收条件互相干扰 | 拆成多条任务单，用「依赖任务」串联 |

## 变更记录

| 版本 | 日期 | 变更 | 签署 |
|---|---|---|---|
| 1.0.0 | 2026-11-30 | 首版 | DSH |
| 1.0.1 | 2026-11-30 | 按独立复核 03/03b 修正：九键、报告计数去数字、样例证据回填 | DSH-8138cdf7 |
| 1.0.2 | 2026-12-01 | 接入 QY-COLLAB-001：任务单增「来源/交办文件」字段 | DSH-8138cdf7 |
| 1.0.3 | 2026-12-02 | 接入 CMD-2026-12-02-001：任务单增「交付 commit」字段 | DSH-8138cdf7 |

> 签署：DSH 子代理（QY-TEAM-001 委派） · 2026-11-30
