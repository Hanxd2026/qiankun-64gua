# chen-beef-noodles-night

原始图片，未重生成/未压缩/未编辑。

- 仓库图片：`design/review_pending/comfy_workflows/QY-COMFY-005/evidence/chen-beef-noodles-night.png`
- 原始文件：`D:\ComfyUI\output\Qwen_image_2.1_00005.png`
- 原始文件名：`Qwen_image_2.1_00005.png`
- 尺寸：1376×768
- SHA-256：`3b68152b9344b1da8154362116f7920224355e7dc5b4ad4814304e857c15e5bd`
- 字节：1803476

## Workflow / 参数

- UI workflow：`chen-beef-noodles-night.workflow.json`
- API prompt：`chen-beef-noodles-night.api-prompt.json`
- 模型：`qwen_image_2.1_int8_convrot.safetensors`
- CLIP：`qwen3vl_8b_w4a8.safetensors`
- VAE：`qwen_image_2.1_vae_bf16.safetensors`
- prompt rewriter CLIP：`qwen3.5_9b_qwen_image_2.1_pe_t2i.int8_convrot.safetensors`
- seed：`447606998181262`
- steps：25
- cfg：1.0
- sampler：euler
- scheduler：simple
- denoise：1.0
- 分辨率选择：16:9, 1.0 MP, multiple 8 → 实际 1376×768
- 输出：PNG 8-bit sRGB（SaveImageAdvanced）

## 正向提示词

```text
傍晚的老街巷口，一家亮着暖黄灯光的小面馆，手写招牌上写着"老陈牛肉面"，
玻璃窗上冒着热气，一位穿红色围裙的老板正在灶台前下面条，
巷子里有骑自行车路过的行人，地面倒映着霓虹灯光，
电影感构图，35mm 胶片质感，浅景深，温暖的生活气息
```

## 反向提示词

```text
(empty)
```

## UNKNOWN

- 无。上述字段均从原图内嵌 prompt/workflow 读取。
