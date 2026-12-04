---
doc_id: QY-REPORT-21
title: QY-VISUAL-ENGINE-001 固定视觉渲染引擎（第一阶段）
version: 1.0.0
date: 2026-12-04
status: PENDING
owner: DSH
reviewer: GPT
approver: 用户
scope: 引擎架构 / 设计变量 / 布局 / 组件 / 验证器（不批量）
---

# QY-VISUAL-ENGINE-001 固定视觉渲染引擎（第一阶段）

> 状态：`PENDING`。架构可运行；关键视觉参数和资产尚未批准，**不得标记 PASS**，不是 V3 复刻，也不是可发布母版。

## 1. 交付

目录：`design_engine/`

```
design_engine/
├── config/design_tokens.py
├── assets/background.svg, frame.svg, ornaments.svg
├── components/bagua.py, hexagram.py, title.py, text_blocks.py, seal.py
├── layout/layout.py
├── content/qian.json, kun.json
├── renderer.py
├── validator.py
├── README.md
├── renders/qian.svg, qian.png, kun.svg, kun.png
└── validation_result.json
```

运行：

```powershell
cd D:\qiankun-64gua\design_engine
python renderer.py
python validator.py
```

验证器退出码：**0**；状态 **PENDING**（0 个硬错误，8 项检查通过，9 个未批准参数）。

## 2. 固定变量（已确认）

| 项 | 值 |
|---|---|
| 画布 | 1536×1024 PNG |
| 墨黑 | `#0B0B0F` |
| 鎏金 | `#D4AF37` |
| 月白 | `#F5F1E8` |
| 朱砂 | `#C0392B` |
| 主线/辅线/点线 | 4 / 2 / 1 px |
| 八卦方位 | 乾上、巽右上、坎右、艮右下、坤下、震左下、离左、兑左上 |

这些写入 `config/design_tokens.py`。

## 3. 布局坐标

| 区域 | 坐标（x0,y0,x1,y1） | 状态 |
|---|---|---|
| 标题区 | `(300,20,780,250)` | 边界固定；字号 PENDING |
| 标题六爻 | 中心 `(536,91.5)`，宽 80，高 7，gap 5 | B3_PROVISIONAL |
| 左侧文案 | `(132,350,240,755)` | PENDING_MEASUREMENT |
| 右侧文案 | `(884,350,992,755)` | PENDING_MEASUREMENT |
| 底部释文 | `(340,845,800,950)` | PENDING_MEASUREMENT |
| 印章 | `(930,805,1002,877)` | PENDING_RULE |
| 中央八卦 | 中心 `(560,535)`，外径 268 | CONFIRMED_V3_LAYOUT |
| 右侧规范面板 | `(1125,22,1514,1002)` | PENDING（未实现） |

`layout/layout.py` 检查所有区域在画布内，并检查标题/侧栏/底部与八卦盘不重叠。

## 4. 组件

| 组件 | 实现 |
|---|---|
| `components/hexagram.py` | 六爻 SVG 几何；0=阴/1=阳；初爻在下；`data-hex-code` 与 `data-hex-line` |
| `components/bagua.py` | 固定 8 卦方位盘 + 太极；不随内容变 |
| `components/title.py` | 卦名 + 标题六爻 |
| `components/text_blocks.py` | 左右竖排 + 底部释文 |
| `components/seal.py` | 印章（规则 PENDING） |
| `renderer.py` | 固定层 + 可变层合成；Playwright 输出 PNG |

64 卦只改 `content/*.json`，不为单卦写独立布局。

## 5. 验证器结果

`validation_result.json`：

- `status`: **PENDING**
- `errors`: 0
- 检查项：画布/颜色/线宽、字体文件、布局边界、乾/坤内容、乾/坤渲染、固定层一致性（8 项通过）
- `pending`: 9 项

固定层 SHA 摘要（乾/坤相同）：

```
layer-background  9f8c48b1…
layer-frame       188eddbe…
layer-ornaments   e4dddf04…
layer-bagua       797cccd1…
```

可变层：标题、左右文案、底部释文、印章。

输出：

- `renders/qian.png` SHA-256 `46e71f9b…`
- `renders/kun.png` SHA-256 `aebf4cde…`
- 1536×1024；`qian.svg` / `kun.svg` 均通过 XML 解析。

## 6. PENDING（必须由 GPT/用户确认）

1. 标题字体文件、字号、字距（当前 `STKAITI.TTF` + 148px 为占位）
2. 正文字体（当前 `STSONG.TTF`）
3. 左右文案/底部释文的精确矩形、字号、行距
4. 印章统一规则
5. 右侧“设计规范”面板
6. 背景/外框/云纹资产：当前 SVG 是 `PENDING_ASSET_REBUILD` 占位，不是 V3 提取物
7. 64 卦经典文案与出处（当前 content `DRAFT_UNVERIFIED`）
8. 标题六爻 80×67 是否最终定稿（B3_PROVISIONAL）
9. 其他 62 个卦名字形与字体覆盖

## 7. 边界

- 未做完整坤卦验收，未启动 64 卦批量。
- 未修改网站、数据库、部署。
- 未覆盖乾卦 V3；V3 仅作为参考/未来资产提取来源。
- 当前渲染是**架构演示**，不是 V3 视觉复刻；不得据此宣称母版冻结。

> 签署：DSH-8138cdf7 · 2026-12-04
