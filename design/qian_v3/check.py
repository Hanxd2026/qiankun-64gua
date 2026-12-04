"""Automated structural checks for the V3-derived template and Kun test."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

from PIL import Image

from components.bagua import PLACES, check_bagua
from components.hexagram import TRIGRAMS, check_hexagram, check_trigram
from template_render import load_content, render_svg

ROOT = Path(__file__).resolve().parent
EXPECTED_BASELINE = "f73541364095fab38aebf3495b3401cc783f7da6f6d5e183c8c10d6187732921"
QIAN_ONLY = ("天行健", "君子以自强不息", "云行雨施", "品物流形", "乾为天", "乾卦", "元：亨：利：贞")
LAYERS = (
    "layer-background", "layer-frame", "layer-bagua", "layer-title",
    "layer-side-text", "layer-bottom", "layer-seal", "layer-hexagram", "layer-spec",
)


def fail(msg: str) -> None:
    print("CHECK_FAIL:", msg)
    sys.exit(1)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    result: dict = {"checks": [], "ok": False}
    baseline = ROOT / "baseline" / "乾卦封面_八卦结构程序重绘_v3_乾卦标题修正.png"
    manifest = json.loads((ROOT / "baseline" / "manifest.json").read_text(encoding="utf-8"))
    if not baseline.exists():
        fail("baseline PNG missing")
    actual = sha(baseline).lower()
    if actual != EXPECTED_BASELINE:
        fail(f"baseline hash mismatch: {actual}")
    with Image.open(baseline) as im:
        if im.size != (manifest["width"], manifest["height"]):
            fail(f"baseline dimensions mismatch: {im.size}")
        if im.format != "PNG":
            fail(f"baseline format mismatch: {im.format}")
    if manifest.get("source_status") != "ORIGINAL_SOURCE_NOT_FOUND":
        fail("baseline source status must remain ORIGINAL_SOURCE_NOT_FOUND")
    result["checks"].append({"name": "baseline_sha256_dimensions", "ok": True,
                             "sha256": actual, "size": [manifest["width"], manifest["height"]]})

    bagua_failures = check_bagua()
    if bagua_failures:
        fail("; ".join(bagua_failures))
    if len(PLACES) != 8:
        fail("bagua place count != 8")
    expected_places = [("乾", -90, 0), ("巽", -45, 45), ("坎", 0, 90), ("艮", 45, 135),
                       ("坤", 90, 180), ("震", 135, 225), ("离", 180, 270), ("兑", 225, 315)]
    got_places = [(p.name, p.angle, p.rotation) for p in PLACES]
    if got_places != expected_places:
        fail(f"bagua positions changed: {got_places}")
    result["checks"].append({"name": "bagua_positions_and_trigrams", "ok": True, "places": len(PLACES)})

    qian = load_content(ROOT / "content" / "qian.json")
    kun = load_content(ROOT / "content" / "kun.json")
    if qian["trigram"] != "乾" or qian["lines"] != [1] * 6:
        fail("Qian content/trigram/lines invalid")
    if kun["trigram"] != "坤" or kun["lines"] != [0] * 6:
        fail("Kun content/trigram/lines invalid")
    check_trigram(qian["trigram"], TRIGRAMS["乾"])
    check_trigram(kun["trigram"], TRIGRAMS["坤"])
    check_hexagram(qian["lines"], [1] * 6)
    check_hexagram(kun["lines"], [0] * 6)

    qian_blob = json.dumps(qian, ensure_ascii=False)
    kun_blob = json.dumps(kun, ensure_ascii=False)
    for phrase in QIAN_ONLY:
        if phrase in kun_blob:
            fail(f"Qian-only phrase in Kun: {phrase}")
    if "天行健" not in qian_blob or "乾为天" not in qian_blob:
        fail("Qian content missing expected text")
    result["checks"].append({"name": "content_separation", "ok": True, "qian_only_checked": len(QIAN_ONLY)})

    for name, content in (("qian", qian), ("kun", kun)):
        svg = render_svg(content)
        for layer in LAYERS:
            if f'id="{layer}"' not in svg:
                fail(f"{name}: missing layer {layer}")
        if 'id="layer-bagua"' not in svg:
            fail(f"{name}: bagua layer missing")
        m = re.search(r'<g[^>]*id="hexagram-lines".*?</g>', svg, re.S)
        if not m:
            fail(f"{name}: hexagram lines group missing")
        rects = len(re.findall(r"<rect ", m.group(0)))
        expected_rects = 6 if name == "qian" else 12
        if rects != expected_rects:
            fail(f"{name}: hexagram rects {rects} != {expected_rects}")
        if name == "kun" and rects != 12:
            fail("Kun must have six broken (12 rects) lines")
        title_m = re.search(r'id="layer-title".*?id="layer-side-text"', svg, re.S)
        if not title_m:
            fail(f"{name}: title layer missing")
        title_rects = len(re.findall(r"<rect ", title_m.group(0)))
        expected_title_rects = 3 if name == "qian" else 6
        if title_rects != expected_title_rects:
            fail(f"{name}: title symbol rects {title_rects} != {expected_title_rects}")
        result["checks"].append({"name": f"{name}_svg_layers_and_hexagram", "ok": True,
                                 "hexagram_rects": rects, "title_symbol_rects": title_rects,
                                 "layers": len(LAYERS)})

    for name in ("qian", "kun"):
        png = ROOT / "exports" / f"{name}_1536x1024.png"
        if png.exists():
            with Image.open(png) as im:
                if im.size != (1536, 1024):
                    fail(f"{name} PNG size {im.size}")
                result["checks"].append({"name": f"{name}_png_1536x1024", "ok": True,
                                         "sha256": sha(png), "bytes": png.stat().st_size})

    result["ok"] = True
    out = ROOT / "exports" / "check_result.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print("CHECK PASS")


if __name__ == "__main__":
    main()
