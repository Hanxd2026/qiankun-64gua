---
doc_id: QY-DOC-INDEX
title: docs 目录索引
version: 1.0.0
date: 2026-11-30
status: REVIEW_PENDING
owner: DSH
reviewer: GPT
approver: 用户
scope: 文档索引
---

# docs 目录索引

> 全部文档状态均为 **REVIEW_PENDING**（待 GPT 独立审查、待用户批准）。状态枚举见 `07_ACCEPTANCE_POLICY.md`。

| 编号 | 文件 | 内容 | 权威性 |
|---|---|---|---|
| 00 | `00_PROJECT_CHARTER.md` | 项目总章程：定位、范围、成功标准、治理与文档优先级 | 最高（除用户指令外） |
| 01 | `01_TEAM_ROLES.md` | 团队角色、RACI、签字与交接制度 | 高 |
| 02 | `02_WORKFLOW.md` | 九步流程、任务状态机、并发与交接规则 | 高 |
| 03 | `03_PERMISSION_POLICY.md` | 文件/代码/数据/部署权限矩阵与禁止项 | 高 |
| 04 | `04_PRODUCT_ROADMAP.md` | 阶段规划 P0–P5 与出口条件 | 中（待 GPT 确认） |
| 05 | `05_TASK_TEMPLATE.md` | 标准任务单模板 + 已填样例 | 中 |
| 06 | `06_REVIEW_TEMPLATE.md` | 设计与技术审查模板、判定枚举 | 中 |
| 07 | `07_ACCEPTANCE_POLICY.md` | 三级验收、证据等级、发布闸门 | 高 |
| 08 | `08_CURRENT_STATUS.md` | 当前状态、未决决策、风险、下一步 | 动态（每次交付更新） |
| 09 | `09_DESIGN_PRINCIPLES.md` | 视觉与交互设计原则、Token 草案、冲突登记 | 中（待 GPT 审查） |
| 10 | `10_DATA_STANDARD.md` | 六十四卦数据标准 v0.1 草案（未定稿） | 中（待 GPT 审查） |
| — | `tasks/` | 任务登记簿（状态机落地） | 动态 |
| — | `gpt/` | GPT 正式文件/命令收件与版本登记（QY-COLLAB-001） | 动态 |

## 维护规则

1. 改动任一文档必须：升版本号 + 在文末「变更记录」加一行 + 带签署。
2. 文档之间不得出现互相矛盾的规则；发现矛盾先登记到 `08` 的「未决事项」，由 GPT 裁决。
3. 聊天记录不作为项目依据；只有落盘文档与任务单有效。
