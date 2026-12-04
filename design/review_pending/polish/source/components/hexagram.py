"""Six-line hexagram component. SVG geometry only; no image model."""
from __future__ import annotations

from html import escape
from typing import Iterable

TRIGRAMS = {
    "乾": (1, 1, 1), "兑": (1, 1, 0), "离": (1, 0, 1), "震": (1, 0, 0),
    "巽": (0, 1, 1), "坎": (0, 1, 0), "艮": (0, 0, 1), "坤": (0, 0, 0),
}


def normalize(lines: Iterable[int]) -> tuple[int, ...]:
    values = tuple(int(v) for v in lines)
    if len(values) != 6:
        raise ValueError(f"expected 6 lines, got {len(values)}")
    if any(v not in (0, 1) for v in values):
        raise ValueError("line values must be 0/1")
    return values


def from_trigrams(lower: str, upper: str) -> tuple[int, ...]:
    if lower not in TRIGRAMS or upper not in TRIGRAMS:
        raise ValueError("unknown trigram")
    return TRIGRAMS[lower] + TRIGRAMS[upper]


def expected_rect_count(lines: Iterable[int]) -> int:
    return sum(1 if v == 1 else 2 for v in normalize(lines))


def geometry(lines: Iterable[int], cx: float, cy: float, width: float,
             line_h: float, gap: float, yin_gap: float = 14) -> list[dict]:
    values = normalize(lines)
    total = 6 * line_h + 5 * gap
    out: list[dict] = []
    for visual_row, value in enumerate(reversed(values)):
        y = cy - total / 2 + visual_row * (line_h + gap)
        if value == 1:
            out.append({"value": 1, "x": cx - width / 2, "y": y, "w": width, "h": line_h})
        else:
            seg = (width - yin_gap) / 2
            out.append({"value": 0, "x": cx - width / 2, "y": y, "w": seg, "h": line_h})
            out.append({"value": 0, "x": cx + yin_gap / 2, "y": y, "w": seg, "h": line_h})
    return out


def render(lines: Iterable[int], cx: float, cy: float, width: float,
           line_h: float, gap: float, fill: str, yin_gap: float = 14,
           layer_id: str = "hexagram") -> str:
    values = normalize(lines)
    code = "".join(str(v) for v in values)
    parts = [f'<g id="{escape(layer_id)}" data-hex-code="{code}" data-lines-bottom-up="{code}">']
    for r in geometry(values, cx, cy, width, line_h, gap, yin_gap):
        parts.append(
            f'<rect data-hex-line="1" data-value="{r["value"]}" x="{r["x"]:.2f}" y="{r["y"]:.2f}" '
            f'width="{r["w"]:.2f}" height="{r["h"]:.2f}" rx="1.5" fill="{fill}"/>'
        )
    parts.append("</g>")
    return "".join(parts)


def render_trigram(name: str, cx: float, cy: float, width: float,
                   line_h: float, gap: float, fill: str,
                   rotation: float = 0, layer_id: str | None = None) -> str:
    if name not in TRIGRAMS:
        raise ValueError(f"unknown trigram: {name}")
    values = TRIGRAMS[name]
    total = 3 * line_h + 2 * gap
    props = f' transform="translate({cx:.2f},{cy:.2f}) rotate({rotation:.2f})"'
    if layer_id:
        props += f' id="{escape(layer_id)}"'
    parts = [f'<g{props} data-trigram="{escape(name)}">']
    for row, value in enumerate(reversed(values)):
        y = -total / 2 + row * (line_h + gap)
        if value == 1:
            parts.append(f'<rect x="{-width/2:.2f}" y="{y:.2f}" width="{width:.2f}" height="{line_h:.2f}" rx="1.5" fill="{fill}"/>')
        else:
            seg = (width - 12) / 2
            parts.append(f'<rect x="{-width/2:.2f}" y="{y:.2f}" width="{seg:.2f}" height="{line_h:.2f}" rx="1.5" fill="{fill}"/>')
            parts.append(f'<rect x="{6:.2f}" y="{y:.2f}" width="{seg:.2f}" height="{line_h:.2f}" rx="1.5" fill="{fill}"/>')
    parts.append("</g>")
    return "".join(parts)
