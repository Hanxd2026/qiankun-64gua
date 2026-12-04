"""Programmatic six-line hexagram geometry.

Convention: lines are bottom-up, index 0 = 初爻 (bottom). 1 = yang, 0 = yin.
"""
from __future__ import annotations

from typing import Iterable

TRIGRAMS = {
    "乾": (1, 1, 1),
    "兑": (1, 1, 0),
    "离": (1, 0, 1),
    "震": (1, 0, 0),
    "巽": (0, 1, 1),
    "坎": (0, 1, 0),
    "艮": (0, 0, 1),
    "坤": (0, 0, 0),
}


def normalize(lines: Iterable[int]) -> tuple[int, ...]:
    values = tuple(int(v) for v in lines)
    if len(values) != 6:
        raise ValueError(f"hexagram must have 6 lines, got {len(values)}")
    if any(v not in (0, 1) for v in values):
        raise ValueError("line values must be 0/1")
    return values


def from_trigrams(lower: str, upper: str) -> tuple[int, ...]:
    if lower not in TRIGRAMS or upper not in TRIGRAMS:
        raise ValueError("unknown trigram")
    return TRIGRAMS[lower] + TRIGRAMS[upper]


def geometry(lines: Iterable[int], cx: float, cy: float, width: float,
             line_h: float, gap: float) -> list[dict]:
    """Return drawable rects, in top-to-bottom visual order."""
    values = normalize(lines)
    total = 6 * line_h + 5 * gap
    rects: list[dict] = []
    for visual_row, value in enumerate(reversed(values)):
        y = cy - total / 2 + visual_row * (line_h + gap)
        if value == 1:
            rects.append({"value": 1, "x": cx - width / 2, "y": y, "w": width, "h": line_h})
        else:
            seg = (width - 14) / 2
            rects.append({"value": 0, "x": cx - width / 2, "y": y, "w": seg, "h": line_h})
            rects.append({"value": 0, "x": cx + 7, "y": y, "w": seg, "h": line_h})
    return rects


def expected_rect_count(lines: Iterable[int]) -> int:
    return sum(1 if v == 1 else 2 for v in normalize(lines))


def assert_structure(lines: Iterable[int], *, upper: str | None = None,
                     lower: str | None = None) -> None:
    values = normalize(lines)
    if upper is not None and lower is not None:
        expected = from_trigrams(lower, upper)
        if values != expected:
            raise AssertionError(f"lines {values} != upper/lower {expected}")
    if len(geometry(values, 536, 91.5, 80, 7, 5)) != expected_rect_count(values):
        raise AssertionError("geometry rect count mismatch")
