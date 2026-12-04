"""Structural checks for the B3 local title prototype."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
BASELINE = ROOT.parent / "baseline" / "乾卦封面_八卦结构程序重绘_v3_乾卦标题修正.png"
EXPECTED_SHA = "f73541364095fab38aebf3495b3401cc783f7da6f6d5e183c8c10d6187732921"


def fail(msg: str) -> None:
    print("CHECK_FAIL:", msg)
    sys.exit(1)


def main() -> None:
    if not BASELINE.exists():
        fail("baseline missing")
    sha = hashlib.sha256(BASELINE.read_bytes()).hexdigest()
    if sha != EXPECTED_SHA:
        fail("baseline hash mismatch")
    with Image.open(BASELINE) as im:
        if im.size != (1536, 1024):
            fail("baseline size mismatch")
    analysis = json.loads((ROOT / "analysis.json").read_text(encoding="utf-8"))
    if analysis["title_measurements"]["bar_gap_px"] != 10:
        fail("V3 bar gap changed")
    if analysis["proposed_6line_compact"]["total_h"] != 67:
        fail("compact total height changed")
    checks = []
    for name in ("qian_compact", "qian_expanded", "kun_compact"):
        item = analysis["fixed_region_check"][name]
        checks.append({"variant": name, "outside": item["changed_outside_content_rects"],
                       "changed": item["changed_pixels"]})
    for item in checks:
        if item["variant"] in ("qian_compact", "kun_compact") and item["outside"] != 0:
            fail(f"{item['variant']} changed pixels outside content rects: {item['outside']}")
    for name, size in {
        "title_original.png": (480, 130),
        "title_qian_b3_compact.png": (480, 130),
        "title_qian_b3_expanded.png": (480, 130),
        "title_kun_b3_compact.png": (480, 130),
    }.items():
        p = ROOT / name
        if not p.exists():
            fail(f"missing {name}")
        with Image.open(p) as im:
            if im.size != size:
                fail(f"{name} size {im.size} != {size}")
    result = {
        "baseline_sha256": sha,
        "baseline_size": [1536, 1024],
        "six_line_count": 6,
        "v3_bar_geometry": {"width": 80, "height": 17, "gap": 10},
        "variants": checks,
        "comparison_image": "title_comparison.png",
        "ok": True,
    }
    (ROOT / "check_result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print("CHECK PASS")


if __name__ == "__main__":
    main()
