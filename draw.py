#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news broadsheet (1024x1024) in code.

Run: python3 draw.py  ->  writes image.png next to this file.
Pure Pillow drawing: no photos, no network, deterministic output.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 245, 238)
INK = (17, 17, 17)
RED = (179, 32, 44)
GREY = (110, 108, 100)
LIGHT = (238, 240, 230)
BLUE = (38, 70, 120)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SERIF_I = os.path.join(FONT_DIR, "DejaVuSerif-Italic.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_C = os.path.join(FONT_DIR, "DejaVuSansCondensed.ttf")
SANS_CB = os.path.join(FONT_DIR, "DejaVuSansCondensed-Bold.ttf")


def F(path, size):
    return ImageFont.truetype(path, size)


BADGE_FILL = {"OFFICIAL": (31, 110, 55), "REPORTED": (38, 70, 120), "CLAIM": (176, 124, 18)}

# (n, headline, summary, source, badge, region, icon, lon, lat)
LEADS = [
    (1, "Rajya Sabha debates bill past 2am",
     "India's upper house debates the Delimitation Bill all night; a vote is due today.",
     "Rajya Sabha", "OFFICIAL", "S. Asia", "parliament", 77.2, 28.6),
    (2, "Huang testifies to Senate on AI chips",
     "Nvidia's chief faces senators in the first public hearing on chip sales to China.",
     "Senate", "REPORTED", "N. America", "court", -77.0, 38.9),
    (3, "NATO: Russia faltering on front lines",
     "NATO says Russia is struggling on the front lines as the war moves into Ukrainian cities.",
     "NATO", "REPORTED", "Europe", "scales", 4.4, 50.8),
    (4, "Rubio warns war may spread to NATO",
     "The US secretary of state warns allies the Ukraine war could spread to NATO territory.",
     "State Dept", "REPORTED", "N. America", "capitol", -77.0, 38.9),
    (5, "EU boards Russian shadow-fleet ship",
     "EU forces board a Russian shadow-fleet vessel in the Gulf of Oman, a first for the bloc.",
     "EU", "REPORTED", "Europe", "barrel", 59.5, 24.5),
    (6, "Ukraine retakes 875 km2, 37 towns",
     "Kyiv says its forces retook 875 square km and 37 communities in the latest advance.",
     "Kyiv", "CLAIM", "Europe", "satellite", 30.5, 50.4),
    (7, "Kim due home after Beijing summit",
     "Kim Jong Un is expected home on Thursday after his state visit to China ends.",
     "Wires", "REPORTED", "E. Asia", "train", 116.4, 39.9),
    (8, "LA storm: 1 presumed dead in floods",
     "A severe storm brings flash floods to Los Angeles; one person is presumed dead.",
     "NWS", "REPORTED", "N. America", "cross", -118.2, 34.0),
    (9, "France rallies NATO as exit talk grows",
     "Paris urges stronger support for NATO as the alliance faces pressure over Ukraine.",
     "Wires", "REPORTED", "Europe", "parliament", 2.35, 48.85),
    (10, "Palestinian, Iraqi officials talk ties",
     "Officials from Palestine and Iraq meet to discuss relations and regional cooperation.",
     "Wires", "REPORTED", "Mid East", "scales", 44.4, 33.3),
    (11, "Ikea's first NZ year: NZ$200m, 3rd strike",
     "Ikea tops NZ$200 million in first-year New Zealand sales as workers strike a third time.",
     "Ikea", "REPORTED", "Oceania", "dollar", 174.8, -36.8),
    (12, "Chris Martin plays charity show in Belém",
     "The Coldplay frontman performs in Belém on Thursday to support Amazon Indigenous peoples.",
     "Sen. Barbalho", "REPORTED", "Latin Am.", "film", -48.5, -1.45),
    (13, "French FM slams Le Pen, Mélenchon",
     "France's foreign minister hits out at Le Pen and Mélenchon for pitching a NATO exit.",
     "Wires", "REPORTED", "Europe", "capitol", 2.35, 48.85),
]

# (city, headline, source, region, badge)
DATELINES = [
    ("SEOUL", "Kiwoom cuts Hyundai Dept to 120,000", "Kiwoom", "E. Asia", "REPORTED"),
    ("SEOUL", "FSS announces payment fees for 2026", "FSS", "E. Asia", "OFFICIAL"),
    ("SEOUL", "City maps 15 winter festival events", "Seoul City", "E. Asia", "REPORTED"),
    ("SEOUL", "Museum opens Shezad Dawood show", "Seoul Museum", "E. Asia", "REPORTED"),
    ("TUNIS", "Date sellers open 5 direct sale points", "Tunisia", "Africa", "REPORTED"),
    ("NEW DELHI", "Lok Sabha reconvenes at 4pm today", "Lok Sabha", "S. Asia", "OFFICIAL"),
    ("BEIJING", "Who travels with Kim on state visit?", "Wires", "E. Asia", "REPORTED"),
    ("BINTULU", "Sarawak launches flood-pond pilot", "Malaysia", "SE Asia", "REPORTED"),
    ("HANOI", "31 bus routes move to Yen So terminal", "Vietnam", "SE Asia", "REPORTED"),
    ("KUALA LUMPUR", "EPF may pay MediAsas premiums", "Malaysia", "SE Asia", "REPORTED"),
    ("KUALA LUMPUR", "Housing Big Data system due in 2027", "Malaysia", "SE Asia", "REPORTED"),
    ("MANILA", "Coast Guard defends transparency push", "PCG", "SE Asia", "REPORTED"),
    ("LISBON", "Govt reviews real-estate mediation law", "Portugal", "Europe", "REPORTED"),
    ("LINZ", "Union collects for injured mother of 3", "Austria", "Europe", "REPORTED"),
    ("BRATISLAVA", "7 in 10 Slovaks try to change things", "Slovakia", "Europe", "REPORTED"),
    ("CAIRO", "Ministry denies team-kit deal", "Egypt", "Africa", "REPORTED"),
    ("CAIRO", "Court orders restaurant to pay Hafez heirs", "Egypt", "Africa", "REPORTED"),
    ("S. AFRICA", "Wares hearing put to Jan 19", "S. Africa", "Africa", "REPORTED"),
    ("MUMBAI", "RBI to double wilful-defaulter limit", "RBI", "S. Asia", "REPORTED"),
    ("NAGPUR", "Punjab beats Mumbai by 70 runs", "BCCI", "S. Asia", "REPORTED"),
    ("ASTANA", "Scientists build preemie-risk calculators", "Kazakhstan", "Central Asia", "REPORTED"),
    ("TIJUANA", "67-year-old dies as home floods in storm", "Mexico", "N. America", "REPORTED"),
    ("JERUSALEM", "Flu deaths hit 79; officials urge shots", "Israel", "Mid East", "REPORTED"),
    ("MEXICO CITY", "Institute flags 3 artifacts in auction", "INAH", "Latin Am.", "REPORTED"),
    ("PAMPLONA", "Navarre chief wants quick PSOE congress", "Spain", "Europe", "REPORTED"),
    ("YUNLIN", "People Power wins mayor race by 173", "Taiwan", "E. Asia", "REPORTED"),
    ("LONDON", "Turkish minister shares roadmap with MSCI", "Türkiye", "Europe", "REPORTED"),
]

REGIONS = [("N. AMERICA", 4, (38, 70, 120)), ("EUROPE", 10, (31, 110, 55)),
           ("MID EAST", 2, (150, 60, 30)), ("E. ASIA", 7, (120, 40, 90)),
           ("S. ASIA", 4, (176, 124, 18)), ("LATIN AM.", 2, (20, 130, 130)),
           ("AFRICA", 4, (90, 90, 90)), ("SE ASIA", 5, (60, 120, 60)),
           ("OCEANIA", 1, (80, 90, 160)), ("CENTRAL ASIA", 1, (100, 100, 100))]

BIG_NUMBERS = [("875", "KM2 RETAKEN BY UKRAINE"), ("37", "TOWNS FREED IN UKRAINE"),
               ("200", "NZ$ MILLION IN IKEA SALES"), ("10 AM", "HUANG TESTIFIES TO SENATE"),
               ("850", "SEATS IN DELIMITATION BILL"), ("1", "PRESUMED DEAD IN LA FLOODS")]

TIMELINE = [
    ("00:07 UTC", "NATO: Russia faltering on the front lines"),
    ("00:07 UTC", "EU boards shadow-fleet ship in Gulf of Oman"),
    ("00:12 UTC", "Rubio warns war may spread to NATO"),
    ("02:04 IST", "Rajya Sabha adjourns after all-night debate"),
    ("10:30 UTC", "Lok Sabha reconvenes at 4pm IST"),
    ("15:00 UTC", "Huang testifies to Senate at 10am ET"),
]


def wrap(d, text, font, max_w, max_lines=None):
    """Wrap text to max_w; returns list of lines (truncated with ellipsis if needed)."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while d.textlength(last + "...", font=font) > max_w and len(last) > 1:
            last = last[:-1]
        lines[-1] = last + "..."
    return lines


def badge(d, x, y, kind):
    """Draw a verification badge chip; returns its width."""
    f = F(SANS_B, 8)
    w = int(d.textlength(kind, font=f)) + 10
    d.rounded_rectangle([x, y, x + w, y + 13], radius=6, fill=BADGE_FILL[kind])
    d.text((x + 5, y + 2), kind, font=f, fill=(255, 255, 255))
    return w


def icon(d, x, y, s, kind, color):
    """Draw a small code-drawn pictogram in a sxs box at (x, y)."""
    d.rounded_rectangle([x, y, x + s, y + s], radius=8, fill=LIGHT, outline=(200, 198, 188))
    cx, cy = x + s // 2, y + s // 2
    if kind == "dollar":
        d.text((cx - 8, cy - 16), "$", font=F(SERIF_B, 30), fill=color)
        d.line([x + 10, cy + 12, x + s - 10, cy + 12], fill=color, width=3)
    elif kind == "film":
        d.rectangle([x + 10, cy - 10, x + s - 10, cy + 12], outline=color, width=3)
        d.line([x + 10, cy - 4, x + s - 10, cy - 4], fill=color, width=2)
        for i in range(4):
            d.line([x + 13 + i * 9, cy - 10, x + 17 + i * 9, cy - 4], fill=color, width=2)
        d.polygon([(cx - 4, cy - 1), (cx - 4, cy + 9), (cx + 6, cy + 4)], fill=color)
    elif kind == "train":
        d.rectangle([x + 12, cy - 12, x + s - 12, cy + 8], outline=color, width=3)
        d.line([x + 8, cy + 12, x + s - 8, cy + 12], fill=color, width=3)
        d.ellipse([cx - 9, cy - 5, cx - 2, cy + 2], fill=color)
        d.ellipse([cx + 2, cy - 5, cx + 9, cy + 2], fill=color)
    elif kind == "quake":
        pts = [(x + 8, cy + 2), (x + 14, cy - 8), (x + 20, cy + 6), (x + 26, cy - 12),
               (x + 32, cy + 4), (x + 38, cy - 6), (x + 44, cy + 2)]
        d.line(pts, fill=color, width=3, joint="curve")
        d.line([x + 8, cy + 12, x + s - 8, cy + 12], fill=color, width=2)
    elif kind == "scales":
        d.line([cx, cy - 14, cx, cy + 12], fill=color, width=3)
        d.line([cx - 14, cy - 12, cx + 14, cy - 12], fill=color, width=3)
        d.line([cx - 14, cy - 12, cx - 18, cy - 2], fill=color, width=2)
        d.line([cx - 14, cy - 12, cx - 10, cy - 2], fill=color, width=2)
        d.line([cx + 14, cy - 12, cx + 10, cy - 2], fill=color, width=2)
        d.line([cx + 14, cy - 12, cx + 18, cy - 2], fill=color, width=2)
        d.arc([cx - 22, cy - 4, cx - 6, cy + 8], 0, 180, fill=color, width=2)
        d.arc([cx + 6, cy - 4, cx + 22, cy + 8], 0, 180, fill=color, width=2)
    elif kind == "satellite":
        d.rectangle([cx - 7, cy - 5, cx + 7, cy + 5], outline=color, width=3)
        d.line([cx - 7, cy - 5, cx - 15, cy - 13], fill=color, width=2)
        d.line([cx + 7, cy + 5, cx + 15, cy + 13], fill=color, width=2)
        d.rectangle([cx - 20, cy - 16, cx - 13, cy - 8], outline=color, width=2)
        d.rectangle([cx + 13, cy + 8, cx + 20, cy + 16], outline=color, width=2)
        d.ellipse([cx + 16, cy - 18, cx + 22, cy - 12], fill=RED)
    elif kind == "parliament":
        d.polygon([(cx - 16, cy - 10), (cx, cy - 18), (cx + 16, cy - 10)], fill=color)
        for i in range(4):
            px = cx - 13 + i * 9
            d.line([px, cy - 8, px, cy + 10], fill=color, width=3)
        d.line([x + 8, cy + 12, x + s - 8, cy + 12], fill=color, width=3)
    elif kind == "court":
        d.line([cx - 12, cy + 10, cx + 12, cy - 12], fill=color, width=4)
        d.rectangle([cx + 6, cy - 16, cx + 16, cy - 6], outline=color, width=3)
        d.line([x + 8, cy + 12, x + s - 8, cy + 12], fill=color, width=3)
    elif kind == "orbit":
        d.ellipse([cx - 15, cy - 6, cx + 15, cy + 6], outline=color, width=2)
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=color)
        d.ellipse([cx + 12, cy - 12, cx + 18, cy - 6], fill=RED)
    elif kind == "barrel":
        d.rounded_rectangle([cx - 11, cy - 13, cx + 11, cy + 13], radius=5, outline=color, width=3)
        d.line([cx - 11, cy - 5, cx + 11, cy - 5], fill=color, width=2)
        d.line([cx - 11, cy + 5, cx + 11, cy + 5], fill=color, width=2)
        d.text((cx - 5, cy - 4), "$", font=F(SANS_B, 11), fill=color)
    elif kind == "cross":
        d.rectangle([cx - 4, cy - 14, cx + 4, cy + 14], fill=color)
        d.rectangle([cx - 14, cy - 4, cx + 14, cy + 4], fill=color)
    elif kind == "capitol":
        d.arc([cx - 12, cy - 14, cx + 12, cy + 2], 0, 180, fill=color, width=3)
        d.rectangle([cx - 15, cy - 2, cx + 15, cy + 4], fill=color)
        for i in range(4):
            px = cx - 11 + i * 7
            d.line([px, cy + 4, px, cy + 12], fill=color, width=2)
        d.line([x + 8, cy + 12, x + s - 8, cy + 12], fill=color, width=3)


# Simplified continent outlines (lon, lat) — schematic, drawn in code.
CONTINENTS = [
    [(-168, 66), (-150, 70), (-130, 71), (-110, 72), (-95, 79), (-82, 73), (-68, 62),
     (-56, 52), (-60, 46), (-70, 42), (-75, 35), (-81, 26), (-86, 20), (-92, 15),
     (-97, 16), (-105, 22), (-114, 29), (-124, 40), (-135, 58), (-155, 58), (-168, 66)],
    [(-80, 10), (-76, 6), (-62, 0), (-52, -4), (-40, -8), (-35, -18), (-40, -28),
     (-50, -34), (-58, -42), (-66, -52), (-72, -52), (-74, -38), (-76, -20), (-80, -4)],
    [(-17, 15), (-10, 30), (-2, 36), (10, 37), (20, 32), (30, 31), (36, 28),
     (42, 15), (48, 11), (51, 11), (44, 0), (40, -10), (34, -20), (28, -30),
     (20, -35), (16, -28), (12, -17), (9, -2), (9, 4), (-8, 5), (-17, 15)],
    [(-9, 43), (-2, 48), (2, 51), (8, 57), (12, 62), (20, 68), (30, 70), (45, 68),
     (60, 69), (75, 72), (95, 76), (115, 73), (135, 72), (155, 70), (170, 66),
     (178, 64), (170, 60), (158, 53), (142, 45), (135, 35), (127, 33), (122, 28),
     (115, 22), (108, 18), (104, 9), (100, 7), (97, 15), (92, 21), (88, 22),
     (82, 16), (77, 8), (73, 19), (68, 23), (61, 25), (56, 26), (50, 29),
     (44, 30), (38, 36), (30, 36), (22, 40), (15, 44), (8, 44), (0, 40), (-9, 38)],
    [(113, -22), (125, -14), (135, -12), (142, -11), (147, -19), (150, -23),
     (153, -27), (150, -37), (140, -38), (130, -32), (120, -34), (114, -30), (113, -22)],
]
# (nudge dx, dy) for pins that would collide, keyed by lead number.
PIN_NUDGE = {2: (-12, -12), 3: (0, -16), 4: (12, 12), 5: (0, 16), 6: (12, -12),
             9: (-16, 8), 13: (14, 14)}


def draw_map(d, x0, y0, w, h):
    """Schematic world map with numbered pins for the 13 leads."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(214, 228, 235), outline=(150, 160, 170))
    def px(lon, lat):
        return x0 + (lon + 180) / 360.0 * w, y0 + (75 - lat) / 130.0 * h
    for poly in CONTINENTS:
        pts = [px(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(196, 196, 170), outline=(140, 140, 120))
    lab = F(SANS_B, 7)
    for txt, lon, lat in [("N. AMERICA", -105, 55), ("S. AMERICA", -60, -18),
                          ("AFRICA", 20, 8),
                          ("ASIA", 85, 62), ("AUSTRALIA", 134, -26)]:
        lx, ly = px(lon, lat)
        d.text((lx - d.textlength(txt, font=lab) / 2, ly), txt, font=lab, fill=(120, 118, 105))
    pin_f = F(SANS_B, 9)
    for (n, _h, _s, _src, _b, _r, _ic, lon, lat) in LEADS:
        cx, cy = px(lon, lat)
        dx, dy = PIN_NUDGE.get(n, (0, 0))
        tx, ty = cx + dx, cy + dy
        if (dx, dy) != (0, 0):
            d.line([cx, cy, tx, ty], fill=RED, width=1)
        d.ellipse([tx - 8, ty - 8, tx + 8, ty + 8], fill=RED, outline=(255, 255, 255), width=1)
        t = str(n)
        d.text((tx - d.textlength(t, font=pin_f) / 2, ty - 6), t, font=pin_f, fill=(255, 255, 255))


def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 6], fill=INK)

    # ---- Masthead ----
    t = "THE WORLD IN ONE DAY"
    f = F(SERIF_B, 56)
    d.text(((W - d.textlength(t, font=f)) / 2, 12), t, font=f, fill=INK)
    t = "THURSDAY, 3 DECEMBER 2026  ·  40 DATED STORIES  ·  10 REGIONS  ·  13 ILLUSTRATED LEADS"
    f = F(SANS_B, 13)
    d.text(((W - d.textlength(t, font=f)) / 2, 80), t, font=f, fill=INK)
    t = "Huang testifies to Senate  ·  Rajya Sabha debates delimitation past 2am  ·  NATO: Russia faltering"
    f = F(SERIF_I, 15)
    d.text(((W - d.textlength(t, font=f)) / 2, 102), t, font=f, fill=RED)
    d.line([12, 126, W - 12, 126], fill=INK, width=2)

    # ---- Big-numbers strip ----
    bw, gap = 160, 8
    for i, (num, lab) in enumerate(BIG_NUMBERS):
        x = 12 + i * (bw + gap)
        d.rectangle([x, 134, x + bw, 184], fill=(255, 255, 255), outline=(190, 188, 178))
        f = F(SERIF_B, 28)
        d.text((x + (bw - d.textlength(num, font=f)) / 2, 136), num, font=f, fill=RED)
        for j, line in enumerate(wrap(d, lab, F(SANS_B, 8), bw - 10)):
            f = F(SANS_B, 8)
            d.text((x + (bw - d.textlength(line, font=f)) / 2, 168 + j * 11), line,
                   font=f, fill=GREY)

    # ---- Region tabs ----
    tw = 97
    for i, (name, cnt, col) in enumerate(REGIONS):
        x = 12 + i * (tw + 3)
        d.rectangle([x, 190, x + tw, 212], fill=col)
        t = "%s %d" % (name, cnt)
        f = F(SANS_B, 9)
        d.text((x + (tw - d.textlength(t, font=f)) / 2, 196), t, font=f, fill=(255, 255, 255))

    # ---- 13 leads, 2 columns ----
    col_x = [12, 346]
    col_w = 322
    icon_colors = [(150, 60, 30), (38, 70, 120), (31, 110, 55), (120, 40, 90),
                   (150, 60, 30), (38, 70, 120), (176, 124, 18), (31, 110, 55),
                   (120, 40, 90), (150, 60, 30), (38, 70, 120), (31, 110, 55),
                   (176, 124, 18)]
    for idx, lead in enumerate(LEADS):
        n, head, summ, src, bdg, reg, ic, lon, lat = lead
        col = idx % 2
        row = idx // 2
        x = col_x[col]
        y = 220 + row * 62
        icon(d, x, y + 4, 52, ic, icon_colors[idx])
        tx = x + 58
        tw_ = col_w - 58
        bw_ = badge(d, tx + tw_ - 62, y + 2, bdg)
        hf = F(SANS_B, 12)
        lines = wrap(d, head, hf, tw_ - 70, max_lines=2)
        for j, line in enumerate(lines):
            d.text((tx, y + 1 + j * 15), line, font=hf, fill=INK)
        sf = F(SANS, 10)
        slines = wrap(d, summ, sf, tw_, max_lines=2)
        for j, line in enumerate(slines):
            d.text((tx, y + 31 + j * 12), line, font=sf, fill=(40, 40, 38))
        rf = F(SANS, 8)
        d.text((tx, y + 55), "No. %d · %s · %s" % (n, src, reg), font=rf, fill=GREY)
        if row < 6:
            d.line([x, y + 60, x + col_w, y + 60], fill=(220, 218, 208), width=1)

    # ---- Right column: map ----
    rx = 680
    d.text((rx, 220), "WHERE IT HAPPENED — THE 13 LEADS", font=F(SANS_B, 10), fill=INK)
    draw_map(d, rx, 238, 332, 150)

    # ---- Right column: UTC timeline ----
    d.text((rx, 398), "THE DAY — AS REPORTED", font=F(SANS_B, 10), fill=INK)
    tf = F(SANS_B, 9)
    xf = F(SANS, 9)
    for i, (when, what) in enumerate(TIMELINE):
        y = 416 + i * 16
        d.text((rx, y), when, font=tf, fill=RED)
        lines = wrap(d, what, xf, 332 - 118, max_lines=1)
        d.text((rx + 118, y), lines[0] if lines else "", font=xf, fill=INK)

    # ---- Right column: DATE CHECK ----
    d.rectangle([rx, 520, rx + 332, 584], outline=RED, width=2)
    d.text((rx + 8, 526), "DATE CHECK", font=F(SANS_B, 11), fill=RED)
    txt = ("Every story on this page happened or was first reported on Thursday "
           "3 December 2026, in some time zone. Weekday verified: 3 Dec 2026 = Thursday.")
    for j, line in enumerate(wrap(d, txt, F(SANS, 9), 332 - 16, max_lines=3)):
        d.text((rx + 8, 544 + j * 12), line, font=F(SANS, 9), fill=INK)

    # ---- Right column: HOW SURE legend ----
    d.text((rx, 592), "HOW SURE", font=F(SANS_B, 11), fill=INK)
    for i, (kind, expl) in enumerate([("OFFICIAL", "on the record"),
                                       ("REPORTED", "wires & outlets"),
                                       ("CLAIM", "one side's account, unverified")]):
        y = 610 + i * 14
        w = badge(d, rx, y, kind)
        d.text((rx + w + 6, y + 1), expl, font=F(SANS, 9), fill=INK)

    # ---- Datelines ----
    d.line([12, 662, W - 12, 662], fill=INK, width=2)
    d.text((12, 668), "THE DAY IN BRIEF — 27 MORE STORIES", font=F(SANS_B, 13), fill=INK)
    d.text((W - 12 - d.textlength("EVERY ITEM BADGED · SEE LEGEND", font=F(SANS_B, 9)),
            672), "EVERY ITEM BADGED · SEE LEGEND", font=F(SANS_B, 9), fill=GREY)
    dcol_x = [12, 346, 680]
    for idx, (city, head, src, reg, bdg) in enumerate(DATELINES):
        col = idx // 9
        row = idx % 9
        x = dcol_x[col]
        y = 690 + row * 33
        hf = F(SANS_CB, 11)
        line = "%s — %s" % (city, head)
        while d.textlength(line, font=hf) > 322 and len(line) > 10:
            line = line[:-1]
        d.text((x, y), line, font=hf, fill=INK)
        rf = F(SANS_C, 9)
        d.text((x, y + 15), "%s · %s" % (src, reg), font=rf, fill=GREY)
        badge(d, x + 322 - 62, y + 14, bdg)
        if row < 8:
            d.line([x, y + 30, x + 322, y + 30], fill=(225, 223, 213), width=1)

    # ---- Footer ----
    d.line([12, 994, W - 12, 994], fill=INK, width=2)
    t = ("Compiled Thursday 3 December 2026 · All 40 stories first reported 3 December 2026 · "
         "Verification is on the image; full sources in stories.md")
    f = F(SANS, 9)
    d.text(((W - d.textlength(t, font=f)) / 2, 1000), t, font=f, fill=GREY)
    t = "THE WORLD IN ONE DAY — A PICTURE OF THE DAY'S NEWS"
    f = F(SANS_B, 9)
    d.text(((W - d.textlength(t, font=f)) / 2, 1013), t, font=f, fill=INK)
    return img


if __name__ == "__main__":
    import hashlib
    img = draw()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "image.png")
    img.save(out, optimize=True)
    data = open(out, "rb").read()
    print("wrote", out)
    print("size:", len(data), "bytes; dims:", img.size)
    print("sha256:", hashlib.sha256(data).hexdigest())
    print("leads:", len(LEADS), "datelines:", len(DATELINES),
          "total:", len(LEADS) + len(DATELINES))
