# ART_ASSETS — 乾坤视觉艺术层素材说明

状态：`ART_ASSET_PREPARATION_PENDING`

本目录只整理现有引擎产物与图层，**未做审美调整、未重绘整图、未改引擎**。等待 GPT 艺术方向。

## 1. 当前原图

| 文件 | 分辨率 | 字节 | SHA-256 |
|---|---|---:|---|
| `originals/qian_original_1536x1024.png` | 1536×1024 | 347,534 | `46e71f9b792f573ce29eaeee4137858a76b2411520b88ee12f3696e2250ee365` |
| `originals/kun_original_1536x1024.png` | 1536×1024 | 351,532 | `aebf4cde14d29ce2a8ff4d36996d68b085b9b5591f66bcb3b38ca612189458b1` |

全图 SVG：`svg/qian.svg`、`svg/kun.svg`。

## 2. 技术环境

| 项 | 实际情况 |
|---|---|
| 渲染技术 | Python 生成 SVG 字符串 → Playwright/Chromium 截图 PNG |
| SVG | 支持；引擎全部图层就是 SVG |
| PNG 透明层 | 支持；`layers/png/*.png` 用 `omit_background=True` 渲染，带 alpha |
| 画布 | 1536×1024，deviceScaleFactor=1 |
| 标题字体 | `C:\Windows\Fonts\STKAITI.TTF`（CSS `font-family: STKaiti`） |
| 正文字体 | `C:\Windows\Fonts\STSONG.TTF`（`STSong`） |
| 标签字体 | `C:\Windows\Fonts\msyh.ttc`（仅 UI/标签，不是画面字体） |
| 字体加载 | 不嵌入字体；Chromium 直接使用本机 `font-family`，等待 `document.fonts.ready` |
| 引擎代码 | `design_engine/`；版本 `0.1.0`；代码提交 `fc161be…`；快照 `source/` |
| 验证状态 | `PENDING`，0 硬错误，9 个未批准参数 |

> 字体仍是 PENDING 参数，不能称为已批准母版字体。

## 3. 图层

### 3.1 固定层

| 文件 | 说明 | alpha |
|---|---|---|
| `layers/fixed/00_background_full.svg` | 当前完整背景（星星+山体），参考用 | 不透明 |
| `layers/fixed/01_sky_glow_stars.svg` | 深色底、中心辉光、星点 | 不透明 |
| `layers/fixed/02_mountains.svg` | 山水/山体轮廓 | 透明 |
| `layers/fixed/03_clouds_ornaments.svg` | 云纹/装饰线 | 透明 |
| `layers/fixed/04_frame.svg` | 外框、角饰、分隔线 | 透明 |
| `layers/fixed/05_bagua.svg` | 中央八卦方位盘+太极 | 透明 |

### 3.2 可变层

每张卡：`06_title.svg`（标题整体）、`06a_title_chars.svg`（左右汉字）、`06b_title_hexagram.svg`（六爻）、`07_side_text.svg`、`08_bottom_text.svg`、`09_seal.svg`。

`layers/png/` 下有 18 张 1536×1024 透明图层 PNG；固定背景/天空两张按设计是 opaque，其余带 alpha。

### 3.3 哪些没有独立分层（不能声称已分层）

- **山水/云纹并不是从乾卦 V3 提取的**；它们是当前引擎的 SVG 占位资产（`PENDING_ASSET_REBUILD`），本次只是把背景拆成“天空/辉光/星点”和“山体”，把 ornaments 复制为云纹层。
- 当前没有“水面/雾气/纹理/材质”独立层；这些尚未制作。
- 背景整体仍是一张矢量层，不是 V3 像素分离物。
- 标题文字与六爻已拆开；六爻可独立隐藏/保留，供艺术层叠加。

## 4. 图层合成

`layers/composite_preview_qian.png` 是按以下顺序把透明 PNG 叠加的校样：

```
sky_glow_stars → mountains → clouds_ornaments → frame → bagua
→ title_chars → title_hexagram → side_text → bottom_text → seal
```

与当前 `qian_original_1536x1024.png` 比较：`mean_abs_diff=0.278`，`max_diff=149`，`pixels_changed=10059`（主要是分层渲染的抗锯齿边缘差异）。**分层素材可独立处理，但并非逐像素无损拆分。**

## 5. 引擎如何读图层

`source/renderer.py`：

1. `asset_inner()` 读取 `assets/*.svg` 的内容；
2. `components/*` 生成八卦、六爻、标题、文字、印章；
3. `compose()` 按固定层→可变层顺序拼成一张 SVG；
4. Playwright 截图输出 `renders/*.png`；
5. `validator.py` 检查尺寸、固定层哈希、六爻编码等。

艺术层不需要改这些代码：可以在 `layers/` 的 SVG/PNG 上独立加工，再由后续合成流程叠加；**不得直接改卦象/汉字/印章/坐标**。

## 6. 艺术加工边界

可研究：背景、山水、云纹、鎏金材质、光影、纹理、空间层次、装饰细节。  
不可改：六爻结构、标题汉字、左右/底部文字、印章位置、布局坐标、八卦盘结构、1536×1024 画布。

本目录没有任何艺术加工结果，等待 GPT 艺术方向后再执行。

## 7. 文件哈希

- `layers_manifest.json`：每个 SVG 层和 PNG 层的 SHA-256
- `file_hashes.json`：本目录所有提交文件的 SHA-256
- `VERSION.json`：引擎版本/提交/渲染方式
