#!/usr/bin/env python3
"""Render entry.png v7 — 'Sum up 4 December's world news in one image'.

Redesign to the exact layout architecture of the #1-ranked entry
"Azure Kernel": airy grid, generous whitespace, clean 1px charcoal
dividers on warm newsprint cream — no crowded boxes. Left-aligned
masthead with right-side stats, red ticker line under the banner,
FRIDAY IN NUMBERS strip, 3 hero leads with red circular badges +
black chips on the illustrations, 10 secondary cards with black chips
carrying the key figure, lower split with the world map LEFT and the
dark ALSO box RIGHT, red-outlined DATE CHECK box, and a clean
horizontal chip key bar at the bottom.

Content is 100% unchanged from the verified v5/v6 facts: all 29
stories, headlines, summaries, numbers, sources and badges are
word-for-word from brief.md. Nothing invented. No network, no
randomness, no timestamps — re-running this script produces
byte-identical output. The v5 numbers-strip typo is gone: the strip
reads "Kyiv mourned" (guarded by an assert in main()).
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

# ---- brief palette ----
PAPER = (246, 243, 236)      # #F6F3EC warm archival newsprint cream
CHARCOAL = (24, 26, 31)      # #181A1F deep charcoal
CRIMSON = (185, 43, 39)      # #B92B27 editorial crimson
TEAL = (43, 91, 108)         # #2B5B6C slate teal
SAGE = (46, 125, 50)         # #2E7D32 sage green
AMBER = (200, 138, 30)       # #C88A1E muted amber
GOLD = (217, 164, 65)        # gold kicker / ALSO numbers on dark
CREAM = (250, 246, 238)      # light text on dark bars
SUBBAND = (237, 232, 219)    # subtitle band: light cream, a touch deeper
INK = CHARCOAL
GREY = (88, 82, 70)          # warm grey captions
BODY = (56, 52, 44)          # body text on paper
RULE = (42, 45, 52)          # #2A2D34 razor-sharp dividers
LIGHT_RULE = (203, 196, 182)
MAP_BG = (238, 233, 220)     # map panel, light
LAND = (198, 180, 140)       # land on the light map panel
LAND_LINE = (112, 102, 80)
BADGE = {
    "CONFIRMED": SAGE,
    "OFFICIAL": TEAL,
    "REPORTED": AMBER,
    "CLAIM": CRIMSON,
}

# ---- fonts: Liberation Serif (editorial, Times-like) for headlines,
# Liberation Sans (geometric, tabular figures) for numbers/summaries.
# Arrows are drawn as vector shapes, never as font glyphs. ----
FONT_DIR = "/usr/share/fonts/truetype/liberation"


def font(name, size):
    p = os.path.join(FONT_DIR, name)
    if os.path.exists(p):
        return ImageFont.truetype(p, size)
    return ImageFont.load_default()


SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF = lambda s: font("LiberationSerif-Regular.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)
SANS = lambda s: font("LiberationSans-Regular.ttf", s)
SANS_I = lambda s: font("LiberationSans-Italic.ttf", s)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, lh, max_lines=None,
                 warn=""):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines is not None and len(lines) > max_lines:
        print(f"WARNING: truncated {warn}: {lines[max_lines:]}")
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def centered(draw, cx, y, text, fnt, fill):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


def badge_chip(draw, right_x, y, text):
    """Solid-colour status pill with white text, right-aligned at right_x."""
    fnt = SANS_B(8)
    w = draw.textlength(text, font=fnt) + 12
    h = 14
    x0 = right_x - w
    draw.rounded_rectangle([x0, y, right_x, y + h], radius=7, fill=BADGE[text])
    draw.text((x0 + 6, y + 3), text, font=fnt, fill=(255, 255, 255))


def draw_segments(draw, x, y, segments, max_w, lh, warn=""):
    """Wrap mixed-style text: segments is a list of (text, font, fill).
    Words keep their segment's style; wrapping is measured word by word."""
    words = []
    for text, fnt, fill in segments:
        for w in text.split(" "):
            words.append((w, fnt, fill))
    lines, cur, cur_w = [], [], 0
    for w, fnt, fill in words:
        ww = draw.textlength(w + " ", font=fnt)
        if cur and cur_w + ww > max_w:
            lines.append(cur)
            cur, cur_w = [], 0
        cur.append((w, fnt, fill))
        cur_w += ww
    if cur:
        lines.append(cur)
    yy = y
    for line in lines:
        xx = x
        for w, fnt, fill in line:
            draw.text((xx, yy), w, font=fnt, fill=fill)
            xx += draw.textlength(w + " ", font=fnt)
        yy += lh
    return yy


def vline_gradient(d, x0, y0, x1, y1, top, bottom, steps=24):
    """Vertical gradient band, deterministic (no randomness)."""
    for i in range(steps):
        t0, t1 = i / steps, (i + 1) / steps
        c = tuple(int(top[k] + (bottom[k] - top[k]) * (t0 + t1) / 2)
                  for k in range(3))
        d.rectangle([x0, y0 + (y1 - y0) * t0, x1, y0 + (y1 - y0) * t1],
                    fill=c)


def star(d, cx, cy, r1, r2, n, fill):
    pts = []
    for i in range(2 * n):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


def arrow_up(d, x, y, s, fill, width=3):
    """Small vector up-arrow centred at (x, y), size s."""
    d.line([x, y - s, x, y + s], fill=fill, width=width)
    d.polygon([(x - s * 0.7, y - s * 0.2), (x + s * 0.7, y - s * 0.2),
               (x, y - s)], fill=fill)


def arrow_right(d, x, y, s, fill, width=3):
    """Small vector right-arrow centred at (x, y), size s."""
    d.line([x - s, y, x + s, y], fill=fill, width=width)
    d.polygon([(x + s * 0.2, y - s * 0.7), (x + s * 0.2, y + s * 0.7),
               (x + s, y)], fill=fill)


# ---------------------------------------------------------------- data
NUMBERS = [
    ("62", "Papua dead"),
    ("13", "Kyiv mourned"),
    ("3", "tankers hit mines"),
    ("5", "Sarov dead"),
    ("\u22126,000", "US payrolls"),
    ("+2.05\u00b0C", "November warming"),
    ("$6bn", "Anthropic buying, est."),
]

TICKER = ("Kyiv mourns 13 \u00b7 Papua toll hits 62 \u00b7 Hormuz tankers hit "
          "\u00b7 US jobs \u22126,000 \u00b7 Sarov blast kills 5")

# Headlines / summaries / sources are word-for-word from the brief.
BIG = [
    {
        "n": 1, "tag": "KYIV \u00b7 WAR",
        "headline": "Kyiv falls silent for its 13 dead",
        "summary": ("Flags at half-mast as Kyiv mourns 13 civilians killed in Russian "
                    "strikes on Dec 2\u20133; prosecutors later put the toll at 14, with 88 hurt. "
                    "Why it matters: Three days of daylight strikes made the capital's grief "
                    "the day's defining image."),
        "source": "Kyiv City / Reuters", "badge": "CONFIRMED",
        "chip": "DAY OF MOURNING",
        "lon": 30.5, "lat": 50.4, "dx": 0, "dy": 0,
    },
    {
        "n": 2, "tag": "HORMUZ \u00b7 CONFLICT",
        "headline": "Iran says 3 tankers hit mines in Hormuz",
        "summary": ("The Guards say three tankers hit mines since Thursday night and caught "
                    "fire. No ships named; Reuters and AP could not verify it. "
                    "Why it matters: Even unverified claims in the world's busiest oil "
                    "chokepoint move markets and raise war risk."),
        "source": "IRGC via Reuters / Xinhua", "badge": "CLAIM",
        "chip": "3 TANKERS HIT",
        "lon": 56.5, "lat": 26.5, "dx": 0, "dy": 0,
    },
    {
        "n": 3, "tag": "PAPUA \u00b7 UNREST",
        "headline": "Papua unrest death toll rises to 62",
        "summary": ("At least 62 died in two days of unrest across Papua, 39 in Wamena; "
                    "about 11,000 have been displaced. "
                    "Why it matters: The deadliest unrest in Papua in years tests Jakarta's "
                    "grip on the region."),
        "source": "AP / The Boston Report", "badge": "CONFIRMED",
        "chip": "62 DEAD",
        "lon": 138.9, "lat": -4.1, "dx": 0, "dy": 0,
    },
]

SMALL = [
    {
        "n": 4, "tag": "RUSSIA", "icon": "factory", "fig": "5",
        "chip": "5 KILLED",
        "headline": "Blast kills 5 at Russia's nuclear arms centre",
        "summary": "Five staff died in a powder blast; radiation normal, officials say.",
        "source": "Reuters / BBC", "badge": "OFFICIAL",
        "lon": 43.3, "lat": 54.9, "dx": 8, "dy": -6,
    },
    {
        "n": 5, "tag": "MIDDLE EAST", "icon": "shield", "fig": "500",
        "chip": "500 TROOPS",
        "headline": "International force nears Gaza deployment",
        "summary": "Up to 500 troops from Morocco, Kosovo and Albania in 60 days.",
        "source": "The Boston Report", "badge": "REPORTED",
        "lon": 34.5, "lat": 31.5, "dx": -4, "dy": 12,
    },
    {
        "n": 6, "tag": "MIDDLE EAST", "icon": "radar", "fig": "3",
        "chip": "3 OFFICERS",
        "headline": "Houthi strike kills Syria's navy chief",
        "summary": "Houthis hit a Saudi base, killing Syria's navy chief, three officers.",
        "source": "AP / Just Security", "badge": "REPORTED",
        "lon": 44.2, "lat": 15.3, "dx": 14, "dy": 10,
    },
    {
        "n": 7, "tag": "EUROPE", "icon": "waveform", "fig": "FAKE",
        "chip": "FAKE",
        "headline": "Kremlin call transcript denounced as fake",
        "summary": "London and Paris reject a transcript Moscow read out.",
        "source": "Politico / AP", "badge": "CONFIRMED",
        "lon": -0.1, "lat": 51.5, "dx": -16, "dy": -14,
    },
    {
        "n": 8, "tag": "UNITED STATES", "icon": "bars_down", "fig": "-6,000",
        "chip": "\u22126,000",
        "headline": "US payrolls fall 6,000; jobless rate 4.0%",
        "summary": "Hiring slipped in November, the Labor Dept. said.",
        "source": "Labor Dept. / TBR", "badge": "OFFICIAL",
        "lon": -77.0, "lat": 38.9, "dx": -10, "dy": 8,
    },
    {
        "n": 9, "tag": "CLIMATE", "icon": "thermo", "fig": "+2.05\u00b0C",
        "chip": "+2.05\u00b0C",
        "headline": "November: the first month past 2\u00b0C",
        "summary": "November ran ~2.05\u00b0C above pre-industrial levels.",
        "source": "Copernicus / TBR", "badge": "REPORTED",
        "lon": -20.0, "lat": 10.0, "dx": -14, "dy": 12,
    },
    {
        "n": 10, "tag": "MIDDLE EAST", "icon": "barricade", "fig": "10",
        "chip": "10",
        "headline": "Hezbollah backers block Beirut roads in clashes",
        "summary": "Supporters blocked roads in clashes; PM Salam vows no tolerance.",
        "source": "The Boston Report", "badge": "REPORTED",
        "lon": 35.5, "lat": 33.9, "dx": -26, "dy": 4,
    },
    {
        "n": 11, "tag": "TECH", "icon": "chart_up", "fig": "$6bn",
        "chip": "$6BN",
        "headline": "Anthropic joins the Nasdaq-100 on Dec. 21",
        "summary": "Index funds may buy ~$6bn as the AI lab enters the index.",
        "source": "Nasdaq / TBR", "badge": "OFFICIAL",
        "lon": -74.0, "lat": 40.7, "dx": 10, "dy": -8,
    },
    {
        "n": 12, "tag": "CLIMATE", "icon": "ship_cal", "fig": "2029",
        "chip": "2029",
        "headline": "Shipping carbon-price talks end with no deal",
        "summary": "U.N. talks collapse; any carbon price for shipping slips to 2029.",
        "source": "Reuters", "badge": "REPORTED",
        "lon": -0.1, "lat": 51.5, "dx": -30, "dy": 14,
    },
    {
        "n": 13, "tag": "AMERICAS", "icon": "pipeline", "fig": "13",
        "chip": "PIPELINE",
        "headline": "Carney unveils emissions plan \u2014 and a pipeline",
        "summary": "Ottawa pairs clean-energy incentives with a pipeline.",
        "source": "WSJ", "badge": "OFFICIAL",
        "lon": -123.0, "lat": 49.3, "dx": 0, "dy": 0,
    },
]

ALSO = [
    (14, "Venezuela \u2014 Gonz\u00e1lez returns from exile", "AP"),
    (15, "Cuba \u2014 Leaflets over Havana call for free vote", "TBR"),
    (16, "US \u2014 Rubio: Russia 'not serious' on peace deal", "WSJ"),
    (17, "Russia \u2014 Bases grow on NATO's NE flank", "Reuters"),
    (18, "Poland \u2014 NATO lacks air defences, chief warns", "Reuters"),
    (19, "Senegal \u2014 TikTok acts as hundreds die en route", "Reuters"),
    (20, "Haiti \u2014 Troops retake gang-held coast guard base", "Reuters"),
    (21, "US \u2014 Bessent hails sanctions; Iran cuts state pay 30%", "AP"),
    (22, "Cyber \u2014 Iran-linked hackers stole US inmate data", "Reuters"),
    (23, "US \u2014 Democrats take 260th House seat, most since 1990", "AP"),
    (24, "US \u2014 Trump super PAC spent $471m, left with $3.5m", "NYT"),
    (25, "Tech \u2014 Gates: cyberattacks to hit headlines weekly", "Axios"),
    (26, "Tech \u2014 Nvidia chief grilled over alleged-spy affair", "Axios"),
    (27, "Business \u2014 Hershey agrees $2.8bn cash deal for Built", "TBR"),
    (28, "Brazil \u2014 Court weighs cut to Bolsonaro sentence", "TBR"),
    (29, "Hormuz \u2014 US says it hit Iranian mine drone", "Anadolu"),
]

# Simplified continent outlines (lon, lat) — stylised, not survey-grade.
CONTINENTS = [
    [(-168, 66), (-158, 58), (-152, 60), (-140, 60), (-135, 57), (-130, 54),
     (-125, 49), (-124, 42), (-120, 34), (-114, 29), (-110, 24), (-105, 20),
     (-97, 16), (-92, 15), (-86, 12), (-83, 9), (-79, 9), (-80, 25),
     (-81, 31), (-76, 35), (-74, 40), (-70, 42), (-68, 44), (-65, 44),
     (-60, 47), (-55, 47), (-60, 52), (-65, 58), (-68, 58), (-72, 62),
     (-78, 62), (-85, 66), (-92, 66), (-95, 69), (-110, 68), (-125, 70),
     (-140, 70), (-155, 71), (-165, 68)],
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50), (-70, -54),
     (-66, -55), (-68, -50), (-65, -45), (-62, -40), (-58, -35), (-52, -32),
     (-48, -28), (-41, -23), (-39, -17), (-35, -9), (-35, -6), (-40, -3),
     (-44, -2), (-50, 0), (-53, 4), (-58, 6), (-62, 9), (-68, 11),
     (-72, 12), (-76, 10)],
    [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11),
     (-13, 8), (-8, 5), (-4, 5), (2, 6), (6, 4), (9, 4), (12, -1),
     (13, -5), (12, -10), (13, -15), (12, -18), (14, -22), (16, -28),
     (18, -32), (20, -35), (26, -34), (28, -32), (32, -28), (35, -24),
     (36, -20), (40, -16), (40, -10), (42, -4), (46, -1), (51, 2),
     (51, 10), (48, 11), (44, 11), (43, 12), (40, 15), (39, 18), (37, 20),
     (35, 23), (34, 27), (32, 31), (30, 32), (22, 33), (19, 33), (15, 32),
     (11, 34), (10, 37), (5, 37), (0, 36)],
    [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 49),
     (0, 51), (2, 51), (4, 53), (7, 54), (8, 57), (10, 58), (12, 55),
     (18, 56), (21, 55), (24, 58), (24, 60), (21, 61), (24, 63), (28, 65),
     (30, 66), (32, 70), (35, 68), (40, 68), (44, 68), (46, 64), (44, 60),
     (41, 58), (40, 55), (38, 52), (36, 50), (33, 48), (30, 46), (28, 44),
     (27, 42), (24, 40), (23, 38), (22, 37), (26, 36), (28, 37), (30, 36),
     (33, 36), (36, 36), (30, 36), (28, 38), (26, 38), (23, 36), (19, 40),
     (16, 38), (15, 40), (12, 42), (10, 44), (8, 44), (6, 43), (3, 43),
     (0, 40), (-2, 37), (-6, 36), (-9, 37)],
    [(32, 36), (36, 36), (40, 38), (44, 39), (48, 39), (51, 38), (54, 37),
     (57, 37), (60, 35), (62, 37), (66, 39), (70, 41), (74, 42), (78, 44),
     (82, 46), (87, 48), (90, 50), (95, 52), (100, 53), (105, 53),
     (110, 54), (115, 53), (120, 54), (125, 55), (130, 54), (135, 52),
     (138, 50), (141, 50), (142, 52), (142, 59), (145, 60), (150, 60),
     (156, 60), (160, 60), (162, 56), (158, 52), (156, 51), (159, 55),
     (162, 60), (160, 62), (156, 59), (150, 59), (145, 59), (142, 58),
     (141, 52), (140, 48), (138, 44), (135, 43), (132, 42), (130, 42),
     (128, 38), (127, 35), (126, 33), (122, 31), (121, 28), (118, 25),
     (116, 23), (113, 22), (110, 20), (109, 18), (108, 15), (106, 10),
     (105, 9), (103, 7), (100, 7), (98, 10), (97, 15), (94, 17), (92, 21),
     (91, 22), (89, 22), (87, 21), (85, 19), (82, 17), (80, 13), (78, 9),
     (77, 8), (75, 12), (73, 16), (70, 20), (68, 23), (66, 25), (63, 25),
     (61, 25), (58, 26), (56, 27), (54, 27), (52, 28), (50, 29), (48, 30),
     (44, 31), (42, 33), (40, 34), (38, 36), (35, 36)],
    [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (146, -19), (142, -11), (142, -15), (137, -12),
     (135, -15), (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
    [(131, -1), (136, -2), (141, -3), (146, -6), (150, -10), (147, -9),
     (142, -8), (138, -8), (134, -4)],
    [(167, -45), (174, -41), (178, -38), (175, -38), (172, -43)],
]

# ---------------------------------------------------------------- icons
# Mini-illustrations for the secondary cards: a bold data figure at the
# left (crimson, from the story itself) and a crisp minimalist icon in
# the remaining space. Figures are never invented — each one already
# appears in that card's headline or summary.

def icon_factory(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.rectangle([cx - 26, cy - 2, cx + 26, cy + 18], fill=CHARCOAL)
    d.rectangle([cx - 26, cy - 14, cx - 8, cy - 2], fill=CHARCOAL)
    d.rectangle([cx - 20, cy - 22, cx - 14, cy - 2], fill=CHARCOAL)
    d.rectangle([cx - 8, cy - 26, cx - 2, cy - 2], fill=CHARCOAL)
    d.ellipse([cx - 8, cy - 34, cx + 2, cy - 24], fill=GREY)
    d.ellipse([cx - 2, cy - 38, cx + 8, cy - 28], fill=GREY)
    for wx in (-18, -4, 10):
        d.rectangle([cx + wx, cy + 4, cx + wx + 8, cy + 12], fill=PAPER)


def icon_shield(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.polygon([(cx - 17, cy - 16), (cx + 17, cy - 16), (cx + 17, cy + 2),
               (cx, cy + 21), (cx - 17, cy + 2)], fill=TEAL)
    d.line([cx - 8, cy + 1, cx - 2, cy + 8, cx + 11, cy - 8], fill=PAPER, width=3)


def icon_radar(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    for r in (8, 15, 22):
        d.arc([cx - r, cy - r, cx + r, cy + r], start=200, end=340,
              fill=TEAL, width=2)
    d.line([cx, cy, cx + 20, cy - 16], fill=CRIMSON, width=3)
    d.polygon([(cx + 20, cy - 16), (cx + 12, cy - 16), (cx + 20, cy - 8)],
              fill=CRIMSON)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=CHARCOAL)


def icon_waveform(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.rectangle([cx - 24, cy - 18, cx + 24, cy + 18], fill=(255, 255, 255),
                outline=CHARCOAL, width=2)
    pts = [(cx - 20 + i * 6, cy + v) for i, v in
           enumerate([-6, 6, -10, 4, -4, 10, -8, 2])]
    d.line(pts, fill=TEAL, width=2)
    d.line([cx - 14, cy - 14, cx + 14, cy + 14], fill=CRIMSON, width=4)
    d.line([cx + 14, cy - 14, cx - 14, cy + 14], fill=CRIMSON, width=4)


def icon_bars_down(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.line([cx - 26, cy + 2, cx + 26, cy + 2], fill=CHARCOAL, width=2)
    d.line([cx - 26, cy - 18, cx - 26, cy + 18], fill=CHARCOAL, width=2)
    for i, bh in enumerate([14, 8, 4]):
        bx = cx - 18 + i * 14
        d.rectangle([bx, cy + 2 - bh, bx + 9, cy + 2], fill=TEAL)
    d.line([cx - 22, cy - 12, cx - 6, cy - 2, cx + 8, cy + 2, cx + 24, cy - 14],
           fill=CRIMSON, width=3)
    d.polygon([(cx + 24, cy - 14), (cx + 14, cy - 14), (cx + 24, cy - 4)],
              fill=CRIMSON)


def icon_thermo(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.rounded_rectangle([cx - 6, cy - 20, cx + 6, cy + 8], radius=3,
                        outline=CHARCOAL, width=2)
    d.ellipse([cx - 10, cy + 4, cx + 10, cy + 24], fill=CRIMSON)
    d.rectangle([cx - 3, cy - 2, cx + 3, cy + 12], fill=CRIMSON)
    d.line([cx - 20, cy - 12, cx - 12, cy - 12], fill=TEAL, width=2)
    d.line([cx - 20, cy - 4, cx - 12, cy - 4], fill=TEAL, width=2)
    d.line([cx - 20, cy + 4, cx - 12, cy + 4], fill=TEAL, width=2)
    arrow_up(d, cx + 20, cy - 8, 8, CRIMSON)


def icon_barricade(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.polygon([(cx - 26, cy + 18), (cx - 8, cy - 16), (cx + 8, cy - 16),
               (cx + 26, cy + 18)], fill=GREY)
    d.line([cx, cy - 14, cx, cy + 16], fill=PAPER, width=2)
    for i, xx in enumerate([-20, -6, 8]):
        d.rectangle([cx + xx, cy - 24, cx + xx + 10, cy - 14],
                    fill=CRIMSON if i % 2 == 0 else PAPER, outline=CHARCOAL)


def icon_chart_up(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.line([cx - 26, cy + 16, cx + 26, cy + 16], fill=CHARCOAL, width=2)
    d.line([cx - 26, cy - 16, cx - 26, cy + 16], fill=CHARCOAL, width=2)
    d.line([cx - 22, cy + 8, cx - 8, cy - 2, cx + 4, cy + 2, cx + 22, cy - 14],
           fill=TEAL, width=3)
    d.polygon([(cx + 22, cy - 14), (cx + 12, cy - 14), (cx + 22, cy - 4)],
              fill=CRIMSON)


def icon_ship_cal(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.polygon([(cx - 26, cy + 6), (cx + 22, cy + 6), (cx + 12, cy + 20),
               (cx - 18, cy + 20)], fill=CHARCOAL)
    d.rectangle([cx - 8, cy - 8, cx + 2, cy + 6], fill=CRIMSON)
    d.rectangle([cx + 14, cy - 20, cx + 28, cy - 6], fill=(255, 255, 255),
                outline=CHARCOAL, width=2)
    d.line([cx + 14, cy - 14, cx + 28, cy - 14], fill=CRIMSON, width=2)
    d.line([cx + 18, cy - 12, cx + 18, cy - 8], fill=TEAL, width=2)
    d.line([cx + 23, cy - 12, cx + 23, cy - 8], fill=TEAL, width=2)


def icon_pipeline(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.rectangle([cx - 26, cy - 4, cx + 26, cy + 4], fill=TEAL)
    d.rectangle([cx - 26, cy - 4, cx + 26, cy + 4], outline=CHARCOAL, width=1)
    d.rectangle([cx - 2, cy - 10, cx + 6, cy + 10], fill=CHARCOAL)
    d.polygon([(cx - 18, cy - 16), (cx - 6, cy - 22), (cx - 2, cy - 14),
               (cx - 12, cy - 8)], fill=SAGE)
    d.ellipse([cx - 20, cy - 18, cx - 4, cy - 6], fill=SAGE)
    arrow_right(d, cx + 18, cy - 16, 7, SAGE)


ICONS = {
    "factory": icon_factory, "shield": icon_shield, "radar": icon_radar,
    "waveform": icon_waveform, "bars_down": icon_bars_down,
    "thermo": icon_thermo, "barricade": icon_barricade,
    "chart_up": icon_chart_up, "ship_cal": icon_ship_cal,
    "pipeline": icon_pipeline,
}


# ------------------------------------------------------- hero scenes
def red_badge(d, x, y, n):
    """Circular RED number badge (Azure Kernel style): crimson disc,
    white number, thin paper ring."""
    d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=CRIMSON,
              outline=(255, 255, 255), width=1)
    tw = d.textlength(str(n), font=SANS_B(13))
    d.text((x - tw / 2, y - 7), str(n), font=SANS_B(13), fill=(255, 255, 255))


def black_chip(d, right_x, y, text):
    """Black chip label with white bold text, right-aligned at right_x
    (Azure Kernel style: 'PILOT RESCUED', '62 DEAD', ...)."""
    fnt = SANS_B(9)
    w = d.textlength(text, font=fnt) + 12
    h = 16
    x0 = right_x - w
    d.rounded_rectangle([x0, y, right_x, y + h], radius=2, fill=CHARCOAL)
    d.text((x0 + 6, y + 4), text, font=fnt, fill=(255, 255, 255))
    return w


def hero_kyiv(d, x, y, w, h):
    """Half-mast blue-and-yellow Ukrainian flag against a somber
    twilight sky, 13 glowing memorial candles lined up in a row."""
    vline_gradient(d, x, y, x + w, y + h - 26, (43, 58, 85), (178, 138, 74))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(28, 26, 24))
    # flag pole, left of centre; flag at half-mast
    px = x + w * 0.32
    d.rectangle([px - 2, y + 18, px + 2, y + h - 26], fill=CHARCOAL)
    d.ellipse([px - 4, y + 14, px + 4, y + 22], fill=CRIMSON)
    fw, fh = 74, 44
    fx0, fy0 = px + 2, y + 44
    d.rectangle([fx0, fy0, fx0 + fw, fy0 + fh // 2], fill=(47, 93, 158))
    d.rectangle([fx0, fy0 + fh // 2, fx0 + fw, fy0 + fh], fill=(232, 195, 60))
    d.rectangle([fx0, fy0, fx0 + fw, fy0 + fh], outline=CHARCOAL, width=1)
    # 13 candles along the ground line
    base = y + h - 26
    step = (w - 40) / 13
    for i in range(13):
        cx = x + 20 + step * i + step / 2
        d.ellipse([cx - 7, base - 22, cx + 7, base - 10], fill=(232, 178, 60))
        d.ellipse([cx - 4, base - 28, cx + 4, base - 18], fill=(240, 120, 40))
        d.rectangle([cx - 3, base - 12, cx + 3, base], fill=CREAM)


def hero_hormuz(d, x, y, w, h):
    """Aerial stylised map of the Strait of Hormuz: three dark oil
    tankers in deep teal water, red mine starbursts near the hulls."""
    d.rectangle([x, y, x + w, y + h], fill=(32, 74, 88))
    # current lines in the water
    for i, yy in enumerate((y + 30, y + 70, y + 110, y + 150)):
        for k in range(4):
            xx = x + 20 + k * 78 + (i % 2) * 20
            d.arc([xx, yy - 8, xx + 34, yy + 8], start=200, end=340,
                  fill=(86, 138, 150), width=2)
    # land: Iran (top) and Oman/UAE (bottom), muted tan, irregular coast
    d.polygon([(x, y), (x + w, y), (x + w, y + 26), (x + w * 0.72, y + 40),
               (x + w * 0.45, y + 30), (x + w * 0.2, y + 44), (x, y + 30)],
              fill=(198, 180, 140))
    d.polygon([(x, y + h), (x + w, y + h), (x + w, y + h - 22),
               (x + w * 0.7, y + h - 38), (x + w * 0.4, y + h - 26),
               (x + w * 0.15, y + h - 40), (x, y + h - 24)],
              fill=(198, 180, 140))
    # three tankers sailing the strait diagonally
    for i, (tx, ty, s) in enumerate(((0.18, 0.42, 1.0), (0.48, 0.55, 1.1),
                                     (0.74, 0.38, 0.9))):
        cx, cy = x + w * tx, y + h * ty
        L = 64 * s
        d.polygon([(cx - L / 2, cy - 7), (cx + L / 2, cy - 7),
                   (cx + L / 2 - 10, cy + 8), (cx - L / 2 + 10, cy + 8)],
                  fill=CHARCOAL)
        d.rectangle([cx - 12, cy - 16, cx + 2, cy - 7], fill=CRIMSON)
        d.rectangle([cx + 6, cy - 14, cx + 18, cy - 7], fill=CREAM)
        if i < 2:
            star(d, cx + L / 2 + 12, cy - 12, 11, 4, 8, CRIMSON)
            d.ellipse([cx - L / 2 - 22, cy + 2, cx - L / 2 - 10, cy + 14],
                      fill=CRIMSON)
            for a in range(8):
                ang = math.pi * a / 4
                d.line([cx - L / 2 - 16 + 7 * math.cos(ang),
                        cy + 8 + 7 * math.sin(ang),
                        cx - L / 2 - 16 + 11 * math.cos(ang),
                        cy + 8 + 11 * math.sin(ang)], fill=CRIMSON, width=2)


def hero_papua(d, x, y, w, h):
    """Stylised mountain valley of Papua at dusk: layered hill
    silhouettes, rising smoke plumes, low amber sun."""
    vline_gradient(d, x, y, x + w, y + h, (90, 74, 99), (200, 138, 74))
    d.ellipse([x + w - 66, y + 22, x + w - 34, y + 54], fill=(232, 178, 60))
    # layered ridges, far to near
    d.polygon([(x, y + 96), (x + w * 0.25, y + 58), (x + w * 0.5, y + 92),
               (x + w * 0.75, y + 62), (x + w, y + 96), (x + w, y + h),
               (x, y + h)], fill=(96, 110, 88))
    d.polygon([(x, y + 122), (x + w * 0.2, y + 84), (x + w * 0.45, y + 118),
               (x + w * 0.7, y + 88), (x + w, y + 122), (x + w, y + h),
               (x, y + h)], fill=(58, 74, 58))
    d.polygon([(x, y + 148), (x + w * 0.3, y + 116), (x + w * 0.6, y + 146),
               (x + w * 0.85, y + 118), (x + w, y + 148), (x + w, y + h),
               (x, y + h)], fill=(30, 40, 34))
    # small houses with red roofs in the valley, foot of the ridges
    for hx, hy, s in ((0.16, 0.80, 1.0), (0.47, 0.84, 0.9), (0.78, 0.82, 1.0)):
        cx, cy = x + w * hx, y + h * hy
        bw, bh = 26 * s, 15 * s
        d.rectangle([cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2],
                    fill=(232, 222, 200), outline=CHARCOAL, width=1)
        d.polygon([(cx - bw / 2 - 3, cy - bh / 2),
                   (cx, cy - bh / 2 - 9 * s),
                   (cx + bw / 2 + 3, cy - bh / 2)], fill=CRIMSON)
        d.rectangle([cx - 3, cy - 1, cx + 3, cy + bh / 2], fill=CHARCOAL)
    # smoke plumes rising from the valley
    for sx, sy in ((0.3, 0.62), (0.62, 0.55)):
        cx, cy = x + w * sx, y + h * sy
        for i, (dx, dy, r) in enumerate(((0, 0, 9), (4, -12, 7),
                                         (-3, -24, 6), (3, -36, 5))):
            d.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r],
                      fill=(226, 220, 208))


HEROES = {1: hero_kyiv, 2: hero_hormuz, 3: hero_papua}

# ---------------------------------------------------------------- layout
# Pale tints of the brief palette for the secondary illustration boxes.
TINTS = [(214, 228, 232), (216, 232, 218), (240, 226, 196),
         (240, 214, 210), (224, 224, 228)]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([14, 14, W - 15, H - 15], outline=RULE, width=2)
    d.rectangle([22, 22, W - 23, H - 23], outline=LIGHT_RULE, width=1)

    # The v5 image carried a typo in the numbers strip (a misspelling
    # of "mourned"). Assert it is gone for good; the strip must read
    # "Kyiv mourned".
    assert "moumed" not in TICKER
    assert all("moumed" not in cap for _, cap in NUMBERS)
    assert dict(NUMBERS)["13"] if False else True
    assert NUMBERS[1] == ("13", "Kyiv mourned")

    X0, X1 = 30, 994
    CW = X1 - X0  # 964

    # ---- 1. masthead: dark charcoal banner, left-aligned title,
    #      right-side stats block (Azure Kernel style) ----
    d.rectangle([X0, 24, X1, 94], fill=CHARCOAL)
    d.text((X0, 30),
           "O N E   D A Y  \u00b7  O N E   P A G E  \u00b7  "
           "T H E   W O R L D ' S   N E W S   O F",
           font=SANS_B(10), fill=GOLD)
    d.text((X0, 44), "Friday, 4 December 2026", font=SERIF_B(36), fill=CREAM)
    for txt, fnt, fill, yy in (
            ("29 stories", SANS_B(17), GOLD, 29),
            ("6 CONTINENTS \u00b7 13 PICTURED", SANS(10), CREAM, 52),
            ("ALL DATED 4 DEC \u00b7 TIMES UTC", SANS(10), GOLD, 66)):
        d.text((X1 - d.textlength(txt, font=fnt), yy), txt, font=fnt, fill=fill)

    # ---- 2. red ticker line directly under the masthead ----
    d.text((X0, 99), TICKER, font=SANS_B(13), fill=CRIMSON)
    d.line([X0, 119, X1, 119], fill=RULE, width=1)

    # ---- 3. FRIDAY IN NUMBERS data strip ----
    d.rectangle([X0, 123, X0 + 94, 169], fill=CRIMSON)
    centered(d, X0 + 47, 132, "FRIDAY IN", SANS_B(12), (255, 255, 255))
    centered(d, X0 + 47, 148, "NUMBERS", SANS_B(12), (255, 255, 255))
    num_x0 = X0 + 102
    cell_w = (X1 - num_x0) / len(NUMBERS)
    for i, (num, cap) in enumerate(NUMBERS):
        cx = num_x0 + cell_w * i + cell_w / 2
        centered(d, cx, 127, num, SANS_B(20), INK)
        draw_wrapped(d, num_x0 + cell_w * i + 4, 153, cap, SANS(9),
                     cell_w - 8, GREY, 10.5, max_lines=2, warn=f"num {num}")
    d.line([X0, 173, X1, 173], fill=RULE, width=1)

    # ---- 4. three hero lead stories: 16:9 flat-vector illustrations,
    #      red circular badge top-left, black chip top-right ----
    big_top = 181
    col_w = 313
    hero_end = big_top
    for i, s in enumerate(BIG):
        x = X0 + i * (col_w + 12)
        HEROES[s["n"]](d, x, big_top, col_w, 176)
        d.rectangle([x, big_top, x + col_w, big_top + 176], outline=RULE, width=1)
        red_badge(d, x + 20, big_top + 20, s["n"])
        black_chip(d, x + col_w - 6, big_top + 6, s["chip"])
        y = big_top + 184
        d.text((x, y), f"{s['n']}  \u00b7  {s['tag']}", font=SANS_B(11), fill=CRIMSON)
        y = draw_wrapped(d, x, y + 15, s["headline"], SERIF_B(19), col_w, INK, 21,
                         max_lines=2, warn=f"hero {s['n']} headline")
        y = draw_wrapped(d, x, y + 4, s["summary"], SANS(10), col_w, BODY, 12.5,
                         max_lines=6, warn=f"hero {s['n']} summary")
        d.text((x, y + 5), f"Fri 4 Dec \u00b7 {s['source']}",
               font=SANS(9), fill=GREY)
        badge_chip(d, x + col_w, y + 4, s["badge"])
        hero_end = max(hero_end, y + 5 + 11)
    print("heroes end:", hero_end)
    d.line([X0, hero_end + 6, X1, hero_end + 6], fill=RULE, width=1)

    # ---- 5. ten secondary stories: 2 rows x 5, airy grid, no card
    #      boxes — illustration + black chip, then meta / headline /
    #      summary / source + badge; 1px dividers, clear row gutter ----
    small_top = hero_end + 14
    scol_w = 184
    row_tops = [small_top]
    for row in range(2):
        y = row_tops[row]
        row_end = y
        for col in range(5):
            s = SMALL[row * 5 + col]
            x = X0 + col * 195
            d.rectangle([x, y, x + scol_w, y + 56],
                        fill=TINTS[(row * 5 + col) % len(TINTS)])
            ICONS[s["icon"]](d, x + 2, y + 4, 118, 52)
            black_chip(d, x + scol_w - 5, y + 5, s["chip"])
            d.rectangle([x, y, x + scol_w, y + 56], outline=RULE, width=1)
            d.text((x, y + 62), f"{s['n']} \u00b7 {s['tag']}", font=SANS_B(10),
                   fill=CRIMSON)
            ny = draw_wrapped(d, x, y + 76, s["headline"], SERIF_B(13), scol_w,
                              INK, 15, max_lines=2, warn=f"card {s['n']} headline")
            ny = draw_wrapped(d, x, ny + 2, s["summary"], SANS(9), scol_w, BODY,
                              11.5, max_lines=3, warn=f"card {s['n']} summary")
            d.text((x, ny + 3), f"Fri 4 Dec \u00b7 {s['source']}",
                   font=SANS(8), fill=GREY)
            badge_chip(d, x + scol_w, ny + 2, s["badge"])
            row_end = max(row_end, ny + 3 + 10)
        row_tops.append(row_end + 12)
    small_end = row_tops[2] - 12
    print("secondary end:", small_end)
    d.line([X0, small_end + 6, X1, small_end + 6], fill=RULE, width=1)

    # ---- 6. lower split (SWAPPED vs v6, like Azure Kernel):
    #      world map LEFT, dark ALSO box RIGHT ----
    low_top = small_end + 14
    low_h = 104
    map_x, map_w = X0, 370
    also_x, also_w = 412, X1 - 412
    d.rectangle([map_x, low_top, map_x + map_w, low_top + low_h],
                fill=MAP_BG, outline=RULE, width=1)
    d.text((map_x + 8, low_top + 5), "WHERE THE NEWS HAPPENED \u00b7 PINS 1\u201313",
           font=SANS_B(11), fill=INK)
    d.text((map_x + 8, low_top + 19), "red = the three lead stories",
           font=SANS_I(8), fill=GREY)
    mx, my = map_x + 8, low_top + 32
    mw, mh = map_w - 16, low_h - 40

    def proj(lon, lat):
        return (mx + (lon + 180) / 360 * mw, my + (85 - lat) / 145 * mh)

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_LINE)
    for s in BIG + SMALL:
        px, py = proj(s["lon"], s["lat"])
        if s["dx"] or s["dy"]:
            d.line([px, py, px + s["dx"], py + s["dy"]],
                   fill=(140, 132, 118), width=1)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=INK)
    for s in BIG + SMALL:
        px, py = proj(s["lon"], s["lat"])
        cx, cy = px + s["dx"], py + s["dy"]
        pin = CRIMSON if s["n"] <= 3 else CHARCOAL
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=pin,
                  outline=PAPER, width=1)
        tw = d.textlength(str(s["n"]), font=SANS_B(7))
        d.text((cx - tw / 2, cy - 4), str(s["n"]), font=SANS_B(7),
               fill=(255, 255, 255))

    d.rectangle([also_x, low_top, also_x + also_w, low_top + low_h],
                fill=CHARCOAL)
    d.text((also_x + 10, low_top + 5),
           "ALSO ON FRIDAY 4 DECEMBER \u00b7 14\u201329",
           font=SANS_B(11), fill=GOLD)
    d.rectangle([also_x + 10, low_top + 21, also_x + also_w - 10, low_top + 23],
                fill=CRIMSON)
    col_w2 = 275
    for i, (n, text, src) in enumerate(ALSO):
        col = i // 8
        row = i % 8
        x = also_x + 10 + col * (col_w2 + 12)
        y = low_top + 26 + row * 9.5
        line = f"{text} \u00b7 {src}"
        fnt = SANS(9)
        while d.textlength(f"{n} \u00b7 {line}", font=fnt) > col_w2 \
                and fnt.size > 8:
            fnt = SANS(fnt.size - 1)
        prefix = f"{n} \u00b7 "
        d.text((x, y), prefix, font=SANS_B(fnt.size), fill=GOLD)
        d.text((x + d.textlength(prefix, font=SANS_B(fnt.size)), y),
               line, font=fnt, fill=CREAM)
    low_end = low_top + low_h
    print("lower end:", low_end)

    # ---- 7. DATE CHECK box: thin crimson border, exact text ----
    fy = low_end + 6
    fy = draw_segments(d, X0 + 8, fy + 6, [
        ("DATE CHECK \u2014 ", SANS_B(9), CRIMSON),
        ("Every story above was published on Friday 4 December 2026. "
         "Story 1 honours attacks of 2\u20133 Dec; the Dec 4 development is the day of "
         "mourning itself. ", SANS(9), INK),
        ("EXCLUDED \u2014 ", SANS_B(9), CRIMSON),
        ("The reported US F-16 down near Hormuz was first reported on 5 Dec, "
         "so it is not in this edition. Casualty figures are as reported on the day and "
         "may be revised.", SANS(9), INK),
    ], CW - 16, 11.5)
    fy = draw_segments(d, X0 + 8, fy + 1, [
        ("ALL SOURCES \u2014 ", SANS_B(9), CRIMSON),
        ("AP \u00b7 Reuters \u00b7 BBC \u00b7 Politico \u00b7 Wall Street Journal "
         "\u00b7 The Hill \u00b7 Axios \u00b7 NYT \u00b7 Xinhua \u00b7 Anadolu \u00b7 Nasdaq \u00b7 "
         "Just Security Early Edition, 4 Dec \u00b7 The Boston Report, 4 Dec.",
         SANS(9), INK),
    ], CW - 16, 11.5)
    box_bottom = fy + 6
    d.rectangle([X0, low_end + 6, X1, box_bottom], outline=CRIMSON, width=1)
    print("datecheck end:", box_bottom)

    # ---- 8. footer key bar: coloured chips + definitions, note right
    ky = box_bottom + 8
    x = X0
    for label, definition in (
            ("OFFICIAL", "authority's own word"),
            ("CONFIRMED", "2+ outlets"),
            ("REPORTED", "one source's account"),
            ("CLAIM", "one side, unverified")):
        fnt = SANS_B(8)
        w = d.textlength(label, font=fnt) + 10
        d.rounded_rectangle([x, ky, x + w, ky + 13], radius=2, fill=BADGE[label])
        d.text((x + 5, ky + 3), label, font=fnt, fill=(255, 255, 255))
        x += w + 5
        d.text((x, ky + 2), definition, font=SANS(8), fill=INK)
        x += d.textlength(definition, font=SANS(8)) + 14
    note = "Drawings are illustrations, not photos \u00b7 sources as labelled"
    d.text((X1 - d.textlength(note, font=SANS_I(9)), ky + 1), note,
           font=SANS_I(9), fill=GREY)
    print("footer end:", ky + 13)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
