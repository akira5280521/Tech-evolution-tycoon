"""Batch 2B (2003+, 28 DIMMs) v5 SotN. New file so the 34 locked Batch 2A icons are never touched.
Front elevation, fingers down, 86 px = 133 mm DIMM length. Big landmarks (PCB, heatspreader, fingers, label/plate/RGB)
each stay inside ONE //48 colour family; TL bevel/rim colours sit outside the family on purpose.
Fingers: 'on' columns on odd x (PIL NEAREST 128->64 samples odd columns), right half softened one dithered step."""
from specs_r2 import *
R.update({
 'cu':[(150,62,26),(162,72,32),(174,82,38),(186,92,44)],          # copper  (3,1,0)
 'alu':[(148,150,158),(160,162,170),(172,174,180),(184,186,190)],  # aluminium (3,3,3)
 'gun':[(52,56,66),(60,64,74),(70,74,84),(82,86,94)],              # gunmetal (1,1,1)
 'blk':[(20,20,28),(26,26,34),(32,32,42),(40,40,46)],              # black anodised (0,0,0)
 'red':[(150,26,30),(162,32,34),(174,38,38),(186,44,44)],          # red anodised (3,0,0)
 'sblu':[(20,60,150),(28,70,160),(36,80,170),(44,90,182)],         # blue anodised (0,1,3)
 'gold2':[(200,150,20),(210,160,26),(222,170,34),(232,180,40)],    # gold anodised (4,3,0)
 'wht':[(196,198,204),(206,208,212),(218,218,220),(230,228,226)],  # white (4,4,4)
 'pk2':[(8,14,20),(12,20,26),(18,26,32),(24,32,40)],               # black PCB (0,0,0)
 'pem':[(12,60,52),(16,70,60),(22,80,68),(28,90,78)],              # emerald server PCB (0,1,1)
 'labb':[(20,110,196),(28,118,206),(36,128,216),(44,138,228)],     # blue label (0,2,4)
 'labd':[(56,58,68),(64,66,76),(72,74,86),(84,86,94)],             # dark plate (1,1,1)
 'yel':[(200,166,20),(210,176,26),(222,186,34),(232,190,40)],      # yellow accent (4,3,0)
 'rcd':[(104,106,116),(114,116,126),(126,128,136),(138,140,142)],  # RCD / AMB lid grey (2,2,2)
 'fbga':[(18,18,26),(28,28,38),(40,40,52),(56,56,70),(80,78,92),(112,110,120)],
})
HI.update({'cu':[(214,128,70),(236,170,110)],'alu':[(206,206,208),(228,226,222)],'gun':[(116,120,128),(156,158,162)],
 'blk':[(80,80,92),(120,120,130)],'red':[(214,84,70),(236,130,110)],'sblu':[(80,130,210),(130,170,230)],
 'gold2':[(240,170,80),(248,204,130)],'wht':[(238,236,232),(246,244,238)],'pk2':[(54,62,72),(84,92,100)],
 'pem':[(52,124,108),(88,156,136)],'pg1':HI['pg1'],'pkg':HI['pkg']})
NOTCH={'ddr':48,'ddr2':40,'ddr3':34,'ddr4':41,'ddr5':44}
def fing(ic,xa,xb,y0,y1,notchx,curve,soft=.6):
    r=R['gf']; mid=(xa+xb)//2; span=xb-xa
    for x in range(xa,xb+1):
        if notchx<=x<=notchx+1: continue
        on=(x%2==1); edge=(x-xa)<span*.14 or (xb-x)<span*.14
        for y in range(y0,y1+1):
            if curve and edge and y==y1: continue     # DDR4/DDR5 curved edge: ends 1 px shorter, centre pins longer
            if not on: ic.put(x,y,DK['gf'],'pin'); continue
            i=2 if y==y0 else (0 if y==y1 else 1+((B4[y%4][x%4])>7))
            if x>mid and B4[y%4][x%4]/16 < (x-mid)/max(1,xb-mid)+soft: i=max(0,i-1)
            ic.put(x,y,r[i],'pin')
    for y in range(y0-1,y1+1): ic.px[y][notchx]=K.BG; ic.m[y][notchx]=None; ic.px[y][notchx+1]=K.BG; ic.m[y][notchx+1]=None
def spreader(ic,x0,x1,top,ybot,rp,tag='spread'):
    """top: list of per-column top y (len x1-x0+1). Lit TL, deep BR, in-family body, out-of-family TL rim."""
    r=R[rp]; hi=HI[rp]
    for i,x in enumerate(range(x0,x1+1)):
        for y in range(top[i],ybot+1):
            v=.5+.6*ic.key(x,y); c=ic.q(r,v,x,y,.5)
            if x==x1 or y==ybot: c=r[0]
            ic.put(x,y,c,tag)
        ic.px[top[i]][x]=hi[1] if x<x1 else r[0]
        if top[i]+1<=ybot and x<x1: ic.px[top[i]+1][x]=hi[0] if (x+top[i])%2==0 or x<(x0+x1)//2 else ic.px[top[i]+1][x]
    for y in range(min(top),ybot):
        if ic.m[y][x0]==tag: ic.px[y][x0]=hi[1]
        if ic.m[y][x0+1]==tag and y>top[1]: ic.px[y][x0+1]=hi[0]
def prof(kind,x0,x1,ytop,amp=3,pitch=6):
    n=x1-x0+1; out=[]
    for i in range(n):
        u=i/(n-1)
        if kind=='flat': t=ytop
        elif kind=='teeth': t=ytop+(0 if (i//pitch)%2==0 else amp)
        elif kind=='saw': t=ytop+(i%pitch)*amp//pitch
        elif kind=='fins': t=ytop+(0 if i%pitch<pitch-2 else amp)
        elif kind=='step': t=ytop+(amp if u<.22 or u>.78 else 0)
        elif kind=='angle':   # raised centre with 45-degree shoulders
            t=ytop+max(0,amp-i//3) if i<amp*3 else (ytop+amp if i>n-1-amp*3 else ytop)   # lit chamfer left, square step right
        elif kind=='wing': t=ytop+(amp if .38<u<.62 else 0)
        elif kind=='lpx':     # Vengeance-LPX-like angular raised centre
            t=ytop+amp if (u<.18 or u>.82) else (ytop+amp//2 if (u<.26 or u>.74) else ytop)
        else: t=ytop
        out.append(t)
    return out
def fbga(ic,x0,y0,x1,y1): chip2(ic,x0,y0,x1,y1,'fbga','')
def chips(ic,n,xa,xb,y0,y1,gap=2,kind='fbga'):
    w=(xb-xa+1-gap*(n-1))//n
    for i in range(n):
        a=xa+i*(w+gap)
        if kind=='fbga': fbga(ic,a,y0,a+w-1,y1)
        else: chip2(ic,a,y0,a+w-1,y1,'tsop','h')
def rgb(ic,x0,x1,y0,y1,bands):
    """diffuser: Bayer-dithered stepped colour bands along x + 1 px metal bezel; never a flat block"""
    for x in range(x0,x1+1):
        u=(x-x0)/max(1,x1-x0)*(len(bands)-1); i=int(u); f=u-i
        for y in range(y0,y1+1):
            j=min(len(bands)-1,i+(1 if B4[y%4][x%4]/16<f else 0)); b=bands[j]
            k=2 if y==y0+1 else (0 if y==y1 else 1)
            ic.put(x,y,b[k],'rgb')
    for x in range(x0,x1+1): ic.px[y0][x]=R['alu'][3]; ic.m[y0][x]='bezel'
    for y in range(y0,y1+1): ic.px[y][x0]=R['alu'][2]; ic.px[y][x1]=R['gun'][0]
BANDS=[[(150,40,150),(186,60,190),(214,110,222)],[(70,50,170),(96,72,206),(140,120,232)],[(20,110,170),(30,150,206),(110,200,230)],[(30,140,90),(50,180,110),(120,214,150)]]
def build(sp):
    H=sp['H']; ic,x0,y0,x1,y1=C(86,H); fh=5; gen=sp['gen']; nx=x0+NOTCH[gen]
    pr=sp['pcb']; pcb(ic,x0,y0,x1,y1,pr,sp['seed'])
    tl_bevel(ic,x0,y0,x1,y1-fh,HI[pr])
    if gen=='ddr': # side latch cut-outs (DDR1-DDR3 have notched side slots)
        for xx in (x0,x1):
            for y in (y0+H//2,y0+H//2+1): ic.px[y][xx]=K.BG; ic.m[y][xx]=None
    fing(ic,x0+3,x1-3,y1-fh+1,y1,nx,gen in('ddr4','ddr5'))
    yb=y1-fh-2
    for f in sp.get('draw',[]): f(ic,x0,y0,x1,y1,yb)
    return ic
def SPR(rp,kind='flat',dt=0,amp=3,pitch=6,inset=1):
    def f(ic,x0,y0,x1,y1,yb):
        top=prof(kind,x0+inset,x1-inset,y0+dt,amp,pitch); spreader(ic,x0+inset,x1-inset,top,yb,rp)
        # tall spreaders rise above the PCB: anything still PCB above the spreader top is air (ground)
        for i,x in enumerate(range(x0+inset,x1-inset+1)):
            for y in range(y0,top[i]):
                if ic.m[y][x]=='pcb': ic.px[y][x]=K.BG; ic.m[y][x]=None
        if inset<=1:
            for x in (x0,x1):
                for y in range(y0,yb+1):
                    if ic.m[y][x]=='pcb' and y<min(top): ic.px[y][x]=K.BG; ic.m[y][x]=None
    return f
def PL(rp,u0,v0,u1,v1):
    def f(ic,x0,y0,x1,y1,yb): plate(ic,x0+u0,y0+v0,x0+u1,y0+v1,rp)
    return f
def CH(n,u0,u1,v0,v1,gap=2,kind='fbga'):
    def f(ic,x0,y0,x1,y1,yb): chips(ic,n,x0+u0,x0+u1,y0+v0,y0+v1,gap,kind)
    return f
def RCD(u0,v0,w,h,rp='rcd'):
    def f(ic,x0,y0,x1,y1,yb): ic.rect(x0+u0,y0+v0,x0+u0+w-1,y0+v0+h-1,rp,.5,.5,'rcd')
    return f
def PMIC(u0,v0):
    def f(ic,x0,y0,x1,y1,yb):
        fbga(ic,x0+u0,y0+v0,x0+u0+5,y0+v0+5)
        for k in range(3): ic.rect(x0+u0+7,y0+v0+2*k,x0+u0+8,y0+v0+2*k,'capt',.5,.5,'cap',bev=False)
    return f
def RGBB(v0,v1,bands=BANDS,inset=3):
    def f(ic,x0,y0,x1,y1,yb): rgb(ic,x0+inset,x1-inset,y0+v0,y0+v1,bands)
    return f
def ACC(rp,u0,v0,u1,v1):  # accent stripe on a heatspreader (in-family ramp, bevelled)
    def f(ic,x0,y0,x1,y1,yb): ic.rect(x0+u0,y0+v0,x0+u1,y0+v1,rp,.5,.6,'acc')
    return f
SP={
 'm-ddr400':dict(gen='ddr',H=24,pcb='pg1',draw=[SPR('cu','flat',0),PL('labd',30,5,58,12)]),
 'm-ddr2-533':dict(gen='ddr2',H=20,pcb='pg1',draw=[PL('lab4',4,3,24,11),CH(4,28,84,3,11,3)]),
 'm-ddr2-667':dict(gen='ddr2',H=24,pcb='pg1',draw=[SPR('alu','flat',0),ACC('sblu',6,5,78,9)]),
 'm-ddr2':dict(gen='ddr2',H=32,pcb='pk2',draw=[SPR('blk','fins',0,8,5),PL('gun',4,12,50,18)]),
 'm-ddr3-1066':dict(gen='ddr3',H=20,pcb='pkg',draw=[PL('lab4',4,3,24,11),CH(4,28,52,3,11,2),CH(2,62,82,3,11,2)]),
 'm-ddr2-1066':dict(gen='ddr2',H=34,pcb='pk2',draw=[SPR('gold2','flat',9),SPR('alu','fins',0,9,4,inset=18)][::-1]),
 'm-ddr3a':dict(gen='ddr3',H=26,pcb='pk2',draw=[SPR('sblu','saw',0,5,8),PL('labd',8,9,60,15)]),
 'ddr3_2':dict(gen='ddr3',H=20,pcb='pbl',draw=[PL('lab4',4,3,20,11),CH(2,24,40,3,11,2),CH(4,46,82,3,11,2)]),
 'm-ddr3-1866':dict(gen='ddr3',H=30,pcb='pk2',draw=[SPR('red','teeth',0,6,7),PL('blk',34,10,80,17)]),
 'm-ddr3b':dict(gen='ddr3',H=22,pcb='pk2',draw=[SPR('blk','flat',0),ACC('alu',6,4,70,7)]),
 'm-ddr3c':dict(gen='ddr3',H=30,pcb='pk2',draw=[SPR('wht','fins',0,6,3),ACC('red',8,10,76,14)]),
 'm-ddr3-2400':dict(gen='ddr3',H=30,pcb='pk2',draw=[SPR('blk','saw',0,7,10),ACC('red',6,11,64,15)]),
 'ddr4_16':dict(gen='ddr4',H=20,pcb='pk2',draw=[PL('lab4',4,3,24,11),CH(4,28,82,3,11,3)]),
 'ddr4_32':dict(gen='ddr4',H=24,pcb='pem',draw=[CH(4,3,34,2,8,1),RCD(37,3,11,8),CH(4,51,82,2,8,1),CH(9,3,82,10,15,1),PL('lab4',30,1,54,2)][:-1]),
 'm-ddr4a':dict(gen='ddr4',H=20,pcb='pkg',draw=[PL('lab4',4,3,22,10),CH(3,26,48,3,11,2),CH(4,52,82,3,11,2)]),
 'm-ddr4-2400':dict(gen='ddr4',H=26,pcb='pk2',draw=[SPR('gun','step',0,4),PL('blk',14,8,70,15)]),
 'm-ddr4-2666':dict(gen='ddr4',H=26,pcb='pk2',draw=[SPR('wht','angle',0,4),ACC('blk',8,8,78,13)]),
 'm-ddr4-3000':dict(gen='ddr4',H=28,pcb='pk2',draw=[SPR('red','lpx',0,6),PL('blk',16,9,68,15)]),
 'm-ddr4b':dict(gen='ddr4',H=32,pcb='pk2',draw=[SPR('blk','flat',8),RGBB(0,7),ACC('gun',10,14,76,19)]),
 'm-ddr4c':dict(gen='ddr4',H=26,pcb='pk2',draw=[SPR('blk','lpx',0,6),PL('labd',18,9,66,15),ACC('yel',22,11,40,13)]),
 'm-ddr5a':dict(gen='ddr5',H=20,pcb='pk2',draw=[PL('labb',4,3,23,11),CH(2,27,41,3,11,2),PMIC(44,4),CH(3,55,82,3,11,2)]),
 'm-ddr5-5200':dict(gen='ddr5',H=24,pcb='pk2',draw=[SPR('gun','angle',0,5),ACC('alu',10,9,60,11)]),
 'm-ddr5-5600':dict(gen='ddr5',H=24,pcb='pk2',draw=[SPR('sblu','wing',0,3),ACC('alu',6,6,74,8)]),
 'm-ddr5b':dict(gen='ddr5',H=32,pcb='pk2',draw=[SPR('wht','flat',8),RGBB(0,7)]),
 'm-ddr5-6400':dict(gen='ddr5',H=26,pcb='pk2',draw=[SPR('blk','step',0,5),ACC('gold2',8,9,76,13)]),
 'ddr5_64':dict(gen='ddr5',H=24,pcb='pem',draw=[PL('lab4',3,3,22,10),CH(3,25,40,3,10,1),RCD(43,3,9,9),CH(4,55,82,3,10,1),PMIC(4,13)]),
 'm-ddr5c':dict(gen='ddr5',H=34,pcb='pk2',draw=[SPR('gun','lpx',9,4),RGBB(0,8,[BANDS[2],BANDS[1],BANDS[0],BANDS[1],BANDS[2]]),ACC('alu',14,17,72,21)]),
 'ddr5_128':dict(gen='ddr5',H=26,pcb='pem',draw=[SPR('alu','flat',0,inset=2),RCD(38,6,10,8,'gun'),PL('labd',8,6,32,12)]),
}
ORDER2B=['m-ddr400','m-ddr2-533','m-ddr2-667','m-ddr2','m-ddr3-1066','m-ddr2-1066','m-ddr3a','ddr3_2','m-ddr3-1866','m-ddr3b','m-ddr3c','m-ddr3-2400','ddr4_16','ddr4_32','m-ddr4a','m-ddr4-2400','m-ddr4-2666','m-ddr4-3000','m-ddr4b','m-ddr4c','m-ddr5a','m-ddr5-5200','m-ddr5-5600','m-ddr5b','m-ddr5-6400','ddr5_64','m-ddr5c','ddr5_128']
def D():
    out={}
    for k in ORDER2B:
        SP[k]['seed']=k+'2b'
        out[k]=(lambda s=SP[k]: build(s))
    return out
