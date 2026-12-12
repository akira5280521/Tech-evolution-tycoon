"""v5 SotN cooling icon kit (SCRATCH, Grok Game Dev, Dec 11 2026). Built on storagekit/cpukit (finish: tinted ink,
BR slab + cool rim, colour balance 50-57). Ramps = 4 hue-shifted steps inside ONE //48 family. Seeds: zlib.crc32 only.
No text: fan-hub emblems are tiny abstract pixel marks (Dec 11 rule)."""
import math, zlib
from storagekit import *
import storagekit as SK
def fam(c): return tuple(v//48 for v in c)
NEW={
 'nbr':[(100,56,30),(112,64,36),(124,72,40),(138,82,46)],
 'nbg':[(196,160,112),(206,170,120),(216,178,128),(228,188,136)],
 'mag':[(196,30,150),(206,36,160),(216,40,170),(228,46,180)],
 'cyn':[(20,196,200),(28,206,210),(36,216,220),(44,226,232)],
 'yel':[(200,196,24),(210,204,30),(220,214,36),(232,224,42)],
 'lime':[(60,196,70),(68,206,76),(76,216,84),(86,228,90)],
 'pur':[(110,60,200),(118,66,210),(128,74,220),(138,82,232)],
 'ig':[(56,150,60),(64,160,66),(74,170,74),(84,182,82)],
 'igd':[(20,100,40),(24,108,44),(30,118,40),(36,128,46)],
 'hgr':[(100,116,104),(108,124,110),(118,132,118),(128,140,126)],
 'ice':[(150,160,176),(160,170,184),(170,180,188),(180,188,190)],
 'pcu':[(196,100,52),(206,110,60),(216,120,66),(228,130,74)],
 'apl':[(196,170,116),(206,176,122),(216,182,128),(228,188,136)],
 'teal':[(20,150,150),(26,158,158),(32,168,168),(40,178,178)],
 'org':[(200,110,20),(210,120,26),(220,130,32),(232,140,40)],
 'rdk':[(100,20,24),(110,26,30),(122,32,36),(134,38,42)],
 'pdk':[(8,14,20),(12,20,26),(18,26,32),(24,32,40)],
 'nk':[(150,152,156),(162,164,168),(174,176,180),(186,186,188)],
 'conc':[(110,108,100),(118,116,108),(128,126,118),(138,136,128)],
 'navy2':[(20,50,100),(26,54,110),(32,56,122),(40,64,134)],
 'sky':[(60,120,200),(68,128,210),(76,136,220),(86,142,230)],
 'wht':[(200,204,210),(210,212,216),(220,220,222),(230,228,226)],
}
BADF=[k for k in NEW if len({fam(c) for c in NEW[k]})!=1]
R.update(NEW)
def _hi(r):
    a=r[-1]; return [tuple(min(240,int(v*1.0+ (250-v)*.35)) for v in a), tuple(min(244,int(v+(250-v)*.6)) for v in a)]
for k in NEW:
    if k not in HI: HI[k]=_hi(NEW[k])
HI['pdk']=[(54,62,72),(84,92,100)]; HI['rdk']=[(170,70,70),(200,110,100)]
for k in list(R):
    if k not in HI and len(R[k])==4: HI[k]=_hi(R[k])
def P(ic,x,y,c,t): ic.put(x,y,c,t)
def finsH(ic,x0,y0,x1,y1,rp,tag='fins',pitch=2,gain=.7,base=.5,rad=0):
    """fin stack seen edge-on: horizontal grooves on EVEN rows in the SAME family (solid at 64 px)"""
    body(ic,x0,y0,x1,y1,rp,tag,gain=gain,base=base,rad=rad)
    r=R[rp]
    for y in range(y0+2,y1-1):
        if y%2==0 and (y%pitch==0):
            for x in range(x0+1,x1):
                if ic.m[y][x]==tag and (x+y)%7!=0: ic.px[y][x]=r[0]
def finsV(ic,x0,y0,x1,y1,rp,tag='finv',gain=.7,base=.5):
    body(ic,x0,y0,x1,y1,rp,tag,gain=gain,base=base)
    r=R[rp]
    for x in range(x0+2,x1-1):
        if x%2==0:
            for y in range(y0+1,y1):
                if ic.m[y][x]==tag: ic.px[y][x]=r[0]
def tubeH(ic,x0,x1,y,w,rp,tag='tube'):
    r=R[rp]; h=HI[rp]
    for x in range(x0,x1+1):
        for k in range(w):
            c=h[0] if k==0 else (r[0] if k==w-1 else ic.q(r,.55+.4*ic.key(x,y+k)-.15*k/w,x,y+k,.5))
            P(ic,x,y+k,c,tag)
def tubeV(ic,x,y0,y1,w,rp,tag='tube'):
    r=R[rp]; h=HI[rp]
    for y in range(y0,y1+1):
        for k in range(w):
            c=h[0] if k==0 else (r[0] if k==w-1 else ic.q(r,.55+.4*ic.key(x+k,y)-.15*k/w,x+k,y,.5))
            P(ic,x+k,y,c,tag)
def ribs(ic,tag,rp,axis='v',every=4):
    """sleeve ribs on a tube, same family"""
    r=R[rp]
    for y in range(18,111):
        for x in range(18,111):
            if ic.m[y][x]==tag and ((y if axis=='v' else x)%every==0) and ic.px[y][x] not in HI[rp]: ic.px[y][x]=r[0]
def hue_ring(ic,cx,cy,r0,r1,hues,tag='rgb',a0=0):
    n=len(hues)
    for y in range(int(cy-r1)-1,int(cy+r1)+2):
        for x in range(int(cx-r1)-1,int(cx+r1)+2):
            d=math.hypot(x-cx,y-cy)
            if r0<d<=r1+.35:
                a=(math.degrees(math.atan2(y-cy,x-cx))-a0)%360
                h=a/360*n; b=(B4[y%4][x%4]+.5)/16-.5
                i=int(math.floor(h+b*.8))%n
                rp=R[hues[i]]
                lit=2 if d>r1-.8 else 3
                P(ic,x,y,rp[lit],tag+hues[i])
def emblem(ic,cx,cy,c,kind='tri'):
    """tiny abstract hub emblem (no glyphs)"""
    pts={'tri':[(0,-1),(-1,1),(0,1),(1,1)],'dia':[(0,-1),(-1,0),(1,0),(0,1)],'bar':[(-1,0),(0,0),(1,0)],
         'sail':[(-1,-1),(0,0),(1,1),(1,-1)],'dot':[(0,0),(1,0),(0,1),(1,1)],'chev':[(-1,-1),(0,0),(1,-1)]}[kind]
    for dx,dy in pts: P(ic,cx+dx,cy+dy,c,'emb')
def fan(ic,cx,cy,ro,frame='blk',blade='gun',hub='gun',n=7,shape='sq',fw=3,gap='pdk',sweep=38,hubr=None,rgb=None,
        pads=None,emb=None,embc=None,tag='f',bw=.58,lip=True,frad=4):
    half=ro+fw
    if shape=='sq': body(ic,cx-half,cy-half,cx+half,cy+half,frame,tag+'fr',rad=frad)
    elif shape=='round': disc(ic,cx,cy,half,frame,tag+'fr')
    hr=hubr if hubr is not None else max(3,int(ro*.32))
    rb=R[blade]; rg=R[gap]; hb=HI[blade]
    pitch=360/n
    for y in range(int(cy-ro)-1,int(cy+ro)+2):
        for x in range(int(cx-ro)-1,int(cx+ro)+2):
            d=math.hypot(x-cx,y-cy)
            if d>ro+.3: continue
            a=math.degrees(math.atan2(y-cy,x-cx))%360
            t=max(0,(d-hr))/max(1,ro-hr)
            ph=((a+sweep*t)%pitch)/pitch
            if ph<bw and d>hr:
                v=.45+.6*ic.key(x,y)
                if ph<.14: c=hb[0]
                elif ph>bw-.12: c=rb[0]
                else: c=ic.q(rb,v,x,y,.5)
                P(ic,x,y,c,tag+'bl')
            else:
                P(ic,x,y,ic.q(rg,.3+.3*ic.key(x,y),x,y,.5),tag+'gp')
    if lip: ring(ic,cx,cy,ro+1,R[frame][0],tag+'lip')
    if rgb: hue_ring(ic,cx,cy,ro+.3,ro+2,rgb,tag+'rg')
    disc(ic,cx,cy,hr,hub,tag+'hub')
    if emb: emblem(ic,cx,cy,embc or HI[hub][1],emb)
    if pads and shape=='sq':
        for sx,sy in ((-1,-1),(1,-1),(-1,1),(1,1)):
            px0=cx+sx*half-(3 if sx>0 else 0); py0=cy+sy*half-(3 if sy>0 else 0)
            body(ic,px0,py0,px0+3,py0+3,pads,tag+'pad%d%d'%(sx,sy),gain=.3)
def tips(ic,xs,y0,h,rp,w=3,tag='tip'):
    for x in xs:
        body(ic,x,y0,x+w-1,y0+h-1,rp,tag+str(x),gain=.4,rad=1 if w>=3 else 0)
def pipesV(ic,xs,y0,y1,rp,w=3,tag='hp'):
    for x in xs: tubeV(ic,x,y0,y1,w,rp,tag)
def grilleH(ic,x0,y0,x1,y1,rp,slot,tag='gr',pitch=3):
    body(ic,x0,y0,x1,y1,rp,tag,gain=.5)
    r=R[slot]
    for y in range(y0+2,y1-1):
        if (y-y0-2)%pitch==0:
            for x in range(x0+2,x1-1): ic.px[y][x]=r[1] if x>x0+2 else r[0]; ic.m[y][x]='slot'
def grilleV(ic,x0,y0,x1,y1,rp,slot,tag='grv',pitch=3):
    body(ic,x0,y0,x1,y1,rp,tag,gain=.5)
    r=R[slot]
    for x in range(x0+2,x1-1):
        if (x-x0-2)%pitch==0:
            for y in range(y0+2,y1-1): ic.px[y][x]=r[1]; ic.m[y][x]='slot'
def perf(ic,x0,y0,x1,y1,rp,hole,tag='perf'):
    body(ic,x0,y0,x1,y1,rp,tag,gain=.5)
    for y in range(y0+2,y1-1,2):
        for x in range(x0+2+(y//2)%2,x1-1,2): ic.px[y][x]=R[hole][0]
def tower(ic,x0,x1,y0,y1,fin,cap=None,capH=5,tipxs=(),tiprp='nk',tipH=4,pipe='nk',pipexs=(),base='nk',by1=None,bx=None,**fk):
    """front (fan-face) elevation of a tower cooler: tips/cap on top, fin stack, heatpipes + base below"""
    top=y0
    if tipxs: tips(ic,tipxs,y0,tipH,tiprp); top=y0+tipH
    if cap: body(ic,x0,top,x1,top+capH-1,cap,'cap',gain=.6,rad=1); top+=capH
    finsH(ic,x0,top,x1,y1,fin)
    if pipexs:
        bb=by1 or y1+12
        pipesV(ic,pipexs,y1+1,bb-4,pipe)
        bx0,bx1=bx or (min(pipexs)-3,max(pipexs)+5)
        body(ic,bx0,bb-4,bx1,bb,base,'base',gain=.6)
