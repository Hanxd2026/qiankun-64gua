# QY-COMFY-002 工作流设计文件

状态：`DESIGN_ONLY_NOT_EXECUTED`

本目录只有**设计稿**，不是可执行的生产工作流。ComfyUI 当前未运行，无法提交/执行/验证。

| 文件 | 用途 |
|---|---|
| `WF-01_background.json` | 东方山水独立背景层 |
| `WF-02_materials.json` | 鎏金/云纹/金箔材质 tile |
| `WF-03_inpaint.json` | 蒙版局部艺术精修 |

## 通用约束

- 只输出背景/材质层；六爻、标题文字、左右文案、底部释文、印章、中央八卦盘由原图层恢复。
- 不允许整张卡片进入模型。
- `sd_xl_turbo_1.0_fp16.safetensors` 是当前 8GB 显存下相对可行的候选；不是审美最优。
- 所有工作流均使用固定 seed、固定模型、固定 sampler/scheduler；正式执行需保存完整 metadata。
- 这些 JSON 是 ComfyUI API prompt 形式的**节点图**；运行时需要模型/节点实际存在，当前未验证。
- 输入图片/蒙版需按实际运行环境重新上传；文件中的占位名不是已存在素材。

## 结构保护

最终合成顺序固定：

```
background/material（AI 输出）
+ original bagua（原始）
+ original frame（原始）
+ original title/hexagram（原始）
+ original side/bottom text（原始）
+ original seal（原始）
```

受保护区域必须通过像素一致性检查；不通过则拒绝输出。

## 可重复性记录字段

每次运行必须记录：workflow id/version、模型文件名+完整 SHA-256、节点+版本、prompt、negative prompt、seed、steps/cfg/sampler/scheduler/denoise、输入/蒙版/输出 SHA-256、ComfyUI 版本、GPU、日期。
