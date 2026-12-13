"""v5 SotN case icon kit (SCRATCH, Grok Game Dev, Dec 12 2026). Built on powerkit/coolkit/storagekit/cpukit
(finish: tinted ink, BR slab + cool rim, colour balance 50-57). PC cases: STRAIGHT FRONT ELEVATION only, true W:H
ratio of the front face. Ramps = 4 hue-shifted steps inside ONE //48 family. No text, no logos (abstract emblem
blocks only). Seeds: zlib.crc32 only."""
import math, zlib
from powerkit import *
import coolkit as CK
from cpukit import Icon
NK={
 'xtiv':[(198,198,194),(208,208,202),(218,218,210),(230,228,218)],
 'putty':[(196,192,152),(204,200,160),(214,208,168),(226,216,176)],
 'ybg':[(196,160,100),(206,168,108),(216,176,116),(228,186,124)],
 'gbg':[(194,194,178),(204,204,184),(214,212,186),(226,222,190)],
 'ltg':[(150,150,146),(160,160,154),(170,170,162),(182,180,170)],
 'gls':[(20,52,62),(24,58,70),(30,64,78),(36,72,88)],
 'glsw':[(150,168,176),(160,176,182),(170,184,186),(182,188,190)],
 'oak':[(196,146,96),(206,154,100),(216,162,106),(228,172,114)],
 'wal':[(104,58,32),(114,64,36),(124,72,40),(136,82,46)],
 'blu':[(30,110,200),(34,118,210),(38,126,220),(44,136,232)],
 'grnl':[(30,196,60),(36,204,66),(40,212,74),(46,222,82)],
 'amb':[(200,120,10),(210,126,14),(220,132,18),(232,140,22)],
 'rdl':[(196,50,48),(206,54,50),(216,58,52),(228,62,56)],
 'chr':[(56,58,66),(62,64,72),(70,72,80),(80,82,90)],
 'pcbG':[(22,98,60),(28,106,68),(34,114,76),(40,124,86)],
 'wmesh':[(150,152,158),(158,160,166),(166,168,174),(176,178,184)],
}
R.update(NK)
for k in NK: HI[k]=CK._hi(NK[k])
HI['gls']=[(70,110,124),(110,150,160)]
HI['chr']=[(118,122,132),(156,160,168)]
HI['wal']=[(166,110,70),(190,140,96)]
HI['xtiv']=[(236,234,226),(244,242,234)]
def fam(c): return tuple(v//48 for v in c)
assert all(len({fam(c) for c in v})==1 for v in NK.values()), [k for k,v in NK.items() if len({fam(c) for c in v})!=1]
def CI(x0,y0,x1,y1): return Icon((x0,y0,x1,y1))
def fbox(W,H,cy=62,cx=63):
    x0=cx-W//2; y0=cy-H//2; return x0,y0,x0+W-1,y0+H-1
def P(ic,x,y,c,t='px'): ic.put(x,y,c,t)
def lighten(ic,x,y,step=1):
    c=ic.px[y][x]
    for k,r in R.items():
        if c in r and len(r)>=4:
            i=r.index(c)
            if i+step<len(r): ic.px[y][x]=r[i+step]
            elif step>0 and k in HI: ic.px[y][x]=HI[k][0]
            return
def gloss(ic,x0,y0,x1,y1,k0,w,step=1,tags=None):
    """diagonal specular band (glass / gloss): pixels with k0<=x+y-(x0+y0)<k0+w get one step lighter in their ramp"""
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            d=(x-x0)+(y-y0)
            if k0<=d<k0+w and (tags is None or ic.m[y][x] in tags): lighten(ic,x,y,step)
def feet(ic,x0,x1,y,rp='blk',w=6,h=2,inset=2):
    body(ic,x0+inset,y,x0+inset+w-1,y+h-1,rp,'foot%d'%x0,gain=.3,tl=False)
    body(ic,x1-inset-w+1,y,x1-inset,y+h-1,rp,'foot%d'%x1,gain=.3,tl=False)
def bay(ic,x0,y0,x1,rp,kind='blank',h=7,acc='grnl',tag=None):
    """5.25-inch bay face (146x42 mm): blank cover / cd tray / 5.25 floppy / mesh cover / sled"""
    t=tag or 'bay%d'%y0; y1=y0+h-1; r=R[rp]
    body(ic,x0,y0,x1,y1,rp,t,gain=.45)
    if kind=='cd':
        hline(ic,x0+2,x1-6,y0+h//2,r[0],t+'s'); body(ic,x1-4,y0+h//2,x1-2,y0+h//2+1,rp,t+'b',gain=.1); P(ic,x1-5,y0+h//2+1,R[acc][3],t+'l')
    elif kind=='fdd':
        hline(ic,x0+3,x1-3,y0+h//2-1,R['pdk'][0],t+'s'); body(ic,(x0+x1)//2-1,y0+h//2,(x0+x1)//2+1,y1-1,'nk',t+'v',gain=.2); P(ic,x0+2,y1-1,R[acc][3],t+'l')
    elif kind=='mesh':
        for y in range(y0+1,y1):
            for x in range(x0+1+(y%2),x1,2): ic.px[y][x]=R['pdk'][1]
    elif kind=='sled':
        hline(ic,x0+2,x1-2,y0+h//2,r[0],t+'s'); P(ic,x1-3,y0+1,R[acc][3],t+'l'); P(ic,x1-3,y0+2,R[acc][2],t+'l')
    elif kind=='blank':
        hline(ic,x0+2,x1-2,y1-1,r[0],t+'s')
def fdd35(ic,x0,y0,x1,rp,h=5):
    t='f35_%d'%y0; body(ic,x0,y0,x1,y0+h-1,rp,t,gain=.45)
    hline(ic,x0+2,x1-6,y0+2,R['pdk'][0],t+'s'); body(ic,x1-4,y0+2,x1-2,y0+3,'nk',t+'b',gain=.1)
def vslots(ic,x0,y0,x1,y1,rp,pitch=2,lvl=0):
    r=R[rp]
    for x in range(x0,x1+1):
        if (x-x0)%pitch==0:
            for y in range(y0,y1+1): ic.px[y][x]=r[lvl]; ic.m[y][x]='slot'
def hslots(ic,x0,y0,x1,y1,rp,pitch=2,lvl=0):
    r=R[rp]
    for y in range(y0,y1+1):
        if (y-y0)%pitch==0:
            for x in range(x0,x1+1): ic.px[y][x]=r[lvl]; ic.m[y][x]='slot'
def perf_over(ic,x0,y0,x1,y1,hole,kind='sq',pitch=2,lvl=0,tags=None):
    """punch a perforation pattern into what is already drawn"""
    c=R[hole][lvl]
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if tags is not None and ic.m[y][x] not in tags: continue
            if kind=='sq': on=(x%pitch==0 and y%pitch==0)
            elif kind=='chk': on=((x+y)%2==0)
            elif kind=='hex': on=(y%3!=0 and (x+(2 if (y//3)%2 else 0))%4 in (0,1))
            elif kind=='row': on=(y%2==0 and x%2==0) or (y%2==1 and x%2==1 and x%4==1)
            else: on=False
            if on: ic.px[y][x]=c
def led(ic,x,y,rp,w=2,h=2):
    for yy in range(y,y+h):
        for xx in range(x,x+w): P(ic,xx,yy,R[rp][3] if (xx==x and yy==y) else R[rp][2],'led')
def button(ic,cx,cy,r,rp,ring_rp=None):
    disc(ic,cx,cy,r,rp,'btn%d%d'%(cx,cy),gain=.8)
    if ring_rp: ring(ic,cx,cy,r+1,R[ring_rp][1],'btnr')
def keylock(ic,cx,cy):
    disc(ic,cx,cy,2,'nk','kl%d'%cy,gain=.8); P(ic,cx,cy-1,R['pdk'][0],'kls'); P(ic,cx,cy,R['pdk'][0],'kls')
def glass(ic,x0,y0,x1,y1,rp='gls'):
    body(ic,x0,y0,x1,y1,rp,'glass',gain=.5,base=.45)
def slats(ic,x0,y0,x1,y1,wood,gap='pdk',sw=3,gw=1):
    r=R[wood]
    for x in range(x0,x1+1):
        k=(x-x0)%(sw+gw)
        for y in range(y0,y1+1):
            if k>=sw: P(ic,x,y,R[gap][0] if (y+x)%5 else R[gap][1],'gap')
            else:
                v=.5+.6*ic.key(x,y)+(.25 if k==0 else (-.25 if k==sw-1 else 0))
                c=ic.q(r,v,x,y,.5)
                if (zlib.crc32(f"wood:{x//(sw+gw)}:{y//3}".encode())%7==0) and k==1: c=r[max(0,r.index(c)-1)]
                P(ic,x,y,c,'wood')
def hexring(ic,cx,cy,rad,rp,w=2,tag='hex'):
    """flat-top hexagon outline (Crystal-series fan ring), stepped edges only"""
    r=R[rp]
    for y in range(cy-rad-1,cy+rad+2):
        for x in range(cx-rad-1,cx+rad+2):
            dx,dy=abs(x-cx),abs(y-cy)
            d=max(dy*1.0, dx*0.866+dy*0.5)/0.866*0.866
            dd=max(dy, (dx*1.732+dy)/2)
            if rad-w<dd<=rad:
                lit=ic.key(x,y)>0
                P(ic,x,y,r[3] if lit else r[2],tag)
def rgbfan(ic,cx,cy,ro,hues,blade='gun',gap='pdk',hub='gun',n=7,tag='rf'):
    fan(ic,cx,cy,ro,frame='blk',blade=blade,hub=hub,n=n,shape=None,lip=False,rgb=hues,gap=gap,tag=tag)
def litfan(ic,cx,cy,ro,col,blade='gun',gap='pdk',hub='gun',n=7,tag='lf',w=2):
    fan(ic,cx,cy,ro,frame='blk',blade=blade,hub=hub,n=n,shape=None,lip=False,gap=gap,tag=tag)
    ring(ic,cx,cy,ro+w,lambda x,y,a:(R[col][3] if a>180 else R[col][2]),tag+'r',w=w)
