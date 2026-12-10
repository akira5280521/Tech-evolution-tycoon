import numpy as np, sys
from PIL import Image
OUT = '/workspace/mockups/rooms-b2-1f-2026-12-07'
tag = sys.argv[1]
for name in ('b2_warehouse', '1f_materials_refining'):
    im = Image.open(f'{OUT}/{name}_1x.png'); a = np.array(im).astype(int)
    # tiles 90x50 at 8x
    k = 0
    for ty in range(0, 200, 50):
        for tx in range(0, 360, 120):
            im.crop((tx, ty, tx + 120, ty + 50)).resize((960, 400), Image.NEAREST).save(f'{OUT}/qa/{tag}_{name}_t{k:02d}.png'); k += 1
    # singleton detector: pixel unlike all 8 neighbours where the 8 neighbours are one colour
    H, W, _ = a.shape; hits = []
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            n = a[y-1:y+2, x-1:x+2].reshape(-1, 3)
            c = a[y, x]; nb = np.delete(n, 4, 0)
            if (nb == nb[0]).all() and not (c == nb[0]).all():
                hits.append((x, y))
    print(name, 'isolated pixels in uniform 3x3:', len(hits), hits[:60])
