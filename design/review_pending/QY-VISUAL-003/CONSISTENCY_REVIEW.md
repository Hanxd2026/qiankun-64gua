---
doc_id: QY-VISUAL-003-CONSISTENCY
title: 09/10/VISUAL-002 一致性审查记录
version: 0.1.0-draft
date: 2026-12-04
status: REVIEW_REQUIRED
owner: DSH
reviewer: GPT
approver: 用户
scope: 冲突登记、修订建议、不得静默覆盖
---

# 09 / 10 / VISUAL-002 一致性审查记录

> 本记录只登记冲突与修订建议，不直接修改 `docs/09`、`docs/10`、`reports/QY-VISUAL-002`。  
> 原则：**冲突必须显式登记；不得静默覆盖原有约定。**

## 1. 审查范围

- `docs/09_DESIGN_PRINCIPLES.md`：P-01–P-12、C-01、Token 草案。
- `docs/10_DATA_STANDARD.md`：L0–L5、字段、V1–V10。
- `reports/QY-VISUAL-002_产品视觉理念核验_2026-12-04.md`：产品定位、三层架构、A/B 评估。
- `docs/04_PRODUCT_ROADMAP.md`：P1 六样板、A/B 对比、C-01。
- 当前资产：QY-COMFY-005 A（浅色纸墨）、QY-COMFY-006 B（墨黑鎏金）、`design_engine/content/*.json`。

## 2. 冲突 / 缺口登记

| ID | 涉及文档 | 冲突或缺口 | 现状 | 处理建议 | 状态 |
|---|---|---|---|---|---|
| C-V3-01 | 10 §1 vs 网站 | 10 写“本产品不做预测服务”；既有网站定位含六爻占卜/八字/预测工具 | 两个产品层级混用同一个“本产品” | 明确“网站整体产品”与“64 卦学习子产品”边界；10 的“本产品”改为“64 卦学习子产品/视觉资产数据” | OPEN |
| C-V3-02 | 09 C-01 vs 资产命名 | 09 定义 A=深黑+金、B=纸墨朱；实际资产 A=浅色纸墨、B=墨黑鎏金 | 评审对象可能错位 | 使用中性主题名 `theme.ink-gold` / `theme.paper-ink`；保留原 A/B 文件不改名 | OPEN |
| C-V3-03 | 09 P-01 | “375px 实际阅读”和“1/3 屏幕缩略图”被压成同一验收标准；正文 16px 在缩略图不可读 | 不可判定 | 拆成 P-01a（375px 阅读）与 P-01b（1/3 缩略图识别）；见 `VISUAL_TOKENS_v0.2.md` | OPEN |
| C-V3-04 | 09 §6 Token vs 引擎 Token | 09 视频 Token：深底 `#12161D/#1A1512`、金 `#C9A45C`；引擎：ink `#0B0B0F`、gold `#D4AF37` 等 | 两套值未声明适用域 | 按 surface 命名空间保留；不互相覆盖；品牌核心色与终端主题色分层 | OPEN |
| C-V3-05 | 10 §3/§4 vs 组件 | 10 权威字段是 `yaos`；当前视觉内容写 `lines_bottom_up` | 同义双字段，可能各自演化 | 视觉契约以 `yaos` 为唯一输入；`lines_bottom_up` 仅作兼容别名，不另定义编码 | OPEN |
| C-V3-06 | 10 `name`（2–4 字）vs `components/title.py`（单字左字） | 10 的 `name` 是“水雷屯”等通行名；标题组件当前把 `name` 当一个字用 | 64 卦上线即错位 | 增设 `short_name`（标题单字）或 `display_char`；不得用字符串截取猜字；字段归属需 GPT/用户确认 | OPEN |
| C-V3-07 | 10 L0–L5 vs 视觉内容 | 视觉内容有 `left_lines/right_lines/bottom_lines/seal`；10 无对应字段 | 视觉文案无权威字段，可能被当经文 | 建立独立 L3 视觉文案层（引用 `gua_id`，标注非经文/出处）；印章规则另定；不复制经文 | OPEN |
| C-V3-08 | 10 vs 变爻 | 10 没有变爻索引/变卦派生契约 | 动画/游戏无法统一校验 | 增加“派生关系对象”，不改 64 卦 canonical 记录；见 `HEXAGRAM_COMPONENT_CONTRACT.json` | OPEN |
| C-V3-09 | 09 §6.4 vs 实际验证 | 变爻 0.25s 等被写成固定 Token，但未做观看/交互测试 | 可能把未验证参数当规范 | 标记 `EXPERIMENTAL_PENDING_TEST`；测试后再定 | OPEN |
| C-V3-10 | 04 P1 / 08 QY-D-03 | 64 卦数据基线未裁决；当前只有 qian/kun 内容 | 原型计划可能无数据 | 原型仅用六卦最小数据；数据基线另由 GPT/用户裁决 | OPEN |
| C-V3-11 | A/B vs 品牌 Token | A 为浅底，但结构层仍用金色/月白；A 无独立字色系统 | A 全卡可读性失败，不代表 A 主题本身失败 | A 只作为环境候选；若要成为主题，必须先做 A 专属字色/字阶；不得直接套 B 的结构色 | OPEN |
| C-V3-12 | 文化关系 vs 艺术背景 | A/B 背景是艺术环境，不是 10 的文化关系数据 | 可能把“山/云/金”误当卦理 | 所有环境/氛围标 `ARTISTIC_VARIANT`；不进入 10 校验；八宫/四时分组也需声明为设计分类 | OPEN |
| C-V3-13 | 10 `name`/字段 vs 组件字段 | 10 字段与视觉组件字段没有正式映射表 | 实现时容易各写各的 | 见 `HEXAGRAM_COMPONENT_CONTRACT.json` 的映射与缺失处理 | OPEN |
| C-V3-14 | 09 P-04/P-10 vs B 图 | 金色面积 <10%、对比度 ≥4.5 尚未对 B 实测 | 不能宣布 B 合规 | 原型阶段测量金色面积/对比度；未测不出 PASS | OPEN |

## 3. 逐项核对结论

### 3.1 P-01 与移动端缩略图

- **冲突**：P-01 把“375px 实际阅读”与“1/3 屏幕缩略图”合并，且正文 ≥16px 无法在 125px 级缩略图成立。
- **建议**：
  - P-01a：375px 实际阅读，正文 ≥16px，卦名/六爻/主操作可读；
  - P-01b：1/3 缩略图只要求品牌/卦名/六爻剪影可辨识，正文不要求可读。
- 详见 `VISUAL_TOKENS_v0.2.md` §4。

### 3.2 C-01 与 A/B 主题命名

- 09 C-01：A=深黑+金，B=纸墨朱；
- 实际资产：A=浅色纸墨，B=墨黑鎏金；
- **不得**直接把两组 A/B 混用。建议所有新文档使用 `theme.ink-gold` / `theme.paper-ink`；旧文件名保留，不静默改名。

### 3.3 Token 与品牌色彩

- 09 的视频 Token 与引擎 Token 数值不同，但可能分别适用于 9:16 视频和 3:2 卡片；
- 处理：建立 `surface` 作用域，不强行统一为一组值；品牌核心色与 terminal theme 映射分离；
- 具体比例、A/B 最终色值等待视觉验证，不在本阶段冻结。

### 3.4 六爻数据与视觉组件契约

- 以 `10_DATA_STANDARD` 的 `yaos` 为权威；
- 视觉组件不得定义第二套 0/1 编码；
- 变爻索引是**交互/派生状态**，不写回 canonical 64 卦记录；
- 见 `HEXAGRAM_COMPONENT_CONTRACT.json`。

### 3.5 数据字段与组件字段映射

- 10 `name` = 通行卦名（2–4 字），视觉标题需要单字 `short_name`；
- 10 `yaos` → 视觉 `lines_bottom_up`（兼容别名）；
- 10 `guaci/yaoci/tuan/xiang/meaning_1line/keywords` → 内容展示层；
- 视觉 `left/right/bottom` 文案、印章需独立 L3 内容层，不能冒充 10 的经文；
- 详见合同 §3。

### 3.6 产品整体定位与 64 卦子项目定位

- 网站是既有在线命理平台，含预测/排盘工具；
- 64 卦视觉项目是文化学习子产品；
- 二者共享品牌，但不共享承诺/合规口径；
- 详见 `PRODUCT_SCOPE.md`。

## 4. 审查结论

- 本记录登记 14 项冲突/缺口，**0 项被宣布关闭**；
- 现有 `docs/09`、`docs/10` 保持原文，不静默覆盖；
- 修订方向仅作为 `REVIEW_REQUIRED` 草案；
- GPT 审查、用户批准后，才可回写正式文档。
