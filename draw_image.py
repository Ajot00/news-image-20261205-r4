#!/usr/bin/env python3
"""Draw the news-image-20261205 R4 front page: THE WORLD, Saturday 5 Dec 2026.

Fresh build. 13 large literal scenes, no dense list, classic serif only.
Layout (1024x1024): masthead + dateline + date-check band, one hero scene,
then 12 scenes in a 3x4 grid, then a footer. Every scene is drawn to depict
its own story: people, place, object, action. No charts, no blank documents,
no generic icons, no CLAIM as hero or first card.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 241, 227)      # newsprint cream
INK = (22, 22, 34)           # near-black navy
RED = (176, 30, 30)
NAVY = (28, 52, 96)
GOLD = (201, 150, 46)
SKY = (135, 190, 220)
DARK = (18, 24, 44)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def center_text(d, cx, y, text, f, fill=INK):
    d.text((cx, y), text, font=f, fill=fill, anchor="ma")


def person(d, x, y, s, shirt, skin=(214, 170, 130), pants=(40, 40, 60)):
    """Simple standing figure, s = height in px."""
    head_r = max(3, s // 9)
    d.ellipse([x - head_r, y, x + head_r, y + 2 * head_r], fill=skin,
              outline=INK, width=1)
    d.line([x, y + 2 * head_r, x, y + s * 0.62], fill=shirt, width=max(3, s // 7))
    d.line([x - s * 0.22, y + s * 0.30, x + s * 0.22, y + s * 0.30],
           fill=shirt, width=max(3, s // 8))
    d.line([x, y + s * 0.62, x - s * 0.14, y + s], fill=pants,
           width=max(2, s // 10))
    d.line([x, y + s * 0.62, x + s * 0.14, y + s], fill=pants,
           width=max(2, s // 10))


def sky_ground(d, box, sky_col, ground_col, horizon=0.62):
    x0, y0, x1, y1 = box
    d.rectangle([x0, y0, x1, y0 + (y1 - y0) * horizon], fill=sky_col)
    d.rectangle([x0, y0 + (y1 - y0) * horizon, x1, y1], fill=ground_col)


# ---------------------------------------------------------------- scenes
def scene_havana(d, box):
    """Hero: small plane over Havana dropping leaflets over the Capitol."""
    x0, y0, x1, y1 = box
    w = x1 - x0
    sky_ground(d, box, (150, 200, 228), (120, 110, 96), 0.66)
    # sun
    d.ellipse([x1 - 52, y0 + 8, x1 - 18, y0 + 42], fill=(250, 214, 110),
              outline=(220, 170, 60), width=2)
    # city skyline across the full width, Capitol dome at centre-left
    base = y0 + (y1 - y0) * 0.66
    for fx0, fw, fh in [(0.01, 0.07, 34), (0.09, 0.06, 52), (0.16, 0.07, 28),
                        (0.42, 0.06, 44), (0.49, 0.06, 30), (0.62, 0.06, 48),
                        (0.70, 0.06, 32), (0.86, 0.06, 40), (0.93, 0.06, 30)]:
        bx = x0 + int(w * fx0)
        bw = int(w * fw)
        d.rectangle([bx, base - fh, bx + bw, base],
                    fill=(88, 84, 96), outline=INK, width=1)
    # Capitol dome
    dx0 = x0 + int(w * 0.26)
    d.rectangle([dx0, base - 58, dx0 + 48, base], fill=(200, 190, 168),
                outline=INK, width=2)
    d.pieslice([dx0 + 2, base - 84, dx0 + 46, base - 40], 180, 360,
               fill=(200, 190, 168), outline=INK, width=2)
    d.line([dx0 + 24, base - 84, dx0 + 24, base - 96], fill=INK, width=2)
    # plane (white, peace symbol on wing)
    px, py = x0 + int(w * 0.56), y0 + 34
    d.polygon([(px, py), (px + 118, py + 8), (px + 96, py + 20),
               (px + 8, py + 16)], fill=(250, 250, 250), outline=INK, width=2)
    d.polygon([(px + 52, py + 2), (px + 66, py + 2), (px + 60, py - 16),
               (px + 52, py - 14)], fill=(250, 250, 250), outline=INK, width=2)
    d.polygon([(px + 84, py + 16), (px + 100, py + 16), (px + 92, py + 34)],
              fill=(250, 250, 250), outline=INK, width=2)
    d.ellipse([px + 56, py + 6, px + 68, py + 18], outline=(40, 140, 80), width=2)
    d.line([px + 62, py + 6, px + 62, py + 18], fill=(40, 140, 80), width=2)
    d.line([px + 56, py + 12, px + 68, py + 12], fill=(40, 140, 80), width=2)
    # falling leaflets
    for fx, fy in [(0.60, 62), (0.63, 84), (0.58, 100), (0.66, 66),
                   (0.61, 118), (0.68, 96), (0.57, 128), (0.65, 128),
                   (0.72, 80), (0.75, 110)]:
        lx, ly = x0 + int(w * fx), y0 + fy
        d.rectangle([lx, ly, lx + 12, ly + 16], fill=(255, 255, 255),
                    outline=INK, width=1)
        d.line([lx + 2, ly + 5, lx + 10, ly + 5], fill=INK, width=1)
        d.line([lx + 2, ly + 9, lx + 10, ly + 9], fill=INK, width=1)
    # crowd looking up, spread across the street
    for i, fx in enumerate([0.05, 0.12, 0.20, 0.36, 0.44, 0.78, 0.86, 0.94]):
        person(d, x0 + int(w * fx), y1 - 34, 30,
               (200, 60, 50) if i % 2 else (40, 90, 160))


def scene_bitcoin(d, box):
    """A big gold coin cracking and falling, red arrow down, trader watching."""
    x0, y0, x1, y1 = box
    sky_ground(d, box, (30, 34, 58), (52, 44, 40), 0.72)
    # red down arrow
    ax = x0 + (x1 - x0) * 0.78
    d.polygon([(ax - 12, y0 + 6), (ax + 12, y0 + 6), (ax + 12, y0 + 34),
               (ax + 26, y0 + 34), (ax, y0 + 62), (ax - 26, y0 + 34),
               (ax - 12, y0 + 34)], fill=RED, outline=(120, 10, 10), width=1)
    # falling gold coin, cracked
    cx, cy, r = x0 + 110, y0 + 44, 34
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD,
              outline=(140, 100, 20), width=3)
    d.ellipse([cx - r + 7, cy - r + 7, cx + r - 7, cy + r - 7],
              outline=(140, 100, 20), width=1)
    d.text((cx, cy - 2), "B", font=font(SERIF_B, 34), fill=(120, 84, 10),
           anchor="mm")
    d.line([cx - 8, cy - r + 4, cx - 8, cy + r - 4], fill=(120, 84, 10), width=2)
    d.line([cx + 8, cy - r + 4, cx + 8, cy + r - 4], fill=(120, 84, 10), width=2)
    d.line([cx + 4, cy - r, cx - 2, cy - 8, cx + 8, cy + 6, cx - 4, cy + r],
           fill=(120, 60, 10), width=2)
    # motion lines
    for my in (y0 + 12, y0 + 24, y0 + 36):
        d.line([cx - r - 26, my, cx - r - 10, my], fill=(255, 255, 255), width=2)
    # trader at screens
    d.rectangle([x0 + 8, y1 - 26, x0 + 78, y1 - 6], fill=(20, 28, 48),
                outline=INK, width=1)
    d.rectangle([x0 + 12, y1 - 24, x0 + 40, y1 - 10], fill=(180, 40, 40))
    d.rectangle([x0 + 44, y1 - 24, x0 + 74, y1 - 10], fill=(180, 40, 40))
    person(d, x0 + 200, y1 - 40, 34, (200, 200, 200))


def scene_papua(d, box):
    """Burning buildings, smoke, people fleeing with bundles."""
    x0, y0, x1, y1 = box
    sky_ground(d, box, (70, 60, 66), (96, 78, 60), 0.55)
    base = y0 + (y1 - y0) * 0.55
    # burning houses
    for hx, hw in [(x0 + 10, 70), (x0 + 110, 84), (x0 + 220, 76)]:
        d.rectangle([hx, base - 34, hx + hw, base], fill=(120, 70, 50),
                    outline=INK, width=1)
        d.polygon([(hx - 6, base - 34), (hx + hw / 2, base - 56),
                   (hx + hw + 6, base - 34)], fill=(90, 50, 40),
                  outline=INK, width=1)
        # flames, tall enough to clear the roofline
        for fx in (hx + 12, hx + hw // 2, hx + hw - 18):
            d.polygon([(fx, base - 34), (fx + 8, base - 72), (fx + 16, base - 34)],
                      fill=(240, 120, 20), outline=(200, 60, 0), width=1)
            d.polygon([(fx + 4, base - 34), (fx + 8, base - 56),
                       (fx + 12, base - 34)],
                      fill=(250, 210, 60))
    # smoke
    for sx, sy, sr in [(x0 + 50, y0 + 8, 14), (x0 + 150, y0 + 2, 17),
                       (x0 + 250, y0 + 10, 13)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(90, 88, 92))
    # fleeing figures with bundles
    person(d, x0 + 60, y1 - 30, 26, (30, 110, 60))
    d.ellipse([x0 + 52, y1 - 34, x0 + 68, y1 - 24], fill=(200, 160, 90),
              outline=INK, width=1)
    person(d, x0 + 180, y1 - 30, 26, (180, 60, 60))
    person(d, x0 + 280, y1 - 30, 26, (40, 80, 140))


def scene_gaza(d, box):
    """Tents half-submerged in floodwater under heavy rain."""
    x0, y0, x1, y1 = box
    sky_ground(d, box, (110, 120, 130), (70, 110, 150), 0.5)
    # rain
    for rx in range(x0 + 8, x1 - 4, 18):
        d.line([rx, y0 + 4, rx - 6, y0 + 20], fill=(220, 230, 240), width=2)
    # tents, half in water
    water_y = y0 + (y1 - y0) * 0.62
    d.rectangle([x0, water_y, x1, y1], fill=(60, 100, 150))
    for tx, tw in [(x0 + 12, 84), (x0 + 120, 96), (x0 + 236, 78)]:
        d.polygon([(tx, water_y + 14), (tx + tw / 2, water_y - 34),
                   (tx + tw, water_y + 14)], fill=(232, 226, 208),
                  outline=INK, width=2)
        d.polygon([(tx + tw / 2 - 10, water_y + 14), (tx + tw / 2, water_y - 8),
                   (tx + tw / 2 + 10, water_y + 14)], fill=(60, 60, 70))
    # water ripples
    for wy in (water_y + 22, water_y + 34):
        for wx in range(x0 + 10, x1 - 20, 34):
            d.arc([wx, wy, wx + 22, wy + 8], 0, 180, fill=(200, 220, 240),
                  width=2)
    # wading figure
    person(d, x0 + 170, y1 - 34, 28, (160, 40, 40))


def scene_kherson(d, box):
    """Dark city in blackout: black towers, one broken pylon, few lit windows."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(14, 18, 38))
    # moon
    d.ellipse([x1 - 46, y0 + 6, x1 - 18, y0 + 34], fill=(240, 230, 190))
    # towers
    for bx, bw, bh, lit in [(x0 + 6, 44, 52, True), (x0 + 56, 52, 66, False),
                            (x0 + 114, 40, 46, True), (x0 + 160, 56, 74, False),
                            (x0 + 222, 46, 58, True), (x0 + 274, 40, 40, False)]:
        d.rectangle([bx, y1 - bh, bx + bw, y1], fill=(8, 10, 24),
                    outline=(60, 66, 90), width=1)
        if lit:
            for wy in (y1 - bh + 8, y1 - bh + 22):
                d.rectangle([bx + 8, wy, bx + 18, wy + 8], fill=(250, 210, 90))
                d.rectangle([bx + bw - 18, wy, bx + bw - 8, wy + 8],
                            fill=(250, 210, 90))
    # fallen power pylon
    d.line([x0 + 150, y1 - 30, x0 + 190, y1 - 66], fill=(150, 150, 160), width=3)
    d.line([x0 + 150, y1 - 30, x0 + 130, y1 - 58], fill=(150, 150, 160), width=3)
    # candle-lit window glow
    d.ellipse([x0 + 240, y1 - 20, x0 + 252, y1 - 8], fill=(250, 210, 90))


def scene_bolton(d, box):
    """Courthouse columns with a suited man behind jail bars."""
    x0, y0, x1, y1 = box
    sky_ground(d, box, (200, 205, 215), (150, 140, 120), 0.72)
    # courthouse
    d.rectangle([x0 + 20, y0 + 22, x0 + (x1 - x0) - 20, y1 - 8],
                fill=(215, 208, 190), outline=INK, width=2)
    d.polygon([(x0 + 10, y0 + 22), (x0 + (x1 - x0) / 2, y0 + 2),
               (x1 - 10, y0 + 22)], fill=(200, 192, 172), outline=INK, width=2)
    for cx in (x0 + 44, x0 + 96, x0 + 196, x0 + 248):
        d.rectangle([cx, y0 + 26, cx + 14, y1 - 10], fill=(240, 234, 220),
                    outline=INK, width=1)
    # suited man, then jail bars across in front of him
    person(d, x0 + 160, y1 - 40, 36, (30, 30, 44), skin=(220, 190, 160))
    for bx in range(x0 + 130, x0 + 190, 12):
        d.line([bx, y0 + 26, bx, y1 - 10], fill=(40, 40, 50), width=4)


def scene_sverdlov(d, box):
    """Factory chimneys, drone overhead, big fireball explosion."""
    x0, y0, x1, y1 = box
    sky_ground(d, box, (40, 44, 66), (70, 64, 58), 0.6)
    base = y0 + (y1 - y0) * 0.6
    # factory hall + chimneys
    d.rectangle([x0 + 10, base - 30, x0 + 150, base], fill=(130, 120, 105),
                outline=INK, width=2)
    for cx in (x0 + 170, x0 + 200, x0 + 230):
        d.rectangle([cx, base - 58, cx + 14, base], fill=(110, 100, 90),
                    outline=INK, width=1)
    # fireball
    fx, fy = x0 + 250, base - 26
    d.ellipse([fx - 30, fy - 30, fx + 30, fy + 30], fill=(250, 140, 20),
              outline=(200, 60, 0), width=2)
    d.ellipse([fx - 18, fy - 18, fx + 18, fy + 18], fill=(250, 220, 80))
    d.ellipse([fx - 8, fy - 8, fx + 8, fy + 8], fill=(255, 250, 200))
    # smoke column
    for sx, sy, sr in [(x0 + 250, y0 + 6, 16), (x0 + 232, y0 + 16, 12),
                       (x0 + 268, y0 + 14, 12)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(60, 58, 62))
    # drone silhouette
    dx, dy = x0 + 60, y0 + 12
    d.ellipse([dx - 8, dy - 4, dx + 8, dy + 4], fill=(20, 20, 24))
    d.line([dx - 22, dy - 6, dx + 22, dy - 6], fill=(20, 20, 24), width=2)
    d.ellipse([dx - 24, dy - 9, dx - 16, dy - 3], fill=(20, 20, 24))
    d.ellipse([dx + 16, dy - 9, dx + 24, dy - 3], fill=(20, 20, 24))


def scene_putin(d, box):
    """Suited man at a podium with microphones, map of Ukraine behind."""
    x0, y0, x1, y1 = box
    sky_ground(d, box, (150, 40, 40), (90, 70, 60), 0.55)
    # map panel behind
    d.rectangle([x0 + 8, y0 + 6, x1 - 8, y0 + 40], fill=(220, 214, 196),
                outline=INK, width=2)
    d.polygon([(x0 + 30, y0 + 12), (x0 + 90, y0 + 10), (x0 + 130, y0 + 20),
               (x0 + 120, y0 + 34), (x0 + 60, y0 + 36), (x0 + 34, y0 + 26)],
              fill=(120, 150, 200), outline=INK, width=1)
    d.polygon([(x0 + 60, y0 + 16), (x0 + 88, y0 + 14), (x0 + 96, y0 + 24),
               (x0 + 70, y0 + 28)], fill=(200, 70, 60), outline=INK, width=1)
    d.text((x0 + 190, y0 + 12), "UKRAINE", font=font(SERIF_B, 13), fill=INK)
    # man, then the podium in front of him
    person(d, x0 + 160, y1 - 74, 34, (30, 30, 44), skin=(220, 190, 160))
    d.polygon([(x0 + 120, y1 - 46), (x0 + 200, y1 - 46), (x0 + 210, y1 - 6),
               (x0 + 110, y1 - 6)], fill=(70, 50, 40), outline=INK, width=2)
    # microphones
    d.line([x0 + 148, y1 - 52, x0 + 142, y1 - 66], fill=INK, width=2)
    d.line([x0 + 172, y1 - 52, x0 + 178, y1 - 66], fill=INK, width=2)
    d.ellipse([x0 + 138, y1 - 70, x0 + 146, y1 - 62], fill=INK)
    d.ellipse([x0 + 174, y1 - 70, x0 + 182, y1 - 62], fill=INK)


def scene_beirut(d, box):
    """Street with soldiers, a grenade burst, airport tower behind."""
    x0, y0, x1, y1 = box
    sky_ground(d, box, (210, 180, 140), (110, 104, 96), 0.55)
    # airport tower
    d.rectangle([x0 + 268, y0 + 4, x0 + 286, y0 + 44], fill=(180, 170, 150),
                outline=INK, width=2)
    d.rectangle([x0 + 260, y0 - 2, x0 + 294, y0 + 8], fill=(140, 130, 115),
                outline=INK, width=2)
    # buildings
    d.rectangle([x0 + 8, y0 + 18, x0 + 70, y0 + 44], fill=(150, 140, 125),
                outline=INK, width=1)
    # grenade burst
    bx, by = x0 + 150, y0 + 30
    for ang in range(0, 360, 30):
        ex = bx + int(22 * math.cos(math.radians(ang)))
        ey = by + int(22 * math.sin(math.radians(ang)))
        d.line([bx, by, ex, ey], fill=(250, 200, 40), width=3)
    d.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=(250, 220, 90),
              outline=(200, 120, 0), width=2)
    # soldiers in helmets
    for sx, shirt in [(x0 + 60, (60, 90, 50)), (x0 + 110, (60, 90, 50)),
                      (x0 + 230, (60, 90, 50)), (x0 + 280, (60, 90, 50))]:
        person(d, sx, y1 - 32, 30, shirt)
        d.pieslice([sx - 7, y1 - 32, sx + 7, y1 - 18], 180, 360,
                   fill=(70, 90, 60), outline=INK, width=1)
    # protest placard
    d.rectangle([x0 + 190, y1 - 52, x0 + 214, y1 - 34], fill=(240, 230, 210),
                outline=INK, width=1)
    d.line([x0 + 202, y1 - 34, x0 + 202, y1 - 14], fill=INK, width=2)


def scene_jobs(d, box):
    """Closed shop with a JOBS sign, worker carrying a box away."""
    x0, y0, x1, y1 = box
    sky_ground(d, box, (170, 195, 220), (140, 130, 118), 0.6)
    # shop front
    d.rectangle([x0 + 14, y0 + 14, x0 + 190, y1 - 8], fill=(190, 180, 165),
                outline=INK, width=2)
    d.rectangle([x0 + 26, y0 + 26, x0 + 178, y0 + 46], fill=(240, 235, 220),
                outline=INK, width=2)
    d.text((x0 + 102, y0 + 28), "JOBS", font=font(SERIF_B, 16), fill=RED,
           anchor="ma")
    # shuttered door
    d.rectangle([x0 + 70, y0 + 52, x0 + 134, y1 - 8], fill=(120, 115, 105),
                outline=INK, width=2)
    for sy in range(y0 + 58, y1 - 10, 7):
        d.line([x0 + 72, sy, x0 + 132, sy], fill=(90, 86, 78), width=1)
    # red down arrow on the sign
    d.polygon([(x0 + 212, y0 + 20), (x0 + 232, y0 + 20), (x0 + 222, y0 + 40)],
              fill=RED, outline=(120, 10, 10), width=1)
    # worker with box
    person(d, x0 + 250, y1 - 36, 32, (40, 80, 140))
    d.rectangle([x0 + 258, y1 - 30, x0 + 282, y1 - 12], fill=(190, 150, 100),
                outline=INK, width=1)


def scene_rbi(d, box):
    """Bank building with columns and a big 6% sign."""
    x0, y0, x1, y1 = box
    sky_ground(d, box, (180, 200, 225), (150, 140, 125), 0.68)
    # bank
    d.rectangle([x0 + 30, y0 + 30, x0 + 290, y1 - 8], fill=(205, 195, 175),
                outline=INK, width=2)
    d.polygon([(x0 + 20, y0 + 30), (x0 + 160, y0 + 8), (x0 + 300, y0 + 30)],
              fill=(190, 180, 158), outline=INK, width=2)
    for cx in (x0 + 52, x0 + 104, x0 + 156, x0 + 208, x0 + 260):
        d.rectangle([cx, y0 + 34, cx + 14, y1 - 10], fill=(240, 234, 220),
                    outline=INK, width=1)
    # big rate sign
    d.rectangle([x0 + 108, y0 + 12, x0 + 212, y0 + 30], fill=RED, outline=INK,
                width=2)
    d.text((x0 + 160, y0 + 13), "RATE 6%", font=font(SERIF_B, 14),
           fill=(255, 255, 255), anchor="ma")
    # steps + flag
    d.line([x0 + 160, y0 + 8, x0 + 160, y0 - 2], fill=INK, width=2)
    d.polygon([(x0 + 160, y0 - 2), (x0 + 182, y0 + 3), (x0 + 160, y0 + 8)],
              fill=(220, 90, 40), outline=INK, width=1)


def scene_cricket(d, box):
    """Batsman hitting a six, stumps behind, scoreboard 124."""
    x0, y0, x1, y1 = box
    sky_ground(d, box, (140, 195, 225), (90, 160, 90), 0.62)
    # pitch strip
    d.rectangle([x0 + 40, y0 + 44, x1 - 40, y1 - 4], fill=(210, 190, 140),
                outline=INK, width=1)
    # stumps
    for sx in (x0 + 60, x0 + 68, x0 + 76):
        d.line([sx, y1 - 26, sx, y1 - 12], fill=(240, 210, 120), width=3)
    d.line([x0 + 60, y1 - 26, x0 + 76, y1 - 26], fill=(240, 210, 120), width=2)
    # batsman
    person(d, x0 + 150, y1 - 40, 36, (30, 130, 60))
    d.line([x0 + 158, y1 - 26, x0 + 196, y1 - 52], fill=(200, 160, 90), width=5)
    # ball flying
    d.ellipse([x0 + 250, y0 + 10, x0 + 262, y0 + 22], fill=RED, outline=INK,
              width=1)
    d.line([x0 + 196, y1 - 52, x0 + 250, y0 + 16], fill=(255, 255, 255), width=1)
    # scoreboard
    d.rectangle([x1 - 76, y0 + 4, x1 - 6, y0 + 26], fill=(20, 30, 50),
                outline=INK, width=2)
    d.text((x1 - 41, y0 + 6), "124", font=font(SERIF_B, 15),
           fill=(250, 220, 90), anchor="ma")
    # fielder
    person(d, x0 + 280, y1 - 34, 28, (200, 60, 60))


def scene_italy(d, box):
    """Crowd marching with placards and a red cross, Rome arch behind."""
    x0, y0, x1, y1 = box
    sky_ground(d, box, (170, 200, 230), (150, 140, 130), 0.6)
    # Colosseum-ish arch
    d.rectangle([x0 + 10, y0 + 16, x0 + 120, y0 + 44], fill=(200, 180, 150),
                outline=INK, width=2)
    for ax in (x0 + 24, x0 + 52, x0 + 80):
        d.pieslice([ax, y0 + 24, ax + 20, y0 + 44], 180, 360,
                   fill=(150, 130, 110), outline=INK, width=1)
    # red cross banner
    d.rectangle([x0 + 200, y0 + 6, x0 + 300, y0 + 30], fill=(255, 255, 255),
                outline=INK, width=2)
    d.rectangle([x0 + 244, y0 + 10, x0 + 256, y0 + 26], fill=RED)
    d.rectangle([x0 + 238, y0 + 14, x0 + 262, y0 + 22], fill=RED)
    # marching crowd
    for i, cx in enumerate([x0 + 40, x0 + 90, x0 + 140, x0 + 190, x0 + 240,
                            x0 + 290]):
        person(d, cx, y1 - 34, 30, (200, 60, 50) if i % 2 else (40, 90, 160))
    # placards
    for px in (x0 + 66, x0 + 166, x0 + 266):
        d.rectangle([px, y1 - 58, px + 26, y1 - 40], fill=(245, 240, 225),
                    outline=INK, width=1)
        d.line([px + 13, y1 - 40, px + 13, y1 - 22], fill=INK, width=2)


# ---------------------------------------------------------------- layout
SCENES = [
    # (draw fn, headline, why, source, confidence)
    (scene_bitcoin, "BITCOIN SINKS TO $42,000",
     "Worst week since 2022; crypto fears spread.",
     "REUTERS", "CONFIRMED"),
    (scene_papua, "PAPUA TOLL RISES TO 62",
     "62 dead, 69 hurt, 11,000 displaced in riots.",
     "REUTERS", "CONFIRMED"),
    (scene_gaza, "THIRD STORM FLOODS GAZA TENTS",
     "11,130 more tents flooded; 103,630 in all.",
     "AL JAZEERA", "CONFIRMED"),
    (scene_kherson, "KHERSON HEAT PLANT DESTROYED",
     "40,500 homes lose heat as plants are hit.",
     "NAFTOGAZ", "CONFIRMED"),
    (scene_bolton, "BOLTON GETS 6 MONTHS IN JAIL",
     "Ex-Trump aide jailed over classified notes.",
     "AP", "CONFIRMED"),
    (scene_sverdlov, "UKRAINE HITS EXPLOSIVES PLANT",
     "Drones strike the Sverdlov plant, Kyiv says.",
     "KYIV INDEPENDENT", "REPORTED"),
    (scene_putin, "PUTIN: LUGANSK UNDER OUR CONTROL",
     "Moscow holds its peace terms; talks offered.",
     "VZ.RU", "REPORTED"),
    (scene_beirut, "GRENADE WOUNDS 3 IN BEIRUT",
     "Protests turn violent on the airport road.",
     "AL JAZEERA", "CONFIRMED"),
    (scene_jobs, "AMERICA SHEDS 6,000 JOBS",
     "Payrolls miss by 96,000; jobless rate 4.0%.",
     "BLS", "CONFIRMED"),
    (scene_rbi, "INDIA HIKES RATES TO 6%",
     "Biggest hike since 2022; inflation tops 6%.",
     "RBI", "CONFIRMED"),
    (scene_cricket, "CRICKET HISTORY AT 20",
     "Youngest to tons in all three formats, aged 20.",
     "ICC", "CONFIRMED"),
    (scene_italy, "ROME MARCHES FOR HEALTH",
     "60 unions march as Rome debates the budget.",
     "REUTERS", "CONFIRMED"),
]

HERO = ("LEAFLETS RAIN ON HAVANA",
        "A Canadian pilot drops freedom leaflets over the capital; Cuba calls it a violation.",
        "REUTERS", "CONFIRMED")


def draw_card(img, d, box, draw_fn, headline, why, source, conf,
              headline_size=19):
    x0, y0, x1, y1 = box
    d.rectangle([x0, y0, x1, y1], outline=INK, width=2)
    pic_h = 64
    # draw the scene once at a fixed 326x72 canvas, then scale it into the
    # picture slot so no shape can spill over the headline below
    tmp = Image.new("RGB", (326, 72), PAPER)
    td = ImageDraw.Draw(tmp)
    draw_fn(td, (0, 0, 326, 72))
    tmp = tmp.resize((x1 - x0 - 2, pic_h), Image.LANCZOS)
    img.paste(tmp, (x0 + 1, y0 + 1))
    d.rectangle([x0 + 1, y0 + 1, x1 - 1, y0 + pic_h], outline=INK, width=1)
    f_head = font(SERIF_B, headline_size)
    lines = wrap(d, headline, f_head, (x1 - x0) - 12)[:2]
    # vertically centre the text block in the space below the picture
    ty = y0 + pic_h + 4 + (2 - len(lines)) * 10
    for ln in lines:
        d.text((x0 + 6, ty), ln, font=f_head, fill=INK)
        ty += headline_size + 3
    f_why = font(SERIF, 13)
    wlines = wrap(d, why, f_why, (x1 - x0) - 12)
    d.text((x0 + 6, ty + 1), wlines[0] if wlines else "", font=f_why, fill=INK)
    f_tag = font(SERIF_B, 12)
    tag = "%s  |  %s" % (source, conf)
    col = NAVY if conf == "CONFIRMED" else (140, 90, 0)
    d.text((x0 + 6, ty + 16), tag, font=f_tag, fill=col)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 14

    # masthead
    d.text((W // 2, 16), "THE WORLD", font=font(SERIF_B, 56), fill=INK,
           anchor="ma")
    d.line([M, 82, W - M, 82], fill=INK, width=3)
    d.line([M, 86, W - M, 86], fill=INK, width=1)
    d.text((W // 2, 92), "SATURDAY 5 DECEMBER 2026",
           font=font(SERIF_B, 24), fill=INK, anchor="ma")

    # date-check band
    band_y, band_h = 124, 24
    d.rectangle([M, band_y, W - M, band_y + band_h], fill=NAVY, outline=INK,
                width=1)
    d.text((W // 2, band_y + 3),
           "DATE CHECK: 13 STORIES  |  13 SCENES  |  EVERY STORY DATED 5 DECEMBER 2026",
           font=font(SERIF_B, 13), fill=(255, 255, 255), anchor="ma")

    # hero
    hx0, hy0, hx1, hy1 = M, 156, W - M, 392
    d.rectangle([hx0, hy0, hx1, hy1], outline=INK, width=3)
    scene_havana(d, (hx0 + 1, hy0 + 1, hx1 - 1, hy0 + 148))
    d.rectangle([hx0 + 1, hy0 + 148, hx1 - 1, hy0 + 149], fill=INK)
    f_h = font(SERIF_B, 30)
    d.text((hx0 + 12, hy0 + 154), HERO[0], font=f_h, fill=INK)
    d.text((hx0 + 12, hy0 + 190), HERO[1], font=font(SERIF, 16), fill=INK)
    d.text((hx0 + 12, hy0 + 212), "REUTERS  |  CONFIRMED",
           font=font(SERIF_B, 14), fill=NAVY)

    # grid: 3 cols x 4 rows
    gx0, gy0 = M, 402
    col_w = (W - 2 * M - 2 * 9) // 3
    row_h = 140
    for i, (fn, head, why, src, conf) in enumerate(SCENES):
        r, c = divmod(i, 3)
        x0 = gx0 + c * (col_w + 9)
        y0 = gy0 + r * (row_h + 9)
        draw_card(img, d, (x0, y0, x0 + col_w, y0 + row_h), fn, head, why,
                  src, conf)

    # footer
    fy = gy0 + 4 * row_h + 3 * 9 + 6
    d.line([M, fy, W - M, fy], fill=INK, width=1)
    d.text((W // 2, fy + 4),
           "THE WORLD  |  5 DECEMBER 2026  |  DRAWN FROM REUTERS, AP, AL JAZEERA, BLS, RBI AND OTHERS",
           font=font(SERIF_B, 11), fill=INK, anchor="ma")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
