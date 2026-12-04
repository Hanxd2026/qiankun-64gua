# B3 六爻标题局部验证 v2

状态：`B3_LOCAL_PROTOTYPE_PENDING_GPT_REVIEW`

本目录是**可运行**的 B3 标题原型包。只改 V3 标题区，不做全图矢量重绘。

## 运行

```powershell
cd D:\qiankun-64gua\design\review_pending\b3
python -m pip install -r requirements.txt
python run.py
```

依赖：Python 3.14（或 3.10+）、Pillow、numpy、opencv-python。

`run.py` 会写 `outputs/`，并在 `check_result.json` 中输出 PASS/FAIL；失败时退出码 1。

## 固定基准

- 源：`design/qian_v3/baseline/乾卦封面_八卦结构程序重绘_v3_乾卦标题修正.png`
- SHA-256：`f73541364095fab38aebf3495b3401cc783f7da6f6d5e183c8c10d6187732921`
- 1536×1024；只读打开，不写回。

## 标题几何（统一规则）

- 中心：`(536, 91.5)`
- 宽度：80
- 单爻高：7
- gap：5
- 六爻总高：67
- 阳爻连续；阴爻左右两段，中间 gap 14
- 爻序：**自下而上**，索引 0=初爻；渲染时最上爻先画

V3 原三爻：每条 `80×17`，3 条，gap 10，整体 `80×71`。compact 方案高度略小 4px。

## 输出

| 文件 | 说明 |
|---|---|
| `outputs/qian_b3_title.png` | 乾 B3 标题局部 |
| `outputs/kun_b3_title.png` | 坤 B3 标题局部 |
| `outputs/qian_b3_title_zoom_2x.png` | 乾标题 2× |
| `outputs/kun_b3_title_zoom_2x.png` | 坤标题 2× |
| `outputs/qian_kun_b3_title_comparison.png` | 原图/乾/坤 2× 对照 |
| `outputs/qian_b3_fullcard_titleonly.png` | 乾完整卡（**仅标题区**变化） |
| `outputs/kun_b3_fullcard_titleonly.png` | 坤完整卡（**仅标题区**变化） |
| `outputs/*_title_diff.png` | 标题差异可视化 |
| `outputs/check_result.json` | 固定区/八卦盘/结构测试结果 |

> 完整卡只是“仅标题区变化”的证据图。坤完整卡仍保留 V3 的副标题、左右文、底部释文和印章，因此**不是内容完整的坤卡**，只能用于标题/B3 验收。

## 本次自动检查

`python run.py` 退出码 0，`check_result.json` 为 PASS。

| 检查 | 结果 |
|---|---|
| 固定区（标题矩形外）改动 | 乾 0 px；坤 0 px |
| 中央八卦盘 crop SHA | 乾/坤均与 V3 相同 |
| 六爻矩形数 | 乾 6；坤 12 |
| 结构测试 | 乾、坤、屯、蒙、既济、未济共 6 例全通过 |
| 副标题/左右/底部/印章 | **未替换**（本阶段只做标题） |

## 已知缺陷（必须与验收一起看）

1. **标题背景修补仍有痕迹**：仅对金色笔画做 inpaint；旧三爻/旧“乾”字的暗色区块仍可见，标题区呈现轻微矩形色差。`check_result.json` 的 `seam_clean_plate` 记录：乾 bars `mean_color_delta=12.78`；坤 char `mean_color_delta=31.78`。**不声称无痕**。
2. **字体不匹配**：坤字用 `STKAITI.TTF`，绘制 bbox `[372,60,455,140]`，目标 V3 乾字 bbox `[374,59,81,74]`；宽度接近，但高度多 6px，笔重也不同。
3. **标题左字只覆盖乾/坤**：其余 62 卦标题字尚未验证。
4. **内容未替换**：完整卡中的副标题、左右文、底部释文、印章仍是 V3 乾卦内容；本阶段不允许改这些区域。
5. **不冻结、不批量**：本目录只是实验稿。

## 结构测试

`b3/content/structure_cases.json` 包含 6 例，按“初爻→上爻”编码：

| 卦 | 上/下卦 | 六爻（自下而上） |
|---|---|---|
| 乾 | 乾/乾 | 1,1,1,1,1,1 |
| 坤 | 坤/坤 | 0,0,0,0,0,0 |
| 屯 | 坎/震 | 1,0,0,0,1,0 |
| 蒙 | 艮/坎 | 0,1,0,0,0,1 |
| 既济 | 坎/离 | 1,0,1,0,1,0 |
| 未济 | 离/坎 | 0,1,0,1,0,1 |

`b3/hexagram.py` 会同时校验：6 位、仅 0/1、与上下卦推导一致、几何矩形数等于预期。

## 与上一版的关系

- 上一版 `design/review_pending/kun/` 的 `template_render.py` 全图矢量稿**不作为母版**。
- 本目录不依赖旧 `template_render.py`；所有 import 通过 `b3` 包，内容路径为 `b3/content/`，从本目录即可运行。
