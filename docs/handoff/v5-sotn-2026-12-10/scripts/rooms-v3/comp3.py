"""Modular compositor: one static base plate per room (+ lighting state), separate lit sprite PNGs with
fixed anchors, separate cast-shadow PNGs. Composite = base, then all shadows, then bodies back to front.
Nearest-neighbour only; every pixel is a ramp entry of the room's locked palette."""
import numpy as np, copy
from PIL import Image
from eng3 import Scene, blit

class Spr:
    def __init__(self, name, s, x, y, z, when=None, shadow=True, contact=True):
        self.name, self.s, self.x, self.y, self.z = name, s, x, y, z
        self.when = when or (lambda st: True)        # st = composite state dict -> bool
        self.shadow, self.contact = shadow, contact

def lights_scene(arch, Lw, Lc):
    s = Scene(arch.W, arch.H); s.ramps = arch.ramps; s.ids = arch.ids
    s.Lw, s.Lc = Lw, Lc
    return s

def render_base(arch, Lw, Lc):
    a = copy.copy(arch); a.Lw, a.Lc = Lw, Lc; a.sh = arch.sh.copy()
    return a, a.render().copy()

def render_body(arch, Lw, Lc, sp):
    s = lights_scene(arch, Lw, Lc)
    m = blit(s, sp.s, sp.x, sp.y)
    s.render()
    return m, s.img.copy()

def render_shadow(arch, Lw, Lc, mask, base_img, contact=True):
    """cast shadow onto the base plate: drop shadow (light from upper left/front) + floor contact band."""
    H, W = mask.shape
    drop = np.zeros_like(mask); drop[1:, 2:] = mask[:-1, :-2]
    sh = np.zeros((H, W))
    sh[drop & ~mask] = 0.6
    if contact:
        ys, xs = np.nonzero(mask)
        yb = ys.max(); x0, x1 = xs.min(), xs.max()
        for dy, a in ((0, 0.9), (1, 0.9), (2, 0.5)):
            y = yb + dy
            if y < H: sh[y, max(0, x0 - 1):min(W, x1 + 3)] = np.maximum(sh[y, max(0, x0 - 1):min(W, x1 + 3)], a)
    surf = np.isin(arch.reg, (0, 1)) | (arch.mat >= 0) & (arch.reg == 2)
    sh[~surf] = 0; sh[mask] = 0
    a = copy.copy(arch); a.Lw, a.Lc = Lw, Lc; a.sh = np.maximum(arch.sh, sh); a.S = arch.S.copy()
    img = a.render()
    sm = (sh > 0) & (np.any(img != base_img, axis=2))
    return sm, img

def crop_rgba(img, m, rect=None):
    """rect=(x, y, w, h): keep the sprite's full fixed canvas so state variants share one anchor"""
    ys, xs = np.nonzero(m)
    if len(ys) == 0: return None, (0, 0)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    if rect: x0, y0 = max(0, rect[0]), max(0, rect[1]); x1, y1 = min(img.shape[1], rect[0] + rect[2]) - 1, min(img.shape[0], rect[1] + rect[3]) - 1
    rgb = img[y0:y1 + 1, x0:x1 + 1]; a = (m[y0:y1 + 1, x0:x1 + 1] * 255).astype(np.uint8)
    return Image.fromarray(np.dstack([rgb, a]), 'RGBA'), (int(x0), int(y0))

def composite(base_img, layers):
    """layers: list of (z, kind, PIL RGBA, (x,y)); kind 'glow' < 'shadow' < 'body' at equal ordering rules."""
    out = Image.fromarray(base_img.copy())
    order = {'glow': 0, 'shadow': 1, 'body': 2}
    for z, kind, im, (x, y) in sorted(layers, key=lambda t: (order[t[1]], t[0])):
        out.paste(im, (x, y), im)          # alpha is binary (0/255): a pure nearest-neighbour paste
    return out
