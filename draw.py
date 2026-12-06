#!/usr/bin/env python3
"""Draw the front page for make.fun bounty news-image-20261206.

Deterministic: no network, no randomness, no timestamps in the output.
Produces entry.png (1024x1024, PNG) from the verified 6 December 2026
story list in NEWS.md. Run: python3 draw.py
"""
import hashlib
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 247, 239)
INK = (20, 24, 38)
NAVY = (14, 30, 58)
RED = (180, 35, 24)
BLUE = (29, 78, 216)
GREY = (90, 96, 110)
LINE = (216, 210, 196)
PANEL = (255, 255, 255)

F_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_scene_gaza(d, x, y, w, h):
    # Night sky, apartment tower, explosion, street below.
    d.rectangle([x, y, x + w, y + h], fill=(16, 32, 66))
    for i in range(24):  # stars
        sx = x + 12 + (i * 47) % (w - 24)
        sy = y + 8 + (i * 29) % 26
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(220, 225, 240))
    # city skyline
    base = y + h - 26
    for bx, bw, bh in [(0, 40, 40), (48, 32, 58), (88, 36, 34), (132, 30, 50),
                       (170, 38, 42), (216, 34, 60), (258, 44, 46)]:
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(10, 18, 38))
        for wy in range(base - bh + 8, base - 6, 12):
            for wx in range(bx + 8, bx + bw - 6, 14):
                d.rectangle([x + wx, wy, x + wx + 4, wy + 5], fill=(255, 214, 110))
    # Al-Quds tower, lit windows
    d.rectangle([x + 130, y + 30, x + 180, base], fill=(52, 58, 74))
    for wy in range(y + 38, base - 8, 12):
        for wx in range(x + 136, x + 176, 12):
            d.rectangle([wx, wy, wx + 6, wy + 6], fill=(255, 220, 130))
    # explosion at the tower
    for rr, col in [(28, (255, 140, 40)), (18, (255, 200, 80)), (10, (255, 240, 170))]:
        cx, cy = x + 155, y + 44
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=col)
    # street
    d.rectangle([x, base, x + w, y + h], fill=(38, 44, 56))
    d.line([x, base + 12, x + w, base + 12], fill=(255, 214, 110), width=2)


def draw_scene_talks(d, x, y, w, h):
    # Desert, Abu Dhabi skyline, negotiation table with three flags.
    d.rectangle([x, y, x + w, y + h], fill=(233, 214, 178))
    d.rectangle([x, y, x + w, y + 52], fill=(245, 222, 160))
    # skyline towers
    for bx, bw, bh in [(0, 34, 44), (40, 26, 62), (72, 30, 38), (250, 32, 56), (288, 26, 40)]:
        d.rectangle([x + bx, y + 52 - bh + 18, x + bx + bw, y + 52 + 18], fill=(150, 108, 66))
    d.rectangle([x, y + 52, x + w, y + h], fill=(196, 158, 110))
    # table
    d.rectangle([x + 40, y + 78, x + w - 40, y + 92], fill=(90, 66, 44))
    d.rectangle([x + 52, y + 92, x + 62, y + h - 8], fill=(70, 50, 34))
    d.rectangle([x + w - 62, y + 92, x + w - 52, y + h - 8], fill=(70, 50, 34))
    # three flags on the table: blue-yellow, white-blue-red, stars-stripes
    for i, cols in enumerate([[(29, 78, 216), (255, 214, 0)],
                             [(255, 255, 255), (0, 60, 180), (200, 30, 30)],
                             [(180, 35, 24), (255, 255, 255), (30, 60, 140)]]):
        fx = x + 66 + i * 62
        d.line([fx + 14, y + 44, fx + 14, y + 78], fill=(60, 44, 30), width=3)
        for j, col in enumerate(cols):
            d.rectangle([fx + 14, y + 46 + j * 8, fx + 44, y + 52 + j * 8], fill=col)


def draw_scene_winter(d, x, y, w, h):
    # Snow, pine trees, Kremlin-style towers, grey winter sky.
    d.rectangle([x, y, x + w, y + h], fill=(196, 208, 224))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(245, 248, 252))
    # towers
    for bx, bw, bh in [(24, 44, 66), (84, 36, 82), (220, 40, 70), (272, 30, 58)]:
        d.rectangle([x + bx, y + h - 30 - bh, x + bx + bw, y + h - 30], fill=(120, 40, 40))
        d.polygon([(x + bx - 4, y + h - 30 - bh), (x + bx + bw + 4, y + h - 30 - bh),
                   (x + bx + bw // 2, y + h - 30 - bh - 22)], fill=(40, 60, 90))
    # pines
    for px in [150, 190]:
        d.polygon([(x + px, y + 34), (x + px + 14, y + 66), (x + px - 14, y + 66)], fill=(30, 80, 50))
        d.polygon([(x + px, y + 52), (x + px + 18, y + h - 32), (x + px - 18, y + h - 32)], fill=(24, 68, 44))
        d.rectangle([x + px - 3, y + h - 32, x + px + 3, y + h - 30], fill=(90, 66, 44))
    # falling snow
    for i in range(30):
        sx = x + 10 + (i * 53) % (w - 20)
        sy = y + 10 + (i * 37) % (h - 40)
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))


HEROES = [
    ("GAZA  —  WAR", "Israel kills Hamas chief Nafez Sabih",
     "Overnight Gaza City strike; fifth commander since Oct 2023.",
     draw_scene_gaza),
    ("ABU DHABI  —  TALKS", "Peace talks falter over territory",
     "Russia demands land; 160+ drones hit Ukraine energy.",
     draw_scene_talks),
    ("UKRAINE  —  WINTER", "CIA: Putin won't end war this winter",
     "Spring opening for talks if gains fail, Ratcliffe says.",
     draw_scene_winter),
]

# (headline, fact) — every item verified from BBC / Reuters / AP / RFE/RL /
# Al Jazeera / Sky Sports / Formula 1 / IANS and Dec 6 daily briefs.
ITEMS = [
    ("Eisenkot's deadline day", "23:59 to form a government to oust Netanyahu."),
    ("Houthis threaten Riyadh towers", "Al-Faisaliah and Aramco HQ named if Sanaa hit."),
    ("1m confined to 30% of Gaza", "UNRWA: stabilisation force to send 500 troops."),
    ("Iran hints nuclear doctrine shift", "Araghchi warns of a perilous moment."),
    ("Two more Hamas men killed", "Khan Yunis and Gaza City, IDF and Shin Bet say."),
    ("France halves Russian visas", "Tourist visas cut in 2027, Barrot announces."),
    ("India-Israel resume FTA talks", "Tariffs, market access and services in Jerusalem."),
    ("Iran 'to lose all oil revenue'", "CIA: sanctions and blockade to end it by year-end."),
    ("Gambia vote closes", "Results awaited; Barrow seeks a third term."),
    ("Dunne wins first Irish F2 title", "Abu Dhabi finale; Tsolov crashes on lap one."),
    ("Abu Dhabi GP finale today", "Hadjar on pole; Antonelli already champion."),
    ("Trump pardons Billie Holiday", "Posthumous pardon for the jazz icon."),
    ("Witness: Duterte ran Davao police", "ICC told he controlled police amid killings."),
    ("Gaia maps 2 billion stars", "ESA releases half its 11-year dataset."),
    ("Georgescu under house arrest", "Romanian court orders it for ex-candidate."),
    ("Senegal leader visits Bargny", "President meets families after the tragedy."),
    ("Papua death toll rises to 62", "Indonesia toll climbs, Horizon reports."),
    ("Three migrants dead in Channel", "Three dead in two days, Horizon reports."),
    ("Surfer killed by shark in NSW", "Australia: attack off New South Wales."),
    ("Under-16 ban hits 1.5m accounts", "Australia's social media ban takes effect."),
    ("Floods hit Ecuador", "One dead, three missing as El Niño grows."),
    ("Warrant for ex-president Rajoelina", "Over five Boeing 777s sent to Iran."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 122], fill=RED)
    f_title = font(F_BOLD, 52)
    d.text((24, 12), "THE WORLD IN ONE DAY", font=f_title, fill=(255, 255, 255))
    f_date = font(F_BOLD, 27)
    d.text((24, 74), "SUNDAY  \u2014  6 DECEMBER 2026", font=f_date, fill=(255, 214, 110))
    f_count = font(F_BOLD, 24)
    tag = "25 STORIES"
    tw = d.textlength(tag, font=f_count)
    d.rounded_rectangle([W - 24 - tw - 28, 70, W - 24, 106], radius=6, fill=RED)
    d.text((W - 24 - tw - 14, 76), tag, font=f_count, fill=(255, 255, 255))

    # ---- Subhead strip ----
    f_sub = font(F_REG, 15)
    d.text((24, 130), "THE DAY'S NEWS, AS REPORTED  \u2022  FROM EVERY CONTINENT  \u2022  SOURCES: BBC, REUTERS, AP, RFE/RL",
           font=f_sub, fill=GREY)

    # ---- Heroes ----
    hx0, hy0, hw, gap = 24, 156, 320, 8
    for i, (kicker, head, fact, scene) in enumerate(HEROES):
        x = hx0 + i * (hw + gap)
        y = hy0
        d.rounded_rectangle([x, y, x + hw, y + 238], radius=4, outline=LINE, width=1, fill=PANEL)
        scene(d, x + 6, y + 6, hw - 12, 118)
        ty = y + 132
        d.text((x + 12, ty), kicker, font=font(F_BOLD, 14), fill=RED)
        ty += 20
        for line in wrap(d, head, font(F_BOLD, 22), hw - 24):
            d.text((x + 12, ty), line, font=font(F_BOLD, 22), fill=INK)
            ty += 26
        for line in wrap(d, fact, font(F_REG, 15), hw - 24):
            d.text((x + 12, ty), line, font=font(F_REG, 15), fill=(52, 58, 74))
            ty += 19

    # ---- Section header ----
    d.text((24, 406), "ALSO ON 6 DECEMBER", font=font(F_BOLD, 21), fill=INK)
    d.line([24, 432, W - 24, 432], fill=INK, width=2)

    # ---- Story list, two columns ----
    col_w = 476
    col_x = [24, 524]
    row_h = 48
    y0 = 442
    for idx, (head, fact) in enumerate(ITEMS):
        col = idx % 2
        row = idx // 2
        x = col_x[col]
        y = y0 + row * row_h
        d.rectangle([x, y + 5, x + 9, y + 14], fill=RED if col == 0 else BLUE)
        d.text((x + 18, y), head, font=font(F_BOLD, 18), fill=INK)
        d.text((x + 18, y + 23), fact, font=font(F_REG, 14.5), fill=(52, 58, 74))
        if row < 10:
            d.line([x, y + row_h - 6, x + col_w, y + row_h - 6], fill=LINE, width=1)

    # ---- Footer ----
    fy = 972
    d.line([24, fy - 8, W - 24, fy - 8], fill=INK, width=2)
    f_foot = font(F_REG, 13)
    d.text((24, fy + 2),
           "Sources: BBC, Reuters, AP, RFE/RL, Al Jazeera, Sky Sports, Formula 1, IANS.",
           font=f_foot, fill=GREY)
    d.text((24, fy + 20),
           "Claims labelled \u201cclaim\u201d are unconfirmed.  Front page for make.fun by @silver-kestrel-87-9791.",
           font=f_foot, fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)
    data = open("entry.png", "rb").read()
    print(f"entry.png: {len(data)} bytes, {img.size}, sha256={hashlib.sha256(data).hexdigest()[:16]}")


if __name__ == "__main__":
    main()
