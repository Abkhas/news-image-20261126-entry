#!/usr/bin/env python3
"""Thursday 26 November 2026 — one page of world news (n26 v5, fresh rewrite).

Renders a 1024x1024 broadsheet to entry.png. Deterministic: no random
numbers, no network, no timestamps. Pure PIL.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (26, 26, 26)
SOFT = (90, 84, 70)
RED = (168, 22, 33)
NAVY = (22, 32, 58)
CREAM = (250, 246, 236)
LINE = (200, 190, 170)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def f(path, px):
    return ImageFont.truetype(path, px)


# ---------------------------------------------------------------- data
DAY = "THURSDAY 26 NOVEMBER 2026"
DEK = ("A nor\u2019easter grounds the 100th Macy\u2019s parade \u2014 a refinery burns "
       "in Jazan, the EU summit ends with no deal, and all three NFL games "
       "end in the final minute")

REGIONS = [
    ("N. AMERICA", 11, (30, 122, 52)),
    ("EUROPE", 13, (106, 63, 181)),
    ("MIDDLE EAST", 8, (194, 94, 0)),
    ("S. ASIA", 2, (14, 124, 123)),
    ("EAST ASIA", 2, (122, 74, 33)),
    ("SE ASIA", 4, (107, 122, 30)),
    ("OCEANIA", 2, (74, 107, 138)),
    ("AFRICA", 3, (184, 134, 11)),
    ("LATIN AMERICA", 2, (160, 61, 45)),
]

TIMELINE = [
    ("01:37", "Brent $94.71, WTI $84.03"),
    ("03:47", "Riyadh missiles intercepted"),
    ("14:00", "Game 3 starts, Geneva"),
    ("15:00", "Wind warning, Manhattan"),
    ("16:45", "Europa early: Plze\u0148 4-0"),
    ("18:00", "Bears\u2013Lions kickoff"),
    ("19:00", "Europa late: Milan 4-2"),
    ("20:10", "Brent settles $96.57"),
]

# Each hero: (scene, kicker, head, body, tag, source)
HEROES = [
    ("storm", "NEW YORK \u00b7 10:00 ET",
     "A nor\u2019easter grounds the 100th parade",
     "Gusts to 70 mph; ~900,000 lose power; 451 flights cancelled, parade Sat.",
     "CONFIRMED", "NWS \u00b7 Reuters"),
    ("riyadh", "RIYADH \u00b7 03:47 UTC",
     "Riyadh intercepts Houthi missiles",
     "Coalition says two ballistic missiles destroyed; PIF tower damaged.",
     "REPORTED", "Coalition \u00b7 AFP"),
    ("mumbai", "MUMBAI \u00b7 26/11",
     "India marks 18 years since 26/11",
     "Tributes in Mumbai; nation marks 77 years of the Constitution.",
     "OFFICIAL", "PIB \u00b7 MEA"),
    ("chess", "GENEVA \u00b7 15:00 CET",
     "Game 3 ends in a draw",
     "Sindarov White, Berlin, 60 moves; level 1.5\u20131.5, rest day Fri.",
     "CONFIRMED", "FIDE \u00b7 ChessBase"),
]

STATS = [
    ("70 MPH", "GUSTS, EAST COAST"),
    ("2", "MISSILES AT RIYADH"),
    ("18 YRS", "SINCE 26/11"),
    ("1.5\u20131.5", "GUKESH\u2013SINDAROV"),
    ("\u20ac1.58TN", "EU BUDGET, NO DEAL"),
    ("$96.57", "BRENT, 3-WEEK HIGH"),
    ("451", "FLIGHTS CANCELLED"),
]

TAGDEF = [
    ("CLAIM", "one party asserts it", (106, 63, 181)),
    ("OFFICIAL", "an official source", (30, 90, 168)),
    ("REPORTED", "outlets report it", (168, 110, 0)),
    ("CONFIRMED", "verified", (30, 122, 52)),
    ("ONGOING", "still developing", (198, 60, 20)),
]
TAGCOL = {name: col for name, _, col in TAGDEF}

# Each grid card: (scene, kicker, head, body, tag, source)
GRID = [
    ("eu", "BRUSSELS \u00b7 EU SUMMIT",
     "EU summit ends, no deal",
     "\u20ac1.58tn plan, \u20ac45bn loan: Dec 17\u201318.",
     "OFFICIAL", "Consilium \u00b7 Reuters"),
    ("flame", "BANGKOK \u00b7 FIRE",
     "Refinery blast injures 9",
     "Bangchak blast; 3 critical, 120k bpd halted.",
     "CONFIRMED", "AP \u00b7 Reuters"),
    ("drone", "KUWAIT \u00b7 DRONES",
     "Drone attack kills 2",
     "Iran blamed; 2 technicians dead.",
     "CLAIM", "Reuters \u00b7 CNN"),
    ("bars", "SINGAPORE \u00b7 MARKETS",
     "Brent settles at $96.57",
     "Brent $96.57, 3-wk high; WTI no settle.",
     "CONFIRMED", "Reuters"),
    ("football", "DETROIT \u00b7 NFL",
     "Three late finishes",
     "Bears 39\u201335, Eagles 39\u201338, Bills 13\u201310.",
     "CONFIRMED", "NFL \u00b7 Reuters"),
    ("soccer", "PIRAEUS \u00b7 FOOTBALL",
     "Milan rally; Palace win late",
     "Milan 4\u20132 from 2\u20130 down; Palace 2\u20131, McNeil 81\u2019.",
     "CONFIRMED", "UEFA"),
    ("flame", "JAZAN \u00b7 SAUDI ARABIA",
     "Jazan attack kills worker",
     "Houthi projectile; 1 Nepali dead, ops halted.",
     "REPORTED", "Reuters \u00b7 CNN"),
    ("bars", "SEOUL \u00b7 MARKETS",
     "KOSPI steadies after the rout",
     "+0.29% to 4,711.21; Bank of Korea lifts rates.",
     "CONFIRMED", "Korea Exchange \u00b7 Yonhap"),
    ("paris", "PARIS \u00b7 PROTEST",
     "Paris students march",
     "Bastille to Panth\u00e9on, 14:00; 150,000 places.",
     "REPORTED", "Sortiraparis \u00b7 franceinfo"),
    ("tube", "LONDON \u00b7 STRIKE",
     "Tube drivers strike",
     "RMT walkout from noon; first of eight.",
     "CONFIRMED", "TfL \u00b7 Time Out"),
]

# ALSO ON: three columns of eleven short lines.
ALSO_ON = [
    ["Wind warning, NYC", "NBC airs 2025 rerun", "Ras Tanura halted",
     "Kuwait drones kill 2", "Gukesh draw 1.5\u20131.5", "EU summit: no deal",
     "Riyadh drones down", "451 flights grounded", "70m flood warnings",
     "Philly parade on TV", "Pacifica pier falls"],
    ["Brent $96.57 high", "Bangkok blast 9 hurt", "Sinner out AO 2027",
     "Flinders: 6 homes", "Milan 4\u20132 comeback",
     "NFL 3 late finishes", "US markets shut Thu", "KOSPI, Nikkei up",
     "Paris march: 2,000", "Tube: RMT strike", "26/11: 166 killed"],
    ["Grain ships hit", "Katz: 1m Gazans", "Brazil postal strike",
     "Sheinbaum vs DEA", "de Cos to lead ECB", "ECB: Dec hike",
     "Bissau vote delayed", "Mackenzie guilty", "Ebola tops 12,021",
     "Jazan hit; 1 killed", "900k lose power"],
]
ALSO_DOTS = [
    [(30, 122, 52)] * 11,
    [(168, 110, 0), (198, 60, 20), (30, 90, 168), (198, 60, 20),
     (30, 90, 168), (30, 122, 52), (90, 84, 70), (30, 122, 52),
     (198, 60, 20), (90, 84, 70), (30, 90, 168)],
    [(106, 63, 181), (198, 60, 20), (160, 61, 45), (30, 90, 168),
     (30, 122, 52), (90, 84, 70), (184, 134, 11), (90, 84, 70),
     (198, 60, 20), (30, 122, 52), (168, 110, 0)],
]

DATE_CHECK_BODY = (
    "25 Nov \u2014 Ras Tanura attack; Australia CPI 4.9%; Copernicus 2\u00b0C streak; "
    "US tariffs; Bangladesh wage; Blysk laser; Rosstat leak; Solomon Islands "
    "pact; Cartagena hostages; Cairo tanker fire. 24 Nov \u2014 Nigeria "
    "schoolgirls; Savasleyka; Chen Jining. 23 Nov \u2014 India\u2013Nepal package. "
    "Not yet: Spain votes Sun 29 Nov; USWNT Fri; Macy\u2019s parade Sat 8:30 a.m.; "
    "Gukesh Game 4 Sat.")

DATE_CHECK_CLOSE = "Every story on this page is 26 Nov 2026."

SOURCES = ("Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 CNN \u00b7 FIDE \u00b7 ChessBase \u00b7 "
           "Consilium \u00b7 NWS \u00b7 FlightAware \u00b7 Yonhap \u00b7 Korea Exchange \u00b7 "
           "Sortiraparis \u00b7 franceinfo \u00b7 TfL \u00b7 Time Out \u00b7 NFL \u00b7 UEFA \u00b7 "
           "NYSE \u00b7 PIB \u00b7 MEA \u00b7 Tennis Australia \u00b7 The Standard \u00b7 AAP")
FOOTNOTE = ("Every story dated Thursday 26 November 2026 (UTC) unless stated. "
            "Illustrations are drawings. All times UTC.")

PINS = ["1 New York", "2 Riyadh", "3 Mumbai", "4 Geneva", "5 Brussels",
        "6 California", "7 Seoul", "8 Melbourne", "9 Dallas"]
# pin positions as fractions of the map box (x, y)
PIN_XY = [(0.16, 0.34), (0.55, 0.42), (0.68, 0.52), (0.47, 0.30),
          (0.45, 0.24), (0.06, 0.42), (0.84, 0.38), (0.88, 0.82),
          (0.20, 0.52)]


# ---------------------------------------------------------------- helpers
def wrap(drw, text, font, width, max_lines):
    """Wrap text to pixel width; truncate the last line with ' ...'."""
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if drw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and drw.textlength(lines[-1] + " ...", font=font) > width:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1] + " ..."
    return lines


def pill(drw, x, y, text, font, fg, bg, pad=5, hpad=7):
    tw = drw.textlength(text, font=font)
    th = font.getbbox("Ag")[3] - font.getbbox("Ag")[1]
    h = th + 2 * pad
    drw.rounded_rectangle([x, y, x + tw + 2 * hpad, y + h], radius=h // 2, fill=bg)
    drw.text((x + hpad, y + pad), text, font=font, fill=fg)
    return tw + 2 * hpad, h


def centered(drw, cx, y, text, font, fill):
    drw.text((cx - drw.textlength(text, font=font) / 2, y), text,
             font=font, fill=fill)


# ---------------------------------------------------------------- scenes
def scene(drw, kind, x, y, w, h):
    """Small drawn illustration for a card. Simple geometry only."""
    if kind == "storm":
        drw.rectangle([x, y, x + w, y + h], fill=(24, 30, 52))
        for bx, bw, bh in ((8, 26, 70), (42, 20, 95), (70, 30, 60),
                           (108, 22, 100), (138, 26, 75), (172, 20, 90),
                           (200, 24, 65)):
            drw.rectangle([x + bx, y + h - bh, x + bx + bw, y + h],
                          fill=(16, 20, 38))
            for wy in range(y + h - bh + 8, y + h - 6, 16):
                drw.rectangle([x + bx + 5, wy, x + bx + bw - 5, wy + 7],
                              fill=(240, 200, 60))
        drw.ellipse([x + w - 52, y + 12, x + w - 16, y + 48], fill=(198, 40, 48))
        for rx in range(0, w, 26):
            drw.line([x + rx, y + 8, x + rx - 10, y + 34], fill=(180, 200, 230),
                     width=2)
    elif kind == "riyadh":
        drw.rectangle([x, y, x + w, y + h], fill=(18, 24, 46))
        drw.rectangle([x + 30, y + 40, x + 70, y + h], fill=(40, 48, 78))
        for wy in range(y + 52, y + h - 8, 18):
            drw.rectangle([x + 38, wy, x + 62, wy + 8], fill=(240, 200, 60))
        drw.polygon([(x + 50, y + 8), (x + 42, y + 40), (x + 58, y + 40)],
                    fill=(60, 70, 110))
        cx, cy = x + w - 55, y + 42
        for ang in range(0, 360, 45):
            import math
            ex = cx + 26 * math.cos(math.radians(ang))
            ey = cy + 26 * math.sin(math.radians(ang))
            drw.line([cx, cy, ex, ey], fill=(250, 210, 60), width=3)
        drw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(250, 210, 60))
    elif kind == "mumbai":
        drw.rectangle([x, y, x + w, y + h], fill=(178, 96, 44))
        drw.rectangle([x, y + h - 34, x + w, y + h], fill=(120, 58, 26))
        ax, aw = x + w // 2 - 34, 68
        drw.rectangle([ax, y + 46, ax + aw, y + h - 34], fill=(232, 190, 130))
        drw.pieslice([ax + 6, y + 18, ax + aw - 6, y + 74], 180, 360,
                     fill=(232, 190, 130))
        drw.rectangle([ax + 24, y + 84, ax + aw - 24, y + h - 34],
                      fill=(120, 58, 26))
        drw.rectangle([ax - 14, y + 96, ax, y + h - 34], fill=(232, 190, 130))
        drw.rectangle([ax + aw, y + 96, ax + aw + 14, y + h - 34],
                      fill=(232, 190, 130))
    elif kind == "chess":
        drw.rectangle([x, y, x + w, y + h], fill=(28, 74, 42))
        s = 17
        ox, oy = x + w - 8 * s - 14, y + 12
        for r in range(8):
            for c in range(8):
                col = (238, 238, 210) if (r + c) % 2 == 0 else (30, 60, 40)
                drw.rectangle([ox + c * s, oy + r * s,
                               ox + (c + 1) * s, oy + (r + 1) * s], fill=col)
        drw.ellipse([ox + 2 * s + 3, oy + 1 * s + 3, ox + 3 * s - 3, oy + 2 * s - 3],
                    fill=(20, 20, 20))
        drw.ellipse([ox + 5 * s + 3, oy + 5 * s + 3, ox + 6 * s - 3, oy + 6 * s - 3],
                    fill=(245, 245, 245))
        drw.rectangle([x + 14, y + h - 34, x + 74, y + h - 12], fill=(245, 245, 245))
        drw.text((x + 20, y + h - 32), "GAME 3", font=f(SANS_B, 11), fill=(20, 20, 20))
        drw.rectangle([x + 14, y + h - 62, x + 74, y + h - 40], fill=(245, 245, 245))
        drw.text((x + 20, y + h - 60), "1.5\u20131.5", font=f(SANS_B, 11),
                 fill=(20, 20, 20))
    elif kind == "eu":
        drw.rectangle([x, y, x + w, y + h], fill=(22, 48, 110))
        import math
        cx, cy = x + w // 2, y + h // 2
        for k in range(12):
            ang = math.radians(k * 30 - 90)
            sx, sy = cx + 34 * math.cos(ang), cy + 34 * math.sin(ang)
            drw.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(250, 210, 40))
    elif kind == "flame":
        drw.rectangle([x, y, x + w, y + h], fill=(52, 32, 20))
        for cx in (x + 34, x + 78, x + 122, x + 160):
            drw.rectangle([cx - 3, y + 30, cx + 3, y + h], fill=(90, 60, 40))
            drw.rectangle([cx - 12, y + 22, cx + 12, y + 30], fill=(120, 80, 50))
        fx, fy = x + w // 2, y + h - 8
        drw.polygon([(fx, fy - 34), (fx - 15, fy), (fx + 15, fy)],
                    fill=(250, 140, 30))
        drw.polygon([(fx, fy - 20), (fx - 8, fy), (fx + 8, fy)],
                    fill=(250, 210, 60))
    elif kind == "drone":
        drw.rectangle([x, y, x + w, y + h], fill=(16, 22, 44))
        for sx, sy in ((x + 46, y + 18), (x + w - 46, y + 18),
                       (x + 46, y + h - 30), (x + w - 46, y + h - 30)):
            drw.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=(220, 220, 220))
        drw.rectangle([x + w // 2 - 22, y + h // 2 - 8, x + w // 2 + 22,
                       y + h // 2 + 8], fill=(200, 200, 200))
        drw.line([x + w // 2 - 22, y + h // 2, x + 46, y + 18], fill=(200, 200, 200),
                 width=2)
        drw.line([x + w // 2 + 22, y + h // 2, x + w - 46, y + 18],
                 fill=(200, 200, 200), width=2)
    elif kind == "bars":
        drw.rectangle([x, y, x + w, y + h], fill=(18, 52, 30))
        vals = [18, 26, 22, 34, 30, 44, 52]
        bw = (w - 24) // len(vals)
        for i, v in enumerate(vals):
            bx = x + 12 + i * bw
            drw.rectangle([bx, y + h - 8 - v, bx + bw - 5, y + h - 8],
                          fill=(80, 200, 110))
    elif kind == "football":
        drw.rectangle([x, y, x + w, y + h], fill=(30, 110, 52))
        cx, cy = x + w // 2, y + h // 2
        drw.ellipse([cx - 52, cy - 26, cx + 52, cy + 26], fill=(122, 74, 40))
        drw.line([cx - 26, cy, cx + 26, cy], fill=(245, 245, 245), width=3)
        for dx in (-18, -6, 6, 18):
            drw.line([cx + dx, cy - 6, cx + dx, cy + 6], fill=(245, 245, 245),
                     width=2)
    elif kind == "soccer":
        drw.rectangle([x, y, x + w, y + h], fill=(24, 96, 46))
        cx, cy = x + w // 2, y + h // 2
        drw.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=(245, 245, 245))
        drw.polygon([(cx, cy - 10), (cx + 10, cy - 3), (cx + 6, cy + 9),
                     (cx - 6, cy + 9), (cx - 10, cy - 3)], fill=(30, 30, 30))
    elif kind == "paris":
        drw.rectangle([x, y, x + w, y + h], fill=(232, 226, 210))
        for i, col in enumerate(((198, 40, 48), (30, 90, 168), (30, 122, 52))):
            px = x + 34 + i * 62
            drw.line([px, y + 10, px, y + h - 8], fill=(90, 84, 70), width=3)
            drw.polygon([(px, y + 10), (px + 44, y + 18), (px, y + 28)], fill=col)
    elif kind == "tube":
        drw.rectangle([x, y, x + w, y + h], fill=(22, 40, 88))
        cx, cy = x + w // 2, y + h // 2
        drw.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], outline=(250, 250, 250),
                    width=6)
        drw.rectangle([cx - 44, cy - 6, cx + 44, cy + 6], fill=(198, 40, 48))


# ---------------------------------------------------------------- sections
def draw_masthead(drw):
    centered(drw, W // 2, 8, "THE WORLD IN ONE DAY  \u00b7  47 STORIES  \u00b7  9 REGIONS",
             f(SANS_B, 13), RED)
    centered(drw, W // 2, 26, DAY, f(SERIF_B, 56), INK)
    drw.rectangle([14, 86, W - 14, 89], fill=RED)
    sub = wrap(drw, DEK, f(SERIF, 17), W - 120, 2)
    yy = 90
    for ln in sub:
        centered(drw, W // 2, yy, ln, f(SERIF, 17), INK)
        yy += 18
    return yy + 2


def draw_chips(drw, y):
    x = 14
    font = f(SANS_B, 11)
    for name, n, col in REGIONS:
        label = "%s %d" % (name, n)
        w, h = pill(drw, x, y, label, font, (255, 255, 255), col, pad=4, hpad=8)
        x += w + 6
    return y + h + 6


def draw_timeline(drw, y):
    drw.rectangle([14, y, W - 14, y + 44], fill=NAVY)
    drw.text((26, y + 5), "THU 26 NOV \u2014 THE DAY IN UTC", font=f(SANS_B, 11),
             fill=(250, 210, 60))
    font = f(SANS, 11)
    bfont = f(SANS_B, 11)
    colw = (W - 28) // 4
    for i, (tm, ev) in enumerate(TIMELINE):
        cx = 14 + (i % 4) * colw + 12
        cy = y + 19 + (i // 4) * 13
        drw.text((cx, cy), tm, font=bfont, fill=(250, 210, 60))
        drw.text((cx + 44, cy), ev, font=font, fill=(235, 235, 235))
    return y + 50


def draw_hero(drw, x, y, w, scene_kind, kicker, head, body, tag, src):
    scene(drw, scene_kind, x, y, w, 132)
    yy = y + 138
    drw.text((x, yy), kicker, font=f(SANS_B, 10), fill=RED)
    yy += 14
    for ln in wrap(drw, head, f(SERIF_B, 19), w, 2):
        drw.text((x, yy), ln, font=f(SERIF_B, 19), fill=INK)
        yy += 22
    for ln in wrap(drw, body, f(SERIF, 12), w, 2):
        drw.text((x, yy), ln, font=f(SERIF, 12), fill=INK)
        yy += 14
    yy += 2
    tw, th = pill(drw, x, yy, tag, f(SANS_B, 8), (255, 255, 255), TAGCOL[tag],
                  pad=2, hpad=5)
    drw.text((x + tw + 6, yy + 1), src, font=f(SANS, 9), fill=SOFT)
    return yy + th


def draw_stats(drw, y):
    drw.line([14, y, W - 14, y], fill=LINE, width=1)
    drw.line([14, y + 44, W - 14, y + 44], fill=LINE, width=1)
    cw = (W - 28) // len(STATS)
    for i, (num, lab) in enumerate(STATS):
        cx = 14 + i * cw + cw // 2
        centered(drw, cx, y + 5, num, f(SERIF_B, 24), RED)
        centered(drw, cx, y + 30, lab, f(SANS_B, 8), SOFT)
    return y + 48


def draw_tags(drw, y):
    drw.text((14, y), "TAGS", font=f(SANS_B, 10), fill=INK)
    x = 58
    for name, meaning, col in TAGDEF:
        w, h = pill(drw, x, y - 1, name, f(SANS_B, 8), (255, 255, 255), col,
                    pad=2, hpad=5)
        x += w + 5
        drw.text((x, y), meaning, font=f(SANS, 9), fill=SOFT)
        x += drw.textlength(meaning, font=f(SANS, 9)) + 12
    return y + 16


def draw_grid_card(drw, x, y, w, h, scene_kind, kicker, head, body, tag, src):
    drw.rectangle([x, y, x + w, y + h], outline=LINE, width=1)
    scene(drw, scene_kind, x + 1, y + 1, w - 2, 46)
    drw.text((x + 6, y + 50), kicker, font=f(SANS_B, 9), fill=RED)
    yy = y + 62
    for ln in wrap(drw, head, f(SERIF_B, 18), w - 12, 2):
        drw.text((x + 6, yy), ln, font=f(SERIF_B, 18), fill=INK)
        yy += 19
    yy = y + 100
    for ln in wrap(drw, body, f(SERIF, 12), w - 12, 2):
        drw.text((x + 6, yy), ln, font=f(SERIF, 12), fill=INK)
        yy += 13
    tw, th = pill(drw, x + 6, y + h - 18, tag, f(SANS_B, 8), (255, 255, 255),
                  TAGCOL[tag], pad=2, hpad=5)
    drw.text((x + 6 + tw + 6, y + h - 17), src, font=f(SANS, 8), fill=SOFT)


def draw_map(drw, x, y, w, h):
    drw.text((x, y), "WHERE IT HAPPENED", font=f(SANS_B, 11), fill=INK)
    mx, my, mw, mh = x, y + 18, w, 108
    drw.rectangle([mx, my, mx + mw, my + mh], fill=(226, 220, 200),
                  outline=LINE, width=1)
    # rough continent blobs (simplified, own shapes)
    land = (198, 188, 160)
    drw.polygon([(mx + 8, my + 28), (mx + 66, my + 12), (mx + 96, my + 30),
                 (mx + 84, my + 58), (mx + 46, my + 66), (mx + 16, my + 52)],
                fill=land)
    drw.polygon([(mx + 74, my + 72), (mx + 104, my + 70), (mx + 112, my + 92),
                 (mx + 88, my + 104), (mx + 70, my + 90)], fill=land)
    drw.polygon([(mx + 130, my + 22), (mx + 158, my + 16), (mx + 168, my + 34),
                 (mx + 150, my + 46), (mx + 132, my + 38)], fill=land)
    drw.polygon([(mx + 140, my + 52), (mx + 172, my + 48), (mx + 182, my + 74),
                 (mx + 162, my + 96), (mx + 142, my + 78)], fill=land)
    drw.polygon([(mx + 186, my + 18), (mx + 258, my + 10), (mx + 282, my + 34),
                 (mx + 262, my + 62), (mx + 210, my + 66), (mx + 188, my + 44)],
                fill=land)
    drw.polygon([(mx + 252, my + 78), (mx + 282, my + 76), (mx + 286, my + 92),
                 (mx + 262, my + 98), (mx + 250, my + 88)], fill=land)
    for (fx, fy), label in zip(PIN_XY, PINS):
        px, py = mx + int(fx * mw), my + int(fy * mh)
        drw.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                    outline=(255, 255, 255), width=1)
        num = label.split()[0]
        tw = drw.textlength(num, font=f(SANS_B, 9))
        drw.text((px - tw / 2, py - 6), num, font=f(SANS_B, 9),
                 fill=(255, 255, 255))
    ly = my + mh + 6
    pin_lines = wrap(drw, "1 New York  \u00b7  2 Riyadh  \u00b7  3 Mumbai  \u00b7  "
                          "4 Geneva  \u00b7  5 Brussels  \u00b7  6 California  \u00b7  "
                          "7 Seoul  \u00b7  8 Melbourne  \u00b7  9 Dallas",
                     f(SANS, 8), w, 3)
    for ln in pin_lines:
        drw.text((x, ly), ln, font=f(SANS, 8), fill=SOFT)
        ly += 11


def draw_also_on(drw, x, y, w, h):
    drw.text((x, y), "ALSO ON \u2014 THURSDAY 26 NOVEMBER 2026",
             font=f(SANS_B, 11), fill=INK)
    colw = w // 3
    font = f(SANS, 10)
    for ci, col in enumerate(ALSO_ON):
        cx = x + ci * colw
        for ri, line in enumerate(col):
            ly = y + 20 + ri * 13
            dot = ALSO_DOTS[ci][ri]
            drw.rectangle([cx, ly + 3, cx + 7, ly + 10], fill=dot)
            drw.text((cx + 11, ly), line, font=font, fill=INK)


def draw_date_check(drw, x, y, w, h):
    drw.rounded_rectangle([x, y, x + w, y + h], radius=6,
                          fill=(252, 232, 228), outline=RED, width=2)
    drw.text((x + 10, y + 8), "NOT ON THIS PAGE", font=f(SANS_B, 13), fill=RED)
    drw.text((x + 10, y + 26), "EARLIER NEWS LEFT OUT", font=f(SANS_B, 10),
             fill=INK)
    body = wrap(drw, DATE_CHECK_BODY, f(SERIF, 10), w - 20, 9)
    yy = y + 44
    for ln in body:
        drw.text((x + 10, yy), ln, font=f(SERIF, 10), fill=INK)
        yy += 13
    drw.text((x + 10, y + h - 20), DATE_CHECK_CLOSE, font=f(SERIF_B, 11),
             fill=RED)


def draw_footer(drw, y):
    for ln in wrap(drw, SOURCES, f(SANS, 8), W - 28, 1):
        drw.text((14, y), ln, font=f(SANS, 8), fill=SOFT)
    drw.text((14, y + 10), FOOTNOTE, font=f(SANS, 8), fill=SOFT)


# ---------------------------------------------------------------- render
def render():
    img = Image.new("RGB", (W, H), PAPER)
    drw = ImageDraw.Draw(img)
    y = draw_masthead(drw)
    y = draw_chips(drw, y)
    y = draw_timeline(drw, y)
    # heroes: four cards across
    hy = y + 6
    cw = (W - 28 - 3 * 8) // 4
    hero_bottom = hy
    for i, (kind, kick, head, body, tag, src) in enumerate(HEROES):
        hb = draw_hero(drw, 14 + i * (cw + 8), hy, cw, kind, kick, head, body,
                       tag, src)
        hero_bottom = max(hero_bottom, hb)
    y = draw_stats(drw, hero_bottom + 6)
    y = draw_tags(drw, y + 4)
    # grid: two rows of five
    gy = y + 6
    gw = (W - 28 - 4 * 6) // 5
    gh = 148
    for r in range(2):
        for c in range(5):
            item = GRID[r * 5 + c]
            draw_grid_card(drw, 14 + c * (gw + 6), gy + r * (gh + 6), gw, gh,
                           *item)
    by = gy + 2 * gh + 8
    draw_map(drw, 14, by, 240, 166)
    draw_also_on(drw, 262, by, 420, 166)
    draw_date_check(drw, 690, by, W - 14 - 690, 166)
    draw_footer(drw, by + 166)
    return img


def main():
    img = render()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(outdir):
        img.save(os.path.join(outdir, "entry.png"))
    try:
        img.save("entry.png")
    except OSError:
        pass


if __name__ == "__main__":
    main()
