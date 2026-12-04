# 乾坤有数六十四卦固定视觉渲染引擎

状态：`PENDING`（架构可运行；关键视觉参数/资产尚未批准，不得标记 PASS）

本目录是 QY-VISUAL-ENGINE-001 的第一阶段工程骨架：

- 固定设计变量
- 固定布局坐标
- 独立组件
- 数据驱动渲染
- 自动验证器

**当前不是 V3 复刻，也不是可发布母版。** 乾卦 V3 是扁平 PNG，仅作为视觉参考和后续资产提取来源；本引擎不把它冒充可编辑源文件。

## 运行

```powershell
cd D:\qiankun-64gua\design_engine
python renderer.py          # 输出 renders/qian.svg/png, kun.svg/png
python validator.py         # 输出 validation_result.json
```

依赖：Python 3.10+、Pillow、Playwright（Chromium 已安装）。

验证器行为：

- 硬错误 → `FAIL`，退出码 1；
- 无硬错误但存在 `PENDING` 参数 → `PENDING`，退出码 0；
- 全部确认 → `PASS`（当前不可能，因为字体/布局/资产仍有 PENDING）。

## 目录

```
design_engine/
├── config/design_tokens.py    # 固定变量 + 状态
├── assets/                    # background/frame/ornaments SVG（占位，PENDING）
├── components/                # bagua / hexagram / title / text / seal
├── layout/layout.py           # 固定区域坐标 + 越界/重叠检查
├── content/qian.json, kun.json
├── renderer.py                # SVG 合成 + PNG 渲染
├── validator.py               # 强制验证
└── renders/                   # 实际输出
```

## 已确认变量

- 画布：1536×1024 PNG
- 墨黑 `#0B0B0F` / 鎏金 `#D4AF37` / 月白 `#F5F1E8` / 朱砂 `#C0392B`
- 主线 4px / 辅线 2px / 点线 1px
- 八卦方位：乾上、巽右上、坎右、艮右下、坤下、震左下、离左、兑左上

## PENDING（不得称为正式参数）

- 标题字体文件/字号：当前用 `STKAITI.TTF` + 148px 作为**可运行占位**，未获批准
- 正文字体：当前 `STSONG.TTF`，未获批准
- 左右/底部/印章的精确矩形和字号：当前为 V3 目测近似
- 背景/外框/云纹资产：当前为 SVG 占位，`PENDING_ASSET_REBUILD`，**不是 V3 提取物**
- 印章规则：`SEAL-PENDING`
- 右侧“设计规范”面板：未实现，坐标 PENDING
- 64 卦经典文案/出处：未核验，当前 content 标记 `DRAFT_UNVERIFIED`

## 组件

| 组件 | 责任 |
|---|---|
| `components/bagua.py` | 固定 8 卦方位盘；不随卦变 |
| `components/hexagram.py` | 六爻几何；0=阴/1=阳，初爻在下 |
| `components/title.py` | 卦名 + 标题六爻 |
| `components/text_blocks.py` | 左右竖排 + 底部释文 |
| `components/seal.py` | 印章 |
| `renderer.py` | 合成固定层与内容层 |

## 验证器已覆盖

- 输出尺寸 1536×1024
- 固定颜色、线宽、画布
- 布局越界/重叠
- 字体文件存在性
- 标题/底部/侧栏粗略溢出
- 六爻编码与 SVG `data-hex-code` / `data-hex-line` 一致
- 固定图层（background/frame/ornaments/bagua）在乾/坤之间哈希一致
- 输出 PNG/SVG 非空、SHA-256 记录

## 固定层证明

`validation_result.json` 中 `fixed_layer_digests`：

- `layer-background`
- `layer-frame`
- `layer-ornaments`
- `layer-bagua`

乾/坤两稿的这四个 layer 哈希相同；标题、侧栏、底部、印章为可变层。

## 限制

- 当前渲染是**架构演示**，不是 V3 视觉复刻；背景资产是占位 SVG。
- 字体、字号、精确布局、右侧规范面板、印章规则仍未确认。
- 不制作完整坤卦，不启动 64 卦批量，不修改网站/数据库/部署。
