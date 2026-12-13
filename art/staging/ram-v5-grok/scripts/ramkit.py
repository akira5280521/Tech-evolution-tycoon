"""v5 SotN memory icon engine (SCRATCH, Grok Game Dev, Dec 11 2026). Reuses cpukit (edge band, key light,
4x4 Bayer, colour balance) and mbkit ramps. Sticks/cards: straight front elevation, fingers down.
DIP chips / on-board RAM areas: straight top-down. Seeds: zlib.crc32 only. No text."""
import zlib
import cpukit as K
import mbkit
from cpukit import Icon, R
R.update({
 'pcbg':[(12,44,30),(18,66,40),(28,92,52),(42,118,64),(72,146,84),(116,176,112)],
 'pcbb':[(12,26,58),(18,40,86),(28,58,114),(42,80,140),(70,110,166),(112,146,192)],
 'pcbe':[(8,36,34),(12,56,50),(20,78,66),(32,102,82),(58,130,104),(98,160,132)],
 'pcbo':[(38,46,16),(58,68,22),(80,92,30),(104,118,42),(134,146,64),(170,176,100)],
 'pcbbr':[(52,32,16),(80,50,22),(108,70,30),(136,94,42),(166,124,64),(196,158,98)],
 'pcbk':[(16,30,26),(24,44,36),(34,60,48),(48,80,62),(72,104,82)],
 'tsop':[(16,16,24),(26,26,36),(40,40,52),(58,58,70),(84,82,94),(118,114,122)],
 'sram':[(22,20,30),(34,32,44),(50,48,60),(70,68,80),(98,94,104)],
 'cerw':[(120,108,90),(156,144,122),(188,176,152),(212,202,178),(230,222,200),(242,236,218)],
 'cerv':[(52,36,72),(78,56,102),(104,78,130),(130,104,156),(160,136,180)],
 'cerg':[(54,54,62),(80,80,88),(108,106,112),(136,134,138),(166,162,162)],
 'lidg':[(110,76,26),(160,116,40),(204,160,60),(232,198,100),(246,226,160)],
 'spread':[(60,64,80),(94,98,112),(128,130,142),(160,160,168),(188,186,188),(218,214,208)],
 'spreadk':[(20,20,28),(32,32,42),(48,48,60),(68,68,82),(98,96,108),(140,136,140)],
 'label':[(150,140,110),(186,176,146),(212,204,176),(230,224,200),(240,236,216)],
 'labely':[(140,110,20),(186,152,32),(220,190,60),(238,214,110),(246,232,160)],
 'brk':[(72,76,90),(106,110,122),(140,142,150),(170,170,174),(198,196,194)],
 'xtal':[(70,74,90),(110,114,128),(150,152,162),(186,186,190),(214,212,208)],
 'regk':[(18,18,26),(30,30,40),(46,46,58),(66,66,80),(96,94,106)],
 'capt':[(110,80,10),(160,118,20),(200,156,40),(226,190,80)],
 'capb':[(14,30,76),(24,52,120),(40,84,166),(80,124,204)],
})
def pcb(ic,x0,y0,x1,y1,rp,seed,traces=40,gain=.5):
    ic.rect(x0,y0,x1,y1,rp,.45,gain,'pcb',band=.6); r=R[rp]
    for i in range(traces):
        h=zlib.crc32(f"{seed}:t{i}".encode()); x=x0+3+h%max(1,(x1-x0-6)); y=y0+3+(h>>8)%max(1,(y1-y0-6)); L=3+(h>>16)%6
        for k in range(L):
            xx,yy=(x+k,y) if (h>>24)&1 else (x,y+k)
            if x0+2<=xx<=x1-2 and y0+2<=yy<=y1-2 and ic.px[yy][xx] in r:
                j=r.index(ic.px[yy][xx])
                if j>0: ic.px[yy][xx]=r[j-1]
def fingers(ic,x0,x1,y0,y1,rp,notches=(),pitch=2):
    r=R[rp]
    for x in range(x0,x1+1):
        if any(a<=x<=a+w-1 for a,w in notches): continue
        on=(x-x0)%pitch==0
        for y in range(y0,y1+1):
            v=(.55+.35*ic.key(x,y)+(.25 if y==y0 else 0)-(.15 if y==y1 else 0)) if on else .1
            ic.put(x,y,ic.q(r,v,x,y,.3),'pin')
def notch(ic,x,w,y1,h):
    for xx in range(x,x+w):
        for yy in range(y1-h+1,y1+1): ic.px[yy][xx]=K.BG; ic.m[yy][xx]=None
def chip(ic,x0,y0,x1,y1,rp='tsop',leads='',lr='spin',mark=True):
    ic.rect(x0,y0,x1,y1,rp,.38,.55,'chip'); r=R[rp]
    if x1-x0>=5 and y1-y0>=4: ic.put(x0+2,y0+2,r[0],'mark')
    if mark and x1-x0>=9 and y1-y0>=7:
        cy=(y0+y1)//2
        for x in range(x0+3,x1-2):
            if (x-x0)%6<2: ic.put(x,cy,r[-2],'mark')
    l=R[lr]
    if 'h' in leads:
        for x in range(x0+1,x1,2): ic.put(x,y0-1,l[2],'pinbase'); ic.put(x,y1+1,l[1],'pinbase')
    if 'v' in leads:
        for y in range(y0+1,y1,2): ic.put(x0-1,y,l[2],'pinbase'); ic.put(x1+1,y,l[1],'pinbase')
def dip(ic,x0,y0,x1,y1,body,pinr,npins,lid=None,ph=4):
    """top-down DIP: body plus pin combs above/below"""
    n=npins//2; L=x1-x0+1; pitch=max(3,L//n); first=x0+(L-pitch*n)//2+1
    pw=2 if pitch<=4 else pitch-2
    ic.comb(x0,x1,y0-ph,y0-1,pitch,pw,pinr,'T',base=1,first=first)
    ic.comb(x0,x1,y1+1,y1+ph,pitch,pw,pinr,'B',base=1,first=first)
    ic.rect(x0,y0,x1,y1,body,.42,.6,'chip'); r=R[body]; cy=(y0+y1)//2
    for dy in (-1,0,1): ic.put(x0,cy+dy,r[0],'mark')
    ic.put(x0+1,cy,r[0],'mark')
    if lid:
        lx0=x0+(x1-x0)//3; lx1=x1-(x1-x0)//3; ly0=y0+(y1-y0)//4+1; ly1=y1-(y1-y0)//4-1
        ic.rect(lx0,ly0,lx1,ly1,lid,.5,.7,'lid'); ic.streak(lx0,ly0,lx1,ly1,lid,2,2,'lid')
    else:
        if y1-y0>=9:
            ic.put(x0+3,y1-3,r[0],'mark')
            for x in range(x0+5,x1-4):
                if (x-x0)%5<3: ic.put(x,y0+3,r[-2],'mark')
def caps(ic,pts,rp='capt'):
    for x,y in pts: ic.rect(x,y,x+2,y+1,rp,.5,.6,'cap',bev=False)
def resist(ic,x,y,n,rp='regk'):
    for i in range(n): ic.put(x+2*i,y,R[rp][3],'res'); ic.put(x+2*i,y+1,R[rp][1],'res')
