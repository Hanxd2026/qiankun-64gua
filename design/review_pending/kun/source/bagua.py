"""Fixed 先天八卦方位盘 for the V3 visual template.

The positions and rotations are data, not content: replacing a gua's title/text
must never change this layer. All trigrams are drawn by components.hexagram.
"""

from __future__ import annotations

import math
from typing import NamedTuple

from components.hexagram import TRIGRAMS, render_trigram

GOLD = "#D4AF37"
MOON = "#F5F1E8"
INK = "#0B0B0F"

CENTER = (560.0, 535.0)
OUTER_R = 268.0
SYMBOL_R = 172.0
LABEL_R = 232.0


class BaguaPlace(NamedTuple):
    name: str
    angle: float  # degrees; 0 = right, -90 = top
    rotation: float  # trigram rotation; radial orientation
    label_dx: float
    label_dy: float


# Exact V3 order: 乾 top, 兑 upper-left, 巽 upper-right, 离 left,
# 坎 right, 震 lower-left, 艮 lower-right, 坤 bottom.
PLACES = (
    BaguaPlace("乾", -90.0, 0.0, 0.0, -18.0),
    BaguaPlace("巽", -45.0, 45.0, 10.0, -6.0),
    BaguaPlace("坎", 0.0, 90.0, 18.0, 6.0),
    BaguaPlace("艮", 45.0, 135.0, 8.0, 16.0),
    BaguaPlace("坤", 90.0, 180.0, 0.0, 22.0),
    BaguaPlace("震", 135.0, 225.0, -10.0, 16.0),
    BaguaPlace("离", 180.0, 270.0, -20.0, 6.0),
    BaguaPlace("兑", 225.0, 315.0, -10.0, -6.0),
)


def _xy(angle_deg: float, radius: float) -> tuple[float, float]:
    rad = math.radians(angle_deg)
    return CENTER[0] + radius * math.cos(rad), CENTER[1] + radius * math.sin(rad)


def _octagon(radius: float) -> str:
    points = []
    for i in range(8):
        angle = -90 + i * 45
        x, y = _xy(angle, radius)
        points.append(f"{x:.2f},{y:.2f}")
    return " ".join(points)


def render_taiji(cx: float, cy: float, r: float) -> str:
    return f"""<g id="taiji" transform="translate({cx},{cy})">
  <circle r="{r}" fill="{MOON}"/>
  <path d="M0,{-r} A{r},{r} 0 0 0 0,{r} A{r/2},{r/2} 0 0 1 0,0 A{r/2},{r/2} 0 0 0 0,{-r} Z" fill="{INK}"/>
  <circle cx="0" cy="{-r/2}" r="{r*0.14:.2f}" fill="{MOON}"/>
  <circle cx="0" cy="{r/2}" r="{r*0.14:.2f}" fill="{INK}"/>
  <circle r="{r}" fill="none" stroke="{GOLD}" stroke-width="3"/>
</g>"""


def render_bagua() -> str:
    parts = ['<g id="layer-bagua">']
    parts.append(
        f'<circle cx="{CENTER[0]}" cy="{CENTER[1]}" r="{OUTER_R+30:.2f}" '
        f'fill="none" stroke="{GOLD}" stroke-width="1" stroke-dasharray="2 7" opacity="0.55"/>'
    )
    parts.append(
        f'<polygon points="{_octagon(OUTER_R)}" fill="{INK}" '
        f'stroke="{GOLD}" stroke-width="4"/>'
    )
    parts.append(
        f'<polygon points="{_octagon(OUTER_R-20)}" fill="none" '
        f'stroke="{GOLD}" stroke-width="2" opacity="0.78"/>'
    )
    for ratio, width, dash in ((0.92, 1.2, "1 7"), (0.78, 1.2, "1 9")):
        parts.append(
            f'<circle cx="{CENTER[0]}" cy="{CENTER[1]}" r="{OUTER_R*ratio:.2f}" '
            f'fill="none" stroke="{GOLD}" stroke-width="{width}" '
            f'stroke-dasharray="{dash}" opacity="0.45"/>'
        )
    # radial spokes / ticks
    for i in range(16):
        angle = math.radians(i * 22.5 - 90)
        r1, r2 = OUTER_R + 8, OUTER_R + 18
        x1, y1 = CENTER[0] + r1 * math.cos(angle), CENTER[1] + r1 * math.sin(angle)
        x2, y2 = CENTER[0] + r2 * math.cos(angle), CENTER[1] + r2 * math.sin(angle)
        parts.append(
            f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
            f'stroke="{GOLD}" stroke-width="1" opacity="0.55"/>'
        )

    for place in PLACES:
        sx, sy = _xy(place.angle, SYMBOL_R)
        parts.append(
            render_trigram(
                place.name, sx, sy, width=72, height=10, gap=10,
                fill=GOLD, rotation=place.rotation,
            )
        )
        lx, ly = _xy(place.angle, LABEL_R)
        parts.append(
            f'<text x="{lx+place.label_dx:.2f}" y="{ly+place.label_dy:.2f}" '
            f'text-anchor="middle" fill="{GOLD}" font-size="22" '
            f'font-family="STSong, SimSun, Noto Serif CJK SC, serif" '
            f'letter-spacing="2">{place.name}</text>'
        )

    parts.append(render_taiji(CENTER[0], CENTER[1], 58))
    parts.append("</g>")
    return "".join(parts)


def check_bagua() -> list[str]:
    """Return structural failures; empty means all 8 trigrams pass."""
    failures: list[str] = []
    expected = {
        "乾": (1, 1, 1),
        "兑": (1, 1, 0),
        "离": (1, 0, 1),
        "震": (1, 0, 0),
        "巽": (0, 1, 1),
        "坎": (0, 1, 0),
        "艮": (0, 0, 1),
        "坤": (0, 0, 0),
    }
    if len(PLACES) != 8:
        failures.append("bagua must contain 8 places")
    for place in PLACES:
        if TRIGRAMS.get(place.name) != expected[place.name]:
            failures.append(f"trigram mismatch: {place.name}")
    names = {p.name for p in PLACES}
    if names != set(expected):
        failures.append(f"bagua names mismatch: {names}")
    return failures
