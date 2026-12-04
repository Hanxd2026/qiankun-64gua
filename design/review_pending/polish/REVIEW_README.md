# QY-VISUAL-POLISH-001 提交材料

状态：`WAITING_FOR_GPT_ART_DIRECTION`

本目录只做**现有作品的归档与分层素材整理**，未做任何艺术加工、未重绘、未改布局/字体/组件。

## 1. 未经加工的原始成品

| 文件 | 分辨率 | 字节 | SHA-256 |
|---|---|---:|---|
| `qian_original_1536x1024.png` | 1536×1024 | 347,534 | `46e71f9b792f573ce29eaeee4137858a76b2411520b88ee12f3696e2250ee365` |
| `kun_original_1536x1024.png` | 1536×1024 | 351,532 | `aebf4cde14d29ce2a8ff4d36996d68b085b9b5591f66bcb3b38ca612189458b1` |

这两张是当前引擎的实际输出，非截图、非压缩、非加工版。

## 2. SVG / 分层源文件

- 全图 SVG：`qian.svg`、`kun.svg`
- 独立图层：`layers/qian/*.svg`、`layers/kun/*.svg`
- 图层清单与哈希：`layers_manifest.json`

每张卡的 8 层：

```
01_background.svg
02_frame.svg
03_ornaments.svg
04_bagua.svg
05_title.svg
06_side_text.svg
07_bottom_text.svg
08_seal.svg
```

固定层在乾/坤之间内容一致（纯图层文件哈希相同）：

| 固定层 | SHA-256 |
|---|---|
| background | `10c66ee8172782cd22dfffdc3b4e4d0013c04bb79ec5de5bbf1710822e97b2b0` |
| frame | `ef4017bb1be0e816ea051d7996d03d7f371c8c22108a40d64207f7fa53f1ef51` |
| ornaments | `6c81ccd13af444ea2d7c36af39c478bb9ee3827e33821e0d541a2a77320676a2` |
| bagua | `6ab75bce2a7974703c900fa5580842eaa7d78b19a9be7e1e6686fc9a3b9c5a8d` |

可变层：title、side-text、bottom、seal（每张卡各自一份）。

## 3. 当前实际运行的渲染代码

- 引擎目录：`design_engine/`
- 代码快照：`source/`（本次原样复制）
- 版本：`0.1.0`
- 代码提交：`fc161bec878fecc53186e7e82d037632eba536f8`
- 快照/锚点提交：`0d1601763c05a5d91ed8af668a2daebaa4f7d77a`
- 验证状态：`PENDING`（0 硬错误，9 项未批准参数）
- 依赖：Python 3.10+、Pillow、Playwright

运行：

```powershell
cd D:\qiankun-64gua\design_engine
python renderer.py
python validator.py
```

## 4. 文件哈希

完整哈希见 `file_hashes.json`。关键文件：

| 文件 | SHA-256 |
|---|---|
| `qian.svg` | `9b2f736c62e131572eb3e6099897fa594bc978b09d4cd7fb70487ac383d6b05b` |
| `kun.svg` | `ec37bb95f1af50ccc6b18a41fb96cbadb3071a7bcc49c5445b9da9c1fc059e7b` |
| `source/renderer.py` | `fd4c92b256d2ed0778cb38de3b28792bc10d7344afd4880e562e815321fe6e52` |
| `source/validator.py` | `be6e71fb6d4050d1b643853ebcb1fc7010fe990f5a018fee00b61c59a77bdb6b` |
| `source/config/design_tokens.py` | `47f7e4cae7419b04e6d266be2b565347e8b78482d08a2d72f8e54ddad5250931` |

## 5. 艺术加工边界（本目录未执行）

可供 GPT 提出方向的对象：

- 背景/山水/云纹的层次、光影与材质
- 鎏金材质的反射、辉光、纹理
- 外框/角饰/暗角的细节
- 空间层次与空气感

不可改变：

- 六爻卦象结构、标题汉字、左右文案、印章位置
- 固定布局、比例、1536×1024 画布
- 中央八卦盘结构
- 不改渲染引擎、不整图重生成

## 6. 必须一起看的事实

当前 `design_engine` 的背景/外框/云纹是 **PENDING_ASSET_REBUILD 占位 SVG**，不是乾卦 V3 提取物；因此：

- 这些 PNG 是“当前引擎成品”，**不是 V3 视觉复刻**；
- 若 GPT 的艺术方向要求 V3 级质感，需先决定背景/山水资产是“从 V3 提取”还是“重新绘制”；
- 本目录不把占位素材冒充 V3 原始资产。

## 7. 状态

`WAITING_FOR_GPT_ART_DIRECTION`

未做加工、未合并正式模板、未批量、未改网站/数据库/部署。
