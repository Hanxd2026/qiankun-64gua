---
doc_id: QY-DESIGN-README
title: design 目录说明
version: 1.0.0
date: 2026-11-30
status: REVIEW_PENDING
owner: DSH
reviewer: GPT
approver: 用户
scope: 设计目录占位
---

# design 目录说明

## 本阶段状态

仅占位。视觉方向与设计规范由 **GPT 定稿、用户确认**，DSH 只负责实现（执行令 §二、§三）。本阶段不产出设计稿、不定 Token 终值。

## 规划结构

```
design/
├── tokens/        # 设计变量（颜色/字阶/间距/动效时长），JSON + 说明
├── references/    # 参考素材与出处（版权状态必填）
├── mockups/       # 设计稿（命名：YYYY-MM-DD_主题_vN）
└── exports/       # 交付给动画/视频/游戏的切片与规范导出
```

## 硬规则

1. **未过 GPT 设计审查的稿，不得进入 animation/video/game 实现**（防返工）。
2. 参考素材必须登记来源与许可；无许可素材不进 `references/`。
3. 现有参考（只读，不复制）：
   - `D:\ai-output\乾坤有数\视觉Brief-六十四卦动画-2026-11-01.md`
   - `D:\ai-output\乾坤有数\设计规范-小红书视觉-2026-11-29.md`
   - `D:\ai-output\乾坤有数\交付稿-十二消息卦-脚本与规格-2026-11-30.md`
4. 上述参考之间存在方向冲突，已在 `docs/09_DESIGN_PRINCIPLES.md` 登记为 **C-01**，裁决前不得擅自取舍。
