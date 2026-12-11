"""Per-CPU specs (75 reference photos -> 75 icons). Geometry from real package mm; layout from each photo."""
from pkgs import dip,quad,pga,lga,board,span,sq
from cpukit import Icon,R,INK
def pads4(c,ramp='rubber',r=3,ins=.13):
    x0,y0,x1,y1=c.geo; dx=int((x1-x0)*ins); dy=int((y1-y0)*ins)
    for cx,cy in ((x0+dx,y0+dy),(x1-dx,y0+dy),(x0+dx,y1-dy),(x1-dx,y1-dy)): c.dot(cx,cy,r,ramp,.35,.5,'pad')
def die(c,fw,fh,ramp='die',dx=0,dy=0):
    x0,y0,x1,y1=c.geo; w=int((x1-x0)*fw); h=int((y1-y0)*fh); cx=(x0+x1)//2+dx; cy=(y0+y1)//2+dy
    c.rect(cx-w//2-1,cy-h//2-1,cx+w//2+1,cy+h//2+1,'cerdk',.3,.2,'dieframe')
    c.rect(cx-w//2,cy-h//2,cx+w//2,cy+h//2,ramp,.5,.7,'die')
    c.streak(cx-w//2,cy-h//2,cx+w//2,cy+h//2,ramp,max(1,w//2),2,'die')
    return (cx-w//2,cy-h//2,cx+w//2,cy+h//2)
def bridges(c,box,n=6):
    x0,y0,x1,y1=box
    for i in range(n): c.put(x0+2+i*2,y1+3,R['gold'][3],'br'); c.put(x0+2+i*2,y1+4,R['gold'][1],'br')
def chipblk(c,x0,y0,x1,y1,ramp='black',legs=True):
    if legs:
        for x in range(x0+1,x1,2): c.put(x,y0-1,R['spin'][2],'leg'); c.put(x,y1+1,R['spin'][1],'leg')
    c.rect(x0,y0,x1,y1,ramp,.45,.5,'chip')
def smd(c,x0,y0,n,cols,step=3,ramp='cap'):
    for i in range(n):
        x=x0+(i%cols)*step; y=y0+(i//cols)*step; c.rect(x,y,x+1,y,ramp,.6,.3,'smd',bev=False)
S={}
def reg(k):
    def d(f): S[k]=f; return f
    return d
# ---- DIP era (horizontal, notch left; 40-pin 52.6 mm, 64-pin 81.5 mm) ----
S['c-8080']=lambda:dip('c-8080',20,'cergrey','gpin',25,lid=(.56,.22,.64,'gold'),stripe=True,shoulder=True)
S['c-6800']=lambda:dip('c-6800',20,'cerpur','gpin',25,lid=(.55,.20,.62,'gold'),stripe=True,shoulder=True)
S['c-6502']=lambda:dip('c-6502',20,'black','spin',23,dimples=((.12,3),(.88,3)))
S['c-tms9900']=lambda:dip('c-tms9900',32,'black','spin',24,dimples=((.2,5),(.8,5)))
S['c-z80']=lambda:dip('c-z80',20,'black','spin',23,dimples=((.07,2),))
S['c-8086']=lambda:dip('c-8086',20,'char','spin',24,seam=True,shoulder=True)
S['c-6809']=lambda:dip('c-6809',20,'black','spin',23,dimples=((.1,2),(.9,2)))
S['c-8088']=lambda:dip('c-8088',20,'black','spin',23,plaque=(.30,.74))
S['c-68000']=lambda:dip('c-68000',32,'cerpur','gpin',24,lid=(.5,.13,.5,'gold'),stripe=True,shoulder=True)
S['f-8087']=lambda:dip('f-8087',20,'cerdk','gpin',25,lid=(.62,.30,.86,'gold'),stripe=True,shoulder=True)
S['f-287']=lambda:dip('f-287',20,'black','spin',25,shoulder=True,dimples=((.9,2),))
S['c-6510']=lambda:dip('c-6510',20,'black','spin',23,dimples=((.13,2),))
S['c-v20']=lambda:dip('c-v20',20,'char','spin',23,seam=True)
S['c-65c816']=lambda:dip('c-65c816',20,'black','spin',23,dimples=((.5,2),))
S['c-8502']=lambda:dip('c-8502',20,'black','spin',23,dimples=((.1,2),(.88,2)))
# ---- quad leaded ----
S['c-286']=lambda:quad('c-286',24.2,'black','spin',5)
S['c-68020']=lambda:quad('c-68020',28,'black','spin',6)
S['c-arm2']=lambda:quad('c-arm2',30,'black','spin',5)
S['c-386sx']=lambda:quad('c-386sx',25,'black','spin',6,bump=True)
@reg('c-ppc601')
def _():
    c=quad('c-ppc601',40,'blueteal','gpin',5,dot=False); die(c,.22,.22,'diebr'); return c
# ---- ceramic PGA ----
S['c-386']=lambda:pga('c-386',37,'cerlil',tri='TL')
S['f-387']=lambda:pga('f-387',27,'cergrey',tri='TL')
@reg('c-68030')
def _():
    c=pga('c-68030',34.5,'char',lid=('gold',.64,0),tri=None)
    x0,y0,x1,y1=c.geo; lx,ly=c.lidbox[:2]
    for i in range(min(lx,ly)-y0-3): c.put(x0+3+i,y0+3+i,R['gold'][2],'lead'); c.put(x0+4+i,y0+3+i,R['gold'][3],'lead')
    return c
S['c-486']=lambda:pga('c-486',44.5,'cerlil',tri='TL')
S['f-fasmath']=lambda:pga('f-fasmath',27,'cergrey',lid=('teal',.84,2),tri='TL')
S['c-68040']=lambda:pga('c-68040',47.2,'cerpur',tri='TL')
S['c-am386']=lambda:pga('c-am386',37,'cerdk',tri='TL')
S['c-486sx']=lambda:pga('c-486sx',44.5,'char',tri='TL')
S['c-486dx2']=lambda:pga('c-486dx2',44.5,'cergrey',sink=('blue','blue',.46),tri='TL')
S['c-cx486dlc']=lambda:pga('c-cx486dlc',37,'black',tri='TL')
@reg('c-am486')
def _():
    c=pga('c-am486',44.5,'cergrey',tri='TL'); x0,y0,x1,y1=c.geo
    c.rect(x1-9,y1-9,x1-5,y1-5,'cergrey',.2,.2,'mark',bev=False); return c
S['c-586']=lambda:pga('c-586',54.9,'cerpur',lid=('gold',.68,0),tri='TL')
S['c-p54c']=lambda:pga('c-p54c',49.5,'cerlil',tri='TL')
S['c-nx586']=lambda:pga('c-nx586',52,'cerpur',lid=('silver',.46,1),tri='TL')
S['c-am5x86']=lambda:pga('c-am5x86',44.5,'cerpur',tri='TL')
@reg('c-586pro')
def _():
    c=pga('c-586pro',67.6,'black',tri=None,hmm=62.5); x0,y0,x1,y1=c.geo
    for u,v in ((.2,.3),(.8,.3),(.2,.72),(.8,.72)): c.dot(x0+int(u*(x1-x0)),y0+int(v*(y1-y0)),1,'silver',.5,.4,'dot',bev=False)
    c.dot(x0+8,y1-8,2,'silver',.6,.3,'dot'); return c
S['c-cx5x86']=lambda:pga('c-cx5x86',44.5,'cergrey',sink=('green','teal',.5),tri='TL')
S['c-k5']=lambda:pga('c-k5',49.5,'cergrey',tri='TL')
S['c-6x86']=lambda:pga('c-6x86',49.5,'cerlil',lid=('gold',.66,0),tri='TL')
S['c-k6']=lambda:pga('c-k6',49.5,'brown',lid=('silver',.88,4),tri='TL')
S['c-586mmx']=lambda:pga('c-586mmx',49.5,'cerlil',frame=True,tri='BL')
S['c-6x86mx']=lambda:pga('c-6x86mx',49.5,'char',lid=('gold',.62,2),tri='BL')
S['c-c6']=lambda:pga('c-c6',49.5,'cerdk',tri='BL')
S['c-ppc750']=lambda:pga('c-ppc750',25,'cerlil',lid=('blue',.42,2),tri='BL')
S['c-k62']=lambda:pga('c-k62',49.5,'diebr',lid=('silver',.86,4),tri='TL')
S['c-mii']=lambda:pga('c-mii',49.5,'black',lid=('gold',.74,0),tri='BL')
@reg('c-mp6')
def _():
    c=pga('c-mp6',49.5,'olive',lid=('black',.62,2),frame=False,tri=None); x0,y0,x1,y1=c.geo
    lx,ly,lx1,ly1=c.lidbox
    for y in range(y0+3,y1-2,3):
        for x in range(x0+3,x1-2,3):
            if not(lx-3<=x<=lx1+3 and ly-3<=y<=ly1+3): c.rect(x,y,x+1,y+1,'gpin',.6,.3,'pinpad',bev=False)
    c.tri(lx+2,ly1-2,5,'gold','BL'); return c
@reg('c-tbird')
def _():
    c=pga('c-tbird',49.5,'navy',frame=False,tri=None); pads4(c); b=die(c,.20,.14,'die'); bridges(c,b,7); c.tri(c.geo[0]+2,c.geo[3]-2,5,'gold','BL'); return c
@reg('c-p3-1000')
def _():
    c=pga('c-p3-1000',49.5,'green',frame=False,tri=None); die(c,.24,.24,'die',dy=-4); x0,y0,x1,y1=c.geo
    c.rect(x0+6,y1-14,x1-14,y1-5,'black',.3,.3,'label'); return c
@reg('c-xp')
def _():
    c=pga('c-xp',49.5,'olive',frame=False,tri=None); pads4(c,'char'); b=die(c,.16,.14,'diebr'); bridges(c,b,5); c.tri(c.geo[0]+2,c.geo[3]-2,5,'gold','BL'); return c
# ---- slot cartridges / boards (front elevation, fingers down) ----
@reg('c-p2')
def _():
    x0,x1=span(87); h=int(87*62.5/140); y0=63-h//2; y1=y0+h-1
    c=Icon((x0,y0,x1,y1))
    c.rect(x0,y0,x1,y0+5,'char',.55,.5,'latch')               # top latch bar with end tabs
    c.rect(x0+3,y0+5,x1-3,y1,'black',.42,.5,'shell',band=.6)    # SECC cover (photo: tapered dark shell)
    c.rect(x0+8,y0+10,x1-8,y1-5,'black',.30,.3,'panel')
    wx=x0+int(.62*(x1-x0)); c.rect(wx,y0+16,wx+12,y0+30,'silver',.6,.6,'window')
    c.marks(wx+2,y0+18,((0,0,3,3),(5,4,3,3),(2,8,4,2)),'die',3)
    return c
@reg('c-300a')
def _():
    c=board('c-300a',.46,fingers=((.03,.45),(.50,.97))); x0,y0,x1,y1=c.geo
    cx=(x0+x1)//2; c.rect(cx-12,y0+5,cx+12,y1-5,'olive',.5,.4,'pkg')
    c.rect(cx-8,y0+9,cx+8,y1-9,'silver',.6,.6,'slug')
    smd(c,x0+6,y0+6,18,6); smd(c,x1-22,y0+6,18,6); return c
@reg('c-k7')
def _():
    c=board('c-k7',.48,fingers=((.04,.47),(.53,.96))); x0,y0,x1,y1=c.geo; cx=(x0+x1)//2
    c.rect(cx-11,y0+5,cx+11,y1-5,'cerpur',.5,.5,'pkg'); c.rect(cx-4,y0+11,cx+4,y1-11,'diebr',.5,.5,'die')
    chipblk(c,x0+6,y0+8,x0+26,y1-8); chipblk(c,x1-26,y0+8,x1-6,y1-8); return c
@reg('c-p3')
def _():
    c=board('c-p3',.45,fingers=((.06,.50),(.56,.94))); x0,y0,x1,y1=c.geo; cx=(x0+x1)//2-4
    c.rect(cx-11,y0+4,cx+11,y1-4,'brown',.5,.5,'pkg'); c.rect(cx-5,y0+10,cx+5,y1-10,'die',.5,.7,'die')
    chipblk(c,cx+16,y0+6,cx+32,y0+16); chipblk(c,cx+16,y1-16,cx+32,y1-6); return c
# ---- organic + IHS (top-down) ----
S['c-p4a']=lambda:lga('c-p4a',35,35,'green','round',.07,.74,rad=4,notch=False,caps=((.06,.25,.94,.3,5,True),))
S['c-a64']=lambda:lga('c-a64',40,40,'green','round',.08,.72,rad=5,notch=False)
S['c-p4']=lambda:lga('c-p4',35,35,'dkgreen','round',.07,.74,rad=4,notch=False,caps=((.93,.25,1,.3,5,True),))
S['c-p4560']=lambda:lga('c-p4560',37.5,37.5,'green','ears',.07,.76)
S['c-x2']=lambda:lga('c-x2',40,40,'olive','round',.08,.72,rad=5,notch=False)
S['c-dual']=lambda:lga('c-dual',37.5,37.5,'dkgreen','ears',.07,.76)
S['lga775-core2']=lambda:lga('lga775-core2',37.5,37.5,'green','ears',.07,.76,caps=((.3,.95,.6,1,6,False),))
S['c-phenom']=lambda:lga('c-phenom',40,40,'green','round',.06,.74,rad=3,notch=False,tri='TL')
S['c-i7920']=lambda:lga('c-i7920',42.5,45,'green','ears',.07,.76)
S['am3-phenom2']=lambda:lga('am3-phenom2',40,40,'dkgreen','round',.06,.74,rad=3,notch=False,tri='TL')
S['c-i7860']=lambda:lga('c-i7860',37.5,37.5,'teal','ears',.07,.76)
S['c-fx8150']=lambda:lga('c-fx8150',40,40,'olive','round',.05,.76,rad=2,notch=False,tri='TL')
S['lga1155-core-i7']=lambda:lga('lga1155-core-i7',37.5,37.5,'dkgreen','ears',.06,.76,caps=((.3,.95,.6,1,6,False),))
S['lga1150-core-i7']=lambda:lga('lga1150-core-i7',37.5,37.5,'teal','ears',.06,.78)
S['lga1151-core']=lambda:lga('lga1151-core',37.5,37.5,'dkgreen','ears',.05,.80,caps=((.04,.3,.1,.5,5,True),))
S['am4-ryzen']=lambda:lga('am4-ryzen',40,40,'green','round',.05,.78,rad=6,notch=False)
S['tr4-threadripper']=lambda:lga('tr4-threadripper',75.4,58.5,'green','round',.06,.80,rad=3,notch=False,frame='orange',tri='TL')
S['lga1200-core-i9']=lambda:lga('lga1200-core-i9',37.5,37.5,'teal','ears',.05,.78,caps=((.04,.3,.1,.5,5,True),))
S['lga1700-core-i9']=lambda:lga('lga1700-core-i9',37.5,45,'teal','ears1700',.06,.78,caps=((.02,.25,.06,.5,6,True),(.94,.25,.98,.5,6,True)))
S['am5-ryzen']=lambda:lga('am5-ryzen',40,40,'blueteal','spider',.05,.62,caps=((.25,.1,.4,.15,4,False),(.25,.86,.4,.9,4,False)),notch=False)
S['c-285k']=lambda:lga('c-285k',37.5,45,'teal','ears1851',.06,.78,caps=((.02,.3,.06,.5,5,True),(.94,.3,.98,.5,5,True)))
