---
doc_id: QY-REPORT-22
title: QY-COMFY-001 ComfyUI 本地环境盘点
version: 1.0.0
date: 2026-12-04
status: COMFYUI_ENV_AUDIT_PENDING_REVIEW
owner: DSH
reviewer: GPT
approver: 用户
scope: 只读环境盘点 / API 连通性 / 工作流设计
---

# QY-COMFY-001 ComfyUI 本地环境盘点

> 状态：`COMFYUI_ENV_AUDIT_PENDING_REVIEW`。本阶段只读检查与接口验证；**未生成作品、未启动 ComfyUI、未安装/删除模型或节点、未修改工作流**。

## 1. 结论

- 本机确实安装 ComfyUI Desktop，代码版本 **0.45.3**，数据目录 `D:\ComfyUI`，Desktop **1.2.3**。
- 当前 **ComfyUI 未运行**：8188 和 8000 均无监听；`curl` 退出码 7（连接失败）。
- 因此 `GET /system_stats`、`/object_info`、`/queue` **无法验证**；节点能力只能从代码/自定义节点目录读取，不能当作运行时 object_info 证据。
- GPU 为 **RTX 5060 Laptop GPU，8151 MiB**，当前 0 MiB 已用、7899 MiB 可用；8 GB 显存对已装的 12–19 GB 模型偏紧。
- 模型以视频/图像生成模型为主；**没有找到 ControlNet 或 IPAdapter 模型文件**；没有专用局部重绘模型。
- 三个候选工作流中，推荐 **C（蒙版局部精修）** 作为艺术加工主路线；A 仅用于独立背景层，B 用于材质贴图；三者都必须恢复受保护图层。

## 2. 安装目录与版本

| 项 | 实际值 |
|---|---|
| ComfyUI 代码目录 | `D:\Comfy-Desktop\ComfyUI-Installs\ComfyUI\ComfyUI` |
| ComfyUI 数据目录 | `D:\ComfyUI` |
| ComfyUI 版本 | `0.45.3`（`comfyui_version.py`） |
| 代码提交 | `71096d1af6c9d1c34fc42094ec4ec59768104786`（2026-11-12，`ComfyUI v0.45.3`） |
| Comfy Desktop | `1.2.3.0`，`D:\Users\lenovo\AppData\Local\Programs\ComfyUI\Comfy Desktop\Comfy Desktop.exe` |
| ComfyUI Manager | `4.2.1` |
| ComfyUI frontend | `1.57.1` |
| Python | `3.12.11`（uv cpython-3.12.11-windows-x86_64-none） |
| 另一套数据 | `E:\ComfyUI_Wan`（视频模型目录，被 extra_model_paths 引用） |

### 2.1 启动方式

- 桌面快捷方式：`Comfy Desktop.exe`，**快捷方式无参数**。
- `D:\ComfyUI\user\default\comfy.settings.json` 中 `Comfy.Server.LaunchArgs` 为空对象。
- 最近一次日志（`D:\Comfy-Desktop\ComfyUI-Installs\ComfyUI\logs\comfyui.log`，2026-10-24）显示：
  - `[assets] --enable-assets passed`
  - `[INFO] To see the GUI go to: http://127.0.0.1:8000`
  - 日志中出现 `Model storage policy: fast_disk=True`、dynamic VRAM 加载等。
- **任务给出的 8188 与当前 Desktop 历史端口 8000 不一致**；实际端口需等启动后确认。

> 本阶段未执行启动命令，避免擅自改变环境。

## 3. Python / GPU

| 项 | 实际值 |
|---|---|
| Python | 3.12.11 |
| GPU | NVIDIA GeForce RTX 5060 Laptop GPU |
| 总显存 | 8151 MiB |
| 当前已用 | 0 MiB |
| 当前可用 | 7899 MiB |
| 驱动 | 617.14 |
| CUDA UMD | 13.4 |
| 当前占用 GPU 的进程 | 仅 `douyin.exe`（N/A 统计）；无 ComfyUI |

## 4. 模型清单

模型根：

- `E:\ComfyUI_Wan\models`
- `D:\Comfy-Desktop\ComfyUI-Shared\models`
- `D:\ComfyUI\models`（多个目录 Junction 到 E 盘）

去重后 **40 个模型文件**：

| 类别 | 数量 |
|---|---:|
| checkpoints | 3 |
| diffusion_models | 9 |
| vae | 8 |
| loras | 5 |
| text_encoders | 6 |
| audio_encoders | 4 |
| upscale_models | 3 |
| clip | 1 |
| model_patches | 1 |

### 4.1 主要文件（按实际文件读取/大小）

| 文件 | 类别 | 大小 |
|---|---|---:|
| `minimax_h3_fl2va_pruned_fp8_scaled.safetensors` | diffusion | 19.52 GiB |
| `Wan2_1-I2V-14B-480p_fp8_e4m3fn_scaled_KJ.safetensors` | diffusion | 15.50 GiB |
| `wan2.2_s2v_14B_fp8_scaled.safetensors` | diffusion | 15.27 GiB |
| `minimax_h3_image_pruned_w4a8.safetensors` | diffusion | 11.69 GiB |
| `z_image_turbo_bf16.safetensors` | diffusion | 11.46 GiB |
| `sd_xl_turbo_1.0_fp16.safetensors` | checkpoint | 6.46 GiB |
| `anything-v5-PrtRE.safetensors` | checkpoint | 1.99 GiB |
| `ace_step_1.5_turbo_aio.safetensors` | checkpoint | 9.34 GiB |
| `qwen_image_2.1_int8_convrot.safetensors` | diffusion | 6.76 GiB |
| `Wan2.2-I2V-A14B-HighNoise-Q4_K_S.gguf` | diffusion (GGUF) | 8.15 GiB |
| `RealESRGAN_x4plus.pth` | upscale | 0.06 GiB |
| `4x-UltraSharp.safetensors` | upscale | 0.06 GiB |

### 4.2 读取方式与限制

- 36 个 `.safetensors`：读取文件头 JSON；其中 `sd_xl_turbo` 明确给出 `modelspec.architecture = stable-diffusion-xl-turbo-v1`，`qwen_image_2.1_vae` 给出架构字段；其余多数头内没有 architecture 字段。
- 2 个 `.gguf`：读取 `GGUF` magic/version。
- 2 个 `.pth`（`RealESRGAN_x4plus.pth`、`4x-UltraSharp.pth`）：**未用 torch 加载**，只按路径/文件名记录，类型判断为 provisional。
- **ControlNet：0 个文件；IPAdapter：0 个文件；clip_vision：0 个文件。**
- 没有独立的局部重绘模型/LaMa；只能依赖 ComfyUI 核心的 VAE inpaint + mask 节点。

## 5. 自定义节点

| 节点包 | 路径 | 版本 |
|---|---|---|
| `ComfyUI-GGUF` | `D:\ComfyUI\custom_nodes\ComfyUI-GGUF` | git `6ea2651e7df66d7585f6ffee804b20e92fb38b8a` |
| `ComfyUI_wav2lip` | `D:\ComfyUI\custom_nodes\ComfyUI_wav2lip` | git `4ed7fb15812acaf7d364d3a859c1523ad8b8274b` |

没有 IPAdapter、ControlNet、Impact Pack、LayerStyle 等艺术向节点包。

核心节点（从代码读取，不是运行时 object_info）：

- `VAEEncodeForInpaint`、`InpaintModelConditioning`
- `LoadImage`、`LoadImageMask`
- `ImageCompositeMasked`、`MaskComposite`、`FeatherMask`、`GrowMask`
- `ImageScale`、`ImageScaleBy`

## 6. API 连通性

检查时间：2026-12-04 11:57 +08:00；本机 `LAPTOP-BOVO70Q9`，DSH 与 ComfyUI 同机。

| 请求 | 结果 |
|---|---|
| `GET http://127.0.0.1:8188/system_stats` | **失败**：无监听，curl exit 7 |
| `GET http://127.0.0.1:8188/object_info` | **未验证**（连接失败） |
| `GET http://127.0.0.1:8188/queue` | **未验证**（连接失败） |
| `GET http://127.0.0.1:8000/system_stats` | **失败**：无监听，curl exit 7 |

`Get-NetTCPConnection -State Listen` 在 8000/8188 均无结果。  
因此：**不能确认 `/object_info` 的运行时节点列表，也不能读取 `/queue`。**

## 7. 三套候选工作流设计（不执行）

### A. 背景创作

| 项 | 设计 |
|---|---|
| 模型 | `sd_xl_turbo_1.0_fp16.safetensors`（6.46 GiB checkpoint，含 VAE/CLIP） |
| 输入 | 背景层 PNG（来自 `art_direction/layers/png/fixed_01_sky...` / `02_mountains...` 或 V3 背景参考裁片）；PNG 8-bit RGB |
| 节点 | `CheckpointLoaderSimple` → `LoadImage` → `VAEEncode`；`CLIPTextEncode` 正/负；`KSampler` → `VAEDecode` → `ImageScale` → `SaveImage` |
| 蒙版方式 | 生成阶段不使用 inpainting mask；输出整张背景层，外部按固定图层遮罩，受保护层不进入模型 |
| 参考控制 | **仅 img2img**；没有 ControlNet/IPAdapter，风格控制靠低 denoise + 固定 prompt/seed |
| 参数（建议） | 1024×1024，denoise 0.35–0.50，steps 8，cfg 1.0–2.0，固定 seed |
| 输出 | 独立背景 PNG（RGB，1536×1024 需外部分层缩放/合成） |
| 显存 | 6.5 GiB 模型 + 推理；8 GiB 需 lowvram/offload，未实测 |
| 可重复 | 固定 seed + 固定模型/采样器/prompt + 保存 workflow JSON |

### B. 材质装饰

| 项 | 设计 |
|---|---|
| 模型 | `sd_xl_turbo_1.0_fp16.safetensors`（生成金箔/云纹 tile）；若后续批准可换 Z Image Turbo，但 12.3 GiB 不适配 8 GiB |
| 输入 | 文本 prompt + 可选参考 tile PNG（8-bit RGB）；输出 RGB |
| 节点 | `EmptyLatentImage` / `LoadImage` → `VAEEncode`；`KSampler` → `VAEDecode` → `SaveImage`；`ImageScale` |
| 蒙版方式 | 生成阶段无 mask；材质 tile 的透明度由外部分层 alpha/颜色键生成，不直接改卡片 |
| 参考控制 | 文本 + img2img；无 ControlNet/IPAdapter |
| 参数 | 1024×1024 或 512×512 tile；固定 seed；denoise 0.5–0.7 |
| 输出 | RGB 材质图；透明度由外部分层遮罩/颜色键生成，不由 ComfyUI 直接输出 alpha |
| 显存 | 同 A |
| 可重复 | 同 A；需记录 tile 接缝处理策略 |

### C. 蒙版局部精修（推荐）

| 项 | 设计 |
|---|---|
| 模型 | `sd_xl_turbo_1.0_fp16.safetensors` |
| 输入 | 背景/图层 PNG（8-bit RGB）+ 8-bit 蒙版 PNG（白=重绘，黑=保留） |
| 节点 | `LoadImage` + `LoadImageMask` → `VAEEncodeForInpaint`（grow_mask_by）或 `InpaintModelConditioning`；`KSampler` → `VAEDecode` → `ImageCompositeMasked`（原图）→ `SaveImage` |
| 参考控制 | 原图 img2img + 蒙版；无 ControlNet/IPAdapter |
| 参数 | 1024×1024 tile 或 1536×1024；denoise 0.35–0.55；固定 seed；mask 外不参与重绘 |
| 输出 | 只输出背景/材质图层；文字、六爻、印章、八卦盘由**原始 SVG/PNG 图层恢复**，不交给模型 |
| 显存 | 6.5 GiB 模型 + 1536 画布可能 OOM；建议 1024 tile，必要时 `--lowvram` |
| 可重复 | 固定 seed + 模型/VAE/采样器 + mask SHA-256 + workflow JSON |

**推荐 C**：唯一能在“保护结构层”前提下做局部艺术加工；A 只用于独立背景层；B 只用于材质素材。  
原因：当前无 ControlNet/IPAdapter，A/B 很难稳定控制 V3 风格；C 用原图作底，控制最强。

## 8. 技术限制

1. **服务未运行**：无法验证 API、无法执行工作流；8188/8000 均失败。
2. **端口不一致**：任务默认 8188，Desktop 上次日志为 8000；启动后需确认。
3. **8 GB 显存偏小**：已装多个 12–19 GiB diffusion 模型；SDXL Turbo 6.46 GiB 也可能需要 offload。
4. **无 ControlNet/IPAdapter**：风格/结构控制只能靠 img2img + 蒙版，背景一致性有限。
5. **无专用 inpaint 模型**：只有核心 VAE inpaint 节点，质量未知。
6. **无艺术向自定义节点**：只有 GGUF 和 wav2lip。
7. **`.pth` 未解析**：两个放大模型只按路径记录，未做 torch 加载。
8. **模型类别部分依赖路径**：safetensors 头未普遍写 architecture；正式选型需逐个验证。

## 9. 下一阶段所需条件

1. 用户批准启动 ComfyUI Desktop；不擅自改启动参数。
2. 确认实际端口（8000/8188）并只绑定 loopback，不暴露公网。
3. GPT 确认主路线（建议 C）与是否允许后续安装 IPAdapter/ControlNet。
4. 确认受保护图层清单与 mask 区域；所有输出先落独立 `art_work/`，不覆盖原图。
5. 需要 16 GB+ 显存或接受 SDXL Turbo + offload；否则先做 1024 tile 局部试验。
6. 通过后先做单区、单 seed、单 workflow 的可重复试验，再谈批量。

## 10. 证据

- `reports/evidence/QY-COMFY-001/env_summary.json`
- `reports/evidence/QY-COMFY-001/api_checks.json`
- `reports/evidence/QY-COMFY-001/model_inventory.json`（40 个模型文件、路径、大小、safetensors/GGUF 头信息）

> 签署：DSH-8138cdf7 · 2026-12-04
