"""Compose the fixed visual engine SVG and render PNG with headless Chromium."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from components import bagua, seal, text_blocks, title
from config.design_tokens import CANVAS, COLORS, FONTS, PENDING
from layout.layout import SLOTS, assert_layout

ROOT = Path(__file__).resolve().parent
RENDERS = ROOT / "renders"


def asset_inner(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    start = text.find(">", text.find("<svg")) + 1
    end = text.rfind("</svg>")
    if start <= 0 or end < 0:
        raise ValueError(f"invalid SVG asset: {path}")
    return text[start:end]


def compose(content: dict) -> str:
    assert_layout()
    body = []
    body.append(f'<g id="layer-background" data-fixed="true">{asset_inner(ROOT / "assets" / "background.svg")}</g>')
    body.append(f'<g id="layer-frame" data-fixed="true">{asset_inner(ROOT / "assets" / "frame.svg")}</g>')
    body.append(f'<g id="layer-ornaments" data-fixed="true">{asset_inner(ROOT / "assets" / "ornaments.svg")}</g>')
    body.append(bagua.render())
    body.append(title.render(content))
    body.append(text_blocks.render_side(content))
    body.append(text_blocks.render_bottom(content))
    body.append(seal.render(content))
    meta = {
        "status": "PENDING",
        "pending": PENDING,
        "canvas": CANVAS,
        "font_status": {k: v["status"] for k, v in FONTS.items()},
    }
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{CANVAS["width"]}" height="{CANVAS["height"]}" '
        f'viewBox="0 0 {CANVAS["width"]} {CANVAS["height"]}">'
        f'<metadata id="engine-metadata">{json.dumps(meta, ensure_ascii=False)}</metadata>'
        + "".join(body) + "</svg>"
    )


def render_png(svg_text: str, out: Path) -> None:
    from playwright.sync_api import sync_playwright

    out.parent.mkdir(parents=True, exist_ok=True)
    html = f"<!doctype html><html><head><meta charset='utf-8'><style>html,body{{margin:0;background:{COLORS['ink']}}}</style></head><body>{svg_text}</body></html>"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": CANVAS["width"], "height": CANVAS["height"]}, device_scale_factor=1)
        page.set_content(html, wait_until="load")
        page.evaluate("document.fonts.ready")
        page.screenshot(path=str(out), full_page=False)
        browser.close()


def run(names: list[str] | None = None, png: bool = True) -> dict:
    RENDERS.mkdir(exist_ok=True)
    names = names or ["qian", "kun"]
    out = {}
    for name in names:
        content = json.loads((ROOT / "content" / f"{name}.json").read_text(encoding="utf-8"))
        svg = compose(content)
        svg_path = RENDERS / f"{name}.svg"
        svg_path.write_text(svg, encoding="utf-8")
        out[name] = {"svg": str(svg_path)}
        if png:
            png_path = RENDERS / f"{name}.png"
            render_png(svg, png_path)
            out[name]["png"] = str(png_path)
    return out


if __name__ == "__main__":
    names = [a for a in sys.argv[1:] if not a.startswith("-")]
    result = run(names or ["qian", "kun"], png="--no-png" not in sys.argv)
    print(json.dumps(result, ensure_ascii=False, indent=2))
