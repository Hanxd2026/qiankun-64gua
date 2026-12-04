# B3 六爻标题局部验证

## 状态

`B3_LOCAL_PROTOTYPE_PENDING_GPT_REVIEW`

本目录只验证 **B3：把 V3 标题中的三爻符号替换为完整六爻卦象**。不产出 64 卦批量，不改网站/数据库/部署，不把当前全矢量模板当 V3 母版。

## 文件

| 文件 | 用途 |
|---|---|
| `analysis.json` | V3 标题区只读测量、建议尺寸、掩膜/固定区检查 |
| `build.py` | 局部对照稿生成脚本（OpenCV/PIL，可复现） |
| `title_comparison.png` | 2×2 对照：V3 原图 / 乾 compact / 乾 expanded / 坤 compact |
| `title_original.png` | V3 标题裁片 |
| `title_qian_b3_compact.png` | 乾：6 条阳爻，80×7，gap 5 |
| `title_qian_b3_expanded.png` | 乾：6 条阳爻，80×9，gap 6 |
| `title_kun_b3_compact.png` | 坤：6 条阴爻，80×7，gap 5 |
| `clean_plate_qian_title.png` | 把原三爻去掉后的标题底片（局部修补示例） |
| `mask_title_bars.png` / `mask_title_left_char.png` | 修补掩膜（调试） |
| `content_schema.json` | 卦文数据字段规范草案 |
| `check.py` / `check_result.json` | 自动结构检查 |

## 复现

```powershell
cd D:\qiankun-64gua\design\qian_v3\b3_prototype
& 'D:\Program Files\Python314\python.exe' build.py
& 'D:\Program Files\Python314\python.exe' check.py
```

## 关键结论

- V3 标题三爻原始几何：**80×17，3 条，gap 10，整体 80×71**，中心 `(536, 91.5)`。
- 六爻 compact：**80×7，6 条，gap 5，整体 80×67**，可放回原高度；固定区外像素改动 **0**。
- 六爻 expanded：80×9，整体 84；辉光溢出标题内容矩形 **106 px**，不建议。
- 对照稿仍可见局部修补色差；正式模板需更细的背景克隆/接缝处理（见报告 C）。

## 限制

- V3 只有 PNG；标题左侧卦名要按每卦替换，字体只能用最接近的楷体族（当前 STKaiti），**不能保证与原图字形逐像素一致**。
- 印章统一规则未定；当前不替换印章。
- 本目录不是母版；只供 GPT/用户判断 B3 的尺寸与视觉平衡。
