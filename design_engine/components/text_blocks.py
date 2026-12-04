"""Left/right vertical copy and bottom text components."""
from __future__ import annotations

from html import escape

from config.design_tokens import COLORS, FONTS, SIDE_TEXT, BOTTOM_TEXT


def _vertical(lines: list[str], box: tuple[int, int, int, int], size: int, family: str) -> str:
    x0, y0, x1, y1 = box
    cx = (x0 + x1) / 2
    top = y0 + size
    parts = []
    y = top
    for line in lines:
        for ch in line:
            if ch == "\n":
                y += size * 0.6
                continue
            if ch.isspace():
                continue
            parts.append(f'<text x="{cx:.1f}" y="{y:.1f}" fill="{COLORS["moon"]}" font-size="{size}" font-family="{family}" text-anchor="middle">{escape(ch)}</text>')
            y += size + 5
        y += size * 0.4
    return "".join(parts)


def render_side(content: dict) -> str:
    family = FONTS["body"]["family"]
    left = SIDE_TEXT["left"]
    right = SIDE_TEXT["right"]
    return (
        '<g id="layer-side-text" data-fixed="false">'
        + _vertical(content["left_lines"], left["box"], left["line_size"], family)
        + _vertical(content["right_lines"], right["box"], right["line_size"], family)
        + "</g>"
    )


def render_bottom(content: dict) -> str:
    x0, y0, x1, y1 = BOTTOM_TEXT["box"]
    cx = (x0 + x1) / 2
    size = BOTTOM_TEXT["font_size"]
    family = FONTS["body"]["family"]
    parts = ['<g id="layer-bottom" data-fixed="false">']
    for i, line in enumerate(content["bottom_lines"]):
        y = y0 + (i + 1) * (size + BOTTOM_TEXT["line_gap"]) - BOTTOM_TEXT["line_gap"]
        parts.append(
            f'<text x="{cx:.1f}" y="{y:.1f}" fill="{COLORS["moon"]}" font-size="{size}" '
            f'font-family="{family}" text-anchor="middle">{escape(line)}</text>'
        )
    parts.append("</g>")
    return "".join(parts)
