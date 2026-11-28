#!/usr/bin/env python3
"""Build the news-image-20261127 poster (1024x1024 PNG).

Five stories from the 26 November 2026 news cycle, drawn entirely with
Pillow primitives: a lead panel for the Kuwait drone strike and four
cards for New Zealand, the EU summit, Congo and Gaza. The drawing uses
only fixed coordinates (no randomness, no clock), so running the script
twice produces byte-identical output.

Usage: python3 build_poster.py [output_path]
Default output: entry.png next to this file.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")

INK = (240, 244, 248)
MUTED = (168, 182, 199)
GOLD = (245, 197, 66)
BG = (13, 27, 46)
PANEL = (22, 42, 68)
CARD = (27, 50, 80)
RED = (226, 75, 75)
TEAL = (45, 212, 191)
BLUE = (96, 165, 250)
GREEN = (74, 222, 128)
ORANGE = (251, 146, 60)


def font(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), size)


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_drone(d, cx, cy, s, colour):
    """Simple quadcopter: body, four arms, four rotor discs."""
    d.ellipse([cx - s * 0.28, cy - s * 0.16, cx + s * 0.28, cy + s * 0.16],
              fill=colour)
    for dx, dy in ((-0.62, -0.34), (0.62, -0.34), (-0.62, 0.34), (0.62, 0.34)):
        x, y = cx + dx * s, cy + dy * s
        d.line([cx, cy, x, y], fill=colour, width=max(2, int(s * 0.07)))
        r = s * 0.20
        d.ellipse([x - r, y - r * 0.32, x + r, y + r * 0.32], outline=colour,
                  width=max(2, int(s * 0.05)))


def draw_radar_station(d, x, ground_y, s):
    """Air-defence surveillance station: tower, dish, mast."""
    tower_w = s * 0.34
    top_y = ground_y - s
    d.rectangle([x - tower_w / 2, top_y, x + tower_w / 2, ground_y],
                fill=(15, 23, 36))
    # cross braces
    for i in range(4):
        y0 = top_y + i * s * 0.25
        d.line([x - tower_w / 2, y0, x + tower_w / 2, y0 + s * 0.25],
               fill=(70, 90, 115), width=3)
        d.line([x + tower_w / 2, y0, x - tower_w / 2, y0 + s * 0.25],
               fill=(70, 90, 115), width=3)
    # dish (semicircle bowl on a short mast)
    dish_cy = top_y - s * 0.10
    d.line([x, top_y, x, dish_cy], fill=(15, 23, 36), width=6)
    d.pieslice([x - s * 0.42, dish_cy - s * 0.30, x + s * 0.42, dish_cy + s * 0.30],
               start=200, end=340, fill=(15, 23, 36))
    # signal arcs
    for r in (s * 0.34, s * 0.47, s * 0.60):
        d.arc([x - r, dish_cy - r, x + r, dish_cy + r], start=215, end=325,
              fill=(250, 204, 21), width=4)


def lead_scene(d, box):
    """Desert sky, sun, radar station and incoming drones."""
    x0, y0, x1, y1 = box
    # sky: stacked horizontal bands, dusk gradient
    bands = 24
    for i in range(bands):
        t = i / (bands - 1)
        r = int(58 + (235 - 58) * t)
        g = int(76 + (150 - 76) * t)
        b = int(120 + (80 - 120) * t)
        yy0 = y0 + (y1 - y0) * i // bands
        yy1 = y0 + (y1 - y0) * (i + 1) // bands
        d.rectangle([x0, yy0, x1, yy1], fill=(r, g, b))
    # sun
    sx, sy, sr = x1 - 120, y0 + 62, 34
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(255, 224, 130))
    # ground
    gy = y1 - 34
    d.rectangle([x0, gy, x1, y1], fill=(94, 64, 40))
    d.rectangle([x0, gy, x1, gy + 5], fill=(120, 84, 52))
    # radar station left of centre
    draw_radar_station(d, x0 + 250, gy, 92)
    # small building block right
    d.rectangle([x1 - 300, gy - 46, x1 - 120, gy], fill=(15, 23, 36))
    d.rectangle([x1 - 286, gy - 36, x1 - 262, gy - 20], fill=(250, 204, 21))
    d.rectangle([x1 - 238, gy - 36, x1 - 214, gy - 20], fill=(250, 204, 21))
    d.rectangle([x1 - 190, gy - 36, x1 - 166, gy - 20], fill=(250, 204, 21))
    # drones approaching from the right
    draw_drone(d, x1 - 330, y0 + 58, 46, (20, 28, 40))
    draw_drone(d, x1 - 210, y0 + 108, 34, (20, 28, 40))
    draw_drone(d, x0 + 520, y0 + 44, 28, (20, 28, 40))
    # blast star near the station
    bx, by = x0 + 348, gy - 108
    for ang in range(0, 360, 30):
        import math
        rad = math.radians(ang)
        d.line([bx, by, bx + 19 * math.cos(rad), by + 19 * math.sin(rad)],
               fill=(255, 170, 40), width=5)
    d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=(255, 214, 90))


def icon_stars(d, cx, cy, r):
    """Circle of twelve small stars (EU motif)."""
    import math
    for i in range(12):
        a = math.radians(i * 30 - 90)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        s = 7
        pts = []
        for k in range(10):
            aa = math.radians(k * 36 - 90)
            rr = s if k % 2 == 0 else s * 0.45
            pts.append((x + rr * math.cos(aa), y + rr * math.sin(aa)))
        d.polygon(pts, fill=GOLD)


def icon_virus(d, cx, cy, r):
    import math
    for i in range(10):
        a = math.radians(i * 36)
        x1, y1 = cx + r * 0.72 * math.cos(a), cy + r * 0.72 * math.sin(a)
        x2, y2 = cx + r * 1.18 * math.cos(a), cy + r * 1.18 * math.sin(a)
        d.line([x1, y1, x2, y2], fill=GREEN, width=5)
        d.ellipse([x2 - 6, y2 - 6, x2 + 6, y2 + 6], fill=GREEN)
    d.ellipse([cx - r * 0.72, cy - r * 0.72, cx + r * 0.72, cy + r * 0.72],
              fill=(21, 128, 61), outline=GREEN, width=3)
    for dx, dy, rr in ((-0.25, -0.15, 0.16), (0.22, 0.1, 0.13), (-0.05, 0.32, 0.11)):
        d.ellipse([cx + dx * r - rr * r, cy + dy * r - rr * r,
                   cx + dx * r + rr * r, cy + dy * r + rr * r], fill=GREEN)


def icon_parliament(d, cx, cy, s):
    """Columned building (parliament motif)."""
    x0, x1 = cx - s, cx + s
    base = cy + s * 0.62
    d.polygon([(x0 - 6, cy - s * 0.42), (cx, cy - s * 0.85), (x1 + 6, cy - s * 0.42)],
              fill=TEAL)
    d.rectangle([x0 - 6, cy - s * 0.42, x1 + 6, cy - s * 0.30], fill=TEAL)
    for i in range(5):
        x = x0 + 8 + i * (2 * s - 16) / 4
        d.rectangle([x - 4, cy - s * 0.22, x + 4, base - 10], fill=TEAL)
    d.rectangle([x0 - 8, base - 10, x1 + 8, base], fill=TEAL)
    d.rectangle([x0 - 12, base, x1 + 12, base + 8], fill=TEAL)


def icon_building(d, cx, cy, s):
    """Apartment block with a target ring (Gaza strike motif)."""
    x0, x1 = cx - s * 0.62, cx + s * 0.62
    top, base = cy - s * 0.78, cy + s * 0.78
    d.rectangle([x0, top, x1, base], fill=(55, 65, 81), outline=ORANGE, width=3)
    for r in range(4):
        for c in range(3):
            wx = x0 + 12 + c * (x1 - x0 - 24) / 2
            wy = top + 12 + r * (base - top - 24) / 3
            d.rectangle([wx - 7, wy - 7, wx + 7, wy + 7],
                        fill=(250, 204, 21) if (r + c) % 2 == 0 else (30, 41, 59))
    d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], outline=RED, width=4)
    d.line([cx - 28, cy, cx + 28, cy], fill=RED, width=3)
    d.line([cx, cy - 28, cx, cy + 28], fill=RED, width=3)


CARDS = [
    {
        "accent": TEAL, "icon": "parliament", "kicker": "NEW ZEALAND",
        "headline": "DEADLOCK AT 65-65",
        "body": "Final count leaves Luxon's coalition one seat short of a "
                "majority. The seven-seat Opportunity Party holds the keys.",
    },
    {
        "accent": BLUE, "icon": "stars", "kicker": "EUROPEAN UNION",
        "headline": "BUDGET SUMMIT STALLS",
        "body": "Leaders 'light-years apart' on the 1.78 trillion euro plan; "
                "Spain's Hernandez de Cos is set to lead the ECB.",
    },
    {
        "accent": GREEN, "icon": "virus", "kicker": "DR CONGO",
        "headline": "EBOLA PASSES 12,000 CASES",
        "body": "Nearly half of confirmed patients have died. The Bundibugyo "
                "strain has no approved vaccine or treatment.",
    },
    {
        "accent": ORANGE, "icon": "building", "kicker": "GAZA",
        "headline": "HAMAS DEPUTY MINISTER KILLED",
        "body": "Dawn strike in Deir al-Balah kills Khaled Abu Nada; Israel "
                "threatens to displace a million Gazans.",
    },
]

LEAD_HEADLINE = "IRANIAN DRONES KILL TWO ITALIANS IN KUWAIT"
LEAD_BODY = ("Rheinmetall technicians die at an air-defence station; two "
             "tankers are hit near Oman and Dubai the same day. Europe "
             "vows more pressure on Tehran.")


def build(out_path):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    f_kicker = font("DejaVuSans-Bold.ttf", 25)
    f_date = font("DejaVuSans-Bold.ttf", 63)
    f_lead_h = font("DejaVuSans-Bold.ttf", 37)
    f_lead_b = font("DejaVuSans.ttf", 23)
    f_card_k = font("DejaVuSans-Bold.ttf", 19)
    f_card_h = font("DejaVuSans-Bold.ttf", 29)
    f_card_b = font("DejaVuSans.ttf", 20)
    f_foot = font("DejaVuSans.ttf", 18)

    margin = 32
    # header
    d.text((margin, 26), "THE WORLD IN ONE IMAGE", font=f_kicker, fill=GOLD)
    d.text((margin, 58), "27 NOVEMBER 2026", font=f_date, fill=INK)
    d.rectangle([margin, 138, W - margin, 142], fill=GOLD)

    # lead panel
    px0, py0, px1 = margin, 158, W - margin
    scene_h = 196
    lead_scene(d, (px0, py0, px1, py0 + scene_h))
    text_y = py0 + scene_h + 14
    for line in wrap(d, LEAD_HEADLINE, f_lead_h, px1 - px0 - 8):
        d.text((px0 + 4, text_y), line, font=f_lead_h, fill=INK)
        text_y += 44
    for line in wrap(d, LEAD_BODY, f_lead_b, px1 - px0 - 8):
        d.text((px0 + 4, text_y), line, font=f_lead_b, fill=MUTED)
        text_y += 30
    d.rectangle([px0, py0, px1, text_y + 8], outline=(51, 78, 110), width=2)

    # cards 2x2
    card_top = text_y + 26
    gap = 16
    card_w = (W - 2 * margin - gap) // 2
    card_h = 196
    icons = {"parliament": icon_parliament, "stars": icon_stars,
             "virus": icon_virus, "building": icon_building}
    for idx, card in enumerate(CARDS):
        cx0 = margin + (idx % 2) * (card_w + gap)
        cy0 = card_top + (idx // 2) * (card_h + gap)
        cx1, cy1 = cx0 + card_w, cy0 + card_h
        d.rounded_rectangle([cx0, cy0, cx1, cy1], radius=14, fill=CARD)
        d.rectangle([cx0, cy0 + 12, cx0 + 8, cy1 - 12], fill=card["accent"])
        icon_cx, icon_cy = cx1 - 52, cy0 + 52
        if card["icon"] == "stars":
            icon_stars(d, icon_cx, icon_cy, 30)
        elif card["icon"] == "virus":
            icon_virus(d, icon_cx, icon_cy, 32)
        elif card["icon"] == "parliament":
            icon_parliament(d, icon_cx, icon_cy, 34)
        else:
            icon_building(d, icon_cx, icon_cy, 40)
        tx = cx0 + 22
        ty = cy0 + 16
        d.text((tx, ty), card["kicker"], font=f_card_k, fill=card["accent"])
        ty += 28
        for line in wrap(d, card["headline"], f_card_h, card_w - 130):
            d.text((tx, ty), line, font=f_card_h, fill=INK)
            ty += 35
        ty += 2
        for line in wrap(d, card["body"], f_card_b, card_w - 40):
            d.text((tx, ty), line, font=f_card_b, fill=MUTED)
            ty += 26

    # footer
    foot_y = card_top + 2 * card_h + gap + 18
    d.text((margin, foot_y),
           "Stories from the 26 November 2026 news cycle  |  Sources: DW, AP, "
           "Reuters, BBC, UN News",
           font=f_foot, fill=(120, 138, 160))

    img.save(out_path, format="PNG")
    return out_path


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "entry.png"
    build(target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")
