---
doc_id: QY-VIDEO-README
title: video 目录说明
version: 1.0.0
date: 2026-11-30
status: REVIEW_PENDING
owner: DSH
reviewer: GPT
approver: 用户
scope: 视频目录占位
---

# video 目录说明

## 本阶段状态

仅占位。**不制作、不发布任何视频**（执行令 §九）。

## 规划结构

```
video/
├── templates/     # 可复用模板（片头/字幕/转场/封面版式）
├── masters/       # 成片母版（含工程引用与渲染参数）
├── published/     # 已发布记录（平台、链接、时间、标题、封面）——只在用户批准后写
└── packaging/     # 发布包素材（封面、文案、话题标签）
```

## 硬规则

1. 发布是对外动作：必须用户批准，且发布前过 `qiankun-video-qa` 清单（标题 ≤20 字、禁用词、安全区、音画对齐等）。
2. 平台规则（小红书）：不能放站外链接；一天最多 2 篇且间隔 ≥4 小时（详见 `D:\ai-output\乾坤有数\游戏\README-交接-2026-11-30.md` §三 与 `_地基.md`）。
3. 成片与参数必须落盘（分辨率/帧率/时长/编码/码率），否则视为未交付。
