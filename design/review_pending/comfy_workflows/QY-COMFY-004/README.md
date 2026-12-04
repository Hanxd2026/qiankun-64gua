# QY-COMFY-004 乾卦独立山水背景实验

状态：`DESIGN_ONLY_PENDING_APPROVAL`

本目录是基于**已有 ComfyUI 使用记录**做的实验准备，不是新环境安装。

## 复用依据

- `comfy_gen.py`：已验证的 `/prompt` → `/history` → `/view` 调用方式（地址 8188）。
- `Qwen_image_2.1_00005.png`：已有成功输出，内嵌完整 prompt/workflow；1376×768，seed `447606998181262`，25 steps，cfg 1.0，euler/simple。
- `t2i_workflow_qwen.json`：已有 Qwen Image 2.1 文本到图像 API 图。
- 模型：`qwen_image_2.1_int8_convrot` + `qwen3vl_8b_w4a8` + `qwen_image_2.1_vae_bf16`。
- 不安装任何模型/节点；只复用已有文件。

## 三个方向

| 文件 | 方向 | seed |
|---|---|---:|
| `A_ink_wash.json` | 水墨山水、云雾纵深 | 20261204 |
| `B_black_gold.json` | 墨黑底、鎏金山水 | 20261205 |
| `C_moon_white.json` | 月白留白、墨色山水+局部鎏金 | 20261206 |

## 固定执行参数

- 目标输出：**1536×1024**，3:2。
- 生成：`1152×768`（3:2，Qwen 2.1 图像 latent），再 `ImageScale` 到 1536×1024，`crop=disabled`，**不中心裁切**。
- `KSampler`：25 steps，cfg 1.0，euler/simple，denoise 1.0。
- 输出：独立背景 PNG，不含任何汉字、卦象、印章、八卦盘、边框。
- 种子固定；每个方向单独 JSON，不合并。

## 构图安全区

背景最终置于 1536×1024 卡片底层，以下区域必须低对比、少细节：

- 中央八卦盘：`x=292..828, y=267..803`，中心 `(560,535)`，半径约 268。
- 标题/六爻：`x=300..780, y=20..250`。
- 左侧文案：`x=132..240, y=350..755`。
- 右侧文案：`x=884..992, y=350..755`。
- 底部释文：`x=340..800, y=845..950`。
- 印章：`x=925..1007, y=800..882`。

背景可以有山形和雾，但不得在这些区域制造高亮金线、文字状纹理或强对比边缘。

## 运行前条件

- 用户批准启动 ComfyUI；按历史命令用 `main.py --base-directory D:\ComfyUI --port 8188 --listen 127.0.0.1 --disable-auto-launch`。
- TEMP 指向可写目录；不得调用 `/free`。
- 先 `curl.exe -s http://127.0.0.1:8188/system_stats` 验活，再执行单张。
- 当前代码 0.45.3 比历史 0.37.0 新，运行时节点兼容需先 `/object_info` 确认。
