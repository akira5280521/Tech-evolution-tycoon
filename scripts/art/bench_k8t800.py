#!/usr/bin/env python3
"""Hand-drawn 128x128 icon for the Viable Chips K8T800 board (Dec 4, 2026).

The old icon was a 16x16 placeholder. This draws the board flat and straight
on, rear ports on the left like the other PC board icons, after a photo of a
real Socket 754 K8T800 board (ASUS K8V-X, The Retro Web, used only as a
reference; no pixels are copied and the photo is not in the repo):
gold-orange PCB, black Socket 754 retention frame with the CPU, a blue
northbridge heatsink, three DDR slots (one blue, two black) with white tabs,
a blue and a black IDE header and the white 20-pin power plug on the right
edge, a brown AGP slot over five white PCI slots, a black southbridge, the
coin battery, the BIOS chips and the front-panel headers along the bottom,
and the silkscreen name printed between the last two PCI slots.
No Retro Diffusion. Run from the repo root: python3 scripts/art/bench_k8t800.py
"""
import random
from PIL import Image
from v5_lock import guarded_save  # b-k8t800 is a locked v5 icon

BG = (13, 14, 32)
OUT = "public/icons/bench/b-k8t800.png"
W, H = 86, 108                       # the board
OX, OY = 21, 10                      # where it sits in the 128 icon

PCB, PCB_D, PCB_L, PCB_E = (200, 142, 52), (158, 104, 38), (230, 178, 86), (98, 62, 24)
BLACK, DARK, GREY, SILVER = (24, 22, 26), (52, 50, 58), (126, 124, 130), (196, 194, 198)
WHITE, IVORY = (238, 236, 230), (226, 208, 168)
BLUE, BLUE_D, BLUE_L = (36, 108, 176), (22, 66, 128), (112, 184, 238)
COPPER, COPPER_D = (196, 104, 46), (112, 62, 30)

im = Image.new("RGB", (128, 128), BG)
px = im.load()


def dot(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        px[OX + x, OY + y] = c


def rect(x, y, w, h, c):
    for j in range(y, y + h):
        for i in range(x, x + w):
            dot(i, j, c)


def ring(x, y, outer, inner):
    """A round part about 5x5: outer colour with an inner top."""
    rect(x + 1, y, 3, 5, outer)
    rect(x, y + 1, 5, 3, outer)
    rect(x + 1, y + 1, 3, 3, inner)


# --- the board and its traces --------------------------------------------
rect(0, 0, W, H, PCB)
rect(0, 0, W, 1, PCB_E); rect(0, H - 1, W, 1, PCB_E)
rect(0, 0, 1, H, PCB_E); rect(W - 1, 0, 1, H, PCB_E)
rnd = random.Random(8003)
for _ in range(60):
    x, y = rnd.randrange(3, W - 8), rnd.randrange(3, H - 3)
    n = rnd.randrange(5, 17)
    c = rnd.choice((PCB_D, PCB_D, PCB_L))
    if rnd.random() < .5:
        rect(x, y, n, 1, c)
    else:
        rect(x, y, 1, n, c)
for _ in range(150):                 # tiny parts and vias
    dot(rnd.randrange(3, W - 3), rnd.randrange(3, H - 3), rnd.choice((PCB_D, BLACK, PCB_L, DARK)))

# --- rear ports on the left edge ------------------------------------------
rect(0, 11, 7, 15, (216, 62, 150)); rect(0, 11, 1, 15, (150, 30, 96)); rect(5, 13, 1, 11, (250, 220, 236))
rect(0, 28, 5, 6, (42, 170, 160)); rect(0, 29, 2, 4, (20, 90, 90))
rect(0, 35, 9, 8, SILVER); rect(1, 37, 6, 4, DARK); rect(2, 38, 4, 1, (230, 190, 70))
rect(0, 44, 9, 4, SILVER); rect(0, 49, 9, 4, SILVER)
for y in (44, 49):
    rect(1, y + 1, 6, 2, DARK)
for k, c in enumerate(((70, 196, 90), (60, 112, 224), (222, 104, 172))):
    rect(0, 55 + k * 4, 4, 3, c); dot(1, 56 + k * 4, BLACK)

# --- power and CPU --------------------------------------------------------
rect(16, 1, 5, 5, IVORY); rect(17, 2, 1, 1, DARK); rect(19, 2, 1, 1, DARK); rect(17, 4, 1, 1, DARK); rect(19, 4, 1, 1, DARK)
for cy in (13, 23, 31):               # copper coils
    ring(19, cy, COPPER, COPPER_D)
    dot(21, cy + 2, (60, 32, 16))
for cx, cy in ((13, 9), (23, 8), (14, 20), (13, 29), (17, 38), (24, 40)):   # electrolytics
    ring(cx, cy, DARK, SILVER)
rect(26, 7, 28, 33, BLACK)            # Socket 754 retention frame
rect(26, 7, 2, 2, GREY); rect(52, 7, 2, 2, GREY); rect(26, 38, 2, 2, GREY); rect(52, 38, 2, 2, GREY)
rect(29, 14, 21, 21, (214, 196, 160))                 # ZIF socket
rect(30, 15, 19, 19, (170, 150, 118))
rect(31, 16, 17, 17, SILVER)                          # the processor
rect(31, 16, 17, 1, (240, 238, 240)); rect(31, 16, 1, 17, (240, 238, 240))
rect(31, 32, 17, 1, GREY); rect(47, 16, 1, 17, GREY)
rect(33, 18, 13, 13, (168, 168, 164))
rect(34, 19, 11, 11, (150, 156, 150))
rect(35, 22, 9, 1, (96, 98, 96)); rect(35, 24, 7, 1, (96, 98, 96)); rect(35, 26, 9, 1, (96, 98, 96)); rect(35, 28, 5, 1, (96, 98, 96))
rect(31, 16, 2, 2, (232, 190, 60))                    # pin-1 marker

# --- northbridge heatsink -------------------------------------------------
rect(26, 43, 16, 14, BLUE_D)
for fx in range(27, 41, 2):
    rect(fx, 44, 1, 12, BLUE_L); rect(fx + 1, 44, 1, 12, BLUE)
rect(31, 47, 5, 7, (170, 214, 240)); rect(32, 48, 3, 5, SILVER)   # unbranded badge
dot(42, 46, BLUE_D)

# --- memory ---------------------------------------------------------------
rect(58, 2, 3, 52, BLUE); rect(58, 2, 1, 52, BLUE_L)           # blue slot
rect(62, 2, 4, 52, BLACK); rect(66, 2, 1, 52, DARK); rect(67, 2, 4, 52, BLACK)
for sx in (59, 63, 68):
    rect(sx, 27, 2, 1, GREY)
for sx, sw in ((58, 3), (62, 4), (67, 4)):
    rect(sx, 53, sw, 3, WHITE); rect(sx, 53, sw, 1, SILVER)
    rect(sx, 1, sw, 1, SILVER)

# --- right edge headers ---------------------------------------------------
rect(80, 12, 6, 22, (28, 108, 190))                  # blue IDE
rect(80, 12, 1, 22, (110, 170, 230))
for y in range(14, 33, 2):
    rect(82, y, 1, 1, (8, 40, 80)); rect(84, y, 1, 1, (8, 40, 80))
rect(80, 36, 6, 18, (26, 28, 48))                    # black IDE
for y in range(38, 53, 2):
    rect(82, y, 1, 1, GREY); rect(84, y, 1, 1, GREY)
rect(73, 37, 5, 16, IVORY); rect(73, 37, 1, 16, WHITE)   # 20-pin ATX power
for y in range(39, 52, 2):
    rect(75, y, 1, 1, (120, 92, 60)); rect(77, y, 1, 1, (120, 92, 60))
rect(82, 63, 4, 17, (30, 30, 36))                    # floppy header
for y in range(65, 79, 2):
    rect(84, y, 1, 1, GREY)

# --- slots ----------------------------------------------------------------
rect(22, 62, 33, 4, (66, 44, 36)); rect(23, 63, 30, 1, (150, 106, 76)); rect(23, 65, 30, 1, (38, 24, 20))
rect(54, 61, 3, 6, WHITE)                            # AGP retention tab
for y in (70, 76, 82, 88, 99):                       # five PCI slots
    rect(13, y, 33, 3, (222, 214, 205)); rect(13, y + 1, 33, 1, (160, 142, 126)); rect(13, y, 33, 1, WHITE)

# --- southbridge, battery, chips -------------------------------------------
rect(60, 67, 11, 11, (44, 44, 50)); rect(61, 68, 9, 9, BLACK)
rect(63, 70, 5, 5, GREY); rect(64, 71, 3, 3, (88, 88, 94)); rect(65, 72, 1, 1, SILVER)   # unbranded round logo
rect(46, 77, 9, 9, (54, 42, 42)); rect(47, 78, 7, 7, SILVER); rect(48, 79, 5, 5, (150, 148, 154)); rect(49, 80, 2, 2, WHITE)
rect(4, 75, 8, 6, BLACK)                             # LAN chip
for x in range(5, 11, 2):
    dot(x, 74, (230, 190, 70)); dot(x, 81, (230, 190, 70))
rect(49, 89, 5, 5, BLACK); rect(50, 90, 3, 3, DARK)   # Super I/O
rect(66, 93, 9, 6, BLACK); rect(67, 94, 7, 4, (160, 160, 168)); rect(68, 95, 5, 1, DARK)   # BIOS
rect(77, 93, 6, 6, (52, 52, 58)); rect(78, 94, 4, 4, BLACK)

# --- bottom headers --------------------------------------------------------
rect(14, 103, 18, 3, DARK)
for x in range(15, 31, 2):
    dot(x, 104, (230, 190, 70))
rect(38, 103, 11, 3, (40, 66, 190))
rect(66, 103, 9, 3, (232, 112, 30))
for x, c in ((78, (70, 200, 70)), (80, (222, 54, 54)), (82, (232, 212, 60)), (84, (70, 200, 70))):
    rect(x, 104, 1, 2, c)

# --- silkscreen name between the last two PCI slots -------------------------
FONT = {
    "K": ["101", "101", "110", "101", "101"],
    "8": ["111", "101", "111", "101", "111"],
    "T": ["111", "010", "010", "010", "010"],
    "0": ["111", "101", "101", "101", "111"],
}
x = 20
for ch in "K8T800":
    for j, row in enumerate(FONT[ch]):
        for i, bit in enumerate(row):
            if bit == "1":
                dot(x + i, 93 + j, (246, 242, 232))
    x += 4

# --- mounting holes --------------------------------------------------------
for hx, hy in ((3, 3), (82, 3), (3, 99), (82, 98), (56, 86)):
    rect(hx, hy, 3, 3, (206, 206, 200)); dot(hx + 1, hy + 1, (60, 42, 24))

guarded_save(im, OUT, optimize=True)
print("wrote", OUT, im.size)
