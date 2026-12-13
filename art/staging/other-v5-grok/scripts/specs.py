"""Hardware Batch 10: Other (39 icons: 23 r-* drives/media + 16 x-* expansion, Jun 1971 - Jun 2018) v5 SotN specs
(SCRATCH, Grok Game Dev, Dec 12 2026). Straight-on only. Cards: component face, fingers down, ISA bracket RIGHT,
PCI/PCIe bracket LEFT, S-100/Apple II no bracket. Internal bay drives + external floppy boxes + boxes: straight front
elevation. Cassette recorders, flat cartridge drives (Zip, EZ135) and the USB key: straight top-down. No text/logos."""
from monkit import *
import soundkit as SD
from soundkit import card,fingers,bracket,chip,dips,jacks,db15,caps,shield,xtal,hdrU,pot
import coolkit as CK
NN={'zipb':[(52,64,120),(56,68,126),(60,72,132),(66,78,140)],
    'c64t':[(150,124,98),(158,130,102),(166,136,106),(176,142,110)],
    'atan':[(196,166,110),(204,172,116),(212,178,122),(222,186,128)],
    'brnf':[(50,30,20),(56,36,24),(62,40,28),(70,46,32)],
    'trsg':[(110,112,116),(118,120,124),(128,130,134),(138,140,142)],
    'elg':[(26,30,52),(30,34,58),(34,38,64),(40,44,70)]}
R.update(NN)
for k in NN: HI[k]=CK._hi(NN[k])
for k,v in NN.items(): assert len({fam(c) for c in v})==1,k
ORDER=['r-8inch','x-88sio','r-sa400','r-ctr41','r-datasette','x-trsei','r-disk2','r-810','x-langcard','r-atari410',
 'x-softcard','r-360k','r-1541','x-sixpak','x-mpu401','r-12mb','x-aboveboard','r-144','x-aha1540','r-cd2x','x-wintv',
 'r-zip','r-ez135','r-jaz','r-dvd','x-wintvpci','r-ls120','r-cdrw','x-fasttrak','r-cd52','r-usbkey','r-dvdrw','x-physx',
 'r-bd','r-hddvd','x-raid5805','x-wintvhd','x-hd60','x-4k60']
U=SD.blk
ISA8=[(.55,.93)]; ISA16=[(.52,.93),(.2,.48)]
def PCI(Lmm): return [(42/Lmm,52/Lmm),(55/Lmm,(55+66)/Lmm)]
def PCIE(Lmm,x=4): return [(12/Lmm,22/Lmm),(24/Lmm,(24+(8 if x==1 else 22))/Lmm)]
def box(W,H,rp,cy=64,rad=1,gain=.8,base=.5,cx=63):
    ic,x0,y0,x1,y1=BX(W,H,cy,cx); body(ic,x0,y0,x1,y1,rp,'case',rad=rad,gain=gain,base=base); return ic,x0,y0,x1,y1
def ledrow(ic,x0,y,n,pitch,rp,w=2,h=2):
    for i in range(n): led(ic,x0+i*pitch,y,rp,w,h)
def bnc(ic,g,v):
    x=g.x1-6 if g.br=='R' else g.x0; y=g.Y(v)
    body(ic,x,y-3,x+6,y+3,'nk','bnc%d'%y,gain=.8,rad=1); ic.put(x+3,y,R['pdk'][0],'bh'); ic.put(x+3,y-1,R['gf'][2],'bh')
def rainbow(ic,x,y,w=6,h=6):
    cols=['grnl','amb','amb','rdl','pur','blu'] if h>=6 else ['rdl','amb','grnl']
    for i,c in enumerate(cols[:h]):
        for xx in range(x,x+w): ic.put(xx,y+i,R[c][2 if xx>x else 3],'rb')
def slot(ic,x0,x1,y,h=2,rp='pdk'):
    for yy in range(y,y+h):
        for x in range(x0,x1+1): ic.put(x,yy,R[rp][0] if yy>y else R[rp][1],'slot')
    for x in range(x0,x1+1): ic.put(x,y+h,HI['gun'][0],'slotlip')
def tray(ic,x0,y0,x1,y1,rp):
    body(ic,x0,y0,x1,y1,rp,'tray%d'%y0,gain=.5,base=.55)
    for x in range(x0,x1+1): ic.put(x,y0-1,R['pdk'][0],'tseam'); ic.put(x,y1+1,R['pdk'][1],'tseam')
def disclogo(ic,cx,cy,rp='gun'):
    ring(ic,cx,cy,3,R[rp][0],'dl'); ic.put(cx,cy,R[rp][0],'dl')
def optical(rp,acc,H=28,W=86,btn='same',kind='tray',jack=True,extra=None):
    ic,x0,y0,x1,y1=box(W,H,rp,rad=1,gain=.7)
    for x in range(x0+1,x1): ic.put(x,y0+3,R[rp][0],'bevl')
    tray(ic,x0+5,y0+7,x1-5,y0+14,rp)
    disclogo(ic,x1-16,y0+10,'gun' if rp!='blk' else 'smk')
    yb=y0+19
    if jack: disc(ic,x0+8,yb+2,2,'blk','jk'); ic.put(x0+8,yb+2,R['pdk'][0],'jkh'); body(ic,x0+14,yb+1,x0+20,yb+3,'smk' if rp!='blk' else 'gun','vol',gain=.3)
    led(ic,x0+40,yb+1,acc,3,2)
    body(ic,x1-18,yb,x1-6,yb+4,rp,'ej',gain=.9); 
    for x in range(x1-17,x1-6): ic.put(x,yb+4,R[rp][0],'ejs')
    if extra: extra(ic,x0,y0,x1,y1)
    return ic
def floppy525(rp,W=86,H=48,lever='h',acc='rdl',door=None):
    ic,x0,y0,x1,y1=box(W,H,rp,rad=1,gain=.7)
    cy=y0+H//2-2
    slot(ic,x0+8,x1-8,cy-1,3)
    if lever=='h':
        body(ic,x0+W//2-10,cy-6,x0+W//2+10,cy+8,'gry' if rp=='chr' else 'gun','lever',gain=.9,rad=1)
        for x in range(x0+W//2-9,x0+W//2+10): ic.put(x,cy+8,R['gun'][0],'lvs')
    else:
        body(ic,x0+W//2-3,cy-7,x0+W//2+3,cy+9,'gun','lever',gain=.9,rad=1)
    led(ic,x0+6,y1-6,acc,2,2)
    return ic,x0,y0,x1,y1
def drive35(rp,W=76,H=22,acc='grnl',btn=None,slotw=.62,tall=False):
    ic,x0,y0,x1,y1=box(W,H,rp,rad=1,gain=.7)
    slot(ic,x0+5,x0+5+int(W*slotw),y0+H//2-3,3)
    body(ic,x0+5,y0+H//2+2,x0+5+int(W*slotw),y0+H//2+4,rp,'flap',gain=.5)
    body(ic,x1-14,y0+H//2+1,x1-5,y0+H//2+5,btn or rp,'ej',gain=.9)
    led(ic,x1-12,y0+4,acc,3,2)
    return ic,x0,y0,x1,y1
def keys(ic,x0,y,n,w,h,rp,first=None):
    for i in range(n):
        a=x0+i*(w+1); body(ic,a,y,a+w-1,y+h-1,(first if (first and i==0) else rp),'key%d'%i,gain=.8)
        for x in range(a,a+w): ic.put(x,y+h-1,R[rp][0],'ks')
def cassette(ic,x0,y0,x1,y1,win='gls',reel='smk'):
    body(ic,x0,y0,x1,y1,'blk','cdoor',gain=.4)
    body(ic,x0+4,y0+4,x1-4,y1-4,win,'cwin',gain=.6)
    cx=(x0+x1)//2; cy=(y0+y1)//2
    for dx in (-(x1-x0)//4,(x1-x0)//4):
        disc(ic,cx+dx,cy,4,reel,'reel%d'%dx,gain=.6); disc(ic,cx+dx,cy,1,'pdk','rh%d'%dx,gain=.2)
    gloss(ic,x0+4,y0+4,x1-4,y1-4,3,2,1,tags=('cwin',))
S={}
def reg(f): S[f.__name__.replace('_','-')]=f; return f
# ===================== 1970s =====================
@reg
def r_8inch():
    ic,x0,y0,x1,y1=box(88,50,'blk',rad=1,gain=.7)
    body(ic,x0+3,y0+3,x1-3,y0+8,'gun','topbar',gain=.6)
    slot(ic,x0+6,x1-6,y0+20,3)
    body(ic,x0+30,y0+14,x0+58,y0+19,'alud','door',gain=.8)
    body(ic,x0+36,y0+26,x0+52,y0+38,'gun','lever',gain=.9,rad=1)
    hline(ic,x0+37,x0+51,y0+38,R['gun'][0],'lvs')
    led(ic,x0+8,y1-8,'rdl',3,2)
    body(ic,x1-14,y1-10,x1-6,y1-5,'alud','btn',gain=.6)
    return ic
@reg
def x_88sio():
    ic,g=card(90,48,'pcbG',br=None); fingers(ic,[(.06,.94)])
    chip(ic,.08,.12,.36,.34,'blk')
    for c_ in range(5): dips(ic,.42+c_*.11,.1,.5+c_*.11,.3,1)
    for c_ in range(6): dips(ic,.06+c_*.15,.46,.16+c_*.15,.62,1)
    caps(ic,[(.08,.8),(.2,.8),(.92,.78)],'labb')
    xtal(ic,.6,.72,.72,.84)
    hdrU(ic,.76,.0,.97,.08)
    U(ic,.3,.72,.5,.86,'jcy','res',gain=.5)
    return ic
@reg
def r_sa400():
    ic,x0,y0,x1,y1=floppy525('brnf',W=86,H=48,lever='v',acc='rdl')
    body(ic,x0+3,y1-14,x1-3,y1-12,'blk','sill',gain=.3)
    return ic
@reg
def r_ctr41():
    ic,x0,y0,x1,y1=box(64,86,'blk',rad=3,gain=.8)
    body(ic,x0+3,y0+3,x1-3,y0+12,'gun','grille',gain=.6)
    for y in range(y0+5,y0+11,2): hline(ic,x0+6,x1-6,y,R['blk'][0],'gl')
    cassette(ic,x0+5,y0+16,x1-5,y0+48)
    body(ic,x0+4,y0+52,x1-4,y0+62,'alud','panel',gain=.6)
    keys(ic,x0+4,y1-20,6,8,14,'gun',first='rdl')
    return ic
@reg
def r_datasette():
    ic,x0,y0,x1,y1=box(88,62,'xtiv',rad=6,gain=.7)
    cassette(ic,x0+12,y0+5,x0+60,y0+32,win='glsw',reel='gun')
    body(ic,x0+62,y0+20,x1-6,y0+30,'gry','plate',gain=.5)
    led(ic,x0+66,y0+23,'rdl',2,2)
    keys(ic,x0+12,y1-20,6,7,15,'blk')
    body(ic,x1-18,y1-16,x1-10,y1-10,'gry','counter',gain=.5)
    return ic
@reg
def x_trsei():
    ic,x0,y0,x1,y1=box(90,24,'trsg',rad=1,gain=.8)
    body(ic,x0+2,y0-6,x0+20,y0-1,'trsg','wingL',gain=.8); body(ic,x1-20,y0-6,x1-2,y0-1,'trsg','wingR',gain=.8)
    for x in range(x0+24,x1-36,2): vline(ic,x,y0+5,y0+11,R['blk'][1],'vent')
    led(ic,x0+12,y0+12,'rdl',2,2)
    body(ic,x1-30,y0+4,x1-10,y0+16,'blk','badge',gain=.4); body(ic,x1-27,y0+7,x1-13,y0+10,'wlab','bp',gain=.3)
    body(ic,x0+4,y1-3,x1-4,y1,'gun','base',gain=.3)
    body(ic,x0+2,y1+2,x0+24,y1+8,'gry','cable',gain=.4)
    return ic
@reg
def r_disk2():
    ic,x0,y0,x1,y1=box(84,38,'blk',rad=1,gain=.8)
    body(ic,x0,y0,x1,y0+4,'atan','top',gain=.7)
    slot(ic,x0+8,x1-8,y0+16,3)
    body(ic,x0+30,y0+10,x0+54,y0+15,'gun','door',gain=.8)
    body(ic,x0+34,y0+20,x0+50,y0+28,'gun','flap',gain=.6)
    led(ic,x0+8,y1-7,'rdl',2,2)
    rainbow(ic,x1-14,y1-10,6,6)
    return ic
@reg
def r_810():
    ic,x0,y0,x1,y1=box(88,44,'atan',rad=3,gain=.7)
    body(ic,x0+5,y0+6,x1-5,y1-6,'brnf','face',gain=.7,rad=1)
    body(ic,x0+20,y0+12,x1-9,y0+24,'blk','door',gain=.5)
    slot(ic,x0+22,x1-11,y0+17,2)
    body(ic,x0+46,y0+24,x0+60,y0+29,'blk','latch',gain=.6)
    led(ic,x0+11,y0+12,'rdl',2,2); led(ic,x0+11,y0+18,'rdl',2,2)
    body(ic,x0+9,y0+24,x0+14,y0+31,'blk','pwr',gain=.6)
    body(ic,x1-24,y1-12,x1-10,y1-8,'amb','badge',gain=.4)
    feet(ic,x0,x1,y1+1,'blk',6,2,4)
    return ic
@reg
def x_langcard():
    ic,g=card(84,40,'pcbE',br=None); fingers(ic,[(.58,.9)])
    for c_ in range(8): dips(ic,.04+c_*.08,.12,.1+c_*.08,.36,1)
    for c_ in range(6): dips(ic,.04+c_*.1,.52,.11+c_*.1,.72,1)
    chip(ic,.72,.12,.94,.34,'blk')
    U(ic,.68,.5,.94,.62,'wlab','strap',gain=.4)
    hdrU(ic,.0,.3,.04,.62)
    caps(ic,[(.66,.82),(.95,.8)],'labb')
    return ic
@reg
def r_atari410():
    ic,x0,y0,x1,y1=box(62,86,'atan',rad=3,gain=.7)
    body(ic,x0+4,y0+4,x1-4,y0+12,'brnf','top',gain=.5)
    led(ic,x0+8,y0+7,'rdl',2,2)
    cassette(ic,x0+6,y0+18,x1-6,y0+48,win='glsw',reel='org')
    body(ic,x0+4,y0+52,x1-4,y0+58,'gry','band',gain=.5)
    keys(ic,x0+4,y1-22,5,9,16,'brnf',first='rdl')
    return ic
# ===================== 1980s =====================
@reg
def x_softcard():
    ic,g=card(86,38,'pcbL',br=None); fingers(ic,[(.5,.84)])
    chip(ic,.52,.1,.86,.32,'blk')
    for c_ in range(5): dips(ic,.04+c_*.09,.12,.11+c_*.09,.32,1)
    for c_ in range(7): dips(ic,.04+c_*.12,.5,.12+c_*.12,.7,1)
    U(ic,.36,.06,.48,.18,'rdl','dip',gain=.5)
    U(ic,.88,.08,.97,.4,'wlab','plate',gain=.4)
    caps(ic,[(.92,.6)],'cu')
    return ic
@reg
def r_360k():
    ic,x0,y0,x1,y1=floppy525('blk',W=86,H=26,lever='h',acc='rdl')
    return ic
@reg
def r_1541():
    ic,x0,y0,x1,y1=box(88,42,'c64t',rad=2,gain=.7)
    body(ic,x0+4,y0+4,x1-4,y0+12,'brnf','band',gain=.6)
    for i,c in enumerate(['rdl','amb','yel','grnl','blu']):
        for y in range(y0+5,y0+12): ic.put(x0+48+i*2,y,R[c][2],'rb'); ic.put(x0+49+i*2,y,R[c][3],'rb')
    body(ic,x0+4,y0+18,x1-4,y1-6,'brnf','face',gain=.6)
    slot(ic,x0+12,x1-12,y0+26,3)
    body(ic,x0+30,y0+20,x0+44,y1-8,'blk','lever',gain=.8,rad=1)
    led(ic,x0+7,y1-10,'grnl',2,2)
    return ic
@reg
def x_sixpak():
    ic,g=card(90,40,'pcbF',br='R'); fingers(ic,ISA8); bracket(ic)
    for r_ in range(2):
        for c_ in range(9): dips(ic,.04+c_*.07,.1+r_*.24,.09+c_*.07,.28+r_*.24,1)
    chip(ic,.7,.12,.82,.3,'blk'); U(ic,.7,.4,.8,.5,'cu','batt',gain=.6,rad=1)
    db15(ic,.08,.48); jacks(ic,['blk'],.56,.78,6)
    dips(ic,.06,.66,.5,.8,4)
    return ic
@reg
def x_mpu401():
    ic,x0,y0,x1,y1=box(88,30,'xtiv',rad=1,gain=.7)
    body(ic,x0+4,y0+4,x0+40,y0+8,'gun','band',gain=.5)
    body(ic,x1-30,y0+4,x1-6,y0+8,'blu','bandb',gain=.5)
    for i in range(4):
        cx=x0+10+i*14; disc(ic,cx,y0+19,5,'blk','din%d'%i,gain=.6); ring(ic,cx,y0+19,3,R['gun'][2],'dr%d'%i)
        ic.put(cx,y0+19,R['nk'][2],'dp')
    for i in range(3):
        cx=x1-24+i*9; disc(ic,cx,y0+19,3,'blk','jk%d'%i,gain=.6); ic.put(cx,y0+19,R['pdk'][0],'jh')
    return ic
@reg
def r_12mb():
    ic,x0,y0,x1,y1=floppy525('chr',W=86,H=26,lever='h',acc='grnl')
    body(ic,x0+3,y0+2,x0+12,y0+5,'gun','tab',gain=.4)
    return ic
@reg
def x_aboveboard():
    ic,g=card(92,32,'pcbB',br='R'); fingers(ic,ISA8); bracket(ic)
    for r_ in range(2):
        for c_ in range(10): dips(ic,.03+c_*.07,.1+r_*.3,.08+c_*.07,.32+r_*.3,1)
    chip(ic,.76,.12,.88,.4,'blk'); dips(ic,.74,.56,.9,.72,2)
    U(ic,.0,.1,.02,.9,'blu','ext',gain=.5)
    return ic
@reg
def r_144():
    ic,x0,y0,x1,y1=box(84,30,'alu',rad=1,gain=.8)
    for y in range(y0+2,y1-1,3): hline(ic,x0+2,x1-2,y,R['alu'][0],'brush')
    body(ic,x0+4,y0+4,x1-4,y1-4,'blk','bez',gain=.7,rad=1)
    slot(ic,x0+9,x0+54,y0+11,3)
    body(ic,x0+9,y0+16,x0+54,y0+19,'gun','flapm',gain=.6)
    body(ic,x1-18,y0+15,x1-9,y0+19,'gun','ej',gain=.9)
    led(ic,x1-16,y0+8,'grnl',3,2)
    return ic
@reg
def x_aha1540():
    ic,g=card(88,37,'pcbT',br='R'); fingers(ic,ISA16); bracket(ic)
    chip(ic,.28,.3,.48,.7,'blk'); chip(ic,.06,.24,.24,.52,'blk'); chip(ic,.52,.46,.68,.8,'blk')
    U(ic,.3,.36,.46,.5,'wlab','l2',gain=.3); U(ic,.08,.3,.22,.4,'wlab','l3',gain=.3)
    U(ic,.5,.14,.66,.36,'wlab','lab',gain=.4)
    hdrU(ic,.18,.0,.72,.16)
    U(ic,.74,.04,.86,.2,'blk','hdr2',gain=.4)
    U(ic,.86,.56,1.0,.92,'nk','hd50',gain=.7)
    dips(ic,.06,.62,.24,.78,2)
    return ic
# ===================== 1990s =====================
@reg
def r_cd2x():
    def ex(ic,x0,y0,x1,y1): body(ic,x0+5,y0+7,x0+30,y0+14,'tan','caddy',gain=.5)
    return optical('beige','amb',extra=ex)
@reg
def x_wintv():
    ic,g=card(88,34,'pcbO',br='R'); fingers(ic,ISA16); bracket(ic)
    chip(ic,.12,.3,.28,.62,'blk'); U(ic,.02,.12,.1,.4,'gun','heat',gain=.8)
    shield(ic,.62,.16,.86,.6,'alud')
    U(ic,.68,.22,.82,.5,'laby','sticker',gain=.4)
    chip(ic,.4,.4,.52,.66,'blk'); dips(ic,.32,.1,.56,.24,3)
    hdrU(ic,.3,.0,.5,.06)
    bnc(ic,g,.25); jacks(ic,['amb','blk'],.48,.84,6)
    return ic
@reg
def r_zip():
    ic,x0,y0,x1,y1=box(70,86,'zipb',rad=4,gain=.8)
    for y in range(y0+4,y0+16,3): hline(ic,x0+6,x1-6,y,R['zipb'][0],'rib')
    body(ic,x0+10,y0+24,x1-10,y0+58,'gls','window',gain=.6,rad=1)
    body(ic,x0+16,y0+30,x1-16,y0+50,'smk','disk',gain=.5)
    body(ic,x0+20,y0+34,x1-20,y0+40,'wlab','dlab',gain=.3)
    gloss(ic,x0+10,y0+24,x1-10,y0+58,4,3,1,tags=('window',))
    body(ic,x0+4,y1-14,x1-4,y1-4,'navy2','lip',gain=.5)
    hline(ic,x0+12,x1-12,y1-9,R['pdk'][0],'slotz'); 
    led(ic,x1-14,y1-12,'grnl',2,2); disc(ic,x0+10,y1-9,2,'gun','zbtn')
    return ic
@reg
def r_ez135():
    ic,x0,y0,x1,y1=box(76,80,'chr',rad=3,gain=.8)
    body(ic,x0+8,y0+6,x1-8,y0+20,'gun','vent',gain=.5)
    for x in range(x0+10,x1-9,2): vline(ic,x,y0+8,y0+18,R['blk'][1],'v')
    body(ic,x0+10,y0+40,x1-10,y1-6,'navy2','cart',gain=.7)
    body(ic,x0+16,y0+48,x1-16,y0+58,'smk','clab',gain=.3)
    body(ic,x0+4,y0+34,x1-4,y0+40,'blk','mouth',gain=.3)
    led(ic,x0+8,y0+26,'grnl',2,2); led(ic,x1-10,y0+26,'amb',2,2)
    return ic
@reg
def r_jaz():
    ic,x0,y0,x1,y1=drive35('blk',W=80,H=28,acc='grnl',slotw=.66)
    body(ic,x0+3,y0+3,x0+6,y0+9,'rdl','badge',gain=.4)
    body(ic,x0+2,y0-5,x1-2,y0-1,'alu','topplate',gain=.8)
    for x in range(x0+3,x1-2): ic.put(x,y1-3,R['gun'][1],'stripe')
    return ic
@reg
def r_dvd():
    def ex(ic,x0,y0,x1,y1): body(ic,x1-34,y0+8,x1-22,y0+13,'laby','dvdmark',gain=.5)
    return optical('putty','grnl',extra=ex)
@reg
def x_wintvpci():
    ic,g=card(84,40,'pcbG',br='L'); fingers(ic,PCI(120)); bracket(ic)
    shield(ic,.18,.06,.58,.4,'alud'); U(ic,.24,.12,.52,.3,'wlab','lab',gain=.3)
    chip(ic,.62,.1,.78,.34,'blk'); chip(ic,.4,.52,.56,.76,'blk')
    U(ic,.84,.2,.96,.44,'alu','can',gain=.6)
    jacks(ic,['blk','laby','blk'],.18,.86,7)
    caps(ic,[(.66,.7),(.74,.7)],'cu')
    return ic
@reg
def r_ls120():
    ic,x0,y0,x1,y1=drive35('beige',W=78,H=22,acc='amb',btn='gry')
    body(ic,x0+4,y0+3,x0+10,y0+6,'labb','badge',gain=.4)
    return ic
@reg
def r_cdrw():
    def ex(ic,x0,y0,x1,y1):
        body(ic,x0+2,y0+17,x1-2,y1-2,'gry','strip',gain=.5); led(ic,x0+40,y0+20,'rdl',3,2); led(ic,x0+46,y0+20,'grnl',3,2); body(ic,x1-18,y0+19,x1-6,y0+23,'wht','ej2',gain=.9)
    return optical('wht','amb',extra=ex,jack=False)
@reg
def x_fasttrak():
    ic,g=card(70,37,'pcbE',br='L'); fingers(ic,PCI(105)); bracket(ic)
    for i in range(2): hdrU(ic,.1+i*.45,.0,.5+i*.45,.12)
    U(ic,.1,.3,.36,.5,'wlab','bios',gain=.4); chip(ic,.6,.4,.82,.7,'blk')
    xtal(ic,.42,.32,.52,.44); caps(ic,[(.2,.75),(.3,.75),(.9,.32)],'labb')
    return ic
@reg
def r_cd52():
    def ex(ic,x0,y0,x1,y1): body(ic,x0+5,y0+7,x1-5,y0+14,'alu','tray2',gain=.8); disclogo(ic,x1-16,y0+10,'gun'); led(ic,x0+52,y0+20,'blu',2,2)
    return optical('wlab','grnl',extra=ex)
# ===================== 2000s+ =====================
@reg
def r_usbkey():
    ic=CI(22,40,106,88)
    body(ic,70,46,104,82,'blk','cap',gain=.7,rad=6)
    disc(ic,94,64,5,'pdk','ring',gain=.3)
    body(ic,36,48,72,80,'alud','body',gain=.8,rad=2)
    body(ic,42,56,66,72,'gun','grip',gain=.5)
    body(ic,22,54,36,74,'alu','plug',gain=.8)
    for y in (58,68): body(ic,28,y,32,y+2,'blk','pin%d'%y,gain=.2)
    led(ic,44,52,'grnl',2,1)
    return ic
@reg
def r_dvdrw():
    def ex(ic,x0,y0,x1,y1): led(ic,x0+46,y0+20,'blu',3,2)
    return optical('blk','amb',extra=ex)
@reg
def x_physx():
    ic,g=card(80,38,'pcbB',br='L'); fingers(ic,PCI(170)); bracket(ic)
    CK.finsV(ic,g.X(.3),g.Y(.16),g.X(.72),g.Y(.82),'alu')
    disc(ic,g.X(.51),g.Y(.49),6,'gun','hub'); disc(ic,g.X(.51),g.Y(.49),2,'blu','emb')
    for u,v in ((.16,.2),(.16,.5),(.16,.8),(.8,.16),(.9,.16),(.8,.8),(.9,.8)): caps(ic,[(u,v)],'pur')
    U(ic,.82,.36,.96,.6,'blk','molex',gain=.4)
    return ic
@reg
def r_bd():
    ic,x0,y0,x1,y1=box(86,28,'blk',rad=1,gain=.7)
    for y in range(y0+3,y0+14,2): hline(ic,x0+3,x1-3,y,R['gun'][0],'brush')
    hline(ic,x0+4,x1-4,y0+15,R['pdk'][0],'tline'); hline(ic,x0+4,x1-4,y0+16,HI['gun'][0],'tl2')
    body(ic,x0+6,y0+20,x0+16,y0+23,'labb','bdmark',gain=.5)
    led(ic,x1-24,y0+21,'labb',3,1)
    body(ic,x1-12,y0+19,x1-5,y0+24,'gun','ej',gain=.8)
    return ic
@reg
def r_hddvd():
    ic,x0,y0,x1,y1=box(88,40,'blk',rad=6,gain=.7)
    body(ic,x0+4,y0+3,x1-4,y1-4,'alu','shell',gain=.9,rad=4)
    body(ic,x0+12,y0+20,x1-12,y1-8,'alud','face',gain=.6,rad=1)
    hline(ic,x0+14,x1-14,y0+24,R['pdk'][0],'tline')
    ledrow(ic,x0+40,y1-11,2,6,'blu',3,1)
    tiny(ic,x1-20,y1-14,x1-16,y1-11,'alu','btn')
    return ic
@reg
def x_raid5805():
    ic,g=card(80,34,'pcbF',br='L'); fingers(ic,PCIE(167,8)); bracket(ic)
    CK.finsH(ic,g.X(.36),g.Y(.3),g.X(.66),g.Y(.82),'gun')
    U(ic,.1,.06,.34,.3,'wlab','bbu',gain=.4)
    for i in range(2): U(ic,.04+i*.14,.5,.16+i*.14,.7,'blk','sas%d'%i,gain=.6)
    chip(ic,.7,.2,.86,.4,'blk'); chip(ic,.7,.56,.86,.76,'blk')
    return ic
@reg
def x_wintvhd():
    ic,g=card(78,36,'pcbL',br='L'); fingers(ic,PCIE(120,1)); bracket(ic)
    for i in range(2): shield(ic,.08+i*.3,.08,.34+i*.3,.48,'alu')
    chip(ic,.7,.14,.86,.4,'blk'); chip(ic,.4,.58,.56,.82,'blk')
    for i in range(2): body(ic,g.x0,g.Y(.18+i*.34),g.x0+6,g.Y(.18+i*.34)+6,'gf','f%d'%i,gain=.7)
    return ic
@reg
def x_hd60():
    ic,g=card(64,34,'elg',br='L'); fingers(ic,PCIE(110,1)); bracket(ic)
    body(ic,g.x0+2,g.y0+2,g.x1-2,g.y1-2,'blk','shroud',gain=.8,rad=1)
    disc(ic,g.X(.3),g.Y(.45),5,'wlab','emb')
    disc(ic,g.X(.3),g.Y(.45),3,'blk','embi'); ic.put(g.X(.3),g.Y(.45),R['wlab'][2],'embd')
    for x in range(g.X(.62),g.X(.92),2): vline(ic,x,g.Y(.62),g.Y(.82),R['pdk'][0],'slat')
    body(ic,g.x0,g.Y(.2),g.x0+4,g.Y(.7),'nk','hdmi',gain=.5)
    return ic
@reg
def x_4k60():
    ic,g=card(82,38,'elg',br='L'); fingers(ic,PCIE(150,4)); bracket(ic)
    body(ic,g.x0+2,g.y0+2,g.x1-2,g.y1-2,'blk','shroud',gain=.8,rad=1)
    for i in range(3): body(ic,g.X(.42+i*.16),g.y0+3,g.X(.52+i*.16),g.y1-4,'elg','fin%d'%i,gain=.6)
    disc(ic,g.X(.2),g.Y(.45),5,'wlab','emb')
    disc(ic,g.X(.2),g.Y(.45),3,'blk','embi'); ic.put(g.X(.2),g.Y(.45),R['wlab'][2],'embd')
    for k in range(2): body(ic,g.x0,g.Y(.16+k*.38),g.x0+4,g.Y(.16+k*.38)+7,'nk','hdmi%d'%k,gain=.5)
    hline(ic,g.x0+6,g.x1-4,g.y1-3,R['blu'][2],'acc')
    return ic
assert set(S)==set(ORDER),set(S)^set(ORDER)
