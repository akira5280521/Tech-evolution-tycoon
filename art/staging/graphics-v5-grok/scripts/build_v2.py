"""v2 polish build. Run from this folder: python3 build_v2.py  -> ../icons/<id>_v5sotn.png (+ _8x).
The two Zaffre icons are drawn by legacy/draw_zaffre*_v2.py (run with tag "v2"), which write ../icons directly."""
import os
ROOT=os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
ICONDIR=os.path.join(os.path.dirname(ROOT),'icons'); os.makedirs(ICONDIR,exist_ok=True)
# Bare boards (1975-1999) from measured bare_specs.py; the rest from specs.py."""
import sys
from gpukit import card
import specs, bare, bare_specs
from build import DIM
BUS={'v-vdm1':'s100','v-dazzler':'s100','v-videoterm':'apple','v-cga':'isa8','v-mda':'isa8','v-herc':'isa8','v-colorplus':'isa8','v-ega':'isa8',
'v-vga':'isa8','v-et4000':'isa16','v-r4000':'isa16','v-928':'vlb','v-ragepro':'agp','v-riva128':'agp','v-tnt':'agp','v-gf256':'agp','v-voodoo3':'agp'}
NOBR={'v-vdm1','v-dazzler','v-videoterm'}
LIP={}
def build(k):
    L,H=DIM[k]
    if k in bare_specs.B:
        f,kw=specs.S[k]; br=None if k in NOBR else kw.get('bracket','L')
        if k=='v-928': br='L'
        c=card(L,H,br); fing=bare.draw(c,k)
        bx0,_,bx1,_=bare_specs.B[k]['board']; mir=bare_specs.B[k].get('mirror')
        def P(x):
            u=(x-bx0)/(bx1-bx0); u=1-u if mir else u; return c.x0+u*(c.W-1)
        if fing: c.fsegs=[tuple(sorted((P(a),P(b)))) for a,b in fing]
        if br: c.bracket([])
        c.fingers(BUS.get(k,'pci'))
    else:
        f,kw=specs.S[k]
        c=card(L,H,None,scale=0.9 if L<90 else 0.8) if k.startswith('br-') else card(L,H,kw.get('bracket','L'))
        if not k.startswith('br-') and LIP.get(k,'gun'): c.lip=LIP.get(k,'gun')
        f(c)
    c.finish(); return c.save(os.path.join(ICONDIR,f'{k}_v5sotn.png'))
if __name__=='__main__':
    ids=sys.argv[1:] or list(specs.S)
    print({k:build(k) for k in ids})
