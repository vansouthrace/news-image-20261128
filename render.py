#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news poster (1024x1024 PNG).

Stories (all reported on Saturday 28 November 2026, cross-checked across
AP / Reuters / One Turn / Horizon news round-ups):
 1. Afghanistan - depot blast beside a school in Kunar kills 7 pupils.
 2. Ukraine    - Russia claims 1,246 Ukrainian drones shot down overnight.
 3. Taiwan     - local elections + nuclear referendum, China sends warplanes.
 4. Australia  - Labor loses Victoria after 12 years; Jess Wilson to lead.
 5. Kenya      - cult leader Paul Mackenzie guilty of 123 deaths.
 6. Saudi Arabia - Houthi cruise missile intercepted over Riyadh.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (15, 42, 74)
GOLD = (212, 175, 55)
INK = (24, 28, 36)
MUTED = (74, 82, 96)
PANEL = (255, 255, 255)
PAGE = (238, 240, 244)

f_date = ImageFont.truetype(BOLD, 52)
f_kicker = ImageFont.truetype(BOLD, 27)
f_sub = ImageFont.truetype(REG, 25)
f_tag = ImageFont.truetype(BOLD, 23)
f_head = ImageFont.truetype(BOLD, 29)
f_body = ImageFont.truetype(REG, 20)
f_foot = ImageFont.truetype(BOLD, 21)


def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def starburst(d, cx, cy, r1, r2, n, fill):
    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


# ---------- illustration helpers (each draws inside a ~150x150 box) ----------
def draw_school(d, x, y):
    # school building with an explosion burst above it
    d.rectangle([x + 18, y + 78, x + 132, y + 138], fill=(176, 120, 70))
    d.polygon([(x + 10, y + 80), (x + 75, y + 48), (x + 140, y + 80)],
              fill=(120, 60, 40))
    d.rectangle([x + 64, y + 102, x + 86, y + 138], fill=(70, 45, 30))
    for wx in (30, 100):
        d.rectangle([x + wx, y + 92, x + wx + 20, y + 110],
                    fill=(190, 225, 245), outline=(70, 45, 30), width=2)
    starburst(d, x + 75, y + 34, 34, 14, 10, (245, 130, 30))
    starburst(d, x + 75, y + 34, 20, 8, 8, (255, 205, 60))


def draw_drones(d, x, y):
    d.rectangle([x + 8, y + 8, x + 142, y + 142], fill=(28, 48, 84))
    for ox, oy, s in ((48, 48, 1.15), (108, 72, 0.95), (72, 108, 0.8)):
        cx, cy = x + ox, y + oy
        r = 13 * s
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(225, 230, 240))
        d.ellipse([cx - 5 * s, cy - 5 * s, cx + 5 * s, cy + 5 * s],
                  fill=(245, 130, 30))
        for dx in (-1, 1):
            d.line([cx + dx * r, cy, cx + dx * (r + 14 * s), cy],
                   fill=(225, 230, 240), width=4)
    d.arc([x + 22, y + 96, x + 128, y + 160], 200, 340,
          fill=(255, 205, 60), width=5)


def draw_ballot(d, x, y):
    d.rectangle([x + 28, y + 62, x + 122, y + 138], fill=(26, 95, 180))
    d.rectangle([x + 28, y + 62, x + 122, y + 82], fill=(18, 70, 135))
    d.rectangle([x + 58, y + 68, x + 92, y + 76], fill=(255, 255, 255))
    d.polygon([(x + 52, y + 62), (x + 66, y + 26), (x + 104, y + 34),
               (x + 92, y + 62)], fill=(255, 255, 255),
              outline=(120, 130, 145))
    d.line([x + 66, y + 48, x + 76, y + 58, x + 96, y + 34],
           fill=(34, 160, 90), width=6)
    d.rectangle([x + 28, y + 138, x + 122, y + 146], fill=(18, 70, 135))


def draw_parliament(d, x, y):
    d.rectangle([x + 18, y + 92, x + 132, y + 138], fill=(106, 63, 181))
    d.pieslice([x + 50, y + 48, x + 100, y + 98], 180, 360, fill=(106, 63, 181))
    d.rectangle([x + 72, y + 30, x + 78, y + 52], fill=(106, 63, 181))
    d.ellipse([x + 69, y + 24, x + 81, y + 36], fill=(212, 175, 55))
    for cx in (34, 62, 90, 118):
        d.rectangle([x + cx - 4, y + 100, x + cx + 4, y + 138],
                    fill=(255, 255, 255))
    d.line([x + 18, y + 96, x + 58, y + 130, x + 96, y + 84],
           fill=(34, 160, 90), width=7)


def draw_court(d, x, y):
    d.polygon([(x + 10, y + 62), (x + 75, y + 26), (x + 140, y + 62)],
              fill=(90, 58, 20))
    d.rectangle([x + 14, y + 62, x + 136, y + 70], fill=(120, 80, 40))
    for cx in (30, 60, 90, 120):
        d.rectangle([x + cx - 6, y + 70, x + cx + 6, y + 118],
                    fill=(235, 228, 215), outline=(150, 140, 125), width=2)
    d.rectangle([x + 14, y + 118, x + 136, y + 128], fill=(120, 80, 40))
    d.rectangle([x + 8, y + 128, x + 142, y + 138], fill=(90, 58, 20))
    # gavel
    d.rectangle([x + 96, y + 96, x + 138, y + 108], fill=(70, 45, 25),
                outline=(40, 25, 12), width=2)
    d.line([x + 117, y + 108, x + 132, y + 132], fill=(70, 45, 25), width=5)


def draw_missile(d, x, y):
    d.rectangle([x + 8, y + 8, x + 142, y + 142], fill=(55, 71, 79))
    for bx, bw, bh in ((18, 22, 96), (48, 18, 116), (74, 26, 84), (108, 20, 108)):
        d.rectangle([x + bx, y + 142 - bh, x + bx + bw, y + 142],
                    fill=(38, 50, 56))
        for wy in range(y + 146 - bh, y + 138, 16):
            d.rectangle([x + bx + 5, wy, x + bx + bw - 5, wy + 7],
                        fill=(255, 205, 60))
    starburst(d, x + 100, y + 42, 26, 11, 9, (245, 130, 30))
    starburst(d, x + 100, y + 42, 14, 6, 7, (255, 205, 60))
    d.line([x + 30, y + 88, x + 88, y + 50], fill=(255, 255, 255), width=4)
    d.polygon([(x + 88, y + 50), (x + 76, y + 50), (x + 82, y + 62)],
              fill=(255, 255, 255))


STORIES = [
    ("AFGHANISTAN", (179, 38, 30), draw_school,
     "Blast beside school kills 7 pupils",
     "Depot blast in Kunar wounds about 100; the toll may rise."),
    ("UKRAINE", (26, 95, 180), draw_drones,
     "Russia claims record drone shoot-down",
     "Moscow claims a record; Kyiv offers a Black Sea ceasefire."),
    ("TAIWAN", (14, 122, 107), draw_ballot,
     "Taiwan votes as China sends warplanes",
     "Local elections and a nuclear vote; 33 jets near the island."),
    ("AUSTRALIA", (106, 63, 181), draw_parliament,
     "Labor loses Victoria after 12 years",
     "Jess Wilson to become the state's first elected woman premier."),
    ("KENYA", (138, 90, 32), draw_court,
     "Doomsday cult leader guilty of 123 deaths",
     "Paul Mackenzie convicted over the Shakahola cult."),
    ("SAUDI ARABIA", (55, 71, 79), draw_missile,
     "Houthi missile shot down over Riyadh",
     "Third weapon fired at the kingdom in 72 hours."),
]


def main():
    img = Image.new("RGB", (W, H), PAGE)
    d = ImageDraw.Draw(img)

    # ---- header ----
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 154], fill=GOLD)
    d.text((24, 16), "THE WORLD IN ONE IMAGE", font=f_kicker, fill=GOLD)
    d.text((24, 48), "SATURDAY, 28 NOVEMBER 2026", font=f_date, fill=(255, 255, 255))
    d.text((24, 118), "Six stories that defined the day",
           font=f_sub, fill=(190, 205, 225))

    # ---- story grid: 2 cols x 3 rows ----
    gx, gy = 24, 174
    pw, ph, gap = 478, 257, 20
    for i, (tag, color, art, head, body) in enumerate(STORIES):
        x = gx + (i % 2) * (pw + gap)
        y = gy + (i // 2) * (ph + gap)
        d.rounded_rectangle([x, y, x + pw, y + ph], radius=14, fill=PANEL,
                            outline=(205, 210, 218), width=2)
        d.rounded_rectangle([x, y, x + pw, y + 38], radius=14, fill=color)
        d.rectangle([x, y + 24, x + pw, y + 38], fill=color)
        d.text((x + 14, y + 7), tag, font=f_tag, fill=(255, 255, 255))
        art(d, x + 12, y + 62)
        tx = x + 172
        lines = wrap(d, head, f_head, pw - 172 - 16)
        ly = y + 48
        for ln in lines:
            d.text((tx, ly), ln, font=f_head, fill=INK)
            ly += 36
        ly += 6
        for ln in wrap(d, body, f_body, pw - 172 - 16):
            d.text((tx, ly), ln, font=f_body, fill=MUTED)
            ly += 26

    # ---- footer ----
    d.rectangle([0, H - 46, W, H], fill=NAVY)
    d.text((24, H - 36),
           "ALSO: Spain votes Sunday  ·  Germany passes a record €556bn budget",
           font=f_foot, fill=(255, 255, 255))

    img.save(OUT, optimize=True)
    print("saved", OUT, img.size)


if __name__ == "__main__":
    main()
