#!/usr/bin/env python3
"""Render entry.png v2 — 'Sum up 4 December's world news in one image'.

Winner-template rebuild (29 stories, 13 drawn scenes): dense illustrated
front page — dark masthead, FRIDAY IN NUMBERS strip, 3 big headline cards
+ 10 small cards, ALSO list, numbered world map, footer with DATE CHECK /
EXCLUDED / ALL SOURCES and a status-badge legend.

All headlines verified against published reporting from Friday 4 December
2026 (see brief.md for per-story sources). Nothing invented: no made-up
quotes, numbers or events. No network, no randomness, no timestamps —
re-running this script produces byte-identical output.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (26, 24, 20)
RED = (155, 27, 27)
GREY = (96, 90, 80)
RULE = (26, 24, 20)
LIGHT_RULE = (198, 190, 175)
MAP_BG = (233, 229, 220)
LAND = (206, 196, 176)
LAND_LINE = (150, 138, 118)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    p = os.path.join(FONT_DIR, name)
    if os.path.exists(p):
        return ImageFont.truetype(p, size)
    return ImageFont.load_default()


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_I = lambda s: font("DejaVuSans-Oblique.ttf", s)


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


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, lh, max_lines=None):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def centered(draw, cx, y, text, fnt, fill):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- icons
def star(d, cx, cy, r1, r2, n, fill):
    pts = []
    for i in range(2 * n):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


def icon_candle(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.line([x + 8, cy + 16, x + w - 8, cy + 16], fill=INK, width=2)
    d.rectangle([cx - 26, cy - 2, cx - 16, cy + 16], fill=INK)
    d.rectangle([cx + 16, cy - 10, cx + 26, cy + 16], fill=INK)
    d.ellipse([cx - 26, cy - 18, cx - 16, cy - 4], fill=RED)
    d.ellipse([cx + 16, cy - 26, cx + 26, cy - 12], fill=RED)


def icon_tanker(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.polygon([(x + 10, cy + 4), (x + w - 10, cy + 4), (x + w - 26, cy + 22),
               (x + 26, cy + 22)], fill=INK)
    d.rectangle([cx - 22, cy - 8, cx - 8, cy + 4], fill=RED)
    d.rectangle([cx - 4, cy - 8, cx + 10, cy + 4], fill=GREY)
    d.rectangle([cx + 14, cy - 8, cx + 24, cy + 4], fill=RED)
    star(d, cx + 34, cy - 16, 12, 5, 8, RED)


def icon_mountains(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.ellipse([x + w - 34, y + 2, x + w - 18, y + 18], fill=RED)
    d.polygon([(x + 6, cy + 18), (cx - 8, cy - 14), (cx + 10, cy + 18)], fill=INK)
    d.polygon([(cx - 2, cy + 18), (cx + 22, cy - 6), (x + w - 6, cy + 18)], fill=GREY)


def icon_atom(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    r = min(w, h) / 2 - 4
    d.ellipse([cx - r, cy - r * 0.45, cx + r, cy + r * 0.45], outline=INK, width=2)
    d.ellipse([cx - r * 0.45, cy - r, cx + r * 0.45, cy + r], outline=INK, width=2)
    d.ellipse([cx - r * 0.8, cy - r * 0.8, cx + r * 0.8, cy + r * 0.8], outline=GREY, width=2)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED)


def icon_shield(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.polygon([(cx - 16, cy - 16), (cx + 16, cy - 16), (cx + 16, cy + 2),
               (cx, cy + 20), (cx - 16, cy + 2)], fill=INK)
    d.line([cx - 8, cy + 1, cx - 2, cy + 8, cx + 10, cy - 8], fill=PAPER, width=3)


def icon_missile(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.polygon([(cx - 18, cy + 12), (cx + 2, cy - 18), (cx + 12, cy - 8),
               (cx - 8, cy + 18)], fill=INK)
    d.polygon([(cx - 18, cy + 12), (cx - 26, cy + 22), (cx - 8, cy + 18)], fill=RED)
    d.polygon([(cx + 2, cy - 18), (cx + 10, cy - 24), (cx + 12, cy - 8)], fill=GREY)


def icon_chat(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.rounded_rectangle([cx - 26, cy - 16, cx + 26, cy + 10], radius=6,
                        outline=INK, width=2)
    d.polygon([(cx - 14, cy + 10), (cx - 20, cy + 20), (cx - 4, cy + 10)], fill=INK)
    d.line([cx - 12, cy - 8, cx + 12, cy + 2], fill=RED, width=3)
    d.line([cx + 12, cy - 8, cx - 12, cy + 2], fill=RED, width=3)


def icon_chart_down(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.line([cx - 26, cy + 16, cx + 26, cy + 16], fill=INK, width=2)
    d.line([cx - 26, cy - 16, cx - 26, cy + 16], fill=INK, width=2)
    for i, bh in enumerate([22, 16, 10]):
        bx = cx - 18 + i * 14
        d.rectangle([bx, cy + 16 - bh, bx + 9, cy + 16], fill=GREY)
    d.line([cx - 22, cy - 12, cx - 6, cy - 2, cx + 8, cy + 2, cx + 24, cy - 14],
           fill=RED, width=3)
    d.polygon([(cx + 24, cy - 14), (cx + 14, cy - 14), (cx + 24, cy - 4)], fill=RED)


def icon_thermo(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.rounded_rectangle([cx - 6, cy - 20, cx + 6, cy + 8], radius=3,
                        outline=INK, width=2)
    d.ellipse([cx - 10, cy + 4, cx + 10, cy + 24], fill=RED)
    d.rectangle([cx - 3, cy - 2, cx + 3, cy + 12], fill=RED)
    d.line([cx + 12, cy - 14, cx + 18, cy - 14], fill=INK, width=2)
    d.line([cx + 12, cy - 6, cx + 18, cy - 6], fill=INK, width=2)
    d.line([cx + 12, cy + 2, cx + 18, cy + 2], fill=INK, width=2)


def icon_road(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.polygon([(cx - 26, cy + 18), (cx - 8, cy - 16), (cx + 8, cy - 16),
               (cx + 26, cy + 18)], fill=GREY)
    d.line([cx, cy - 14, cx, cy + 16], fill=PAPER, width=2)
    for i, xx in enumerate([-20, -6, 8]):
        d.rectangle([cx + xx, cy - 22, cx + xx + 10, cy - 12],
                    fill=RED if i % 2 == 0 else PAPER, outline=INK)


def icon_chart_up(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.line([cx - 26, cy + 16, cx + 26, cy + 16], fill=INK, width=2)
    d.line([cx - 26, cy - 16, cx - 26, cy + 16], fill=INK, width=2)
    d.line([cx - 22, cy + 8, cx - 8, cy - 2, cx + 4, cy + 2, cx + 22, cy - 14],
           fill=INK, width=3)
    d.polygon([(cx + 22, cy - 14), (cx + 12, cy - 14), (cx + 22, cy - 4)], fill=RED)


def icon_ship(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.polygon([(x + 8, cy + 6), (x + w - 8, cy + 6), (x + w - 24, cy + 20),
               (x + 24, cy + 20)], fill=INK)
    d.rectangle([cx - 6, cy - 8, cx + 4, cy + 6], fill=RED)
    d.ellipse([cx + 8, cy - 20, cx + 20, cy - 8], fill=GREY)
    d.ellipse([cx + 18, cy - 16, cx + 28, cy - 6], fill=GREY)


def icon_leaf(d, x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    d.polygon([(cx - 18, cy + 12), (cx - 16, cy - 12), (cx + 4, cy - 18),
               (cx + 18, cy - 2), (cx + 8, cy + 14)], fill=INK)
    d.line([cx - 14, cy + 10, cx + 14, cy - 12], fill=PAPER, width=2)
    d.line([cx + 16, cy + 12, cx + 26, cy + 20], fill=INK, width=2)


ICONS = {
    "candle": icon_candle, "tanker": icon_tanker, "mountains": icon_mountains,
    "atom": icon_atom, "shield": icon_shield, "missile": icon_missile,
    "chat": icon_chat, "chart_down": icon_chart_down, "thermo": icon_thermo,
    "road": icon_road, "chart_up": icon_chart_up, "ship": icon_ship,
    "leaf": icon_leaf,
}

# ---------------------------------------------------------------- data
NUMBERS = [
    ("62", "Papua dead"),
    ("13", "Kyiv mourned"),
    ("3", "tankers hit mines"),
    ("5", "Sarov dead"),
    ("-6,000", "US payrolls"),
    ("+2.05\u00b0C", "November warming"),
    ("$6bn", "Anthropic buying, est."),
]

BIG = [
    {
        "n": 1, "tag": "KYIV \u00b7 WAR", "icon": "candle", "bg": (214, 196, 160),
        "headline": "Kyiv falls silent for its 13 dead",
        "summary": ("Flags at half-mast as Kyiv mourns 13 civilians killed in Russian "
                    "strikes on Dec 2\u20133; prosecutors later put the toll at 14, with 88 hurt."),
        "why": "Three days of daylight strikes made the capital's grief the day's defining image.",
        "source": "Kyiv City / Reuters", "badge": "CONFIRMED",
        "lon": 30.5, "lat": 50.4, "dx": 0, "dy": 0,
    },
    {
        "n": 2, "tag": "HORMUZ \u00b7 CONFLICT", "icon": "tanker", "bg": (196, 196, 205),
        "headline": "Iran says 3 tankers hit mines in Hormuz",
        "summary": ("The Guards say three tankers hit mines since Thursday night and caught "
                    "fire. No ships named; Reuters and AP could not verify it."),
        "why": "Even unverified claims in the world's busiest oil chokepoint move markets and raise war risk.",
        "source": "IRGC via Reuters / Xinhua", "badge": "CLAIM",
        "lon": 56.5, "lat": 26.5, "dx": 0, "dy": 0,
    },
    {
        "n": 3, "tag": "PAPUA \u00b7 UNREST", "icon": "mountains", "bg": (198, 214, 190),
        "headline": "Papua unrest death toll rises to 62",
        "summary": ("At least 62 died in two days of unrest across Papua, 39 in Wamena; "
                    "about 11,000 have been displaced."),
        "why": "The deadliest unrest in Papua in years tests Jakarta's grip on the region.",
        "source": "AP / The Boston Report", "badge": "CONFIRMED",
        "lon": 138.9, "lat": -4.1, "dx": 0, "dy": 0,
    },
]

SMALL = [
    {
        "n": 4, "tag": "RUSSIA", "icon": "atom", "bg": (222, 205, 190),
        "headline": "Blast kills 5 at Russia's nuclear arms centre",
        "summary": "Five staff died in a powder blast; radiation normal, officials say.",
        "source": "Reuters / BBC", "badge": "OFFICIAL",
        "lon": 43.3, "lat": 54.9, "dx": 6, "dy": -4,
    },
    {
        "n": 5, "tag": "MIDDLE EAST", "icon": "shield", "bg": (190, 205, 222),
        "headline": "International force nears Gaza deployment",
        "summary": "Up to 500 troops from Morocco, Kosovo and Albania in 60 days.",
        "source": "The Boston Report", "badge": "REPORTED",
        "lon": 34.5, "lat": 31.5, "dx": -2, "dy": 10,
    },
    {
        "n": 6, "tag": "MIDDLE EAST", "icon": "missile", "bg": (222, 198, 190),
        "headline": "Houthi strike kills Syria's navy chief",
        "summary": "Houthis hit a Saudi base, killing Syria's navy chief, three officers.",
        "source": "AP / Just Security", "badge": "REPORTED",
        "lon": 44.2, "lat": 15.3, "dx": 12, "dy": 8,
    },
    {
        "n": 7, "tag": "EUROPE", "icon": "chat", "bg": (210, 205, 222),
        "headline": "Kremlin call transcript denounced as fake",
        "summary": "London and Paris reject a transcript Moscow read out.",
        "source": "Politico / AP", "badge": "CONFIRMED",
        "lon": -0.1, "lat": 51.5, "dx": 0, "dy": 0,
    },
    {
        "n": 8, "tag": "UNITED STATES", "icon": "chart_down", "bg": (200, 214, 200),
        "headline": "US payrolls fall 6,000; jobless rate 4.0%",
        "summary": "Hiring slipped in November, the Labor Dept. said.",
        "source": "Labor Dept. / TBR", "badge": "OFFICIAL",
        "lon": -77.0, "lat": 38.9, "dx": -10, "dy": 8,
    },
    {
        "n": 9, "tag": "CLIMATE", "icon": "thermo", "bg": (222, 200, 190),
        "headline": "November: the first month past 2\u00b0C",
        "summary": "November ran ~2.05\u00b0C above pre-industrial levels.",
        "source": "Copernicus / TBR", "badge": "REPORTED",
        "lon": -20.0, "lat": 10.0, "dx": 0, "dy": 0,
    },
    {
        "n": 10, "tag": "MIDDLE EAST", "icon": "road", "bg": (222, 214, 190),
        "headline": "Hezbollah backers block Beirut roads in clashes",
        "summary": "Supporters blocked roads in clashes; PM Salam vows no tolerance.",
        "source": "The Boston Report", "badge": "REPORTED",
        "lon": 35.5, "lat": 33.9, "dx": -20, "dy": -1,
    },
    {
        "n": 11, "tag": "TECH", "icon": "chart_up", "bg": (190, 205, 222),
        "headline": "Anthropic joins the Nasdaq-100 on Dec. 21",
        "summary": "Index funds may buy ~$6bn as the AI lab enters the index.",
        "source": "Nasdaq / TBR", "badge": "OFFICIAL",
        "lon": -74.0, "lat": 40.7, "dx": 0, "dy": 0,
    },
    {
        "n": 12, "tag": "CLIMATE", "icon": "ship", "bg": (196, 210, 222),
        "headline": "Shipping carbon-price talks end with no deal",
        "summary": "U.N. talks collapse; any carbon price for shipping slips to 2029.",
        "source": "Reuters", "badge": "REPORTED",
        "lon": -0.1, "lat": 51.5, "dx": -16, "dy": 7,
    },
    {
        "n": 13, "tag": "AMERICAS", "icon": "leaf", "bg": (198, 222, 200),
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


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([14, 14, W - 15, H - 15], outline=RULE, width=2)
    d.rectangle([22, 22, W - 23, H - 23], outline=LIGHT_RULE, width=1)

    X0, X1 = 30, 994
    CW = X1 - X0  # 964

    # ---- masthead ----
    centered(d, W // 2, 30, "T H E   W O R L D   I N   O N E   I M A G E", SANS_B(15), RED)
    centered(d, W // 2, 50, "Friday, 4 December 2026", SERIF_B(46), INK)
    centered(d, W // 2, 106,
             "29 SOURCED STORIES  \u00b7  13 DRAWN SCENES  \u00b7  6 CONTINENTS  \u00b7  ALL TIMES UTC",
             SANS(12), GREY)
    d.line([X0, 126, X1, 126], fill=RULE, width=2)
    d.line([X0, 130, X1, 130], fill=RULE, width=1)

    # ---- FRIDAY IN NUMBERS ----
    d.text((X0, 138), "FRIDAY IN NUMBERS", font=SANS_B(11), fill=RED)
    cell_w = CW / len(NUMBERS)
    for i, (num, cap) in enumerate(NUMBERS):
        cx = X0 + cell_w * i + cell_w / 2
        centered(d, cx, 152, num, SANS_B(23), INK)
        draw_wrapped(d, X0 + cell_w * i + 4, 180, cap, SANS(9), cell_w - 8,
                     GREY, 11, max_lines=2)
    d.line([X0, 206, X1, 206], fill=RULE, width=1)

    # ---- 3 big cards ----
    big_top = 214
    col_w = 313
    for i, s in enumerate(BIG):
        x = X0 + i * (col_w + 12)
        d.rectangle([x, big_top, x + col_w, big_top + 88], fill=s["bg"])
        ICONS[s["icon"]](d, x, big_top, col_w, 88)
        d.rectangle([x, big_top, x + col_w, big_top + 88], outline=RULE, width=1)
        y = big_top + 96
        d.text((x, y), f"{s['n']}  \u00b7  {s['tag']}", font=SANS_B(11), fill=RED)
        y = draw_wrapped(d, x, y + 16, s["headline"], SERIF_B(20), col_w, INK, 24,
                         max_lines=2)
        y = draw_wrapped(d, x, y + 4, s["summary"], SANS(12), col_w, (58, 54, 46), 15,
                         max_lines=3)
        y = draw_wrapped(d, x, y + 4, "Why it matters: " + s["why"], SANS_I(11),
                         col_w, (58, 54, 46), 14, max_lines=2)
        d.text((x, y + 4), f"Fri 4 Dec \u00b7 {s['source']} \u00b7 {s['badge']}",
               font=SANS_B(9), fill=GREY)
    d.line([X0, 474, X1, 474], fill=RULE, width=1)

    # ---- 10 small cards: 2 rows x 5 cols ----
    small_top = 482
    scol_w = 184
    for i, s in enumerate(SMALL):
        col = i % 5
        row = i // 5
        x = X0 + col * (scol_w + 10)
        y = small_top + row * 128
        d.rectangle([x, y, x + scol_w, y + 36], fill=s["bg"])
        ICONS[s["icon"]](d, x, y, scol_w, 36)
        d.rectangle([x, y, x + scol_w, y + 36], outline=RULE, width=1)
        d.text((x, y + 41), f"{s['n']} \u00b7 {s['tag']}", font=SANS_B(10), fill=RED)
        ny = draw_wrapped(d, x, y + 56, s["headline"], SERIF_B(13), scol_w, INK, 15,
                          max_lines=2)
        ny = draw_wrapped(d, x, ny + 2, s["summary"], SANS(10), scol_w, (58, 54, 46),
                          12, max_lines=2)
        d.text((x, ny + 2), f"Fri 4 Dec \u00b7 {s['source']} \u00b7 {s['badge']}",
               font=SANS(8), fill=GREY)
    d.line([X0, 740, X1, 740], fill=RULE, width=1)

    # ---- ALSO list (left) + world map (right) ----
    also_x, also_w = X0, 618
    map_x, map_y, map_w, map_h = 664, 748, 330, 130
    d.text((also_x, 748), "ALSO ON FRIDAY 4 DECEMBER", font=SANS_B(12), fill=INK)
    d.text((map_x, 748), "WHERE THE NEWS HAPPENED", font=SANS_B(12), fill=INK)
    col_w2 = (also_w - 12) // 2
    for i, (n, text, src) in enumerate(ALSO):
        col = i // 8
        row = i % 8
        x = also_x + col * (col_w2 + 12)
        y = 766 + row * 14
        line = f"{n} \u00b7 {text} \u00b7 {src}"
        fnt = SANS(10)
        while d.textlength(line, font=fnt) > col_w2 and fnt.size > 8:
            fnt = SANS(fnt.size - 1)
        d.text((x, y), line, font=fnt, fill=INK)

    # map
    d.rectangle([map_x, map_y + 18, map_x + map_w, map_y + map_h], fill=MAP_BG,
                outline=RULE, width=1)
    mx, my = map_x, map_y + 18
    mw, mh = map_w, map_h - 18

    def proj(lon, lat):
        return (mx + (lon + 180) / 360 * mw, my + (85 - lat) / 145 * mh)

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_LINE)
    # pass 1: leader lines + true-position dots (under the numbered circles)
    for s in BIG + SMALL:
        px, py = proj(s["lon"], s["lat"])
        if s["dx"] or s["dy"]:
            d.line([px, py, px + s["dx"], py + s["dy"]], fill=GREY, width=1)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=INK)
    # pass 2: numbered pins
    for s in BIG + SMALL:
        px, py = proj(s["lon"], s["lat"])
        cx, cy = px + s["dx"], py + s["dy"]
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED, outline=PAPER, width=1)
        tw = d.textlength(str(s["n"]), font=SANS_B(8))
        d.text((cx - tw / 2, cy - 5), str(s["n"]), font=SANS_B(8), fill=(255, 255, 255))

    # ---- footer ----
    fy = 886
    d.line([X0, fy, X1, fy], fill=RULE, width=2)
    fy += 6
    fy = draw_wrapped(
        d, X0, fy,
        "DATE CHECK \u2014 Every story above was published on Friday 4 December 2026. "
        "Story 1 honours attacks of 2\u20133 Dec; the Dec 4 development is the day of "
        "mourning itself.",
        SANS(10), CW, INK, 12)
    fy = draw_wrapped(
        d, X0, fy + 1,
        "EXCLUDED \u2014 The reported US F-16 down near Hormuz was first reported on 5 Dec, "
        "so it is not in this edition. Casualty figures are as reported on the day and "
        "may be revised.",
        SANS(10), CW, INK, 12)
    fy = draw_wrapped(
        d, X0, fy + 1,
        "ALL SOURCES \u2014 AP \u00b7 Reuters \u00b7 BBC \u00b7 Politico \u00b7 Wall Street Journal "
        "\u00b7 The Hill \u00b7 Axios \u00b7 NYT \u00b7 Xinhua \u00b7 Anadolu \u00b7 Nasdaq \u00b7 "
        "Just Security Early Edition, 4 Dec \u00b7 The Boston Report, 4 Dec.",
        SANS(10), CW, INK, 12)
    fy = draw_wrapped(
        d, X0, fy + 1,
        "CONFIRMED = verified by officials or several outlets  \u00b7  OFFICIAL = government "
        "or company statement  \u00b7  REPORTED = reported by a named outlet  \u00b7  CLAIM = "
        "one side's claim, not independently verified.",
        SANS(10), CW, INK, 12)
    centered(d, W // 2, fy + 3,
             "All pictures are hand-drawn editorial illustrations, not photographs. "
             "Figures as reported on the day; nothing invented.",
             SANS_I(10), GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
