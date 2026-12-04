---
doc_id: QY-REPORT-24
title: QY-COMFY-004 复用已有 ComfyUI 与乾卦山水实验准备
version: 1.0.0
date: 2026-12-04
status: REUSE_EXISTING_COMFYUI_PENDING_REVIEW
owner: DSH
reviewer: GPT
approver: 用户
scope: 复用记录 / 模型与工作流兼容 / 三个山水方向 / 执行条件
---

# QY-COMFY-004 复用已有 ComfyUI 与乾卦山水实验准备

> 状态：`REUSE_EXISTING_COMFYUI_PENDING_REVIEW`。本阶段只做复用调查、兼容检查与实验准备；**未启动 ComfyUI、未生成新图、未安装/升级、未覆盖原图**。

## 1. 纠正前置判断

前置 QY-COMFY-001/002 在“8188 当前未监听”时，把 ComfyUI 写成了未验证/不可直接使用，**结论过重**。实际记录表明：

- ComfyUI 已安装，并曾在其他会话中**实际出图/出视频**；
- 历史启动方式是 `main.py --port 8188 --listen 127.0.0.1`；
- 有完整 API 调用脚本和成功输出；
- 当前 8188/8000 未监听，只说明**本次采样时服务没启动**，不等于环境不可用。

本次不重装、不重建；只复用。

## 2. 找回的既有使用记录

### 2.1 启动方式

来源：`C:\Users\lenovo\Documents\deepseek-harness\default-workspace\video-tests\README.md`（2026-10-21 实测记录）。

```powershell
$env:TEMP='<工作区>\.vid-tmp\win-temp'; $env:TMP=$env:TEMP
& 'D:\ComfyUI\.venv\Scripts\python.exe' `
  'D:\Comfy-Desktop\ComfyUI-Installs\ComfyUI\ComfyUI\main.py' `
  --base-directory 'D:\ComfyUI' `
  --port 8188 --listen 127.0.0.1 --disable-auto-launch
```

历史环境事实：

| 项 | 历史值 |
|---|---|
| ComfyUI | 0.37.0（当前代码已是 0.45.3） |
| Python | 3.12.11 |
| torch | 2.10.0+cu130 |
| GPU | RTX 5060 Laptop，8123 MB |
| RAM | 32 GB |
| VRAM 状态 | `NORMAL_VRAM` |
| 端口 | 8188 |

历史记录明确提醒：TEMP 不可写会报 `No usable temporary directory found`；受限 PowerShell 里 `Invoke-WebRequest` 可能假失败，应使用 `curl.exe`。

> 注意：这是**实际跑通的 8188 入口**。Comfy Desktop 默认走 8000，不是本次复用入口；不要用 Desktop 默认端口替代历史成功路径。

### 2.2 已验证的 API 调用方式

`C:\Users\lenovo\Documents\deepseek-harness\default-workspace\comfy_gen.py`：

1. `POST /prompt`，body 为 `{"prompt": <API graph>, "client_id": "dsh"}`；
2. 轮询 `GET /history/{prompt_id}`；
3. 从 outputs 取 `filename/subfolder/type`，`GET /view` 下载图片；
4. **明确不调用 `/free`**，避免卸载他人正在用的模型。

这是本次要复用的调用方式，不引入 API v2。

### 2.3 已有成功输出

| 输出 | 尺寸 | 证据 |
|---|---|---|
| `D:\ComfyUI\output\Qwen_image_2.1_00005.png` | 1376×768 | Qwen Image 2.1 实际输出；PNG 内嵌 prompt/workflow；SHA-256 `3b68152b…e5bd` |
| `Qwen_image_2.1_00001~00005.png` | 1024/1376×768 | Qwen 2.1 多次成功输出 |
| `D:\ComfyUI\output\logo\01_circle_check_00001_.png` | 1024×1024 | SDXL Turbo 成功输出，seed 1000 |
| `D:\ComfyUI\output\logo2\01_circle_check_00001_.png` | 512×512 | SDXL Turbo 成功输出，seed 2000 |

Qwen 样张内嵌参数：模型 `qwen_image_2.1_int8_convrot` + `qwen3vl_8b_w4a8` + `qwen_image_2.1_vae_bf16`；KSampler 25 steps、cfg 1.0、euler/simple、seed `447606998181262`。样张内容是街景，不是山水；它证明的是**模型能跑通**，不是“已经生成山水”。

### 2.4 已有工作流

| 工作流 | 性质 | 复用判断 |
|---|---|---|
| `_scratch-imgdemo\t2i_workflow.json` | Qwen Image 2.1 文生图，1024²，25 steps，cfg1 | 作为本次三个方向的基础 |
| `_scratch-imgdemo\edit_workflow.json` | Qwen Image 2.1 图像条件编辑（`TextEncodeQwenImage21.images.image_1`） | 可作为“参考图编辑”，但**不是 mask inpaint**，不保证结构锁定 |
| `comfy_gen.py` | SDXL Turbo 文生图 API 调用 | 作为 API 调用模板 |
| Qwen 输出内嵌 workflow | Qwen 2.1 实际运行图 | 作为节点/参数交叉证据 |

**没有找到已成功运行的 mask inpaint 工作流**；`edit_workflow` 是整图图像条件编辑，不能称为蒙版局部重绘。

## 3. 复用模型（完整哈希）

| 模型 | 路径 | 完整 SHA-256 | 角色 |
|---|---|---|---|
| `qwen_image_2.1_int8_convrot.safetensors` | `E:\ComfyUI_Wan\models\diffusion_models` | `cb74113cb03faecd79611b01fd7fd642f0aa60d6f0b95086abee214d75eaa57d` | 主模型 |
| `qwen3vl_8b_w4a8.safetensors` | `E:\ComfyUI_Wan\models\text_encoders` | `7754425e55e7bea2bfde4dde59a4cc236cb44e5ee9c215ea66ef8d47012824eb` | 文本/多模态编码 |
| `qwen_image_2.1_vae_bf16.safetensors` | `E:\ComfyUI_Wan\models\vae` | `bb21f7473051e1ac368515dd3f2e15cd44d7a11748ee8823e1ddca3e4876b7c9` | VAE |
| `qwen3.5_9b_qwen_image_2.1_pe_t2i.int8_convrot.safetensors` | `E:\ComfyUI_Wan\models\text_encoders` | `9182abae56fe05459840a86d22abd21f972061c92fce032630af680c8c5178d3` | 历史 prompt 改写用；本次基础图不依赖 |
| `sd_xl_turbo_1.0_fp16.safetensors` | `E:\ComfyUI_Wan\models\checkpoints` | `e869ac7d6942cb327d68d5ed83a40447aadf20e0c3358d98b2cc9e270db0da26` | 备用/Logo 已用 |

当前代码 0.45.3 源码中已确认 `TextEncodeQwenImage21`、`QwenImage21Cache`、`UNETLoader`、`CLIPLoader`、`VAELoader` 存在；但**运行时 `/object_info` 未验证**（服务未启动）。

## 4. 三个艺术方向

三个方向均使用同一套 Qwen 模型；基础图 1152×768（3:2），再 `ImageScale` 到 **1536×1024**，`crop=disabled`，**不中心裁切**。仅输出背景层，不含汉字/卦象/印章/八卦盘/边框。

| 方向 | 文件 | 画面 | seed |
|---|---|---|---:|
| A 水墨山水 | `comfy_workflows/QY-COMFY-004/A_ink_wash.json` | 水墨远山、云雾纵深、纸感、克制的暖灰地平线 | 20261204 |
| B 墨黑鎏金 | `B_black_gold.json` | 近黑墨底、暗山剪影、远山鎏金边光、金雾/矿物颗粒 | 20261205 |
| C 月白留白 | `C_moon_white.json` | 月白负空间、墨色山体、少量鎏金边光、传统留白 | 20261206 |

### 4.1 构图安全区

背景最终位于 1536×1024 卡片底层，以下区域必须低对比、少细节：

| 区域 | 坐标 |
|---|---|
| 六爻/标题 | `x=300..780, y=20..250` |
| 中央八卦盘 | `x=292..828, y=267..803`，中心 `(560,535)` |
| 左侧文案 | `x=132..240, y=350..755` |
| 右侧文案 | `x=884..992, y=350..755` |
| 底部释文 | `x=340..800, y=845..950` |
| 印章 | `x=925..1007, y=800..882` |

允许在边缘和下方有山形/雾；禁止在安全区制造高亮金线、文字状纹理或强对比边缘。

### 4.2 提示词策略

- 正向：明确“独立背景、3:2、山水、雾、纵深、留白、无文字/符号/印章/卡片”。
- 负向：中文+英文列“汉字、文字、书法、印章、卦象、六爻、八卦盘、边框、标题、水印、签名、logo”。
- 不使用整张乾卦卡片作为图生图输入；避免模型重绘文字/六爻。
- V3 作为**视觉 brief**（色彩、山形、层级）使用；本次不把整卡喂给模型。若后续要图像条件，只允许使用**去字/去卦的背景plate**，并明确它不是强控制。

## 5. 本地执行条件

### 5.1 当前状态

- 服务：**未运行**；8188/8000 均无监听。本次不启动。
- GPU：RTX 5060 Laptop，**8151 MiB 总显存，7899 MiB 可用**。
- Python/torch：3.12.11 / 2.10.0+cu130，CUDA 可用。
- 当前代码版本：0.45.3（历史成功记录是 0.37.0；节点源码存在，但运行时兼容需验证）。

### 5.2 启动前置（待批准）

- 使用历史命令，不改成 Desktop 默认 8000；仅 `127.0.0.1`。
- 设置可写 TEMP（避免 `No usable temporary directory found`）。
- 用 `curl.exe -s http://127.0.0.1:8188/system_stats` 验活，不用受限的 `Invoke-WebRequest`。
- 不调用 `/free`；不杀/不卸载他人模型。
- 先查 `/object_info` 确认 Qwen 节点；当前 0.45.3 可能和历史 0.37.0 有差异。

### 5.3 低显存条件

源码支持 `--lowvram`、`--novram`、`--cpu-vae`、`--reserve-vram`、`--disable-smart-memory`。历史 Qwen 样张在 8GB 上实际跑通（1376×768，历史记录约 30–40 秒/张）；本次 1152×768 生成后放大，理论上比 1536 直接生成更稳，但**未实测**。

## 6. 预计输出与验证

每个方向只生成 1 张，固定 seed；预计输出：

- PNG，**1536×1024**，3:2，RGB；
- 仅背景，无文字/符号/印章/卦象；
- 记录：模型名+完整 SHA-256、节点、prompt/negative、seed、25 steps/cfg1/euler/simple、输入（无）、输出 SHA-256、耗时、峰值显存（采样 `nvidia-smi`）。

验证项：

1. 尺寸/比例：输出严格 1536×1024，3:2；不是中心裁切产物。
2. 内容：无汉字、卦象、印章、八卦盘、边框；无卡片构图。
3. 安全区：对六个受保护区域计算亮度/局部梯度，避免高对比背景；人工/GPT 复核。
4. 可重复性：同 seed/模型/参数复跑，输出 hash 应一致（同版本/同硬件）。
5. 结构保护：背景层之后必须用**同一 SVG 渲染上下文**恢复文字/六爻/印章/八卦，不能用分层 PNG 直接合成。

### 6.1 10,059 差异像素复核（关键）

此前分层 PNG 合成与原始乾卦图比较：

- `changed_gt2 = 10,059`；`changed_gt10 = 9,176`；`changed_gt30 = 6,734`；
- 位置分布：左侧文案 2,280；右侧文案 2,403；底部释文 3,606；印章 467；八卦盘内文字/边缘 1,302；标题/六爻 0；其余 1；
- 近图层 alpha 边缘 8,302；非近边缘 1,757；
- **保护检查结论：FAIL**（侧边文案、底部、印章、八卦区域均有差异）；标题/六爻该 bbox 为 0，但不等于整图通过。

解释：差异主要是分层 PNG 单独渲染造成的字形/金色边缘抗锯齿差异，不是文字内容或坐标移动；但按“像素级一致性”标准，**不能标记 PASS**。正式合成应采用单个 SVG 渲染上下文，而不是先独立渲染 text/seal/bagua PNG 再 PIL 叠加。

## 7. 推荐执行顺序（待批准）

1. 用户批准启动 ComfyUI；只启动，不生成；
2. `curl` 验活，`/object_info` 确认 Qwen 节点；
3. 只跑 A 方向 1 张 1152×768，确认显存/耗时/输出；
4. 再跑 A 的 1536×1024 放大与 B/C 各 1 张；
5. GPT 审阅三张背景；通过后再做单张卡片合成与保护像素检查；
6. 不批量、不覆盖原图、不改正式模板。

## 8. 证据文件

- `reports/evidence/QY-COMFY-004/startup_record.json`
- `reports/evidence/QY-COMFY-004/reuse_models.json`
- `reports/evidence/QY-COMFY-004/existing_outputs.json`
- `reports/evidence/QY-COMFY-004/Qwen_image_2.1_00005.png` 及 embedded prompt/workflow
- `reports/evidence/QY-COMFY-004/comfy_gen.py`、`t2i_workflow_qwen.json`、`edit_workflow_qwen.json`
- `reports/evidence/QY-COMFY-004/protection_check.json`、`diff_qian.png`

> 签署：DSH-8138cdf7 · 2026-12-04
