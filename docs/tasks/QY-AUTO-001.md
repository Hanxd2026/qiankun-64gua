---
task_id: QY-AUTO-001
title: GitHub 白天自动监控与 GPT 审查交接机制（Phase A 监控底座）
version: 1.0.0
date: 2026-12-02
status: REVIEW_PENDING
owner: DSH
reviewer: GPT
approver: 用户
write_scope: .github/workflows/**; scripts/**; tests/**; reports/automation/**; reports/10_自动化监控PhaseA_2026-12-02.md; reports/README.md; docs/gpt/CMD-2026-12-02-003.md; docs/tasks/QY-AUTO-001.md; docs/tasks/REGISTRY.md; docs/gpt/REGISTRY.md; VERSION; README.md; docs/08_CURRENT_STATUS.md
depends_on: QY-FRM-002
---

# QY-AUTO-001 · GitHub 白天自动监控（Phase A）

## 1. 任务目标

按 GPT 令 `CMD-2026-12-02-003` 实现 Phase A：GitHub Actions 只读轮询、状态登记、窗口控制、并发保护、测试与证据。
**Phase B/C（GPT 触发、审查回写）不实现、不宣称已实现。**

## 2. 输入资料

| 来源 | 说明 |
|---|---|
| `docs/gpt/CMD-2026-12-02-003.md` | 本任务唯一规格（GPT 原文） |
| 仓库 `Hanxd2026/qiankun-64gua` / `main` | 目标仓库 |
| 用户 2026-12-02 指示 | 仓库作为项目交接台账；不得扩权、不得改冻结事项 |

## 3. 执行范围（write_scope）

`.github/workflows/**; scripts/**; tests/**; reports/automation/**; reports/10_自动化监控PhaseA_2026-12-02.md; reports/README.md; docs/gpt/CMD-2026-12-02-003.md; docs/tasks/QY-AUTO-001.md; docs/tasks/REGISTRY.md; docs/gpt/REGISTRY.md; VERSION; README.md; docs/08_CURRENT_STATUS.md`

不触碰：网站源码、Cloudflare/D1、生产数据、交易配置、`D:\ai-output`。

## 4. 禁止事项

1. 不自动部署、不自动批准生产变更、不删除历史证据。
2. 不把 DSH 自测写成 GPT L2 PASS；不标 `ACCEPTED`。
3. 不实现/不宣称 Phase B/C 的 GPT 自动审查。
4. 不在仓库、日志、报告中写入任何 Token/Key/密码。
5. 不扩大 write_scope，不修改本项目之外的仓库或网站。

## 5. 预期输出

| 路径 | 内容 |
|---|---|
| `.github/workflows/repository-monitor.yml` | schedule（*/30）+ workflow_dispatch + concurrency + 状态提交 |
| `scripts/github_monitor.py` | 窗口判定、去重、原子状态、锁、提交记录 |
| `reports/automation/monitor_state.json` | 持久状态（字段见令 §三） |
| `reports/automation/README.md` | 状态字段与设计说明 |
| `tests/test_monitor.py` | 窗口/新提交/重复/收尾/原子/锁测试 |
| `reports/10_自动化监控PhaseA_2026-12-02.md` | 12 项验收证据 |
| `docs/gpt/CMD-2026-12-02-003.md` | 令原文归档 |

## 6. 验收条件

对应 GPT 令 §七 12 项：完整 SHA、workflow 全文、状态样例、定时配置验证、手动触发、无新提交、有新提交、重复 SHA、并发保护、22:30 收尾、凭据检查、失败/延迟说明；每项须有可复核命令/输出/路径。

## 7. 执行结果

- 已实现 Phase A：见 `reports/10` §2–§6。
- Phase B/C：**未实现**（无 GPT 调用、无 `reports/gpt-reviews/` 回写），状态字段 `gpt_trigger=NOT_IMPLEMENTED`。
- 未改产品/数据/网站；未扩 write_scope。

## 8. 测试证据

见 `reports/10` §4–§10 与 `reports/10` 附录；命令、退出码、输出摘要、路径均在其中。

### 8.1 已知缺口（2026-12-02 16:03）

- **真实 `schedule` 运行未观察到**：12:48–16:03 期间 `event=schedule` 运行数为 0；`5a8d3cd…` 尚未被 schedule 识别。
- 结论记 `UNKNOWN`（不是 PASS）；Phase B/C 继续冻结。
- 证据：`reports/10` §6.3。

## 9. GPT 审查意见

`UNKNOWN（尚未审查）`

## 10. 用户批准状态

`未提交`

## 11. 风险与回滚

- 定时任务可能延迟（GitHub schedule 不保证准点）；脚本以本地时间二次校验，不承诺 22:30 精确触发。
- 回滚：revert 本任务提交即可；状态文件可删除重建。

> 签署：DSH-8138cdf7 · 2026-12-02
