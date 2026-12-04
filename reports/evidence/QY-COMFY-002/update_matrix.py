"""Fill model capability fields after the background hash job completes."""
import json
from pathlib import Path

ev = Path(r"D:\qiankun-64gua\reports\evidence\QY-COMFY-002")
matrix_path = ev / "model_capability_matrix.json"
hashes_path = Path(r"E:\tools\agent-scratch\2026-12-04\comfy_hashes.json")
data = json.loads(matrix_path.read_text(encoding="utf-8"))
hashes = json.loads(hashes_path.read_text(encoding="utf-8")) if hashes_path.exists() else {}
inv = {m["path"]: m for m in json.loads(Path(r"E:\tools\agent-scratch\2026-12-04\comfy_models.json").read_text(encoding="utf-8"))["models"]}


def family(name: str, category: str) -> tuple[str, str, str, float]:
    n = name.lower()
    if category == "checkpoints":
        if "sd_xl_turbo" in n:
            return "SDXL Turbo (checkpoint)", "CheckpointLoaderSimple", "integrated VAE/CLIP", 1.5
        if "anything-v5" in n:
            return "Stable Diffusion 1.5 (checkpoint)", "CheckpointLoaderSimple", "integrated VAE/CLIP", 1.0
        if "ace_step" in n:
            return "ACE-Step audio (checkpoint)", "CheckpointLoaderSimple", "qwen text encoders", 1.5
    if category == "diffusion_models":
        if "qwen_image_2.1" in n:
            return "Qwen-Image 2.1", "UNETLoader + CLIPLoader + VAELoader", "qwen3.5_9b_qwen_image_2.1 (8.82) + qwen_image_2.1_vae (0.63)", 9.5
        if "z_image_turbo" in n:
            return "Z-Image Turbo", "UNETLoader + CLIPLoader + VAELoader", "qwen_3_4b (7.49) + VAE (pairing unverified)", 8.0
        if "minimax_h3_image" in n:
            return "MiniMax H3 Image", "UNETLoader + CLIPLoader + VAELoader", "qwen3vl_32b (14.61) + minimax image vae (1.09)", 15.5
        if "minimax_h3_fl2va" in n:
            return "MiniMax H3 video/audio", "UNETLoader + CLIPLoader + VAELoader", "qwen3vl_32b + video/audio vae", 16.5
        if "wan" in n or "s2v" in n or "ti2v" in n:
            return "Wan 2.x video", "UNETLoader (or UnetLoaderGGUF) + CLIPLoader + VAELoader", "umt5_xxl + Wan VAE", 10.0
    if category == "vae":
        return "VAE", "VAELoader", "paired with matching diffusion/checkpoint", 0.5
    if category == "text_encoders":
        if "umt5" in n:
            return "UMT5-XXL text encoder", "CLIPLoader (type umt5)", "paired with Wan", 0.5
        return "Qwen text encoder", "CLIPLoader (model-specific type)", "paired with Qwen/Z/MiniMax", 1.0
    if category == "clip":
        return "CLIP-L", "CLIPLoader / DualCLIPLoader", "SD1.5 auxiliary", 0.3
    if category == "loras":
        return "Wan/Lightx2v video LoRA", "LoraLoaderModelOnly", "Wan video only", 0.5
    if category == "audio_encoders":
        return "wav2vec2 audio encoder", "audio-specific node", "audio only", 0.5
    if category == "upscale_models":
        return "ESRGAN/UltraSharp upscaler", "UpscaleModelLoader", "standalone", 0.3
    if category == "model_patches":
        return "InfiniteTalk video patch", "model patch node", "Wan video", 0.3
    return "unknown", "unknown", "unknown", 0.0


for row in data["models"]:
    arch, nodes, aux, overhead = family(row["name"], row["category"])
    h = hashes.get(row["path"], {})
    row["architecture"] = arch
    row["applicable_nodes"] = nodes
    row["required_aux"] = aux
    row["estimated_vram_gib"] = round(row["bytes"] / 1024**3 + overhead, 2)
    row["runtime_compatibility"] = "SOURCE_ONLY_RUNTIME_UNVERIFIED"
    if h.get("ok"):
        row["sha256"] = h["sha256"]
        row["hash_status"] = "FULL_SHA256"
    # score/note already filled by the initial matrix generator
data["summary"]["hashed"] = sum(1 for x in data["models"] if x.get("hash_status") == "FULL_SHA256")
data["summary"]["pending_hash"] = sum(1 for x in data["models"] if x.get("hash_status") != "FULL_SHA256")
matrix_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(data["summary"])
