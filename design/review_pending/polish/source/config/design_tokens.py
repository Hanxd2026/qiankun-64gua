"""Fixed design tokens for the 64-gua visual engine.

Status discipline:
- CONFIRMED: measured/approved from V3 or existing project spec.
- B3_PROVISIONAL: approved direction, not final visual acceptance.
- PENDING: not yet measured/approved; renderer may use a fallback, but the
  validator must not report PASS while any PENDING token is used.
- DRAFT_UNVERIFIED: copy/content not yet source-audited.
"""

from __future__ import annotations

from pathlib import Path

CANVAS = {"width": 1536, "height": 1024, "dpi": 144, "format": "PNG"}

COLORS = {
    "ink": "#0B0B0F",
    "gold": "#D4AF37",
    "moon": "#F5F1E8",
    "cinnabar": "#C0392B",
}

LINE_WIDTHS = {"main": 4, "secondary": 2, "dotted": 1}

FONTS = {
    "title": {
        "path": r"C:\Windows\Fonts\STKAITI.TTF",
        "family": "STKaiti",
        "status": "PENDING_APPROVAL",
    },
    "body": {
        "path": r"C:\Windows\Fonts\STSONG.TTF",
        "family": "STSong",
        "status": "PENDING_APPROVAL",
    },
    "label": {
        "path": r"C:\Windows\Fonts\msyh.ttc",
        "family": "Microsoft YaHei",
        "status": "CONFIRMED_UI_ONLY",
    },
}

TITLE = {
    "left_char_center": (414, 96),
    "right_char_center": (655, 92),
    "symbol_center": (536, 91.5),
    "font_size": 148,
    "font_status": "PENDING",
    "letter_spacing": 0,
    "bbox_measured": {"left": [374, 59, 81, 74], "right": [621, 57, 69, 70]},
}

SIX_LINE = {
    "width": 80,
    "line_height": 7,
    "gap": 5,
    "total_height": 67,
    "yin_gap": 14,
    "center": (536, 91.5),
    "status": "B3_PROVISIONAL",
}

SIDE_TEXT = {
    "left": {"box": (132, 350, 240, 755), "line_size": 32, "line_gap": 0, "status": "PENDING_MEASUREMENT"},
    "right": {"box": (884, 350, 992, 755), "line_size": 32, "line_gap": 0, "status": "PENDING_MEASUREMENT"},
}

BOTTOM_TEXT = {
    "box": (340, 845, 800, 950),
    "font_size": 30,
    "line_gap": 8,
    "status": "PENDING_MEASUREMENT",
}

SEAL = {
    "box": (930, 805, 1002, 877),
    "text_size": 28,
    "rule_id": "SEAL-PENDING",
    "status": "PENDING_RULE",
}

BAGUA = {
    "center": (560, 535),
    "outer_radius": 268,
    "symbol_radius": 172,
    "label_radius": 232,
    "places": [
        {"name": "乾", "angle": -90, "rotation": 0},
        {"name": "巽", "angle": -45, "rotation": 45},
        {"name": "坎", "angle": 0, "rotation": 90},
        {"name": "艮", "angle": 45, "rotation": 135},
        {"name": "坤", "angle": 90, "rotation": 180},
        {"name": "震", "angle": 135, "rotation": 225},
        {"name": "离", "angle": 180, "rotation": 270},
        {"name": "兑", "angle": 225, "rotation": 315},
    ],
    "status": "CONFIRMED_V3_LAYOUT",
}

SPEC_PANEL = {
    "box": (1125, 22, 1514, 1002),
    "status": "PENDING_MEASUREMENT",
}

V3_REFERENCE = {
    "path": Path(__file__).resolve().parents[1] / "qian_v3" / "baseline" / "乾卦封面_八卦结构程序重绘_v3_乾卦标题修正.png",
    "sha256": "f73541364095fab38aebf3495b3401cc783f7da6f6d5e183c8c10d6187732921",
    "status": "REFERENCE_ONLY",
}

# Parameters that are NOT approved and therefore must not be called final.
PENDING = [
    "FONTS.title",
    "FONTS.body",
    "TITLE.font_size",
    "SIDE_TEXT boxes/font sizes",
    "BOTTOM_TEXT box/font size",
    "SEAL rule/text size",
    "SPEC_PANEL box",
    "background/frame/ornament asset fidelity",
    "64-gua content/classic sources",
]
