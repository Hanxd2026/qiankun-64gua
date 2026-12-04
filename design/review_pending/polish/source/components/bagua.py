"""Fixed 先天八卦方位盘 component."""
from __future__ import annotations

import math

from config.design_tokens import BAGUA, COLORS
from components.hexagram import render_trigram


def _xy(angle: float, radius: float) -> tuple[float, float]:
    rad = math.radians(angle)
    return BAGUA["center"][0] + radius * math.cos(rad), BAGUA["center"][1] + radius * math.sin(rad)


def _octagon(radius: float) -> str:
    pts = []
    for i in range(8):
        x, y = _xy(-90 + i * 45, radius)
        pts.append(f"{x:.2f},{y:.2f}")
    return " ".join(pts)


def render() -> str:
    gold = COLORS["gold"]
    center = BAGUA["center"]
    r = BAGUA["outer_radius"]
    parts = ['<g id="layer-bagua" data-fixed="true">']
    parts.append(f'<polygon points="{_octagon(r)}" fill="{COLORS["ink"]}" stroke="{gold}" stroke-width="4"/>')
    parts.append(f'<polygon points="{_octagon(r-20)}" fill="none" stroke="{gold}" stroke-width="2" opacity="0.78"/>')
    parts.append(f'<circle cx="{center[0]}" cy="{center[1]}" r="{r+30:.2f}" fill="none" stroke="{gold}" stroke-width="1" stroke-dasharray="2 7" opacity="0.55"/>')
    for ratio, dash in ((0.92, "1 7"), (0.78, "1 9")):
        parts.append(f'<circle cx="{center[0]}" cy="{center[1]}" r="{r*ratio:.2f}" fill="none" stroke="{gold}" stroke-width="1" stroke-dasharray="{dash}" opacity="0.45"/>')
    for place in BAGUA["places"]:
        sx, sy = _xy(place["angle"], BAGUA["symbol_radius"])
        parts.append(render_trigram(place["name"], sx, sy, 72, 10, 10, gold, place["rotation"]))
        lx, ly = _xy(place["angle"], BAGUA["label_radius"])
        parts.append(
            f'<text x="{lx:.2f}" y="{ly:.2f}" fill="{gold}" font-size="22" '
            f'font-family="STSong, SimSun, serif" text-anchor="middle">{place["name"]}</text>'
        )
    # taiji
    parts.append(f'<g transform="translate({center[0]},{center[1]})">')
    parts.append(f'<circle r="58" fill="{COLORS["moon"]}"/>')
    parts.append(f'<path d="M0,-58 A58,58 0 0 0 0,58 A29,29 0 0 1 0,0 A29,29 0 0 0 0,-58 Z" fill="{COLORS["ink"]}"/>')
    parts.append(f'<circle cx="0" cy="-29" r="8" fill="{COLORS["moon"]}"/>')
    parts.append(f'<circle cx="0" cy="29" r="8" fill="{COLORS["ink"]}"/>')
    parts.append(f'<circle r="58" fill="none" stroke="{gold}" stroke-width="3"/>')
    parts.append("</g></g>")
    return "".join(parts)
