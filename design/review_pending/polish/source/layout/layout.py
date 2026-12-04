"""Fixed layout slots (all content slots must stay inside canvas)."""
from __future__ import annotations

from config.design_tokens import (
    BAGUA, BOTTOM_TEXT, CANVAS, SEAL, SIDE_TEXT, SPEC_PANEL, TITLE, SIX_LINE,
)

SLOTS = {
    "title": (300, 20, 780, 250),
    "side_left": SIDE_TEXT["left"]["box"],
    "side_right": SIDE_TEXT["right"]["box"],
    "bottom": BOTTOM_TEXT["box"],
    "seal": SEAL["box"],
    "spec_panel": SPEC_PANEL["box"],
    "bagua": (BAGUA["center"][0] - BAGUA["outer_radius"], BAGUA["center"][1] - BAGUA["outer_radius"],
              BAGUA["center"][0] + BAGUA["outer_radius"], BAGUA["center"][1] + BAGUA["outer_radius"]),
    "title_hexagram": (SIX_LINE["center"][0] - SIX_LINE["width"] / 2,
                       SIX_LINE["center"][1] - SIX_LINE["total_height"] / 2,
                       SIX_LINE["center"][0] + SIX_LINE["width"] / 2,
                       SIX_LINE["center"][1] + SIX_LINE["total_height"] / 2),
}


def inside_canvas(rect) -> bool:
    x0, y0, x1, y1 = rect
    return 0 <= x0 < x1 <= CANVAS["width"] and 0 <= y0 < y1 <= CANVAS["height"]


def validate_layout() -> list[str]:
    issues = []
    for name, rect in SLOTS.items():
        if not inside_canvas(rect):
            issues.append(f"{name} outside canvas: {rect}")
    if not (SLOTS["side_left"][2] < SLOTS["bagua"][0]):
        issues.append("left copy overlaps bagua")
    if not (SLOTS["bagua"][2] < SLOTS["side_right"][0]):
        issues.append("right copy overlaps bagua")
    if not (SLOTS["bottom"][1] > SLOTS["bagua"][3]):
        issues.append("bottom copy overlaps bagua")
    if not (SLOTS["title"][3] < SLOTS["bagua"][1]):
        issues.append("title overlaps bagua")
    return issues


def assert_layout() -> None:
    issues = validate_layout()
    if issues:
        raise AssertionError("; ".join(issues))
