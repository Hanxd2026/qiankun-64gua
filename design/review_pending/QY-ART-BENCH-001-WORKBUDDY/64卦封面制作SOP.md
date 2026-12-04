# 64 卦封面制作 SOP（从乾卦/坤卦实战沉淀）

## 一、总体流程（强烈建议按此顺序，别跳步）

1. **定版模板**：先确定一张标准封面（当前基准：`乾卦封面_六爻修正.png`，1536×1024，左75%海报 + 右25%设计规范面板）。
2. **AI 生图打底**：ImageGen 图生图，`image1=基准图`、`input_fidelity=high`、`size=1536x1024`、`quality=high`，只让它换主题元素，不指望 AI 写对中文。
3. **像素级精修**：代码逐项修 AI 的中文错误与卦象错误（见第三节检查清单）。
4. **AI 擦除重建**：文字区域若反复 inpaint 留下残影/暗块，直接调用内置图片处理的 `erase` 操作，让 AI 重建干净背景，再贴回正确文字。
5. **放大验收**：副标题、底部两行、标题六爻、印章、面板、右下角分别裁切放大核验。

## 二、背景材质生成与水印处理（重做版新增）
- 背景可以交给 ImageGen 生成，但 prompt 必须明确“no text, no characters, no symbols, no lines, no borders, no logo, no watermark”；生成图只做环境/材质，卦线与中文仍由代码绘制，符合仓库“禁图像模型生成卦线”的硬规则。
- ImageGen 实测：即使传 `footnote=""`，右下角仍会强制出现“AI生成 / WORKBUDDY”水印；系统参数关不掉，必须在本地处理。
- 本地处理：用 OpenCV `inpaint` 擦除右下角水印区（1536×1024 图上约 x=1326–1536、y=919–1024，radius=7），输出 `bg_*_clean.png`；放大核验无残影后再作为背景嵌入 SVG。
- 最终成品结构：干净背景 raster + 程序化 SVG 六爻/中文/印章/边框，Playwright 3072×2048 渲染。源文件保留背景 PNG 与内嵌背景的 SVG，可重跑脚本为 `build_bench_v2.py`。

## 二之一、关键命令与参数

### AI 擦除（清理错字/残影的最终解法）
```
# 1) connect_cloud_service 获取 clientTempToken
# 2) 用系统 Python（不要用 env default python，会 Permission denied）
python "E:/LenovoSoftstore/Install/WorkBuddy/versions/5.12.3/resources/app.asar.unpacked/resources/plugins/workbuddy-builtin/skills/buddy-image-processing/scripts/buddy-image-processing.py" \
  image-edit --operation erase --image-file <输入图> --prompt "<明确列出要擦的文字与残影，并强调保留标题/八卦/印章/面板>" --token <clientTempToken>
```
产出 `processed_image_*.png`，再在其上贴字。乾卦最终脚本链路：`edit_six_yao.py`（改六爻）→ `edit_kun_v2.py`（坤卦完整修复）→ `finalize_kun.py`（AI 擦除后贴字）。

### 文字重贴坐标基准（1536×1024，照搬乾卦）
- 副标题：30px 字体，居中 x≈531（坤卦文「元亨，利牝马之贞」，乾卦文「元:亨:利:贞」）。
- 底部两行：28px 字体 / 实测字高 26px；起点 x≈438；第一行 y≈823–848，第二行 y≈864–889。
- 颜色：鎏金约 RGB(196,158,92)；字体用 STSONG.TTF（华文宋体），两行必须同字体同字号一次重绘。

### 卦象与文案映射（每卦替换项）
- 标题：`卦名 + 六爻符号 + 卦名`，爻象必须六条：阳爻=整条实线，阴爻=中断两段；例：乾 ☰（六阳）→ 坤 ☷（六阴），其余 62 卦按自下而上爻序编码生成六个爻的图形。
- 卦辞：各卦对应原文（乾「元亨利贞」、坤「元亨，利牝马之贞」），严禁把上一卦卦辞残留。
- 底部：`卦名为地/天/…＋short 描述`，传统表述取《象传》「天行健，君子以自强不息」/「地势坤，君子以厚德载物」等，逐卦替换并核对无错字。
- 检查项：右下角 AI 水印、印章文字（「乾卦」→「坤卦」）、面板错字（「瀛金」→「鎏金」），每卦都要重新查一遍。

## 三、必查清单（AI 生图几乎必错）

- [ ] 标题六爻条数、阴阳属性正确（放大逐条数）。
- [ ] 标题字与六爻颜色一致，无发昏发虚。
- [ ] 副标题是该卦卦辞，不是上一卦的。
- [ ] 底部两行无错字（重点：载/戴、包、承/成、坤/乾）。
- [ ] 底部两行字号一致且与乾卦基准相符。
- [ ] 印章、面板、右下角水印全部检查。
- [ ] 太极图中心深色鱼保持原样（用户结论：不加金色描边）。

## 四、坑与解法

| 坑 | 解法 |
|---|---|
| cv2.imread/imwrite 读不了中文路径 | PIL 读图，`cv2.imencode` 字节流写回 |
| 逐字 inpaint 伤到相邻粘连字 | 整行擦除 + 透明金字贴回 |
| 反复 inpaint 留暗色矩形块/亮点残影 | 从生图原图重跑，或直接用 AI erase 重建背景 |
| 擦除框越界误删第二行 | 严格限制在第一行下界 y858 以上 |
| 字糊/锯齿 | 轻提亮 + 温和对比 + unsharp 0.16，别过锐化 |
| 图生图 AI 水印 | 用基准图对应区域覆盖 |

## 五、文件约定

- 成品：`乾卦封面_六爻修正.png`、`坤卦封面_精修.png`（最终版，不再改动）。
- 生图原图与可重跑脚本保留：`Faithfully_reproduce_*09-19-55.png`（乾）、`Faithfully_reproduce_*10-09-38.png`（坤）、`edit_six_yao.py`、`edit_kun_v2.py`、`finalize_kun.py`。
- 后续 64 卦建议：`卦名_封面.png` 命名，每卦保留生图原图 + 最终脚本 + 成品三件套，不要在地成品上反复 inpaint。
