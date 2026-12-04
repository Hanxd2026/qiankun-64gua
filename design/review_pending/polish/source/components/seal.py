"""Seal component. Rule is PENDING; text is data-driven."""
from __future__ import annotations

from html import escape

from config.design_tokens import COLORS, SEAL


def render(content: dict) -> str:
    x0, y0, x1, y1 = SEAL["box"]
    text = content.get("seal", "")
    size = SEAL["text_size"]
    parts = ['<g id="layer-seal" data-fixed="false" data-seal-rule="SEAL-PENDING">']
    parts.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{COLORS["cinnabar"]}" stroke="#E07A62" stroke-width="1"/>')
    cx = (x0 + x1) / 2
    for i, ch in enumerate(text):
        y = y0 + 22 + i * (size + 2)
        parts.append(f'<text x="{cx}" y="{y}" fill="{COLORS["moon"]}" font-size="{size}" font-family="STSong, SimSun, serif" text-anchor="middle">{escape(ch)}</text>')
    parts.append("</g>")
    return "".join(parts)
