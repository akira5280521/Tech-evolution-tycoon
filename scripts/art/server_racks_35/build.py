"""Draw the 35 v5 SotN room sprites for the back-row stand-in slots (approved by
Andrew, Dec 23, 2026, Draft PR #298). Writes <id>.png into <outdir>; with no
argument it writes public/rooms/servers/sprites/<id>.png.
Usage: python3 build.py [<outdir>]
Reference: approved v5 SotN part icons public/icons/parts/<id>.png (Batches 11A-11C)
plus the reference photos in /workspace/ref-photos/photos."""
import sys, os
from rackkit import *

# ---------- shared ramps ----------
STEEL = ramp(["#A9AFBF", "#7C8294", "#565B6C", "#383C4C", "#232636"])
GUN = ramp(["#6E7486", "#515666", "#3A3E4C", "#282B38", "#1A1C28"])
DARK = ramp(["#3A3E4E", "#2B2E3B", "#20222D", "#171923", "#10121A"])
BLACK = ramp(["#4A4F64", "#383C4E", "#2A2D3C", "#1F212D", "#161822"])
SILVER = ramp(["#D6D9E0", "#B4B8C4", "#8E93A2", "#6A6F7E", "#4A4E5C"])
BEIGE = ramp(["#E2D6B4", "#C9BB98", "#A89A78", "#82765A", "#5C5340"])
CREAM = ramp(["#ECE2C6", "#D4C8A6", "#B2A684", "#8A8064", "#625A46"])
TAN = ramp(["#D2B67E", "#B5975F", "#927646", "#6E5832", "#4C3C22"])
IBMBLUE = ramp(["#5C8AD0", "#3E68AE", "#2C4E8A", "#1F3966", "#152847"])
DECBLUE = ramp(["#4E86C8", "#3568A8", "#264E84", "#1B3A62", "#122844"])
NAVY = ramp(["#34406A", "#28325A", "#1E2648", "#161C38", "#10142A"])
PURPLE = ramp(["#8A6CB0", "#6C5092", "#523C74", "#3C2C58", "#2A1E3E"])
RED = ramp(["#D8544A", "#B43A34", "#8E2A28", "#6A1E1E", "#481416"])
GREEN = ramp(["#6CB86A", "#4A944E", "#34743A", "#24562A", "#183C1E"])
WOOD = ramp(["#B07A48", "#8E5E34", "#704826", "#54361C", "#3A2414"])
TEAL = ramp(["#5AA6A0", "#3E8480", "#2C6462", "#1E4848", "#143232"])
GOLD = ramp(["#E0B85A", "#C09640", "#9A762E", "#745620", "#503A16"])
SLATE = ramp(["#8E98AC", "#6E788C", "#525A6C", "#3A4050", "#282C3A"])

LEDG = C("#5CCB6A"); LEDGD = C("#2E7A3C")
LEDA = C("#F0B040"); LEDAD = C("#9A6A20")
LEDR = C("#E0483C"); LEDRD = C("#8A2620")
LEDB = C("#5AA0F0")
GLASS = C("#1A2236"); GLASSH = C("#34405E")

def cab(s, x0, y0, x1, y1, rp, frame=None, hi=None, lo=None):
    """Cabinet body with bevel."""
    s.fill(x0, y0, x1, y1, rp)
    s.bevel(x0, y0, x1, y1, hi or rp[0], lo or rp[-1])

def plinth(s, x0, x1, rp, y0=88):
    s.fill(x0, y0, x1, BODY_BOTTOM, [rp[-2], rp[-1], rp[-1]])
    s.hline(x0, x1, y0, rp[-3] if len(rp) > 3 else rp[-2])

def feet(s, xs, rp, y0=89):
    for x in xs:
        s.rect(x, y0, x + 1, BODY_BOTTOM, rp[-1])

def lamps(s, x0, y0, cols, rows, px, py, on, off, seedname, density=0.5):
    h = seed(seedname)
    for r in range(rows):
        for c in range(cols):
            k = (h >> ((r * cols + c) % 29)) & 3
            s.put(x0 + c * px, y0 + r * py, on if k < density * 4 else off)

def perf(s, x0, y0, x1, y1, hole, step=2):
    for y in range(y0, y1 + 1, step):
        for x in range(x0 + ((y // step) % 2), x1 + 1, step):
            s.put(x, y, hole)

def rack_frame(s, rp=GUN, x0=4, x1=43, top=2, rails=SILVER):
    """19-inch rack: side posts with EIA rails, top cap, bottom plinth."""
    cab(s, x0, top, x1, BODY_BOTTOM, rp)
    s.hline(x0, x1, top, rp[0])
    # rails
    for rx in (x0 + 2, x1 - 3):
        s.rect(rx, top + 3, rx + 1, 87, rails[3])
        s.vline(rx, top + 3, 87, rails[2])
        for y in range(top + 4, 87, 3):
            s.put(rx + 1, y, rails[4])
    return x0 + 4, x1 - 4

def unit_1u(s, x0, x1, y, h, rp, style="drives", led=LEDG, seedname="u"):
    """One rack unit face of height h (rows y..y+h-1)."""
    s.fill(x0, y, x1, y + h - 1, rp)
    s.hline(x0, x1, y, rp[0])
    s.hline(x0, x1, y + h - 1, rp[-1])
    mid = y + h // 2
    if style == "drives":
        n = 6; bw = (x1 - x0 - 8) // n
        for i in range(n):
            bx = x0 + 2 + i * bw
            s.rect(bx, y + 1, bx + bw - 2, y + h - 2, rp[3])
            s.hline(bx, bx + bw - 2, y + 1, rp[1])
            s.put(bx + bw - 2, mid, led if (seed(seedname + str(i)) % 3) else LEDA)
        s.rect(x1 - 4, y + 1, x1 - 2, y + h - 2, rp[2])
        s.put(x1 - 3, mid, LEDB)
    elif style == "mesh":
        perf(s, x0 + 2, y + 1, x1 - 6, y + h - 2, rp[-1], 2)
        s.rect(x1 - 4, y + 1, x1 - 2, y + h - 2, rp[2])
        s.put(x1 - 3, mid, led)
    elif style == "blade":
        n = 8; bw = max(2, (x1 - x0 - 3) // n)
        for i in range(n):
            bx = x0 + 1 + i * bw
            s.rect(bx, y + 1, bx + bw - 2, y + h - 2, rp[2])
            s.vline(bx, y + 1, y + h - 2, rp[0])
            s.put(bx + bw - 2, y + 1, led if i % 3 else LEDA)

def blank(s, x0, x1, y, h, rp):
    s.fill(x0, y, x1, y + h - 1, [rp[2], rp[3], rp[3]])
    s.hline(x0, x1, y, rp[1])
    s.hline(x0, x1, y + h - 1, rp[-1])

# =====================================================================
# Batch 1: 1952-1969 mainframes and minis
# =====================================================================
def ibm701(s):
    # 701 electronic analytical control unit: tall grey cabinet, two big lamp fields
    cab(s, 6, 2, 41, 87, STEEL)
    s.rect(6, 2, 41, 4, STEEL[1]); s.hline(6, 41, 2, STEEL[0])
    for (y0, y1) in ((7, 40), (44, 76)):
        s.rect(9, y0, 38, y1, DARK[2])
        s.frame(9, y0, 38, y1, STEEL[3])
        lamps(s, 11, y0 + 2, 14, (y1 - y0 - 2) // 2, 2, 2, C("#C9CEDA"), C("#4A5062"), "701" + str(y0), 0.45)
    s.hline(9, 38, 42, STEEL[0])
    # lower switch strip
    s.rect(9, 79, 38, 84, STEEL[3]); s.hline(9, 38, 79, STEEL[1])
    for x in range(11, 38, 3):
        s.put(x, 81, C("#D8C27A")); s.put(x, 82, STEEL[4])
    plinth(s, 6, 41, STEEL)

def ibm650(s):
    # 650 magnetic drum console: grey cabinet, amber lamp panel on top, console shelf
    cab(s, 7, 8, 40, 87, SLATE)
    s.rect(9, 11, 38, 34, DARK[1]); s.frame(9, 11, 38, 34, SLATE[3])
    lamps(s, 11, 13, 14, 5, 2, 4, LEDA, C("#5A4220"), "650", 0.55)
    # console desk band
    s.rect(7, 38, 40, 43, SLATE[0]); s.hline(7, 40, 43, SLATE[3])
    s.rect(10, 39, 37, 41, SLATE[2])
    for x in range(11, 37, 2):
        s.put(x, 40, C("#D8C27A") if x % 4 else LEDR)
    # lower doors
    for (x0, x1) in ((9, 23), (25, 38)):
        s.fill(x0, 47, x1, 84, [SLATE[2], SLATE[3], SLATE[3], SLATE[4]])
        s.bevel(x0, 47, x1, 84, SLATE[1], SLATE[4])
    s.rect(21, 62, 22, 66, SILVER[1]); s.rect(25, 62, 26, 66, SILVER[2])
    plinth(s, 7, 40, SLATE)

def ibm704(s):
    # 704: light grey cabinet, big indicator panel, two lower doors
    cab(s, 5, 3, 42, 87, SILVER)
    s.rect(8, 6, 39, 48, STEEL[3]); s.frame(8, 6, 39, 48, SILVER[3])
    lamps(s, 10, 8, 15, 10, 2, 4, C("#D2D6E0"), C("#555B6C"), "704", 0.5)
    s.hline(8, 39, 51, SILVER[0])
    for x in range(10, 39, 2):
        s.put(x, 53, LEDR if x % 6 else C("#E8E0C0"))
    for (x0, x1) in ((8, 23), (25, 39)):
        s.fill(x0, 57, x1, 84, [SILVER[2], SILVER[3], SILVER[3], SILVER[4]])
        s.bevel(x0, 57, x1, 84, SILVER[1], SILVER[4])
    plinth(s, 5, 42, SILVER)

def ibm1401(s):
    # 1401 processing unit: charcoal body, blue left stripe, lamp panel top
    cab(s, 6, 3, 41, 87, DARK)
    s.rect(6, 3, 10, 87, IBMBLUE[2]); s.vline(6, 3, 87, IBMBLUE[0]); s.vline(10, 3, 87, IBMBLUE[3])
    s.rect(13, 6, 38, 26, STEEL[2]); s.frame(13, 6, 38, 26, DARK[0])
    lamps(s, 15, 8, 12, 4, 2, 4, C("#D6DAE4"), C("#6A7080"), "1401", 0.5)
    s.rect(13, 30, 38, 60, DARK[1]); s.frame(13, 30, 38, 60, DARK[3])
    for y in range(33, 58, 4):
        s.hline(15, 36, y, DARK[3])
    s.rect(22, 66, 23, 72, SILVER[1]); s.rect(27, 66, 28, 72, SILVER[2])
    plinth(s, 6, 41, DARK)

def pdp1(s):
    # PDP-1: wide console cabinet, dark panel with rows of switches/lamps
    cab(s, 4, 14, 43, 87, GUN)
    s.rect(6, 16, 41, 58, DARK[2]); s.frame(6, 16, 41, 58, GUN[0])
    # indicator rows
    for r, y in enumerate((19, 24, 29, 34)):
        for x in range(9, 40, 2):
            s.put(x, y, C("#D8DCE6") if (x + r) % 4 else LEDR)
            s.put(x, y + 1, DARK[3])
    # toggle switches
    for y in (41, 47, 53):
        s.hline(8, 39, y + 2, DARK[4])
        for x in range(9, 39, 3):
            s.put(x, y, SILVER[1]); s.put(x, y + 1, SILVER[3])
    # lower cabinet doors
    for (x0, x1) in ((6, 23), (24, 41)):
        s.fill(x0, 62, x1, 84, [GUN[2], GUN[3], GUN[3], GUN[4]])
        s.bevel(x0, 62, x1, 84, GUN[1], GUN[4])
    plinth(s, 4, 43, GUN)

def cdc6600(s):
    # CDC 6600 operator console: cream desk with two round CRT screens
    # desk top
    s.fill(4, 40, 43, 45, CREAM)
    s.hline(4, 43, 40, CREAM[0]); s.hline(4, 43, 45, CREAM[4])
    # console hood with screens
    cab(s, 7, 16, 40, 39, CREAM)
    s.rect(7, 16, 40, 18, CREAM[1])
    for cx in (16, 31):
        for y in range(21, 36):
            for x in range(cx - 7, cx + 8):
                d = (x - cx) ** 2 + (y - 28) ** 2
                if d <= 52:
                    s.put(x, y, C("#1E3A2A") if d < 40 else CREAM[4])
        s.put(cx - 3, 25, C("#6CCB7A")); s.hline(cx - 2, cx + 3, 29, C("#3E8A4C")); s.hline(cx - 4, cx + 1, 31, C("#3E8A4C"))
    # keyboard shelf
    s.rect(10, 46, 37, 49, DARK[2])
    for x in range(11, 37, 2):
        s.put(x, 47, CREAM[2])
    # legs
    for x in (6, 40):
        s.rect(x, 46, x + 1, BODY_BOTTOM, STEEL[3]); s.vline(x, 46, BODY_BOTTOM, STEEL[1])
    # modesty panel
    s.fill(9, 52, 38, 70, DECBLUE)
    s.bevel(9, 52, 38, 70, DECBLUE[0], DECBLUE[4])

def pdp8(s):
    # PDP-8: tall narrow cabinet, wood-grain top doors, teal lower doors, small panel
    x0, x1 = 12, 35
    cab(s, x0, 3, x1, 87, STEEL)
    s.rect(x0 + 2, 5, x1 - 2, 34, WOOD[2])
    for y in range(7, 34, 4):
        s.hline(x0 + 3, x1 - 3, y, WOOD[3])
    s.vline(23, 5, 34, WOOD[4]); s.vline(24, 5, 34, WOOD[1])
    s.frame(x0 + 2, 5, x1 - 2, 34, STEEL[3])
    # switch panel
    s.rect(x0 + 2, 37, x1 - 2, 48, DARK[1]); s.frame(x0 + 2, 37, x1 - 2, 48, STEEL[4])
    lamps(s, x0 + 4, 39, 8, 2, 2, 3, LEDR, LEDRD, "pdp8", 0.5)
    for x in range(x0 + 4, x1 - 2, 3):
        s.put(x, 45, SILVER[1]); s.put(x, 46, SILVER[3])
    # lower doors
    s.rect(x0 + 2, 51, x1 - 2, 84, TEAL[2]); s.vline(23, 51, 84, TEAL[4]); s.vline(24, 51, 84, TEAL[1])
    s.bevel(x0 + 2, 51, x1 - 2, 84, TEAL[0], TEAL[4])
    plinth(s, x0, x1, STEEL)

def pdp10(s):
    # KA10: blue side cabinet + dark tape/console cabinet with three round tape reels
    cab(s, 4, 6, 15, 87, DECBLUE)
    s.vline(4, 6, 87, DECBLUE[0])
    cab(s, 16, 6, 43, 87, GUN)
    s.rect(18, 8, 41, 12, DARK[1])
    for x in range(19, 41, 2):
        s.put(x, 10, LEDA if x % 4 else LEDR)
    for cx in (22, 30, 38):
        for y in range(15, 28):
            for x in range(cx - 4, cx + 5):
                d = (x - cx) ** 2 + (y - 21) ** 2
                if d <= 18:
                    s.put(x, y, SILVER[1] if d > 11 else SILVER[3])
        s.put(cx, 21, DARK[0]); s.put(cx - 2, 20, DARK[2]); s.put(cx + 2, 22, DARK[2])
    # switch rows
    s.rect(18, 30, 41, 40, DARK[2])
    for y in (32, 36):
        for x in range(19, 41, 2):
            s.put(x, y, C("#D8DCE6") if x % 4 else LEDR)
    # lower louver door
    s.rect(18, 44, 41, 84, GUN[3])
    for y in range(46, 83, 3):
        s.hline(19, 40, y, GUN[1]); s.hline(19, 40, y + 1, GUN[4])
    plinth(s, 4, 43, GUN)

def cdc7600(s):
    # CDC 7600: row of blue-grey cabinets with cream tops and a brown bench
    cab(s, 4, 8, 43, 87, SLATE)
    s.rect(4, 8, 43, 13, CREAM[1]); s.hline(4, 43, 8, CREAM[0]); s.hline(4, 43, 13, CREAM[3])
    for i, x0 in enumerate((6, 15, 24, 33)):
        x1 = x0 + 8
        s.fill(x0, 16, x1, 70, [SLATE[1], SLATE[2], SLATE[2], SLATE[3]])
        s.bevel(x0, 16, x1, 70, SLATE[0], SLATE[4])
        s.rect(x0 + 3, 22, x0 + 5, 24, SILVER[2] if i % 2 else DARK[1])
    s.rect(6, 73, 41, 80, WOOD[2]); s.hline(6, 41, 73, WOOD[0]); s.hline(6, 41, 80, WOOD[4])
    plinth(s, 4, 43, SLATE)

# =====================================================================
# Batch 2: 1976-1989
# =====================================================================
def tandem(s):
    # Tandem NonStop: two tan cabinets with dark header strips
    for (x0, x1) in ((5, 23), (25, 43)):
        cab(s, x0, 5, x1, 87, TAN)
        s.rect(x0 + 2, 8, x1 - 2, 12, NAVY[2]); s.hline(x0 + 2, x1 - 2, 8, NAVY[0])
        s.vline(x0 + 2, 16, 84, TAN[0]); s.vline(x1 - 2, 16, 84, TAN[3])
        s.rect(x1 - 5, 40, x1 - 4, 44, DARK[1])
        plinth(s, x0, x1, TAN)

def ibm3081(s):
    # 3081 processor: chamfered silver frame around a gold panel
    x0, y0, x1, y1 = 6, 10, 41, 87
    cab(s, x0, y0, x1, y1, SILVER)
    for i in range(4):
        for k in range(4 - i):
            for (cx, cy, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
                if k < 3 - i:
                    s.put(cx + sx * k, cy + sy * i, (0, 0, 0), 0)
    s.rect(x0 + 4, y0 + 5, x1 - 4, y1 - 6, GOLD[2])
    s.fill(x0 + 5, y0 + 6, x1 - 5, y1 - 7, GOLD)
    s.frame(x0 + 4, y0 + 5, x1 - 4, y1 - 6, GOLD[4])
    s.hline(x0 + 5, x1 - 5, y0 + 6, GOLD[0])
    for (bx, by) in ((x0 + 2, y0 + 6), (x1 - 2, y0 + 6), (x0 + 2, y1 - 7), (x1 - 2, y1 - 7)):
        s.put(bx, by, STEEL[4])
    plinth(s, x0 + 1, x1 - 1, SILVER, 88)

def ibm3090(s):
    # 3090: white doors with purple side columns and a top band
    cab(s, 5, 6, 42, 87, CREAM)
    s.rect(5, 6, 10, 87, PURPLE[2]); s.vline(5, 6, 87, PURPLE[0]); s.vline(10, 6, 87, PURPLE[3])
    s.rect(37, 6, 42, 87, PURPLE[2]); s.vline(37, 6, 87, PURPLE[1]); s.vline(42, 6, 87, PURPLE[4])
    s.rect(11, 6, 36, 10, CREAM[2]); s.hline(11, 36, 10, CREAM[4])
    for x in (19, 28):
        s.vline(x, 12, 84, CREAM[3]); s.vline(x + 1, 12, 84, CREAM[0])
    for y in range(16, 80, 6):
        s.hline(12, 35, y, CREAM[2])
    plinth(s, 5, 42, CREAM)

def microvax(s):
    # MicroVAX II (BA23): beige tower with blue side trim, drive slots, vents
    x0, x1 = 11, 36
    cab(s, x0, 4, x1, 87, BEIGE)
    s.rect(x0, 4, x0 + 2, 87, DECBLUE[2]); s.vline(x0, 4, 87, DECBLUE[0])
    s.rect(x0 + 5, 8, x1 - 3, 13, DARK[2]); s.rect(x0 + 5, 16, x1 - 3, 21, DARK[2])
    s.hline(x0 + 5, x1 - 3, 8, DARK[0]); s.hline(x0 + 5, x1 - 3, 16, DARK[0])
    s.rect(x0 + 5, 25, x1 - 6, 29, BEIGE[3])
    s.put(x1 - 4, 27, LEDG)
    for y in range(56, 84, 2):
        s.hline(x0 + 5, x1 - 3, y, BEIGE[3])
    plinth(s, x0, x1, BEIGE)

def cm2(s):
    # Connection Machine CM-2: black cube, four red LED faces
    x0, x1 = 6, 41
    cab(s, x0, 12, x1, 87, BLACK)
    s.hline(x0, x1, 12, BLACK[0])
    s.vline(23, 14, 85, BLACK[0]); s.vline(24, 14, 85, BLACK[3])
    s.hline(x0 + 2, x1 - 2, 49, BLACK[0]); s.hline(x0 + 2, x1 - 2, 50, BLACK[3])
    for (ax, ay) in ((9, 16), (26, 16), (9, 53), (26, 53)):
        s.rect(ax, ay, ax + 12, ay + 29, C("#3A1214"))
        lamps(s, ax + 1, ay + 1, 6, 14, 2, 2, LEDR, C("#5A1A18"), "cm2" + str(ax) + str(ay), 0.6)
    feet(s, (9, 37), BLACK)

def as400(s):
    # AS/400 9406: beige cabinet with vertical louver banks and a right control panel
    cab(s, 6, 6, 41, 87, BEIGE)
    for x0 in (9, 18, 27):
        s.rect(x0, 10, x0 + 6, 80, BEIGE[3])
        for y in range(11, 80, 3):
            s.hline(x0 + 1, x0 + 5, y, BEIGE[1]); s.hline(x0 + 1, x0 + 5, y + 1, BEIGE[4])
    s.rect(35, 10, 39, 30, DARK[2])
    s.put(37, 34, LEDG); s.put(37, 37, LEDA)
    plinth(s, 6, 41, BEIGE)

def systempro(s):
    # Compaq SystemPro: beige tower, drive bays on top, vented door
    x0, x1 = 10, 37
    cab(s, x0, 3, x1, 87, BEIGE)
    for y in (7, 15, 23):
        s.rect(x0 + 3, y, x1 - 3, y + 5, BEIGE[3]); s.hline(x0 + 3, x1 - 3, y, BEIGE[4])
        s.hline(x0 + 4, x1 - 4, y + 2, BEIGE[1])
    s.rect(x0 + 3, 32, x1 - 3, 36, BEIGE[2])
    s.put(x0 + 4, 34, LEDG); s.rect(x1 - 7, 33, x1 - 5, 35, BEIGE[4])
    for y in range(44, 84, 3):
        s.hline(x0 + 3, x1 - 3, y, BEIGE[3]); s.hline(x0 + 3, x1 - 3, y + 1, BEIGE[0])
    plinth(s, x0, x1, BEIGE)

def beowulf(s):
    # Beowulf cluster: open wooden shelving with two rows of beige PC towers (gaps stay transparent)
    for x in (5, 41):
        s.rect(x, 4, x + 1, BODY_BOTTOM, WOOD[3]); s.vline(x, 4, BODY_BOTTOM, WOOD[1])
    for y in (4, 45, 86):
        s.rect(5, y, 42, y + 2, WOOD[2]); s.hline(5, 42, y, WOOD[0]); s.hline(5, 42, y + 2, WOOD[4])
    for row, yb in enumerate((44, 85)):
        for i in range(6):
            tx = 8 + i * 5 + (1 if i >= 3 else 0)
            top = yb - 30
            s.fill(tx, top, tx + 4, yb - 1, BEIGE)
            s.vline(tx, top, yb - 1, BEIGE[0]); s.vline(tx + 4, top, yb - 1, BEIGE[3])
            s.hline(tx, tx + 4, top, BEIGE[0])
            s.hline(tx + 1, tx + 3, top + 4, DARK[2]); s.hline(tx + 1, tx + 3, top + 8, DARK[2])
            s.put(tx + 2, top + 13, LEDG if (i + row) % 3 else LEDA)
            for y in range(top + 18, yb - 3, 2):
                s.hline(tx + 1, tx + 3, y, BEIGE[3])

def asciRed(s):
    # ASCI Red: tall cream cabinets side by side
    for (x0, x1) in ((4, 16), (18, 30), (32, 43)):
        cab(s, x0, 3, x1, 87, CREAM)
        s.vline(x0 + 2, 8, 82, CREAM[3]); s.vline(x1 - 2, 8, 82, CREAM[1])
        s.rect(x0 + 4, 10, x1 - 4, 12, CREAM[3])
        plinth(s, x0, x1, CREAM)

# =====================================================================
# Batch 3: 1997-2004
# =====================================================================
def deepblue(s):
    # Deep Blue: two tall black RS/6000 SP frames
    for (x0, x1) in ((7, 23), (25, 40)):
        cab(s, x0, 3, x1, 87, BLACK)
        s.rect(x0 + 2, 6, x1 - 2, 10, DARK[0])
        for y in range(14, 84, 5):
            s.hline(x0 + 2, x1 - 2, y, BLACK[0]); s.hline(x0 + 2, x1 - 2, y + 3, BLACK[4])
            s.put(x1 - 3, y + 1, LEDG if y % 10 else LEDA)
        plinth(s, x0, x1, BLACK)

def corkboard(s):
    # Google "corkboard" tray: open steel rack, three shelves of green boards
    for x in (5, 41):
        s.rect(x, 3, x + 1, BODY_BOTTOM, SILVER[3]); s.vline(x, 3, BODY_BOTTOM, SILVER[1])
    for y in (30, 58, 86):
        s.rect(5, y, 42, y + 2, TAN[2]); s.hline(5, 42, y, TAN[0])
    for row, yb in enumerate((29, 57, 85)):
        top = yb - 16
        s.fill(8, top, 39, yb - 1, GREEN)
        s.hline(8, 39, top, GREEN[0])
        for i in range(5):
            bx = 10 + i * 6
            s.rect(bx, top + 4, bx + 3, top + 9, DARK[2]); s.hline(bx, bx + 3, top + 4, DARK[0])
        s.rect(8, yb - 4, 39, yb - 2, GREEN[3])
        s.put(37, top + 2, LEDA if row == 1 else LEDG)

def dl380(s):
    # DL380 2U servers stacked in a rack
    ix0, ix1 = rack_frame(s, GUN)
    y = 5
    while y + 7 <= 87:
        if y < 12:
            blank(s, ix0, ix1, y, 7, GUN); y += 7; continue
        unit_1u(s, ix0, ix1, y, 7, SILVER if (y // 7) % 2 else STEEL, "drives", LEDG, "dl380" + str(y))
        s.hline(ix0, ix0 + 3, y + 3, DARK[1])
        y += 8

def z900(s):
    # z900: black cabinet with a bright blue vertical stripe
    cab(s, 5, 3, 42, 87, BLACK)
    s.rect(18, 3, 22, 87, IBMBLUE[1]); s.vline(18, 3, 22 and 87, IBMBLUE[0]); s.vline(22, 3, 87, IBMBLUE[3])
    for y in range(8, 84, 4):
        s.hline(8, 15, y, BLACK[0]); s.hline(25, 39, y, BLACK[0])
    plinth(s, 5, 42, BLACK)

def rlx(s):
    # RLX ServerBlade: dark 3U blade chassis with a round fan and blade slots
    ix0, ix1 = rack_frame(s, GUN)
    y = 5
    blank(s, ix0, ix1, y, 10, GUN); y += 11
    while y + 14 <= 87:
        s.fill(ix0, y, ix1, y + 13, BLACK)
        s.hline(ix0, ix1, y, BLACK[0]); s.hline(ix0, ix1, y + 13, BLACK[4])
        cx, cy = ix0 + 7, y + 7
        for yy in range(cy - 5, cy + 6):
            for xx in range(cx - 5, cx + 6):
                d = (xx - cx) ** 2 + (yy - cy) ** 2
                if d <= 25:
                    s.put(xx, yy, GUN[1] if d > 16 else DARK[1])
        s.put(cx, cy, SILVER[2])
        for i in range(6):
            bx = ix0 + 15 + i * 3
            s.rect(bx, y + 2, bx + 1, y + 11, GUN[2]); s.vline(bx, y + 2, y + 11, GUN[0])
            s.put(bx, y + 3, LEDG if i % 2 else LEDA)
        y += 15

def bladecenter(s):
    # BladeCenter: chassis with vertical blade slots
    ix0, ix1 = rack_frame(s, DARK)
    y = 5
    blank(s, ix0, ix1, y, 6, GUN); y += 7
    while y + 26 <= 87:
        s.fill(ix0, y, ix1, y + 25, DARK)
        s.hline(ix0, ix1, y, DARK[0])
        n = 14; bw = 2
        for i in range(n):
            bx = ix0 + 1 + i * bw
            s.rect(bx, y + 3, bx + 1, y + 22, GUN[2] if i % 2 else GUN[3])
            s.vline(bx, y + 3, y + 22, GUN[1])
            s.put(bx, y + 4, LEDG if i % 3 else LEDA)
        s.hline(ix0, ix1, y + 25, DARK[4])
        y += 27

def earthsim(s):
    # Earth Simulator: white cabinets with blue frames and red diamond marks
    for (x0, x1) in ((5, 23), (25, 43)):
        cab(s, x0, 3, x1, 87, IBMBLUE)
        s.fill(x0 + 3, 6, x1 - 3, 84, SILVER)
        s.hline(x0 + 3, x1 - 3, 6, SILVER[0])
        cx, cy = (x0 + x1) // 2, 40
        for y in range(cy - 12, cy + 13):
            wdt = 6 - abs(y - cy) // 2
            if wdt > 0:
                s.hline(cx - wdt, cx + wdt, y, RED[1] if y > cy else RED[0])
        plinth(s, x0, x1, IBMBLUE)

def bgl(s):
    # Blue Gene/L: dark blue-black cabinets with a diagonal front seam
    for i, (x0, x1) in enumerate(((5, 23), (25, 43))):
        cab(s, x0, 3, x1, 87, NAVY)
        for y in range(5, 86):
            xx = x0 + 3 + (y - 5) * (x1 - x0 - 6) // 82
            if i == 0:
                xx = x1 - 3 - (y - 5) * (x1 - x0 - 6) // 82
            s.put(xx, y, NAVY[0]); s.put(xx + 1, y, NAVY[4])
        for y in range(10, 84, 6):
            s.put(x0 + 2 if i else x1 - 2, y, LEDB)
        plinth(s, x0, x1, NAVY)

# =====================================================================
# Batch 4: 2005-2022
# =====================================================================
def t2000(s):
    # Sun Fire T2000: silver rack servers with honeycomb fronts
    ix0, ix1 = rack_frame(s, GUN)
    y = 5
    blank(s, ix0, ix1, y, 8, GUN); y += 9
    while y + 11 <= 87:
        s.fill(ix0, y, ix1, y + 10, SILVER)
        s.hline(ix0, ix1, y, SILVER[0]); s.hline(ix0, ix1, y + 10, SILVER[4])
        perf(s, ix0 + 2, y + 2, ix0 + 17, y + 8, SILVER[3], 2)
        s.rect(ix0 + 20, y + 3, ix1 - 6, y + 5, SILVER[2])
        s.rect(ix0 + 20, y + 7, ix1 - 6, y + 8, DARK[2])
        s.put(ix1 - 3, y + 5, LEDB)
        y += 12

def pe2950(s):
    # PowerEdge 2950: black 2U servers with drive bays in a rack
    ix0, ix1 = rack_frame(s, DARK)
    y = 5
    blank(s, ix0, ix1, y, 6, GUN); y += 7
    while y + 8 <= 87:
        unit_1u(s, ix0, ix1, y, 8, BLACK, "drives", LEDG, "pe" + str(y))
        y += 9

def roadrunner(s):
    # Roadrunner: three tall grey cabinets with perforated doors
    for (x0, x1) in ((4, 16), (18, 30), (32, 43)):
        cab(s, x0, 3, x1, 87, STEEL)
        s.rect(x0 + 2, 6, x1 - 2, 84, STEEL[3])
        perf(s, x0 + 3, 7, x1 - 3, 83, STEEL[1], 2)
        s.frame(x0 + 2, 6, x1 - 2, 84, STEEL[4])
        plinth(s, x0, x1, STEEL)

def r710(s):
    # PowerEdge R710: black 2U servers, blue accent, mesh fronts
    ix0, ix1 = rack_frame(s, DARK)
    y = 5
    blank(s, ix0, ix1, y, 9, GUN); y += 10
    while y + 9 <= 87:
        unit_1u(s, ix0, ix1, y, 9, BLACK, "mesh", LEDG, "r710")
        s.vline(ix0, y + 1, y + 7, IBMBLUE[1])
        y += 10

def kcomputer(s):
    # K computer: three cabinets, red doors with grey frames
    for (x0, x1) in ((4, 16), (18, 30), (32, 43)):
        cab(s, x0, 3, x1, 87, SILVER)
        s.fill(x0 + 2, 6, x1 - 2, 84, RED)
        s.bevel(x0 + 2, 6, x1 - 2, 84, RED[0], RED[4])
        if x0 == 18:
            s.rect(x0 + 4, 40, x1 - 4, 46, SILVER[1])
        plinth(s, x0, x1, SILVER)

def ocp1(s):
    # Open Compute 1.0: open rack triplet with blue sled rows
    for x in (4, 17, 30, 42):
        s.rect(x, 3, x + 1, BODY_BOTTOM, SILVER[3]); s.vline(x, 3, BODY_BOTTOM, SILVER[1])
    s.rect(4, 3, 43, 5, SILVER[2]); s.hline(4, 43, 3, SILVER[0])
    for (x0, x1) in ((6, 16), (19, 29), (32, 41)):
        for y in range(8, 86, 6):
            s.fill(x0, y, x1, y + 4, SLATE)
            s.hline(x0, x1, y, SLATE[0])
            s.rect(x0 + 1, y + 2, x1 - 3, y + 3, IBMBLUE[2])
            s.put(x1 - 1, y + 2, LEDB)
    s.rect(4, 88, 43, BODY_BOTTOM, SILVER[4])

def xk7(s):
    # Cray XK7: three cabinets, grey tops, green lower doors
    for (x0, x1) in ((4, 16), (18, 30), (32, 43)):
        cab(s, x0, 3, x1, 87, STEEL)
        s.fill(x0 + 2, 6, x1 - 2, 40, CREAM)
        s.bevel(x0 + 2, 6, x1 - 2, 40, CREAM[0], CREAM[3])
        s.fill(x0 + 2, 42, x1 - 2, 84, GREEN)
        s.bevel(x0 + 2, 42, x1 - 2, 84, GREEN[0], GREEN[4])
        perf(s, x0 + 3, 45, x1 - 3, 82, GREEN[1], 3)
        plinth(s, x0, x1, STEEL)

def fugaku(s):
    # Fugaku: three cabinets, grey upper doors, red lower doors
    for (x0, x1) in ((4, 16), (18, 30), (32, 43)):
        cab(s, x0, 3, x1, 87, STEEL)
        s.fill(x0 + 2, 6, x1 - 2, 36, SILVER)
        for y in range(9, 35, 3):
            s.hline(x0 + 3, x1 - 3, y, SILVER[3])
        s.fill(x0 + 2, 38, x1 - 2, 84, RED)
        s.bevel(x0 + 2, 38, x1 - 2, 84, RED[0], RED[4])
        if x0 == 18:
            s.rect(x0 + 4, 56, x1 - 4, 60, SILVER[1])
        plinth(s, x0, x1, STEEL)

def z16(s):
    # z16: dark frame with angled glass front panels
    cab(s, 8, 3, 39, 87, DARK)
    s.rect(10, 5, 37, 85, BLACK[3])
    for i, y0 in enumerate((7, 27, 47, 67)):
        for y in range(y0, y0 + 17):
            off = (y - y0) // 3
            s.hline(12 + off, 35, y, GLASS if (y - y0) > 2 else GLASSH)
        s.hline(12, 35, y0 + 16, DARK[0])
        s.put(33, y0 + 3, LEDB)
    plinth(s, 8, 39, DARK)

SPRITES = [
    ("ibm701", ibm701), ("ibm650", ibm650), ("ibm704", ibm704), ("ibm1401", ibm1401),
    ("pdp1", pdp1), ("cdc6600", cdc6600), ("pdp8", pdp8), ("pdp10", pdp10), ("cdc7600", cdc7600),
    ("tandem", tandem), ("ibm3081", ibm3081), ("ibm3090", ibm3090), ("microvax", microvax),
    ("cm2", cm2), ("as400", as400), ("systempro", systempro), ("beowulf", beowulf), ("asciRed", asciRed),
    ("deepblue", deepblue), ("corkboard", corkboard), ("dl380", dl380), ("z900", z900),
    ("rlx", rlx), ("bladecenter", bladecenter), ("earthsim", earthsim), ("bgl", bgl),
    ("t2000", t2000), ("pe2950", pe2950), ("roadrunner", roadrunner), ("r710", r710),
    ("kcomputer", kcomputer), ("ocp1", ocp1), ("xk7", xk7), ("fugaku", fugaku), ("z16", z16),
]

def build(outdir, ref_path):
    from PIL import Image
    ref = Image.open(ref_path).convert("RGBA")
    os.makedirs(outdir, exist_ok=True)
    for name, fn in SPRITES:
        s = Spr()
        fn(s)
        s.finish_light()
        s.outline()
        s.limit_colors(62)
        s.shadow(ref)
        s.im.save(os.path.join(outdir, name + ".png"), optimize=False)

if __name__ == "__main__":
    HERE = os.path.dirname(os.path.abspath(__file__))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "..", "public", "rooms", "servers", "sprites")
    ref = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "..", "..", "public", "rooms", "servers", "sprites", "rack1.png")
    build(out, ref)
