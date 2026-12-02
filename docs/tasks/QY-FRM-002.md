---
task_id: QY-FRM-002
title: GPT 独立审查前置条件修复（版本映射 / 文件对账 / 版本绑定 / write_scope / 索引 / 未决事项）
version: 1.0.0
date: 2026-12-02
status: REVIEW_PENDING
owner: DSH
reviewer: GPT
approver: 用户
write_scope: README.md; VERSION; docs/**; reports/**; tests/**
depends_on: QY-FRM-001
---

# QY-FRM-002 · GPT 独立审查前置条件修复

## 1. 任务目标

按 GPT 修复令 `CMD-2026-12-02-002`（`docs/gpt/CMD-2026-12-02-002.md`），修复 QY-TEAM-001 框架交付的审查前置条件：版本映射唯一、36 文件逐项对账、被审版本绑定、write_scope 可对账、审查索引正确、未决事项保留。**不启动产品开发，不宣布框架通过。**

## 2. 输入资料

| 路径/来源 | 版本 | 说明 |
|---|---|---|
| GPT 修复令 `CMD-2026-12-02-002` | 2026-12-02 | 本任务唯一规格来源 |
| 目标仓库 `Hanxd2026/qiankun-64gua` | `main` | 基线 commit `0c9570cac08551b94f9f8a8551bb2dc44f4fa5b9` |
| `reports/manifests/QY-FRM-001_0c9570c_manifest.json` | 1.0.0 | 36 文件清单（generated from baseline commit） |

## 3. 执行范围

- 做什么：版本映射表、36 文件逐项清单、版本绑定字段、write_scope 审计、索引修复、未决事项表、校验与差异证据。
- `write_scope`：`README.md; VERSION; docs/**; reports/**; tests/**`（全部项目根内相对路径）。
- 不写：`D:\AI 易经大数据决策系统\`、`D:\ai-output\`、网站源码、生产数据。

## 4. 禁止事项

1. 禁止修改网站源码 / Cloudflare D1 / 部署 / 发布。
2. 禁止新建或冻结六十四卦正式数据。
3. 禁止删除历史报告（`03` 保留为历史快照）。
4. 禁止把 DSH 自测写成 GPT L2 PASS；禁止标 `ACCEPTED`。
5. 禁止擅自扩大 write_scope。
6. 禁止把全部文件版本号统一改成 1.0.4。

## 5. 预期输出

| 路径 | 内容 |
|---|---|
| `VERSION` | 当前框架版本 `1.0.5` |
| `reports/05_版本映射与SHA绑定_2026-12-02.md` | R1 + R3 |
| `reports/06_文件逐项对账_2026-12-02.md` | R2（36 行） |
| `reports/07_write_scope审计_2026-12-02.md` | R4 |
| `reports/08_索引修复与未决事项_2026-12-02.md` | R5 + R6 |
| `reports/09_修复差异与校验_2026-12-02.md` | 交付证据 4–9 |
| `reports/manifests/QY-FRM-001_0c9570c_manifest.json` + `.sha256` + 表 | R2 机器可核清单 |
| 修订：`README.md`、`docs/08`、`docs/tasks/QY-FRM-001.md`、`docs/tasks/REGISTRY.md`、`reports/01`、`reports/02`、`reports/README.md`、`docs/05`、`docs/07`、`docs/gpt/README.md`、`docs/gpt/REGISTRY.md` | R1/R3/R5 |

## 6. 验收条件

1. R1：版本映射表区分框架/文档/任务单/报告四类版本；所有动态状态指向框架 `1.0.5`；历史版本保留；说明 v1.0.2→v1.0.4 变更；给出完整 SHA。
2. R2：36 文件逐项列出 path/bytes/sha256/category/write_scope/origin/reason；解释 33→36 的 +3 文件（`docs/gpt/`）；不用总数替代逐项。
3. R3：QY-FRM-001 任务单与 `reports/01` 含 repository/branch/full_commit_sha/framework_version/manifest_path/manifest_sha256/write_scope/actual_write_inventory。
4. R4：逐文件 write_scope 审计，范围外文件为 0；若有则列明来源与授权状态。
5. R5：README 与 `reports/README.md` 无失效链接；文件名/路径统一；明确 03=历史快照、03b=L1.5、GPT L2 未完成、用户 L3 未批准。
6. R6：C-01、数据基线、综卦/错卦定义、Token 定稿、动画/视频/游戏开工授权五项保留为未决，不自行关闭。
7. 证据：校验器命令/退出码/输出、负向测试、修复差异、commit 链接与完整 SHA 齐备，且对应同一提交。

## 7. 执行结果

- 产出：`VERSION`；`reports/05`–`09`；`reports/manifests/` 3 件；`docs/gpt/CMD-2026-12-02-002.md`；本任务单；并修订 `README.md`、`docs/05`、`docs/07`、`docs/08`、`docs/gpt/README.md`、`docs/gpt/REGISTRY.md`、`docs/tasks/REGISTRY.md`、`docs/tasks/QY-FRM-001.md`、`reports/01`、`reports/02`、`reports/README.md`（另含 `docs/01` 的交付锚点条款）。
- 与预期差异：无；R1–R6 全部覆盖（见 `reports/05`–`08`）。
- 文件数：基线 `0c9570c` = 36；修复工作区 = 50（含本任务新增证据与 `validate_framework_2026-12-02.log`，不含 `.git`）。
- 修复提交：`1c79116dd8510e20555baecc6eacf93c88abc0fd`（https://github.com/Hanxd2026/qiankun-64gua/commit/1c79116dd8510e20555baecc6eacf93c88abc0fd）；本任务单在证据回填提交中同步该 SHA。
- 未做：未改网站源码/生产数据；未创建任何产品内容；未改仓库可见性。

## 8. 测试证据

| 项 | 命令 | 结果 | 退出码 | 证据 |
|---|---|---|---|---|
| 框架校验器 | `python tests/validate_framework.py` | `RESULT: PASS (0 failures, 9 checks)` | 0 | `reports/09` §3；`reports/validate_framework_2026-12-02.log` |
| 校验器自检 | `python tests/validate_framework.py --self-test` | `SELF-TEST: PASS` | 0 | `reports/09` §4 |
| 负向测试 | 复制仓库、删除 `00` 的 `status:` 后运行副本校验器 | `RESULT: FAIL (1 failures, 9 checks)` | 1 | `reports/09` §5 |

> 自测仅 L1，不构成 GPT L2；任务状态 `REVIEW_PENDING`，不得改为 `ACCEPTED`。

## 9. GPT 审查意见

`UNKNOWN（尚未审查）` — 待 GPT 按 `docs/06_REVIEW_TEMPLATE.md` 出具 L2 结论。

## 10. 用户批准状态

`未提交`（—）

## 11. 风险与回滚

- 风险：修复仅触及文档/证据，不改产品；回滚 = revert 本任务提交。
- 风险：仓库当前为 public（为 GPT 可读）；GPT 建议长期改 private + 连接器，需用户决定，本任务不改可见性。

> 签署：DSH-8138cdf7 · 2026-12-02
