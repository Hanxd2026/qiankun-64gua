# 本机 ComfyUI 出视频：实测记录（2026-10-21）

## 环境事实（实测，不是推测）

| 项 | 值 |
|---|---|
| ComfyUI 版本 | 0.37.0（Desktop 版，代码在 `D:\Comfy-Desktop\ComfyUI-Installs\ComfyUI\ComfyUI`） |
| 模型/输入/输出根 | `D:\ComfyUI`（models、input、output 都在这） |
| Python / torch | `D:\ComfyUI\.venv\Scripts\python.exe`，torch 2.10.0+cu130 |
| GPU | RTX 5060 Laptop，8.0 GB（vram_total 8518 MB） |
| RAM | 32 GB |
| 已有视频模型 | wan2.2_ti2v_5B_fp16（9.3G）、Wan2.2-I2V-A14B High/Low Q4_K_S GGUF（各 8.15G）、wan2.1-I2V-14B-480p fp8、wan2.2_s2v_14B、minimax_h3_fl2va |
| 加速 LoRA | lightx2v I2V 14B 480p、Wan2.2 I2V Lightx2v high/low、wan2.2_t2v_lightx2v_4steps |
| 文本编码器 | umt5_xxl_fp8（Wan 用）、qwen3.5_9b（Qwen-Image 用） |
| 插件 | ComfyUI-GGUF、ComfyUI_wav2lip |

## 启动方式（有坑）

必须**全权限**启动，否则卡死在 alembic 数据库初始化（`D:\ComfyUI\user` 不可写）：

```powershell
$env:TEMP='<工作区>\.vid-tmp\win-temp'; $env:TMP=$env:TEMP
& 'D:\ComfyUI\.venv\Scripts\python.exe' 'D:\Comfy-Desktop\ComfyUI-Installs\ComfyUI\ComfyUI\main.py' `
  --base-directory 'D:\ComfyUI' --port 8188 --listen 127.0.0.1 --disable-auto-launch
```

- 不设 `TEMP` 会报 `No usable temporary directory found`（沙箱的 TEMP 不可用）。
- 用 `curl.exe -s http://127.0.0.1:8188/system_stats` 验活；`Invoke-WebRequest` 在受限 PowerShell 里会报 0x5 假失败。

## 实测能跑通的工作流（API 格式，见 `run_wan.py`）

节点链：

```
UNETLoader(wan2.2_ti2v_5B_fp16) ┐
CLIPLoader(umt5_xxl_fp8, type=wan) ─ CLIPTextEncode ×2（正/负）
VAELoader(wan2.2_vae) ─┐
                       └─ Wan22ImageToVideoLatent(width,height,length,batch_size[,start_image])
KSampler(model, seed, steps, cfg, euler/simple, denoise=1.0)
VAEDecode → CreateVideo(fps=16) → SaveVideo(mp4)
```

图生视频只要给 `Wan22ImageToVideoLatent.start_image` 接一个 `LoadImage`。

## 实测性能（8 GB 显存）

| 任务 | 参数 | 耗时 |
|---|---|---|
| 文生视频 | 480×832，49 帧（3.06 秒），20 步，cfg 5.0 | **135 秒** |
| 图生视频 | 480×640，49 帧（3.06 秒），20 步，cfg 5.0 | **90 秒** |

5B 模型在 8 GB 上不需要切模型、不 OOM（ComfyUI 自动把权重分块搬上卡）。

## 已验证的结论

1. **文生视频质量可用**：`t2v_archive_room_480x832.mp4` 生成出「档案室里一台白色除湿机 + 暖光 + 纸箱货架」，构图和光影都成立。
2. **图生视频能锁住产品外形**：`i2v_tk600a_480x640.mp4` 里 TK600A 的三门柜体、控制台、抽屉结构全部保留，没有变形。
3. **图生视频不会自己换背景**：白底产品图进去，出来还是白底——模型强锚定首帧。想换场景必须先**合成**（把产品抠图贴到生成好的场景图上），再做 I2V；或者用 Qwen-Image-Edit 类模型先做图像编辑。
4. 时长上限：49 帧 ≈ 3 秒。要更长就加 `length`（81 帧 ≈ 5 秒，显存和时间同步上升），或者接首尾帧/续帧。

## 产品视频的正确工序（基于以上实测）

1. 用文生视频生成**空场景**（档案室/库房/机房，无产品）——已验证可行。
2. 产品图抠底（已有白底图则直接用）。
3. 合成：产品按透视/比例贴到场景图上（这一步质量决定成片质量）。
4. I2V：以合成图为首帧，prompt 只写**运动和氛围**（缓慢推近、尘埃漂浮、光线变化），不写产品长什么样。
5. 后期：ffmpeg 拼多段 + 字幕 + BGM；或走程序化视频路线（Remotion/hyperframes）做版面与字幕。

## 已知限制

- 8 GB 跑 14B I2V（GGUF Q4）需要 --lowvram 且很慢，未实测；5B 已够做 480p 测试片。
- 480×640/480×832 是测试分辨率；上 720p 显存会吃紧，建议用 14B + 4-step lightx2v LoRA 在云卡上跑。
- 音频：Wan 2.2 不出声，BGM/配音要后期加。

## 2026-11-07 追加：MiniMax H3 首帧（fl2va）实测 —— 跑通了

本机 ComfyUI 已升到 **0.42.0**（torch 2.10+cu130），自带 MiniMax H3 模板（`video_minimax_h3_i2v/r2v/t2v/...`）。

工作流（API 格式，见 `h3_i2v.py`）：

```
UNETLoader(minimax_h3_fl2va_pruned_fp8_scaled)
  + LoraLoaderModelOnly(minimax_h3_fl2v_turbo_4step_v1.0_768p)
CLIPLoader(qwen3vl_32b_minimax_h3_nvfp4_awq, type=minimax)
VAELoader(minimax_h3_video_vae_int8) + VAELoader(minimax_h3_audio_vae_fp32)
MiniMaxH3ImageToVideo(clip, vae, prompt, width, height, length, first_frame)
  → BasicGuider(model, conditioning) + RandomNoise + KSamplerSelect(res_multistep)
  → BasicScheduler(simple, steps=4) → SamplerCustomAdvanced
  → VAEDecode(video vae) + VAEDecodeAudio(audio vae) → CreateVideo(fps=24) → SaveVideo
```

实测（8 GB 显存 / 32 GB 内存）：

| 项 | 值 |
|---|---|
| 分辨率 | 448×448 |
| 长度 | 39 帧 = **1.625 秒** @24fps |
| 步数 | **4**（turbo LoRA，不是 20） |
| 耗时 | **55 秒** |
| 音频 | AAC 32kHz 立体声，mean -34.6 dB / max -4.1 dB —— **真生成了** |

结论修正：之前按 34 GB 权重推算"十几分钟"是**错的**。fp8 + 4 步 LoRA + 分块流式加载，权重不需要整块进显存，55 秒就出片。

行为差异（对比 Wan2.2 5B i2v）：Wan 5B 会把白底原样保留；H3 会把白底**重绘成真实场景**（窗户、吊顶、地砖、飘尘），代价是产品本身会被"发挥"（比例压扁、玻璃门结构变化）。→ 产品类画面宁可用 Wan 5B 保形，人物/剧情类用 H3。

已知问题：Qwen-Image 2.1 本机出图全是噪点（`TextEncodeQwenImage21` + `qwen3.5_9b...pe_t2i` 组合未跑通），所以首帧暂时只能用现成照片。

## 2026-11-07 追加：三机位短片段落（7 秒）

链路：Qwen-Image 2.1 出首帧（每张 30–40s）→ H3 fl2va 每镜头 75–85s → ffmpeg 硬切拼接。

| 镜头 | 首帧 | 动态 prompt 要点 | 时长 |
|---|---|---|---|
| S1 中景对视 | couple_first.png | 两人转头对视、发丝随车厢动、雨痕滑动 | 2.33s |
| S2 手部特写 | shot_hand.png | 手指沿铜扶手滑动、袖口位移、雨珠下淌 | 2.33s |
| S3 过肩背影 | shot_shoulder.png | 一次呼吸的肩线起伏、湿玻璃里霓虹抖动 | 2.33s |

成片 `ram_scene_3shots_7s.mp4`：512×768 / 24fps / 7.04s / 1.67MB，音轨由三个镜头各自的 H3 音效顺接。

**Qwen-Image 2.1 正确参数（此前踩坑记录）**：CLIP 必须是 `qwen3vl_8b_w4a8` + `type=qwen_image`（`qwen3.5_9b_...pe_t2i` 是提示词重写器，接 CLIPLoader 会出噪点）；KSampler **cfg=1.0、steps=25、euler/simple**；`TextEncodeQwenImage21` 的 negative 留空。

## 2026-11-07 追加：功能逐项实测（台词 / 字幕 / 配音 / 混音 / 插帧 / 首尾帧）

| 功能 | 做法 | 结果 | 耗时 |
|---|---|---|---|
| 台词生成 | prompt 里直接写中文对白 | ✅ **逐字生成**：whisper 回听得到「你還是來了 / 雨太大 沒有車了」，与写入一字不差 | 4.46s 片段 125s |
| 字幕 | ASS（微软雅黑 30pt，白字黑描边）+ `ass=` 烧录 | ✅ 简中显示正常，位置在底部安全区 | 即时 |
| 配音（TTS） | `edge-tts --voice zh-CN-XiaoxiaoNeural` | ✅ 4.03s 音频，3 秒出，自然度可接受 | 3s |
| 混音 | ffmpeg amix：原声 0.45 + TTS 1.0，延迟 300ms | ✅ 人声清楚，环境音不抢 | 即时 |
| 插帧 | ffmpeg minterpolate mci/aobmc 24→48fps | ✅ 4.46s→211 帧，8 秒 | 8s |
| 首尾帧 | first_frame + last_frame 同时给 | ⚠️ 能准确落到尾帧，但**首尾构图差太大时会"跳切"**，不是平滑运镜 | 85s |

**首尾帧的正确用法**：首尾两帧必须是同一机位、小幅变化（人物转头、表情变化、物体位移）；想换机位就切成两个镜头，别指望模型"运"过去。

**字幕踩坑**：`-vf "subtitles=...:force_style='FontName=Microsoft YaHei,FontSize=20,...'"` 会因引号/逗号解析失败；路径含 `C:` 还会被当选项分隔符。可行写法：`cd` 到 ass 所在目录，用 `-vf "ass=dialogue_zh.ass"`（相对路径）。

**未测项**：参考图 r2v（角色一致性）、续接 continuation、768p 高分辨率、SeedVR2 超分（插件缺失）、MiniMax Music（无本地权重，仅 API 模板）。

## 2026-11-07 追加：参考图 r2v（角色一致性）+ 音频构成取证

**r2v 实测**：`MiniMaxH3ReferenceToVideo`，参考图 = 从首帧裁出的女主（400×760），换到新场景（站台）。512×768 / 124 帧 / 5.17 秒 / **140 秒**出片。身份（黑长直、红裙、脸型）保住，末尾转头看镜头，附带雨声与电车进站音。

坑：`ref_images` 是动态输入口（COMFY_AUTOGROW_V3，前缀 `ref_image_`），API 里必须写成 `{"ref_image_0": ["6", 0]}`；`ref_image_size` 选 `match` 是快档，`max` 保身份更强但慢数倍。

**音频构成（频谱取证）**：
- 对话片段：人声共振峰清晰（0.8–1.4s / 2.1–4.4s），底层是均匀宽带噪声；**没有多普勒扫频**，即没有"汽车驶过"的事件音。
- 首尾帧片段：整段均匀噪声，**无人声**（whisper 只输出幻觉"—字幕by索兰娅—"），也没有雨点瞬态。
- 结论：H3 的环境声默认是**纹理**（room tone），不是**事件**；要"车开过 / 门响 / 脚步"，必须在 prompt 里点名或后期补音效。

**音频收尾经验**：4.44s 的对白塞进 4.48s 的片子，只剩 40ms 尾巴，听感像被切断 → 台词镜头至少留 0.3–0.5s 静帧或静音尾巴。
