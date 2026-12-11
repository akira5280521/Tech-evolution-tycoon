"""Batch 2A specs: one function per catalog item; all geometry hand-placed from the reference photos."""
import zlib
from ramkit import *
def C(W,H,dy=0):
    x0=63-W//2; y0=63-H//2+dy; ic=Icon((x0,y0,x0+W-1,y0+H-1)); return ic,x0,y0,x0+W-1,y0+H-1
def hole(ic,x,y):
    for dx in (0,1):
        for dy in (0,1): ic.put(x+dx,y+dy,R['regk'][0] if dx+dy<2 else R['regk'][2],'hole')
def stick(seed,W,H,pr,fr,fh,notches,dy=0,side=None):
    ic,x0,y0,x1,y1=C(W,H,dy); pcb(ic,x0,y0,x1,y1,pr,seed)
    ab=[(x0+a,w) for a,w in notches]
    fingers(ic,x0+3,x1-3,y1-fh+1,y1,fr,ab)
    for a,w in ab: notch(ic,a,w,y1,fh+1)
    ic.streak(x0,y0,x1,y1,pr,0,22,'pcb',1)
    if side=='L':   # 30/72-pin SIMM corner cut on the left end
        for i in range(4):
            for j in range(4-i): ic.px[y1-i][x0+j]=K.BG; ic.m[y1-i][x0+j]=None
    return ic,x0,y0,x1,y1
def row(ic,n,xa,xb,y0,y1,rp='tsop',gap=2,leads='h',back=False):
    if back: ic.rect(xa,y0-1,xb,y1+1,'regk',.2,.2,'bank',bev=False)
    w=(xb-xa+1-gap*(n-1))//n; off=(xb-xa+1-(w*n+gap*(n-1)))//2
    for i in range(n):
        a=xa+off+i*(w+gap); chip(ic,a,y0,a+w-1,y1,rp,leads)
# ---------- top-down DIP chips ----------
def m_2102(ic=None):
    ic,*_=C(70,30); dip(ic,29,47,98,76,'cerw','gpin',16,lid='lidg'); return ic
def S():
    D={}
    def d2102():
        ic=Icon((28,40,99,86)); dip(ic,30,48,97,78,'cerw','gpin',16,lid='lidg'); return ic
    def d2107():
        ic=Icon((22,44,104,82)); dip(ic,22,49,104,77,'cerv','gpin',22,lid='lidg'); return ic
    def d4096():
        ic=Icon((30,40,97,86)); dip(ic,32,48,95,78,'tsop','spin',16); return ic
    def dtms():
        ic=Icon((24,26,103,102))
        dip(ic,24,30,103,56,'cerg','gpin',22,lid='lidg'); dip(ic,24,72,103,98,'cerg','gpin',22,lid='lidg'); return ic
    def d4027():
        ic=Icon((30,28,98,100))
        dip(ic,34,30,93,52,'cerdk','gpin',16); dip(ic,34,72,93,94,'cerdk','gpin',16); return ic
    def d4116():
        ic=Icon((22,26,106,102))
        for x in (24,68):
            for y in (32,74): dip(ic,x,y,x+36,y+18,'tsop','spin',16)
        return ic
    def d4164():
        ic=Icon((22,24,106,104))
        for i,x in enumerate((22,44,66,88)):
            ic.comb(x-3,x-1,30,98,8,3,'spin','L',base=1,first=32); ic.comb(x+13,x+15,30,98,8,3,'spin','R',base=1,first=32)
            ic.rect(x,28,x+12,100,'char',.42,.6,'chip'); ic.put(x+6,28,R['char'][0],'mark'); ic.put(x+5,28,R['char'][0],'mark')
            for y in range(36,92,6): ic.put(x+6,y,R['char'][3],'mark'); ic.put(x+6,y+1,R['char'][3],'mark')
        return ic
    def d41256():
        ic=Icon((22,22,106,106))
        for i in range(4):
            for j in range(2):
                x=24+i*21; y=26+j*42
                dip(ic,x,y,x+14,y+30,'tsop','spin',8,ph=3) if False else None
                ic.comb(x-3,x-1,y+1,y+30,4,2,'spin','L',base=1,first=y+2); ic.comb(x+15,x+17,y+1,y+30,4,2,'spin','R',base=1,first=y+2)
                ic.rect(x,y,x+14,y+31,'black',.42,.6,'chip'); ic.put(x+7,y,R['black'][0],'mark'); ic.put(x+6,y,R['black'][0],'mark'); ic.put(x+3,y+4,R['black'][0],'mark')
                for yy in range(y+9,y+26,5): ic.put(x+7,yy,R['black'][3],'mark'); ic.put(x+8,yy,R['black'][3],'mark')
        return ic
    D.update({'m-2102':d2102,'m-2107':d2107,'m-4096':d4096,'m-tms4030':dtms,'m-4027':d4027,'m-4116':d4116,'m-4164':d4164,'m-41256':d41256})
    return D
