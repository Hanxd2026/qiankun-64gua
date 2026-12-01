---
doc_id: QY-GAME-README
title: game 目录说明
version: 1.0.0
date: 2026-11-30
status: REVIEW_PENDING
owner: DSH
reviewer: GPT
approver: 用户
scope: 游戏目录占位
---

# game 目录说明

## 本阶段状态

仅占位。**不开发互动游戏**（执行令 §九）。

## 已有原型（只读参考，不要复制/修改）

- 原型：`D:\ai-output\乾坤有数\游戏\64卦-八宫寻踪.html`（单文件、无依赖，2026-11-29）
- 数据：`D:\ai-output\乾坤有数\游戏\data\64gua.json`（30,399 B，2026-11-30；候选，未按本标准审计）
- 交接说明：`D:\ai-output\乾坤有数\游戏\README-交接-2026-11-30.md`
- 该目录**仍有其他会话在写**；引用前记录 SHA-256 与时间，不在此框架内复制生产资产。

## 规划结构

```
game/
├── specs/        # 玩法规格（目标、关卡、反馈、失败态、学习目标）
├── prototypes/   # 可玩原型（单文件优先，便于评审）
├── src/          # 正式工程（待技术栈获批后）
└── playtest/     # 可玩性测试记录（人数、任务、完成率、卡点）
```

## 准入门槛

1. 先有玩法规格并经 GPT 审查；
2. 数据必须来自已审计的数据版本（见 `docs/10_DATA_STANDARD.md`）；
3. 手机端 375px 宽为基准；交互反馈 ≤100ms；允许误操作回退；
4. 不以「预测/改运」为卖点，不制造恐惧（合规红线见 `docs/00_PROJECT_CHARTER.md` §4）。
