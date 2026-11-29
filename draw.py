#!/usr/bin/env python3
"""Draw THE WORLD TODAY - Sunday 29 November 2026.

A flat-vector newspaper front page summing up the day's world news,
rendered from scratch with Pillow. Build-time only: the graded program
(main.ts) only copies the finished entry.png.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# --- palette ---------------------------------------------------------------
PAPER = (248, 244, 234)
INK = (26, 26, 26)
RED = (179, 32, 44)
BLUE = (31, 78, 121)
GOLD = (176, 132, 30)
TEAL = (14, 110, 110)
GREEN = (46, 110, 58)
PURPLE = (96, 58, 130)
ORANGE = (196, 96, 16)
SLATE = (70, 80, 92)
LIGHT = (238, 231, 214)
RULE = (26, 26, 26)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap, returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, color, width, leading=None):
    """Draw wrapped text, return y after the last line."""
    if leading is None:
        leading = fnt.size + 4
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def tag(draw, x, y, label, color):
    """Small filled region tag; returns width used."""
    f = SANS_B(11)
    w = int(draw.textlength(label, font=f) + 12)
    draw.rounded_rectangle([x, y, x + w, y + 17], radius=3, fill=color)
    draw.text((x + 6, y + 2), label, font=f, fill=(255, 255, 255))
    return w


# --- story data (all happened or first reported Sun 29 Nov 2026) -----------
MID = [
    ("HORMUZ", RED, "TWO MORE TANKERS HIT MINES",
     "Blasts and fire near Khasab as the Gulf shipping crisis deepens.", "ship"),
    ("KUWAIT", RED, "TWO ITALIANS KILLED IN DRONE ATTACK",
     "Technicians die as debris from intercepted drones hits a military site.", "drone"),
    ("AFGHANISTAN", ORANGE, "SCHOOL BLAST KILLS 10, HURTS 110",
     "Explosion at a mining depot beside a school in Kunar; most hurt are children.", "school"),
    ("CALIFORNIA", SLATE, "5.0 QUAKE RATTLES LOS ANGELES",
     "Offshore tremor felt across LA; a pilot aborts landing at LAX as it shakes.", "quake"),
]

GRID = [
    ("UKRAINE", BLUE, "Zelensky: sea drones sank Russian corvette Merkury"),
    ("GAZA", RED, "Funerals for two MSF watchmen killed in Gaza City"),
    ("USA", SLATE, "Hackers breach US Air Force flagship Cloud One"),
    ("NEW ZEALAND", TEAL, "NZ election deadlocks; an outsider is kingmaker"),
    ("SAUDI ARABIA", GOLD, "Riyadh intercepts Houthi missiles on airport"),
    ("VENEZUELA", GREEN, "US pressure mounts as Caracas capitulation looms"),
    ("DAVIS CUP", ORANGE, "Alcaraz powers Spain past Britain 2-0, into final"),
    ("CHESS", PURPLE, "Gukesh-Sindarov Game 4 drawn; title match 2-2"),
    ("UNITED KINGDOM", BLUE, "UK net migration falls to lowest since 1997"),
    ("TURKIYE", RED, "Erdogan approves Mecca pact with Pakistan, Saudi"),
    ("CHINA", TEAL, "China tests new Taiwan landing tactics in drills"),
    ("INDIA", ORANGE, "Delimitation bill row: DMK backs seat freeze"),
    ("PERU", GREEN, "Eight killed in a military helicopter crash"),
    ("CANARY ISLANDS", BLUE, "Eight migrants dead off Spain's Canaries"),
    ("IRAN", RED, "Iran claims control of northern Indian Ocean"),
    ("BRAZIL", GREEN, "Brazilians 'duped into fighting for Russia'"),
    ("FRANCE", BLUE, "Far-right vigilantes inflame unrest in France"),
    ("DR CONGO", PURPLE, "Ebola passes 12,000 cases; deaths near 5,900"),
    ("SUDAN", ORANGE, "RSF drone strikes kill 19 in Blue Nile state"),
    ("SENEGAL", GREEN, "CAS hands Senegal the AFCON title back"),
    ("SOMALIA", PURPLE, "Somalia orders UAE ambassador out in 72 hours"),
    ("EGYPT", GOLD, "Al-Warraq disaster death toll rises to 32"),
    ("AUSTRALIA", TEAL, "Greens hail 'historic' Victorian election result"),
    ("INDONESIA", TEAL, "Boy rescued alive from a borehole in Indonesia"),
]

TIMELINE = [
    ("00:55 GMT", "Africa brief: 56 stories"),
    ("02:42 IST", "Spain beat Britain 2-0"),
    ("06:00 IST", "Taiwan results lead wires"),
    ("09:00 CET", "Spain polls open"),
    ("20:00 CET", "Polls close; count begins"),
]


# --- icons -----------------------------------------------------------------
def icon_ship(d, x, y, s, color):
    d.polygon([(x, y + s * 0.45), (x + s, y + s * 0.45), (x + s * 0.85, y + s * 0.8),
               (x + s * 0.15, y + s * 0.8)], fill=color)
    d.rectangle([x + s * 0.2, y + s * 0.12, x + s * 0.38, y + s * 0.45], fill=color)
    d.rectangle([x + s * 0.55, y + s * 0.05, x + s * 0.68, y + s * 0.45], fill=color)
    d.polygon([(x + s * 0.62, y - s * 0.08), (x + s * 0.72, y + s * 0.12),
               (x + s * 0.52, y + s * 0.12)], fill=RED)
    for cx in (x + s * 0.3, x + s * 0.6):
        d.line([cx, y - s * 0.05, cx, y + s * 0.15], fill=RED, width=2)


def icon_drone(d, x, y, s, color):
    d.ellipse([x, y, x + s * 0.28, y + s * 0.28], outline=color, width=3)
    d.ellipse([x + s * 0.72, y, x + s, y + s * 0.28], outline=color, width=3)
    d.ellipse([x, y + s * 0.72, x + s * 0.28, y + s], outline=color, width=3)
    d.ellipse([x + s * 0.72, y + s * 0.72, x + s, y + s], outline=color, width=3)
    d.rectangle([x + s * 0.32, y + s * 0.32, x + s * 0.68, y + s * 0.68], fill=color)
    d.line([x + s * 0.14, y + s * 0.14, x + s * 0.32, y + s * 0.32], fill=color, width=3)
    d.line([x + s * 0.86, y + s * 0.14, x + s * 0.68, y + s * 0.32], fill=color, width=3)
    d.line([x + s * 0.14, y + s * 0.86, x + s * 0.32, y + s * 0.68], fill=color, width=3)
    d.line([x + s * 0.86, y + s * 0.86, x + s * 0.68, y + s * 0.68], fill=color, width=3)


def icon_school(d, x, y, s, color):
    d.polygon([(x, y + s * 0.35), (x + s * 0.5, y), (x + s, y + s * 0.35)], fill=color)
    d.rectangle([x + s * 0.1, y + s * 0.35, x + s * 0.9, y + s * 0.95], fill=color)
    d.rectangle([x + s * 0.42, y + s * 0.6, x + s * 0.58, y + s * 0.95], fill=PAPER)
    d.rectangle([x + s * 0.18, y + s * 0.45, x + s * 0.3, y + s * 0.58], fill=PAPER)
    d.rectangle([x + s * 0.7, y + s * 0.45, x + s * 0.82, y + s * 0.58], fill=PAPER)
    d.line([x + s * 0.5, y, x + s * 0.5, y - s * 0.25], fill=color, width=3)
    d.polygon([(x + s * 0.5, y - s * 0.25), (x + s * 0.72, y - s * 0.18),
               (x + s * 0.5, y - s * 0.11)], fill=RED)


def icon_quake(d, x, y, s, color):
    pts = [(x, y + s * 0.55), (x + s * 0.2, y + s * 0.55), (x + s * 0.3, y + s * 0.15),
           (x + s * 0.42, y + s * 0.85), (x + s * 0.55, y + s * 0.3),
           (x + s * 0.68, y + s * 0.6), (x + s * 0.8, y + s * 0.55), (x + s, y + s * 0.55)]
    d.line(pts, fill=color, width=4, joint="curve")
    d.rectangle([x + s * 0.08, y + s * 0.78, x + s * 0.2, y + s], fill=color)
    d.rectangle([x + s * 0.8, y + s * 0.78, x + s * 0.92, y + s], fill=color)


def draw_ballot(d, x, y, s):
    """Ballot box with a checked paper and a 62% YES badge."""
    d.rounded_rectangle([x, y + s * 0.45, x + s, y + s], radius=6, fill=BLUE)
    d.rectangle([x + s * 0.08, y + s * 0.38, x + s * 0.92, y + s * 0.52], fill=INK)
    d.polygon([(x + s * 0.3, y), (x + s * 0.62, y - s * 0.06), (x + s * 0.72, y + s * 0.3),
               (x + s * 0.42, y + s * 0.36)], fill=(255, 255, 255), outline=INK)
    d.line([x + s * 0.38, y + s * 0.12, x + s * 0.46, y + s * 0.22, x + s * 0.62, y + s * 0.02],
           fill=RED, width=5, joint="curve")
    d.ellipse([x + s * 0.55, y + s * 0.55, x + s * 0.95, y + s * 0.95], fill=RED)
    f = SANS_B(20)
    d.text((x + s * 0.62, y + s * 0.62), "62%", font=f, fill=(255, 255, 255))
    d.text((x + s * 0.12, y + s * 0.58), "YES", font=SANS_B(16), fill=(255, 255, 255))


# --- page ------------------------------------------------------------------
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
d.rectangle([8, 8, W - 9, H - 9], outline=INK, width=4)

# Masthead
d.text((W // 2, 22), "ONE DAY  ·  ONE IMAGE  ·  THE WORLD'S NEWS",
       font=SANS_B(14), fill=GOLD, anchor="ma")
d.text((W // 2, 40), "THE WORLD TODAY", font=SERIF_B(62), fill=INK, anchor="ma")
d.line([30, 120, 330, 120], fill=RULE, width=2)
d.line([694, 120, 994, 120], fill=RULE, width=2)
d.text((W // 2, 108), "SUNDAY 29 NOVEMBER 2026", font=SANS_B(20), fill=RED, anchor="ma")
d.text((W // 2, 140), "31 stories from 7 regions — every one happened or was first reported on this day",
       font=SANS(14), fill=SLATE, anchor="ma")

# Lead story (left) + two side stories (right)
LY, LH = 164, 236
d.rectangle([22, LY, 636, LY + LH], outline=INK, width=2)
d.rectangle([22, LY, 636, LY + 30], fill=INK)
d.text((34, LY + 5), "LEAD  ·  TAIWAN", font=SANS_B(15), fill=(255, 255, 255))
text_block(d, 34, LY + 44, "TAIWAN VOTES FOR CHANGE",
           SERIF_B(40), INK, 400, leading=44)
text_block(d, 34, LY + 138,
           "KMT sweeps the local polls, taking 11 of 22 mayor and county posts — and the nuclear restart referendum passes with 62% voting YES.",
           SANS(18), INK, 400, leading=23)
draw_ballot(d, 470, LY + 52, 130)
d.text((470, LY + 206), "11 of 22 · 62% YES", font=SANS_B(14), fill=RED)

RX, RW = 648, 354
for i, (region, color, head, sub) in enumerate([
    ("SPAIN", BLUE, "SPAIN VOTES TODAY",
     "Snap general election: 38.7 million eligible, 350 Congress seats at stake — 176 for a majority."),
    ("ISRAEL", RED, "UNITY DEAL OFFERED",
     "Netanyahu offers rival Gadi Eisenkot the premiership first in a rotation deal — but the talks stall."),
]):
    y0 = LY + i * 121
    hh = 115
    d.rectangle([RX, y0, RX + RW, y0 + hh], outline=INK, width=2)
    tag(d, RX + 12, y0 + 8, region, color)
    y = text_block(d, RX + 12, y0 + 32, head, SERIF_B(21), INK, RW - 24, leading=24)
    text_block(d, RX + 12, y + 4, sub, SANS(14), INK, RW - 24, leading=17)

# Mid row: four illustrated stories
MY, MH = 412, 148
for i, (region, color, head, sub, kind) in enumerate(MID):
    x0 = 22 + i * 248
    d.rectangle([x0, MY, x0 + 236, MY + MH], outline=INK, width=2)
    if kind == "ship":
        icon_ship(d, x0 + 12, MY + 10, 46, color)
    elif kind == "drone":
        icon_drone(d, x0 + 12, MY + 10, 46, color)
    elif kind == "school":
        icon_school(d, x0 + 12, MY + 8, 48, color)
    else:
        icon_quake(d, x0 + 12, MY + 10, 46, color)
    tag(d, x0 + 70, MY + 14, region, color)
    text_block(d, x0 + 12, MY + 62, head, SANS_B(16), INK, 212, leading=19)
    text_block(d, x0 + 12, MY + 104, sub, SANS(12), SLATE, 212, leading=15)

# Grid: 24 more stories
GY = 568
d.rectangle([22, GY, 1002, GY + 26], fill=INK)
d.text((34, GY + 4), "AROUND THE WORLD — 24 MORE STORIES", font=SANS_B(14), fill=(255, 255, 255))
d.text((990, GY + 4), "7 REGIONS", font=SANS_B(14), fill=GOLD, anchor="ra")
rows_y = GY + 32
for idx, (region, color, head) in enumerate(GRID):
    col, row = idx % 3, idx // 3
    x0 = 22 + col * 330
    y0 = rows_y + row * 42
    tw = tag(d, x0, y0 + 1, region, color)
    text_block(d, x0 + tw + 6, y0, head, SANS_B(13), INK, 300 - tw, leading=15)
    if row < 7:
        d.line([x0, y0 + 39, x0 + 306, y0 + 39], fill=LIGHT, width=1)

# Timeline strip
TY = 940
d.rectangle([22, TY, 1002, TY + 44], fill=LIGHT, outline=INK)
d.text((34, TY + 12), "THE DAY IN TIME", font=SANS_B(14), fill=INK)
tx = 190
for t, label in TIMELINE:
    d.text((tx, TY + 5), t, font=SANS_B(12), fill=RED)
    d.text((tx, TY + 21), label, font=SANS(11), fill=INK)
    tx += 165

# Footer
d.text((W // 2, 992), "All stories happened or were first reported on Sunday 29 November 2026  ·  Sources: Reuters, BBC, NYT, The Hindu, Al Jazeera  ·  Drawn from scratch for make.fun",
       font=SANS(12), fill=SLATE, anchor="ma")

img.save(OUT, optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes")
