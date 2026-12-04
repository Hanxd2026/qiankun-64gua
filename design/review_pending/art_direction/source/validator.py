"""Validator for the fixed visual engine.

Any hard failure => FAIL. PENDING approved params => PENDING (never PASS).
"""
from __future__ import annotations

import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image, ImageFont

from components.hexagram import expected_rect_count, from_trigrams, normalize
from config.design_tokens import (
    BAGUA, CANVAS, COLORS, FONTS, LINE_WIDTHS, PENDING, SIX_LINE, TITLE,
)
from layout.layout import validate_layout
from renderer import ROOT, compose, run

REQUIRED_LAYERS = {
    "layer-background": True,
    "layer-frame": True,
    "layer-ornaments": True,
    "layer-bagua": True,
    "layer-title": False,
    "layer-side-text": False,
    "layer-bottom": False,
    "layer-seal": False,
}
FIXED = ("layer-background", "layer-frame", "layer-ornaments", "layer-bagua")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def layer_elements(svg_text: str) -> dict[str, ET.Element]:
    root = ET.fromstring(svg_text)
    out = {}
    for child in list(root):
        tag = child.tag.split("}")[-1]
        if tag == "g" and "id" in child.attrib:
            out[child.attrib["id"]] = child
    return out


def digest(el: ET.Element) -> str:
    return hashlib.sha256(ET.tostring(el, encoding="utf-8")).hexdigest()


def text_overflow(content: dict) -> list[str]:
    issues = []
    title_font = ImageFont.truetype(FONTS["title"]["path"], TITLE["font_size"])
    b = title_font.getbbox(content["name"])
    if b[2] - b[0] > 260:
        issues.append("title glyph too wide")
    body = ImageFont.truetype(FONTS["body"]["path"], 30)
    for line in content["bottom_lines"]:
        if body.getlength(line) > 440:
            issues.append(f"bottom line overflows: {line}")
    # side column: chars * line step must fit the box
    for key in ("left_lines", "right_lines"):
        count = sum(len(line) for line in content[key])
        if count * (30 + 5) > 380:
            issues.append(f"{key} too many chars for vertical box")
    return issues


def main() -> None:
    errors: list[str] = []
    warnings: list[str] = []
    checks: list[dict] = []

    if CANVAS["width"] != 1536 or CANVAS["height"] != 1024:
        errors.append("canvas must be 1536x1024")
    if COLORS != {"ink": "#0B0B0F", "gold": "#D4AF37", "moon": "#F5F1E8", "cinnabar": "#C0392B"}:
        errors.append("fixed colors changed")
    if LINE_WIDTHS != {"main": 4, "secondary": 2, "dotted": 1}:
        errors.append("fixed line widths changed")
    checks.append({"name": "canvas_colors_line_widths", "ok": not errors})

    for name, font in FONTS.items():
        if not Path(font["path"]).exists():
            errors.append(f"font missing: {name} {font['path']}")
    checks.append({"name": "font_files", "ok": not any("font missing" in e for e in errors)})

    layout_issues = validate_layout()
    errors.extend(layout_issues)
    checks.append({"name": "layout_bounds", "ok": not layout_issues})

    contents = {}
    for name in ("qian", "kun"):
        content = json.loads((ROOT / "content" / f"{name}.json").read_text(encoding="utf-8"))
        contents[name] = content
        lines = normalize(content["lines_bottom_up"])
        expected = from_trigrams(content["lower"], content["upper"])
        if lines != expected:
            errors.append(f"{name}: lines do not match trigrams")
        if content["name"] not in ("乾", "坤"):
            warnings.append(f"{name}: only Qian/Kun prototype data")
        errors.extend(text_overflow(content))
        checks.append({"name": f"content_{name}", "ok": lines == expected})

    rendered = run(["qian", "kun"], png=True)
    layer_maps = {}
    for name, paths in rendered.items():
        svg = Path(paths["svg"]).read_text(encoding="utf-8")
        png = Path(paths["png"])
        if not png.exists() or png.stat().st_size == 0:
            errors.append(f"{name}: PNG missing/empty")
        else:
            with Image.open(png) as im:
                if im.size != (1536, 1024):
                    errors.append(f"{name}: PNG size {im.size}")
        layers = layer_elements(svg)
        layer_maps[name] = layers
        for layer, fixed in REQUIRED_LAYERS.items():
            if layer not in layers:
                errors.append(f"{name}: missing layer {layer}")
            elif fixed and layers[layer].attrib.get("data-fixed") != "true":
                errors.append(f"{name}: fixed layer {layer} not marked fixed")
        title_el = layers.get("layer-title")
        if title_el is not None:
            hexes = title_el.findall(".//*[@data-hex-code]")
            if not hexes:
                errors.append(f"{name}: title hexagram missing")
            else:
                code = hexes[0].attrib.get("data-hex-code")
                if code != "".join(str(v) for v in normalize(contents[name]["lines_bottom_up"])):
                    errors.append(f"{name}: title hex code mismatch")
                rects = hexes[0].findall(".//*[@data-hex-line]")
                if len(rects) != expected_rect_count(contents[name]["lines_bottom_up"]):
                    errors.append(f"{name}: title hex rect count mismatch")
        checks.append({"name": f"render_{name}", "ok": not any(name in e for e in errors)})

    fixed_digests = {}
    for name, layers in layer_maps.items():
        fixed_digests[name] = {k: digest(layers[k]) for k in FIXED if k in layers}
    if fixed_digests.get("qian") != fixed_digests.get("kun"):
        errors.append("fixed layers differ between Qian and Kun")
    checks.append({"name": "fixed_layers_identical", "ok": fixed_digests.get("qian") == fixed_digests.get("kun")})

    status = "FAIL" if errors else ("PENDING" if PENDING else "PASS")
    result = {
        "status": status,
        "errors": errors,
        "warnings": warnings,
        "checks": checks,
        "pending": PENDING,
        "fixed_layer_digests": fixed_digests,
        "outputs": {name: {"svg_sha256": sha(Path(p["svg"])),
                            "png_sha256": sha(Path(p["png"])) if "png" in p else None}
                    for name, p in rendered.items()},
    }
    (ROOT / "validation_result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
