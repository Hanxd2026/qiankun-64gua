---
task_id: QY-AUTO-002
title: Phase A 可靠性补强与漏审风险排查（调查/设计，第一阶段）
version: 1.0.3
date: 2026-12-02
status: REVIEW_PENDING
owner: DSH
reviewer: GPT
approver: 用户
write_scope: docs/gpt/CMD-2026-12-02-004.md; docs/tasks/QY-AUTO-002.md; docs/tasks/REGISTRY.md; docs/gpt/REGISTRY.md; reports/11_schedule根因调查_2026-12-02.md; reports/12_漏审风险与状态模型_2026-12-02.md; reports/13_报告10修订方案_2026-12-02.md; reports/10_自动化监控PhaseA_2026-12-02.md; reports/README.md; VERSION; README.md; docs/08_CURRENT_STATUS.md
depends_on: QY-AUTO-001
---

# QY-AUTO-002 · Phase A 可靠性补强与漏审风险排查（第一阶段）

## 1. 任务目标

按 GPT 令 `CMD-2026-12-02-004` 做调查与设计：schedule 未触发根因、连续提交漏审风险、新状态模型、测试设计、报告 10 修订；**本阶段不改监控脚本与工作流**。

## 2. 输入资料

| 来源 | 说明 |
|---|---|
| `docs/gpt/CMD-2026-12-02-004.md` | 本任务唯一规格（GPT 原文） |
| 基线 `b755445638098041b6a0c45f0d72d0686b630e50` | 上一交付锚点 |
| `scripts/github_monitor.py`、`.github/workflows/repository-monitor.yml` | 被调查对象（只读） |

## 3. 执行范围

- 调查、设计、文档与报告；**不改** `scripts/github_monitor.py`、workflow、状态模型实现。
- write_scope 见 frontmatter；未触碰网站/生产/数据/交易。

## 4. 禁止事项

1. 不实施 GPT 自动唤醒、不调用 OpenAI API、不新增凭据。
2. 不改脚本/工作流（本阶段）。
3. 不把 QY-AUTO-001 / QY-FRM-002 标 ACCEPTED。
4. 不把 DSH 自测当 GPT 审查。
5. 不把人工 dispatch 冒充 schedule。

## 5. 预期输出

| 路径 | 内容 |
|---|---|
| `reports/11_schedule根因调查_2026-12-02.md` | 任务 A：证据、根因分类、cron 建议 |
| `reports/12_漏审风险与状态模型_2026-12-02.md` | 任务 B：现状风险、新状态模型、测试设计、拟改文件（**v1.1.2，按 GPT L2 两轮 Finding 修订**） |
| `reports/13_报告10修订方案_2026-12-02.md` | 任务 C：报告 10 修订清单与结果 |
| `reports/10_自动化监控PhaseA_2026-12-02.md` | 按任务 C 修订（仅文档） |

## 6. 验收条件

对应 GPT §六 1–7：根因证据与分类、漏审分析、状态模型、测试设计、报告修订、文件清单、完整 SHA；且本阶段无脚本/工作流改动。

## 7. 执行结果

- 三份报告与报告 10 修订已完成；脚本/工作流零改动（`git diff --name-only` 可核）。
- **R1 修订**：重写 `reports/12`（v1.1.0）；**GPT L2 两轮修订**：v1.1.1（F-01/02/03 首轮）、v1.1.2（第二轮补充完整性/阻断/恢复/迁移/排序）；两轮均只改文档，未改脚本/workflow/state。
- schedule 结论：**UNKNOWN**（未观察到真实 schedule 运行）；cron 调整仅建议，未实施。
- 新状态模型与测试设计已提交；GPT L2 裁定 **HOLD**（F-AUTO002-01/02/03），本版已按三项 Finding 补足文档，等待再次复审。

## 8. 测试证据

见 `reports/12` §4 的测试设计与预期；本阶段不改代码，故未新增运行测试。

## 8.2 GPT R1 审查与本次修订（2026-12-02）

GPT 对第一阶段出具 `QY-AUTO-002-R1`，裁定：第一阶段基本完成，但**新状态模型暂不批准实施**；本次只修订设计，不改脚本/workflow/状态文件。三项修正：

1. **R1 迁移不得丢失现有待审**：按 `pending_review_status` 判断，`GPT_REVIEW_PENDING` 必须迁入队列，即使 `pending_review_sha == last_processed_sha`；无法判定 → `MIGRATION_HOLD`；补真实状态迁移测试。
2. **R2 分页固定 HEAD 快照**：扫描开始取一次 main HEAD，后续分页固定 `sha=<head_sha>`；找不到 anchor → `GAP_DETECTED`；扫描期间新提交留待下一轮；补对应测试。
3. **R3 已审查历史持久化**：定义 `reviewed.items`（SHA + review_id + reviewed_at + verdict），完成后移出 queue，防重复入队，历史上限 2000，达到上限 `HISTORY_CAP_HOLD` 不静默删除。

落实位置：`reports/12` §2.3/§2.4/§3/§4（T11–T14）/§7。

## 8.3 GPT L2 复审意见（QY-AUTO-002-R1-GPT-L2，2026-12-02）

**裁定：HOLD。状态模型 v2：NOT APPROVED（无代码实施授权）。**

三项 Finding（均 P1）：

| Finding | 内容 | 本版回应 |
|---|---|---|
| F-AUTO002-01 | 跨文件事务与崩溃恢复未定义 | `reports/12` §2.4：报告先落盘 + `review_txn` 两阶段 + C1–C8 恢复表 + 唯一键 SHA；明确“只有完整报告才可写 reviewed” |
| F-AUTO002-02 | 迁移边界测试不足；“status 待审但 SHA 空”未定义 | `reports/12` §3.2 增加矛盾输入→`MIGRATION_HOLD`；§3.4 补 M1–M8 矩阵 |
| F-AUTO002-03 | 队列状态/全局 pending 转换语义不完整 | `reports/12` §2.5 转换表 + Q1–Q5：严格 FIFO、队首完成转下一条 DEFERRED、空队列同步、重复 DEFERRED 保留、非 PASS 仍入 reviewed+followups |

其他裁定：

- 审查锚点：`reports/REVIEW-ANCHORS.md` 补 QY-AUTO-002（基线 `3d20f0b…`、实质修订 `baccd4c…`、状态 `GPT L2 HOLD`）。
- schedule：仍 `UNKNOWN`；不修改 cron；不将 dispatch 当 schedule。
- 授权边界：只允许改 `reports/12`、本任务单、`reports/REVIEW-ANCHORS.md`、`reports/README.md`、`docs/08_CURRENT_STATUS.md`；禁止改脚本/workflow/状态文件；禁止迁移/Phase B/C。

本版只做上述文档修订，等待 GPT 再次独立复审。

## 8.4 GPT L2 第二轮复审（2026-12-02）

**裁定：HOLD（状态模型 v2：NOT APPROVED，无代码实施授权）。**

确认通过：`review_txn`+C1–C8、M1–M8、Q1–Q5、QY-AUTO-002 锚点、仅文档变更。仍 OPEN 的三项 P1 已在本版回应：

| Finding | 第二轮要求 | 落实 |
|---|---|---|
| F-AUTO002-01 | 报告完整性规则；C2 全局阻断；PREPARED 前置；原子写步骤；不一致负向测试 | `reports/12` §2.4.6–§2.4.10（X1–X6） |
| F-AUTO002-02 | M3 `deferred_at` 缺失；迁移负向测试；已审查分支合法性；不破坏 v1 | §3.6–§3.8（N1–N8）；明确 v1“已审查”分支不可达 |
| F-AUTO002-03 | 不只用 committed_at；拓扑顺序；committed_at 用途；确定性；测试 | §2.5.4（DAG+拓扑+确定性）+ O1–O6 |

锚点同步：`reports/REVIEW-ANCHORS.md` 增最新交付 `aaea4da…`/实质修订 `48b0981…`，保留历史 `3d20f0b…`、`baccd4c…`。
任务状态保持 `REVIEW_PENDING`；仍不改脚本/workflow/state，不迁移，不启用 Phase B/C。

## 9. GPT 审查意见

`UNKNOWN（尚未审查）`

## 10. 用户批准状态

`未提交`

## 11. 风险与回滚

- 报告 10 仅文档修订，可 revert；代码/工作流未动，无运行风险。
- 若 GPT 否决方案，按 `reports/13` 回退清单处理。

> 签署：DSH-8138cdf7 · 2026-12-02

## 12. 本次实际修改文件（GPT L2 第二轮修订）

| 文件 | 说明 |
|---|---|
| `reports/12_漏审风险与状态模型_2026-12-02.md` | v1.1.1 → v1.1.2：§2.4.6–2.4.10（完整性/阻断/前置/原子写/X1–X6）、§2.5.4（拓扑排序+O1–O6）、§3.6–3.8（deferred_at/N1–N8/不可达分支）、§9 逐项回应 |
| `docs/tasks/QY-AUTO-002.md` | v1.0.3：记录第二轮 HOLD、三项 Finding 回应、v1.1.2 同步 |
| `reports/REVIEW-ANCHORS.md` | v1.0.3：新增最新交付 `aaea4da…`（实质修订 `48b0981…`），保留历史锚点 |
| `reports/README.md` | 报告 12 索引更新为 v1.1.2 |
| `docs/08_CURRENT_STATUS.md` | v1.0.12：登记第二轮 HOLD |

**未修改**：`scripts/github_monitor.py`、`.github/workflows/repository-monitor.yml`、`reports/automation/monitor_state.json`；未改 cron、未迁移、未启用 Phase B/C。

本次提交 SHA：`35de9f0718cdfbfe0ce09224f6427c55167f48d1`（本任务单回填提交为其后续提交）
