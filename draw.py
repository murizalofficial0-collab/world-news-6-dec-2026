#!/usr/bin/env python3
"""Draw the front page: Sunday 6 December 2026 in one image.

Deterministic, no network, no randomness. Uses Pillow only.
Reads nothing but the fonts on this machine and writes entry.png
next to this file, 1024 x 1024, under 1 MiB.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 28

# --- fonts ---------------------------------------------------------------
def font(path, size, bold=False):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

F_MASTHEAD = font(SERIF_BOLD, 54)
F_DATE = font(SANS_BOLD, 20)
F_HEAD_BIG = font(SERIF_BOLD, 30)
F_HEAD_MED = font(SERIF_BOLD, 22)
F_BODY = font(SERIF, 17)
F_SMALL = font(SANS, 15)
F_SMALL_BOLD = font(SANS_BOLD, 15)
F_FOOT = font(SANS, 13)


def wrap(draw, text, fnt, max_width):
    """Wrap text to the given pixel width, returning a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_width, spacing=4):
    """Draw wrapped paragraph, return y after the last line."""
    for line in wrap(draw, text, fnt, max_width):
        draw.text((x, y), line, fill="black", font=fnt)
        y += fnt.size + spacing
    return y


def rule(draw, y, x0=MARGIN, x1=W - MARGIN, width=2):
    draw.line([(x0, y), (x1, y)], fill="black", width=width)


# --- the 25 stories, Sunday 6 December 2026 -----------------------------
LEAD1_HEAD = "Israel kills Hamas military chief in Gaza strike"
LEAD1_BODY = (
    "Nafez Sabih was killed in an overnight strike on Gaza City, "
    "the fifth Hamas commander killed since October 2023, as the "
    "ceasefire strains under renewed fighting."
)
LEAD2_HEAD = "Abu Dhabi talks falter as Russia demands land"
LEAD2_BODY = (
    "Peace talks in Abu Dhabi stalled while Russia pressed its "
    "territorial demands, and more than 160 drones and missiles "
    "hit Ukraine's energy grid."
)
LEAD3_HEAD = "CIA: Putin unlikely to end war this winter"
LEAD3_BODY = (
    "CIA chief John Ratcliffe said Vladimir Putin is unlikely to "
    "end the war in Ukraine this winter, despite the push for a deal."
)

MORE = [
    "Eisenkot sets 23:59 deadline for coalition talks",
    "Houthis threaten Riyadh towers and Aramco sites",
    "UNRWA: over 1m confined to 30% of Gaza; ISF to send 500 troops",
    "Iran hints at a shift in its nuclear doctrine",
    "Two more Hamas operatives killed in Gaza",
    "France to halve Russian visas in 2027",
    "India and Israel resume free-trade talks",
    "Iran 'to lose all oil revenue', analysts warn",
    "Gambia vote closes after tense polling day",
    "Alex Dunne becomes first Irish F2 champion",
    "Abu Dhabi GP finale today: Hadjar on pole, Antonelli champion",
    "Trump pardons jazz legend Billie Holiday",
    "ICC witness speaks on Duterte and Davao police",
    "Gaia maps two billion stars in new survey",
    "Georgescu placed under house arrest",
    "Senegal visit puts Bargny in the spotlight",
    "Papua toll reaches 62 after disaster",
    "Three migrants die crossing the Channel",
    "Shark attack kills swimmer in New South Wales",
    "Australia under-16 ban hits 1.5m accounts",
    "Ecuador floods displace thousands",
    "Madagascar warrant for Rajoelina over five Boeing 777s to Iran",
]

# --- drawing -------------------------------------------------------------
img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)

# Masthead
title = "THE WORLD IN ONE DAY"
tw = d.textlength(title, font=F_MASTHEAD)
d.text(((W - tw) / 2, 18), title, fill="black", font=F_MASTHEAD)
rule(d, 86, width=3)
date_line = "SUNDAY  —  6 DECEMBER 2026  •  25 STORIES"
dw = d.textlength(date_line, font=F_DATE)
d.text(((W - dw) / 2, 96), date_line, fill="black", font=F_DATE)
rule(d, 126, width=1)

# Lead story 1, with a drawn illustration on the right
y = 140
y = para(d, MARGIN, y, LEAD1_HEAD, F_HEAD_BIG, 600, spacing=2)
y = para(d, MARGIN, y + 4, LEAD1_BODY, F_BODY, 600)
# illustration: sun over a skyline
ix0, iy0, ix1, iy1 = 668, 140, W - MARGIN, 296
d.rectangle([ix0, iy0, ix1, iy1], outline="black", width=2)
d.rectangle([ix0, iy0, ix1, iy0 + 90], fill="#dfe9f2")
d.ellipse([ix1 - 78, iy0 + 16, ix1 - 28, iy0 + 66], fill="#e8a33d")
ground = iy1 - 18
for bx, bh in [(ix0 + 14, 70), (ix0 + 62, 100), (ix0 + 110, 82), (ix0 + 158, 112)]:
    d.rectangle([bx, ground - bh, bx + 38, ground], fill="#5a6b7d")
    for wy in range(ground - bh + 10, ground - 8, 18):
        for wx in (bx + 8, bx + 22):
            d.rectangle([wx, wy, wx + 6, wy + 8], fill="#dfe9f2")
d.rectangle([ix0, ground, ix1, iy1], fill="#7d8fa3")
d.rectangle([ix0, iy0, ix0 + 108, iy0 + 26], fill="black")
d.text((ix0 + 8, iy0 + 4), "GAZA CITY", fill="white", font=F_SMALL_BOLD)

# Two second leads, side by side
rule(d, 312, width=1)
y = 326
col_w = (W - 2 * MARGIN - 24) // 2
y2 = para(d, MARGIN, y, LEAD2_HEAD, F_HEAD_MED, col_w, spacing=2)
y2 = para(d, MARGIN, y2 + 2, LEAD2_BODY, F_BODY, col_w)
y3 = para(d, MARGIN + col_w + 24, y, LEAD3_HEAD, F_HEAD_MED, col_w, spacing=2)
y3 = para(d, MARGIN + col_w + 24, y3 + 2, LEAD3_BODY, F_BODY, col_w)
y = max(y2, y3) + 10

# The other 22 stories, two columns
rule(d, y, width=2)
y += 12
d.text((MARGIN, y), "MORE FROM THE DAY", fill="black", font=F_SMALL_BOLD)
y += 28
col_h = 0
for i, head in enumerate(MORE):
    col = 0 if i < 11 else 1
    row = i if i < 11 else i - 11
    x = MARGIN if col == 0 else MARGIN + col_w + 24
    yy = y + row * 44
    d.text((x, yy), f"{i + 4:2d}.", fill="black", font=F_SMALL_BOLD)
    lines = wrap(d, head, F_SMALL, col_w - 34)
    ly = yy
    for line in lines[:2]:
        d.text((x + 34, ly), line, fill="black", font=F_SMALL)
        ly += 19
    col_h = max(col_h, ly)
y = col_h + 14

# Footer
rule(d, H - 38, width=1)
foot = "Sources: BBC, Reuters, AP, Al Jazeera  •  Drawn with Pillow, no network"
d.text((MARGIN, H - 30), foot, fill="black", font=F_FOOT)
tail = "25 STORIES"
tw = d.textlength(tail, font=F_SMALL_BOLD)
d.text((W - MARGIN - tw, H - 30), tail, fill="black", font=F_SMALL_BOLD)

img.save("entry.png", format="PNG")
print("Wrote entry.png", img.size)
