"""Render template SVG to 1536x1024 PNG with a local headless Chromium."""
from __future__ import annotations

from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent


def render(name: str) -> Path:
    svg = (ROOT / "exports" / f"{name}.svg").read_text(encoding="utf-8")
    html = f"<!doctype html><html><head><meta charset='utf-8'><style>html,body{{margin:0;background:#0B0B0F}}</style></head><body>{svg}</body></html>"
    out = ROOT / "exports" / f"{name}_1536x1024.png"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1536, "height": 1024}, device_scale_factor=1)
        page.set_content(html, wait_until="load")
        page.evaluate("document.fonts.ready")
        page.screenshot(path=str(out), full_page=False)
        browser.close()
    return out


if __name__ == "__main__":
    for name in ("qian", "kun"):
        print(render(name))
