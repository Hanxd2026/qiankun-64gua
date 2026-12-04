---
doc_id: QY-VISUAL-004-OPEN-ISSUES
title: 尚未解决问题清单 v0.2
version: 0.2.0-draft
date: 2026-12-04
status: REVIEW_REQUIRED
owner: DSH
reviewer: GPT
approver: 用户
scope: 修订后未决项、依赖与阻断
---

# 尚未解决问题清单 v0.2

> 修订不关闭任何 C-01、QY-D-03、字体、Token 或数据审计事项。

## 1. 产品边界

| ID | 问题 | 影响 | 决策人 | 状态 |
|---|---|---|---|---|
| O-01 | 网站整体 / 64 卦学习子产品 / 预测功能 / 短视频 / 游戏边界是否批准 | 定位、CTA、合规 | GPT + 用户 | OPEN |
| O-02 | 学习子产品 CTA 是否允许指向网站预测工具；边界文案 | 用户预期 | GPT + 用户 | OPEN |
| O-03 | QY-D-03 64 卦数据基线 | B 阶段全部依赖 | GPT + 用户 | BLOCKED |

## 2. HX-V0 / 数据

| ID | 问题 | 影响 | 决策人 | 状态 |
|---|---|---|---|---|
| O-04 | canonical 64 卦数据未审计，HX-V0 只能测结构夹具 | 真实 lower/upper 未验证 | 数据任务 | BLOCKED_ON_O03 |
| O-05 | `short_name` 归 10 还是展示元数据层 | 标题单字 | GPT + 用户 | OPEN |
| O-06 | `seal_text` 规则与 L3 归属 | 印章一致性 | GPT + 用户 | OPEN |
| O-07 | `left/right/bottom` L3 内容层由谁维护 | 文案与经文边界 | GPT | OPEN |
| O-08 | 变卦 lookup 数据未审计 | B-01/B-02 不能执行 | 数据任务 | BLOCKED_ON_O03 |
| O-09 | 变爻 `changing_lines` 是否只由前端持有 | 游戏复现 | GPT + 用户 | OPEN |
| O-10 | 真实关系（覆/错/消息）以 10 V6/V7 为准的审计记录 | B-04 | 数据任务 | OPEN |

## 3. 状态 / 交互

| ID | 问题 | 影响 | 决策人 | 状态 |
|---|---|---|---|---|
| O-11 | `visual_state` / `data_status` / `a11y` / `motion_preference` 四命名空间是否批准 | 组件契约 | GPT | OPEN |
| O-12 | `data.blocked` 与 `visual.disabled` 的 UI 表现边界 | 可读性/误导 | GPT | OPEN |
| O-13 | focus 与 focus_visible 的实现由谁验收 | 无障碍 | GPT + 用户 | OPEN |
| O-14 | reduced-motion 降级是否只淡入/静态 | 动效 | 原型测试 | EXPERIMENTAL |

## 4. C-01 / 主题

| ID | 问题 | 影响 | 决策人 | 状态 |
|---|---|---|---|---|
| O-15 | 09 §2 历史方向 vs C-01 OPEN 的最终裁决 | 主题方向 | GPT + 用户 | OPEN |
| O-16 | A/B 资产命名与 09 C-01 定义相反 | 评审错位 | GPT + 用户 | OPEN |
| O-17 | `theme.ink-gold` / `theme.paper-ink` 是否作为中性命名 | 文档/资产 | GPT | OPEN |
| O-18 | A 浅色主题是否需要独立字色/字阶 | A 可读性 | GPT + 用户 | OPEN |
| O-19 | 金色 <10%、朱砂 <5%、对比度 ≥4.5 是否硬门 | 视觉验收 | GPT + 用户 | OPEN |
| O-20 | B 的黑底+金与 09 反模式的张力 | C-01 | GPT | OPEN |

## 5. 终端 / 文档

| ID | 问题 | 影响 | 决策人 | 状态 |
|---|---|---|---|---|
| O-21 | P-01a 375px 阈值（正文 ≥16、六爻 112–128） | 移动验收 | GPT + 用户 | OPEN |
| O-22 | P-01b 1/3 缩略图只验收三要素 | 缩略图验收 | GPT + 用户 | OPEN |
| O-23 | 04 P1 出口需补双标准，是否保留 6 样板 | 阶段门 | GPT + 用户 | OPEN |
| O-24 | 09 视频 Token 与引擎 Token 作用域命名 | Token | GPT | OPEN |
| O-25 | 字体 STKaiti/STSong 商用许可与最终字体 | 版权 | 用户 + GPT | BLOCKED |
| O-26 | 背景纵深动画需要天空/山体/云雾分层资产 | 动画 | 用户/GPT | OPEN |

## 6. 原型

| ID | 问题 | 影响 | 决策人 | 状态 |
|---|---|---|---|---|
| O-27 | A 结构原型何时可开工 | 验证 | GPT + 用户 | OPEN |
| O-28 | B 真实数据原型前置（QY-D-03 + 审计） | 数据依赖 | GPT + 用户 | BLOCKED_ON_O03 |
| O-29 | 六卦占位文案/出处由谁提供 | A 测试 | 内容任务 | OPEN |
| O-30 | 六卦评审后是否进入 P2 64 卦资产 | 阶段门 | 用户 | OPEN |

## 7. 明确禁止提前冻结

1. 不宣布 C-01 通过；
2. 不冻结 Token v0.3；
3. 不把结构夹具当真实数据；
4. 不把 HX-V0 结构测试当 64 卦审计；
5. 不把 `short_name` 字符串截取当字段；
6. 不把艺术背景写成卦理/五行/方位结论；
7. 不在 B 阶段前置未满足时开始变卦/出处验收；
8. 不批量生产 64 卦。

## 8. 当前状态

`REVIEW_REQUIRED`；本次修订关闭项：**0**。
