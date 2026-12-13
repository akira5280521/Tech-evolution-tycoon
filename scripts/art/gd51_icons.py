#!/usr/bin/env python3
"""Hand-drawn 128x128 icons (Dec 4, 2026): the coolant unit and the board memory parts.

Every icon is drawn flat and straight on, native 128 px, nearest-neighbour only, no Retro
Diffusion. Reference photos and drawings were used only to measure; no pixels are copied
and no photo is in the repo (sources are in docs/hardware/icons-gd51-2026-12-04.md):

  cdu            CoolIT CHx650 row CDU (DCD / CoolIT product photo), front door, rectified
  m-cpq1/2       Compaq Deskpro 386 1-2 MB 32-bit memory board (assy 000450), service guide figure 8-5a
  m-cpq4/8       Compaq Deskpro 386 4-8 MB 32-bit memory board (assy 000459), service guide figure 8-5b
  m-a310-1       Acorn A310 motherboard DRAM bank, 32 x 4464 (Chris's Acorns, A310 motherboard photo)
  m-a310-4       IFEL A310 4MB/2MB RAM upgrade board (Wikimedia Commons, top view)
  m-a1200-chip   Amiga 1200 Chip RAM, four Hitachi HM514260AJ8 SOJ chips (Wikimedia Commons photo, rectified)
  m-a1200-fast4/8  DKB 1202 trapdoor RAM card (Big Book of Amiga Hardware photo)

Run from the repo root:  python3 scripts/art/gd51_icons.py [outdir]
"""
import os
import random
import sys
from PIL import Image
from v5_lock import guarded_save  # these icons are locked v5 icons

BENCH_BG = (13, 14, 32)
PART_BG = (18, 16, 20)

# 5x7 label font (digits, M, B, K) for the capacity line under a memory icon
F57 = {
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00110", "01000", "10000", "11111"],
    "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    " ": ["00000"] * 7,
}
# 3x5 silkscreen font
F35 = {
    "0": ["111", "101", "101", "101", "111"], "1": ["010", "110", "010", "010", "111"],
    "2": ["111", "001", "111", "100", "111"], "3": ["111", "001", "111", "001", "111"],
    "4": ["101", "101", "111", "001", "001"], "5": ["111", "100", "111", "001", "111"],
    "8": ["111", "101", "111", "101", "111"], "A": ["010", "101", "111", "101", "101"],
    "M": ["101", "111", "111", "101", "101"], "B": ["110", "101", "110", "101", "110"],
}


class Canvas:
    def __init__(self, bg, ox=0, oy=0, w=128, h=128):
        self.im = Image.new("RGB", (128, 128), bg)
        self.px = self.im.load()
        self.ox, self.oy, self.w, self.h = ox, oy, w, h
        self.bg = bg

    def dot(self, x, y, c):
        if c is None or not (0 <= x < self.w and 0 <= y < self.h):
            return
        X, Y = self.ox + x, self.oy + y
        if 0 <= X < 128 and 0 <= Y < 128:
            self.px[X, Y] = c

    def get(self, x, y):
        return self.px[self.ox + x, self.oy + y]

    def rect(self, x, y, w, h, c):
        for j in range(y, y + h):
            for i in range(x, x + w):
                self.dot(i, j, c)

    def hline(self, x, y, n, c):
        self.rect(x, y, n, 1, c)

    def vline(self, x, y, n, c):
        self.rect(x, y, 1, n, c)

    def frame(self, x, y, w, h, c):
        self.hline(x, y, w, c); self.hline(x, y + h - 1, w, c)
        self.vline(x, y, h, c); self.vline(x + w - 1, y, h, c)

    def text35(self, x, y, s, c):
        for ch in s:
            g = F35.get(ch)
            if g:
                for j, row in enumerate(g):
                    for i, b in enumerate(row):
                        if b == "1":
                            self.dot(x + i, y + j, c)
            x += 4
        return x

    def label(self, s, cy=94, c=(238, 236, 230)):
        """Capacity line centred under the picture, the same 7-row size as the old chip icons."""
        wpx = len(s) * 6 - 1
        x = (128 - wpx) // 2
        saved = (self.ox, self.oy, self.w, self.h)
        self.ox = self.oy = 0; self.w = self.h = 128
        for ch in s:
            for j, row in enumerate(F57[ch]):
                for i, b in enumerate(row):
                    if b == "1":
                        self.dot(x + i, cy + j, c)
            x += 6
        self.ox, self.oy, self.w, self.h = saved


def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c)


# ===========================================================================
# Glacier Works CHx650 coolant distribution unit: the front door of the cabinet
# ===========================================================================
def draw_cdu(out):
    cv = Canvas(PART_BG, ox=52, oy=21, w=24, h=84)
    BODY, MID, DK, BLK = (40, 40, 47), (52, 52, 60), (22, 22, 27), (9, 9, 12)
    HI, EDGE = (84, 84, 96), (26, 26, 31)
    # cabinet shell: black powder coat, light from the top left
    cv.rect(0, 0, 24, 78, BODY)
    cv.vline(0, 0, 78, HI); cv.vline(1, 0, 78, BLK)            # corner post and the door's hinge gap
    cv.vline(2, 5, 70, MID); cv.vline(3, 5, 70, (45, 45, 52))
    cv.vline(22, 0, 78, DK); cv.vline(23, 0, 78, EDGE)
    # top cap with louvres (the photo's fine slotted lid), a seam, then the header band
    cv.hline(0, 0, 24, (66, 66, 76))
    for x in range(1, 23):
        cv.dot(x, 1, (30, 30, 36) if x % 2 else (58, 58, 66))
    cv.hline(0, 2, 24, BLK)
    cv.rect(0, 3, 24, 2, MID)
    cv.hline(2, 4, 20, (36, 36, 43))
    cv.hline(0, 5, 24, BLK)                                     # gap above the door
    # maker plate: wordmark, divider, "Rack DCLC CHx" line (a parody wordmark; drawn as marks at this size)
    for x in (15, 16, 17, 18):
        cv.dot(x, 8, (218, 220, 226))
    cv.dot(17, 9, (160, 162, 170)); cv.dot(18, 9, (160, 162, 170))
    cv.vline(19, 8, 2, (118, 120, 128))
    for x in (20, 21, 22):
        cv.dot(x, 8, (218, 220, 226))
    cv.dot(20, 9, (160, 162, 170)); cv.dot(21, 9, (160, 162, 170))
    # touch screen: silver bezel, pale glass
    cv.rect(15, 14, 7, 5, (150, 152, 160))
    cv.hline(15, 14, 7, (196, 198, 206)); cv.vline(15, 14, 5, (196, 198, 206))
    cv.hline(15, 18, 7, (96, 98, 106)); cv.vline(21, 14, 5, (110, 112, 120))
    cv.rect(16, 15, 5, 3, (206, 210, 220))
    cv.hline(16, 15, 5, (232, 236, 242))
    # two small slotted vents on the door
    for y in (14, 21):
        for x in range(5, 10):
            cv.dot(x, y, (10, 10, 13)); cv.dot(x, y + 1, (10, 10, 13) if x % 2 else BODY)
    # door lock
    cv.dot(20, 42, (214, 216, 222)); cv.dot(21, 42, (120, 122, 130))
    # two round fan grilles low on the door, each with a yellow hub label
    for cx, cy in ((7, 70), (16, 69)):
        for j in range(-4, 5):
            for i in range(-4, 5):
                d = i * i + j * j
                if d <= 14:
                    cv.dot(cx + i, cy + j, (12, 12, 15) if (cy + j) % 2 == 0 else (30, 30, 36))
                elif d <= 17:
                    cv.dot(cx + i, cy + j, (28, 28, 34))
        cv.dot(cx, cy, (236, 198, 40)); cv.dot(cx, cy - 1, (236, 198, 40)); cv.dot(cx + 1, cy, (140, 112, 20))
    cv.hline(0, 76, 24, BLK)
    cv.hline(0, 77, 24, BLK)
    # plinth and the casters
    cv.rect(0, 78, 24, 3, (24, 24, 29)); cv.hline(0, 78, 24, (58, 58, 68)); cv.hline(0, 80, 24, BLK)
    for x0 in (2, 18):
        cv.rect(x0, 81, 4, 3, (128, 130, 138)); cv.rect(x0 + 1, 82, 2, 1, (30, 30, 36)); cv.hline(x0, 81, 4, (176, 178, 186))
    cv.rect(10, 81, 4, 2, (36, 36, 42))                          # levelling foot
    guarded_save(cv.im, os.path.join(out, "parts", "cdu.png"), optimize=True)


# ===========================================================================
# Compaq Deskpro 386 32-bit memory boards (service guide figures 8-5a / 8-5b)
# ===========================================================================
def draw_compaq(out, ident, mb, big):
    """big=False: 1-2 MB board (256K chips), big=True: 4-8 MB board (1 Mbit chips).
    The right-hand 'soldered' bank is always filled; the left 'socketed' bank holds the upgrade."""
    W, H = 86, 36
    cv = Canvas(BENCH_BG, ox=21, oy=41, w=W, h=H)
    PCB, PCB_D, PCB_L = (30, 98, 62), (20, 72, 46), (50, 134, 86)
    CH, CH_L, CH_D = (24, 24, 29), (74, 74, 84), (12, 12, 15)
    SOCK, SOCK_L = (17, 28, 22), (96, 112, 100)
    SILK, GOLD, SIL = (214, 220, 210), (222, 184, 72), (176, 180, 186)
    rnd = random.Random(386 + mb)
    cv.rect(0, 0, W, H, PCB)
    cv.frame(0, 0, W, H, PCB_D)
    # traces in the gaps between the chip rows and columns
    for y in range(6, H - 2, 3):
        for x0 in range(17, 84, 8):
            if rnd.random() < .6:
                cv.hline(x0 + 6, y + 2, 2, PCB_L)
    for x in range(24, 82, 8):
        for y0 in range(4, H - 4, 3):
            if rnd.random() < .35:
                cv.vline(x, y0, 3, PCB_L)
    cv.hline(14, 34, 17, SILK) if False else None
    # the two board-to-board connectors at each short end: long black headers with gold pins
    for cx in (1, 83):
        cv.rect(cx, 10, 2, 15, (14, 14, 18)); cv.vline(cx, 10, 15, (50, 50, 58))
        for y in range(11, 24, 2):
            cv.dot(cx + 1, y, GOLD)
    # mounting standoffs
    for hx, hy in ((1, 3), (1, 30), (83, 3), (83, 30), (42, 0)):
        cv.rect(hx, hy, 3, 3, SIL); cv.dot(hx + 1, hy + 1, (40, 44, 42))
    # logic and buffers: a stack of eight dark parts, jumper J101 beside them
    wid = (9, 7, 9, 9, 12, 10, 12, 10)
    for k, w in enumerate(wid):
        y = 2 + k * 4
        cv.rect(5, y, w, 3, CH); cv.hline(5, y, w, CH_L)
    cv.rect(16, 14, 2, 4, SILK); cv.dot(16, 15, GOLD); cv.dot(17, 15, GOLD); cv.dot(16, 16, GOLD)

    def chip(x, y, on):
        if on:
            cv.rect(x, y, 6, 2, CH); cv.hline(x, y, 6, CH_L); cv.hline(x, y + 1, 6, CH_D)
        else:
            cv.rect(x, y, 6, 2, SOCK); cv.hline(x, y, 6, SOCK_L)
    for r in range(9):                                   # bank 3 socketed: 4 columns x 9 rows (U1-U4 ... U65-U68)
        for c in range(4):
            chip(18 + c * 8, 5 + r * 3, mb in (2, 8))
    for k, x0 in enumerate((49, 59, 69)):                # three tall parts above the soldered bank
        cv.rect(x0, 3, 8, 4, (38, 40, 46)); cv.hline(x0, 3, 8, (82, 84, 92))
    for r in range(9):                                   # bank 3 soldered: U5-U8 ... U69-U72
        for c in range(4):
            chip(50 + c * 8, 8 + r * 3, True)
    cv.hline(60, 1, 14, SILK)                           # "ASSY. NO." silkscreen
    for x in range(61, 74, 3):
        cv.dot(x, 1, PCB_D)
    cv.hline(6, 34, 20, SILK)                           # "USE 1 MB STATIC COLUMN DRAM ONLY"
    for x in range(8, 25, 3):
        cv.dot(x, 34, PCB_D)
    cv.label("%d MB" % mb)
    guarded_save(cv.im, os.path.join(out, "bench", ident + ".png"), optimize=True)


# ===========================================================================
# Acorn A310: its own 1 MB (32 DIP DRAM chips) and the IFEL 4 MB board
# ===========================================================================
def draw_a310_1(out):
    W, H = 86, 30
    cv = Canvas(BENCH_BG, ox=21, oy=44, w=W, h=H)
    PCB, PCB_D, PCB_L = (50, 118, 66), (32, 84, 48), (96, 172, 108)
    CH, CH_L, CH_D = (52, 56, 62), (92, 96, 104), (28, 30, 34)
    PIN = (168, 186, 150)
    cv.rect(0, 0, W, H, PCB); cv.frame(0, 0, W, H, PCB_D)
    rnd = random.Random(310)
    for _ in range(40):
        x, y = rnd.randrange(2, W - 6), rnd.randrange(2, H - 2)
        cv.rect(x, y, rnd.randrange(3, 9), 1, PCB_L if rnd.random() < .6 else PCB_D)
    # two groups of 8 columns x 2 rows of 4464 DRAM (64K x 4), 32 chips in all
    for gx in (4, 50):
        for row_y in (3, 14):
            for i in range(8):
                x = gx + i * 4
                cv.vline(x - 1 if i == 0 else x - 1, row_y, 8, PIN) if False else None
                cv.rect(x, row_y, 3, 8, CH)
                cv.vline(x, row_y, 8, CH_L); cv.vline(x + 2, row_y, 8, CH_D)
                for y in range(row_y, row_y + 8, 2):
                    cv.dot(x - 1, y, PIN); cv.dot(x + 3, y + 1, PIN)
    for y0 in (4, 15):                                     # two small buffers between the groups
        cv.rect(40, y0, 3, 6, CH); cv.vline(40, y0, 6, CH_L)
    for x, y, c in ((8, 12, (210, 124, 40)), (24, 12, (70, 100, 190)), (14, 12, (210, 124, 40)), (60, 12, (210, 124, 40)),
                    (74, 12, (70, 100, 190)), (36, 2, (210, 124, 40)), (66, 2, (210, 124, 40)), (30, 12, (210, 124, 40))):
        cv.rect(x, y, 2, 1, c)
    for x in range(6, 80, 4):                              # resistor row along the bottom
        cv.rect(x, 25, 2, 1, (214, 200, 160)); cv.dot(x, 26, PCB_D)
    cv.hline(3, 27, 30, (230, 234, 226)); cv.hline(52, 27, 28, (230, 234, 226))   # silk
    cv.label("1 MB")
    guarded_save(cv.im, os.path.join(out, "bench", "m-a310-1.png"), optimize=True)


def draw_a310_4(out):
    """IFEL A310 4MB/2MB RAM board, top view: black board, olive-yellow traces, a row of tall DIP RAM chips."""
    W, H = 86, 19
    cv = Canvas(BENCH_BG, ox=21, oy=48, w=W, h=H)
    PCB, TR = (18, 20, 21), (176, 174, 78)
    CH, CH_L = (38, 40, 46), (92, 94, 104)
    LEG, SKT = (178, 178, 160), (150, 152, 146)
    cv.rect(0, 0, W, H, PCB)
    cv.frame(0, 0, W, H, (38, 40, 40))
    # traces run from the chip ends up and down to the top and bottom bands
    rnd = random.Random(1992)
    for x in range(8, 80, 3):
        y = rnd.choice((2, 3))
        cv.hline(x, y, rnd.randrange(3, 7), TR)
        cv.vline(x, y, 2, TR)
        y2 = rnd.choice((16, 17))
        cv.hline(x - 1, y2, rnd.randrange(3, 6), TR)
        cv.vline(x + 1, y2 - 2, 2, TR)
    # (x, top, height, kind) after the photo's IC1..IC15
    chips = [(5, 2, 12, 'sock'), (10, 3, 13, 'dip'), (15, 4, 10, 'dip'), (20, 4, 10, 'dip'), (27, 4, 10, 'dip'),
             (31, 4, 11, 'ring'), (37, 3, 12, 'dip'), (46, 3, 10, 'dip'), (51, 3, 10, 'dip'), (55, 4, 11, 'dip'),
             (59, 4, 11, 'dip'), (63, 4, 11, 'dip'), (68, 4, 11, 'dip'), (72, 3, 12, 'dip'), (78, 2, 11, 'sock')]
    for x, y, h, kind in chips:
        if kind == 'dip':
            cv.rect(x, y, 3, h, CH); cv.vline(x, y, h, CH_L)
            for yy in range(y, y + h, 2):
                cv.dot(x - 1, yy, LEG); cv.dot(x + 3, yy + 1, LEG)
        elif kind == 'sock':
            cv.rect(x, y, 4, h, (26, 28, 30)); cv.frame(x, y, 4, h, SKT)
        else:                                                   # IC6: a turned-pin socket with no chip in it
            cv.rect(x, y, 4, h, (26, 28, 30))
            for yy in range(y + 1, y + h, 2):
                cv.dot(x, yy, LEG); cv.dot(x + 3, yy, LEG)
    for x, y in ((11, 2), (18, 12), (25, 12), (33, 15), (48, 13), (58, 11), (62, 12), (67, 11), (73, 2), (82, 11)):
        cv.rect(x, y, 2, 2, (206, 118, 40))                     # orange disc capacitors
    cv.rect(1, 14, 5, 3, (50, 74, 160)); cv.dot(2, 15, (130, 160, 230))        # blue electrolytics
    cv.rect(79, 14, 6, 3, (50, 74, 160)); cv.dot(80, 15, (130, 160, 230))
    cv.rect(42, 13, 3, 4, (12, 12, 14)); cv.dot(42, 13, (90, 90, 96)); cv.dot(44, 13, (90, 90, 96))   # the 2-pin header
    cv.dot(42, 17, (180, 172, 60)); cv.dot(44, 17, (210, 210, 120)); cv.dot(43, 18, (180, 172, 60))   # and its two wires
    for y in range(3, H - 2, 2):                                               # via columns along both short ends
        cv.dot(2, y, (214, 184, 92)); cv.dot(W - 3, y, (214, 184, 92))
    cv.label("4 MB")
    guarded_save(cv.im, os.path.join(out, "bench", "m-a310-4.png"), optimize=True)


# ===========================================================================
# Amiga 1200: Chip RAM (4 x HM514260AJ8) and the DKB 1202 trapdoor card
# ===========================================================================
def draw_a1200_chip(out):
    W, H = 80, 46
    cv = Canvas(BENCH_BG, ox=24, oy=40, w=W, h=H)
    PCB, PCB_D, PCB_L = (26, 88, 54), (16, 60, 36), (52, 136, 84)
    CH, CH_L, CH_D = (54, 50, 48), (86, 82, 78), (30, 28, 28)
    LEAD, SILK = (184, 180, 168), (150, 170, 156)
    rnd = random.Random(1200)
    cv.rect(0, 0, W, H, PCB); cv.frame(0, 0, W, H, PCB_D)
    for _ in range(46):
        x, y = rnd.randrange(2, W - 3), rnd.randrange(2, H - 3)
        if rnd.random() < .5:
            cv.hline(x, y, rnd.randrange(3, 10), PCB_L)
        else:
            cv.vline(x, y, rnd.randrange(3, 8), PCB_L)
    for _ in range(18):                                      # gold vias
        cv.dot(rnd.randrange(3, W - 3), rnd.randrange(3, H - 3), (190, 168, 80))
    for i in range(4):                                       # four SOJ-40 chips, 26 x 10 mm each
        x = 5 + i * 18
        cv.frame(x - 2, 3, 18, 40, SILK)                      # footprint outline in the silkscreen
        cv.rect(x, 5, 14, 36, CH)
        cv.vline(x, 5, 36, CH_L); cv.vline(x + 13, 5, 36, CH_D); cv.hline(x, 40, 14, CH_D)
        for y in range(6, 40, 2):                             # 20 J-leads down each long side
            cv.dot(x - 1, y, LEAD); cv.dot(x + 14, y, LEAD)
        cv.vline(x + 4, 9, 14, (118, 114, 108))               # print: part number runs along the body
        cv.vline(x + 6, 9, 20, (100, 96, 92))
        cv.vline(x + 9, 9, 10, (118, 114, 108))
        cv.dot(x + 2, 7, (150, 146, 140))                     # pin 1 dot
    cv.label("2 MB")
    guarded_save(cv.im, os.path.join(out, "bench", "m-a1200-chip.png"), optimize=True)


def draw_dkb(out, ident, mb):
    W, H = 86, 56
    cv = Canvas(BENCH_BG, ox=21, oy=31, w=W, h=H)
    PCB, TR, SIL = (12, 14, 18), (74, 84, 34), (206, 210, 202)
    GOLD = (216, 180, 74)
    rnd = random.Random(1202)
    # L-shaped card: the top right corner is cut away, plus a round notch at the lower right
    for y in range(H):
        for x in range(W):
            if x >= 32 and y < 14:
                continue
            if (x - 85.5) ** 2 + (y - 42.5) ** 2 < 5.6 ** 2:
                continue
            cv.dot(x, y, PCB)
    for _ in range(70):                                      # olive traces in the lower left and under the chips
        x, y = rnd.randrange(8, 70), rnd.randrange(31, 54)
        cv.hline(x, y, rnd.randrange(3, 9), TR) if rnd.random() < .5 else cv.vline(x, y, rnd.randrange(3, 7), TR)
    for y in range(3, 54, 2):                                # trapdoor connector pads down the left edge
        cv.dot(1, y, GOLD); cv.dot(3, y, GOLD)
    cv.vline(5, 2, 52, (30, 34, 28))
    # PLCC socket for the 68882 (empty: four rings in the cavity)
    cv.rect(8, 0, 18, 16, (74, 56, 46)); cv.frame(8, 0, 18, 16, (108, 84, 66))
    cv.rect(11, 3, 12, 10, (16, 14, 14))
    for x, y in ((13, 5), (19, 5), (13, 9), (19, 9)):
        cv.rect(x, y, 2, 2, (88, 70, 58))
    cv.rect(28, 3, 2, 4, (214, 140, 44)); cv.rect(28, 9, 2, 4, (214, 140, 44))      # orange caps beside it
    cv.rect(10, 17, 5, 9, (22, 24, 28)); cv.frame(10, 17, 5, 9, (150, 154, 150))    # 14-pin DIP socket under it
    for y in range(18, 25, 2):
        cv.dot(11, y, (190, 190, 180)); cv.dot(13, y, (190, 190, 180))
    cv.rect(8, 28, 3, 3, (36, 38, 40))                                              # round capacitor
    # the two low SIMM sockets, one ivory and one black, both lying along the long edge
    cv.rect(24, 15, 62, 7, (222, 214, 192)); cv.hline(24, 15, 62, (244, 240, 226)); cv.hline(24, 21, 62, (150, 142, 124))
    cv.hline(27, 18, 56, (170, 162, 144))
    cv.rect(24, 14, 3, 9, (232, 226, 206)); cv.rect(83, 14, 3, 9, (232, 226, 206))   # retention clips
    cv.rect(25, 24, 60, 7, (40, 40, 46))
    for x in range(27, 83, 2):
        cv.dot(x, 28, (96, 98, 106))
    cv.hline(25, 24, 60, (58, 58, 66)); cv.rect(84, 24, 2, 7, (30, 30, 34))
    # SIMM modules, lying flat in the sockets (not in the photo: the sockets there are empty; INFERRED)
    if mb >= 4:
        for (y0, on) in ((15, True), (24, mb >= 8)):
            if not on:
                continue
            cv.rect(28, y0, 54, 7, (44, 118, 72)); cv.hline(28, y0, 54, (88, 168, 112)); cv.hline(28, y0 + 6, 54, (24, 80, 50))
            for x0 in (31, 45, 59, 71):
                cv.rect(x0, y0 + 1, 9 if x0 in (31, 45) else 8, 5, (26, 26, 30)); cv.hline(x0, y0 + 1, 8, (74, 74, 84))
    # gate array in the middle: black PLCC with a pale ceramic centre
    cv.rect(41, 32, 13, 13, (28, 28, 32))
    for x in range(42, 53, 2):
        cv.dot(x, 31, GOLD); cv.dot(x, 45, GOLD)
    for y in range(33, 44, 2):
        cv.dot(40, y, GOLD); cv.dot(54, y, GOLD)
    cv.rect(44, 35, 7, 7, (190, 190, 198)); cv.frame(44, 35, 7, 7, (120, 120, 130))
    cv.rect(55, 34, 8, 5, (110, 70, 40))                                           # resistor network
    for x in range(56, 62, 2):
        cv.dot(x, 33, (200, 190, 150)); cv.dot(x, 39, (200, 190, 150))
    # battery and the memory-jumper table
    for j in range(-6, 7):
        for i in range(-6, 7):
            d = i * i + j * j
            if d <= 40:
                cv.dot(76 + i, 38 + j, (112, 116, 124) if d <= 30 else (60, 62, 68))
    cv.rect(75, 34, 5, 2, (200, 202, 208)); cv.rect(79, 33, 4, 2, (200, 202, 208))
    cv.rect(69, 44, 13, 10, (204, 204, 208)); cv.frame(69, 44, 13, 10, (110, 110, 118))
    for x in (73, 77):
        cv.vline(x, 44, 10, (150, 150, 156))
    for y in (47, 50):
        cv.hline(69, y, 13, (150, 150, 156))
    # four DIP chips low on the left, the long one under the gate array
    for x in (13, 20, 27, 34):
        cv.rect(x, 40, 4, 12, (40, 42, 48)); cv.vline(x, 40, 12, (86, 88, 98))
        for y in range(40, 52, 2):
            cv.dot(x - 1, y, (170, 170, 150)); cv.dot(x + 4, y, (170, 170, 150))
    cv.rect(49, 47, 14, 4, (36, 38, 44)); cv.hline(49, 47, 14, (82, 84, 94))
    cv.rect(17, 53, 2, 2, (214, 140, 44)); cv.rect(40, 51, 2, 2, (214, 140, 44))
    # silkscreen: the card's model number, then a few lines of small print (the maker's name is left off)
    cv.text35(20, 30, "1202", SIL)
    for y, w in ((36, 26), (38, 20), (40, 12)):
        cv.hline(22, y, w, (118, 122, 116))
    cv.label("%d MB" % mb)
    guarded_save(cv.im, os.path.join(out, "bench", ident + ".png"), optimize=True)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "public/icons"
    for sub in ("bench", "parts"):
        os.makedirs(os.path.join(out, sub), exist_ok=True)
    draw_cdu(out)
    for ident, mb, big in (("m-cpq1", 1, False), ("m-cpq2", 2, False), ("m-cpq4", 4, True), ("m-cpq8", 8, True)):
        draw_compaq(out, ident, mb, big)
    draw_a310_1(out)
    draw_a310_4(out)
    draw_a1200_chip(out)
    draw_dkb(out, "m-a1200-fast4", 4)
    draw_dkb(out, "m-a1200-fast8", 8)
    print("wrote icons to", out)


if __name__ == "__main__":
    main()
