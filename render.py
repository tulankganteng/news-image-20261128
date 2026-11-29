#!/usr/bin/env python3
"""Render entry.png for news-image-20261128 — Python standard library only.

Draws a 1024x1024 newspaper front page summing up Saturday 28 November 2026:
masthead, one-line summary, three lead columns (Taiwan, Victoria, Kunar),
a Black Friday markets strip, six region boxes (35 stories), a numbers strip,
a schematic world map with 14 pins, a funny-but-true box and a left-out box.
Text is set in an embedded 5x7 bitmap font (uppercase newspaper style).
No network, no third-party packages, no external fonts or images.
"""
import struct
import zlib

W, H = 1024, 1024

# --- palette ---
PAPER = (250, 246, 236)
INK = (24, 24, 28)
NAVY = (16, 32, 64)
NAVY2 = (28, 52, 96)
RED = (178, 34, 34)
GOLD = (212, 175, 55)
BLUE = (30, 90, 168)
TEAL = (14, 110, 110)
GREEN = (34, 120, 60)
PURPLE = (104, 60, 140)
ORANGE = (200, 100, 20)
GREY = (110, 110, 112)
LIGHT = (232, 226, 214)
MAPSEA = (214, 230, 238)
MAPLAND = (196, 205, 178)
WHITE = (255, 255, 255)
BROWN = (122, 72, 28)

# --- 5x7 bitmap font: glyph -> 7 rows of 5 bits ---
F = {
    'A': (0x0E, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    'B': (0x1E, 0x11, 0x11, 0x1E, 0x11, 0x11, 0x1E),
    'C': (0x0E, 0x11, 0x10, 0x10, 0x10, 0x11, 0x0E),
    'D': (0x1E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x1E),
    'E': (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x1F),
    'F': (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x10),
    'G': (0x0E, 0x11, 0x10, 0x17, 0x11, 0x11, 0x0F),
    'H': (0x11, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    'I': (0x0E, 0x04, 0x04, 0x04, 0x04, 0x04, 0x0E),
    'J': (0x07, 0x02, 0x02, 0x02, 0x02, 0x12, 0x0C),
    'K': (0x11, 0x12, 0x14, 0x18, 0x14, 0x12, 0x11),
    'L': (0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x1F),
    'M': (0x11, 0x1B, 0x15, 0x15, 0x11, 0x11, 0x11),
    'N': (0x11, 0x19, 0x15, 0x13, 0x11, 0x11, 0x11),
    'O': (0x0E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    'P': (0x1E, 0x11, 0x11, 0x1E, 0x10, 0x10, 0x10),
    'Q': (0x0E, 0x11, 0x11, 0x11, 0x15, 0x12, 0x0D),
    'R': (0x1E, 0x11, 0x11, 0x1E, 0x14, 0x12, 0x11),
    'S': (0x0F, 0x10, 0x10, 0x0E, 0x01, 0x01, 0x1E),
    'T': (0x1F, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04),
    'U': (0x11, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    'V': (0x11, 0x11, 0x11, 0x11, 0x11, 0x0A, 0x04),
    'W': (0x11, 0x11, 0x11, 0x15, 0x15, 0x1B, 0x11),
    'X': (0x11, 0x11, 0x0A, 0x04, 0x0A, 0x11, 0x11),
    'Y': (0x11, 0x11, 0x0A, 0x04, 0x04, 0x04, 0x04),
    'Z': (0x1F, 0x01, 0x02, 0x04, 0x08, 0x10, 0x1F),
    '0': (0x0E, 0x11, 0x13, 0x15, 0x19, 0x11, 0x0E),
    '1': (0x04, 0x0C, 0x04, 0x04, 0x04, 0x04, 0x0E),
    '2': (0x0E, 0x11, 0x01, 0x02, 0x04, 0x08, 0x1F),
    '3': (0x1F, 0x02, 0x04, 0x02, 0x01, 0x11, 0x0E),
    '4': (0x02, 0x06, 0x0A, 0x12, 0x1F, 0x02, 0x02),
    '5': (0x1F, 0x10, 0x1E, 0x01, 0x01, 0x11, 0x0E),
    '6': (0x06, 0x08, 0x10, 0x1E, 0x11, 0x11, 0x0E),
    '7': (0x1F, 0x01, 0x02, 0x04, 0x08, 0x08, 0x08),
    '8': (0x0E, 0x11, 0x11, 0x0E, 0x11, 0x11, 0x0E),
    '9': (0x0E, 0x11, 0x11, 0x0F, 0x01, 0x02, 0x0C),
    ' ': (0, 0, 0, 0, 0, 0, 0),
    '.': (0, 0, 0, 0, 0, 0x0C, 0x0C),
    ',': (0, 0, 0, 0, 0x0C, 0x04, 0x08),
    ':': (0, 0x0C, 0x0C, 0, 0x0C, 0x0C, 0),
    ';': (0, 0x0C, 0x0C, 0, 0x0C, 0x04, 0x08),
    "'": (0x04, 0x04, 0x08, 0, 0, 0, 0),
    '!': (0x04, 0x04, 0x04, 0x04, 0x04, 0, 0x04),
    '?': (0x0E, 0x11, 0x01, 0x02, 0x04, 0, 0x04),
    '-': (0, 0, 0, 0x1F, 0, 0, 0),
    '(': (0x02, 0x04, 0x08, 0x08, 0x08, 0x04, 0x02),
    ')': (0x08, 0x04, 0x02, 0x02, 0x02, 0x04, 0x08),
    '/': (0x01, 0x01, 0x02, 0x04, 0x08, 0x10, 0x10),
    '%': (0x19, 0x19, 0x02, 0x04, 0x08, 0x13, 0x13),
    '$': (0x04, 0x0F, 0x14, 0x0E, 0x05, 0x1E, 0x04),
    '&': (0x0C, 0x12, 0x14, 0x08, 0x15, 0x12, 0x0D),
    '+': (0, 0x04, 0x04, 0x1F, 0x04, 0x04, 0),
    '=': (0, 0, 0x1F, 0, 0x1F, 0, 0),
    '*': (0, 0x04, 0x15, 0x0E, 0x15, 0x04, 0),
    '#': (0x0A, 0x0A, 0x1F, 0x0A, 0x1F, 0x0A, 0x0A),
    '"': (0x0A, 0x0A, 0x0A, 0, 0, 0, 0),
    '_': (0, 0, 0, 0, 0, 0, 0x1F),
    '<': (0x02, 0x04, 0x08, 0x10, 0x08, 0x04, 0x02),
    '>': (0x08, 0x04, 0x02, 0x01, 0x02, 0x04, 0x08),
    '|': (0x04, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04),
}

buf = bytearray(W * H * 3)


def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i], buf[i + 1], buf[i + 2] = c


def fill(x, y, w, h, c):
    for yy in range(y, y + h):
        for xx in range(x, x + w):
            px(xx, yy, c)


def hline(x, y, w, c, t=1):
    fill(x, y, w, t, c)


def vline(x, y, h, c, t=1):
    fill(x, y, t, h, c)


def frame(x, y, w, h, c, t=1):
    hline(x, y, w, c, t)
    hline(x, y + h - t, w, c, t)
    vline(x, y, h, c, t)
    vline(x + w - t, y, h, c, t)


def line(x0, y0, x1, y1, c):
    dx = abs(x1 - x0)
    dy = -abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx + dy
    while True:
        px(x0, y0, c)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


def disc(cx, cy, r, c, fill_in=True):
    for yy in range(cy - r, cy + r + 1):
        for xx in range(cx - r, cx + r + 1):
            d = (xx - cx) ** 2 + (yy - cy) ** 2
            if fill_in and d <= r * r:
                px(xx, yy, c)
            elif not fill_in and abs(d - r * r) <= r:
                px(xx, yy, c)


def poly(points, c):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        xs = []
        n = len(points)
        for i in range(n):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % n]
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(int(x1 + (y - y1) * (x2 - x1) / (y2 - y1)))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            for x in range(xs[i], xs[i + 1] + 1):
                px(x, y, c)


def text(x, y, s, c, scale=2, bold=False):
    s = s.upper()
    cx = x
    for ch in s:
        g = F.get(ch)
        if g is None:
            cx += 6 * scale
            continue
        for row in range(7):
            bits = g[row]
            for col in range(5):
                if bits & (1 << (4 - col)):
                    for dy in range(scale):
                        for dx in range(scale):
                            px(cx + col * scale + dx, y + row * scale + dy, c)
                            if bold:
                                px(cx + col * scale + dx + 1, y + row * scale + dy, c)
        cx += 6 * scale
    return cx


def tw(s, scale=2):
    return len(s) * 6 * scale


def center(y, s, c, scale=2, bold=False, x0=0, x1=W):
    text(x0 + (x1 - x0 - tw(s, scale)) // 2, y, s, c, scale, bold)

# ---------------- content (all real, first reported Sat 28 Nov 2026) ----------------
SUMMARY = ("TAIWAN AND VICTORIA VOTE, A SCHOOL BLAST IN KUNAR, "
           "AND BLACK FRIDAY HITS $13.1BN")

LEADS = [
    ("LEAD 1 - TAIWAN VOTES", RED, "ballot",
     ["TAIWAN SPLIT:", "KMT 11, DPP 10"],
     ["CHIANG KEEPS TAIPEI 53.7%",
      "DPP FLIPS TAICHUNG",
      "YUNLIN BY JUST 173 VOTES",
      "NUCLEAR VOTE PASSES 62%",
      "CHINA: 33 JETS, 8 SHIPS"]),
    ("LEAD 2 - VICTORIA VOTES", BLUE, "parliament",
     ["COALITION WINS", "VICTORIA IN A ROUT"],
     ["WILSON, 36, FIRST WOMAN",
      "PREMIER; YOUNGEST EVER",
      "CARROLL LOSES OWN SEAT",
      "ONE NATION 20.1%, 1ST SEAT",
      "LABOR PRIMARY FALLS 19 PTS"]),
    ("LEAD 3 - KUNAR BLAST", ORANGE, "blast",
     ["SCHOOL BLAST", "KILLS 10 IN KUNAR"],
     ["EXPLOSIVES DEPOT BESIDE",
      "SCHOOL; NEGLIGENCE BLAMED",
      "MOST WOUNDED ARE CHILDREN",
      "PRIMARY AND MIDDLE SCHOOL",
      "ASADABAD, KUNAR PROVINCE"]),
]

MARKETS = [
    "MARKETS - BLACK FRIDAY: ONLINE $13.1BN, +11.1%",
    "S&P 7,297 +1.60%  NASDAQ 24,130 +2.31%  GOLD $3,669 +3.75%",
    "BRENT $90.84 -3.98%  NIKKEI 58,711 +2.11%  FTSE 10,699 +0.84%",
]

# each story is a list of lines; first line gets a "* " bullet
REGIONS = [
    ("EUROPE", RED, [
        ["GERMANY PASSES RECORD EUR556BN BUDGET"],
        ["SPAIN VOTES SUNDAY IN SNAP ELECTION"],
        ["EU LEADERS FAIL TO AGREE 2028-34 BUDGET"],
        ["UK NET MIGRATION FALLS TO 77,000"],
        ["RUSSIA CLAIMS 1,246 DRONES DOWNED"],
        ["KATE DOC: MOUNTAINS, CANCER FIGHT"],
    ]),
    ("MIDDLE EAST", ORANGE, [
        ["ISRAEL STRIKE KILLS 2 MSF STAFF, GAZA"],
        ["SAUDI STOPS HOUTHI MISSILE AT RIYADH"],
        ["HOUTHIS CLAIM AIRPORT, REFINERY HITS"],
        ["NETANYAHU OFFERS ROTATION TO EISENKOT"],
        ["US DISABLES SHIP OFF OMAN OVER IRAN"],
        ["UN WARNS HUNGER TO DEEPEN IN MIDEAST"],
    ]),
    ("ASIA-PACIFIC", TEAL, [
        ["MYANMAR WEDDING STRIKE KILLS ABOUT 20"],
        ["N. KOREA HACKERS LAUNDER $6.3BN CRYPTO"],
        ["CHINA: BUDGET PUFFER JACKETS SELL FAST"],
        ["SAUDI FILM 7 DOGS OPENS IN CHINA"],
        ["TAIPEI TURNOUT 72.14%, UP ON 2022"],
        ["TAIWAN: 33 JETS, 8 WARSHIPS FROM CHINA"],
    ]),
    ("AFRICA", GREEN, [
        ["KENYA CULT LEADER GUILTY: 123 DEAD"],
        ["UGANDA TRIALS FIRST MRNA EBOLA VACCINE"],
        ["DRC EBOLA: 12,021 CASES, 5,904 DEAD",
         "66 HEALTH ZONES IN 8 PROVINCES HIT"],
        ["KENYA COURT: EBOLA SITE BROKE LAW"],
        ["8 BODIES ON MIGRANT BOAT, CANARIES"],
    ]),
    ("AMERICAS", BLUE, [
        ["PERU HELICOPTER CRASH KILLS 8"],
        ["EL NINO RAINS FLOOD PERU, ECUADOR"],
        ["CANADA COURT UPHOLDS QUEBEC BAN"],
        ["LA COAST HIT BY MAGNITUDE 5 QUAKE"],
        ["BRAZILIANS LURED TO FIGHT FOR RUSSIA"],
        ["EPA: NO LEAD IN WATER AFTER IOWA BLAST"],
    ]),
    ("TECH AND SPORT", PURPLE, [
        ["BRENTFORD THRASH MAN UTD 4-0"],
        ["LEEDS BEAT COVENTRY 3-0, LONGSTAFF 2"],
        ["IPSWICH HOLD VILLA 2-2; 7 WITHOUT WIN"],
        ["RUSSIAN AI FINISHES GOGOL NOVEL"],
        ["TRUMP-BACKED WLFI TOKEN FALLS 50%"],
        ["PENTAGON DENIES CLOUD CYBERATTACK"],
    ]),
]

NUMBERS = [
    ("1,246", "DRONES CLAIMED", "DOWNED"),
    ("173", "VOTES DECIDED", "YUNLIN"),
    ("356,906", "TOLD THEY WON", "THE JACKPOT"),
    ("72.14%", "TAIPEI TURNOUT", ""),
    ("$13.1BN", "BLACK FRIDAY", "ONLINE"),
    ("123", "CULT DEATHS", "IN KENYA"),
    ("49", "SEATS, VICTORIA", "COALITION"),
    ("20.1%", "ONE NATION", "FIRST PREFS"),
]

FUNNY = [
    ("BELGIUM LOTTERY TOLD 356,906 THEY WON THE JACKPOT.",
     "NOBODY HAD. EUR59M ROLLS OVER."),
    ("ISTANBUL HUNTED A LIONESS ALL DAY.",
     "OFFICIALS: IT WAS NOT A LION AT ALL."),
    ("NAKED TOURIST IN LUBECK WORE A SHOPPING BAG.",
     "LOCKED OUT AT 3.40AM, GOT TEA AND A SUIT."),
]

LEFT_OUT = [
    "ARGENTINA BANS CENTRAL BANK PRINTING - 26 NOV",
    "MARIO GAME SELLS FOR $96,875 - 25 NOV",
    "CHESS AT 6,277M ON CHIMBORAZO - 24 NOV",
]


def icon_ballot(x, y, c):
    frame(x, y + 3, 16, 12, c, 1)
    hline(x + 3, y + 7, 10, c, 1)
    line(x + 3, y + 12, x + 7, y + 17, c)
    line(x + 7, y + 17, x + 14, y + 5, c)


def icon_parliament(x, y, c):
    line(x + 1, y + 8, x + 9, y + 1, c)
    line(x + 9, y + 1, x + 17, y + 8, c)
    hline(x, y + 8, 18, c, 1)
    for cx in (2, 8, 14):
        vline(x + cx, y + 10, 6, c, 1)
    hline(x, y + 16, 18, c, 1)


def icon_blast(x, y, c):
    cx, cy = x + 9, y + 9
    for dx, dy in ((0, -9), (6, -6), (9, 0), (6, 6), (0, 9), (-6, 6),
                   (-9, 0), (-6, -6)):
        line(cx, cy, cx + dx, cy + dy, c)
    disc(cx, cy, 3, c)


ICONS = {"ballot": icon_ballot, "parliament": icon_parliament, "blast": icon_blast}

# ---------------- draw ----------------
fill(0, 0, W, H, PAPER)

# masthead: 0-64, summary 70, rule 90
fill(0, 0, W, 64, NAVY)
center(6, "THE WORLD IN ONE PICTURE", WHITE, 4, bold=True)
center(40, "SATURDAY 28 NOVEMBER 2026  -  41 STORIES  -  10 REGIONS", GOLD, 2, bold=True)
text(8, 70, SUMMARY, INK, 2, bold=True)
hline(8, 90, W - 16, INK, 2)

# three leads: y 98-250, three columns of 320
LY, LH, LW = 98, 152, 320
for i, (label, accent, icon, head, body) in enumerate(LEADS):
    bx = 8 + i * (LW + 24)
    fill(bx, LY, LW, LH, WHITE)
    frame(bx, LY, LW, LH, INK, 2)
    fill(bx, LY, LW, 22, accent)
    text(bx + 8, LY + 4, label, WHITE, 2, bold=True)
    ICONS[icon](bx + LW - 26, LY + 2, WHITE)
    yy = LY + 30
    for ln in head:
        text(bx + 10, yy, ln, INK, 2, bold=True)
        yy += 16
    yy = LY + 68
    for ln in body:
        text(bx + 10, yy, ln, INK, 2)
        yy += 14

# markets strip: y 256-306
MY = 256
fill(8, MY, W - 16, 50, NAVY2)
text(16, MY + 4, MARKETS[0], GOLD, 2, bold=True)
text(16, MY + 19, MARKETS[1], WHITE, 2)
text(16, MY + 34, MARKETS[2], WHITE, 2)

# region grid: 2 cols x 3 rows, y 312-696
RY, RH, RW, GAP = 312, 124, 500, 6
for idx, (name, color, stories) in enumerate(REGIONS):
    col, row = idx % 2, idx // 2
    bx = 8 + col * (RW + 8)
    by = RY + row * (RH + GAP)
    fill(bx, by, RW, RH, WHITE)
    frame(bx, by, RW, RH, INK, 2)
    fill(bx, by, RW, 22, color)
    text(bx + 8, by + 4, name, WHITE, 2, bold=True)
    yy = by + 28
    for st in stories:
        text(bx + 10, yy, "* " + st[0], INK, 2)
        yy += 15
        for cont in st[1:]:
            text(bx + 10, yy, "  " + cont, INK, 2)
            yy += 15

# numbers strip: y 702-762, eight cells
NY = 702
fill(8, NY, W - 16, 60, LIGHT)
frame(8, NY, W - 16, 60, INK, 2)
text(16, NY + 4, "THE DAY IN NUMBERS", INK, 2, bold=True)
for i, (num, lab1, lab2) in enumerate(NUMBERS):
    cx0 = 16 + i * 126
    cx1 = cx0 + 126
    text(cx0 + (126 - tw(num, 2)) // 2, NY + 22, num, RED, 2, bold=True)
    if lab1:
        text(cx0 + (126 - tw(lab1, 1)) // 2, NY + 40, lab1, INK, 1)
    if lab2:
        text(cx0 + (126 - tw(lab2, 1)) // 2, NY + 49, lab2, INK, 1)

# map band: y 768-854
MAPY = 768
fill(8, MAPY, W - 16, 86, MAPSEA)
frame(8, MAPY, W - 16, 86, INK, 2)
text(16, MAPY + 4, "WHERE IT HAPPENED", INK, 2, bold=True)
ox, oy = 8, MAPY + 20
poly([(ox + 60, oy + 14), (ox + 150, oy + 3), (ox + 235, oy + 9), (ox + 250, oy + 29),
      (ox + 200, oy + 41), (ox + 150, oy + 54), (ox + 90, oy + 45), (ox + 55, oy + 29)], MAPLAND)
poly([(ox + 280, oy + 34), (ox + 330, oy + 30), (ox + 350, oy + 51), (ox + 320, oy + 66),
      (ox + 290, oy + 54)], MAPLAND)
poly([(ox + 470, oy + 6), (ox + 530, oy + 3), (ox + 545, oy + 20), (ox + 500, oy + 29),
      (ox + 465, oy + 20)], MAPLAND)
poly([(ox + 470, oy + 30), (ox + 540, oy + 27), (ox + 560, oy + 53), (ox + 520, oy + 68),
      (ox + 480, oy + 57), (ox + 460, oy + 39)], MAPLAND)
poly([(ox + 550, oy + 5), (ox + 700, oy + 2), (ox + 780, oy + 14), (ox + 760, oy + 39),
      (ox + 650, oy + 45), (ox + 580, oy + 33), (ox + 545, oy + 20)], MAPLAND)
poly([(ox + 800, oy + 48), (ox + 870, oy + 45), (ox + 880, oy + 60), (ox + 820, oy + 63)], MAPLAND)
PINS = [
    # (x, y, label, label dx, label dy) — offsets keep crowded labels apart
    (95, 32, "LOS ANGELES", 6, -4),
    (300, 52, "LIMA", 6, -4),
    (490, 12, "LONDON", -42, -4),
    (472, 20, "MADRID", 6, 8),
    (520, 10, "BERLIN", 6, -4),
    (548, 16, "KYIV", 6, 8),
    (590, 8, "MOSCOW", 6, -4),
    (560, 33, "GAZA", 6, 8),
    (585, 36, "RIYADH", 6, -4),
    (530, 52, "NAIROBI", 6, -4),
    (640, 22, "KUNAR", 6, -12),
    (700, 30, "MOE BYE", 6, -4),
    (745, 26, "TAIPEI", 6, -4),
    (855, 58, "MELBOURNE", 6, -4),
]
for (pxx, pyy, lab, dx, dy) in PINS:
    disc(ox + pxx, oy + pyy, 4, RED)
    text(ox + pxx + dx, oy + pyy + dy, lab, INK, 1, bold=True)

# funny + left out: y 860-976
FY, FH, FW = 860, 116, 656
fill(8, FY, FW, FH, WHITE)
frame(8, FY, FW, FH, INK, 2)
fill(8, FY, FW, 20, GOLD)
text(16, FY + 3, "FUNNY BUT TRUE - REAL, 28 NOV", INK, 2, bold=True)
fy = FY + 24
for a, b in FUNNY:
    text(16, fy, a, INK, 2)
    fy += 14
    text(16, fy, b, INK, 2)
    fy += 16
LX = 8 + FW + 8
LW2 = W - 16 - FW - 8
fill(LX, FY, LW2, FH, WHITE)
frame(LX, FY, LW2, FH, INK, 2)
fill(LX, FY, LW2, 20, GREY)
text(LX + 8, FY + 3, "LEFT OUT - OLDER NEWS", WHITE, 2, bold=True)
ly = FY + 28
for ln in LEFT_OUT:
    text(LX + 8, ly, ln, INK, 1)
    ly += 12

# footer
text(8, 984, "SOURCES: AP, REUTERS, BBC, FOCUS TAIWAN, ABC, ADOBE ANALYTICS, THE ODD BRIEF,",
     GREY, 1)
text(8, 994, "HORIZON, ONETURN, XINHUA - ALL STORIES FIRST REPORTED SATURDAY 28 NOVEMBER 2026.",
     GREY, 1)
hline(8, 1008, W - 16, INK, 1)


def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw.extend(buf[y * W * 3:(y + 1) * W * 3])
    comp = zlib.compress(bytes(raw), 9)

    def chunk(typ, data):
        c = struct.pack('>I', len(data)) + typ + data
        return c + struct.pack('>I', zlib.crc32(typ + data) & 0xFFFFFFFF)

    png = b'\x89PNG\r\n\x1a\n'
    png += chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
    png += chunk(b'IDAT', comp)
    png += chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(png)
    return len(png)


if __name__ == '__main__':
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else 'entry.png'
    n = write_png(out)
    print(f'wrote {out}: {n} bytes, {W}x{H}')
