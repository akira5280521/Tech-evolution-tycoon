"""v5 SotN storage icon engine (SCRATCH, Grok Game Dev, Dec 11 2026). Built on cpukit (finish: tinted ink,
BR slab + cool rim, colour balance 50-57). Each material ramp = 4 hue-shifted steps inside ONE //48 colour family
(one bold region at 64 px); TL bevel/rim colours sit outside the family on purpose. Seeds: zlib.crc32 only. No text."""
import math, zlib
import cpukit as K
from cpukit import Icon, R
B4=K.B4; BG=K.BG
R.update({
 'alu':[(148,150,158),(160,162,170),(172,174,180),(184,186,190)],
 'alud':[(98,100,112),(108,110,122),(120,122,132),(132,134,142)],
 'cast':[(146,136,104),(156,146,112),(166,154,120),(178,164,128)],
 'gun':[(50,54,66),(58,62,74),(68,72,84),(80,84,94)],
 'blk':[(20,20,30),(26,26,36),(32,32,42),(40,40,46)],
 'wlab':[(196,198,204),(206,208,212),(218,218,220),(230,228,226)],
 'cream':[(196,192,148),(206,200,156),(216,210,164),(226,218,172)],
 'tan':[(146,134,98),(156,144,106),(166,152,114),(178,162,122)],
 'pg':[(14,52,28),(20,62,34),(26,74,40),(34,86,44)],
 'gf':[(196,150,52),(206,160,60),(218,170,68),(230,182,80)],
 'ibmb':[(50,74,112),(58,82,122),(66,90,132),(74,98,140)],
 'gry':[(150,148,140),(160,158,150),(170,168,160),(182,180,170)],
 'cu':[(110,56,20),(120,64,26),(132,74,32),(142,84,38)],
 'red':[(150,26,30),(162,32,34),(174,38,38),(186,44,44)],
 'labb':[(20,110,196),(28,118,206),(36,128,216),(44,138,228)],
 'laby':[(196,156,20),(206,166,28),(218,176,36),(230,186,44)],
 'lav':[(150,110,160),(160,118,170),(170,126,180),(182,134,190)],
 'smk':[(100,104,112),(108,112,120),(118,122,130),(130,134,140)],
 'grn':[(30,150,60),(40,162,70),(50,174,80),(60,186,90)],
 'beige':[(204,196,176),(212,204,184),(220,212,192),(230,220,200)],
})
HI={'alu':[(204,204,208),(226,224,220)],'alud':[(156,158,166),(186,186,190)],'cast':[(200,188,150),(222,212,176)],
 'gun':[(112,116,126),(150,152,158)],'blk':[(76,76,90),(116,116,128)],'wlab':[(238,236,232),(246,244,238)],
 'cream':[(236,230,196),(244,240,214)],'tan':[(200,186,146),(222,208,170)],'pg':[(56,116,64),(92,150,92)],
 'gf':[(240,200,110),(248,222,150)],'ibmb':[(100,128,170),(140,166,200)],'gry':[(204,202,192),(226,224,214)],
 'cu':[(176,110,60),(206,146,92)],'red':[(214,84,70),(236,130,110)],'labb':[(80,160,236),(130,190,240)],
 'laby':[(240,206,90),(246,224,140)],'lav':[(200,160,206),(220,190,224)],'smk':[(158,162,168),(186,188,192)],
 'grn':[(110,210,130),(160,230,170)],'beige':[(238,232,214),(246,242,228)]}
def C(): return Icon((20,20,105,105))
def _in(x,y,x0,y0,x1,y1,rad):
    if rad<=0: return True
    cx=min(max(x,x0+rad),x1-rad); cy=min(max(y,y0+rad),y1-rad)
    return (x-cx)**2+(y-cy)**2<=rad*rad+rad*.6
def bev(ic,tag,rp,x0,y0,x1,y1,tl=True,br=True):
    r=R[rp]; hi=HI[rp]; T=lambda x,y: 0<=x<128 and 0<=y<128 and ic.m[y][x]==tag
    ch={}
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if not T(x,y): continue
            if tl and (not T(x-1,y) or not T(x,y-1)): ch[(x,y)]=hi[1]
            elif tl and (not T(x-2,y) or not T(x,y-2)): ch[(x,y)]=hi[0]
            elif br and (not T(x+1,y) or not T(x,y+1)): ch[(x,y)]=r[0]
    for (x,y),c in ch.items(): ic.px[y][x]=c
def body(ic,x0,y0,x1,y1,rp,tag,rad=0,base=.5,gain=.7,tl=True,cut=0):
    r=R[rp]
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if not _in(x,y,x0,y0,x1,y1,rad): continue
            if cut and (x1-x)+(y-y0)<cut: continue
            ic.put(x,y,ic.q(r,base+gain*ic.key(x,y),x,y,.5),tag)
    bev(ic,tag,rp,x0,y0,x1,y1,tl)
def disc(ic,cx,cy,rad,rp,tag,base=.5,gain=.8):
    r=R[rp]; x0,y0,x1,y1=int(cx-rad),int(cy-rad),int(cx+rad),int(cy+rad)
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if (x-cx)**2+(y-cy)**2<=rad*rad+rad*.35:
                u=((cx-x)+(cy-y))/(2*rad+1); ic.put(x,y,ic.q(r,base+gain*u,x,y,.5),tag)
    bev(ic,tag,rp,x0,y0,x1,y1)
def ring(ic,cx,cy,rad,col,tag='ring',w=1,arc=None):
    for y in range(int(cy-rad)-1,int(cy+rad)+2):
        for x in range(int(cx-rad)-1,int(cx+rad)+2):
            d=math.hypot(x-cx,y-cy)
            if rad-w<d<=rad:
                a=math.degrees(math.atan2(y-cy,x-cx))%360
                if arc and not (arc[0]<=a<=arc[1]): continue
                c=col(x,y,a) if callable(col) else col
                ic.put(x,y,c,tag)
def hline(ic,x0,x1,y,c,tag='ln'):
    for x in range(x0,x1+1): ic.put(x,y,c,tag)
def vline(ic,x,y0,y1,c,tag='ln'):
    for y in range(y0,y1+1): ic.put(x,y,c,tag)
def screw(ic,x,y):
    ic.put(x,y,R['gun'][3],'scr'); ic.put(x+1,y,R['gun'][1],'scr'); ic.put(x,y+1,R['gun'][1],'scr'); ic.put(x+1,y+1,R['blk'][1],'scr')
def hub(ic,cx,cy,rad=6,rp='alu'):
    disc(ic,cx,cy,rad,rp,'hub'); ring(ic,cx,cy,rad+1,R['gun'][0],'hubr')
    for a in (30,150,270):
        x=int(round(cx+(rad-2)*math.cos(math.radians(a)))); y=int(round(cy+(rad-2)*math.sin(math.radians(a)))); screw(ic,x,y)
    ic.put(cx,cy,HI[rp][1],'hubc')
def pins_v(ic,x0,x1,y0,y1,on,off,tag='pin'):
    for y in range(y0,y1+1):
        for x in range(x0,x1+1): ic.put(x,y,on if y%2==1 else off,tag)
def hdr(ic,x0,x1,y0,y1,shell='blk',pin='gf'):
    body(ic,x0,y0,x1,y1,shell,'hdr'+str(y0),gain=.4)
    for y in range(y0+2,y1-1,2):
        for x in range(x0+2,x1-1,2): ic.put(x,y,R[pin][2] if (x+y)%4 else R[pin][1],'hpin')
def molex(ic,x0,y0,y1):
    body(ic,x0,y0,x0+5,y1,'wlab','mlx',gain=.3)
    for y in range(y0+2,y1-1,3): ic.put(x0+2,y,R['gun'][1],'mlxh'); ic.put(x0+3,y,R['gun'][0],'mlxh')
def fingers_v(ic,x0,x1,y0,y1,notch=()):
    for y in range(y0,y1+1):
        if any(a<=y<=b for a,b in notch): continue
        for x in range(x0,x1+1):
            on=y%2==1
            ic.put(x,y,(R['gf'][2] if x==x0 else R['gf'][1]) if on else R['pg'][0],'fing')
def plate(ic,x0,y0,x1,y1,rp='wlab',tag='label',bars=True):
    body(ic,x0,y0,x1,y1,rp,tag,gain=.35)
    if bars and y1-y0>=10:
        r=R[rp]
        for yy in range(y0+4,y1-2,4):
            for x in range(x0+3,x1-2):
                if (x-x0)%9<5: ic.px[yy][x]=r[0]
