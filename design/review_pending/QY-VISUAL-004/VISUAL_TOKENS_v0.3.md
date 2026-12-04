---
doc_id: QY-VISUAL-004-TOKENS
title: 视觉 Token 修订草案 v0.3
version: 0.3.0-draft
date: 2026-12-04
status: REVIEW_REQUIRED
owner: DSH
reviewer: GPT
approver: 用户
scope: 状态命名空间、品牌/内容/交互分层、比例与终端
---

# 视觉 Token 修订草案 v0.3

> 本文件只修订 003 草案中的状态定义，不冻结 Token，不改 A/B 图。

## 1. 修订重点

v0.2 把视觉状态、数据状态、无障碍检查、动效偏好混在 `state` 下。v0.3 拆为四个命名空间：

```
visual.*       视觉/交互外观
data.*         数据可信度/依赖
a11y.*         无障碍检查项
motion.*       动效偏好与实验参数
```

## 2. 四个命名空间

### 2.1 visual

| Token | 值 | 说明 |
|---|---|---|
| `visual.default` | 默认 | 结构线 + 主信息 |
| `visual.hover` | 悬停 | 桌面端；移动端不依赖 |
| `visual.focus` | 焦点 | 视觉焦点环/线宽；**不是 a11y 检查** |
| `visual.pressed` | 按下 | 短促反馈 |
| `visual.selected` | 选中 | 当前卦/当前爻 |
| `visual.changing` | 变爻中 | 短时强调，结束后回默认 |
| `visual.disabled` | 禁用 | 降对比但可读；**不是数据 blocked** |

### 2.2 data

| Token | 值 | 说明 |
|---|---|---|
| `data.canonical` | canonical | 通过 10 权威数据/审计 |
| `data.derived` | derived | 由 canonical 派生，如变爻/变卦 |
| `data.unknown` | unknown | lookup/字段缺失，不得猜测 |
| `data.blocked` | blocked | HX-V0 不一致/依赖未满足；阻止渲染与变卦 |

### 2.3 a11y

| Token | 值 | 说明 |
|---|---|---|
| `a11y.label_present` | bool | 六爻/卦象有文本替代 |
| `a11y.focus_visible` | bool | 键盘焦点可见 |
| `a11y.contrast_ok` | bool | 正文 ≥4.5:1 |
| `a11y.not_color_only` | bool | 阴阳/状态不只靠颜色 |

### 2.4 motion

| Token | 值 | 说明 |
|---|---|---|
| `motion.preference.full` | full | 正常动效 |
| `motion.preference.reduced` | reduced | 降级为淡入/静态 |
| `motion.enter` | 300–400ms | EXPERIMENTAL_PENDING_TEST |
| `motion.change_line` | 250ms | EXPERIMENTAL_PENDING_TEST |
| `motion.page` | 250–350ms | EXPERIMENTAL_PENDING_TEST |

## 3. 品牌色 / 内容色

品牌方向保留：墨黑 `#0B0B0F`、鎏金 `#D4AF37`、月白 `#F5F1E8`、朱砂 `#C0392B`；比例待视觉验证。

| 类别 | 规则 |
|---|---|
| 品牌色 | 跨产品识别；不承担全部语义 |
| 内容语义色 | 结构线/文字/出处/变爻；不得用颜色替代阴阳形状 |
| 交互状态色 | 选中/焦点/错误；不得与朱砂文化强调混用 |
| 金色面积 | 目标 <10%，待测 |
| 朱砂面积 | <5%，不用于错误 |
| 对比度 | ≥4.5:1，待测 |

## 4. P-01 双标准

- **P-01a（375px 实际阅读）**：正文 ≥16px；卦名/六爻/上下卦/主操作可读；触控 ≥44px。
- **P-01b（1/3 缩略图）**：约 125px 宽；只要求品牌/卦名/六爻剪影可辨；不要求正文。
- 04 P1 的出口条件必须同时包含两项；不能只写“缩略图可辨”。

## 5. 固定比例 vs 像素

保留 003 §5 的比例表；终端像素为提案：

- 卡片 1536×1024：六爻宽 80、单爻高 7、主线 4；
- 375px：六爻宽 112–128，必须重排版；
- 1/3 缩略图：六爻宽 40–48，正文不要求；
- 9:16：独立视频 Token（420/34/46）；
- 游戏：96–128，触控 ≥44。

## 6. 不冻结

- 不裁决 C-01；
- 不冻结 A/B 主题；
- 不把动效实验参数当最终规范；
- 不把 `short_name`/`seal_text` 命名当已批准字段。
