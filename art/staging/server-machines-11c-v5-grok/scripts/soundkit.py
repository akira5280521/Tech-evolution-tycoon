"""v5 SotN sound-card kit (SCRATCH, Grok Game Dev, Dec 12 2026). Built on coolkit/storagekit/cpukit.
Cards: component side straight-on, fingers down; ISA/Apple II bracket RIGHT, PCI/PCIe bracket LEFT; true L:H ratio.
External boxes: straight front elevation (covox: straight top-down). No text. Seeds: zlib.crc32 only."""
import math, zlib
from coolkit import *
import coolkit as CK
NS={
 'pcbG':[(22,98,60),(28,106,68),(34,114,76),(40,124,86)],
 'pcbL':[(56,146,64),(64,154,72),(72,164,80),(82,176,90)],
 'pcbF':[(14,58,34),(18,66,38),(24,76,42),(30,86,46)],
 'pcbT':[(14,98,100),(20,106,108),(26,114,118),(32,124,128)],
 'pcbE':[(10,110,58),(14,120,64),(20,130,72),(26,140,80)],
 'pcbO':[(98,100,40),(106,106,44),(114,112,50),(124,120,56)],
 'pcbR':[(146,28,34),(156,34,38),(168,40,42),(180,46,46)],
 'pcbK':[(22,24,30),(28,30,36),(34,36,42),(42,44,46)],
 'pcbB':[(12,70,58),(16,78,64),(22,86,72),(28,94,80)],
 'lcd':[(150,170,60),(160,178,66),(170,186,72),(182,190,80)],
 'lcdg':[(110,124,110),(118,132,118),(128,140,126),(138,142,134)],
 'jcy':[(20,150,170),(26,158,178),(32,168,186),(40,178,190)],
 'jpk':[(196,70,110),(206,78,118),(216,86,128),(228,94,138)],
 'jgr':[(60,150,40),(68,158,46),(76,168,52),(86,178,58)],
 'ivory':[(196,188,150),(206,196,158),(216,204,166),(226,212,174)],
 'rgbV':[(110,60,200),(118,66,210),(128,74,220),(138,82,232)],
}
R.update(NS)
for k in NS: HI[k]=CK._hi(NS[k])
HI['pcbK']=[(70,72,84),(100,100,112)]
FH=5
class G: pass
def card(L,H,pcb,br='R',flange=3,cut=0):
    bw=4 if br else 0; tot=L+bw; x0=64-tot//2+(bw if br=='L' else 0); x1=x0+L-1
    toth=H+FH+(flange if br else 0); y0=64-toth//2+(flange if br else 0); y1=y0+H-1
    from cpukit import Icon
    ic=Icon((x0,y0,x1,y1)); g=G(); g.x0,g.y0,g.x1,g.y1,g.L,g.H,g.br,g.pcb=x0,y0,x1,y1,L,H,br,pcb
    g.X=lambda u:int(round(x0+u*(L-1))); g.Y=lambda v:int(round(y0+v*(H-1)))
    body(ic,x0,y0,x1,y1,pcb,'pcb',gain=.75,cut=cut)
    if cut:   # angled top corner cut (PCI cards) on the side away from the bracket
        pass
    traces(ic,g); ic.g=g; return ic,g
def traces(ic,g,dens=5):
    r=R[g.pcb]; seed=zlib.crc32(g.pcb.encode())
    for y in range(g.y0+3,g.y1-1,4):
        h=zlib.crc32(f"{seed}:{y}".encode())
        a=g.x0+3+h%11
        while a<g.x1-6:
            ln=6+(h>>4)%10; b=min(g.x1-3,a+ln)
            for x in range(a,b):
                if ic.m[y][x]=='pcb': ic.px[y][x]=r[3] if ic.px[y][x]!=r[3] else r[2]
            a=b+5+(h>>8)%9; h=zlib.crc32(f"{h}".encode())
def F(ic,u0,v0,u1,v1):
    g=ic.g; return g.X(u0),g.Y(v0),g.X(u1),g.Y(v1)
def fingers(ic,segs):
    g=ic.g; y=g.y1+1
    if y%2==0:   # odd start so 3 gold rows survive the 64 px nearest sample
        for x in range(g.x0,g.x1+1):
            if ic.m[g.y1][x]=='pcb': pass
        y=g.y1+1
    for a,b in segs:
        xa,xb=g.X(a),g.X(b)
        for x in range(xa,xb+1):
            for k in range(FH):
                c=R['gf'][3 if (x%2 and k<2) else 2 if x%2 else 1] if k<FH-1 else R['gf'][0]
                ic.put(x,y+k,c,'fing')
def bracket(ic,top=None):
    g=ic.g; side=g.br
    if not side: return
    rp='alu' if side=='L' else 'alud'
    ya=g.y0-3; yb=g.y1+FH+2
    xs=(g.x0-4,g.x0-2) if side=='L' else (g.x1+2,g.x1+4)
    for y in range(ya,yb+1):
        for i,x in enumerate(range(xs[0],xs[1]+1)):
            c=R[rp][3] if i==0 else R[rp][1] if i==1 else R[rp][0]
            if side=='R': c=R[rp][2] if i==0 else R[rp][1] if i==1 else R[rp][0]
            if y>yb-3 and i==(2 if side=='L' else 0): continue
            ic.put(x,y,c,'brk')
    # top flange bends outward
    fl=range(xs[0]-2,xs[1]+1) if side=='L' else range(xs[0],xs[1]+3)
    for x in fl: ic.put(x,ya,HI[rp][0],'brk'); ic.put(x,ya+1,R[rp][1],'brk')
def chip(ic,u0,v0,u1,v1,rp='blk',legs='tb',mark=True):
    x0,y0,x1,y1=F(ic,u0,v0,u1,v1); body(ic,x0,y0,x1,y1,rp,'chip',gain=.5)
    if 'tb' in legs or legs=='q':
        for x in range(x0+1,x1,2): ic.put(x,y0-1,R['nk'][2],'leg'); ic.put(x,y1+1,R['nk'][0],'leg')
    if 'lr' in legs or legs=='q':
        for y in range(y0+1,y1,2): ic.put(x0-1,y,R['nk'][2],'leg'); ic.put(x1+1,y,R['nk'][0],'leg')
    if mark and x1-x0>=7 and y1-y0>=5:
        for x in range(x0+3,x1-2,2): ic.put(x,y0+3,R[rp][3],'mark')
        ic.put(x0+2,y1-2,HI[rp][0],'mark')
def dips(ic,u0,v0,u1,v1,n,rp='blk',vert=False):
    x0,y0,x1,y1=F(ic,u0,v0,u1,v1); body(ic,x0,y0,x1,y1,rp,'chip',gain=.45)
    for i in range(1,n):
        if vert:
            y=y0+(y1-y0)*i//n
            for x in range(x0,x1+1): ic.put(x,y,R[rp][0],'seam')
        else:
            x=x0+(x1-x0)*i//n
            for y in range(y0,y1+1): ic.put(x,y,R[rp][0],'seam')
    for x in range(x0+1,x1,2): ic.put(x,y0-1,R['nk'][2],'leg'); ic.put(x,y1+1,R['nk'][0],'leg')
def blk(ic,u0,v0,u1,v1,rp,tag='blk',gain=.5,rad=0):
    x0,y0,x1,y1=F(ic,u0,v0,u1,v1); body(ic,x0,y0,x1,y1,rp,tag,gain=gain,rad=rad); return x0,y0,x1,y1
def caps(ic,pts,rp='cu',r=2):
    for u,v in pts:
        x,y=ic.g.X(u),ic.g.Y(v); body(ic,x-2,y-2,x+1,y+1,rp,'cap',gain=.5)
        ic.put(x,y,R[rp][0],'capv'); ic.put(x-1,y-1,HI[rp][1],'capv')
def jacks(ic,cols,v0=.12,v1=.6,w=7):
    """audio jack housings along the bracket edge"""
    g=ic.g; n=len(cols); step=(v1-v0)*(g.H-1)/n
    for i,c in enumerate(cols):
        ya=int(g.y0+v0*(g.H-1)+i*step); yb=int(g.y0+v0*(g.H-1)+(i+1)*step)-1
        if g.br=='R': xa,xb=g.x1-w+1,g.x1
        else: xa,xb=g.x0,g.x0+w-1
        body(ic,xa,ya,xb,yb,c,'jack%d'%i,gain=.4)
        for x in range(xa,xb+1): ic.px[yb][x]=R[c][0]
        hx=xa+1 if g.br=='L' else xb-1
        ic.put(hx,(ya+yb)//2,R['pdk'][0],'hole')
def db15(ic,v0,v1,rp='blk',w=6):
    g=ic.g; ya,yb=g.Y(v0),g.Y(v1)
    xa,xb=(g.x1-w+1,g.x1) if g.br=='R' else (g.x0,g.x0+w-1)
    body(ic,xa,ya,xb,yb,'nk','dbsh',gain=.4)
    body(ic,xa+1,ya+2,xb-1,yb-2,rp,'db',gain=.3)
    for y in range(ya+3,yb-2,2): ic.put((xa+xb)//2,y,R['gf'][2],'dbp')
def pot(ic,u,v,r,rp):
    x,y=ic.g.X(u),ic.g.Y(v); disc(ic,x,y,r,rp,'pot')
    for d in range(-r+2,r-1): ic.put(x+d,y,R[rp][0],'potc')
def xtal(ic,u0,v0,u1,v1): blk(ic,u0,v0,u1,v1,'nk','xtal',gain=.5,rad=1)
def hdrU(ic,u0,v0,u1,v1,shell='blk'):
    x0,y0,x1,y1=F(ic,u0,v0,u1,v1); hdr(ic,x0,x1,y0,y1,shell)
def shield(ic,u0,v0,u1,v1,rp,cut=0):
    x0,y0,x1,y1=F(ic,u0,v0,u1,v1); body(ic,x0,y0,x1,y1,rp,'shield',gain=.8,cut=cut)
    for x in range(x0+2,x1-1): 
        if ic.m[y0+2][x]=='shield': ic.px[y0+2][x]=HI[rp][0]
    return x0,y0,x1,y1
def ledbar(ic,x0,x1,y,hues):
    n=len(hues)
    for x in range(x0,x1+1):
        h=hues[min(n-1,(x-x0)*n//(x1-x0+1))]
        ic.put(x,y,R[h][3],'rgb'); ic.put(x,y+1,R[h][2],'rgb')

# ---- key-light enforcement (whole ramp steps, same colour family) ----
import cpukit as _K
_orig_finish=_K.Icon.finish
def _relight(s):
    look={}
    for name,r in R.items():
        for i,c in enumerate(r): look.setdefault(c,(r,i))
    from storagekit import HI as _HI
    gm={_K.BG,_K.SH}
    pts=[(x,y) for y in range(128) for x in range(128) if s.px[y][x] not in gm]
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; bx0,bx1,by0,by1=min(xs),max(xs),min(ys),max(ys)
    mx=(bx0+bx1)//2; my=(by0+by1)//2
    L=lambda c:.3*c[0]+.59*c[1]+.11*c[2]; fam=lambda c:tuple(v//48 for v in c)
    B=_K.B4
    for it in range(12):
        tl=[L(s.px[y][x]) for x,y in pts if x<=mx and y<=my]; br=[L(s.px[y][x]) for x,y in pts if x>=mx and y>=my]
        if sum(tl)/len(tl)>sum(br)/len(br)+4: return
        lo=.55-.04*it; hi=1.45+.04*it-.08*it
        for x,y in pts:
            c=s.px[y][x]
            if c not in look: continue
            r,i=look[c]; t=(x-bx0)/max(1,bx1-bx0)+(y-by0)/max(1,by1-by0); d=(B[y%4][x%4]+.5)/16-.5
            if t+d*.2>hi and i>=1 and fam(r[i-1])==fam(c): s.px[y][x]=r[i-1]
            elif t+d*.2<lo+.6 and i<len(r)-1 and fam(r[i+1])==fam(c): s.px[y][x]=r[i+1]
def _finish(s,seed):
    _relight(s); _orig_finish(s,seed); _relight(s); _deaa(s)
def _deaa(s):
    from collections import Counter
    C=Counter(c for row in s.px for c in row); g=_K.BG; gm=(_K.BG,_K.SH)
    for y in range(1,127):
        for x in range(1,127):
            p=s.px[y][x]
            if p in gm or C[p]>12: continue
            nb=[s.px[y+b][x+a] for a,b in ((1,0),(-1,0),(0,1),(0,-1))]
            if not any(q in gm for q in nb): continue
            for q in nb:
                if q in gm: continue
                v=[q[i]-g[i] for i in range(3)]; vv=sum(t*t for t in v)
                if vv<1: continue
                t=sum((p[i]-g[i])*v[i] for i in range(3))/vv
                if .1<t<.9 and sum(abs(p[i]-(g[i]+t*v[i])) for i in range(3))<=6: s.px[y][x]=_K.INK; break
_K.Icon.finish=_finish
