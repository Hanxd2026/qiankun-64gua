"""Build independent SVG/PNG layers from the frozen engine output.

Read-only with respect to design_engine. This script only extracts/splits
existing assets; it does not redesign or modify the engine.
"""
from __future__ import annotations

import hashlib
import json
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
ENGINE = Path(r"D:\qiankun-64gua\design_engine")
NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
W, H = 1536, 1024


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def svg_root() -> ET.Element:
    return ET.Element(f"{{{NS}}}svg", {"width": str(W), "height": str(H), "viewBox": f"0 0 {W} {H}"})


def write_svg(elem: ET.Element, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(elem).write(path, encoding="utf-8", xml_declaration=True)


def inner_group(svg_path: Path, layer_id: str) -> ET.Element:
    root = ET.parse(svg_path).getroot()
    for child in list(root):
        if child.tag.split("}")[-1] == "g" and child.attrib.get("id") == layer_id:
            return child
    raise KeyError(layer_id)


def split_background() -> list[Path]:
    root = ET.parse(ENGINE / "assets" / "background.svg").getroot()
    defs = next((c for c in list(root) if c.tag.split("}")[-1] == "defs"), None)
    rect = next(c for c in list(root) if c.tag.split("}")[-1] == "rect")
    ellipse = next(c for c in list(root) if c.tag.split("}")[-1] == "ellipse")
    groups = [c for c in list(root) if c.tag.split("}")[-1] == "g"]
    star_g = groups[0]
    mountain_g = groups[1] if len(groups) > 1 else None

    out = []
    full = svg_root()
    if defs is not None: full.append(defs)
    full.append(rect); full.append(ellipse); full.append(star_g)
    if mountain_g is not None: full.append(mountain_g)
    p = ROOT / "layers" / "fixed" / "00_background_full.svg"; write_svg(full, p); out.append(p)

    sky = svg_root()
    if defs is not None: sky.append(defs)
    sky.append(rect); sky.append(ellipse); sky.append(star_g)
    p = ROOT / "layers" / "fixed" / "01_sky_glow_stars.svg"; write_svg(sky, p); out.append(p)

    if mountain_g is not None:
        mtn = svg_root()
        if defs is not None: mtn.append(defs)
        mtn.append(mountain_g)
        p = ROOT / "layers" / "fixed" / "02_mountains.svg"; write_svg(mtn, p); out.append(p)
    return out


def extract_group(src: Path, layer_id: str, dst: Path) -> Path:
    g = inner_group(src, layer_id)
    root = svg_root(); root.append(g); write_svg(root, dst)
    return dst


def render_png(svg_path: Path, png_path: Path) -> None:
    svg = svg_path.read_text(encoding="utf-8")
    html = f"<!doctype html><html><head><meta charset='utf-8'><style>html,body{{margin:0;background:transparent}}</style></head><body>{svg}</body></html>"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        page.set_content(html, wait_until="load")
        page.evaluate("document.fonts.ready")
        page.screenshot(path=str(png_path), omit_background=True)
        browser.close()


def main() -> None:
    (ROOT / "layers" / "fixed").mkdir(parents=True, exist_ok=True)
    (ROOT / "layers" / "png").mkdir(parents=True, exist_ok=True)
    fixed = split_background()
    # clouds = existing ornaments asset (contains cloud line art)
    clouds = svg_root()
    ornaments = ET.parse(ENGINE / "assets" / "ornaments.svg").getroot()
    for child in list(ornaments):
        clouds.append(child)
    p = ROOT / "layers" / "fixed" / "03_clouds_ornaments.svg"; write_svg(clouds, p); fixed.append(p)

    qian_svg = ROOT / "svg" / "qian.svg"
    kun_svg = ROOT / "svg" / "kun.svg"
    p = ROOT / "layers" / "fixed" / "04_frame.svg"
    extract_group(qian_svg, "layer-frame", p); fixed.append(p)
    p = ROOT / "layers" / "fixed" / "05_bagua.svg"
    extract_group(qian_svg, "layer-bagua", p); fixed.append(p)

    variable = []
    for card in ("qian", "kun"):
        src = ROOT / "svg" / f"{card}.svg"
        for layer, name in [("layer-title", "06_title"), ("layer-side-text", "07_side_text"),
                            ("layer-bottom", "08_bottom_text"), ("layer-seal", "09_seal")]:
            p = ROOT / "layers" / card / f"{name}.svg"
            extract_group(src, layer, p); variable.append(p)
        # split title chars vs title hexagram for art work without touching the hexagram
        title_g = inner_group(src, "layer-title")
        chars = svg_root(); hexg = svg_root()
        for child in list(title_g):
            tag = child.tag.split("}")[-1]
            if tag == "text" and "data-title-char" in child.attrib:
                chars.append(child)
            elif tag == "g" and child.attrib.get("id") == "title-hexagram":
                hexg.append(child)
        p = ROOT / "layers" / card / "06a_title_chars.svg"; write_svg(chars, p); variable.append(p)
        p = ROOT / "layers" / card / "06b_title_hexagram.svg"; write_svg(hexg, p); variable.append(p)

    # transparent PNG layers
    pngs = {}
    for p in fixed:
        out = ROOT / "layers" / "png" / f"fixed_{p.stem}.png"
        render_png(p, out); pngs[str(p.relative_to(ROOT))] = str(out.relative_to(ROOT))
    for p in variable:
        out = ROOT / "layers" / "png" / f"{p.parent.name}_{p.stem}.png"
        render_png(p, out); pngs[str(p.relative_to(ROOT))] = str(out.relative_to(ROOT))

    # composite check (Qian): sky + mountains + clouds + frame + bagua + title + side + bottom + seal
    order = [
        "layers/png/fixed_01_sky_glow_stars.png",
        "layers/png/fixed_02_mountains.png",
        "layers/png/fixed_03_clouds_ornaments.png",
        "layers/png/fixed_04_frame.png",
        "layers/png/fixed_05_bagua.png",
        "layers/png/qian_06a_title_chars.png",
        "layers/png/qian_06b_title_hexagram.png",
        "layers/png/qian_07_side_text.png",
        "layers/png/qian_08_bottom_text.png",
        "layers/png/qian_09_seal.png",
    ]
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for rel in order:
        im = Image.open(ROOT / rel).convert("RGBA")
        canvas = Image.alpha_composite(canvas, im)
    canvas.save(ROOT / "layers" / "composite_preview_qian.png")
    original = Image.open(ROOT / "originals" / "qian_original_1536x1024.png").convert("RGB")
    comp = canvas.convert("RGB")
    import numpy as np
    diff = np.abs(np.array(original, dtype=np.int16) - np.array(comp, dtype=np.int16))
    composite = {"mean_abs_diff": float(diff.mean()), "max_diff": int(diff.max()),
                 "pixels_changed": int((diff.max(axis=2) > 2).sum())}

    manifest = {
        "canvas": [W, H],
        "engine_code_commit": "fc161bec878fecc53186e7e82d037632eba536f8",
        "fixed_layers": [{"file": str(p.relative_to(ROOT)), "sha256": sha(p)} for p in fixed],
        "variable_layers": [{"file": str(p.relative_to(ROOT)), "sha256": sha(p)} for p in variable],
        "layer_pngs": pngs,
        "composite_check_qian": composite,
        "transparent_png_note": "layer PNGs rendered with omit_background=True; fixed background layers are opaque by design.",
    }
    (ROOT / "layers_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
