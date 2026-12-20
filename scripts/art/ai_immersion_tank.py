"""2022 Immersion Tank prop for 4F AI WING (cluster), v5 SotN room kit.

Deterministic flat straight-on front elevation (zero 3/4, zero isometric) built
on scripts/art/hq_rooms_v5.py and scripts/art/ai_wing.py: same stepped Bayer
lighting, selective color-tinted outlines, binary alpha, and compact 3 px floor
contact shadow.

Placed in the open floor slot between the researcher (x=143..162) and Bay b4
(x=197..226), anchored at x=165, y=129 (30x38 static / 180x38 6-frame strip),
seated on FL-1=163 with shadow y=164..166 (strictly inside rows 76..167).

Usage: python3 ai_immersion_tank.py --install <repo>
"""
import os
import sys
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hq_rooms_v5 as v5  # noqa: E402
import ai_wing as aiw  # noqa: E402

FL = v5.FL  # 164

ANCHOR_X = 166   # local x=0 -> room x=166; with 1px outline: x=165..194
ANCHOR_Y = 130   # local y=0 -> room y=130; with 1px top outline: y=129, feet on y=163 (FL-1)

# 6 frames (frame 0 = static still), 72-tick sequence (3x roomLoop("ai")=24).
# At 70 ms/tick: 30 ticks on frame 0 = 2.10 s hold, then 2 subtle bubble/LED cycles.
NUM_FRAMES = 6
SEQ = (
    [0] * 30
    + [1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 0, 0, 0]
    + [1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0]
)
assert len(SEQ) == 72

# Dielectric fluid, submerged server blades, and pump LED ramps harmonized with v5 SotN
# (no #000000, no #FFFFFF).
R_EXTRA = {
    "fluid": [
        (10, 22, 30),    # 0: deep bath shadow / dark headspace
        (16, 40, 50),    # 1: lower dielectric bath
        (26, 68, 80),    # 2: mid dielectric bath
        (42, 108, 120),  # 3: upper lit dielectric bath
        (80, 158, 166),  # 4: crisp meniscus / soft bubble halo
        (146, 214, 214), # 5: bright dielectric bubble & meniscus glint
    ],
    "blade": [
        (18, 26, 38),    # 0: deep submerged steel shadow
        (32, 46, 62),    # 1: submerged blade right face (lower)
        (48, 68, 86),    # 2: submerged blade right face (upper) / left face (lower)
        (76, 104, 122),  # 3: submerged blade lit left edge
        (118, 148, 162), # 4: blade top shoulder rim under meniscus
    ],
    "led_g": [
        (18, 46, 32),    # 0: dim green
        (48, 152, 86),   # 1: steady running green
        (124, 232, 144), # 2: subtle pump-cycle pulse bright green
    ],
}


def _register_ramps():
    for k, val in R_EXTRA.items():
        v5.R[k] = val


def build_tank_cells(frame=0):
    """Build local-coordinate Cells for the 2022 immersion cooling tank.

    Flat straight-on front elevation (zero 3/4, zero isometric).
    Local coords: x in [0, 27], y in [0, 33] (feet on y=33 -> room y=163 = FL-1).
    """
    _register_ramps()
    c = v5.Cells()

    # 1. Main brushed dark-steel tank housing (x=0..27, y=2..30)
    c.box(0, 2, 28, 31, "steel", face=2, bevel=True)

    # 2. Clamshell top lid with crisp specular rail & twin safety latches (y=0..3)
    for x in range(1, 27):
        c.put(x, 0, "steel", 4 if x < 24 else 3)
        c.put(x, 1, "steel", 3 if x < 22 else 2)
        c.put(x, 2, "steel", 2 if x < 22 else 1)
    c.put(0, 1, "steel", 3)
    c.put(27, 1, "steel", 1)
    for hx in (5, 17):
        c.put(hx, 1, "steel", 5)
        c.put(hx + 1, 1, "steel", 4)
        c.put(hx + 2, 1, "steel", 4)
        c.put(hx, 2, "panel", 1, True)
        c.put(hx + 1, 2, "panel", 1, True)
        c.put(hx + 2, 2, "panel", 1, True)
    for x in range(1, 27):
        c.put(x, 3, "ink", 1, True)

    # 3. Clean teal-steel collar band under lid (y=4) echoing 4F AI Wing dado
    for x in range(1, 27):
        st = 3 if x < 16 else 2
        if x in (1, 2):
            st = 4
        c.put(x, 4, "teal", st)
    for ry in (6, 22, 29):
        c.put(1, ry, "steel", 4)
        c.put(26, ry, "steel", 1)

    # 4. Recessed lower pump / plinth bay (x=1..26, y=24..30)
    c.box(1, 24, 27, 31, "panel", face=2, bevel=True)
    for ly in (26, 28):
        for x in range(3, 19):
            c.put(x, ly, "ink", 1, True)
            c.put(x, ly + 1, "steel", 3 if x < 11 else 2)
    for fx0, fx1 in ((2, 6), (22, 26)):
        for y in range(31, 34):
            for x in range(fx0, fx1):
                st = 3 if x == fx0 else (1 if x == fx1 - 1 else 2)
                if y == 33:
                    st = 1
                c.put(x, y, "steel", st)
    for x in range(6, 22):
        c.put(x, 31, "ink", 1, True)

    # 5. Right-side CDU coolant manifold & pump module (x=21..26, y=6..23)
    c.rect(21, 6, 27, 23, "panel", 1)
    for y in range(7, 22):
        c.put(22, y, "navy", 4 if y % 4 == 0 else 3)
        c.put(23, y, "navy", 2 if y % 4 else 1)
        c.put(24, y, "copper", 4 if y % 4 == 0 else 3)
        c.put(25, y, "rust", 2 if y % 4 else 1)
    for uy in (8, 15, 20):
        for x in range(22, 26):
            c.put(x, uy, "yellow", 3 if x in (22, 24) else 2)
    c.rect(20, 25, 26, 30, "panel", 1)
    c.put(21, 26, "steel", 3)
    c.put(22, 26, "steel", 2)
    led_step = 2 if frame in (2, 3, 4) else 1
    c.put(24, 26, "led_g", led_step, True)
    c.put(24, 28, "amber", 2, True)

    # 6. Front Armored Viewing Window (frame x=2..20, y=5..23; glass x=3..19, y=6..22)
    for x in range(2, 21):
        c.put(x, 5, "steel", 1)
        c.put(x, 23, "steel", 4)
    for y in range(5, 24):
        c.put(2, y, "steel", 1)
        c.put(20, y, "steel", 4)

    for y in (6, 7):
        for x in range(3, 20):
            c.put(x, y, "fluid", 0, True)

    for y in range(8, 23):
        for x in range(3, 20):
            if y == 8:
                st = 4 if (x % 4 != 3) else 3
            elif y <= 11:
                st = 3
            elif y == 12:
                st = 3 if (x % 2 == 0) else 2
            elif y <= 16:
                st = 2
            elif y == 17:
                st = 2 if (x % 2 == 1) else 1
            elif y <= 20:
                st = 1
            else:
                st = 0 if (x + y) % 2 == 0 else 1
            c.put(x, y, "fluid", st, True)

    # 7. Five vertical submerged server blades (y=9..21)
    for idx, bx in enumerate((4, 7, 10, 13, 16)):
        c.put(bx, 7, "steel", 3, True)
        c.put(bx + 1, 7, "steel", 2, True)
        for y in range(9, 22):
            if y == 9:
                c.put(bx, y, "blade", 4, True)
                c.put(bx + 1, y, "blade", 3, True)
            elif y <= 15:
                c.put(bx, y, "blade", 3, True)
                c.put(bx + 1, y, "blade", 2, True)
            else:
                c.put(bx, y, "blade", 2, True)
                c.put(bx + 1, y, "blade", 1, True)
        if idx in (0, 2, 4):
            c.put(bx, 11, "fluid", 4, True)

    c.put(3, 6, "fluid", 3, True)
    c.put(4, 6, "fluid", 2, True)
    c.put(3, 7, "fluid", 2, True)

    # 8. Animated interior dielectric micro-bubbles & meniscus shimmer (frames 1..5)
    if frame > 0:
        bubbles = [
            (6, 19, 2, 5),
            (9, 15, 2, 5),
            (12, 20, 2, 4),
            (15, 17, 2, 5),
            (18, 13, 1, 4),
        ]
        for bx, y_start, dy, bstep in bubbles:
            by = y_start - (frame - 1) * dy
            if 9 <= by <= 21:
                c.put(bx, by, "fluid", bstep, True)
                if by + 1 <= 21:
                    c.put(bx, by + 1, "fluid", 3, True)
            elif by == 8:
                c.put(bx, 8, "fluid", 5, True)

        shimmer_xs = [[], [6, 14], [9, 16], [12, 18], [7, 15], [10, 13]][frame]
        for sx in shimmer_xs:
            c.put(sx, 8, "fluid", 5, True)

    c.outline(top_step=1)
    return c


def render_prop_frames(shell_path):
    """Render static frame 0 and 6-frame horizontal strip in exact 4F AI Wing lighting."""
    _register_ramps()
    shell_im = Image.open(shell_path).convert("RGBA")
    lv = aiw.light().build()

    placed_frames = []
    for f in range(NUM_FRAMES):
        local = build_tank_cells(frame=f)
        room_cells = v5.place(None, local, ANCHOR_X, ANCHOR_Y)
        room_cells.drop_shadow(FL, length=3, dx=1)
        placed_frames.append(room_cells)

    x0, y0, x1, y1 = placed_frames[0].bounds()
    for pf in placed_frames[1:]:
        assert pf.bounds() == (x0, y0, x1, y1), f"Frame bounds shifted: {pf.bounds()}"

    fw, fh = x1 - x0, y1 - y0
    frame_imgs = [v5.render(pf, lv, base=shell_im).crop((x0, y0, x1, y1)) for pf in placed_frames]

    static_im = frame_imgs[0].copy()
    strip_im = Image.new("RGBA", (fw * NUM_FRAMES, fh), (0, 0, 0, 0))
    for i, fim in enumerate(frame_imgs):
        strip_im.paste(fim, (i * fw, 0))

    return static_im, strip_im, (x0, y0, fw, fh)


def layer_records(box=(165, 129, 30, 38)):
    """Layer entries for src/lib/aiWingLayers.js (placed before researcher)."""
    x, y, w, h = box
    tiers = [0, 1, 2, 3, 4]
    return [
        {"file": "ai/immersion-tank.png", "x": x, "y": y, "w": w, "h": h, "tiers": tiers,
         "state": {"immersion": 1, "led": "off"}},
        {"file": "ai/immersion-tank-strip.png", "x": x, "y": y, "w": w, "h": h, "tiers": tiers,
         "state": {"immersion": 1, "led": "green"}, "frames": NUM_FRAMES, "seq": list(SEQ)},
        {"file": "ai/immersion-tank-strip.png", "x": x, "y": y, "w": w, "h": h, "tiers": tiers,
         "state": {"immersion": 1, "led": "amber"}, "frames": NUM_FRAMES, "seq": list(SEQ)},
    ]


def install(repo):
    ai_dir = os.path.join(repo, "public", "rooms", "hq", "v5", "ai")
    shell_path = os.path.join(ai_dir, "shell.png")
    static_im, strip_im, box = render_prop_frames(shell_path)
    static_im.save(os.path.join(ai_dir, "immersion-tank.png"))
    strip_im.save(os.path.join(ai_dir, "immersion-tank-strip.png"))
    return layer_records(box)


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--install":
        recs = install(sys.argv[2])
        print("installed immersion tank:", [(r["file"], r["x"], r["y"], r["w"], r["h"]) for r in recs])
    else:
        print("Usage: python3 ai_immersion_tank.py --install <repo>")
        sys.exit(1)
