"""Run the B3 title prototype and all checks.

Usage:
    cd design/review_pending/b3
    python -m pip install -r requirements.txt
    python run.py
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from b3.hexagram import assert_structure, expected_rect_count, geometry, normalize
from b3.title_render import (
    CENTER, LINE_GAP, LINE_H, LINE_WIDTH, TITLE_CROP, load_v3, render, sha_array,
)

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"
CONTENT = ROOT / "b3" / "content"


def seam_metrics(img: np.ndarray, rect: tuple[int, int, int, int]) -> dict:
    x0, y0, x1, y1 = rect
    inside = img[y0 + 4:y1 - 4, x0 + 4:x1 - 4].astype(np.float32)
    ring = np.concatenate([
        img[max(0, y0 - 8):y0, x0:x1].reshape(-1, 3),
        img[y1:y1 + 8, x0:x1].reshape(-1, 3),
        img[y0:y1, max(0, x0 - 8):x0].reshape(-1, 3),
        img[y0:y1, x1:x1 + 8].reshape(-1, 3),
    ]).astype(np.float32)
    delta = np.abs(inside.mean(axis=(0, 1)) - ring.mean(axis=0)).mean()
    # mean absolute gradient across the four seams
    gx = np.abs(np.diff(img[y0:y1, x0 - 1:x0 + 1].astype(np.int16), axis=1)).mean()
    gy = np.abs(np.diff(img[y0 - 1:y0 + 1, x0:x1].astype(np.int16), axis=0)).mean()
    return {"mean_color_delta": round(float(delta), 2),
            "seam_gradient_x": round(float(gx), 2),
            "seam_gradient_y": round(float(gy), 2)}


def add_label(tile: Image.Image, label: str) -> Image.Image:
    w, h = tile.size
    canvas = Image.new("RGB", (w, h + 34), (11, 11, 15))
    canvas.paste(tile, (0, 34))
    d = ImageDraw.Draw(canvas)
    f = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 18)
    d.text((10, 7), label, font=f, fill=(245, 241, 232))
    return canvas


def diff_image(a: np.ndarray, b: np.ndarray) -> Image.Image:
    d = np.abs(a.astype(np.int16) - b.astype(np.int16)).max(axis=2).astype(np.uint8)
    heat = np.zeros((*d.shape, 3), np.uint8)
    heat[..., 0] = np.clip(d * 4, 0, 255)
    heat[..., 1] = np.clip(d * 2, 0, 255)
    return Image.fromarray(heat)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    qian = json.loads((CONTENT / "qian.json").read_text(encoding="utf-8"))
    kun = json.loads((CONTENT / "kun.json").read_text(encoding="utf-8"))
    original = load_v3()

    results = {}
    for content in (qian, kun):
        full, meta, clean = render(content)
        name = content["name"]
        Image.fromarray(full).save(OUT / f"{'qian' if name == '乾' else 'kun'}_b3_fullcard_titleonly.png")
        Image.fromarray(full).crop(TITLE_CROP).save(OUT / f"{'qian' if name == '乾' else 'kun'}_b3_title.png")
        tile = Image.fromarray(full).crop(TITLE_CROP)
        tile.resize((tile.width * 2, tile.height * 2), Image.LANCZOS).save(
            OUT / f"{'qian' if name == '乾' else 'kun'}_b3_title_zoom_2x.png")
        diff_image(original, full).crop(TITLE_CROP).save(OUT / f"{'qian' if name == '乾' else 'kun'}_title_diff.png")
        meta["seam_clean_plate"] = {
            "bars": seam_metrics(clean, (480, 40, 592, 150)),
            "char": seam_metrics(clean, (354, 34, 482, 158)) if name == "坤" else None,
        }
        results[name] = meta

    # 2x2 comparison: original / Qian / Kun / empty legend
    tiles = [
        add_label(Image.fromarray(original).crop(TITLE_CROP).resize((960, 260), Image.LANCZOS), "V3 original · 3 bars"),
        add_label(Image.open(OUT / "qian_b3_title_zoom_2x.png").convert("RGB"), "Qian B3 · 6 yang · 80x7 gap5"),
        add_label(Image.open(OUT / "kun_b3_title_zoom_2x.png").convert("RGB"), "Kun B3 · 6 yin · 80x7 gap5"),
        add_label(Image.new("RGB", (960, 260), (11, 11, 15)), "Fixed: central bagua / landscape / frame untouched"),
    ]
    tw, th = tiles[0].size
    sheet = Image.new("RGB", (tw * 2 + 12, th * 2 + 12), (11, 11, 15))
    for i, tile in enumerate(tiles):
        sheet.paste(tile, ((i % 2) * (tw + 12), (i // 2) * (th + 12)))
    sheet.save(OUT / "qian_kun_b3_title_comparison.png")

    # structure tests: Qian, Kun + four mixed trigram combinations
    cases = json.loads((CONTENT / "structure_cases.json").read_text(encoding="utf-8"))
    structure = []
    for case in cases:
        lines = normalize(case["lines_bottom_up"])
        assert_structure(lines, upper=case["upper"], lower=case["lower"])
        rects = geometry(lines, *CENTER, LINE_WIDTH, LINE_H, LINE_GAP)
        structure.append({
            "name": case["name"], "upper": case["upper"], "lower": case["lower"],
            "lines_bottom_up": list(lines), "rects": len(rects),
            "expected_rects": expected_rect_count(lines),
        })

    bagua_ok = all(v["central_bagua_sha_original"] == v["central_bagua_sha_output"] for v in results.values())
    fixed_ok = all(v["changed_outside_title_rects"] == 0 for v in results.values())
    result = {
        "status": "PASS" if (bagua_ok and fixed_ok and len(structure) == 6) else "FAIL",
        "baseline_sha256": __import__("hashlib").sha256(
            (ROOT.parents[1] / "qian_v3" / "baseline" / "乾卦封面_八卦结构程序重绘_v3_乾卦标题修正.png").read_bytes()
        ).hexdigest(),
        "title_geometry": {"center": list(CENTER), "width": LINE_WIDTH, "line_h": LINE_H, "gap": LINE_GAP},
        "variants": results,
        "structure_tests": structure,
        "central_bagua_unchanged": bagua_ok,
        "fixed_region_unchanged": fixed_ok,
    }
    (OUT / "check_result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if result["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
