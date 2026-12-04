# QY-COMFY-006 乾卦背景 B 方案对照实验

状态：`GPT_REVIEW_PENDING`

本次只生成 B 一张；未生成 C、未合成正式卡片、未修改 A 原图/V3/渲染代码/ComfyUI 安装。

## 产物

| 文件 | 说明 |
|---|---|
| `evidence/B_black_gold_original.png` | B 原始 PNG，1536×1024，未压缩 |
| `evidence/B_black_gold_prompt.json` | 实际提交的 API prompt 图 |
| `B_black_gold.json` | 完整工作流 JSON |
| `evidence/B_black_gold_metadata.json` | 模型哈希、prompt/negative、seed、参数、耗时、显存 |
| `evidence/B_black_gold_safe_area_check.json` | 与 A 相同安全区标准的指标 |
| `evidence/B_black_gold_safe_areas.png` | B 安全区标注图 |
| `evidence/A_B_comparison.png` | A/B 并列对照图（3072×1080，原图分辨率并排） |
| `evidence/A_B_safe_area_comparison.json` | A/B 安全区指标对照 |

## B 结果

- 尺寸：1536×1024，RGB
- SHA-256：`fcd0baf8105c98e049171205d043e8f466e3055ddac04ad1663f14d07d56f4bd`
- 字节：1,445,324
- seed：20261205
- steps：25
- cfg：1.0
- sampler：euler
- scheduler：simple
- denoise：1.0
- 实际执行：66.93 秒
- 显存峰值：6,385 / 8,151 MiB；中位数 5,745 MiB

模型：

- `qwen_image_2.1_int8_convrot.safetensors` `cb74113c…aa57d`
- `qwen3vl_8b_w4a8.safetensors` `7754425e…824eb`
- `qwen_image_2.1_vae_bf16.safetensors` `bb21f747…b7c9`

## 正向提示词

```text
Dark oriental ink landscape background, near-black ink ground, 3:2 horizontal composition, mountain masses concentrated on the left and right edges and lower corners, distant ridges fading into layered mist, deep atmospheric perspective, the central area deliberately empty dark negative space for a later gold symbol overlay, clean quiet upper title band and lower text band, restrained antique gold rim light on a few distant ridge edges, subtle mineral pigment texture, moon-white mist highlights only, no large white or pale background, no text, no symbols, no seal, no frame, no people
```

## 反向提示词

```text
large white background, white paper, bright sky, pale background, centered mountain, busy center, text, letters, Chinese characters, calligraphy, seal, hexagram, bagua, card frame, watermark, logo, people
```

## 安全区对照（同标准）

| 区域 | A 平均亮度 / std / 梯度 | B 平均亮度 / std / 梯度 |
|---|---|---|
| 标题/六爻 | 243.9 / 0.9 / 3.1 | **6.0 / 0.6 / 1.6** |
| 八卦盘 | 208.8 / 44.7 / 16.6 | **12.2 / 8.9 / 5.5** |
| 左侧文案 | 151.6 / 70.3 / 32.9 | 43.0 / 36.8 / 39.8 |
| 右侧文案 | 219.3 / 25.2 / 11.7 | **10.4 / 1.5 / 2.1** |
| 底部释文 | 178.3 / 35.3 / 25.3 | **6.2 / 0.8 / 2.0** |
| 印章 | 235.4 / 8.0 / 7.0 | **8.9 / 0.9 / 2.3** |

B 的中央、标题、底部、印章区明显更暗且低细节；左侧文案区仍有山体细节，供 GPT 审美裁定。此处不宣布审美 PASS。

## A 原图保持

A 原图：`reports/evidence/QY-COMFY-005/A_ink_wash_original.png`  
SHA-256：`85a3b8efdf0c7d42d9908b4d46c397779759c1c403a77dddadf71d6600c3e11e`  
本次未修改。

## 运行环境

与 QY-COMFY-005 相同的隔离运行方式：v0.37.0 历史代码 worktree + scratch shim，`127.0.0.1:8188`；不安装/升级。当前 0.45.3 仍未通过生产验证。
