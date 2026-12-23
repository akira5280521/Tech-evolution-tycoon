"""Room-sprite kit for the 35 placeholder server-rack replacements (Draft PR C).
Canvas 48x97 like the shipped rack sprites (rack1/rack4/altra): 4 px transparent
side padding, body rows 0..91, baked contact shadow rows 92..96 copied from rack1.
Deterministic: no randomness except zlib.crc32-seeded patterns."""
from PIL import Image
import zlib

W, H = 48, 97
BODY_BOTTOM = 91  # last opaque body row
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
INK = (11, 13, 20)
SHADOW_RGB = (8, 6, 8)

def C(h):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))

def mix(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))

def ramp(stops, n=5):
    """stops: list of hex; returns n evenly interpolated colours."""
    cols = [C(s) if isinstance(s, str) else s for s in stops]
    out = []
    for i in range(n):
        t = i / (n - 1) * (len(cols) - 1)
        k = min(int(t), len(cols) - 2)
        out.append(mix(cols[k], cols[k + 1], t - k))
    return out

class Spr:
    def __init__(self):
        self.im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        self.px = self.im.load()

    def put(self, x, y, c, a=255):
        if 0 <= x < W and 0 <= y <= BODY_BOTTOM:
            self.px[x, y] = (c[0], c[1], c[2], a)

    def get(self, x, y):
        return self.px[x, y]

    def rect(self, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.put(x, y, c)

    def hline(self, x0, x1, y, c):
        self.rect(x0, y, x1, y, c)

    def vline(self, x, y0, y1, c):
        self.rect(x, y0, x, y1, c)

    def fill(self, x0, y0, x1, y1, rp, light=(0.0, 0.0), span=None, mask=None):
        """Stepped ramp fill lit from top-left; band edges dithered with 4x4 Bayer.
        light = weight of horizontal vs vertical falloff handled by diagonal."""
        n = len(rp)
        w = max(1, x1 - x0); h = max(1, y1 - y0)
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if mask and not mask(x, y):
                    continue
                t = 0.55 * (y - y0) / h + 0.45 * (x - x0) / w  # 0 TL .. 1 BR
                v = t * (n - 1)
                i = int(v); f = v - i
                if i >= n - 1:
                    i = n - 2; f = 1.0
                th = (BAYER[y % 4][x % 4] + 0.5) / 16
                self.put(x, y, rp[i + 1] if f > th else rp[i])

    def bevel(self, x0, y0, x1, y1, hi, lo, mid=None):
        """1px lit top/left, dark bottom/right."""
        self.hline(x0, x1, y0, hi); self.vline(x0, y0, y1, hi)
        self.hline(x0, x1, y1, lo); self.vline(x1, y0, y1, lo)

    def frame(self, x0, y0, x1, y1, c):
        self.hline(x0, x1, y0, c); self.hline(x0, x1, y1, c)
        self.vline(x0, y0, y1, c); self.vline(x1, y0, y1, c)

    def outline(self, col=INK):
        """Tinted sel-out: any transparent pixel 4-adjacent to an opaque body pixel."""
        src = self.im.copy().load()
        for y in range(0, BODY_BOTTOM + 1):
            for x in range(W):
                if src[x, y][3] != 0:
                    continue
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    xx, yy = x + dx, y + dy
                    if 0 <= xx < W and 0 <= yy <= BODY_BOTTOM and src[xx, yy][3] == 255:
                        self.px[x, y] = (col[0], col[1], col[2], 255)
                        break

    def finish_light(self):
        """Cool lower-right bounce rim on the body edge + sparse in-family grain."""
        src = self.im.copy().load()
        body = lambda x, y: 0 <= x < W and 0 <= y <= BODY_BOTTOM and src[x, y][3] == 255 and src[x, y][:3] != INK
        for y in range(0, BODY_BOTTOM + 1):
            for x in range(W):
                if not body(x, y):
                    continue
                c = src[x, y][:3]
                right_edge = not body(x + 1, y)
                bot_edge = not body(x, y + 1)
                if right_edge or bot_edge:
                    # cool bounce: lift toward slate-blue, stronger low/right
                    t = 0.22 + 0.18 * ((x + y) / (W + BODY_BOTTOM))
                    self.px[x, y] = mix(c, (120, 140, 190), t) + (255,)
                    continue
                inner = all(body(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1))
                if inner:
                    h = (x * 73856093) ^ (y * 19349663)
                    h = (h ^ (h >> 13)) & 0xFFFF
                    if h % 23 == 0:
                        self.px[x, y] = mix(c, (255, 236, 200), 0.07) + (255,)
                    elif h % 29 == 0:
                        self.px[x, y] = mix(c, (40, 36, 80), 0.10) + (255,)

    def limit_colors(self, limit=62):
        """Deterministic palette cap: repeatedly merge the closest colour pair
        (rarest first as tie-break) until <= limit opaque colours. No dither."""
        from collections import Counter
        px = self.px
        cnt = Counter()
        for y in range(0, BODY_BOTTOM + 1):
            for x in range(W):
                if px[x, y][3] == 255:
                    cnt[px[x, y][:3]] += 1
        remap = {c: c for c in cnt}
        cols = dict(cnt)
        prot = {INK}
        while len(cols) > limit:
            items = sorted(cols)
            best = None
            for i, a in enumerate(items):
                for b in items[i + 1:]:
                    d = sum((a[k] - b[k]) ** 2 for k in range(3))
                    key = (d, min(cols[a], cols[b]), a, b)
                    if best is None or key < best[0]:
                        best = (key, a, b)
            _, a, b = best
            # merge the rarer into the more common; never drop the ink outline
            src, dst = (a, b) if cols[a] <= cols[b] else (b, a)
            if src in prot:
                src, dst = dst, src
            if src in prot:
                cols.pop(src); continue
            cols[dst] += cols.pop(src)
            for k in remap:
                if remap[k] == src:
                    remap[k] = dst
        for y in range(0, BODY_BOTTOM + 1):
            for x in range(W):
                if px[x, y][3] == 255:
                    c = remap[px[x, y][:3]]
                    px[x, y] = (c[0], c[1], c[2], 255)

    def shadow(self, ref):
        """Copy the baked contact shadow rows from rack1.png, clipped to body footprint."""
        rp = ref.load()
        xs = [x for x in range(W) if any(self.px[x, y][3] for y in range(0, BODY_BOTTOM + 1))]
        if not xs:
            return
        x0, x1 = min(xs), max(xs)
        for y in range(BODY_BOTTOM + 1, H):
            for x in range(W):
                # shadow spans footprint widened by up to 4 px, limited by rack1 pattern
                if x0 - 4 <= x <= x1 + 4:
                    self.px[x, y] = rp[x, y]
                else:
                    self.px[x, y] = (0, 0, 0, 0)

def seed(s):
    return zlib.crc32(s.encode())
