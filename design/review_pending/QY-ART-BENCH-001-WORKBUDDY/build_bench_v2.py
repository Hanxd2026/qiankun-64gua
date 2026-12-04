# -*- coding: utf-8 -*-
"""
QY-WORKBUDDY-ART-002 重做版：
- ImageGen 只提供无文字/无卦线的背景材质（bg_*_clean.png）。
- 六条阳爻、中文、印章、边框全部由本脚本程序化绘制/排版。
- 输出 3072x2048 高清 PNG、可编辑 SVG（内嵌背景）与三方案对照图。
"""
from pathlib import Path
import base64
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont

DIR = Path(r"E:/WorkBuddyWorkspace/2026-12-04-16-54-22/qiankun-art-bench-001")
CHROME = "C:/Program Files/Google/Chrome/Application/chrome.exe"
W, H = 3072, 2048
INK, GOLD, MOON, CINNABAR = "#0B0B0F", "#D4AF37", "#F5F1E8", "#C0392B"


def b64(path):
    return base64.b64encode(Path(path).read_bytes()).decode("ascii")


def bars(x, y0, width, bar_h, gap, color, highlight=False):
    out = []
    for i in range(6):
        y = y0 + i * (bar_h + gap)
        out.append(f'<rect x="{x}" y="{y}" width="{width}" height="{bar_h}" fill="{color}"/>')
        if highlight:
            out.append(f'<rect x="{x}" y="{y}" width="{width}" height="2" fill="{MOON}" opacity="0.28"/>')
    return "\n".join(out)


def vertical(chars, x, y0, size, step, color, opacity=1.0, family="STSong, SimSun, serif"):
    out = []
    for i, ch in enumerate(chars):
        if not ch.strip():
            continue
        out.append(
            f'<text x="{x}" y="{y0+i*step}" font-family="{family}" font-size="{size}" '
            f'fill="{color}" opacity="{opacity}" text-anchor="middle">{ch}</text>'
        )
    return "\n".join(out)


def seal(x, y, size, char, text_color):
    return f'''<g>
  <rect x="{x}" y="{y}" width="{size}" height="{size}" fill="{CINNABAR}"/>
  <rect x="{x+10}" y="{y+10}" width="{size-20}" height="{size-20}" fill="none" stroke="{text_color}" stroke-width="2" opacity=".8"/>
  <text x="{x+size/2}" y="{y+size*0.70}" font-family="STKaiti, KaiTi, serif" font-size="{int(size*0.62)}" fill="{text_color}" text-anchor="middle">{char}</text>
</g>'''


def wrap(body, title, bg):
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<title>{title}</title>
<desc>QY-WORKBUDDY-ART-002. 背景由 ImageGen 生成且无文字无卦线；六爻与中文由程序绘制。</desc>
<image x="0" y="0" width="{W}" height="{H}" xlink:href="data:image/png;base64,{bg}"/>
{body}
</svg>
'''


def build():
    DIR.mkdir(exist_ok=True)
    bgA, bgB, bgC = (b64(DIR / n) for n in ("bg_A_clean.png", "bg_B_clean.png", "bg_C_clean.png"))

    bodyA = f'''
<rect x="180" y="150" width="2712" height="1748" fill="none" stroke="{INK}" stroke-width="2" opacity=".72"/>
<line x1="180" y1="430" x2="2892" y2="430" stroke="{INK}" stroke-width="1" opacity=".18"/>
<line x1="180" y1="1600" x2="2892" y2="1600" stroke="{INK}" stroke-width="1" opacity=".18"/>
<line x1="1520" y1="150" x2="1520" y2="1898" stroke="{INK}" stroke-width="1" opacity=".14"/>
<line x1="2660" y1="150" x2="2660" y2="1898" stroke="{INK}" stroke-width="1" opacity=".14"/>
<text x="300" y="1120" font-family="STKaiti, KaiTi, serif" font-size="760" fill="{INK}" opacity=".94">乾</text>
<text x="316" y="1310" font-family="STSong, SimSun, serif" font-size="86" fill="{INK}">乾为天</text>
<text x="316" y="1420" font-family="STSong, SimSun, serif" font-size="52" fill="{INK}" opacity=".72">元亨利贞</text>
<rect x="1670" y="660" width="950" height="620" fill="{MOON}" opacity=".52"/>
{bars(1700, 760, 900, 28, 36, INK)}
<line x1="1700" y1="724" x2="2600" y2="724" stroke="{GOLD}" stroke-width="3"/>
<text x="1700" y="1320" font-family="Microsoft YaHei, sans-serif" font-size="42" fill="{INK}" opacity=".6">第一卦</text>
{vertical("天行健君子以自强不息", 2780, 300, 64, 92, INK)}
{seal(2680, 1660, 160, "乾", MOON)}
'''
    bodyB = f'''
<rect x="160" y="140" width="2752" height="1768" fill="none" stroke="{MOON}" stroke-width="2" opacity=".38"/>
<g stroke="{MOON}" stroke-width="1" opacity=".09">
  <line x1="192" y1="0" x2="192" y2="{H}"/><line x1="768" y1="0" x2="768" y2="{H}"/>
  <line x1="1344" y1="0" x2="1344" y2="{H}"/><line x1="1920" y1="0" x2="1920" y2="{H}"/>
  <line x1="2496" y1="0" x2="2496" y2="{H}"/><line x1="2880" y1="0" x2="2880" y2="{H}"/>
  <line x1="0" y1="360" x2="{W}" y2="360"/><line x1="0" y1="1688" x2="{W}" y2="1688"/>
</g>
<text x="250" y="1120" font-family="STSong, SimSun, serif" font-size="620" fill="{MOON}" opacity=".96">乾</text>
<text x="270" y="1310" font-family="STSong, SimSun, serif" font-size="76" fill="{MOON}" opacity=".88">乾为天</text>
{bars(960, 839, 1360, 30, 38, GOLD, highlight=True)}
<rect x="960" y="786" width="1360" height="2" fill="{MOON}" opacity=".32"/>
<rect x="960" y="1258" width="1360" height="2" fill="{MOON}" opacity=".32"/>
<text x="960" y="1460" font-family="STSong, SimSun, serif" font-size="64" fill="{MOON}" opacity=".82">元亨利贞</text>
{vertical("天行健君子以自强不息", 2790, 300, 66, 94, MOON)}
{seal(2750, 1660, 150, "乾", MOON)}
'''
    bodyC = f'''
<rect x="936" y="424" width="1200" height="1200" fill="none" stroke="{MOON}" stroke-width="2" opacity=".9"/>
<rect x="976" y="464" width="1120" height="1120" fill="none" stroke="{MOON}" stroke-width="1" opacity=".28"/>
<g stroke="{GOLD}" stroke-width="4">
  <line x1="936" y1="424" x2="1040" y2="424"/><line x1="936" y1="424" x2="936" y2="528"/>
  <line x1="2136" y1="1624" x2="2032" y2="1624"/><line x1="2136" y1="1624" x2="2136" y2="1520"/>
</g>
<text x="1536" y="960" font-family="STKaiti, KaiTi, serif" font-size="700" fill="none" stroke="{GOLD}" stroke-width="2" opacity=".42" text-anchor="middle">乾</text>
{bars(1170, 1080, 760, 24, 30, GOLD, highlight=True)}
{vertical("元亨利贞", 248, 420, 82, 128, MOON)}
{vertical("天行健君子以自强不息", 2850, 340, 62, 92, MOON)}
{seal(220, 1650, 160, "乾", MOON)}
<text x="2450" y="1700" font-family="STSong, SimSun, serif" font-size="56" fill="{MOON}" opacity=".84">乾为天</text>
<text x="2450" y="1780" font-family="Microsoft YaHei, sans-serif" font-size="36" fill="{MOON}" opacity=".55">六爻皆阳</text>
'''
    sources = {
        "A_yuebai_jian": wrap(bodyA, "方案A 月白简牍", bgA),
        "B_mohei_tianheng": wrap(bodyB, "方案B 墨黑天衡", bgB),
        "C_mohei_juyu": wrap(bodyC, "方案C 墨黑矩域", bgC),
    }
    for name, svg in sources.items():
        (DIR / f"{name}.svg").write_text(svg, encoding="utf-8", newline="\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME, headless=True, args=["--no-sandbox"])
        for name in sources:
            page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
            page.goto((DIR / f"{name}.svg").as_uri(), wait_until="networkidle")
            page.evaluate("document.fonts.ready")
            page.screenshot(path=str(DIR / f"{name}.png"), full_page=False)
            page.close()
        browser.close()

    panel_w, panel_h = 980, 653
    comp = Image.new("RGB", (3072, 1024), INK)
    draw = ImageDraw.Draw(comp)
    font = ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", 52)
    small = ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", 34)
    for i, (name, label) in enumerate(zip(sources, ["A · 月白简牍", "B · 墨黑天衡", "C · 墨黑矩域"])):
        im = Image.open(DIR / f"{name}.png").convert("RGB").resize((panel_w, panel_h), Image.LANCZOS)
        x = 36 + i * 1010
        comp.paste(im, (x, 250))
        draw.text((x, 120), label, font=font, fill=MOON)
        draw.text((x, 950), "3072 × 2048", font=small, fill=GOLD)
    comp.save(DIR / "comparison_three_directions.png")
    print("v2 done")


if __name__ == "__main__":
    build()
