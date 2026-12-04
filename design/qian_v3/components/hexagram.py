"""Programmatic trigram / hexagram renderer for the 64-gua visual template.

All lines are generated as SVG geometry. No image model, no hand-drawn bars.
Line arrays are bottom-up (index 0 = 初爻), matching the project's data standard.
"""

from __future__ import annotations

from html import escape
from typing import Iterable, Mapping

# Bottom-up line values. 1 = yang (solid), 0 = yin (broken).
TRIGRAMS: Mapping[str, tuple[int, int, int]] = {
    "乾": (1, 1, 1),
    "兑": (1, 1, 0),
    "离": (1, 0, 1),
    "震": (1, 0, 0),
    "巽": (0, 1, 1),
    "坎": (0, 1, 0),
    "艮": (0, 0, 1),
    "坤": (0, 0, 0),
}

BAGUA_ORDER = ("乾", "兑", "离", "震", "巽", "坎", "艮", "坤")


def _rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0) -> str:
    return (
        f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" '
        f'rx="{rx:.3f}" fill="{fill}"/>'
    )


def render_lines(
    lines: Iterable[int],
    cx: float,
    cy: float,
    width: float,
    height: float,
    gap: float,
    fill: str,
    rotation: float = 0.0,
    opacity: float = 1.0,
    yin_ratio: float = 0.18,
    layer: str = "",
) -> str:
    """Render a 3-line trigram or 6-line hexagram as SVG rectangles.

    ``lines`` is bottom-up. The topmost line is drawn first (top of the group).
    """
    values = tuple(int(v) for v in lines)
    if len(values) not in (3, 6):
        raise ValueError("only 3 or 6 lines are supported")
    if any(v not in (0, 1) for v in values):
        raise ValueError("line values must be 0/1")

    total_h = len(values) * height + (len(values) - 1) * gap
    parts = [
        f'<g transform="translate({cx:.3f},{cy:.3f}) rotate({rotation:.3f})" '
        f'opacity="{opacity:.3f}"' + (f' id="{escape(layer)}"' if layer else "") + ">"
    ]
    for row, value in enumerate(reversed(values)):
        y = -total_h / 2 + row * (height + gap)
        if value == 1:
            parts.append(_rect(-width / 2, y, width, height, fill, min(height * 0.18, 2.0)))
        else:
            gap_w = width * yin_ratio
            seg = (width - gap_w) / 2
            parts.append(_rect(-width / 2, y, seg, height, fill, min(height * 0.18, 2.0)))
            parts.append(_rect(gap_w / 2, y, seg, height, fill, min(height * 0.18, 2.0)))
    parts.append("</g>")
    return "".join(parts)


def render_trigram(
    name: str,
    cx: float,
    cy: float,
    width: float,
    height: float,
    gap: float,
    fill: str,
    rotation: float = 0.0,
    opacity: float = 1.0,
) -> str:
    if name not in TRIGRAMS:
        raise ValueError(f"unknown trigram: {name}")
    return render_lines(TRIGRAMS[name], cx, cy, width, height, gap, fill, rotation, opacity)


def render_hexagram(
    lines: Iterable[int],
    cx: float,
    cy: float,
    width: float,
    height: float,
    gap: float,
    fill: str,
) -> str:
    return render_lines(lines, cx, cy, width, height, gap, fill, layer="hexagram-lines")


def check_hexagram(lines: Iterable[int], expected: Iterable[int]) -> None:
    values = tuple(int(v) for v in lines)
    if values != tuple(int(v) for v in expected):
        raise AssertionError(f"hexagram mismatch: {values} != {tuple(expected)}")


def check_trigram(name: str, expected: Iterable[int]) -> None:
    if name not in TRIGRAMS:
        raise AssertionError(f"unknown trigram {name}")
    if TRIGRAMS[name] != tuple(int(v) for v in expected):
        raise AssertionError(f"{name} mismatch: {TRIGRAMS[name]} != {tuple(expected)}")
