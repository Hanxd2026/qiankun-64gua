"""B3 title renderer: V3 fixed base, title-only replacement."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .hexagram import geometry, normalize, expected_rect_count

PKG = Path(__file__).resolve().parent
ROOT = PKG.parent
V3 = ROOT.parents[1] / "qian_v3" / "baseline" / "乾卦封面_八卦结构程序重绘_v3_乾卦标题修正.png"
# ROOT.parents: [0]=review_pending, [1]=design; V3 lives under design/qian_v3.

GOLD = (212, 175, 55, 255)
GOLD_LIGHT = (242, 217, 139, 255)
INK = (11, 11, 15, 255)
TITLE_CROP = (300, 20, 780, 150)
BARS_TARGET = (480, 40, 592, 150)
BARS_SOURCE = (780, 40, 892, 150)
CHAR_TARGET = (354, 34, 482, 158)
CHAR_SOURCE = (754, 34, 882, 158)
CENTER = (536.0, 91.5)
LINE_WIDTH = 80.0
LINE_H = 7.0
LINE_GAP = 5.0


def load_v3() -> np.ndarray:
    if not V3.exists():
        raise FileNotFoundError(f"V3 baseline not found: {V3}")
    return np.array(Image.open(V3).convert("RGB"))


def sha_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sha_array(arr: np.ndarray) -> str:
    return hashlib.sha256(arr.tobytes()).hexdigest()


def _remove_rect(rgb: np.ndarray, target: tuple[int, int, int, int]) -> np.ndarray:
    """Remove gold content inside a rect by inpainting only gold-ish pixels.

    Keeps the surrounding texture/glow instead of pasting a flat rectangle.
    """
    tx0, ty0, tx1, ty1 = target
    roi = rgb[ty0:ty1, tx0:tx1]
    r, g, b = roi[:, :, 0], roi[:, :, 1], roi[:, :, 2]
    m = ((r > 115) & (g > 78) & (b < 135) & (r > g) & (g > b)).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=1)
    full = np.zeros(rgb.shape[:2], np.uint8)
    full[ty0:ty1, tx0:tx1] = m
    bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    out = cv2.inpaint(bgr, full, 5, cv2.INPAINT_TELEA)
    return cv2.cvtColor(out, cv2.COLOR_BGR2RGB)

def _clone_rect(rgb: np.ndarray, target: tuple[int, int, int, int],
                source: tuple[int, int, int, int]) -> np.ndarray:
    """Seamless-clone a same-size background patch from the clean gap left of the title."""
    tx0, ty0, tx1, ty1 = target
    sx0, sy0, sx1, sy1 = source
    if (tx1 - tx0, ty1 - ty0) != (sx1 - sx0, sy1 - sy0):
        raise ValueError("patch size mismatch")
    src = rgb[sy0:sy1, sx0:sx1].copy()
    dst = rgb.copy()
    mask = np.full((ty1 - ty0, tx1 - tx0), 255, np.uint8)
    center = ((tx0 + tx1) // 2, (ty0 + ty1) // 2)
    out = cv2.seamlessClone(
        cv2.cvtColor(src, cv2.COLOR_RGB2BGR),
        cv2.cvtColor(dst, cv2.COLOR_RGB2BGR),
        mask, center, cv2.NORMAL_CLONE,
    )
    return cv2.cvtColor(out, cv2.COLOR_BGR2RGB)


def _composite_layer(base: np.ndarray, layer: Image.Image) -> np.ndarray:
    img = Image.fromarray(base).convert("RGBA")
    # glow is part of the layer; alpha-composite once
    return np.array(Image.alpha_composite(img, layer).convert("RGB"))


def _draw_hexagram(base: np.ndarray, lines: tuple[int, ...]) -> np.ndarray:
    layer = Image.new("RGBA", (base.shape[1], base.shape[0]), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for r in geometry(lines, CENTER[0], CENTER[1], LINE_WIDTH, LINE_H, LINE_GAP):
        d.rounded_rectangle(
            (r["x"], r["y"], r["x"] + r["w"], r["y"] + r["h"]),
            radius=1.5, fill=GOLD_LIGHT,
        )
    glow = layer.filter(ImageFilter.GaussianBlur(2.0))
    return _composite_layer(_composite_layer(base, glow), layer)


def _fit_font(path: str, text: str, target_w: int, target_h: int) -> ImageFont.FreeTypeFont:
    best, best_d = None, 1e18
    for size in range(80, 161):
        font = ImageFont.truetype(path, size)
        b = font.getbbox(text)
        w, h = b[2] - b[0], b[3] - b[1]
        d = abs(w - target_w) + abs(h - target_h)
        if d < best_d:
            best_d, best = d, font
    if best is None:
        raise RuntimeError("font fitting failed")
    return best


def _draw_kun_char(base: np.ndarray) -> tuple[np.ndarray, dict]:
    font = _fit_font(r"C:\Windows\Fonts\STKAITI.TTF", "坤", 82, 74)
    layer = Image.new("RGBA", (base.shape[1], base.shape[0]), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.text((414, 96), "坤", font=font, fill=GOLD_LIGHT,
           stroke_width=1, stroke_fill=GOLD_LIGHT, anchor="mm")
    bbox = d.textbbox((414, 96), "坤", font=font, anchor="mm", stroke_width=1)
    glow = layer.filter(ImageFilter.GaussianBlur(3.0))
    out = _composite_layer(_composite_layer(base, glow), layer)
    return out, {
        "font": "STKAITI.TTF",
        "font_size": font.size,
        "drawn_bbox": [int(v) for v in bbox],
        "target_bbox": [374, 59, 81, 74],
    }


def render(content: dict) -> tuple[np.ndarray, dict]:
    original = load_v3()
    lines = normalize(content["lines_bottom_up"])
    if content["name"] == "乾":
        expected = (1, 1, 1, 1, 1, 1)
    elif content["name"] == "坤":
        expected = (0, 0, 0, 0, 0, 0)
    else:
        raise ValueError("this prototype renders Qian/Kun only")
    if lines != expected:
        raise AssertionError(f"{content['name']} lines invalid: {lines}")

    out = _remove_rect(original, BARS_TARGET)
    font_meta = None
    if content["name"] == "坤":
        out = _remove_rect(out, CHAR_TARGET)
        out, font_meta = _draw_kun_char(out)
    clean = out.copy()
    out = _draw_hexagram(out, lines)

    allowed = np.zeros(original.shape[:2], bool)
    for x0, y0, x1, y1 in (BARS_TARGET, CHAR_TARGET):
        allowed[y0:y1, x0:x1] = True
    changed = np.abs(original.astype(np.int16) - out.astype(np.int16)).max(axis=2) > 0
    outside = changed & ~allowed
    meta = {
        "name": content["name"],
        "lines_bottom_up": list(lines),
        "geometry": {"center": list(CENTER), "width": LINE_WIDTH, "line_h": LINE_H, "gap": LINE_GAP},
        "rect_count": len(geometry(lines, *CENTER, LINE_WIDTH, LINE_H, LINE_GAP)),
        "expected_rect_count": expected_rect_count(lines),
        "changed_pixels": int(changed.sum()),
        "changed_outside_title_rects": int(outside.sum()),
        "font": font_meta,
        "central_bagua_sha_original": sha_array(original[250:820, 280:840]),
        "central_bagua_sha_output": sha_array(out[250:820, 280:840]),
    }
    if meta["changed_outside_title_rects"] != 0:
        raise AssertionError(f"{content['name']} changed outside title rects: {meta['changed_outside_title_rects']}")
    if meta["central_bagua_sha_original"] != meta["central_bagua_sha_output"]:
        raise AssertionError("central bagua changed")
    return out, meta, clean


def crop_title(full: np.ndarray) -> Image.Image:
    return Image.fromarray(full).crop(TITLE_CROP)


def zoom_title(full: np.ndarray, scale: int = 2) -> Image.Image:
    tile = crop_title(full)
    return tile.resize((tile.width * scale, tile.height * scale), Image.LANCZOS)
