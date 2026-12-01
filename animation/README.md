---
doc_id: QY-ANIM-README
title: animation 目录说明
version: 1.0.0
date: 2026-11-30
status: REVIEW_PENDING
owner: DSH
reviewer: GPT
approver: 用户
scope: 动画目录占位
---

# animation 目录说明

## 本阶段状态

仅占位。**不制作任何六十四卦动画**（执行令 §九）。

## 规划结构（每支片一个子目录）

```
animation/
└── <片名>/
    ├── brief.md        # 目标、受众、时长、画幅、必须/禁止
    ├── storyboard.md   # 分镜（时间轴、画面、字幕）
    ├── src/            # 可重渲染工程（HyperFrames / Remotion 等，选定后记录版本）
    ├── render/         # 导出成片与静帧
    └── evidence/       # 渲染日志、抽帧、校验输出
```

## 技术栈

未定。候选见 `视觉Brief-六十四卦动画-2026-11-01.md` §六（HyperFrames / Remotion）。**引入任何新框架前须用户批准**（执行令 §七.7），选定后写入 `docs/03_PERMISSION_POLICY.md` 的技术基线表。

## 准入门槛

1. 先有已确认的 `brief` 与 `storyboard`（GPT 审查通过）；
2. 卦象数据来自已审计的数据版本；
3. 出片必须过 `qiankun-video-qa` 的检查清单（音频、时长、分辨率、首帧、安全区、合规词）。
