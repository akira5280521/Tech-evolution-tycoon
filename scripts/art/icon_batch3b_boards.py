"""Icon batch 3b, boards part A (owner, Dec 8, 2026): the 1975-1992 machine and
early PC boards, redrawn with no text to the quality target and the
per-item rule in docs/game-rules.md (Art). b-atari800, b-zx80 and b-osborne
were redrawn in batch 0 and stay as they are.

Each board is the real one of that machine, drawn from what makes it
recognisable: its outline, its slots or edge connectors, the size and number
of its chip rows, its shields, modulator cans, keyboards, switches, cards
and sockets. "Flag" marks a board colour or detail no source confirmed in
this pass; the batch PR lists them.

- b-altair (1975) Altair 8800: the bus backplane with its cards standing in
  their slots.
- b-altair680 (1975) Altair 680: one board, the row of front-panel toggle
  switches along its front edge.
- b-imsai (1975) IMSAI 8080: the front panel's red and blue paddle switches
  over the bus backplane.
- b-orchard1 (1976) Apple I: one board, dense rows of chips, the two large
  filter capacitors and the regulator heatsink.
- b-orchard2 (1977) Apple II: eight expansion slots along the back, three
  rows of RAM sockets.
- b-orchard2p (1979) Apple II Plus: the same board with a memory card
  standing in slot 0.
- b-orchard2e (1983) Apple IIe: seven slots and the auxiliary slot with its
  80-column card, fewer chips (two big custom chips).
- b-iigs (1986) Apple IIGS: seven slots, the long memory-card slot, square
  custom chips and its battery.
- b-pet (1977) PET 2001: a large board crowded with chips, edge connectors
  for its ports along the front.
- b-vic20 (1980) VIC-20: few chips, the big video chip, the cartridge edge
  and the modulator can.
- b-c64 (1982) C64: the shield box over the video chip, the modulator can,
  the cartridge port.
- b-c128 (1985) C128: the large ventilated shield covering most of the board.
- b-trs80 (1977) TRS-80 Model I: the board inside the keyboard unit, the
  keys along its front.
- b-trs80m3 (1980) Model III: a larger board, rows of chips, card-edge
  connectors and a heatsinked regulator.
- b-coco (1980) Color Computer: small board, the cartridge slot on its right
  side, the modulator can. Flag: board colour.
- b-zx81 (1981) ZX81: a tiny board with only four chips, modulator, the edge
  connector at the back. Flag: board colour.
- b-zxspectrum (1982) ZX Spectrum: RAM rows, the ULA with its small
  heatsink, modulator, rear edge connector. Flag: board colour.
- b-ti994 (1979) TI-99/4 and b-ti994a (1981) TI-99/4A: boards under their
  metal shielding, the cartridge port at the front (the 4A with its side
  expansion port). Flag: shield finish.
- b-bbcb (1981) BBC Micro: a big board, rows of chips, its row of ribbon and
  DIN connectors along the front edge.
- b-800xl (1983) Atari 800XL: cartridge slot, few chips, part shield.
- b-520st (1985) and b-1040st (1986) Atari ST: large boards under a shield;
  the 1040ST with its built-in power supply section. Flag: shield.
- b-amiga1000 (1985): three custom chips and the shielded daughterboard
  stacked on top.
- b-a500 (1987): the big square video chip, the trapdoor expansion slot,
  the shield. b-a1200 (1992): flat-pack chips, the card slot at the side,
  the drive header.
- b-mac128 (1984): the long, narrow logic board, the 64-pin CPU.
  b-macplus (1986): four memory modules standing, the drive port.
  b-mac2 (1987): six ivory expansion slots and eight memory modules.
- b-lisa (1983): the card cage with its boards standing. Flag: cage finish.
- b-a310 (1987) Archimedes: the four square chips of its chip set in a row.
- b-5150 (1981) IBM PC: five 8-bit slots, four banks of nine RAM chips, the
  blue and red DIP switch blocks. b-5160 (1983) XT: eight slots. b-at (1984)
  AT: 16-bit slots with their extension, the battery.
- b-deskpro86 (1984), b-deskpro (1986), b-deskpro386s (1988): Compaq boards
  with ISA slots and the 32-bit memory card; b-deskpro486 (1989) with taller
  brown EISA slots. Flag: board colours.
- b-portable (1983): its board with the video and floppy cards standing.
- b-pcjr (1984): the two cartridge slots on the front edge.
- b-tandy1000 (1984): three slots, the two joystick ports at the front.
- b-turbopc (1985): an XT-style board with eight slots and the turbo
  switch header. Flag: colour.
- b-pc1512 (1986): three slots, the mouse port, a grid of RAM chips.
- b-pc9801 (1982): the ivory expansion bus slots. Flag: slot colour.
- b-ps2m30 (1987): a compact board with its slot riser.
- b-ps2m50 (1987): the riser card standing with its four short dark
  Micro Channel slots.
- b-neat (1986): a baby-AT board with the four square chip-set chips and
  eight slots.
- b-cpc464 (1984): the board with the built-in cassette deck beside it.
- b-vlb (1992): ISA slots with the brown VL-Bus extensions in line, cache
  chips, the CPU socket. b-4dx2 (1992): the same family with a VL-Bus video
  card standing in its slot. b-420tx (1992): the first white PCI slots
  beside the black ISA ones.

Usage: python3 scripts/art/icon_batch3b_boards.py [public/icons]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icon_batch0 import R, Icon  # noqa: E402
from icon_batch1 import box3, cap_colours, cylinder, ellipse, finish, floor_shadow  # noqa: E402
import icon_batch2  # noqa: E402,F401
import icon_batch3  # noqa: E402,F401
import icon_batch3c  # noqa: E402,F401
import icon_batch3b_cpus  # noqa: E402,F401  (ramps: ivory, plastic, amber, brownp)
from shrink_icons import save_small  # noqa: E402

R.update({
    "pcbbrown": [(26, 16, 10), (50, 32, 18), (84, 56, 30), (120, 86, 48), (160, 124, 78), (200, 170, 120)],
    "ivoryslot": [(70, 62, 52), (130, 120, 104), (184, 174, 152), (224, 216, 196), (246, 240, 224)],
    "paddle_r": [(60, 8, 12), (128, 20, 26), (196, 44, 44), (236, 98, 88), (255, 170, 150)],
    "paddle_b": [(10, 18, 60), (20, 44, 128), (40, 84, 196), (96, 140, 236), (170, 200, 255)],
})


class Board:
    """A board seen at three-quarter view: front edge at y0, it runs back d
    pixels up and to the right. Places are given as (u, v): u from 0 (left)
    to 1 (right), v from 0 (front) to 1 (back)."""

    def __init__(self, ic, x0, y0, w, d, ramp="pcbg", h=3, traces=True):
        self.ic, self.x0, self.y0, self.w, self.d, self.h, self.ramp = ic, x0, y0, w, d, h, ramp
        box3(ic, x0, y0, w, h, d, ramp, 1)
        if traces:
            for k in range(2, d - 1, 3):
                for xx in range(x0 + k + 2, x0 + k + w - 2):
                    if (xx * 5 + k * 3) % 13 < 3:
                        ic.put(xx, y0 - 1 - k, ramp, 3)
            for k in range(5, d - 3, 9):
                for xx in range(x0 + k + 7, x0 + k + w - 7, 15):
                    ic.put(xx, y0 - 1 - k, "gold", 3)
            # the small parts every board of the period carries: a crystal can,
            # a few electrolytic capacitors, a power connector at the back
            for (u, v, m) in ((0.93, 0.08, "pblue"), (0.03, 0.9, "plastic"), (0.5, 0.97, "pblue")):
                xx, yy = int(x0 + u * w + v * d), y0 - 1 - int(v * d)
                cylinder(ic, xx, yy - 5, yy, 2, 1.2, m, 3)
            xx, yy = int(x0 + 0.02 * w + 0.5 * d), y0 - 1 - int(0.5 * d)
            box3(ic, xx, yy, 5, 2, 2, "steel", 4)
            xx, yy = int(x0 + 0.02 * w + 0.97 * d), y0 - 1 - int(0.97 * d)
            box3(ic, xx, yy, 12, 4, 2, "ivoryslot", 3)

    def at(self, u, v):
        k = int(v * self.d)
        return int(self.x0 + u * self.w + k), self.y0 - 1 - k

    def block(self, u, v, wu, dv, h, m, base=2):
        x, y = self.at(u, v)
        box3(self.ic, x, y, max(1, int(wu * self.w)), h, max(1, int(dv * self.d)), m, base)

    def chips(self, u0, v0, cols, rows, wu=0.07, dv=0.08, gu=0.03, gv=0.06, m="plastic", base=3):
        for r in range(rows - 1, -1, -1):
            for c in range(cols):
                u, v = u0 + c * (wu + gu), v0 + r * (dv + gv)
                self.block(u, v, wu, dv, 2, m, base)
                x, y = self.at(u, v)
                for xx in range(x, x + max(1, int(wu * self.w)), 2):   # the leg row in front
                    self.ic.put(xx, y + 1, "steel", 5)

    def slots(self, u0, v0, n, length, gap=0.07, m="plastic", base=2, ext=None, ext_m="brownp"):
        """Expansion slots running front to back, side by side."""
        for i in range(n - 1, -1, -1):
            self.block(u0 + i * gap, v0, 0.03, length, 3, m, base)
            if ext:
                self.block(u0 + i * gap, v0 - ext - 0.02, 0.03, ext, 3, ext_m, 3)

    def card(self, u, v, length, height, m="pcbg"):
        """A card standing in a slot (seen edge-on from the side it faces)."""
        x, y = self.at(u, v)
        dd = int(length * self.d)
        for k in range(dd):
            for t in range(height):
                self.ic.put(x + k, y - k - 3 - t, m, 3 if t > height - 3 else 2)
            self.ic.put(x + k + 1, y - k - 3, "gold", 3)
        for t in range(height):                      # bracket at the back end
            self.ic.put(x + dd, y - dd - 3 - t, "steel", 4)

    def can(self, u, v, wu, dv, h, m="steel"):
        self.block(u, v, wu, dv, h, m, 3)
        x, y = self.at(u, v)
        for k in range(1, int(dv * self.d) - 1, 3):      # vents
            for xx in range(x + 2 + k, x + int(wu * self.w) - 2 + k, 3):
                self.ic.put(xx, y - h - k, m, 1)

    def cap(self, u, v, r=3, hgt=8, m="alu"):
        x, y = self.at(u, v)
        cylinder(self.ic, x, y - hgt, y, r, r * 0.55, m, 3)

    def edge(self, u0, u1, v=0.0, m="gold"):
        """Gold edge-connector fingers on the board's own edge."""
        x0, y0 = self.at(u0, v)
        x1, _ = self.at(u1, v)
        for x in range(x0, x1):
            for t in range(3):
                self.ic.put(x, y0 + self.h + t, m, 4 if x % 2 else 2)

    def keys(self, rows=4, cols=14, m="keycap"):
        """Keyboard caps along the front part of the board."""
        for r in range(rows - 1, -1, -1):
            for c in range(cols):
                u, v = 0.04 + c * 0.066, 0.04 + r * 0.09
                self.block(u, v, 0.055, 0.07, 4, m, 2)

    def switches(self, n, colours):
        for i in range(n):
            u = 0.05 + i * (0.9 / n)
            m = colours[i % len(colours)]
            x, y = self.at(u, 0.0)
            for t in range(7):
                self.ic.put(x, y + self.h - 1 - t, m, 3 if t < 5 else 4)
                self.ic.put(x + 1, y + self.h - 1 - t, m, 2)

    def dipsw(self, u, v, m="pblue"):
        self.block(u, v, 0.08, 0.06, 2, m, 3)
        x, y = self.at(u, v)
        for i in range(4):
            self.ic.put(x + 2 + i * 2, y - 3, "white", 4)

    def simm(self, u, v, length, n, gap=0.05, m="pcbg"):
        for i in range(n - 1, -1, -1):
            x, y = self.at(u, v + i * gap)
            for xx in range(int(length * self.w)):
                for t in range(9):
                    self.ic.put(x + xx, y - 3 - t, m, 3 if t > 6 else 2)
            for xx in range(1, int(length * self.w) - 1, 4):
                for t in range(2, 6):
                    self.ic.put(x + xx, y - 3 - t, "plastic", 2)


# ---------------------------------------------------------------- the boards
def make(fn):
    def draw():
        ic = Icon()
        floor_shadow(ic, 66, 106, 60, 8)
        fn(ic)
        return finish(ic)
    return draw


def altair(ic):
    B = Board(ic, 4, 104, 100, 44, "pcbg")
    B.slots(0.06, 0.1, 9, 0.78, gap=0.1)
    for i, u in enumerate((0.06, 0.16, 0.26, 0.46)):
        B.card(u, 0.1, 0.78, 28 - i * 2)


def altair680(ic):
    B = Board(ic, 4, 98, 104, 42, "pcbg")
    B.chips(0.08, 0.3, 7, 3)
    B.block(0.12, 0.72, 0.2, 0.1, 3, "ivory", 4)                   # the CPU
    B.switches(12, ["white", "paddle_b"])
    B.cap(0.85, 0.8, 4, 10)


def imsai(ic):
    B = Board(ic, 4, 100, 100, 40, "pcbg")
    B.slots(0.1, 0.2, 7, 0.7, gap=0.11)
    B.card(0.1, 0.2, 0.7, 22)
    B.card(0.21, 0.2, 0.7, 22)
    box3(ic, 4, 112, 104, 10, 4, "plastic", 2)                     # front panel
    for i in range(16):
        x = 8 + i * 6
        m = "paddle_r" if (i // 4) % 2 == 0 else "paddle_b"
        for t in range(6):
            ic.put(x, 110 - t, m, 3 if t < 4 else 4)
            ic.put(x + 1, 110 - t, m, 2)


def orchard1(ic):
    B = Board(ic, 4, 100, 100, 46, "pcbg")
    B.chips(0.06, 0.12, 10, 4, wu=0.05, gu=0.035, dv=0.07, gv=0.06)
    B.cap(0.82, 0.7, 6, 14, "alu")
    B.cap(0.92, 0.7, 6, 14, "alu")
    B.block(0.78, 0.2, 0.16, 0.12, 10, "alu", 3)                    # regulator heatsink


def orchard2(ic):
    B = Board(ic, 4, 102, 100, 46, "pcbg")
    B.chips(0.05, 0.08, 8, 3, wu=0.06, gu=0.04, dv=0.07, gv=0.05)
    B.block(0.6, 0.1, 0.22, 0.12, 3, "ivory", 4)                    # the 6502
    B.slots(0.1, 0.62, 8, 0.3, gap=0.105, m="plastic")


def orchard2p(ic):
    orchard2(ic)
    B = Board.__new__(Board)
    B.ic, B.x0, B.y0, B.w, B.d, B.h, B.ramp = ic, 4, 102, 100, 46, 3, "pcbg"
    B.card(0.1, 0.62, 0.3, 22, "pcbg")


def orchard2e(ic):
    B = Board(ic, 4, 102, 100, 46, "pcbg")
    B.chips(0.06, 0.1, 8, 1, wu=0.06, gu=0.04)
    B.block(0.1, 0.3, 0.2, 0.12, 3, "plastic", 3)
    B.block(0.4, 0.3, 0.2, 0.12, 3, "plastic", 3)
    B.slots(0.2, 0.62, 7, 0.3, gap=0.105)
    B.slots(0.05, 0.45, 1, 0.4, m="plastic")
    B.card(0.05, 0.45, 0.4, 18, "pcbg")


def iigs(ic):
    B = Board(ic, 4, 102, 100, 48, "pcbg")
    B.block(0.08, 0.12, 0.14, 0.2, 3, "plastic", 3)                 # square custom chips
    B.block(0.28, 0.12, 0.14, 0.2, 3, "plastic", 3)
    B.chips(0.5, 0.1, 6, 2, wu=0.06, gu=0.02)
    B.slots(0.2, 0.62, 7, 0.3, gap=0.105)
    B.slots(0.05, 0.4, 1, 0.5, m="plastic")
    B.cap(0.9, 0.2, 4, 6, "pblue")                                    # the battery


def pet(ic):
    B = Board(ic, 4, 100, 100, 50, "pcbg")
    B.chips(0.04, 0.12, 12, 6, wu=0.05, gu=0.03, dv=0.06, gv=0.05)
    B.edge(0.1, 0.3)
    B.edge(0.4, 0.6)
    B.edge(0.7, 0.85)


def vic20(ic):
    B = Board(ic, 4, 98, 100, 44, "pcbg")
    B.block(0.12, 0.2, 0.22, 0.14, 3, "plastic", 3)                 # the video chip
    B.chips(0.45, 0.15, 4, 2)
    B.can(0.08, 0.66, 0.16, 0.22, 8)                                 # modulator
    B.edge(0.55, 0.95, 1.0)
    B.block(0.55, 0.82, 0.4, 0.1, 3, "plastic", 2)


def c64(ic):
    B = Board(ic, 4, 100, 100, 46, "pcbg")
    B.can(0.32, 0.25, 0.3, 0.42, 6)                                   # the shield box
    B.chips(0.06, 0.12, 3, 4)
    B.can(0.06, 0.7, 0.16, 0.22, 9)                                   # modulator
    B.block(0.72, 0.8, 0.24, 0.1, 3, "plastic", 2)                    # cartridge port
    B.chips(0.7, 0.12, 3, 2)


def c128(ic):
    B = Board(ic, 4, 102, 102, 50, "pcbg")
    B.can(0.06, 0.12, 0.84, 0.7, 7)
    B.edge(0.2, 0.5)
    B.can(0.9, 0.5, 0.08, 0.3, 10)


def trs80(ic):
    B = Board(ic, 4, 104, 100, 48, "pcbg")
    B.keys(rows=4, cols=14)
    B.chips(0.06, 0.55, 10, 3, wu=0.06, gu=0.03, dv=0.07, gv=0.04)
    B.edge(0.7, 0.95, 1.0)


def trs80m3(ic):
    B = Board(ic, 4, 102, 102, 48, "pcbg")
    B.chips(0.05, 0.1, 10, 5, wu=0.055, gu=0.03, dv=0.07, gv=0.05)
    B.block(0.78, 0.7, 0.16, 0.2, 10, "alu", 3)
    B.edge(0.05, 0.3)
    B.edge(0.4, 0.6)


def coco(ic):
    B = Board(ic, 6, 98, 96, 42, "pcbg")
    B.chips(0.08, 0.15, 5, 3)
    B.block(0.86, 0.15, 0.1, 0.6, 4, "plastic", 2)                    # cartridge slot on the right
    B.can(0.08, 0.72, 0.16, 0.2, 8)


def zx81(ic):
    B = Board(ic, 26, 92, 60, 32, "plastic")
    for (u, v, wu) in ((0.1, 0.2, 0.3), (0.5, 0.2, 0.35), (0.1, 0.6, 0.25), (0.5, 0.6, 0.2)):
        B.block(u, v, wu, 0.18, 2, "plastic", 4)
    B.can(0.78, 0.6, 0.18, 0.35, 7)
    B.edge(0.1, 0.7, 1.0)


def zxspectrum(ic):
    B = Board(ic, 10, 96, 90, 40, "pcbg")
    B.chips(0.06, 0.12, 8, 2, wu=0.06, gu=0.03)
    B.block(0.2, 0.55, 0.2, 0.18, 3, "plastic", 3)                    # the ULA
    B.block(0.23, 0.6, 0.14, 0.1, 5, "alu", 3)                         # its small heatsink
    B.can(0.75, 0.55, 0.2, 0.3, 7)
    B.edge(0.15, 0.6, 1.0)


def ti994(ic):
    B = Board(ic, 4, 100, 100, 46, "pcbg")
    B.can(0.05, 0.25, 0.7, 0.6, 6, "alu")
    B.block(0.8, 0.05, 0.18, 0.3, 4, "plastic", 2)                    # cartridge port


def ti994a(ic):
    B = Board(ic, 4, 100, 100, 46, "pcbg")
    B.can(0.05, 0.3, 0.6, 0.6, 7, "alu")
    B.block(0.1, 0.02, 0.4, 0.1, 4, "plastic", 2)                     # cartridge port at the front
    B.edge(0.75, 0.98, 0.5)
    B.block(0.88, 0.4, 0.1, 0.4, 4, "plastic", 2)                     # side expansion port


def bbcb(ic):
    B = Board(ic, 2, 104, 104, 50, "pcbg")
    B.chips(0.04, 0.2, 12, 5, wu=0.05, gu=0.03, dv=0.07, gv=0.05)
    for i in range(7):                                               # connectors along the front edge
        B.block(0.05 + i * 0.13, 0.0, 0.09, 0.08, 4, "plastic", 2)


def xl800(ic):
    B = Board(ic, 4, 100, 100, 44, "pcbg")
    B.block(0.2, 0.78, 0.4, 0.12, 4, "plastic", 2)                    # cartridge slot
    B.chips(0.08, 0.12, 5, 2, wu=0.1, gu=0.05)
    B.can(0.66, 0.15, 0.3, 0.5, 6, "alu")


def st520(ic):
    B = Board(ic, 2, 102, 104, 48, "pcbg")
    B.can(0.05, 0.1, 0.62, 0.76, 6)
    B.chips(0.72, 0.12, 3, 4, wu=0.07)
    B.block(0.75, 0.84, 0.2, 0.1, 4, "plastic", 2)


def st1040(ic):
    B = Board(ic, 2, 102, 104, 48, "pcbg")
    B.can(0.05, 0.1, 0.55, 0.76, 6)
    B.can(0.66, 0.12, 0.3, 0.7, 14, "alu")                             # the built-in power supply


def amiga1000(ic):
    B = Board(ic, 2, 102, 104, 48, "pcbg")
    B.block(0.06, 0.15, 0.16, 0.24, 3, "plastic", 3)                   # Agnus
    B.chips(0.3, 0.12, 2, 2, wu=0.16, gu=0.04, dv=0.08)
    board2 = Board(ic, 34, 76, 64, 24, "pcbg")                         # the daughterboard
    board2.can(0.05, 0.1, 0.9, 0.8, 4)


def a500(ic):
    B = Board(ic, 2, 104, 104, 50, "pcbg")
    B.block(0.08, 0.2, 0.18, 0.28, 3, "plastic", 3)                    # the big square video chip
    B.chips(0.32, 0.15, 4, 3, wu=0.1, gu=0.04)
    B.block(0.05, 0.75, 0.5, 0.1, 4, "plastic", 2)                     # trapdoor slot
    B.can(0.65, 0.5, 0.3, 0.4, 5)


def a1200(ic):
    B = Board(ic, 2, 104, 104, 50, "pcbg")
    for u, v in ((0.08, 0.2), (0.3, 0.2), (0.52, 0.2)):
        B.block(u, v, 0.16, 0.22, 2, "plastic", 3)
    B.block(0.9, 0.1, 0.08, 0.7, 5, "alu", 3)                          # card slot on the side
    B.block(0.1, 0.72, 0.6, 0.08, 3, "plastic", 2)                     # trapdoor connector
    B.block(0.6, 0.55, 0.2, 0.06, 4, "plastic", 2)                     # drive header


def mac128(ic):
    B = Board(ic, 2, 98, 108, 30, "pcbg")
    B.block(0.1, 0.25, 0.32, 0.3, 3, "ivory", 4)                       # the 64-pin CPU
    B.chips(0.5, 0.15, 6, 3, wu=0.05, gu=0.03, dv=0.12, gv=0.1)
    B.edge(0.0, 0.3)


def macplus(ic):
    B = Board(ic, 2, 100, 104, 40, "pcbg")
    B.block(0.08, 0.15, 0.3, 0.22, 3, "ivory", 4)
    B.simm(0.48, 0.15, 0.4, 4, gap=0.12)
    B.block(0.1, 0.85, 0.25, 0.1, 4, "plastic", 2)                     # drive port


def mac2(ic):
    B = Board(ic, 2, 104, 104, 50, "pcbg")
    B.slots(0.4, 0.4, 6, 0.55, gap=0.1, m="ivoryslot", base=3)
    B.simm(0.05, 0.1, 0.3, 8, gap=0.04)


def lisa(ic):
    B = Board(ic, 6, 104, 96, 44, "plastic")
    B.slots(0.15, 0.1, 4, 0.8, gap=0.2, m="plastic")
    for i in range(4):
        B.card(0.15 + i * 0.2, 0.1, 0.8, 26 - (i % 2) * 4, "pcbg")


def a310(ic):
    B = Board(ic, 2, 102, 104, 46, "pcbg")
    for i in range(4):
        B.block(0.06 + i * 0.22, 0.4, 0.16, 0.24, 3, "plastic", 3)
    B.chips(0.06, 0.1, 10, 1, wu=0.06, gu=0.03)
    B.slots(0.06, 0.78, 1, 0.16, m="plastic")


def ibm5150(ic):
    B = Board(ic, 2, 104, 104, 50, "pcbg")
    B.chips(0.04, 0.08, 9, 4, wu=0.045, gu=0.02, dv=0.06, gv=0.04)
    B.slots(0.62, 0.35, 5, 0.6, gap=0.075)
    B.dipsw(0.62, 0.12, "pblue")
    B.dipsw(0.75, 0.12, "pred")


def ibm5160(ic):
    B = Board(ic, 2, 104, 104, 50, "pcbg")
    B.chips(0.04, 0.08, 9, 4, wu=0.045, gu=0.02, dv=0.06, gv=0.04)
    B.slots(0.5, 0.35, 8, 0.6, gap=0.06)
    B.dipsw(0.62, 0.12, "pblue")


def ibmat(ic):
    B = Board(ic, 2, 106, 106, 52, "pcbg")
    B.chips(0.04, 0.08, 9, 2, wu=0.045, gu=0.02)
    B.slots(0.36, 0.55, 8, 0.4, gap=0.075, ext=0.16)
    B.cap(0.1, 0.6, 5, 8, "pblue")                                     # the battery


def deskpro86(ic):
    B = Board(ic, 2, 104, 104, 50, "pcbg")
    B.chips(0.05, 0.1, 8, 3, wu=0.05, gu=0.025)
    B.slots(0.4, 0.5, 7, 0.45, gap=0.08)


def deskpro(ic):
    B = Board(ic, 2, 104, 104, 50, "pcbg")
    B.chips(0.05, 0.1, 6, 2, wu=0.06, gu=0.03)
    B.slots(0.4, 0.45, 7, 0.45, gap=0.08, ext=0.15)
    B.card(0.1, 0.4, 0.5, 20, "pcbg")                                  # the 32-bit memory card


def deskpro386s(ic):
    B = Board(ic, 2, 104, 104, 48, "pcbg")
    B.block(0.08, 0.2, 0.14, 0.2, 2, "plastic", 3)                     # the 386SX flat pack
    B.chips(0.3, 0.1, 6, 3, wu=0.05, gu=0.03)
    B.slots(0.5, 0.5, 6, 0.45, gap=0.08, ext=0.15)


def deskpro486(ic):
    B = Board(ic, 2, 104, 104, 50, "pcbg")
    B.block(0.08, 0.15, 0.2, 0.25, 4, "ivory", 4)                      # the 486 in its socket
    B.slots(0.4, 0.4, 7, 0.55, gap=0.08, m="brownp", base=3)           # EISA, taller and brown


def portable(ic):
    B = Board(ic, 2, 104, 104, 48, "pcbg")
    B.chips(0.05, 0.1, 8, 3, wu=0.05, gu=0.025)
    B.slots(0.5, 0.45, 5, 0.5, gap=0.09)
    B.card(0.5, 0.45, 0.5, 24, "pcbg")
    B.card(0.59, 0.45, 0.5, 20, "pcbg")


def pcjr(ic):
    B = Board(ic, 2, 102, 104, 48, "pcbg")
    B.chips(0.3, 0.3, 6, 3, wu=0.06, gu=0.03)
    B.block(0.06, 0.0, 0.28, 0.1, 5, "plastic", 2)                     # two cartridge slots
    B.block(0.4, 0.0, 0.28, 0.1, 5, "plastic", 2)
    B.slots(0.8, 0.4, 2, 0.5, gap=0.08)


def tandy1000(ic):
    B = Board(ic, 2, 102, 104, 48, "pcbg")
    B.chips(0.05, 0.25, 8, 3, wu=0.05, gu=0.03)
    B.slots(0.72, 0.4, 3, 0.5, gap=0.08)
    for u in (0.08, 0.2):                                              # joystick ports
        x, y = B.at(u, 0.0)
        ellipse(ic, x + 4, y - 2, 4, 2.5, "plastic", 2)


def turbopc(ic):
    B = Board(ic, 2, 104, 104, 50, "pcbg")
    B.chips(0.04, 0.08, 9, 4, wu=0.045, gu=0.02, dv=0.06, gv=0.04)
    B.slots(0.5, 0.35, 8, 0.6, gap=0.06)
    B.block(0.88, 0.05, 0.06, 0.05, 3, "paddle_r", 3)                   # the turbo switch header


def pc1512(ic):
    B = Board(ic, 2, 102, 104, 48, "pcbg")
    B.chips(0.05, 0.1, 8, 4, wu=0.05, gu=0.03, dv=0.06, gv=0.04)
    B.slots(0.72, 0.4, 3, 0.5, gap=0.08)
    x, y = B.at(0.82, 0.0)
    ellipse(ic, x + 4, y - 2, 4, 2.5, "plastic", 2)                     # the mouse port


def pc9801(ic):
    B = Board(ic, 2, 104, 104, 50, "pcbg")
    B.chips(0.05, 0.1, 8, 3, wu=0.05, gu=0.03)
    B.slots(0.45, 0.45, 4, 0.5, gap=0.11, m="ivoryslot", base=3)


def ps2m30(ic):
    B = Board(ic, 10, 98, 88, 40, "pcbg")
    B.chips(0.08, 0.12, 6, 2, wu=0.07, gu=0.04)
    B.block(0.7, 0.3, 0.05, 0.6, 18, "pcbg", 2)                          # the slot riser
    B.block(0.7, 0.3, 0.05, 0.08, 18, "plastic", 2)


def ps2m50(ic):
    B = Board(ic, 6, 100, 96, 44, "pcbg")
    B.chips(0.06, 0.12, 6, 2, wu=0.07, gu=0.04)
    x, y = B.at(0.55, 0.2)
    box3(ic, x, y, 3, 34, 26, "pcbg", 2)                                 # the riser card
    for i in range(4):
        box3(ic, x - 10, y - 6 - i * 8, 10, 3, 24, "plastic", 1)       # short dark slots on it


def neat(ic):
    B = Board(ic, 2, 104, 104, 50, "pcbg")
    for i in range(4):
        B.block(0.05 + (i % 2) * 0.16, 0.12 + (i // 2) * 0.22, 0.12, 0.17, 3, "plastic", 3)
    B.slots(0.42, 0.45, 8, 0.5, gap=0.07, ext=0.12)


def cpc464(ic):
    B = Board(ic, 2, 102, 64, 46, "pcbg")
    B.chips(0.08, 0.12, 3, 4, wu=0.2, gu=0.06)
    box3(ic, 72, 104, 50, 14, 40, "plastic", 2)                           # the cassette deck
    for k in range(12, 30):
        for xx in range(80 + k, 112 + k):
            ic.put(xx, 104 - 14 - k, "glassb", 2 if (xx + k) % 5 else 1)
    ellipse(ic, 88 + 20, 104 - 14 - 21, 4, 2.5, "plastic", 1)
    ellipse(ic, 104 + 20, 104 - 14 - 21, 4, 2.5, "plastic", 1)


def vlb(ic):
    B = Board(ic, 2, 104, 104, 50, "pcbg")
    B.block(0.06, 0.1, 0.2, 0.25, 4, "white", 3)                          # the CPU socket
    B.chips(0.32, 0.12, 4, 2, wu=0.05, gu=0.02)                           # cache chips
    B.slots(0.45, 0.6, 7, 0.35, gap=0.075)
    for i in range(3):
        B.block(0.45 + i * 0.075, 0.3, 0.03, 0.25, 3, "brownp", 3)         # VL-Bus extensions in line


def gw4dx2(ic):
    vlb(ic)
    B = Board.__new__(Board)
    B.ic, B.x0, B.y0, B.w, B.d, B.h, B.ramp = ic, 2, 104, 104, 50, 3, "pcbg"
    B.card(0.45, 0.3, 0.65, 24, "pcbg")


def b420tx(ic):
    B = Board(ic, 2, 104, 104, 50, "pcbg")
    B.block(0.06, 0.1, 0.2, 0.25, 4, "white", 3)
    B.slots(0.4, 0.5, 3, 0.45, gap=0.08, m="white", base=3)              # the first PCI slots
    B.slots(0.64, 0.5, 4, 0.45, gap=0.08)


ICONS = {f"bench/{k}": make(v) for k, v in {
    "b-altair": altair, "b-altair680": altair680, "b-imsai": imsai,
    "b-orchard1": orchard1, "b-orchard2": orchard2, "b-orchard2p": orchard2p,
    "b-orchard2e": orchard2e, "b-iigs": iigs, "b-pet": pet, "b-vic20": vic20,
    "b-c64": c64, "b-c128": c128, "b-trs80": trs80, "b-trs80m3": trs80m3,
    "b-coco": coco, "b-zx81": zx81, "b-zxspectrum": zxspectrum, "b-ti994": ti994,
    "b-ti994a": ti994a, "b-bbcb": bbcb, "b-800xl": xl800, "b-520st": st520,
    "b-1040st": st1040, "b-amiga1000": amiga1000, "b-a500": a500, "b-a1200": a1200,
    "b-mac128": mac128, "b-macplus": macplus, "b-mac2": mac2, "b-lisa": lisa,
    "b-a310": a310, "b-5150": ibm5150, "b-5160": ibm5160, "b-at": ibmat,
    "b-deskpro86": deskpro86, "b-deskpro": deskpro, "b-deskpro386s": deskpro386s,
    "b-deskpro486": deskpro486, "b-portable": portable, "b-pcjr": pcjr,
    "b-tandy1000": tandy1000, "b-turbopc": turbopc, "b-pc1512": pc1512,
    "b-pc9801": pc9801, "b-ps2m30": ps2m30, "b-ps2m50": ps2m50, "b-neat": neat,
    "b-cpc464": cpc464, "b-vlb": vlb, "b-4dx2": gw4dx2, "b-420tx": b420tx,
}.items()}


def main(root, only=None):
    for name, fn in ICONS.items():
        if only and name not in only:
            continue
        save_small(cap_colours(fn()), os.path.join(root, f"{name}.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "icons"))
