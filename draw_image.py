#!/usr/bin/env python3
"""Draw the news-image-20261128 entry: one 1024x1024 PNG summing up the
world news of Saturday 28 November 2026.

Everything is drawn programmatically with Pillow (no external images, no
network, no AI-generated pixels), so every word is crisp and legible.
Facts were checked against Reuters, The Times of Israel / Jerusalem Post /
CNN, The Guardian, NDTV and Adobe Analytics reporting dated 28 Nov 2026
(see SOURCES.md in the handoff, and the footer of the image itself).

Layout (1024 x 1024, newspaper front page):
  masthead + date -> hero (Israel unity deal, drawn Knesset scene)
  -> 2x3 grid of stories -> ALSO TODAY strip -> sources footer
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (25, 23, 19)
INK_SOFT = (74, 68, 60)
RED = (166, 30, 34)
BLUE = (31, 78, 121)
TEAL = (15, 118, 110)
AMBER = (180, 83, 9)
SLATE = (71, 85, 105)
GREEN = (22, 101, 52)
BROWN = (124, 45, 18)
RULE = (25, 23, 19)

F_SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
F_SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, f, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


def hline(d, x0, x1, y, w=2, fill=RULE):
    d.line([(x0, y), (x1, y)], fill=fill, width=w)


# ---------------------------------------------------------------- hero scene
def hero_scene(d, x0, y0, w, h):
    """Flat dusk scene: Jerusalem skyline with the Knesset dome."""
    # sky gradient: deep blue -> warm horizon
    top = (22, 50, 79)
    mid = (44, 93, 138)
    bot = (232, 163, 76)
    for yy in range(h):
        t = yy / h
        if t < 0.55:
            k = t / 0.55
            c = tuple(int(top[i] + (mid[i] - top[i]) * k) for i in range(3))
        else:
            k = (t - 0.55) / 0.45
            c = tuple(int(mid[i] + (bot[i] - mid[i]) * k) for i in range(3))
        d.line([(x0, y0 + yy), (x0 + w, y0 + yy)], fill=c)
    # sun, low and pale
    sx, sy, sr = x0 + int(w * 0.72), y0 + int(h * 0.52), 34
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(250, 214, 140))
    d.ellipse([sx - sr - 10, sy - sr - 10, sx + sr + 10, sy + sr + 10],
              outline=(250, 214, 140, 90), width=3)
    # clouds
    for cx, cy, cw in [(x0 + 60, y0 + 46, 120), (x0 + 330, y0 + 26, 150)]:
        d.ellipse([cx, cy, cx + cw, cy + 26], fill=(255, 255, 255))
        d.ellipse([cx + 26, cy - 12, cx + cw - 20, cy + 16], fill=(255, 255, 255))
    # far skyline (dark silhouettes)
    base = y0 + h
    dark = (24, 34, 48)
    buildings = [(0, 0.78, 70, 0.22), (70, 0.82, 46, 0.18), (116, 0.74, 60, 0.26),
                 (430, 0.80, 52, 0.20), (482, 0.76, 64, 0.24), (546, 0.84, 30, 0.16)]
    for bx, by, bw, bh in buildings:
        d.rectangle([x0 + bx, y0 + h * by, x0 + bx + bw, base], fill=dark)
    # Knesset: base block + drum + dome, centre-left
    kx = x0 + 176
    kw = 220
    d.rectangle([kx, y0 + h * 0.66, kx + kw, base], fill=(30, 42, 58))
    # columns
    for i in range(7):
        cx0 = kx + 14 + i * 29
        d.rectangle([cx0, y0 + h * 0.70, cx0 + 12, base], fill=(52, 68, 88))
    # drum + dome (dome bottom meets the roofline at 0.66h)
    d.rectangle([kx + 62, y0 + h * 0.60, kx + 158, y0 + h * 0.68], fill=(30, 42, 58))
    d.pieslice([kx + 62, y0 + h * 0.47, kx + 158, y0 + h * 0.85],
               180, 360, fill=(214, 178, 94))
    d.rectangle([kx + 106, y0 + h * 0.44, kx + 114, y0 + h * 0.48], fill=(214, 178, 94))
    # flag pole + flag on the dome
    d.line([(kx + 110, y0 + h * 0.47), (kx + 110, y0 + h * 0.33)], fill=(240, 240, 240), width=3)
    d.polygon([(kx + 110, y0 + h * 0.33), (kx + 140, y0 + h * 0.355),
               (kx + 110, y0 + h * 0.38)], fill=(255, 255, 255))
    d.line([(kx + 110, y0 + h * 0.355), (kx + 138, y0 + h * 0.355)],
           fill=(0, 56, 184), width=2)
    # lit windows on the Knesset block
    for wy in (0.72, 0.80, 0.88):
        for wx in range(6):
            if (wx + int(wy * 10)) % 3:
                d.rectangle([kx + 22 + wx * 30, y0 + h * wy,
                             kx + 30 + wx * 30, y0 + h * wy + 8],
                            fill=(250, 200, 110))
    # foreground rooftops + cypress trees
    d.rectangle([x0, base - 26, x0 + w, base], fill=(16, 22, 32))
    for tx in (x0 + 24, x0 + 520, x0 + 556):
        d.polygon([(tx, base - 26), (tx - 12, base - 78), (tx + 12, base - 78)],
                  fill=(14, 26, 20))
        d.rectangle([tx - 3, base - 78, tx + 3, base - 26], fill=(14, 26, 20))


# ---------------------------------------------------------------- icons
def icon_bag(d, x, y, s, fg):
    d.rounded_rectangle([x + s * 0.22, y + s * 0.34, x + s * 0.78, y + s * 0.86],
                        radius=8, fill=fg)
    d.arc([x + s * 0.32, y + s * 0.12, x + s * 0.68, y + s * 0.48],
          180, 360, fill=fg, width=7)


def icon_storm(d, x, y, s, fg):
    d.ellipse([x + s * 0.14, y + s * 0.30, x + s * 0.48, y + s * 0.58], fill=fg)
    d.ellipse([x + s * 0.38, y + s * 0.20, x + s * 0.72, y + s * 0.50], fill=fg)
    d.ellipse([x + s * 0.58, y + s * 0.32, x + s * 0.86, y + s * 0.58], fill=fg)
    d.rectangle([x + s * 0.14, y + s * 0.48, x + s * 0.86, y + s * 0.58], fill=fg)
    d.polygon([(x + s * 0.52, y + s * 0.56), (x + s * 0.34, y + s * 0.86),
               (x + s * 0.50, y + s * 0.86), (x + s * 0.42, y + s * 0.98),
               (x + s * 0.64, y + s * 0.66), (x + s * 0.48, y + s * 0.66)],
              fill=fg)


def icon_chart_down(d, x, y, s, fg):
    d.line([(x + s * 0.14, y + s * 0.84), (x + s * 0.14, y + s * 0.16)], fill=fg, width=5)
    d.line([(x + s * 0.14, y + s * 0.84), (x + s * 0.88, y + s * 0.84)], fill=fg, width=5)
    pts = [(x + s * 0.20, y + s * 0.30), (x + s * 0.40, y + s * 0.44),
           (x + s * 0.55, y + s * 0.38), (x + s * 0.78, y + s * 0.66)]
    d.line(pts, fill=fg, width=6, joint="curve")
    d.polygon([(x + s * 0.78, y + s * 0.66), (x + s * 0.62, y + s * 0.62),
               (x + s * 0.74, y + s * 0.48)], fill=fg)


def icon_school(d, x, y, s, fg):
    d.polygon([(x + s * 0.10, y + s * 0.46), (x + s * 0.50, y + s * 0.14),
               (x + s * 0.90, y + s * 0.46)], fill=fg)
    d.rectangle([x + s * 0.18, y + s * 0.46, x + s * 0.82, y + s * 0.86], fill=fg)
    d.rectangle([x + s * 0.43, y + s * 0.62, x + s * 0.57, y + s * 0.86],
                fill=PAPER)
    d.rectangle([x + s * 0.26, y + s * 0.54, x + s * 0.36, y + s * 0.64],
                fill=PAPER)
    d.rectangle([x + s * 0.64, y + s * 0.54, x + s * 0.74, y + s * 0.64],
                fill=PAPER)


def icon_blast(d, x, y, s, fg):
    cx, cy = x + s * 0.5, y + s * 0.52
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        r = s * 0.36 if i % 2 == 0 else s * 0.16
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=fg)
    d.ellipse([cx - s * 0.07, cy - s * 0.07, cx + s * 0.07, cy + s * 0.07],
              fill=PAPER)


def icon_trophy(d, x, y, s, fg):
    d.polygon([(x + s * 0.24, y + s * 0.16), (x + s * 0.76, y + s * 0.16),
               (x + s * 0.70, y + s * 0.52), (x + s * 0.30, y + s * 0.52)], fill=fg)
    d.arc([x + s * 0.10, y + s * 0.18, x + s * 0.30, y + s * 0.48], 90, 270,
          fill=fg, width=7)
    d.arc([x + s * 0.70, y + s * 0.18, x + s * 0.90, y + s * 0.48], 270, 90,
          fill=fg, width=7)
    d.rectangle([x + s * 0.46, y + s * 0.52, x + s * 0.54, y + s * 0.70], fill=fg)
    d.rectangle([x + s * 0.34, y + s * 0.70, x + s * 0.66, y + s * 0.82], fill=fg)


ICONS = {"bag": icon_bag, "storm": icon_storm, "chart": icon_chart_down,
         "school": icon_school, "blast": icon_blast, "trophy": icon_trophy}

# ---------------------------------------------------------------- page
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
# outer frame
d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=4)

# ---- masthead
cx = W // 2
f_mast = font(F_SERIF_B, 66)
t = "THE WORLD TODAY"
d.text((cx - d.textlength(t, font=f_mast) / 2, 26), t, font=f_mast, fill=INK)
hline(d, 28, W - 28, 108, 3)
f_date = font(F_SANS_B, 31)
dt = "SATURDAY, 28 NOVEMBER 2026"
dw = d.textlength(dt, font=f_date)
d.text((cx - dw / 2, 118), dt, font=f_date, fill=RED)
hline(d, 28, W - 28, 162, 2)

# ---- hero
HY, HH = 178, 300
HX0, HW = 28, 560
hero_scene(d, HX0, HY, HW, HH)
TX = HX0 + HW + 22
TW = W - 28 - TX
f_kick = font(F_SANS_B, 20)
d.text((TX, HY + 6), "ISRAEL  •  UNITY DEAL", font=f_kick, fill=RED)
f_hero = font(F_SERIF_B, 40)
lines = wrap(d, "Netanyahu offers rival first turn as PM", f_hero, TW)
y = draw_lines(d, lines, TX, HY + 38, f_hero, INK, 46)
hline(d, TX, TX + TW, y + 10, 2)
f_body = font(F_SANS, 20)
blines = wrap(d, "Caretaker PM says he will serve second in a rotation "
                 "led first by Gadi Eisenkot. Talks resume Sunday morning.",
              f_body, TW)
draw_lines(d, blines, TX, y + 22, f_body, INK_SOFT, 26)
hline(d, 28, W - 28, HY + HH + 16, 2)

# ---- story grid (2 cols x 3 rows)
tiles = [
    ("UNITED STATES  •  ECONOMY", "Black Friday online sales hit record $13.1bn",
     "Online spending up 11% — Adobe", "bag", AMBER),
    ("UNITED STATES  •  WEATHER", "Storm leaves 400,000 without power",
     "Storm cuts power; Pennsylvania worst hit", "storm", SLATE),
    ("MARKETS  •  CRYPTO", "Trump-backed token halves overnight",
     "World Liberty token falls about 50%", "chart", RED),
    ("MYANMAR  •  CONFLICT", "Airstrike on village school kills at least 30",
     "Children among the dead, opposition says", "school", BROWN),
    ("AFGHANISTAN  •  BLAST", "Blast beside school kills 10 pupils",
     "About 110 wounded, officials say", "blast", (176, 106, 12)),
    ("SPORT  •  DAVIS CUP", "Italy reach the Davis Cup final",
     "Beat Czechia 2–1 in Bologna", "trophy", GREEN),
]
GY = HY + HH + 34
TW2 = (W - 56 - 20) // 2
TH = 108
f_tkick = font(F_SANS_B, 15)
f_thead = font(F_SANS_B, 23)
f_tfact = font(F_SANS, 17)
for i, (kick, head, fact, icon, col) in enumerate(tiles):
    col_i, row_i = i % 2, i // 2
    x0 = 28 + col_i * (TW2 + 20)
    y0 = GY + row_i * (TH + 14)
    d.rounded_rectangle([x0, y0, x0 + 92, y0 + 92], radius=10, fill=col)
    ICONS[icon](d, x0 + 6, y0 + 6, 80, (255, 255, 255))
    tx = x0 + 106
    tw = TW2 - 106
    d.text((tx, y0 + 2), kick, font=f_tkick, fill=col)
    hl = wrap(d, head, f_thead, tw)
    yy = draw_lines(d, hl, tx, y0 + 24, f_thead, INK, 27)
    fl = wrap(d, fact, f_tfact, tw)
    draw_lines(d, fl, tx, yy + 2, f_tfact, INK_SOFT, 21)

# ---- also today
AY = GY + 3 * TH + 2 * 14 + 12
hline(d, 28, W - 28, AY, 2)
f_also = font(F_SANS_B, 19)
d.text((28, AY + 10), "ALSO TODAY", font=f_also, fill=RED)
f_item = font(F_SANS, 19)
items = ("Eight dead on a migrant boat off the Canary Islands  •  "
         "Costa Rica bars UN rapporteur Albanese  •  "
         "Putin unveils a new nuclear submarine  •  "
         "Brentford thrash Manchester United 4–0")
ilines = wrap(d, items, f_item, W - 56)
draw_lines(d, ilines, 28, AY + 38, f_item, INK, 26)

# ---- footer
hline(d, 28, W - 28, H - 46, 1, fill=INK_SOFT)
f_foot = font(F_SANS, 15)
ft = "Sources: Reuters, The Times of Israel, The Guardian, Adobe Analytics  •  All events of 28 November 2026"
d.text(((W - d.textlength(ft, font=f_foot)) / 2, H - 36), ft,
       font=f_foot, fill=INK_SOFT)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
import os
print("bytes:", os.path.getsize("entry.png"))
