"""v5 SotN monitor icon kit (SCRATCH, Grok Game Dev, Dec 12 2026). Built on casekit/powerkit/coolkit/storagekit/cpukit.
STRAIGHT FRONT ELEVATION only, true front W:H. Screens: abstract text bars / test bars / glow, never glyphs. Seeds: zlib.crc32."""
import math, zlib
from casekit import *
import coolkit as CK
NM={
 'mglc':[(34,52,50),(38,56,54),(42,60,58),(46,66,62)],
 'mglk':[(52,56,62),(56,60,68),(62,66,74),(68,72,80)],
 'mphd':[(10,26,18),(12,30,22),(14,36,26),(18,42,30)],
 'mphg':[(52,196,60),(58,204,66),(64,214,74),(72,226,82)],
 'mpw':[(196,200,198),(204,208,206),(214,218,216),(226,230,228)],
 'mb17':[(146,118,86),(152,124,90),(160,130,92),(168,136,94)],
 'mc64':[(50,40,148),(54,42,156),(58,44,164),(64,46,176)],
 'mc64l':[(98,98,196),(104,104,206),(110,110,216),(118,118,228)],
 'mami':[(10,82,160),(14,86,168),(18,90,176),(22,94,190)],
 'mtea':[(2,100,104),(4,108,112),(6,116,120),(10,124,130)],
 'mxpg':[(56,148,30),(62,156,34),(68,166,38),(76,176,44)],
 'mslt':[(50,54,72),(54,58,78),(58,62,84),(62,66,90)],
 'moled':[(48,16,96),(52,18,104),(58,22,114),(66,26,124)],
}
R.update(NM)
for k in NM: HI[k]=CK._hi(NM[k])
assert all(len({fam(c) for c in v})==1 for v in NM.values()), [k for k,v in NM.items() if len({fam(c) for c in v})!=1]
def BX(W,H,cy=62,cx=63):
    x0,y0,x1,y1=fbox(W,H,cy,cx); return CI(x0,y0,x1,y1),x0,y0,x1,y1
def darken(ic,x,y,step=1):
    c=ic.px[y][x]
    for k,r in R.items():
        if c in r and len(r)>=4:
            i=r.index(c); ic.px[y][x]=r[max(0,i-step)]; return
def recess(ic,x0,y0,x1,y1,rp,rad=2,tag='bez'):
    """sloped CRT bezel step: shadowed top/left, lit bottom/right lip (key light TL)"""
    body(ic,x0,y0,x1,y1,rp,tag,rad=rad,base=.45,gain=.4,tl=False)
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if ic.m[y][x]!=tag: continue
            if y>=y1-2 or x>=x1-2: lighten(ic,x,y,1)
            elif y<=y0+1 or x<=x0+1: darken(ic,x,y,1)
def scr(ic,x0,y0,x1,y1,rp,rad=0,tag='glass',base=.5,gain=.8):
    body(ic,x0,y0,x1,y1,rp,tag,rad=rad,base=base,gain=gain,tl=False)
def sheen(ic,x0,y0,x1,y1,tags=('glass',),w=3,step=1):
    """curved CRT/glass sheen: an arc band across the upper-left, plus a small glint"""
    W=x1-x0; H=y1-y0; cx=x1+W*.7; cy=y1+H*1.0; r0=math.hypot(cx-(x0+W*.14),cy-(y0+H*.14))
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if ic.m[y][x] not in tags: continue
            d=math.hypot(x-cx,y-cy)
            if r0-w<d<=r0 and (x-x0)<W*.75 and (y-y0)<H*.75: lighten(ic,x,y,step)
    for x,y in ((x0+3,y0+3),(x0+4,y0+3),(x0+3,y0+4)):
        if ic.m[y][x] in tags: lighten(ic,x,y,2)
def scan(ic,x0,y0,x1,y1,rp,tag='glass'):
    for y in range(y0+1,y1,2):
        for x in range(x0,x1+1):
            if ic.m[y][x]==tag and ic.px[y][x] in R[rp]: darken(ic,x,y,1)
def lines(ic,x0,y0,x1,y1,rp,seed,pitch=3,lvl=2,lo=.35,hi=1.0,tag='txt'):
    for row,y in enumerate(range(y0,y1+1,pitch)):
        h=zlib.crc32(f"{seed}:{row}".encode()); L=int((x1-x0+1)*(lo+(hi-lo)*((h%100)/100)))
        x=x0; k=0
        while x<x0+L:
            wl=2+zlib.crc32(f"{seed}:{row}:{k}".encode())%5
            for xx in range(x,min(x+wl,x0+L)): P(ic,xx,y,R[rp][lvl if xx>x else min(3,lvl+1)],tag)
            x+=wl+1; k+=1
def knob(ic,cx,cy,r=2,rp='blk'):
    disc(ic,cx,cy,r,rp,'kn%d_%d'%(cx,cy),gain=.8); P(ic,cx,cy-r+1,HI[rp][1],'knp')
def blk(ic,x0,y0,x1,y1,rp,tag=None,gain=.5,base=.5,rad=0,tl=True):
    body(ic,x0,y0,x1,y1,rp,tag or 'b%d_%d'%(x0,y0),rad=rad,gain=gain,base=base,tl=tl)
def poly(ic,pts,rp,tag,base=.5,gain=.7,tl=True):
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; n=len(pts)
    def inside(px,py):
        c=False
        for i in range(n):
            (ax,ay),(bx,by)=pts[i],pts[(i+1)%n]
            if (ay>py)!=(by>py) and px<(bx-ax)*(py-ay)/(by-ay)+ax: c=not c
        return c
    for y in range(int(min(ys)),int(max(ys))+1):
        for x in range(int(min(xs)),int(max(xs))+1):
            if inside(x+.5,y+.5): ic.put(x,y,ic.q(R[rp],base+gain*ic.key(x,y),x,y,.5),tag)
    CK.bev(ic,tag,rp,int(min(xs)),int(min(ys)),int(max(xs)),int(max(ys)),tl)
def neckfoot(ic,cx,ny0,ny1,nw,fw,fh,rp,frp=None,rad=1,tag='nf'):
    blk(ic,cx-nw//2,ny0,cx-nw//2+nw-1,ny1,rp,tag+'n',gain=.6)
    blk(ic,cx-fw//2,ny1+1,cx-fw//2+fw-1,ny1+fh,frp or rp,tag+'f',gain=.6,rad=rad)
R['mb17d']=[(100,80,58),(106,84,60),(112,88,62),(118,92,66)]; HI['mb17d']=CK._hi(R['mb17d'])
assert len({fam(c) for c in R['mb17d']})==1
def shade_side(ic,tag,lt,dk,thr=-.12,band=.10):
    """deep shadow side: bottom-right of a tagged body steps into the darker ramp with 4x4 Bayer falloff"""
    a=R[lt]; b=R[dk]
    for y in range(18,111):
        for x in range(18,111):
            if ic.m[y][x]!=tag or ic.px[y][x] not in a: continue
            t=ic.key(x,y)+((B4[y%4][x%4]+.5)/16-.5)*band
            if t<thr: ic.px[y][x]=b[a.index(ic.px[y][x])]
def glare(ic,x0,y0,x1,y1,tags=('glass',)):
    """CRT window reflection: two short diagonal light stripes in the glass top-left"""
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            d=(x-x0)+(y-y0)
            if (6<=d<=8 or 11<=d<=12) and (x-x0)<16 and (y-y0)<12 and ic.m[y][x] in tags: lighten(ic,x,y,3)
def tiny(ic,x0,y0,x1,y1,rp,tag='tiny'):
    """small push-button / plate: lit top row, mid fill, dark bottom row (no L-shaped bevel that could read as a glyph)"""
    r=R[rp]
    for y in range(y0,y1+1):
        for x in range(x0,x1+1): P(ic,x,y,r[3] if y==y0 else (r[0] if y==y1 else r[1]),tag)
