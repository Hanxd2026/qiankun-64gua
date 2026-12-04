"""Title component: gua name + six-line title sign."""
from __future__ import annotations

from html import escape

from config.design_tokens import COLORS, FONTS, SIX_LINE, TITLE
from components.hexagram import render as render_hexagram


def render(content: dict) -> str:
    name = content["name"]
    right = content.get("title_right", "卦")
    lx, ly = TITLE["left_char_center"]
    rx, ry = TITLE["right_char_center"]
    family = FONTS["title"]["family"]
    gold = COLORS["gold"]
    cx, cy = SIX_LINE["center"]
    parts = ['<g id="layer-title" data-fixed="false">']
    parts.append(
        f'<text data-title-char="left" x="{lx}" y="{ly}" fill="{gold}" font-size="{TITLE["font_size"]}" '
        f'font-family="{family}" text-anchor="middle" dominant-baseline="central" font-weight="500">{escape(name)}</text>'
    )
    parts.append(
        f'<text data-title-char="right" x="{rx}" y="{ry}" fill="{gold}" font-size="{TITLE["font_size"]}" '
        f'font-family="{family}" text-anchor="middle" dominant-baseline="central" font-weight="500">{escape(right)}</text>'
    )
    parts.append(render_hexagram(content["lines_bottom_up"], cx, cy, SIX_LINE["width"],
                        SIX_LINE["line_height"], SIX_LINE["gap"], gold,
                        SIX_LINE["yin_gap"], layer_id="title-hexagram"))
    parts.append("</g>")
    return "".join(parts)
