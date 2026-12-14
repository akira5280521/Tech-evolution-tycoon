"""Round 2 overrides (Andrew, Dec 11 2026 PM). Only these keys change; every other icon stays byte-identical to R1.
Landmark ramps are kept inside one //48 colour family (4 hue-shifted steps each) so PCB, gold fingers and labels
each read as one bold region at 64 px; the TL bevel / highlight colours sit outside the family on purpose."""
from specs_b import *
import specs_b
B4=K.B4
R.update({
 'gf':[(196,150,52),(206,160,60),(218,170,68),(230,182,80)],
 'tf':[(100,102,110),(112,114,120),(124,126,132),(136,138,142)],
 'pg1':[(14,52,28),(20,62,34),(26,74,40),(34,86,44)],
 'pbl':[(16,56,100),(22,66,112),(28,76,124),(36,86,136)],
 'pol':[(56,60,14),(64,70,20),(74,80,26),(84,90,32)],
 'pkg':[(18,100,52),(24,110,60),(30,122,68),(38,134,76)],
 'pbr':[(100,56,20),(110,64,26),(122,74,32),(134,84,40)],
 'lab4':[(196,194,198),(206,204,204),(218,214,208),(230,224,214)],
 'laby':[(196,156,20),(206,166,28),(218,176,36),(230,186,44)],
 'brk2':[(100,102,110),(112,114,122),(124,126,134),(136,138,142)],
 'gpin2':[(150,104,30),(206,158,56),(236,196,96),(248,226,150)],
})
HI={'pg1':[(56,116,64),(92,150,92)],'pbl':[(60,110,170),(104,148,200)],'pol':[(118,124,52),(156,160,84)],
    'pkg':[(70,166,100),(120,196,140)],'pbr':[(170,116,60),(204,156,98)],'pcbb':[(70,110,166),(112,146,192)],
    'pcbe':[(58,130,104),(98,160,132)],'pcbk':[(72,104,82),(110,138,114)]}
DK={'gf':(110,76,26),'tf':(50,52,62)}
def tl_bevel(ic,x0,y0,x1,y1,hi,tags=('pcb',)):
    for x in range(x0,x1):
        for y,c in ((y0,hi[1]),(y0+1,hi[0])):
            if ic.m[y][x] in tags and not (y==y0+1 and x==x0): ic.px[y][x]=c
    for y in range(y0,y1):
        for x,c in ((x0,hi[1]),(x0+1,hi[0])):
            if ic.m[y][x] in tags and not (x==x0+1 and y==y0): ic.px[y][x]=c
def fingers2(ic,xa,xb,y0,y1,fr,notches=(),soft=.25):
    r=R[fr]; xs=xa; mid=(xs+xb)//2
    for x in range(xa,xb+1):
        if any(a<=x<=a+w-1 for a,w in notches): continue
        on=(x%2==1)   # PIL NEAREST 128->64 samples odd columns
        for y in range(y0,y1+1):
            if not on: ic.put(x,y,DK[fr],'pin'); continue
            i=2 if y==y0 else (0 if y==y1 else 1+((B4[y%4][x%4])>7))
            if x>mid and B4[y%4][x%4]/16 < (x-mid)/max(1,xb-mid)+soft: i=max(0,i-1)   # one dithered step softer toward BR
            ic.put(x,y,r[i],'pin')
def chip2(ic,x0,y0,x1,y1,rp='tsop',leads='h'):
    chip(ic,x0,y0,x1,y1,rp,leads)
    r=R[rp]
    for x in range(x0+1,x1): ic.px[y0][x]=r[-1]; ic.m[y0][x]='chiphi'
    for y in range(y0+1,y1): ic.px[y][x0]=r[-2]; ic.m[y][x0]='chiphi'
def stick2(seed,W,H,pr,fr,fh,notches,side=None,dy=0,soft=.25):
    ic,x0,y0,x1,y1=C(W,H,dy); pcb(ic,x0,y0,x1,y1,pr,seed)
    ab=[(x0+a,w) for a,w in notches]
    fingers2(ic,x0+3,x1-3,y1-fh+1,y1,fr,ab,soft)
    for a,w in ab: notch(ic,a,w,y1,fh+1)
    if side=='L':
        for i in range(4):
            for j in range(4-i): ic.px[y1-i][x0+j]=K.BG; ic.m[y1-i][x0+j]=None
    tl_bevel(ic,x0,y0,x1,y1-fh,HI[pr]); return ic,x0,y0,x1,y1
def chiprow(ic,n,xa,xb,y0,y1,gap=2,rp='tsop'):
    w=(xb-xa+1-gap*(n-1))//n
    for i in range(n): a=xa+i*(w+gap); chip2(ic,a,y0,a+w-1,y1,rp)
def plate(ic,x0,y0,x1,y1,rp):
    ic.rect(x0,y0,x1,y1,rp,.5,.5,'label')
def D():
    O={}
    def simm72_4():
        ic,x0,y0,x1,y1=stick2('s724r2',86,24,'pg1','tf',5,[(42,3)],side='L',soft=.6)
        hole(ic,x0+3,y0+5); hole(ic,x1-4,y0+5)
        chiprow(ic,4,x0+8,x0+39,y0+4,y0+13); chiprow(ic,4,x0+47,x1-8,y0+4,y0+13)
        return ic
    def pc66():
        ic,x0,y0,x1,y1=stick2('pc66r2',86,30,'pol','gf',5,[(18,2),(56,2)])
        plate(ic,x0+5,y0+4,x0+26,y0+14,'lab4')
        chiprow(ic,6,x0+31,x1-5,y0+3,y0+16)
        chip(ic,x1-16,y1-11,x1-11,y1-8,'tsop',mark=False); resist(ic,x0+6,y1-9,6)
        return ic
    def pc100():
        ic,x0,y0,x1,y1=stick2('pc100r2',86,24,'pbl','gf',5,[(18,2),(56,2)])
        plate(ic,x0+5,y0+3,x0+26,y0+12,'laby')
        chiprow(ic,4,x0+30,x1-5,y0+3,y0+12,3)
        resist(ic,x0+8,y1-8,6)
        return ic
    def ddr266():
        ic,x0,y0,x1,y1=stick2('d266r2',86,22,'pkg','gf',5,[(48,2)])
        plate(ic,x0+4,y0+3,x0+25,y0+11,'lab4')
        for i,xa in enumerate((x0+29,x0+43,x0+59,x0+73)): chip2(ic,xa,y0+4,xa+11,y0+10,'tsop')
        return ic
    def cpq1():
        ic,x0,y0,x1,y1=C(86,30,2); pcb(ic,x0,y0,x1-5,y1-5,'pbr','cpq1r2')
        ta=x0+5; tb=x0+68; pcb(ic,ta,y1-6,tb,y1,'pbr','cpq1t',0)
        fingers2(ic,ta+1,tb-1,y1-3,y1,'gf',[(x0+30,2)]); notch(ic,x0+30,2,y1,4)
        ic.rect(x1-5,y0-3,x1,y1-6,'brk2',.5,.4,'brk')
        tl_bevel(ic,x0,y0,x1-5,y1-5,HI['pbr'])
        chiprow(ic,5,x0+5,x0+70,y0+4,y0+11,3)
        resist(ic,x0+8,y0+16,10)
        return ic
    def cpq2():
        ic,x0,y0,x1,y1=C(86,46,0)
        pcb(ic,x0,y0+10,x1-5,y1-5,'pbr','cpq2r2')
        ta=x0+5; tb=x0+68; pcb(ic,ta,y1-6,tb,y1,'pbr','cpq2t',0)
        fingers2(ic,ta+1,tb-1,y1-3,y1,'gf',[(x0+30,2)]); notch(ic,x0+30,2,y1,4)
        ic.rect(x1-5,y0+7,x1,y1-6,'brk2',.5,.4,'brk')
        tl_bevel(ic,x0,y0+10,x1-5,y1-5,HI['pbr'])
        # stacked daughterboard (green) rising above the main card: stepped silhouette
        pcb(ic,x0+3,y0,x0+50,y0+20,'pkg','cpq2d'); tl_bevel(ic,x0+3,y0,x0+50,y0+20,HI['pkg'])
        chiprow(ic,4,x0+7,x0+47,y0+4,y0+10,2); chiprow(ic,4,x0+7,x0+47,y0+13,y0+18,2)
        for x in range(x0+6,x0+48,2): ic.put(x,y0+21,R['gpin2'][2],'pinbase')
        chiprow(ic,3,x0+54,x1-9,y0+14,y0+22,2)
        chiprow(ic,6,x0+5,x1-9,y0+28,y0+34,2)
        return ic
    def dipx(ic,x0,y0,x1,y1,body,pinr,npins,lid=None,ph=6,bevel=False):
        n=npins//2; L=x1-x0+1; pitch=max(3,L//n); first=x0+(L-pitch*n)//2+1; first+=1-first%2
        pw=max(2,pitch//2+(1 if pitch%2 else 0))
        ic.comb(x0,x1,y0-ph,y0-1,pitch,pw,pinr,'T',base=1,first=first)
        ic.comb(x0,x1,y1+1,y1+ph,pitch,pw,pinr,'B',base=1,first=first)
        ic.rect(x0,y0,x1,y1,body,.42,.6,'chip'); r=R[body]; cy=(y0+y1)//2
        if bevel:
            for x in range(x0,x1): ic.px[y0][x]=r[-1]; ic.px[y0+1][x]=r[-2] if (x+y0)%2 else r[-1]
            for y in range(y0,y1): ic.px[y][x0]=r[-1]; ic.px[y][x0+1]=r[-2]
        for dy in (-1,0,1): ic.put(x0,cy+dy,r[0],'mark')
        ic.put(x0+1,cy,r[0],'mark')
        if lid:
            lx0=x0+(x1-x0)//3; lx1=x1-(x1-x0)//3; ly0=y0+(y1-y0)//4+1; ly1=y1-(y1-y0)//4-1
            ic.rect(lx0,ly0,lx1,ly1,lid,.5,.7,'lid'); ic.streak(lx0,ly0,lx1,ly1,lid,2,2,'lid')
        elif y1-y0>=9:
            for x in range(x0+5,x1-4):
                if (x-x0)%5<3: ic.put(x,y0+4,r[-3],'mark')
    def d2102():
        ic=Icon((28,40,99,86)); dipx(ic,30,49,97,77,'cerw','gpin2',16,lid='lidg'); return ic
    def d2107():
        ic=Icon((22,44,104,82)); dipx(ic,21,50,105,76,'cerv','gpin2',22,lid='lidg',ph=6); return ic
    def d4096():
        ic=Icon((30,40,97,86)); dipx(ic,32,48,95,78,'tsop','spin',16,ph=5,bevel=True); return ic
    def d4027():
        ic=Icon((30,28,98,100))
        dipx(ic,34,30,93,52,'cerdk','gpin',16,ph=5,bevel=True); dipx(ic,34,72,93,94,'cerdk','gpin',16,ph=5,bevel=True); return ic
    def d4116():
        ic=Icon((22,26,106,102))
        for x in (24,68):
            for y in (32,74): dipx(ic,x,y,x+36,y+18,'tsop','spin',16,ph=4,bevel=True)
        return ic
    def d41256():   # 9-chip parity bank (3x3), horizontal packages: reads unlike the 4 tall 4164s
        ic=Icon((22,22,106,106))
        for i in range(3):
            for j in range(3):
                x=23+i*29; y=27+j*28; dipx(ic,x,y,x+23,y+11,'black','spin',16,ph=3,bevel=True)
        return ic
    def wrap(key,box,hi,extra=None):
        def f():
            ic=specs_b.B()[key](); x0,y0,x1,y1=box; tl_bevel(ic,x0,y0,x1,y1,hi)
            if extra: extra(ic)
            return ic
        return f
    def ddr333_extra(ic):
        x0,y0,x1,y1=20,52,105,73
        for x in range(x0+3,x1-3): ic.px[y0+1][x]=R['spreadk'][5] if ic.m[y0+1][x]=='spread' else ic.px[y0+1][x]
        for y in range(y0+2,y1-7):
            if ic.m[y][x0+3]=='spread': ic.px[y][x0+3]=R['spreadk'][4]
    O.update({'m-simm72-4':simm72_4,'m-pc66':pc66,'m-pc100':pc100,'m-ddr266':ddr266,'m-cpq1':cpq1,'m-cpq2':cpq2,
      'm-2102':d2102,'m-2107':d2107,'m-4096':d4096,'m-4027':d4027,'m-4116':d4116,'m-41256':d41256,
      'm-simm4':wrap('m-simm4',(27,51,98,69),HI['pcbb']),'m-a1200-chip':wrap('m-a1200-chip',(21,31,104,94),HI['pcbe']),
      'm-ddr333':wrap('m-ddr333',(20,52,105,68),HI['pcbk'],ddr333_extra)})
    return O
