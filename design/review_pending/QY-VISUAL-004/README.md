# QY-VISUAL-004 · 003 审查修订包

状态：`REVISION_SUBMITTED_PENDING_REVIEW`

依据：QY-VISUAL-003 提交 `fab1a6f58fb8e43a3fc24f2204652452fcac5b13`。

本包回应 GPT 五项审查意见；**只修订文档，不修改原图、模板、渲染代码；不批量生产；不冻结 Token；不宣布 C-01 通过。**

## 修订文件

| 文件 | 内容 |
|---|---|
| `REVISION_RECORD.md` | 五项修订记录 |
| `HEXAGRAM_COMPONENT_CONTRACT_v0.2.json` | 更新后的六爻组件契约（HX-V0、字段归属、状态四命名空间、数据依赖） |
| `PROTOTYPE_PLAN_v0.2.md` | 六卦 A 结构 / B 真实数据双阶段计划 |
| `OPEN_ISSUES_v0.2.md` | 更新后的未决问题（30 项，0 关闭） |
| `CONSISTENCY_RECHECK.md` | 09 / 10 / 04 / 003 / 004 一致性复核 |
| `VISUAL_TOKENS_v0.3.md` | 交互状态命名空间修订 |
| `CHANGE_MANIFEST.md` | 变更文件清单 |

## 五项修订摘要

1. **HX-V0**：从 `yaos` 派生 lower/upper，与 canonical 逐条比较；不一致阻断渲染和变卦；六卦用例。
2. **字段归属**：`name` L0；`short_name` 展示元数据待批；`seal_text`/左右/底部 L3；不得冒充经文。
3. **状态统一**：`visual_state` / `data_status` / `a11y` / `motion_preference` 四命名空间。
4. **数据依赖拆分**：A 结构验证；B 真实数据验证依赖 QY-D-03 + V1–V10 审计；夹具不得代替审计。
5. **C-01 一致性**：09 §2 历史方向 vs §4 OPEN；04 P1 与缩略图验收待同步；A/B 命名用中性主题名。

## 未关闭

- C-01 未裁决；
- QY-D-03 数据基线未定；
- 真实数据审计未完成；
- 字体、Token、动效未冻结；
- 09/10/04 尚未回写，仅登记修订建议；
- 004 不构成 PASS，等待 GPT 独立审查与用户裁定。
