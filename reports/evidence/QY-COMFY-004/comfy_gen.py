# -*- coding: utf-8 -*-
"""ComfyUI 出图：SDXL Turbo，3:4 竖图（小红书首图比例）
用法: python comfy_gen.py "<正向提示词>" "<负向提示词>" <宽> <高> <输出路径> [seed]
"""
import json
import os
import sys
import time
import urllib.request

HOST = "http://127.0.0.1:8188"


def post(path, obj, timeout=60):
    data = json.dumps(obj).encode()
    req = urllib.request.Request(HOST + path, data=data,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())


def get(path, timeout=60):
    with urllib.request.urlopen(HOST + path, timeout=timeout) as r:
        return json.loads(r.read().decode())


def free_mem():
    # ⚠️ 绝对不要调用 /free —— 会卸载同事正在用的模型，破坏别人的工作
    print("[free] skipped by policy: 不卸载他人模型，只排队等待")


def build(positive, negative, w, h, seed):
    return {
        "3": {"class_type": "KSampler", "inputs": {
            "seed": seed, "steps": 6, "cfg": 1.5, "sampler_name": "euler_ancestral",
            "scheduler": "normal", "denoise": 1.0,
            "model": ["4", 0], "positive": ["6", 0], "negative": ["7", 0],
            "latent_image": ["5", 0]}},
        "4": {"class_type": "CheckpointLoaderSimple",
              "inputs": {"ckpt_name": "sd_xl_turbo_1.0_fp16.safetensors"}},
        "5": {"class_type": "EmptyLatentImage",
              "inputs": {"width": w, "height": h, "batch_size": 1}},
        "6": {"class_type": "CLIPTextEncode",
              "inputs": {"text": positive, "clip": ["4", 1]}},
        "7": {"class_type": "CLIPTextEncode",
              "inputs": {"text": negative, "clip": ["4", 1]}},
        "8": {"class_type": "VAEDecode", "inputs": {"samples": ["3", 0], "vae": ["4", 2]}},
        "9": {"class_type": "SaveImage",
              "inputs": {"filename_prefix": "xhs_cover", "images": ["8", 0]}},
    }


def main():
    positive = sys.argv[1]
    negative = sys.argv[2]
    w, h = int(sys.argv[3]), int(sys.argv[4])
    out = sys.argv[5]
    seed = int(sys.argv[6]) if len(sys.argv) > 6 else 42

    free_mem()
    time.sleep(2)
    body = {"prompt": build(positive, negative, w, h, seed), "client_id": "dsh"}
    r = post("/prompt", body, timeout=90)
    pid = r.get("prompt_id")
    print("[queue] prompt_id =", pid)

    for i in range(120):  # 最多等 240 秒
        time.sleep(2)
        try:
            h_ = get(f"/history/{pid}")
        except Exception:
            continue
        if pid in h_:
            entry = h_[pid]
            status = (entry.get("status") or {}).get("status_str", "?")
            outs = entry.get("outputs") or {}
            imgs = []
            for node in outs.values():
                for im in (node.get("images") or []):
                    imgs.append(im)
            if imgs:
                im = imgs[0]
                q = urllib.parse.urlencode({"filename": im["filename"],
                                            "subfolder": im.get("subfolder", ""),
                                            "type": im.get("type", "output")})
                data = urllib.request.urlopen(f"{HOST}/view?{q}", timeout=120).read()
                os.makedirs(os.path.dirname(out), exist_ok=True)
                open(out, "wb").write(data)
                print("[ok] saved", out, len(data), "bytes | status:", status)
                return
            if status not in ("?", "success"):
                print("[status]", status)
        # 进度
        if i % 10 == 0:
            try:
                qstate = get("/queue")
                running = len(qstate.get("queue_running", []))
                pending = len(qstate.get("queue_pending", []))
                print(f"  t+{i*2}s running={running} pending={pending}")
            except Exception:
                pass
    print("[timeout] no image produced")


if __name__ == "__main__":
    import urllib.parse  # noqa: F401  (used above)
    main()
