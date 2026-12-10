"""v3 engine: palette-locked material ramps + shade index buffer, SotN chiaroscuro.
Every pixel stores (material, shade step). Room lights add to the step; where a light field
crosses a step boundary the transition is drawn with ORDERED 4x4 Bayer dither in 3 levels
(25/50/75%) so lighting reads as flat bands joined by ordered-dither seams. No AA, no blending:
the output colour is always an exact ramp entry."""
import numpy as np
from PIL import Image, ImageDraw

BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0

def hx(s):
    s = s.lstrip('#'); return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))

class Scene:
    def __init__(self, W=360, H=200, bg='#0b0d14'):
        self.W, self.H = W, H
        self.ramps = []; self.ids = {}
        self.mat = np.full((H, W), -1, int)
        self.S = np.zeros((H, W)); self.sens = np.zeros((H, W))
        self.dith = np.zeros((H, W), bool)
        self.reg = np.zeros((H, W), int)   # 0 wall 1 floor 2 prop 3 fixed/emissive
        self.sh = np.zeros((H, W))
        self.Lw = np.zeros((4, H, W)); self.Lc = np.zeros((4, H, W))
        self.bg = hx(bg)
        yy, xx = np.mgrid[0:H, 0:W]; self.xx, self.yy = xx, yy

    def mat_(self, name, warm, cool=None):
        self.ids[name] = len(self.ramps)
        self.ramps.append(([hx(c) for c in warm], [hx(c) for c in (cool or warm)]))

    # masks
    def rect(self, x0, y0, x1, y1):
        m = np.zeros((self.H, self.W), bool)
        x0, x1 = max(0, x0), min(self.W - 1, x1); y0, y1 = max(0, y0), min(self.H - 1, y1)
        if x1 >= x0 and y1 >= y0: m[y0:y1 + 1, x0:x1 + 1] = True
        return m
    def poly(self, pts):
        im = Image.new('1', (self.W, self.H), 0); ImageDraw.Draw(im).polygon([tuple(p) for p in pts], fill=1, outline=1)
        return np.array(im, bool)
    def ell(self, x0, y0, x1, y1):
        im = Image.new('1', (self.W, self.H), 0); ImageDraw.Draw(im).ellipse((x0, y0, x1, y1), fill=1, outline=1)
        return np.array(im, bool)
    def line(self, pts, width=1):
        im = Image.new('1', (self.W, self.H), 0); ImageDraw.Draw(im).line([tuple(p) for p in pts], fill=1, width=width)
        return np.array(im, bool)

    # paint
    def paint(self, m, name, S, sens=0.6, dith=False, reg=2):
        mid = self.ids[name]
        self.mat[m] = mid; self.S[m] = S[m] if isinstance(S, np.ndarray) else S
        self.sens[m] = sens; self.dith[m] = dith; self.reg[m] = reg
    def px(self, x, y, name, S, sens=0.6, reg=2):
        if 0 <= x < self.W and 0 <= y < self.H:
            self.mat[y, x] = self.ids[name]; self.S[y, x] = S; self.sens[y, x] = sens
            self.dith[y, x] = False; self.reg[y, x] = reg
    def shade(self, m, d): self.S[m] += d
    def shadow(self, m, amt, regs=(0, 1)):
        mm = m & np.isin(self.reg, regs)
        self.sh[mm] = np.maximum(self.sh[mm], amt)

    def outline(self, m, ink='ink', lit=2, dark=0):
        """tinted outline ring drawn INSIDE mask m: ink step 0 on bottom/right, step 2 on top/left."""
        up = np.zeros_like(m); up[1:] = m[:-1]; dn = np.zeros_like(m); dn[:-1] = m[1:]
        lf = np.zeros_like(m); lf[:, 1:] = m[:, :-1]; rt = np.zeros_like(m); rt[:, :-1] = m[:, 1:]
        el = m & (~up | ~lf); ed = m & (~dn | ~rt)
        mid = self.ids[ink]
        for e, s in ((el & ~ed, lit), (ed, dark)):
            self.mat[e] = mid; self.S[e] = s; self.sens[e] = 0.15; self.dith[e] = False
    def rim(self, m, name, S, sens=0.5, side='tl'):
        """1 px specular rim on the lit (top/left) inner edge of mask m (call after outline on the shrunk mask)."""
        up = np.zeros_like(m); up[1:] = m[:-1]; lf = np.zeros_like(m); lf[:, 1:] = m[:, :-1]
        e = m & (~up if 't' in side else False)
        if 'l' in side: e = e | (m & ~lf)
        self.paint(e, name, S, sens)

    def light(self, reg, field, cool=False): (self.Lc if cool else self.Lw)[reg] += field
    def pool(self, cx, cy, rx, ry, k, p=1.0):
        r = np.sqrt(((self.xx - cx) / rx) ** 2 + ((self.yy - cy) / ry) ** 2)
        return k * np.clip(1 - r, 0, 1) ** p
    def cone(self, cx, y0, y1, w0, w1, k, soft=6):
        """downward light cone (trapezoid) from y0 (width w0) to y1 (width w1), soft stepped edges."""
        t = np.clip((self.yy - y0) / max(1, y1 - y0), 0, 1)
        half = (w0 + t * (w1 - w0)) / 2
        d = half - np.abs(self.xx - cx)
        f = np.clip(d / soft, 0, 1) * (self.yy >= y0) * (1 - 0.45 * t)
        return k * f

    def render(self, flat=False):
        H, W = self.H, self.W
        out = np.zeros((H, W, 3), np.uint8); out[:] = self.bg
        reg = np.clip(self.reg, 0, 3)
        Lw = np.take_along_axis(self.Lw, reg[None], 0)[0]; Lc = np.take_along_axis(self.Lc, reg[None], 0)[0]
        if flat: Lw = Lw * 0; Lc = Lc * 0
        L = (Lw + Lc) * (1 - self.sh)
        v = self.S + self.sens * L - self.sh * 1.6
        base = np.floor(v); f = v - base
        f2 = np.clip((f - 0.2) / 0.6, 0, 1); f2q = np.round(f2 * 4) / 4         # 0,25,50,75,100 %
        thr = BAYER[self.yy % 4, self.xx % 4]
        vd = base + (f2q > thr)
        vn = np.round(self.S) + np.round(self.sens * L) - np.round(self.sh * 1.6)
        vi = np.where(self.dith, vd, vn).astype(int)
        coolsel = (Lc > Lw) & (Lc * (1 - self.sh) > 0.3)
        for mid, (rw, rc) in enumerate(self.ramps):
            m = self.mat == mid
            if not m.any(): continue
            idx = np.clip(vi[m], 0, len(rw) - 1)
            aw = np.array(rw); ac = np.array(rc)
            out[m] = np.where(coolsel[m][:, None], ac[np.clip(idx, 0, len(rc) - 1)], aw[idx])
        self.img = out
        return out

    def rgba(self):
        a = (self.mat >= 0).astype(np.uint8) * 255
        return Image.fromarray(np.dstack([self.img, a]), 'RGBA')

def sub(sc, w, h):
    s = Scene(w, h); s.ramps = sc.ramps; s.ids = sc.ids
    return s

def blit(sc, s, x, y, flip=False, reg=2, sens_scale=1.0):
    m = s.mat >= 0; mat, S, sn, dd = s.mat, s.S, s.sens, s.dith
    if flip: m, mat, S, sn, dd = m[:, ::-1], mat[:, ::-1], S[:, ::-1], sn[:, ::-1], dd[:, ::-1]
    hh, ww = m.shape
    X0, Y0 = max(0, x), max(0, y); X1, Y1 = min(sc.W, x + ww), min(sc.H, y + hh)
    full = np.zeros((sc.H, sc.W), bool)
    if X1 <= X0 or Y1 <= Y0: return full
    sl = (slice(Y0 - y, Y1 - y), slice(X0 - x, X1 - x)); tg = (slice(Y0, Y1), slice(X0, X1))
    mm = m[sl]
    sc.mat[tg][mm] = mat[sl][mm]; sc.S[tg][mm] = S[sl][mm]; sc.sens[tg][mm] = sn[sl][mm] * sens_scale
    sc.dith[tg][mm] = dd[sl][mm]
    r = s.reg[sl][mm]; sc.reg[tg][mm] = np.where(r == 3, 3, reg)
    full[tg] = mm
    return full

def form(sc, m, base, hi=1, lo=1, cut=(0.3, 0.7), top=True):
    """shade a part lit from the upper left: left third +hi, right third -lo, top row +hi."""
    ys, xs = np.nonzero(m)
    if len(ys) == 0: return
    for y in np.unique(ys):
        row = xs[ys == y]; a, b = row.min(), row.max(); sp = max(1, b - a)
        for x in row:
            f = (x - a) / sp
            sc.S[y, x] = base + hi if f < cut[0] else (base - lo if f > cut[1] else base)
    if top:
        for x in np.unique(xs):
            y = ys[xs == x].min(); sc.S[y, x] = max(sc.S[y, x], base + hi)

def save_sprite(s, path, scale=1):
    s.render(flat=True); im = s.rgba()
    if scale != 1: im = im.resize((s.W * scale, s.H * scale), Image.NEAREST)
    im.save(path)
