> **2026-12-04 B3 裁定后**：本目录的 `template_render.py` 全矢量重建稿**不再作为 V3 母版候选**；B3 原图局部替换原型见 `b3_prototype/`。全矢量稿只保留为历史参考，不得声称是 V3 原始母版。

# 乾卦 V3 基准与 64 卦通用视觉模板

## 基准状态

- **用户确认的 V3 成品**：`baseline/乾卦封面_八卦结构程序重绘_v3_乾卦标题修正.png`
  - 1536×1024 RGB PNG，2,135,291 B
  - SHA-256：`f73541364095fab38aebf3495b3401cc783f7da6f6d5e183c8c10d6187732921`
  - 该文件为只读归档，不覆盖、不重绘。
- **原始程序源文件**：`ORIGINAL_SOURCE_NOT_FOUND`。用户提供的 V3 只有 PNG；本目录的矢量模板是**依据该 PNG 重建的视觉参考实现**，不是 V3 的原始绘制源文件。详见 `baseline/manifest.json`。

## 颜色与线宽

| 名称 | 值 | 用途 |
|---|---|---|
| 墨黑 | `#0B0B0F` | 背景 |
| 鎏金 | `#D4AF37` | 重点/线条 |
| 月白 | `#F5F1E8` | 文字 |
| 朱砂 | `#C0392B` | 印章 |

主线 4px、辅线 2px、点线 1px。

## 八卦固定方位

乾（上）· 巽（右上）· 坎（右）· 艮（右下）· 坤（下）· 震（左下）· 离（左）· 兑（左上）。

位置与旋转角写在 `components/bagua.py:PLACES`，与内容 JSON 完全解耦；替换卦名/文案不会改变此盘。

## 文件结构

```
design/qian_v3/
├── baseline/                  # V3 PNG + 哈希/来源清单（只读归档）
├── components/
│   ├── bagua.py               # 固定八卦方位盘（8 卦结构检查）
│   └── hexagram.py            # 三爻/六爻程序绘制组件（阴阳线）
├── content/
│   ├── qian.json              # 乾卦内容
│   └── kun.json               # 坤卦试验稿内容
├── template_render.py         # 分层 SVG 模板入口
├── render.py                  # SVG → 1536×1024 PNG（Playwright）
├── check.py                   # 自动结构检查
└── exports/
    ├── qian.svg / kun.svg
    ├── qian_1536x1024.png
    ├── kun_1536x1024.png
    └── check_result.json
```

## 分层

`layer-background` · `layer-frame` · `layer-bagua` · `layer-title` · `layer-side-text` · `layer-bottom` · `layer-seal` · `layer-hexagram` · `layer-spec`。

右侧「设计规范」属于模板静态层，不随卦名替换。

## 内容/图形分离

- 卦名、标题、卦辞、左右主题文字、底部释文、印章：来自 `content/*.json`。
- 卦符线条：`components/hexagram.py` 程序绘制；**禁止**图像模型生成。
- 八卦盘：`components/bagua.py` 固定位置 + `hexagram.py` 三爻组件。
- 六爻校验位：左侧 `layer-hexagram`，用于逐卦检查六条阴阳线；标题仍采用 V3 的三爻「卦符」。

## 复现

```powershell
cd D:\qiankun-64gua\design\qian_v3
& 'D:\Program Files\Python314\python.exe' template_render.py
& 'D:\Program Files\Python314\python.exe' render.py
& 'D:\Program Files\Python314\python.exe' check.py
```

`check.py` 检查：基线 SHA/尺寸、八卦方位、8 卦爻结构、乾坤六爻、标题三爻符号、坤稿无乾卦专属文案、9 个图层、六爻 rect 数（乾 6 / 坤 12）、输出 PNG 尺寸。

## 边界

- 本目录只做 V3 基准冻结、通用模板和坤卦试验稿；**不启动 64 卦批量生产**。
- 背景/山水/云纹是 SVG 重绘的近似层，不是 V3 原图的像素复制。
- 未经 GPT 独立复核和用户确认，不进入批量制作。
