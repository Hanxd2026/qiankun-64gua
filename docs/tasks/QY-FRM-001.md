---
task_id: QY-FRM-001
title: 项目框架搭建（QY-TEAM-001 交付）
version: 1.0.2
date: 2026-11-30
status: REVIEW_PENDING
owner: DSH
reviewer: GPT
approver: 用户
write_scope: README.md; docs/**; tests/**; reports/**; data/README.md; design/README.md; animation/README.md; video/README.md; game/README.md
depends_on: 无
---

# QY-FRM-001 · 项目框架搭建

## 1. 任务目标

在项目根建立一套可长期协作的框架：11 份规则文档、目录骨架、任务状态机、审查与验收模板、自检器，使后续产品任务有明确的任务单、独立审查与验收依据。

成功状态：`docs/` 11 份文档 + 索引 + 任务登记簿全部落盘；`tests/validate_framework.py` 退出码 0；环境审计与验收包可读。

## 2. 输入资料

| 路径/来源 | 版本 | sha256（前 12 位） |
|---|---|---|
| 用户执行令 QY-TEAM-001（会话内文本） | v1.0 | — |
| `D:\AI 易经大数据决策系统\qiankun-youshu\`（只读） | git HEAD `5e71bf43b831` | — |
| `D:\AI 易经大数据决策系统\qiankun-youshu\_WRITE_POLICY.md` | 2026-10-25 修订 | `1a6fe3a554da` |
| `D:\ai-output\乾坤有数\视觉Brief-六十四卦动画-2026-11-01.md` | 2026-11-01 | `42145e946b70` |
| `D:\ai-output\乾坤有数\设计规范-小红书视觉-2026-11-29.md` | 2026-11-29 | `6a62146a2040` |
| `D:\ai-output\乾坤有数\交付稿-十二消息卦-脚本与规格-2026-11-30.md` | 2026-11-30 | `c0f27008099b` |
| `D:\ai-output\乾坤有数\游戏\data\64gua.json`（只读候选） | 2026-11-30 21:12 | `130497844690` |

## 3. 执行范围

- 做什么：新建框架目录与文档、任务登记簿、校验器、审计与验收报告。
- `write_scope`：见 frontmatter（全部相对项目根）。
- 不写：`D:\`、`E:\` 任何路径；不改站点仓库与内容产出区。

## 4. 禁止事项

1. 禁止修改 `qiankun-youshu` 仓库任何文件；禁止修改 `D:\ai-output\乾坤有数\` 任何文件。
2. 禁止部署、发布、建站、改生产数据库。
3. 禁止新建六十四卦数据（只定标准，不产数据）。
4. 禁止把未审查结论写成 PASS；禁止伪造测试输出。
5. 禁止删除或迁移既有文件。

## 5. 预期输出

| 路径 | 格式 | 说明 |
|---|---|---|
| `README.md` | md | 框架入口与暂存声明 |
| `docs/00_PROJECT_CHARTER.md` … `docs/10_DATA_STANDARD.md` | md | 11 份文档 |
| `docs/README.md`、`docs/tasks/REGISTRY.md`、`docs/tasks/QY-FRM-001.md` | md | 索引与任务登记 |
| `data\|design\|animation\|video\|game\|tests\|reports/README.md` | md | 目录占位与规则 |
| `tests/validate_framework.py` | py | 框架一致性校验器 + 负向自测 |
| `reports/00_环境审计报告_2026-11-30.md`、`01_框架验收包_2026-11-30.md`、`02_文件清单与基线_2026-11-30.md`、`00b_现有资产盘点_2026-11-30.md`、`_baseline.json` | md/json | 审计、验收包、清单、基线 |

## 6. 验收条件

1. `docs/` 下 00–10 共 11 份文档存在，frontmatter 九键齐全（doc_id/title/version/date/status/owner/reviewer/approver/scope）。
2. `docs/README.md` 索引与 11 份文档逐条对应，无缺项。
3. 全部文档 `status=REVIEW_PENDING`（无 `ACCEPTED`），文末有变更记录与签署行。
4. `tests/validate_framework.py` 退出码为 0；`--self-test` 退出码为 0（负向用例可检出）。
5. `docs/tasks/REGISTRY.md` 登记 QY-FRM-001；任务单含 11 项必填字段。
6. `reports/_baseline.json` 可解析，含 git HEAD 与 ≥5 个既有文件哈希。
7. 实际写入全部落在 `write_scope` 内；对 `D:\`、`E:\` 零写入。
8. 框架内不存在明文凭据（校验器 secrets 检查通过）。

## 7. 执行结果

实际产出：`README.md` 1；`docs/` 11 份 + `docs/README.md` 1 + `docs/tasks/` 2；7 个目录占位 README；`tests/validate_framework.py` 1；`reports/` 下 00/00b/01/02/03/04 + `_baseline.json` + 校验日志；复审报告 03b 已生成。

与预期差异：`reports/03_独立复核` 为附加产物（独立复核，非本任务单原计划）；其余无差异。

## 8. 测试证据

- 命令：`& 'D:\Program Files\Python314\python.exe' tests\validate_framework.py --log reports/validate_framework_2026-11-30.log`
- 退出码：`0`
- 输出摘要：见 `reports/validate_framework_2026-11-30.log` 与 `reports/01_框架验收包_2026-11-30.md`
- 负向自测：`python tests\validate_framework.py --self-test` → `SELF-TEST: PASS`

## 9. GPT 审查意见

`UNKNOWN（尚未审查）` — 待 GPT 按 `06_REVIEW_TEMPLATE.md` 出具。

## 10. 用户批准状态

`未提交`（—）

## 12. 版本绑定（QY-FRM-002 R3 补全，2026-12-02）

| 字段 | 值 |
|---|---|
| repository | `Hanxd2026/qiankun-64gua` |
| branch | `main` |
| full_commit_sha | `0c9570cac08551b94f9f8a8551bb2dc44f4fa5b9` |
| framework_version | `1.0.4` |
| manifest_path | `reports/manifests/QY-FRM-001_0c9570c_manifest.json` |
| manifest_sha256 | `406567bd8dc7b4b7ead5bbd03de461798a8bf6c4d126ae0303947ea92e013eab` |
| write_scope | 见 §3（`README.md; docs/**; tests/**; reports/**; ...`） |
| actual_write_inventory | 36 文件 / 264,713 字节（逐项见 `reports/06`） |

> 说明：R3 要求的绑定字段由 QY-FRM-002 补全；本任务单内容/状态不变。

## 11. 风险与回滚

- 风险：框架暂存落点未定（QY-D-01）→ 缓解：正文全相对路径，搬迁不改内容。
- 风险：文档规则间冲突 → 缓解：校验器 + 人工复核；冲突登记到 `08` 未决事项。
- 回滚：整体移除 `qiankun-64gua/` 即回到开工前（本任务对既有路径零写入，见 `reports/_baseline.json` 与 `reports/02`）。

> 签署：DSH-8138cdf7 · 2026-11-30
