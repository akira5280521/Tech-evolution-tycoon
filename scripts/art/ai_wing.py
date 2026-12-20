"""4F AI WING (the cluster), v5 SotN room kit (owner approved Dec 18, 2026).

Built on scripts/art/hq_rooms_v5.py: same palette ramps, stepped Bayer light,
selective outlines, 360x200 shell plus prop layers inside the phone crop
(rows 76-167), frame 0 of every strip = the still.

The room is the 4F machine room's sister wing: same block wall and raised
floor, with a yellow fibre runway overhead, a wall dashboard (training loss
curve) and a researcher. Three families of hardware, picked by the newest
card installed (real look of each period, no logos or text):
  pcie - 2016-2023 PCIe cards only (1080, 3060, 3090, 4090): a deep-learning
         tower with a glass side on the desk, then racks of 4U boxes whose
         fronts show the cards' blower exhausts;
  sxm  - P100, V100, A100, H100 (2016-2023): 8-GPU baseboard nodes behind a
         honeycomb mesh bezel, a top-of-rack InfiniBand switch;
  nvl  - B200 (2024): liquid-cooled racks of thin compute trays with a
         switch-tray band, blue/red coolant manifolds and hoses.
Mixed consumer and data-centre cards: the newest data-centre card picks
(owner, Dec 18, 2026). Density tiers by cards installed: 0 none, 1 = 1-3,
2 = 4-7, 3 = 8-15, 4 = 16+ (desk 1, desk 2, mid bays, every bay, as on 4F).
Lamps: green running, amber power/cooling short (4F rule), dark idle.
The room logic is lib/hqFill.js (room "ai"); the layer table is generated.

Usage: python3 ai_wing.py [outdir]          previews (states/*.png)
       python3 ai_wing.py --install <repo>  public/rooms/hq/v5/ai/ and
                                            src/lib/aiWingLayers.js
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hq_rooms_v5 as v5  # noqa: E402
from hq_rooms_v5 import Cells, Light, R, W, H, FL, CROP, h32, thick, figure, lamps, screen  # noqa: E402

BAYS = {"b1": 22, "b2": 60, "b3": 98, "b4": 196, "b5": 234, "b6": 272}
MID, HIGH = ("b2", "b4", "b5"), ("b1", "b3", "b6")
DESK = (300, 352)          # desk top at y 140
DASH = (126, 86, 178, 114)  # wall dashboard: x0, y0, x1, y1


# ---------------------------------------------------------------- shell
def shell():
    c = Cells()
    for y in range(0, FL):                      # painted block wall (4F's)
        row = y // 8
        off = 8 if row % 2 else 0
        for x in range(W):
            lx, ly = (x + off) % 16, y % 8
            if ly == 7 or lx == 15:
                c.put(x, y, "block", 2)
                continue
            s = 3 + (1 if ly == 0 else 0) - (1 if ly == 6 else 0)
            if h32(x // 3, y, 77) < 0.04:
                s -= 1
            c.put(x, y, "block", s)
    for x in range(W):                          # ceiling and the steel tray
        for y in range(0, 12):
            c.put(x, y, "steel", 2 if y < 9 else 1)
        c.put(x, 4, "steel", 3)
        if x % 30 == 10:                        # runway hangers
            for y in range(12, 74):
                c.put(x, y, "steel", 2)
    # yellow fibre runway: a U channel seen from the front, lit lip on top
    for x in range(0, W):
        c.put(x, 74, "yellow", 4)
        c.put(x, 75, "yellow", 3)
        c.put(x, 76, "yellow", 2 if x % 2 else 3)
        c.put(x, 77, "yellow", 1)
        if x % 40 == 24:                        # joint brackets
            for y in range(74, 78):
                c.put(x, y, "steel", 4 if y == 74 else 2)
    # linear LED fixtures (cool white tubes in a steel housing)
    for lx in (80, 244):
        for x in range(lx - 14, lx + 15):
            c.put(x, 64, "steel", 3, True)
            c.put(x, 65, "paper", 3 if abs(x - lx) < 12 else 2, True)
            c.put(x, 66, "steel", 1, True)
        for y in (62, 63):
            c.put(lx - 12, y, "ink", 2, True)
            c.put(lx + 12, y, "ink", 2, True)
    # wall dashboard: dark bezel, glass off (the screen layer lights it)
    x0, y0, x1, y1 = DASH
    for y in range(y0, y1):
        for x in range(x0, x1):
            edge = y in (y0, y1 - 1) or x in (x0, x1 - 1)
            if edge:
                c.put(x, y, "panel", 3 if (y == y0 or x == x0) else 1)
            elif y in (y0 + 1, y1 - 2) or x in (x0 + 1, x1 - 2):
                c.put(x, y, "ink", 1, True)
            else:
                c.put(x, y, "glass", 1 if (x + y) % 4 else 2, True)
    for x in (x0 + 18, x1 - 19):                # wall mount arms
        c.put(x, y0 - 1, "steel", 3)
        c.put(x, y0 - 2, "steel", 2)
    # cooling unit on the left wall (CRAH): louvred cabinet
    for y in range(96, FL - 2):
        for x in range(2, 18):
            fr = x in (2, 17) or y == 96
            if fr:
                st = 5 if (x == 2 or y == 96) else 1
            elif y < 126:
                st = 4 if (y - 97) % 3 == 0 else (2 if (y - 97) % 3 == 1 else 1)
            else:
                st = 3 if x < 6 else 2
            c.put(x, y, "steel", st)
    for y in range(130, 156, 6):
        c.put(15, y, "ink", 2, True)
    # door by the desk (as on 4F)
    for y in range(96, FL):
        for x in range(354, 360):
            fr = x == 354 or y == 96
            c.put(x, y, "panel", 4 if fr else 2)
    # dado: teal on 4F; here the same teal band for the sister wing
    for x in range(W):
        if x < 19:
            continue
        c.put(x, 138, "teal", 4)
        c.put(x, 139, "teal", 3)
        for y in range(140, 143):
            c.put(x, y, "teal", 2)
        c.put(x, 143, "teal", 1)
    # raised floor with perforated tiles in front of the bays (cold aisle)
    for x in range(W):
        c.put(x, FL - 2, "steel", 4)
        c.put(x, FL - 1, "steel", 2)
    for y in range(FL, H):
        for x in range(W):
            tx, ty = x % 20, (y - FL) % 12
            st = 3
            if tx == 0 or ty == 0:
                st = 1
            elif tx == 1 or ty == 1:
                st = 4
            if any(bx - 4 <= x < bx + 34 for bx in BAYS.values()) and y < FL + 12 and (x + y) % 3 == 0 and 2 < tx < 18 and ty > 2:
                st = 1
            c.put(x, y, "floor", st)
    for bx in BAYS.values():
        for x in range(bx - 2, bx + 32):
            c.put(x, FL - 2, "steel", 3)
    x0, x1 = DESK                                # researcher's desk
    for x in range(x0, x1):
        c.put(x, 140, "wood", 5)
        c.put(x, 141, "wood", 3)
        c.put(x, 142, "wood", 2)
        c.put(x, 143, "wood", 1)
    for lx in (x0 + 1, x1 - 4):
        for y in range(144, FL - 2):
            for x in range(lx, lx + 3):
                c.put(x, y, "steel", 3 if x == lx else 1)
    return c


def light():
    L = Light(ambient=-0.02)
    L.cone(80, 70, 66, 100, 1.0)
    L.cone(244, 70, 66, 100, 1.0)
    return L


# ---------------------------------------------------------------- units
SIZE = {"dlbox": (16, 26), "monitor": (24, 18), "node": (26, 10),
        "pcierack": (22, 56), "sxmrack": (22, 56), "nvlrack": (26, 58)}


def mesh(c, x0, y0, x1, y1, face=3):
    """Honeycomb bezel: offset rows of dark cells with lit rims."""
    for y in range(y0, y1):
        for x in range(x0, x1):
            r = (y - y0) % 3
            off = 1 if ((y - y0) // 3) % 2 else 0
            hole = r == 1 and (x - x0 + off) % 3 != 0
            if hole:
                c.put(x, y, "ink", 1, True)
            else:
                c.put(x, y, "steel", face + (1 if r == 0 and x < (x0 + x1) // 2 else 0))


def rack_frame(c, w, h):
    for y in range(h):
        for x in (0, 1, w - 2, w - 1):
            c.put(x, y, "panel", 3 if x in (0, w - 2) else 1)
    for x in range(w):
        c.put(x, 0, "panel", 4)
        c.put(x, 1, "panel", 2)
        c.put(x, h - 1, "panel", 1)
    for x in range(2, w - 2, 3):
        c.put(x, 1, "ink", 1, True)             # roof vents


def ai_unit(kind, mode="off", frame=0, fill=1.0):
    """mode off: base sprite; green / amber: lamp and screen pixels only.
    frame (0 = still): green 1-3 chase lamps, amber 1 is the dim pulse."""
    c = Cells()
    base = mode == "off"
    pts, scr = [], None
    w, h = SIZE[kind]
    if kind == "dlbox":                        # 2016 deep-learning tower
        if base:
            c.box(0, 0, w, h, "trou", 2)
            for y in range(3, h - 3):           # tempered glass side
                for x in range(2, w - 3):
                    c.put(x, y, "glass", 1 if (x + y) % 5 else 2)
            for i, y in enumerate((8, 14)):     # two cards, shroud and fan hub
                for x in range(3, w - 4):
                    c.put(x, y, "steel", 4 if i == 0 else 3)
                    c.put(x, y + 1, "steel", 2)
                    c.put(x, y + 2, "ink", 1, True)
                c.put(6, y + 1, "steel", 5)
                c.put(10, y + 1, "steel", 5)
            for y in range(4, 7):
                c.put(4, y, "copper", 3)        # CPU cooler pipe
            c.rect(w - 2, 2, w - 1, h - 2, "trou", 3)
        pts = [(w - 2, 3)]
    elif kind == "monitor":                    # monitor + keyboard on the desk
        if base:
            c.box(0, 0, w, 14, "trou", 2)
            c.rect(10, 14, 14, 16, "steel", 2)
            c.rect(6, 16, 18, 17, "steel", 3)
            for x in range(-6, 8):              # keyboard in front, left
                c.put(x, 17, "trou", 3 if x % 2 else 2)
        scr = (2, 2, w - 4, 10)
    elif kind == "node":                       # 8-GPU baseboard node, 3U
        if base:
            c.box(0, 0, w, h, "steel", 2)
            mesh(c, 2, 2, w - 9, h - 2, 2)
            c.rect(w - 8, 2, w - 2, h - 2, "panel", 2)
            for y in range(3, h - 2, 3):
                c.put(w - 7, y, "steel", 4)     # drive caddies
        pts = [(w - 4, 4), (w - 4, 7)]
    elif kind in ("pcierack", "sxmrack", "nvlrack"):
        if base:
            rack_frame(c, w, h)
        if kind == "pcierack":                 # 4U boxes: card exhausts
            boxes = [(4 + i * 13, 12) for i in range(4)]
            if base:
                for y0, bh in boxes:
                    c.box(2, y0, w - 2, y0 + bh - 1, "trou", 2)
                    for i in range(6):          # blower exhaust slots
                        x = 4 + i * 2
                        for y in range(y0 + 2, y0 + bh - 3):
                            c.put(x, y, "ink", 1, True)
                    c.rect(w - 7, y0 + 2, w - 4, y0 + bh - 3, "trou", 3)   # PSUs
                c.rect(2, 56 - 4, w - 2, 55, "panel", 1)
            pts = [(w - 5, y0 + 2) for y0, _ in boxes] + [(w - 5, y0 + 4) for y0, _ in boxes[1::2]]
        elif kind == "sxmrack":                # ToR switch + 3 nodes (6U look)
            if base:
                c.box(2, 3, w - 2, 7, "panel", 2)   # InfiniBand switch
                for x in range(4, w - 4, 2):
                    c.put(x, 5, "ink", 1, True)
                for i in range(3):
                    y0 = 9 + i * 15
                    c.box(2, y0, w - 2, y0 + 14, "steel", 2)
                    mesh(c, 3, y0 + 1, w - 6, y0 + 13, 2)
                    c.rect(w - 6, y0 + 1, w - 3, y0 + 13, "panel", 2)
                c.rect(2, 54, w - 2, 55, "panel", 1)
            pts = [(x, 4) for x in range(5, w - 4, 4)] + [(w - 5, 11 + i * 15) for i in range(3)] + [(w - 5, 14 + i * 15) for i in range(3)]
        else:                                  # nvl: thin trays + manifolds
            tw = w - 6
            if base:
                for i in range(26):
                    y = 3 + i * 2
                    band = 11 <= i <= 14       # switch trays in the middle
                    for x in range(2, tw):
                        st = 1 if band else (3 if x < 6 else 2)
                        c.put(x, y, "panel" if band else "steel", st)
                        c.put(x, y + 1, "ink", 1, True)
                for y in range(3, 56):          # manifolds, blue supply, red return
                    c.put(tw, y, "navy", 4 if y % 4 else 3)
                    c.put(tw + 1, y, "navy", 2)
                    c.put(tw + 2, y, "rust", 3 if y % 4 else 2)
                    c.put(tw + 3, y, "rust", 1)
                for i in range(0, 26, 3):       # quick-disconnect hoses
                    y = 4 + i * 2
                    c.put(tw - 1, y, "navy", 3)
                    c.put(tw - 1, y + 1, "rust", 2)
            pts = [(3, 3 + i * 2) for i in range(26) if not 11 <= i <= 14 and i % 2 == 0] + [(4, 3 + i * 2) for i in (11, 12, 13, 14)]
    if not base:
        for x, y in pts:
            lit = mode == "amber" or h32(x, y, len(kind)) < 0.72
            if mode == "green" and frame and h32(x, y, frame, 99) < 0.3:
                lit = not lit
            color = "green" if mode == "green" else ("amber-dim" if frame else "amber")
            lamps(c, [(x, y)], lit, color)
        if scr:
            screen(c, *scr, True, mode, phase=frame if mode == "green" else 0)
        return c
    lamps(c, pts, False, "")
    if scr:
        screen(c, *scr, False, "")
    c.outline()
    return c


# ---------------------------------------------------------------- dashboard
# Training loss on the wall: a falling curve (green) that redraws as the run
# goes on; amber: the curve freezes with a warning band. Off: dark glass.
def loss_y(t, k):
    return 0.15 + 0.75 * math.exp(-3.2 * t) + 0.04 * math.sin(t * 23 + k * 1.7)


def dashboard(mode, frame=0):
    c = Cells()
    x0, y0, x1, y1 = DASH
    ix0, iy0, ix1, iy1 = x0 + 3, y0 + 3, x1 - 3, y1 - 3
    gw, gh = ix1 - ix0, iy1 - iy0
    if mode == "off":
        return c
    ramp = "phos" if mode == "green" else "amber"
    for y in range(iy0, iy1):
        for x in range(ix0, ix1):
            st = 1 if ramp == "phos" else 0
            if (x - ix0) % 8 == 0 or (y - iy0) % 6 == 0:
                st += 1                          # grid
            c.put(x, y, ramp, st, True)
    span = gw if mode == "amber" else gw - 6 + 2 * frame
    prev = None
    for i in range(min(span, gw)):
        t = i / gw
        yy = iy0 + 2 + int((1 - loss_y(t, 0)) * (gh - 4))
        yy = max(iy0, min(iy1 - 1, yy))
        c.put(ix0 + i, yy, ramp, 4 if ramp == "phos" else 3, True)
        if prev is not None and abs(yy - prev) > 1:
            for y in range(min(yy, prev) + 1, max(yy, prev)):
                c.put(ix0 + i, y, ramp, 4 if ramp == "phos" else 3, True)
        prev = yy
    if mode == "green":                          # the newest point blinks on
        c.put(ix0 + min(span, gw) - 1, prev, ramp, 4, True)
    else:
        for x in range(ix0, ix1):                # warning band along the top
            c.put(x, iy0, "amber", 3 if frame == 0 else 1, True)
            c.put(x, iy0 + 1, "amber", 2 if frame == 0 else 1, True)
    return c


GREEN_SEQ = [0] * 6 + [1] * 6 + [2] * 6 + [3] * 6
AMBER_SEQ = [0] * 12 + [1] * 12


def layers():
    L = []

    def add(name, cells, x, y, family, tiers, state, note, frames=None, seq=None):
        e = {"name": name, "cells": cells, "x": x, "y": y, "tiers": tiers, "state": state, "note": note}
        if family:
            e["family"] = family
        if frames:
            e["frames"], e["seq"] = frames, seq
        L.append(e)

    fam = {
        "pcie": {"desk1": "dlbox", "desk2": "monitor", "mid": "pcierack", "high": "pcierack"},
        "sxm": {"desk1": "node", "desk2": "monitor", "mid": "sxmrack", "high": "sxmrack"},
        "nvl": {"desk1": "node", "desk2": "monitor", "mid": "nvlrack", "high": "nvlrack"},
    }
    for f, kinds in fam.items():
        slots = []
        k = kinds["desk1"]
        slots.append(("desk1", k, DESK[0] + 4, 140 - SIZE[k][1], [1, 2, 3, 4]))
        k = kinds["desk2"]
        slots.append(("desk2", k, DESK[0] + 29, 140 - SIZE[k][1] - 1, [2, 3, 4]))
        for b in MID:
            k = kinds["mid"]
            slots.append((b, k, BAYS[b] + (30 - SIZE[k][0]) // 2, FL - 2 - SIZE[k][1], [3, 4]))
        for b in HIGH:
            k = kinds["high"]
            slots.append((b, k, BAYS[b] + (30 - SIZE[k][0]) // 2, FL - 2 - SIZE[k][1], [4]))
        for slot, k, ax, ay, tiers in slots:
            base = ai_unit(k, "off")
            if slot.startswith("b"):
                base.drop_shadow(SIZE[k][1] + 2, 4)
            add(f"{f}-{slot}", base, ax, ay, f, tiers, {}, f"{k}, dark")
            add(f"{f}-{slot}-green", ai_unit(k, "green"), ax, ay, f, tiers, {"led": "green"}, f"{k}: running",
                frames=[ai_unit(k, "green", n) for n in range(4)], seq=GREEN_SEQ)
            add(f"{f}-{slot}-amber", ai_unit(k, "amber"), ax, ay, f, tiers, {"led": "amber"}, f"{k}: power or cooling short, pulsing",
                frames=[ai_unit(k, "amber", n) for n in range(2)], seq=AMBER_SEQ)
    # cluster interconnect: teal InfiniBand and yellow fibre drops to the bays
    for name, bays, tiers in (("cables-mid", MID, [3, 4]), ("cables-high", HIGH, [4])):
        c = Cells()
        for b in bays:
            xd = BAYS[b] + 13
            for y in range(78, FL - 58):
                c.put(xd, y, "yellow", 3 if y % 5 else 4)
                c.put(xd + 1, y, "teal", 4)
                c.put(xd + 2, y, "teal", 2)
        L.insert(0, {"name": name, "cells": c, "x": 0, "y": 0, "tiers": tiers, "state": {}, "note": "fibre and InfiniBand drops"})
    add("dash-green", dashboard("green"), 0, 0, None, [1, 2, 3, 4], {"led": "green"}, "loss curve, redrawing",
        frames=[dashboard("green", n) for n in range(4)], seq=GREEN_SEQ)
    add("dash-amber", dashboard("amber"), 0, 0, None, [1, 2, 3, 4], {"led": "amber"}, "loss curve frozen, warning band",
        frames=[dashboard("amber", n) for n in range(2)], seq=AMBER_SEQ)
    add("researcher", figure("tech", 1).drop_shadow(47, 5), 140, FL - 49, None, [0, 1, 2, 3, 4], {}, "researcher watching the run")
    return L


def shows(r, st):
    if "family" in r and r["family"] != st["family"]:
        return False
    if "tiers" in r and st["tier"] not in r["tiers"]:
        return False
    return all(st.get(k) == v for k, v in r.get("state", {}).items())


STATES = {
    "t0-empty": {"family": "sxm", "tier": 0, "led": "off"},
    "pcie-t1-green": {"family": "pcie", "tier": 1, "led": "green"},
    "pcie-t3-green": {"family": "pcie", "tier": 3, "led": "green"},
    "sxm-t2-green": {"family": "sxm", "tier": 2, "led": "green"},
    "sxm-t4-green": {"family": "sxm", "tier": 4, "led": "green"},
    "sxm-t4-off": {"family": "sxm", "tier": 4, "led": "off"},
    "sxm-t4-amber": {"family": "sxm", "tier": 4, "led": "amber"},
    "nvl-t4-green": {"family": "nvl", "tier": 4, "led": "green"},
}


def main(outdir):
    from PIL import Image
    recs = v5.export_room("ai", shell(), layers(), light(), outdir)
    os.makedirs(os.path.join(outdir, "states"), exist_ok=True)
    for name, st in STATES.items():
        im = v5.compose(outdir, "ai", recs, lambda r, st=st: shows(r, st))
        im.save(os.path.join(outdir, "states", f"{name}.png"))
    bad = [r["file"] for r in recs if "outside_crop_rows" in r]
    print("layers", len(recs), "outside crop:", bad)
    return recs


def install(repo, outdir="/tmp/ai-wing"):
    import json
    import shutil
    recs = main(outdir)
    bad = [r["file"] for r in recs if "outside_crop_rows" in r]
    assert not bad, f"layers outside the phone crop: {bad}"
    import ai_immersion_tank  # noqa: E402
    dst = os.path.join(repo, "public", "rooms", "hq", "v5", "ai")
    shutil.rmtree(dst, ignore_errors=True)
    shutil.copytree(os.path.join(outdir, "kit", "ai"), dst)
    imm_recs = ai_immersion_tank.install(repo)
    res_idx = next((i for i, r in enumerate(recs) if r["file"] == "ai/researcher.png"), len(recs))
    recs = recs[:res_idx] + imm_recs + recs[res_idx:]
    lines = ["// Generated by scripts/art/ai_wing.py (4F AI WING, the cluster; owner",
             "// approved Dec 18, 2026). Don't edit by hand: rerun the script.",
             "// One 360x200 shell plus prop layers at fixed x/y, drawn in this order.",
             "// Layers list their hardware family (pcie, sxm, nvl), density tiers",
             "// (0-4) and lamp state (lib/hqFill.js, room \"ai\").",
             "export const AI_WING_LAYERS = {",
             '  shell: "/rooms/hq/v5/ai/shell.png",',
             "  layers: ["]
    for r in recs:
        e = {"src": f"/rooms/hq/v5/{r['file']}", "x": r["x"], "y": r["y"], "w": r["w"], "h": r["h"]}
        for k in ("family", "tiers"):
            if k in r:
                e[k] = r[k]
        if r.get("state"):
            e["state"] = r["state"]
        if r.get("frames"):
            e["frames"], e["seq"] = r["frames"], r["seq"]
        lines.append("    " + json.dumps(e, separators=(", ", ": ")) + ",")
    lines += ["  ],", "};", ""]
    with open(os.path.join(repo, "src", "lib", "aiWingLayers.js"), "w") as f:
        f.write("\n".join(lines))
    return recs


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--install":
        install(sys.argv[2])
    else:
        main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/ai-wing")
