"""Applies the per-icon checks of the repo's scripts/art/rulebook_check.py (eba9ac2) to the scratch icons, unchanged
thresholds: 128x128, 48-64 colours, no #FFFFFF, nothing brighter than #FDFBF7, non-ground inside 14-114.
Plus Andrew's stricter 18-110 box and no #000000. The repo script itself only walks the repo's own ICONS lists."""
import sys,glob
import os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','..','..','scripts','art'))  # repo scripts/art/rulebook_check.py
import rulebook_check as rb
from PIL import Image
fails=[]; n=0
for f in sys.argv[1:]:
    n+=1; im=Image.open(f); rgb=im.convert('RGB'); px=rgb.load(); k=f.split('/')[-1]
    if im.size!=(128,128): fails.append(f"{k}: size {im.size}"); continue
    cols=len(rgb.getcolors(1<<16))
    if not 48<=cols<=64: fails.append(f"{k}: {cols} colours")
    pts=[(x,y) for y in range(128) for x in range(128) if px[x,y] not in rb.GROUND]
    if any(px[p]==(255,255,255) for p in pts): fails.append(f"{k}: pure white")
    if any(px[p]==(0,0,0) for p in pts): fails.append(f"{k}: pure black")
    if any(px[p][0]>rb.MAX[0] and px[p][1]>rb.MAX[1] and px[p][2]>rb.MAX[2] for p in pts): fails.append(f"{k}: brighter than #FDFBF7")
    xs,ys=[p[0] for p in pts],[p[1] for p in pts]
    if min(xs)<14 or min(ys)<14 or max(xs)>114 or max(ys)>114: fails.append(f"{k}: outside 14-114")
    if min(xs)<18 or min(ys)<18 or max(xs)>110 or max(ys)>110: fails.append(f"{k}: outside Andrew 18-110 ({min(xs)},{min(ys)}-{max(xs)},{max(ys)})")
for l in fails: print("FAIL",l)
print(f"rulebook (scratch): {n} icons, {len(fails)} failing")
