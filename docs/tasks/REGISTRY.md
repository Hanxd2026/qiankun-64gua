---
doc_id: QY-TASKS-REGISTRY
title: 任务登记簿
version: 1.3.0
date: 2026-11-30
status: REVIEW_PENDING
owner: DSH
reviewer: GPT
approver: 用户
scope: 任务索引
---

# 任务登记簿（REGISTRY）

> 规则：**一任务一文件**（`docs/tasks/<task_id>.md`），本表只做索引；状态变更时同步更新本表与任务单。
> 状态枚举见 `docs/02_WORKFLOW.md`：`BACKLOG / SPEC_READY / APPROVAL_PENDING / IMPLEMENTING / REVIEW_PENDING / ACCEPTED / HOLD / REJECTED`。
> 没有登记的任务 = 未授权任务。

## 当前任务

| task_id | 标题 | 状态 | 责任人 | 审查人 | write_scope | 依赖 | 更新时间 |
|---|---|---|---|---|---|---|---|
| QY-FRM-001 | 项目框架搭建（QY-TEAM-001 交付） | REVIEW_PENDING | DSH | GPT | `README.md; docs/**; tests/**; reports/**; data/README.md; design/README.md; animation/README.md; video/README.md; game/README.md` | 无 | 2026-11-30 |
| QY-FRM-002 | GPT 独立审查前置条件修复（R1–R6） | REVIEW_PENDING | DSH | GPT | `README.md; VERSION; docs/**; reports/**; tests/**` | QY-FRM-001 + CMD-2026-12-02-002 | 2026-12-02 |
| QY-AUTO-001 | GitHub 白天自动监控（Phase A） | REVIEW_PENDING | DSH | GPT | `.github/workflows/**; scripts/**; tests/**; reports/automation/**; reports/10；docs/gpt/CMD-2026-12-02-003.md; docs/tasks/QY-AUTO-001.md; docs/tasks/REGISTRY.md; docs/gpt/REGISTRY.md; VERSION; README.md; docs/08_CURRENT_STATUS.md` | QY-FRM-002 + CMD-2026-12-02-003 | 2026-12-02 |
| QY-AUTO-002 | Phase A 可靠性补强与漏审风险排查（第一阶段） | REVIEW_PENDING | DSH | GPT | `docs/gpt/CMD-2026-12-02-004.md; docs/tasks/QY-AUTO-002.md; docs/tasks/REGISTRY.md; docs/gpt/REGISTRY.md; reports/11; reports/12; reports/13; reports/10; reports/README.md; VERSION; README.md; docs/08_CURRENT_STATUS.md` | QY-AUTO-001 + CMD-2026-12-02-004 | 2026-12-02 |

## 状态统计（截至 2026-12-02）

| 状态 | 数量 |
|---|---|
| BACKLOG | 0 |
| SPEC_READY | 0 |
| APPROVAL_PENDING | 0 |
| IMPLEMENTING | 0 |
| REVIEW_PENDING | 2 |
| ACCEPTED | 0 |
| HOLD | 0 |
| REJECTED | 0 |

## 后续任务（占位，需 GPT 出规格、用户批准后才进 SPEC_READY）

| 候选 task_id | 标题 | 状态 | 前置 |
|---|---|---|---|
| QY-VIS-001 | 视觉体系 v0.1（Token + 6 张样板 + A/B 方向对比） | BACKLOG | QY-FRM-001 ACCEPTED；QY-D-02 裁决 |
| QY-DAT-001 | 64 卦数据 v1 审计与定稿 | BACKLOG | QY-FRM-001 ACCEPTED；QY-D-03 裁决 |
| QY-ANI-001 | 单卦 15s 动画样板 | BACKLOG | QY-VIS-001 ACCEPTED |
| QY-VID-001 | 十二消息卦 15s 循环片 | BACKLOG | QY-VIS-001 ACCEPTED |
| QY-GAM-001 | 八宫寻踪 MVP | BACKLOG | QY-DAT-001 ACCEPTED |
| QY-WEB-001 | 网站只读联动方案 | BACKLOG | P5 前置条件满足 |

## 变更记录

| 版本 | 日期 | 变更 | 签署 |
|---|---|---|---|
| 1.0.0 | 2026-11-30 | 首版登记（含 QY-FRM-001） | DSH-8138cdf7 |
| 1.1.0 | 2026-12-02 | 登记 QY-FRM-002（REVIEW_PENDING）；交付锚点改为 commit SHA | DSH-8138cdf7 |
| 1.2.0 | 2026-12-02 | 登记 QY-AUTO-001（Phase A，REVIEW_PENDING） | DSH-8138cdf7 |
| 1.3.0 | 2026-12-02 | 登记 QY-AUTO-002（第一阶段，REVIEW_PENDING） | DSH-8138cdf7 |

> 签署：DSH-8138cdf7 · 2026-11-30
