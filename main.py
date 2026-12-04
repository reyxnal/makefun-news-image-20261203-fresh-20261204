#!/usr/bin/env python3
"""Draw a one-day world-news front page for Thursday 3 December 2026.

Standard library only. The program writes a deterministic 1024x1024 PNG.
"""

import os
import struct
import zlib

W = 1024
H = 1024

BG = (247, 242, 231)
INK = (18, 24, 38)
NAVY = (13, 27, 48)
WHITE = (255, 255, 255)
PANEL = (255, 252, 244)
RED = (190, 35, 45)
BLUE = (31, 95, 153)
TEAL = (0, 128, 128)
ORANGE = (230, 126, 34)
GOLD = (212, 160, 32)
GREEN = (46, 125, 50)
PURPLE = (104, 73, 151)
MUTED = (52, 60, 72)
LIGHT_BLUE = (205, 226, 242)
LIGHT_RED = (250, 220, 220)
LIGHT_GREEN = (218, 238, 218)
LIGHT_GOLD = (252, 238, 196)

FONT = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".####", "#....", "#....", "#....", "#....", "#....", ".####"],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "J": ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    "X": ["#...#", ".#.#.", "..#..", "..#..", "..#..", ".#.#.", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "0": [".###.", "#..##", "#.#.#", "##..#", "#...#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "3": ["#####", "...#.", "..#..", "...#.", "....#", "#...#", ".###."],
    "4": ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": [".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."],
    " ": [".....", ".....", ".....", ".....", ".....", ".....", "....."],
    "-": [".....", ".....", ".....", "#####", ".....", ".....", "....."],
    ".": [".....", ".....", ".....", ".....", ".....", ".##..", ".##.."],
    ",": [".....", ".....", ".....", ".....", ".##..", ".##..", ".#..."],
    ":": [".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."],
    ";": [".....", ".##..", ".##..", ".....", ".##..", ".##..", ".#..."],
    "'": ["..#..", "..#..", ".#...", ".....", ".....", ".....", "....."],
    '"': [".#.#.", ".#.#.", ".....", ".....", ".....", ".....", "....."],
    "/": ["....#", "....#", "...#.", "..#..", ".#...", "#....", "#...."],
    "(": ["...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."],
    ")": [".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."],
    "+": [".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."],
    "$": ["..#..", ".####", "#.#..", ".###.", "..#.#", "####.", "..#.."],
    "%": ["##..#", "##.#.", "....#", "...#.", "..#..", ".#...", "#..##"],
    "!": ["..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."],
    "?": [".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."],
    "&": [".#...", "#.#..", "#.#..", ".#...", "#.#.#", "#..#.", ".##.#"],
    "=": [".....", ".....", "#####", ".....", "#####", ".....", "....."],
    "<": ["...#.", "..#..", ".#...", "#....", ".#...", "..#..", "...#."],
    ">": [".#...", "..#..", "...#.", "....#", "...#.", "..#..", ".#..."],
}


class Canvas:
    def __init__(self):
        self.px = bytearray(W * H * 3)
        self.rect(0, 0, W, H, BG)

    def set(self, x, y, color):
        if 0 <= x < W and 0 <= y < H:
            i = (y * W + x) * 3
            self.px[i:i + 3] = bytes(color)

    def rect(self, x, y, w, h, color):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(W, x + w)
        y1 = min(H, y + h)
        row = bytes(color) * max(0, x1 - x0)
        for yy in range(y0, y1):
            i = (yy * W + x0) * 3
            self.px[i:i + len(row)] = row

    def border(self, x, y, w, h, color, t=3):
        self.rect(x, y, w, t, color)
        self.rect(x, y + h - t, w, t, color)
        self.rect(x, y, t, h, color)
        self.rect(x + w - t, y, t, h, color)

    def line(self, x0, y0, x1, y1, color, t=2):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for s in range(steps + 1):
            x = round(x0 + (x1 - x0) * s / steps)
            y = round(y0 + (y1 - y0) * s / steps)
            self.rect(x - t // 2, y - t // 2, t, t, color)

    def circle(self, cx, cy, r, color, fill=True, t=2):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                d = (xx - cx) * (xx - cx) + (yy - cy) * (yy - cy)
                if fill and d <= r * r:
                    self.set(xx, yy, color)
                elif not fill and (r - t) * (r - t) <= d <= r * r:
                    self.set(xx, yy, color)

    def ellipse(self, cx, cy, rx, ry, color):
        for yy in range(cy - ry, cy + ry + 1):
            for xx in range(cx - rx, cx + rx + 1):
                if ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1:
                    self.set(xx, yy, color)

    def polygon(self, pts, color):
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        for yy in range(min(ys), max(ys) + 1):
            for xx in range(min(xs), max(xs) + 1):
                inside = False
                j = len(pts) - 1
                for i in range(len(pts)):
                    xi, yi = pts[i]
                    xj, yj = pts[j]
                    if ((yi > yy) != (yj > yy)) and (xx < (xj - xi) * (yy - yi) / (yj - yi) + xi):
                        inside = not inside
                    j = i
                if inside:
                    self.set(xx, yy, color)

    def text_width(self, text, scale, spacing=1):
        if not text:
            return 0
        return len(text) * (5 + spacing) * scale - spacing * scale

    def text(self, x, y, text, scale, color, spacing=1):
        text = text.upper()
        cx = x
        for ch in text:
            glyph = FONT.get(ch, FONT["?"])
            for gy, row in enumerate(glyph):
                for gx, bit in enumerate(row):
                    if bit == "#":
                        self.rect(cx + gx * scale, y + gy * scale, scale, scale, color)
            cx += (5 + spacing) * scale
        return cx - x

    def wrapped(self, x, y, w, text, scale, color, line_gap=5, max_lines=None, spacing=1):
        char_w = (5 + spacing) * scale
        max_chars = max(1, (w + spacing * scale) // char_w)
        words = text.upper().split()
        lines = []
        cur = ""
        for word in words:
            trial = word if not cur else cur + " " + word
            if len(trial) <= max_chars:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        if max_lines is not None:
            lines = lines[:max_lines]
        yy = y
        for line in lines:
            self.text(x, yy, line, scale, color, spacing)
            yy += 7 * scale + line_gap
        return yy


def panel(c, x, y, w, h, tag, color):
    c.rect(x, y, w, h, PANEL)
    c.border(x, y, w, h, INK, 3)
    c.rect(x + 3, y + 3, w - 6, 24, color)
    c.text(x + 10, y + 8, tag, 2, WHITE)


def draw_mall(c, x, y):
    c.rect(x, y + 42, 150, 76, LIGHT_BLUE)
    c.border(x, y + 42, 150, 76, INK, 3)
    c.rect(x + 12, y + 24, 126, 18, BLUE)
    for r in range(3):
        for col in range(5):
            c.rect(x + 14 + col * 27, y + 54 + r * 20, 16, 11, WHITE)
    c.circle(x + 118, y + 18, 17, MUTED)
    c.circle(x + 140, y + 8, 12, MUTED)
    c.line(x + 104, y + 34, x + 132, y + 58, RED, 5)
    c.line(x + 132, y + 34, x + 104, y + 58, RED, 5)


def draw_thermo(c, x, y):
    c.rect(x + 34, y, 18, 96, WHITE)
    c.border(x + 34, y, 18, 96, INK, 3)
    c.rect(x + 39, y + 22, 8, 70, RED)
    c.circle(x + 43, y + 108, 24, RED)
    c.circle(x + 43, y + 108, 24, INK, False, 3)
    for i in range(5):
        c.line(x + 58, y + 12 + i * 18, x + 76, y + 12 + i * 18, INK, 2)
    c.circle(x + 128, y + 58, 42, LIGHT_BLUE)
    c.circle(x + 128, y + 58, 42, INK, False, 3)
    c.line(x + 86, y + 58, x + 170, y + 58, BLUE, 2)
    c.line(x + 128, y + 16, x + 128, y + 100, BLUE, 2)


def draw_parliament(c, x, y):
    c.circle(x + 54, y + 28, 24, LIGHT_GOLD)
    c.rect(x + 18, y + 28, 72, 8, GOLD)
    c.rect(x + 12, y + 62, 84, 7, INK)
    for i in range(5):
        c.rect(x + 20 + i * 16, y + 38, 6, 24, WHITE)
        c.border(x + 20 + i * 16, y + 38, 6, 24, INK, 2)


def draw_oil(c, x, y):
    c.rect(x + 10, y + 8, 42, 58, INK)
    c.rect(x + 10, y + 22, 42, 6, GOLD)
    c.rect(x + 10, y + 50, 42, 6, GOLD)
    c.text(x + 16, y + 32, "OIL", 1, WHITE)
    c.line(x + 64, y + 14, x + 104, y + 52, RED, 4)
    c.line(x + 104, y + 52, x + 90, y + 50, RED, 3)
    c.line(x + 104, y + 52, x + 102, y + 38, RED, 3)


def draw_tents(c, x, y):
    for i, tx in enumerate([x, x + 42, x + 84]):
        c.polygon([(tx, y + 56), (tx + 20, y + 24), (tx + 40, y + 56)], WHITE if i != 1 else LIGHT_BLUE)
        c.line(tx, y + 56, tx + 20, y + 24, INK, 3)
        c.line(tx + 20, y + 24, tx + 40, y + 56, INK, 3)
        c.line(tx, y + 56, tx + 40, y + 56, INK, 3)
    for i in range(6):
        c.line(x + 6 + i * 20, y + 2, x + i * 20, y + 18, BLUE, 3)
    c.ellipse(x + 62, y + 66, 60, 7, LIGHT_BLUE)


def draw_train(c, x, y):
    c.rect(x + 6, y + 20, 104, 30, TEAL)
    c.border(x + 6, y + 20, 104, 30, INK, 3)
    for i in range(4):
        c.rect(x + 14 + i * 22, y + 27, 14, 10, WHITE)
    c.circle(x + 28, y + 56, 7, INK)
    c.circle(x + 84, y + 56, 7, INK)
    c.line(x, y + 66, x + 116, y + 66, INK, 3)
    c.line(x + 96, y + 6, x + 116, y + 20, RED, 3)


def draw_map(c, x, y, w, h):
    c.rect(x, y, w, h, (225, 238, 248))
    c.border(x, y, w, h, INK, 2)
    # Simplified continents: enough for pins, not a navigation chart.
    c.polygon([(x+28,y+34),(x+86,y+22),(x+112,y+48),(x+88,y+76),(x+46,y+82),(x+24,y+58)], (151, 196, 132))
    c.polygon([(x+82,y+88),(x+112,y+92),(x+104,y+132),(x+78,y+142),(x+68,y+112)], (151, 196, 132))
    c.polygon([(x+150,y+28),(x+206,y+20),(x+226,y+44),(x+196,y+66),(x+158,y+60)], (151, 196, 132))
    c.polygon([(x+176,y+70),(x+220,y+72),(x+232,y+108),(x+196,y+132),(x+168,y+104)], (151, 196, 132))
    c.polygon([(x+230,y+30),(x+310,y+24),(x+336,y+54),(x+292,y+78),(x+244,y+66)], (151, 196, 132))
    c.polygon([(x+282,y+104),(x+326,y+100),(x+340,y+124),(x+296,y+136),(x+276,y+120)], (151, 196, 132))
    pins = [
        (x+64, y+48, "US", 9, -5),
        (x+96, y+112, "BR", 9, -5),
        (x+170, y+40, "EU", 9, -5),
        (x+224, y+40, "KYIV", -26, -15),
        (x+216, y+66, "GAZA", -32, -5),
        (x+268, y+62, "INDIA", -30, 10),
        (x+306, y+48, "CHINA", -38, -10),
    ]
    for px, py, label, dx, dy in pins:
        c.circle(px, py, 7, RED)
        c.circle(px, py, 7, INK, False, 2)
        c.text(px + dx, py + dy, label, 1, INK)


def build():
    c = Canvas()
    c.rect(0, 0, W, 124, NAVY)
    c.text(24, 14, "THE WORLD IN ONE DAY", 2, GOLD)
    c.text(24, 36, "THU 3 DEC 2026", 7, WHITE)
    c.text(24, 98, "SPECIFIC EVENTS - SOURCES NAMED - DATE CHECK AT FOOT", 2, LIGHT_BLUE)
    c.rect(790, 18, 210, 88, RED)
    c.text(812, 30, "ONE DAY", 4, WHITE)
    c.text(812, 66, "CHECKED", 4, WHITE)

    stats = [("4 KILLED", "KYIV MALL", RED), ("+2.05C", "NOV RECORD", ORANGE), ("177-65", "INDIA VOTE", PURPLE), ("$92.94", "BRENT CLOSE", BLUE)]
    for i, (big, small, color) in enumerate(stats):
        x = 16 + i * 252
        c.rect(x, 134, 240, 44, WHITE)
        c.border(x, 134, 240, 44, INK, 3)
        c.rect(x + 3, 137, 10, 38, color)
        c.text(x + 22, 141, big, 3, INK)
        c.text(x + 22, 164, small, 1, MUTED)

    panel(c, 16, 188, 512, 252, "KYIV - AP/REUTERS", RED)
    draw_mall(c, 344, 226)
    c.text(32, 224, "MALL STRIKE", 5, INK)
    c.text(32, 264, "KILLS 4", 5, RED)
    c.wrapped(32, 312, 292, "RUSSIAN STRIKE HIT OASIS MALL, OBOLON. 12 WOUNDED AT MALL.", 2, INK, 5, 4)
    c.wrapped(32, 378, 470, "THIRD DAY OF DAYTIME ATTACKS. CONTEXT: 24 KILLED PREVIOUS DAY.", 2, MUTED, 5, 2)

    panel(c, 540, 188, 468, 252, "CLIMATE - COPERNICUS", ORANGE)
    draw_thermo(c, 806, 224)
    c.text(556, 224, "NOVEMBER", 5, INK)
    c.text(556, 264, "PAST 2C", 5, ORANGE)
    c.wrapped(556, 312, 238, "+2.05C VS 1850-1900. PRELIMINARY ERA5.", 2, INK, 5, 3)
    c.wrapped(556, 380, 436, "15 DAYS AT/ABOVE 2C; NOV 28 +2.30C. NOT THE LONG-TERM PARIS LIMIT.", 2, MUTED, 5, 2)

    panel(c, 16, 452, 326, 208, "INDIA - PARLIAMENT", PURPLE)
    draw_parliament(c, 236, 488)
    c.text(32, 490, "850 CAP", 4, INK)
    c.wrapped(32, 532, 170, "RAJYA SABHA 177-65.", 2, INK, 5, 2)
    c.wrapped(32, 572, 294, "CAP 550 TO 850; +50% SEATS. WOMEN'S RESERVATION. NEEDS RATIFICATION + ASSENT.", 2, MUTED, 5, 4)

    panel(c, 354, 452, 326, 208, "ENERGY - REUTERS", BLUE)
    draw_oil(c, 586, 488)
    c.text(370, 490, "BRENT -2.5%", 3, INK)
    c.wrapped(370, 566, 294, "BRENT $92.94, -$2.39. WTI $84.36, -3%. US STOCK BUILD + RECORD OUTPUT BEAT GULF WORRIES.", 2, MUTED, 5, 5)

    panel(c, 692, 452, 316, 208, "GAZA/SUDAN - UN/REUTERS", TEAL)
    draw_tents(c, 852, 488)
    c.text(708, 490, "TENTS", 3, INK)
    c.text(708, 516, "FLOODED", 3, TEAL)
    c.wrapped(708, 556, 284, "RAIN FLOODED TENTS. OCHA 1.4M SHELTERED. UN 2,800+ DAMAGED.", 2, MUTED, 5, 3)
    c.wrapped(708, 616, 284, "SUDAN: FOOD-PRICE SHOCK; FAMINE RISK.", 2, INK, 5, 2)

    panel(c, 16, 664, 326, 158, "KIM - REUTERS/KCNA", TEAL)
    draw_train(c, 214, 696)
    c.text(32, 696, "KIM LEAVES", 3, INK)
    c.text(32, 722, "CHINA", 3, TEAL)
    c.wrapped(32, 766, 294, "LEFT TIANJIN THU AFTER XI TALKS. KCNA: NEW STAGE. RETURN WAS FRI.", 2, MUTED, 4, 3)

    panel(c, 354, 664, 326, 158, "EUROPE - REUTERS", GREEN)
    c.text(370, 696, "SPAIN UK FR", 3, INK)
    c.wrapped(370, 728, 294, "SPAIN: PP+VOX MET, 134+52. UK: RANSOM PAY BAN. FR LE PEN: DEBT RISK, NO UKRAINE BILLIONS.", 2, MUTED, 4, 5)

    panel(c, 692, 664, 316, 158, "AMERICAS - REUTERS", GOLD)
    c.text(708, 696, "US LAW + JOBS", 3, INK)
    c.wrapped(708, 728, 284, "US CLAIMS 181,000 LOWEST SINCE 1969. TRUMP SIGNS PERMIT LAW. BRAZIL -0.4%. MEXICO TALKS; >80 UNCONFIRMED.", 2, MUTED, 4, 5)

    panel(c, 16, 828, 360, 180, "MAP PINS - 3 DEC", BLUE)
    draw_map(c, 28, 862, 336, 126)

    panel(c, 388, 828, 360, 180, "ALSO ON 3 DEC", INK)
    lines = [
        "ISM NOV SERVICES 55.8",
        "BMW BRAZIL R$1.6BN BY 2029",
        "ANTHROPIC LAB: INDIA 2027",
        "ISRAEL-INDIA FTA TALKS SUN",
        "KOREA: KIM SENTENCE UPHELD",
        "GERMANY CALLS RUSSIAN ENVOY",
        "NORTHERN STAR: NO BID VIEW",
        "FR/UK NOV PMI 47.7/53.3",
        "HUANG; BHP SMELTING PUSH",
        "UBS: 3,302 BILLIONAIRES",
    ]
    yy = 856
    for line in lines:
        c.text(402, yy, line, 2, INK)
        yy += 15

    panel(c, 760, 828, 248, 180, "DATE CHECK", RED)
    checks = [
        "NOT 3 DEC EVENTS:",
        "EMBASSY HIT 2 DEC",
        "GOLD BID 2 DEC",
        "CANADA 30 NOV",
        "MAURITANIA 1-2 DEC",
        "NEPAL 1 DEC",
        "REPORTED LATER ONLY",
    ]
    yy = 862
    for line in checks:
        c.text(772, yy, line, 2, INK)
        yy += 18
    return c


def png_bytes(canvas):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        start = y * W * 3
        raw.extend(canvas.px[start:start + W * 3])

    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b"")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    data = png_bytes(build())
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
