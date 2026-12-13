import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # staging root
import sys,json,subprocess
sys.argv=[sys.argv[0]]+sys.argv[1:]
import importlib.util
spec=importlib.util.spec_from_file_location('q','scripts/qa/icon_qa.py'); q=importlib.util.module_from_spec(spec); spec.loader.exec_module(q)
import numpy as np
from PIL import Image
d=sys.argv[1]; ks=sys.argv[2:]
for k in ks:
    f=f'{d}/{k}_v5sotn.png'
    r=q.check_icon(f,(13,14,32),(7,8,20))
    print(k, r['info'].get('macro_regions_64px') if r else '', r['info'].get('lum_topleft_vs_bottomright') if r else '', r['info'].get('stray_pixels') if r else '', [w[:50] for w in (r['warns']+r['fails'])] if r else '')
if '--reg' in open('/dev/null').name or True:
    pass
def regs(f):
    a=np.array(Image.open(f).convert('RGB'))
    small=np.array(Image.fromarray(a).resize((64,64),Image.NEAREST)).astype(int)
    fam=small//48; key=fam[...,0]*100+fam[...,1]*10+fam[...,2]
    sg=~((small==np.array((13,14,32))).all(2)|(small==np.array((7,8,20))).all(2))
    out=[]
    for kk in np.unique(key[sg]):
        for c in q.components((key==kk)&sg):
            if c[0]>=15: out.append((int(kk),c[0]))
    return sorted(out,key=lambda t:-t[1])
for k in ks: print(k,regs(f'{d}/{k}_v5sotn.png')[:8])
