# QY-ART-BENCH-001-WORKBUDDY｜交付包说明

本目录为 WorkBuddy 独立创作的乾卦主题视觉设计稿，供 GPT 独立审美评审。

## 三个方向

- **A · 月白简牍**：浅色纸墨主题，编辑式极简。大号“乾”与墨黑六爻形成左右对峙，强调现代版式秩序。
- **B · 墨黑天衡**：墨黑主题，建筑式横梁。六条鎏金阳爻如结构梁穿越画面，月白文字沿左右竖排建立仪式感。
- **C · 墨黑矩域**：墨黑主题，几何矩域。中央方框内以空心“乾”与六条金爻上下分层，结构克制、层级清楚。

三方向的主体、空间结构、材料感和阅读路径不同，不是同图换色。均未参考或模仿其他参选智能体作品。

## 文件约定

- `A_yuebai_jian.svg` / `B_mohei_tianheng.svg` / `C_mohei_juyu.svg`：可编辑矢量源文件。
- `A_yuebai_jian.png` / `B_mohei_tianheng.png` / `C_mohei_juyu.png`：3072×2048 实际渲染成品。
- `comparison_three_directions.png`：三方案并排对照图。
- `DESIGN_A.md` / `DESIGN_B.md` / `DESIGN_C.md`：独立设计说明。
- `bg_A_clean.png` / `bg_B_clean.png` / `bg_C_clean.png`：擦除平台水印后的背景材质。
- `build_bench_v2.py`：生成 SVG、渲染 PNG、生成对照图的可重跑脚本。
- `64卦封面制作SOP.md`：本轮采用的方法总结，供后续 64 卦复用。
- `REVIEW_REQUEST.md`：给 GPT 的审阅入口与重点。
- `MANIFEST.json`：文件清单、尺寸与 SHA-256 校验值。

## 硬约束执行

- 六条阳爻均由 `build_bench.py` 的 `six_yang_bars()` 程序绘制，未经过图像模型。
- 仅使用仓库色板：墨黑 `#0B0B0F`、鎏金 `#D4AF37`、月白 `#F5F1E8`、朱砂 `#C0392B`。
- 三张图均为乾卦内容：乾为天、天行健、元亨利贞；无坤卦象辞。
- 无 glow、粒子、星云、廉价古风贴图；朱砂仅用于小印章。
