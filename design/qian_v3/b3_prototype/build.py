"""B3 local title prototype: replace the 3-line title symbol with a 6-line gua.

Read-only with respect to the V3 baseline. Everything is computed on an
in-memory copy; outputs are written under b3_prototype/.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
V3 = ROOT.parent / "baseline" / "乾卦封面_八卦结构程序重绘_v3_乾卦标题修正.png"
GOLD = (212, 175, 55, 255)
GOLD_LIGHT = (242, 217, 139, 255)
CROP = (300, 20, 780, 150)  # x0, y0, x1, y1 (title block only, subtitle excluded)
BAR_RECT = (489, 48, 585, 139)
LEFT_CHAR_RECT = (360, 40, 476, 151)
TITLE_CENTER_X = 536
TITLE_CENTER_Y = 91.5
SIX_LINE_COUNT = 6


def load_rgb(path: Path) -> np.ndarray:
    buf = np.fromfile(str(path), dtype=np.uint8)
    bgr = cv2.imdecode(buf, cv2.IMREAD_COLOR)
    if bgr is None:
        raise RuntimeError(f"cannot decode {path}")
    return cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)


def rgb_to_cv(rgb: np.ndarray) -> np.ndarray:
    return cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)


def cv_to_rgb(bgr: np.ndarray) -> np.ndarray:
    return cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)


def gold_mask(rgb: np.ndarray, rect: tuple[int, int, int, int], dilate: int = 1) -> np.ndarray:
    x0, y0, x1, y1 = rect
    roi = rgb[y0:y1, x0:x1]
    r, g, b = roi[:, :, 0], roi[:, :, 1], roi[:, :, 2]
    m = ((r > 170) & (g > 120) & (b < 100) & (r - g > 35) & (g > b)).astype(np.uint8) * 255
    k = np.ones((dilate * 2 + 1, dilate * 2 + 1), np.uint8)
    m = cv2.dilate(m, k, iterations=1)
    out = np.zeros(rgb.shape[:2], np.uint8)
    out[y0:y1, x0:x1] = m
    return out


def inpaint(rgb: np.ndarray, mask: np.ndarray) -> np.ndarray:
    bgr = rgb_to_cv(rgb)
    out = cv2.inpaint(bgr, mask, 5, cv2.INPAINT_TELEA)
    repaired = cv_to_rgb(out)
    # feather only the outer seam; keep the masked interior fully repaired
    soft = cv2.GaussianBlur(mask, (0, 0), 7).astype(np.float32) / 255.0
    soft = soft[..., None]
    return (rgb.astype(np.float32) * (1 - soft) + repaired.astype(np.float32) * soft).clip(0, 255).astype(np.uint8)


def rect_mask(shape: tuple[int, int], rect: tuple[int, int, int, int]) -> np.ndarray:
    x0, y0, x1, y1 = rect
    m = np.zeros(shape, np.uint8)
    m[y0:y1, x0:x1] = 255
    return m

def texture_fill(rgb: np.ndarray, target: tuple[int, int, int, int], source: tuple[int, int, int, int]) -> np.ndarray:
    """Clone a same-size clean background patch into the target, with soft seam."""
    tx0, ty0, tx1, ty1 = target
    sx0, sy0, sx1, sy1 = source
    if (tx1 - tx0, ty1 - ty0) != (sx1 - sx0, sy1 - sy0):
        raise ValueError("patch sizes differ")
    out = rgb.copy()
    patch = rgb[sy0:sy1, sx0:sx1].copy()
    m = np.full((ty1 - ty0, tx1 - tx0), 255, np.uint8)
    soft = cv2.GaussianBlur(m, (0, 0), 5).astype(np.float32)[..., None] / 255.0
    dst = out[ty0:ty1, tx0:tx1].astype(np.float32)
    out[ty0:ty1, tx0:tx1] = (patch.astype(np.float32) * soft + dst * (1 - soft)).clip(0, 255).astype(np.uint8)
    return out


def draw_glow_text(base: np.ndarray, xy: tuple[int, int], text: str, font: ImageFont.FreeTypeFont) -> np.ndarray:
    img = Image.fromarray(base).convert("RGBA")
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.text(xy, text, font=font, fill=GOLD_LIGHT, stroke_width=1, stroke_fill=GOLD_LIGHT, anchor="mm")
    glow = layer.filter(ImageFilter.GaussianBlur(3.2))
    out = Image.alpha_composite(img, glow)
    out = Image.alpha_composite(out, layer)
    return np.array(out.convert("RGB"))


def fit_font(path: str, text: str, target_w: int, target_h: int) -> ImageFont.FreeTypeFont:
    best = None
    best_d = 1e9
    for size in range(80, 151):
        f = ImageFont.truetype(path, size)
        b = f.getbbox(text)
        w, h = b[2] - b[0], b[3] - b[1]
        d = abs(w - target_w) + abs(h - target_h)
        if d < best_d:
            best_d, best = d, f
    assert best is not None
    return best


def draw_six_lines(base: np.ndarray, yin: bool, line_h: int, gap: int) -> np.ndarray:
    img = Image.fromarray(base).convert("RGBA")
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    width = 80
    total = 6 * line_h + 5 * gap
    top = TITLE_CENTER_Y - total / 2
    for i in range(SIX_LINE_COUNT):
        y = top + i * (line_h + gap)
        if not yin:
            d.rounded_rectangle(
                (TITLE_CENTER_X - width / 2, y, TITLE_CENTER_X + width / 2, y + line_h),
                radius=1.5, fill=GOLD_LIGHT,
            )
        else:
            seg = (width - 14) / 2
            d.rounded_rectangle(
                (TITLE_CENTER_X - width / 2, y, TITLE_CENTER_X - width / 2 + seg, y + line_h),
                radius=1.5, fill=GOLD_LIGHT,
            )
            d.rounded_rectangle(
                (TITLE_CENTER_X + 14 / 2, y, TITLE_CENTER_X + width / 2, y + line_h),
                radius=1.5, fill=GOLD_LIGHT,
            )
    glow = layer.filter(ImageFilter.GaussianBlur(2.2))
    out = Image.alpha_composite(img, glow)
    out = Image.alpha_composite(out, layer)
    return np.array(out.convert("RGB"))


def build_variant(original: np.ndarray, yin: bool, line_h: int, gap: int, draw_kun_char: bool) -> np.ndarray:
    out = texture_fill(original, BAR_RECT, (780, 48, 876, 139))
    if draw_kun_char:
        out = texture_fill(out, LEFT_CHAR_RECT, (760, 40, 876, 151))
    if draw_kun_char:
        font = fit_font(r"C:\Windows\Fonts\STKAITI.TTF", "坤", 84, 76)
        out = draw_glow_text(out, (414, 96), "坤", font)
    out = draw_six_lines(out, yin=yin, line_h=line_h, gap=gap)
    return out


def crop(rgb: np.ndarray) -> Image.Image:
    return Image.fromarray(rgb).crop(CROP)


def add_label(tile: Image.Image, label: str, sub: str = "") -> Image.Image:
    w, h = tile.size
    canvas = Image.new("RGB", (w, h + 34), (11, 11, 15))
    canvas.paste(tile, (0, 34))
    d = ImageDraw.Draw(canvas)
    f = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 16)
    d.text((10, 6), label, font=f, fill=(245, 241, 232))
    if sub:
        f2 = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 12)
        d.text((w - 10, 9), sub, font=f2, fill=(180, 150, 80), anchor="ra")
    return canvas


def main() -> None:
    original = load_rgb(V3)
    qian_compact = build_variant(original, yin=False, line_h=7, gap=5, draw_kun_char=False)
    qian_expanded = build_variant(original, yin=False, line_h=9, gap=6, draw_kun_char=False)
    kun_compact = build_variant(original, yin=True, line_h=7, gap=5, draw_kun_char=True)

    tiles = [
        add_label(crop(original), "V3 original", "3 bars 80x17 / gap 10"),
        add_label(crop(qian_compact), "Qian B3 compact", "6 lines 80x7 / gap 5"),
        add_label(crop(qian_expanded), "Qian B3 expanded", "6 lines 80x9 / gap 6"),
        add_label(crop(kun_compact), "Kun B3 compact", "6 broken lines / 80x7"),
    ]
    tw, th = tiles[0].size
    sheet = Image.new("RGB", (tw * 2 + 12, th * 2 + 12), (11, 11, 15))
    for i, tile in enumerate(tiles):
        sheet.paste(tile, ((i % 2) * (tw + 12), (i // 2) * (th + 12)))
    sheet.save(ROOT / "title_comparison.png")

    crop(original).save(ROOT / "title_original.png")
    crop(qian_compact).save(ROOT / "title_qian_b3_compact.png")
    crop(qian_expanded).save(ROOT / "title_qian_b3_expanded.png")
    crop(kun_compact).save(ROOT / "title_kun_b3_compact.png")

    # analysis / mask debug
    bar_mask = rect_mask(original.shape[:2], BAR_RECT)
    char_mask = rect_mask(original.shape[:2], LEFT_CHAR_RECT)
    Image.fromarray(bar_mask).save(ROOT / "mask_title_bars.png")
    Image.fromarray(char_mask).save(ROOT / "mask_title_left_char.png")
    Image.fromarray(qian_compact).crop(CROP).save(ROOT / "clean_plate_qian_title.png")

    sha = hashlib.sha256(V3.read_bytes()).hexdigest()
    variants = {
        "qian_compact": (qian_compact, BAR_RECT),
        "qian_expanded": (qian_expanded, BAR_RECT),
        "kun_compact": (kun_compact, BAR_RECT, LEFT_CHAR_RECT),
    }
    fixed_check = {}
    for name, item in variants.items():
        out = item[0]
        rects = item[1:]
        changed = (np.abs(original.astype(np.int16) - out.astype(np.int16)).max(axis=2) > 0)
        allowed = np.zeros(original.shape[:2], bool)
        for r in rects:
            x0, y0, x1, y1 = r
            allowed[y0:y1, x0:x1] = True
        outside = changed & ~allowed
        fixed_check[name] = {
            "changed_pixels": int(changed.sum()),
            "changed_outside_content_rects": int(outside.sum()),
            "content_rects": [list(r) for r in rects],
        }

    analysis = {
        "baseline": {
            "path": str(V3),
            "sha256": sha,
            "size": [original.shape[1], original.shape[0]],
        },
        "title_block_crop": list(CROP),
        "title_measurements": {
            "left_char_bbox": [374, 59, 81, 74],
            "title_symbol_bars_bbox": [496, 56, 80, 17],
            "title_symbol_union": [496, 56, 80, 71],
            "bar_gap_px": 10,
            "right_char_bbox": [621, 57, 69, 70],
            "symbol_center": [536, 91.5],
        },
        "proposed_6line_compact": {"width": 80, "line_h": 7, "gap": 5, "total_h": 67},
        "proposed_6line_expanded": {"width": 80, "line_h": 9, "gap": 6, "total_h": 84},
        "mask_pixels": {
            "bars": int((bar_mask > 0).sum()),
            "left_char": int((char_mask > 0).sum()),
        },
        "fixed_region_check": fixed_check,
        "fixed_region_note": "除标题左字/标题三爻/卦名/左右文/底部释文/印章外，V3 像素保持不动；中央八卦盘固定。",
    }
    (ROOT / "analysis.json").write_text(json.dumps(analysis, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(analysis, ensure_ascii=False, indent=2))
    print("wrote", ROOT / "title_comparison.png")


if __name__ == "__main__":
    main()
