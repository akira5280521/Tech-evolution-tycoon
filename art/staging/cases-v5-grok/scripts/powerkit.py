"""v5 SotN power icon kit (SCRATCH, Grok Game Dev, Dec 12 2026). Built on coolkit/storagekit/cpukit.
Straight-on only. PC PSUs: the FAN FACE straight-on (rear fan face for XT/AT/early ATX, bottom fan face in plan for
2004+ ATX/SFX, cable end on the RIGHT). No text: 80 Plus tier = tiny abstract badge block. Seeds: zlib.crc32 only."""
import math
from coolkit import *
import coolkit as CK
NEW2={
 'cat':[(196,146,10),(206,154,14),(216,162,18),(228,170,22)],
 'tit':[(100,112,116),(108,120,124),(118,130,134),(130,140,142)],
 'plat':[(150,160,176),(160,170,184),(170,180,188),(182,188,190)],
 'zinc':[(150,140,100),(160,148,108),(170,156,116),(182,164,124)],
}
R.update(NEW2)
for k in NEW2: HI[k]=CK._hi(NEW2[k])
def iec(ic,x,y,male=True,tag='iec'):
    """C14 inlet (male) / C13 outlet: 11x8 dark block, cut top corners, 3 pin pixels"""
    body(ic,x,y,x+10,y+7,'blk',tag+str(x),gain=.4,base=.45)
    for yy in range(y+2,y+6):
        for xx in range(x+2,x+9):
            if yy==y+2 and xx in (x+2,x+8): continue
            ic.put(xx,yy,R['pdk'][0] if male else R['blk'][2],tag+'in')
    c=R['nk'][2] if male else R['pdk'][0]
    for xx,yy in ((x+3,y+4),(x+5,y+3),(x+7,y+4)): ic.put(xx,yy,c,tag+'p'); ic.put(xx,yy+1,c,tag+'p')
def rocker(ic,x,y,rp='blk',w=5,h=8):
    body(ic,x,y,x+w-1,y+h-1,rp,'rk%d'%x,gain=.4)
    for yy in range(y+1,y+h//2):
        for xx in range(x+1,x+w-1): ic.px[yy][xx]=HI[rp][0]
def slider(ic,x,y):
    body(ic,x,y,x+5,y+7,'blk','sl%d'%x,gain=.3); body(ic,x+1,y+1,x+4,y+4,'red','slr%d'%x,gain=.3)
def badge(ic,x,y,rp,w=8,h=6):
    body(ic,x,y,x+w-1,y+h-1,rp,'badge',gain=.4)
    for xx in range(x+2,x+w-2): ic.px[y+h//2][xx]=R[rp][0]
def wire_guard(ic,cx,cy,ro,rp='alu',step=4):
    for r_ in range(4,ro+1,step): ring(ic,cx,cy,r_,lambda x,y,a:(HI[rp][0] if ic.key(x,y)>0 else R[rp][2]),'guard')
    for a in (45,135,225,315):
        for d in range(3,ro):
            x=int(round(cx+d*math.cos(math.radians(a)))); y=int(round(cy+d*math.sin(math.radians(a))))
            if d%2==0: ic.put(x,y,R[rp][1],'guard')
def hex_grille(ic,cx,cy,ro,rp):
    r=R[rp]
    for y in range(cy-ro,cy+ro+1):
        for x in range(cx-ro,cx+ro+1):
            if (x-cx)**2+(y-cy)**2>ro*ro+ro*.4: continue
            row=(y-cy)%3; off=2 if ((y-cy)//3)%2 else 0
            if row==0 or (x-cx+off)%4==0: ic.put(x,y,ic.q(r,.5+.6*ic.key(x,y),x,y,.5),'mesh')
def slot_grille(ic,cx,cy,ro,rp):
    r=R[rp]
    for y in range(cy-ro,cy+ro+1):
        if (y-cy)%3: continue
        for x in range(cx-ro,cx+ro+1):
            if (x-cx)**2+(y-cy)**2<=ro*ro+ro*.4: ic.put(x,y,ic.q(r,.5+.6*ic.key(x,y),x,y,.5),'mesh')
def stamp_grille(ic,cx,cy,ro,rp,hole='pdk'):
    disc(ic,cx,cy,ro,rp,'plate',gain=.7)
    for y in range(cy-ro+2,cy+ro-1):
        for x in range(cx-ro+2,cx+ro-1):
            d=math.hypot(x-cx,y-cy)
            if d<ro-2 and d>6 and (x-cx)%3==0 and (y-cy)%3==0:
                ic.put(x,y,R[hole][1],'hole'); ic.put(x+1,y,R[hole][0],'hole')
    for y in range(cy-3,cy+4):
        for x in range(cx-3,cx+4):
            if (x-cx)**2+(y-cy)**2<=10: ic.put(x,y,R[rp][1] if x+y>cx+cy else R[rp][3],'plc')
def psu_fan(ic,cx,cy,ro,grille,body_rp,blade='gun',hub='gun',grp=None,n=7):
    fan(ic,cx,cy,ro,frame=body_rp,blade=blade,hub=hub,n=n,shape=None,lip=True,tag='pf')
    g=grp or body_rp
    if grille=='wire': wire_guard(ic,cx,cy,ro,g)
    elif grille=='hex': hex_grille(ic,cx,cy,ro,g)
    elif grille=='slot': slot_grille(ic,cx,cy,ro,g)
    elif grille=='stamp': stamp_grille(ic,cx,cy,ro,g)
    disc(ic,cx,cy,max(3,ro//5),hub,'hubc')
def bundle(ic,x0,x1,y,w,rp,plug='wlab',pw=6,ph=None):
    tubeH(ic,x0,x1-pw,y,w,rp,'bun'); ribs(ic,'bun',rp,'h',3)
    ph=ph or w+4; body(ic,x1-pw+1,y-(ph-w)//2,x1,y-(ph-w)//2+ph-1,plug,'plug',gain=.4)
def cable16(ic,x0,x1,y,down=False):
    tubeH(ic,x0,x1-7,y,3,'blk','c16')
    body(ic,x1-6,y-3,x1,y+5,'blk','p16',gain=.5,base=.55)
    for yy in range(y-1,y+4,2): ic.put(x1-4,yy,R['gf'][2],'pin16'); ic.put(x1-2,yy,R['gf'][1],'pin16')
def top_psu(ic,L,H=66,rp='blk',ro=25,grille='hex',grp=None,blade='gun',hub='gun',badge_rp='gf',extra=0,yc=64,fanx=None,base=.55,gain=.9,fdy=0):
    """bottom-fan PSU in plan: body LxH px, fan centred, cable end right; returns (x0,y0,x1,y1)"""
    x0=64-(L+extra)//2; x1=x0+L-1; y0=yc-H//2; y1=y0+H-1
    body(ic,x0,y0,x1,y1,rp,'case',rad=2,base=base,gain=gain)
    # recessed seam just inside the edge
    for x in range(x0+3,x1-2): ic.px[y0+3][x]=R[rp][0]
    for y in range(y0+3,y1-2): ic.px[y][x0+3]=R[rp][0]
    cx=fanx if fanx is not None else x0+3+ro+ (L-6-2*ro)//3
    psu_fan(ic,cx,(y0+y1)//2+fdy,ro,grille,rp,blade,hub,grp)
    if badge_rp: badge(ic,x1-11,y0+6,badge_rp)
    return x0,y0,x1,y1
def rear_psu(ic,x0,y0,x1,y1,rp,base=.55,gain=.9):
    body(ic,x0,y0,x1,y1,rp,'case',rad=1,base=base,gain=gain)
    for x in range(x0+2,x1-1): ic.px[y0+2][x]=R[rp][0]
def stripe(ic,x0,y0,x1,y1,rp,tag='stripe'):
    body(ic,x0,y0,x1,y1,rp,tag,gain=.5,rad=0)
