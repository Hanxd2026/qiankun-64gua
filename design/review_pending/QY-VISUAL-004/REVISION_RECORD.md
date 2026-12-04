---
doc_id: QY-VISUAL-004-REVISION
title: QY-VISUAL-003 五项审查修订记录
version: 1.0.0
date: 2026-12-04
status: REVISION_SUBMITTED_PENDING_REVIEW
owner: DSH
reviewer: GPT
approver: 用户
scope: 五项修订、变更文件、未决项
---

# QY-VISUAL-003 五项审查修订记录

**依据**：QY-VISUAL-003 提交 `fab1a6f58fb8e43a3fc24f2204652452fcac5b13`  
**修订状态**：`REVISION_SUBMITTED_PENDING_REVIEW`  
**原则**：只修订文档；不动原图、模板、渲染代码；不冻结 Token；不宣布 C-01 通过。

## 1. 修订 1：增加 HX-V0 原始卦象一致性

### 1.1 修订内容

新增 **HX-V0**（位于 HX-V1 之前）：

```
yaos[0:3] → lower（下卦）
yaos[3:6] → upper（上卦）
```

并与 canonical 记录的 `lower` / `upper` **逐条比较**：

- 一致 → 允许继续渲染 / 变卦计算；
- 不一致 → `BLOCKED`，禁止渲染，禁止计算变卦；
- 不提供“自动修正 canonical 数据”的降级路径。

### 1.2 六卦 HX-V0 用例

| 卦 | yaos | 计算 lower | 计算 upper | canonical lower/upper | 期望 |
|---|---|---|---|---|---|
| 乾 | `111111` | 乾 | 乾 | 乾 / 乾 | MATCH |
| 坤 | `000000` | 坤 | 坤 | 坤 / 坤 | MATCH |
| 泰 | `111000` | 乾 | 坤 | 乾 / 坤 | MATCH |
| 否 | `000111` | 坤 | 乾 | 坤 / 乾 | MATCH |
| 既济 | `101010` | 离 | 坎 | 离 / 坎 | MATCH |
| 未济 | `010101` | 坎 | 离 | 坎 / 离 | MATCH |

### 1.3 变更文件

- `HEXAGRAM_COMPONENT_CONTRACT_v0.2.json`：新增 `HX-V0` 与 `canonical_consistency`。
- `PROTOTYPE_PLAN_v0.2.md`：新增 HX-V0 六卦用例与阻断门。
- `OPEN_ISSUES_v0.2.md`：登记 canonical 数据未审计前 HX-V0 只能结构验证。

## 2. 修订 2：字段归属

| 字段 | 层 | 权威/性质 | 是否可按视觉需要改写 |
|---|---|---|---|
| `name` | **L0 canonical** | `10_DATA_STANDARD` 通行卦名（2–4 字） | 否 |
| `short_name` | **展示元数据，待批准** | 标题单字槽位；建议入 10 或显示元数据层，待定 | 待批准前不得自行生成 |
| `seal_text` | **L3 视觉文案** | 印章展示文字，不是经文 | 仅作为视觉文案，需标注 L3 |
| `left_lines` | **L3 视觉文案** | 左侧展示文案 | 否不可冒充经文 |
| `right_lines` | **L3 视觉文案** | 右侧展示文案 | 否不可冒充经文 |
| `bottom_lines` | **L3 视觉文案** | 底部释文/学习文案 | 否不可冒充经文 |

硬规则：

1. `name` 不得被直接塞进单字标题；不得用字符串截取猜 `short_name`。
2. `short_name` 缺失 → 标题渲染 `BLOCKED` / `UNKNOWN`，不得临时截取。
3. `seal_text`、`left/right/bottom_lines` 不得作为 `guaci/yaoci` 引用，不得标成“经文原文”。
4. 视觉文案必须记录来源/作者/审校状态；没有来源的文案只能作为草稿。

## 3. 修订 3：交互状态统一

原 `render_context`、`states`、`accessibility`、`PROTOTYPE_PLAN` 混用了“视觉状态、数据状态、无障碍状态、动效偏好”。v0.2 拆为四个命名空间：

| 命名空间 | 值 | 说明 |
|---|---|---|
| `visual_state` | `default / hover / focus / pressed / selected / changing / disabled` | 视觉与交互外观 |
| `data_status` | `canonical / derived / unknown / blocked` | 数据可信度/依赖状态 |
| `a11y` | `label_present / focus_visible / contrast_ok / not_color_only` | 无障碍检查项，不是视觉状态 |
| `motion_preference` | `full / reduced` | 用户偏好，独立于视觉状态 |

规则：

- `disabled` 是视觉状态，不等于数据 `blocked`；
- `blocked` 是数据状态，必须阻止渲染和变卦；
- `focus` 属于视觉/交互状态，`focus_visible` 是 a11y 检查；
- `reduced` 不得被当成普通视觉状态；它触发动效降级；
- 六卦原型用例统一使用这四个字段。

## 4. 修订 4：数据依赖拆分

### A. 结构原型验证（不依赖真实 64 卦数据）

范围：

- 六爻结构、阴阳几何；
- HX-V0：`yaos` → lower/upper，与测试夹具的 canonical lower/upper 比对；
- 布局、尺寸：卡片/375px/1/3 缩略图/9:16/游戏；
- 视觉状态、无障碍、reduced-motion；
- 占位文案/占位出处（明确标 `PLACEHOLDER_NOT_DATA`）。

**不得**把结构测试夹具的通过写成 64 卦数据通过。

### B. 真实数据验证（依赖 QY-D-03 + 数据审计）

范围：

- 变卦 lookup（`changed_yaos` → `(upper,lower)` → 唯一 64 卦记录）；
- 变卦名称；
- 经典关系（覆卦/错卦/消息卦等，须有 10 的校验依据）；
- 出处/经文/视觉文案；
- 真实长/短名称与文案。

**前置**：

- QY-D-03 选出数据基线；
- 按 10 的 V1–V10 完成审计；
- `sources` 非空且可定位；
- 未满足时状态只能是 `BLOCKED`，不得用测试夹具代替。

## 5. 修订 5：C-01 与文档一致性

### 5.1 09 第二节 vs 第四节

- `09 §2` 记录的是**已确认的历史设计方向**：深黑/深蓝/暗色 + 金色 + 克制精致；
- `09 §4` 的 C-01 记录的是**与 11-01 视觉 Brief（纸/墨/朱）的冲突**，状态 `OPEN`；
- 两者不矛盾：§2 是执行令方向，§4 是未裁决的冲突登记；
- **但不能把 §2 当最终主题裁决**；C-01 仍 OPEN，未通过。

### 5.2 A/B 命名

- 09 C-01：A=深黑+金、B=纸墨朱；
- 现有资产：A=浅色纸墨、B=墨黑鎏金；
- 后续统一用 `theme.ink-gold` / `theme.paper-ink`；旧文件不静默改名；
- 任何评审需先注明对象。

### 5.3 04 P1 出口与缩略图标准

- 04 P1 要求 6 张样板（乾、坤、泰、否、既济、未济）与 A/B 方向对比；
- 09 P-01 把 375px 阅读与 1/3 缩略图混在一起；
- v0.2 拆为 P-01a/P-01b；04 的 P1 出口应补“375px 实际阅读 + 1/3 缩略图识别”双验收，而不是只写“缩略图可辨”；
- 04 的 6 样板要求保留，不能缩减为 2 张。

## 6. 未关闭事项

本次修订**未关闭**任何 C-01、QY-D-03、字体、Token 或数据审计事项。完整列表见 `OPEN_ISSUES_v0.2.md`。

## 7. 变更文件清单

| 文件 | 变更 |
|---|---|
| `HEXAGRAM_COMPONENT_CONTRACT_v0.2.json` | 新版本；增加 HX-V0、字段归属、状态四命名空间、数据依赖拆分 |
| `PROTOTYPE_PLAN_v0.2.md` | 新版本；A/B 分阶段、六卦 HX-V0 用例、状态字段统一 |
| `OPEN_ISSUES_v0.2.md` | 新版本；补充 HX-V0/字段/状态/数据依赖/09-04 一致性未决项 |
| `CONSISTENCY_RECHECK.md` | 09/10/04/003 复核记录 |
| `VISUAL_TOKENS_v0.3.md` | 状态命名空间与 Token 修订草案 |
| `README.md` | 本修订包入口 |

> 原有 QY-VISUAL-003 文件保留为历史版本，不覆盖；本包为其修订版。
