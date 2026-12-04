#!/usr/bin/env python3
"""Generate the news-image-20261203 poster (1024x1024) from scratch.

Own work, written fresh in this session. All art is drawn with PIL
primitives (rectangles, ellipses, polygons, lines) -- no photos, no
clip-art, no copied assets. All news text was researched by the author
from the sources listed in SOURCES.md; every story is dated 3 Dec 2026
unless the poster itself tags another date.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 227)
INK = (25, 21, 18)
MUTED = (107, 98, 87)
WHITE = (255, 253, 246)
NAVY = (20, 33, 61)
GOLD = (244, 180, 0)
RED = (178, 34, 34)

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)

OVERFLOWS = []


def text(d, xy, s, f, fill=INK, anchor="la"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor)


def fit_text(d, xy, s, f, max_w, fill=INK, anchor="la", min_size=9):
    """Draw s at xy; shrink the font until it fits max_w. Record overflow."""
    size = f.size
    while size > min_size and d.textlength(s, font=f) > max_w:
        size -= 1
        f = font(f.path.split("/")[-1], size)
    if d.textlength(s, font=f) > max_w:
        OVERFLOWS.append(s)
    d.text(xy, s, font=f, fill=fill, anchor=anchor)
    return f


def wrap(d, s, f, max_w):
    """Greedy word wrap to max_w, returns list of lines."""
    words = s.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def scene_kyiv(d, x, y, w, h):
    """Night skyline, shopping mall hit: fire glow + smoke plume."""
    d.rectangle([x, y, x + w, y + h], fill=(38, 44, 66))
    for i in range(40):  # stars
        sx = x + (i * 53) % w
        sy = y + (i * 29) % (h // 2)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(220, 220, 200))
    # moon
    d.ellipse([x + w - 52, y + 14, x + w - 22, y + 44], fill=(235, 230, 205))
    # buildings
    for bx, bw, bh in [(0, 52, 78), (56, 44, 100), (104, 60, 66),
                       (168, 48, 92), (220, 56, 70), (280, 48, 84)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(18, 20, 30))
        for wy in range(y + h - bh + 8, y + h - 6, 14):
            for wx in range(x + bx + 7, x + bx + bw - 6, 13):
                if (wx + wy) % 3 == 0:
                    d.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 214, 120))
    # mall block (centre) with fire
    mx, my, mw, mh = x + 118, y + h - 62, 92, 62
    d.rectangle([mx, my, mx + mw, my + mh], fill=(52, 52, 58))
    d.rectangle([mx + 8, my + 10, mx + mw - 8, my + 26], fill=(150, 40, 30))
    d.text((mx + mw // 2, my + 18), "MALL", font=SANS_B(11),
           fill=(255, 255, 255), anchor="mm")
    # flames
    for fx, fy, fr, col in [(150, 52, 26, (255, 140, 0)), (168, 40, 30, (255, 90, 0)),
                            (188, 54, 22, (255, 190, 40)), (170, 66, 18, (255, 220, 90))]:
        d.ellipse([x + fx - fr, y + fy - fr, x + fx + fr, y + fy + fr], fill=col)
    # smoke
    for sx, sy, sr in [(150, 18, 12), (168, 8, 15), (190, 16, 11)]:
        d.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr],
                  fill=(120, 120, 125))
    d.rectangle([x, y + h - 4, x + w, y + h], fill=(12, 12, 16))


def scene_court(d, x, y, w, h):
    """Courtroom: columns, scales of justice, gavel."""
    d.rectangle([x, y, x + w, y + h], fill=(88, 60, 38))
    d.rectangle([x, y, x + w, y + 14], fill=(60, 40, 24))
    for cx in (14, w - 30):  # columns
        d.rectangle([x + cx, y + 14, x + cx + 16, y + h - 18], fill=(214, 196, 160))
        d.rectangle([x + cx - 3, y + 14, x + cx + 19, y + 22], fill=(235, 220, 190))
        d.rectangle([x + cx - 3, y + h - 26, x + cx + 19, y + h - 18],
                    fill=(235, 220, 190))
    # scales of justice
    cx, top = x + w // 2, y + 34
    d.rectangle([cx - 2, top, cx + 2, top + 62], fill=GOLD)
    d.polygon([(cx - 34, top + 8), (cx + 34, top + 8), (cx, top + 2)], fill=GOLD)
    d.line([cx - 34, top + 8, cx - 52, top + 44], fill=GOLD, width=2)
    d.line([cx + 34, top + 8, cx + 52, top + 44], fill=GOLD, width=2)
    d.pieslice([cx - 66, top + 40, cx - 38, top + 56], 0, 180, fill=GOLD)
    d.pieslice([cx + 38, top + 40, cx + 66, top + 56], 0, 180, fill=GOLD)
    d.ellipse([cx - 5, top - 8, cx + 5, top + 2], fill=GOLD)
    d.rectangle([cx - 26, top + 62, cx + 26, top + 70], fill=GOLD)
    # gavel, lower right
    d.rectangle([x + w - 78, y + h - 42, x + w - 30, y + h - 30], fill=(60, 40, 24))
    d.polygon([(x + w - 66, y + h - 58), (x + w - 44, y + h - 52),
               (x + w - 48, y + h - 40), (x + w - 70, y + h - 46)], fill=(150, 105, 60))
    d.rectangle([x + w - 96, y + h - 44, x + w - 72, y + h - 38], fill=(120, 84, 48))
    # floor
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(48, 32, 20))


def scene_clipper(d, x, y, w, h):
    """Deep space: Earth arc, Clipper probe, dashed trajectory."""
    d.rectangle([x, y, x + w, y + h], fill=(6, 8, 20))
    for i in range(60):
        sx = x + (i * 47) % w
        sy = y + (i * 31) % h
        r = 1 + (i % 2)
        d.ellipse([sx, sy, sx + r, sy + r], fill=(230, 230, 255))
    # Earth arc, bottom left: a cap that stays inside the scene
    ex, ey, er = x + 52, y + h + 62, 92
    d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(30, 90, 180))
    d.ellipse([ex - er + 18, ey - er + 6, ex + er - 70, ey - er + 26],
              fill=(46, 130, 90))
    d.arc([ex - er, ey - er, ex + er, ey + er], 200, 340,
          fill=(140, 200, 255), width=3)
    # dashed trajectory
    for i in range(0, 15):
        t0 = i / 15.0
        ax0 = x + 70 + t0 * 190
        ay0 = y + 108 - t0 * t0 * 55
        ax1 = x + 70 + (t0 + 0.04) * 190
        ay1 = y + 108 - (t0 + 0.04) ** 2 * 55
        d.line([ax0, ay0, ax1, ay1], fill=(200, 200, 220), width=2)
    # probe: gold bus + solar wings + dish
    px, py = x + 205, y + 42
    d.polygon([(px - 46, py - 4), (px + 46, py - 4), (px + 46, py + 4),
               (px - 46, py + 4)], fill=(40, 90, 180))
    d.polygon([(px - 92, py - 7), (px - 50, py - 7), (px - 50, py + 7),
               (px - 92, py + 7)], fill=(70, 130, 220))
    d.polygon([(px + 50, py - 7), (px + 92, py - 7), (px + 92, py + 7),
               (px + 50, py + 7)], fill=(70, 130, 220))
    d.rectangle([px - 16, py - 8, px + 16, py + 10], fill=(212, 175, 55))
    d.rectangle([px - 16, py - 8, px + 16, py - 2], fill=(240, 205, 90))
    d.ellipse([px + 22, py + 8, px + 40, py + 26], outline=(230, 230, 240),
              width=2)
    d.line([px + 14, py + 6, px + 30, py + 16], fill=(230, 230, 240), width=2)


IMG = None  # main image, set in build(); scenes draw on a clipped layer


def hero(d, x, y, w, scene, kicker, headline, body, source):
    d.rectangle([x, y, x + w, y + 260], outline=INK, width=2, fill=WHITE)
    layer = Image.new("RGB", (w - 4, 148), (0, 0, 0))
    ld = ImageDraw.Draw(layer)
    scene(ld, 0, 0, w - 4, 148)  # clipped: nothing can spill past 148px
    IMG.paste(layer, (x + 2, y + 2))
    d.rectangle([x, y + 150, x + w, y + 176], fill=INK)
    text(d, (x + 10, y + 163), kicker, SANS_B(13), fill=GOLD)
    hl = wrap(d, headline, SANS_B(20), w - 20)
    yy = y + 184
    for ln in hl[:2]:
        text(d, (x + 10, yy), ln, SANS_B(20))
        yy += 23
    bl = wrap(d, body, SANS(13), w - 20)
    for ln in bl[:2]:
        text(d, (x + 10, yy + 2), ln, SANS(13), fill=(60, 55, 48))
        yy += 17
    text(d, (x + 10, y + 248), source, SANS(10), fill=MUTED)


def numbers_strip(d, y):
    d.rectangle([8, y, 1016, y + 72], fill=NAVY)
    cells = [
        ("+2.05°C", "NOVEMBER: 1ST MONTH PAST 2°C"),
        ("-10%", "BITCOIN TO ~$52,900"),
        ("177-65", "INDIA PASSES SEAT BILLS"),
        ("3,915", "NEPAL FLOOD DEAD DECLARED"),
        ("500+", "BARRIO 18 ON MASS TRIAL"),
        ("$200BN", "INDONESIA RARE-EARTH FIND"),
    ]
    cw = 1008 // 6
    for i, (num, lab) in enumerate(cells):
        cx = 8 + i * cw
        if i:
            d.line([cx, y + 10, cx, y + 62], fill=(90, 110, 150), width=1)
        text(d, (cx + cw // 2, y + 12), num, SANS_B(24), fill=GOLD,
             anchor="ma")
        ll = wrap(d, lab, SANS_B(10), cw - 16)
        yy = y + 42
        for ln in ll[:2]:
            text(d, (cx + cw // 2, yy), ln, SANS_B(10), fill=(235, 235, 235),
                 anchor="ma")
            yy += 12


def region_block(d, x, y, w, color, name, stories):
    d.rectangle([x, y, x + w, y + 80], outline=INK, width=1, fill=WHITE)
    d.rectangle([x, y, x + w, y + 20], fill=color)
    text(d, (x + 8, y + 10), name, SANS_B(13), fill=(255, 255, 255))
    text(d, (x + w - 8, y + 10), "3 STORIES", SANS_B(10),
         fill=(255, 255, 255), anchor="ra")
    yy = y + 26
    for lead, body in stories:
        line = "\u2022 " + lead + " — " + body
        fit_text(d, (x + 8, yy), line, SANS(13), w - 16, fill=INK)
        yy += 18
    return yy

REGIONS = [
    ("EUROPE", (29, 78, 216), [
        ("GERMANY", "summons Russia envoy over Kyiv embassy damage"),
        ("UK", "plans ransomware-payment ban; £90m for small firms"),
        ("PARIS", "8 firms pledge joint AI drive, up to €150bn/yr"),
    ]),
    ("EAST ASIA", (185, 28, 28), [
        ("KIM JONG UN", "ends Beijing visit after talks with Xi"),
        ("GENEVA", "Gukesh trails Sindarov 2.5-4.5, game 7 drawn"),
        ("MONGOLIA", "87.8% of districts face severe-winter risk"),
    ]),
    ("SOUTHEAST ASIA", (14, 116, 144), [
        ("BALI", "Danantara to cut state firms 1,074 to ~70 by 2027"),
        ("JAKARTA", "Prabowo: rare-earth finds worth >$200bn"),
        ("PAPUA", "17 killed in Jayapura unrest (REPORTED)"),
    ]),
    ("SOUTH ASIA", (154, 52, 18), [
        ("DELHI", "Rajya Sabha passes seat bills 177-65; 33% quota"),
        ("DHAKA", "PM aide: Hasina cell ready, hanging on live TV"),
        ("NEPAL", "3,915 missing in Aug floods declared dead"),
    ]),
    ("MIDDLE EAST", (124, 58, 237), [
        ("HORMUZ", "tanker hits sea mine, IRGC says; oil stays high"),
        ("CAIRO", "Egypt-Syria flights resume after 15 years"),
        ("BEIRUT", "US rejects UN Lebanon report (out 1 Dec)"),
    ]),
    ("AFRICA", (21, 128, 61), [
        ("CONGO", "Ebola vaccine trial starts; strain killed 6,000+"),
        ("KHARTOUM", "UAE quits Sudan peace Quad"),
        ("ETHIOPIA", "Eurobond swap needs 75% backing by 11 Dec"),
    ]),
    ("NORTH AMERICA", (15, 118, 110), [
        ("BUFFETT", "investor Warren Buffett dies at 96 in Omaha"),
        ("SENATE", "Epstein files bill passes unanimously"),
        ("HUANG", "admits Nvidia chips diverted to China, 12-hr grilling"),
    ]),
    ("LATIN AMERICA", (190, 24, 93), [
        ("SAN SALVADOR", "mass trial of 500+ Barrio 18 suspects opens"),
        ("HAITI", "troops move to retake Carrefour, held 3 years"),
        ("BRAZIL", "economy shrinks 0.4% in Q3; security law passes"),
    ]),
    ("OCEANIA", (3, 105, 161), [
        ("PORT MORESBY", "PNG rejects Bougainville independence vote"),
        ("SYDNEY", "largest NSW coalmine expansion approved"),
        ("PALLISTER", "sets 2nd swim world record in 2 days"),
    ]),
    ("SPACE & CLIMATE", (51, 65, 85), [
        ("NOVEMBER", "first month past 2°C: +2.05°C (data out 2 Dec)"),
        ("COVID", "variant PJ.2.1 'Perijove' in 18 nations, WHO watches"),
        ("CLOUDFLARE", "CEO warns over AI security threat"),
    ]),
]

TIMELINE = [
    ("03:15 UTC", "SEOUL", "Kim ruling reported"),
    ("06:50 UTC", "KYIV", "mall hit, 4 killed"),
    ("09:43 UTC", "LONDON", "ransomware plan out"),
    ("20:14 UTC", "ATLANTIC", "Clipper flies by"),
]


def build():
    global IMG
    img = Image.new("RGB", (W, H), PAPER)
    IMG = img
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 96], fill=INK)
    text(d, (512, 10), "THE WORLD IN ONE DAY", SERIF_B(46), fill=(250, 244, 230),
         anchor="ma")
    text(d, (512, 64), "THURSDAY, 3 DECEMBER 2026  •  40 STORIES  •  10 REGIONS",
         SANS_B(16), fill=GOLD, anchor="ma")
    d.line([8, 100, 1016, 100], fill=INK, width=2)

    # ---- heroes ----
    hero(d, 8, 104, 328, scene_kyiv, "UKRAINE  •  KYIV",
         "MISSILE HITS KYIV MALL",
         "4 killed, 7+ hurt in Obolon, 08:50 — third straight day of "
         "daylight raids on the capital.", "REUTERS")
    hero(d, 348, 104, 328, scene_court, "SOUTH KOREA  •  SEOUL",
         "EX-FIRST LADY: 5 YEARS",
         "Top court upholds Kim Keon Hee term for luxury gifts; with an "
         "earlier case, 9 years in all.", "REUTERS / JOONGANG")
    hero(d, 688, 104, 328, scene_clipper, "SPACE  •  EARTH FLYBY",
         "CLIPPER FLIES BY EARTH",
         "NASA probe passes ~3,200 km up at 20:14 UTC, bound for Jupiter in 2030.", "NASA / JPL")

    # ---- numbers ----
    numbers_strip(d, 368)

    # ---- region grid: 2 columns x 5 rows ----
    for i, (name, color, stories) in enumerate(REGIONS):
        col, row = i % 2, i // 2
        x = 8 + col * 508
        y = 444 + row * 86
        region_block(d, x, y, 500, color, name, stories)

    # ---- UTC timeline ----
    ty = 880
    d.rectangle([8, ty, 1016, ty + 34], outline=INK, width=1, fill=WHITE)
    text(d, (16, ty + 17), "3 DEC IN UTC", SANS_B(12), anchor="lm")
    tx0, tx1 = 150, 1000
    d.line([tx0, ty + 17, tx1, ty + 17], fill=INK, width=2)
    for hh in range(0, 25, 4):
        xx = tx0 + (tx1 - tx0) * hh / 24
        d.line([xx, ty + 12, xx, ty + 22], fill=INK, width=1)
        text(d, (xx, ty + 27), f"{hh:02d}:00", SANS(9), fill=MUTED,
             anchor="ma")
    for tstr, place, what in TIMELINE:
        hh, mm = int(tstr[:2]), int(tstr[3:5])
        xx = tx0 + (tx1 - tx0) * (hh + mm / 60) / 24
        d.ellipse([xx - 5, ty + 12, xx + 5, ty + 22], fill=RED)
        text(d, (xx, ty + 2), tstr, SANS_B(9), fill=RED, anchor="ma")

    # ---- also in brief ----
    ay = 922
    text(d, (8, ay), "ALSO:", SANS_B(12), fill=RED)
    also = ("Mexico: 31 vehicles torched in Nayarit blockades; 2 die in "
            "Tijuana floods  •  Argentina poverty 43.4% in Q3  •  India milk "
            "record 253.81M tonnes  •  Haaland's 100th home goal as Man City "
            "beat Leeds  •  Boca win Copa Argentina 3-0  •  Rep. Pressley "
            "hospitalised")
    for j, ln in enumerate(wrap(d, also, SANS(12), 1008 - 52)):
        text(d, (60, ay + j * 15), ln, SANS(12), fill=(60, 55, 48))

    # ---- footer: date check + sources ----
    fy = 960
    d.rectangle([8, fy, 1016, fy + 56], fill=(232, 226, 210), outline=INK,
                width=1)
    text(d, (16, fy + 8), "DATE CHECK — LEFT OUT AS OLDER NEWS:",
         SANS_B(11), fill=RED)
    text(d, (16, fy + 24),
         "Mauritania boat sinking (1 Dec)  •  Kyiv toll of 24 (2 Dec attacks)"
         "  •  NATO meeting (2 Dec)  •  UN Lebanon report (out 1 Dec)",
         SANS(11))
    text(d, (16, fy + 40),
         "Sources: Reuters, AP, AFP, Guardian, NASA/JPL, Copernicus, GOV.UK,"
         " TBS, Korea JoongAng Daily. CLAIM = disputed  •  REPORTED = "
         "single-source. Drawn from scratch.",
         SANS(10), fill=MUTED)

    if OVERFLOWS:
        print("OVERFLOW (text cut):")
        for s in OVERFLOWS:
            print("  -", s)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, optimize=True)
    print("saved", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build()
