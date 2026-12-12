"""Hardware Batch 9: Network (39 icons, Mar 1972 - Jan 2024) v5 SotN specs (SCRATCH, Grok Game Dev, Dec 12 2026).
Straight-on only. Cards: component face, fingers down, ISA bracket RIGHT, PCI/PCIe bracket LEFT, Apple II/S-100/M.2/mini-PCIe no bracket.
External boxes, switches, routers, hubs: straight front elevation. Flat desktop objects (coupler, cartridge, LocalTalk box, bridge, chip): straight top-down.
No text, no logos. Seeds: zlib.crc32 only."""
from monkit import *
import soundkit as SD
from soundkit import card,fingers,bracket,chip,dips,jacks,db15,caps,shield,xtal,hdrU,pot
import coolkit as CK
NN={'pcbBl':[(20,60,150),(26,68,160),(32,76,172),(40,84,184)],
    'putB':[(150,150,140),(160,158,148),(170,168,156),(182,178,166)],
    'ibm2':[(30,70,130),(36,78,140),(42,86,150),(50,94,160)]}
R.update(NN)
for k in NN: HI[k]=CK._hi(NN[k])
ORDER=['l-3705','n-80103a','o-cat','n-micromodem','l-thicknet','o-300','o-vicmodem','o-1200','n-3c501','n-localtalk',
 'o-2400','n-tokenring','l-tokenring','l-ags','o-hst','n-ne2000','l-synoptix','l-etherswitch','o-14k','n-3c509','o-28k',
 'l-cat5000','n-3c595','n-pro1000','o-56k','l-cat6500','n-orinoco','n-wmp54g','n-killer','l-nexus5000','l-is4','n-7260',
 'l-edr','l-nvlink','n-aqc107','l-nvswitch','l-quantum','n-ax200','n-be200']
ISA8=[(.55,.93)]; ISA16=[(.52,.93),(.2,.48)]
def PCI(Lmm): return [(42/Lmm,52/Lmm),(55/Lmm,(55+66)/Lmm)]
def PCI64(Lmm): return [(42/Lmm,52/Lmm),(55/Lmm,(55+66)/Lmm),((55+66+2)/Lmm,(55+66+2+40)/Lmm)]
def PCIE(Lmm,x=4): return [(12/Lmm,22/Lmm),(24/Lmm,(24+(8 if x==1 else 22))/Lmm)]
def box(W,H,rp,cy=64,rad=1,gain=.8,base=.5):
    ic,x0,y0,x1,y1=BX(W,H,cy); body(ic,x0,y0,x1,y1,rp,'case',rad=rad,gain=gain,base=base); return ic,x0,y0,x1,y1
def rj45(ic,x,y,rp='blk',w=5,h=4):
    body(ic,x,y,x+w-1,y+h-1,rp,'rj%d_%d'%(x,y),gain=.2,base=.25,tl=False)
    for xx in range(x+1,x+w-1): ic.put(xx,y+1,R['gf'][2],'rjp')
def sfp(ic,x,y,w=4,h=3,rp='nk'):
    for yy in range(y,y+h):
        for xx in range(x,x+w):
            edge=yy in (y,y+h-1) or xx in (x,x+w-1)
            ic.put(xx,yy,(R[rp][3] if (yy==y or xx==x) else R[rp][1]) if edge else R['pdk'][0],'sfp')
def ears(ic,x0,y0,y1,x1,rp='alu',w=5):
    body(ic,x0-w,y0,x0-1,y1,rp,'earL',gain=.6); body(ic,x1+1,y0,x1+w,y1,rp,'earR',gain=.6)
    for yy in range(y0+2,y1-1,5):
        ic.put(x0-w+2,yy,R['pdk'][0],'eh'); ic.put(x1+3,yy,R['pdk'][0],'eh')
def ledrow(ic,x0,y,n,pitch,rp,w=2,h=2):
    for i in range(n): led(ic,x0+i*pitch,y,rp,w,h)
def bnc(ic,g,v):
    x=g.x1-6 if g.br=='R' else g.x0; y=g.Y(v)
    body(ic,x,y-3,x+6,y+3,'nk','bnc%d'%y,gain=.8,rad=1); ic.put(x+3,y,R['pdk'][0],'bh'); ic.put(x+3,y-1,R['gf'][2],'bh')
def rjc(ic,g,v,w=8,h=8,rp='nk'):
    x=g.x1-w+1 if g.br=='R' else g.x0; y=g.Y(v)
    body(ic,x,y,x+w-1,y+h-1,rp,'rjc%d'%y,gain=.7)
    body(ic,x+2 if g.br=='L' else x+1,y+2,x+w-2 if g.br=='L' else x+w-3,y+h-2,'blk','rjh%d'%y,gain=.2,tl=False)
    led(ic,x+(w-3 if g.br=='L' else 1),y+1,'grnl',1,1)
U=SD.blk
# ================= 1970s =================
def i3705():
    ic,x0,y0,x1,y1=box(84,84,'putB',rad=1)
    body(ic,x0+3,y0+3,x1-3,y0+18,'gun','cp',gain=.6)
    for i in range(10): led(ic,x0+6+i*7,y0+6,['amb','grnl','rdl','amb','amb','grnl','amb','rdl','amb','grnl'][i],2,2)
    for i in range(12): tiny(ic,x0+6+i*6,y0+12,x0+8+i*6,y0+15,'wht','sw%d'%i)
    for j,(a,b) in enumerate(((x0+3,x0+40),(x0+43,x1-3))):
        body(ic,a,y0+22,b,y1-6,'ibm2','door%d'%j,gain=.8)
        for yy in range(y0+28,y1-10,4): hline(ic,a+4,b-4,yy,R['ibm2'][0],'dl')
        body(ic,b-6,y0+44,b-4,y0+52,'nk','hdl%d'%j,gain=.6)
    body(ic,x0,y1-4,x1,y1,'gun','plinth',gain=.4)
    return ic
def s100():
    ic,g=card(90,48,'pcbG',br=None); fingers(ic,[(.06,.94)])
    for r_ in range(3):
        for c_ in range(6): dips(ic,.04+c_*.15,.08+r_*.27,.15+c_*.15,.24+r_*.27,1)
    hdrU(ic,.72,.0,.96,.08)
    caps(ic,[(.93,.4),(.93,.7)],'labb')
    return ic
def cat():
    ic,x0,y0,x1,y1=box(88,56,'gun',rad=3)
    body(ic,x0+3,y0+3,x1-3,y0+8,'rdk','stripe',gain=.5)
    for cx in (x0+23,x1-23):
        disc(ic,cx,y0+31,17,'blk','cup%d'%cx,gain=1.0)
        disc(ic,cx,y0+31,10,'pdk','cupin%d'%cx,gain=.5)
        for a in range(0,360,45):
            import math as m
            ic.put(int(cx+5*m.cos(m.radians(a))),int(y0+31+5*m.sin(m.radians(a))),R['blk'][2],'hole')
    ledrow(ic,x0+36,y1-6,3,6,'rdl')
    return ic
def micromodem():
    ic,g=card(86,40,'pcbG',br=None); fingers(ic,[(.48,.82)])
    U(ic,.04,.16,.24,.6,'red','daa1',gain=.6); U(ic,.27,.16,.44,.6,'red','daa2',gain=.6)
    chip(ic,.5,.12,.64,.4); chip(ic,.7,.12,.84,.4); dips(ic,.5,.52,.9,.7,3); dips(ic,.06,.72,.42,.86,3)
    caps(ic,[(.12,.08),(.9,.1)],'org'); hdrU(ic,.0,.62,.04,.9)
    return ic
def thicknet():
    ic=CI(20,30,106,96)
    CK.tubeH(ic,20,106,72,11,'laby','coax'); ribs=None
    body(ic,40,34,86,70,'alud','mau',gain=.8,rad=2)
    body(ic,44,38,82,48,'blk','pl',gain=.4); ledrow(ic,48,42,4,8,'grnl')
    body(ic,52,54,74,64,'nk','db15',gain=.6); body(ic,54,56,72,62,'blk','dbi',gain=.2)
    for x in range(56,71,2): ic.put(x,58,R['gf'][2],'p'); ic.put(x+1,60,R['gf'][1],'p')
    body(ic,46,70,80,86,'blk','clamp',gain=.6); disc(ic,63,90,4,'nk','bolt')
    return ic
def smart(n):
    ic,x0,y0,x1,y1=box(90,24,'blk',rad=1,gain=.9,base=.55)
    body(ic,x0,y0,x1,y0+6,'alu','top',gain=.7)
    body(ic,x0+4,y0+10,x0+12,y0+18,'gun','badge',gain=.5)
    labs=n
    for i in range(labs): led(ic,x1-6-(labs-1-i)*7,y0+13,'rdl',2,2)
    body(ic,x0+2,y1+1,x0+8,y1+2,'blk','f1',gain=.2); body(ic,x1-8,y1+1,x1-2,y1+2,'blk','f2',gain=.2)
    return ic
def vicmodem():
    ic,x0,y0,x1,y1=box(80,56,'nbr',rad=2)
    body(ic,x0,y0,x0+16,y1,'blk','edge',gain=.6)
    body(ic,x0+20,y0+5,x1-4,y1-5,'rdk','lbl',gain=.6)
    for yy in (y0+28,y0+33,y0+38): hline(ic,x0+24,x1-8,yy,R['alu'][2],'st'); hline(ic,x0+24,x1-8,yy+1,R['alu'][0],'st')
    body(ic,x0+24,y0+10,x0+34,y0+16,'labb','blue',gain=.4)
    led(ic,x0+40,y1-2,'rdl',2,2)
    return ic
def c3c501():
    ic,g=card(86,44,'pcbG'); fingers(ic,ISA8); bracket(ic)
    U(ic,.05,.4,.25,.82,'gry','plcc',gain=.6); chip(ic,.3,.1,.5,.28); dips(ic,.3,.42,.6,.58,3); dips(ic,.3,.68,.66,.84,3)
    chip(ic,.55,.1,.72,.28); disc(ic,g.X(.67),g.Y(.36),3,'gun','bz'); xtal(ic,.08,.1,.18,.22)
    bnc(ic,g,.75); db15(ic,.1,.5,'blk',6); caps(ic,[(.7,.6),(.62,.62)],'labb')
    return ic
def localtalk():
    ic=CI(22,34,104,92)
    CK.tubeH(ic,22,52,62,5,'gun','cab'); disc(ic,26,64,6,'gun','plug'); disc(ic,26,64,3,'pdk','pin')
    body(ic,52,40,100,88,'beige','box',gain=.8,rad=4)
    for cx,cy in ((70,56),(86,72)):
        disc(ic,cx,cy,7,'gun','din%d'%cx); disc(ic,cx,cy,4,'pdk','dh%d'%cx)
        for dx,dy in((-2,0),(2,0),(0,-2)): ic.put(cx+dx,cy+dy,R['nk'][3],'dp')
    body(ic,56,44,96,50,'gry','lbl',gain=.4); body(ic,56,80,96,85,'gun','foot',gain=.3)
    return ic
def s2400():
    ic,x0,y0,x1,y1=box(90,28,'blk',rad=1,gain=.9,base=.55)
    body(ic,x0,y0,x1,y0+7,'alu','top',gain=.7)
    body(ic,x0+20,y0+11,x1-5,y0+19,'rdk','win',gain=.5)
    for i in range(9): led(ic,x0+24+i*7,y0+14,'rdl',3,2)
    body(ic,x0+4,y0+12,x0+12,y0+20,'gun','badge',gain=.5)
    body(ic,x0+2,y1+1,x0+8,y1+2,'blk','f1',gain=.2); body(ic,x1-8,y1+1,x1-2,y1+2,'blk','f2',gain=.2)
    return ic
def trcard():
    ic,g=card(90,42,'pcbF'); fingers(ic,ISA8); bracket(ic)
    chip(ic,.08,.12,.3,.5,'blk','q'); chip(ic,.36,.12,.52,.42,'blk','q'); dips(ic,.06,.62,.5,.82,4)
    dips(ic,.56,.14,.78,.3,2); U(ic,.56,.42,.78,.6,'labb','lbl',gain=.3)
    db15(ic,.2,.6,'blk',6); caps(ic,[(.66,.74),(.74,.74)],'cu')
    return ic
def mau():
    ic,x0,y0,x1,y1=box(90,24,'gbg',rad=1)
    body(ic,x0+3,y0+6,x0+10,y1-5,'rdl','ri',gain=.5); body(ic,x0+5,y0+9,x0+8,y1-8,'blk','rih',gain=.2)
    body(ic,x1-10,y0+6,x1-3,y1-5,'labb','ro',gain=.5); body(ic,x1-8,y0+9,x1-5,y1-8,'blk','roh',gain=.2)
    for i in range(8):
        a=x0+14+i*8; body(ic,a,y0+6,a+5,y1-5,'blk','p%d'%i,gain=.4); body(ic,a+1,y0+9,a+4,y1-8,'gun','ph%d'%i,gain=.3)
    body(ic,x0+8,y1+1,x1-8,y1+5,'gun','base',gain=.4)
    return ic
def ags():
    ic,x0,y0,x1,y1=box(70,70,'putty',rad=2)
    for yy in (y0+44,y0+46): hline(ic,x0+6,x1-6,yy,R['rdl'][2],'rs')
    body(ic,x0+6,y0+6,x0+20,y0+12,'gry','badge',gain=.4)
    vslots(ic,x0+40,y0+8,x1-8,y0+30,'putty',2,0)
    body(ic,x0+6,y0+50,x1-6,y1-5,'ltg','panel',gain=.5); led(ic,x1-14,y0+56,'grnl',2,2); led(ic,x1-20,y0+56,'amb',2,2)
    body(ic,x0,y1-3,x1,y1,'gun','plinth',gain=.3)
    return ic
def hst():
    ic,x0,y0,x1,y1=box(92,22,'gun',rad=1,gain=.9,base=.55)
    body(ic,x0,y0,x1,y0+5,'smk','lid',gain=.7)
    body(ic,x0+5,y0+9,x0+60,y0+15,'rdk','win',gain=.4)
    for i in range(9): ic.put(x0+8+i*6,y0+12,R['rdl'][3],'l'); ic.put(x0+9+i*6,y0+12,R['rdl'][2],'l')
    body(ic,x1-24,y0+9,x1-6,y0+14,'blk','plate',gain=.4)
    return ic
def ne2000():
    ic,g=card(86,40,'pcbE'); fingers(ic,ISA16); bracket(ic)
    for r_ in range(3):
        for c_ in range(4): dips(ic,.05+c_*.14,.1+r_*.26,.16+c_*.14,.24+r_*.26,1)
    chip(ic,.62,.38,.78,.62,'blk','q'); U(ic,.62,.1,.76,.24,'wlab','prom',gain=.3)
    bnc(ic,g,.78); db15(ic,.1,.5,'blk',6)
    return ic
def synoptix():
    ic,x0,y0,x1,y1=box(84,24,'gbg',rad=0)
    ears(ic,x0,y0,y1,x1,'gry')
    body(ic,x0+3,y0+3,x0+20,y1-3,'ibmb','band',gain=.6)
    for i in range(12): rj45(ic,x0+24+i*5,y0+10,'blk',5,7)
    for i in range(12): ic.put(x0+26+i*5,y0+5,R['grnl'][3],'led'); ic.put(x0+27+i*5,y0+5,R['grnl'][2],'led')
    return ic
def etherswitch():
    ic,x0,y0,x1,y1=box(92,22,'wht',rad=1)
    body(ic,x0+3,y0+4,x0+16,y1-4,'ltg','panel',gain=.4)
    for r_ in range(3):
        for c_ in range(5): ic.put(x0+5+c_*2,y0+7+r_*3,R['amb'][3] if (r_+c_)%2 else R['grnl'][3],'m')
    for i in range(15): rj45(ic,x0+20+i*4+(i//5)*2,y0+9,'blk',4,5)
    body(ic,x1-8,y0+8,x1-3,y0+14,'gun','aui',gain=.3)
    body(ic,x0+4,y1+1,x1-4,y1+3,'ltg','base',gain=.3)
    return ic
def sport(rib, teal):
    ic,x0,y0,x1,y1=box(90,30,'cream',rad=2)
    if rib:
        for x in range(x0+3,x1-2,3): vline(ic,x,y0+1,y0+9,R['cream'][0],'rib')
    else: body(ic,x0,y0,x1,y0+8,'beige','lid',gain=.6)
    if teal:
        body(ic,x0+4,y0+14,x1-4,y0+21,'teal','band',gain=.5)
        for i in range(8): body(ic,x0+30+i*7,y0+16,x0+33+i*7,y0+19,'pdk','lw%d'%i,gain=.2); ic.put(x0+31+i*7,y0+17,R['rdl'][3],'l')
        body(ic,x0+6,y0+15,x0+20,y0+20,'labb','badge',gain=.3)
    else:
        body(ic,x0+24,y0+14,x1-6,y0+20,'pdk','smoke',gain=.4)
        for i in range(8): led(ic,x0+28+i*7,y0+16,'rdl',2,2)
        body(ic,x0+6,y0+14,x0+18,y0+20,'nbr','badge',gain=.3)
    body(ic,x0,y1-3,x1,y1,'cream','skirt',gain=.3)
    return ic
def c3c509():
    ic,g=card(72,40,'pcbL'); fingers(ic,ISA16); bracket(ic)
    chip(ic,.36,.36,.6,.7,'blk','q'); U(ic,.08,.14,.24,.36,'blk','sock',gain=.3); U(ic,.1,.18,.22,.32,'gun','socki',gain=.2)
    U(ic,.5,.06,.78,.18,'wlab','lbl',gain=.3); dips(ic,.08,.72,.3,.86,2)
    bnc(ic,g,.78); db15(ic,.08,.46,'blk',6); xtal(ic,.66,.4,.76,.52)
    return ic
def cat5000():
    ic,x0,y0,x1,y1=box(72,84,'gun',rad=1)
    ears(ic,x0,y0,y0+50,x1,'alu',4)
    for i in range(5):
        a=y0+3+i*10; body(ic,x0+3,a,x1-3,a+8,'blk','bl%d'%i,gain=.6)
        n=2 if i==0 else 10
        for j in range(n): rj45(ic,x0+8+j*6,a+2,'pdk',5,4)
        led(ic,x1-8,a+3,'grnl' if i else 'amb',2,2)
    for k,cx in enumerate((x0+19,x1-19)):
        body(ic,cx-14,y0+56,cx+14,y1-4,'alud','psu%d'%k,gain=.6); disc(ic,cx,y0+68,9,'pdk','fan%d'%k); disc(ic,cx,y0+68,3,'gun','hub%d'%k)
    return ic
def c3c595():
    ic,g=card(80,40,'pcbG','L',cut=10); fingers(ic,PCI(120)); bracket(ic)
    chip(ic,.4,.3,.6,.66,'blk','q'); U(ic,.68,.12,.9,.3,'wlab','lbl',gain=.3); dips(ic,.66,.48,.9,.62,2)
    rjc(ic,g,.18); U(ic,.14,.2,.3,.44,'blk','mag',gain=.3); xtal(ic,.34,.12,.42,.22); caps(ic,[(.2,.66),(.28,.66)],'labb')
    return ic
def pro1000():
    ic,g=card(84,40,'pcbG','L',cut=10); fingers(ic,PCI64(170)); bracket(ic)
    U(ic,.0,.1,.18,.48,'wht','sc',gain=.6); U(ic,.02,.14,.08,.44,'labb','sc1',gain=.4); U(ic,.1,.14,.16,.44,'labb','sc2',gain=.4)
    chip(ic,.3,.2,.54,.62,'blk','q'); dips(ic,.62,.18,.86,.3,2); U(ic,.62,.44,.88,.6,'wlab','lbl',gain=.3)
    caps(ic,[(.24,.72),(.32,.72)])
    return ic
def m56k():
    ic=CI(20,40,106,90)
    poly(ic,[(20,64),(26,52),(44,46),(90,46),(104,54),(106,64),(106,86),(20,86)],'gun','case',gain=.9)
    body(ic,22,64,104,84,'gun','face',gain=.6)
    body(ic,26,70,42,78,'red','badge',gain=.5)
    for i in range(8): led(ic,50+i*6,74,'rdl',2,2)
    for x in range(48,96,4): ic.put(x,54,R['gun'][0],'v'); ic.put(x+1,55,R['gun'][0],'v')
    return ic
def cat6500():
    ic,x0,y0,x1,y1=box(74,88,'gun',rad=1)
    ears(ic,x0,y0,y1,x1,'alu',5)
    for i in range(7):
        a=y0+3+i*7; body(ic,x0+3,a,x1-3,a+5,'blk','bl%d'%i,gain=.6)
        for j in range(16): ic.put(x0+6+j*4,a+2,R['nk'][3],'p'); ic.put(x0+7+j*4,a+2,R['nk'][1],'p'); ic.put(x0+6+j*4,a+3,R['pdk'][0],'p'); ic.put(x0+7+j*4,a+3,R['pdk'][0],'p')
        led(ic,x1-6,a+2,'grnl',1,1)
    body(ic,x0+3,y0+53,x1-3,y0+56,'rdl','bar',gain=.4)
    for k,cx in enumerate((x0+19,x1-19)):
        body(ic,cx-15,y0+59,cx+15,y1-3,'alud','psu%d'%k,gain=.6); disc(ic,cx,y0+71,10,'pdk','fan%d'%k); disc(ic,cx,y0+71,3,'gun','hub%d'%k)
    return ic
def orinoco():
    ic,g=card(80,40,'pcbG','L',cut=10); fingers(ic,PCI(120)); bracket(ic)
    shield(ic,.0,.12,.76,.62,'alu')
    U(ic,.06,.18,.7,.56,'labb','lbl',gain=.6)
    body(ic,g.x0-12,g.Y(.12),g.x0-5,g.Y(.62),'blk','cap',gain=.7,rad=1)
    dips(ic,.4,.74,.7,.86,2); caps(ic,[(.84,.3),(.9,.3)])
    return ic
def wmp54g():
    ic,g=card(76,36,'pcbBl','L',cut=8); fingers(ic,PCI(120)); bracket(ic)
    shield(ic,.24,.14,.7,.66,'alu'); chip(ic,.76,.2,.92,.44); caps(ic,[(.16,.7),(.8,.7)])
    body(ic,g.x0-4,g.y0-26,g.x0-1,g.y0-4,'blk','ant',gain=.8,rad=1); body(ic,g.x0-5,g.y0-6,g.x0,g.y0-3,'gun','antb',gain=.5)
    return ic
def killer():
    ic,g=card(80,42,'pcbK','L',cut=10); fingers(ic,PCI(120)); bracket(ic)
    finsV(ic,g.X(.14),g.Y(.08),g.X(.86),g.Y(.7),'red','hs')
    body(ic,g.X(.4),g.Y(.26),g.X(.62),g.Y(.52),'blk','core',gain=.5)
    rjc(ic,g,.72,8,8,'nk'); dips(ic,.66,.78,.9,.88,2)
    return ic
def nexus():
    ic,x0,y0,x1,y1=box(84,30,'blk',rad=0)
    ears(ic,x0,y0,y1,x1,'alu')
    body(ic,x0,y0,x1,y0+3,'alud','lid',gain=.5)
    for r_ in range(2):
        for i in range(14): sfp(ic,x0+3+i*4,y0+7+r_*9,4,6)
    for k in range(2): body(ic,x0+61+k*10,y0+6,x0+69+k*10,y1-3,'gun','em%d'%k,gain=.6); led(ic,x0+63+k*10,y0+8,'grnl',2,1)
    return ic
def is4():
    ic,x0,y0,x1,y1=box(84,22,'alu',rad=0)
    ears(ic,x0,y0,y1,x1,'alud')
    body(ic,x0+3,y0+4,x0+11,y1-4,'blk','iec',gain=.3)
    body(ic,x0+14,y0+3,x1-3,y1-3,'labb','bez',gain=.5)
    for i in range(18): sfp(ic,x0+16+i*4,y0+7,3,8)
    return ic
def mini(W,H,pcb,lab,ant=2,notch=None):
    ic,x0,y0,x1,y1=box(W,H,pcb,rad=0,gain=.7)
    for i in range(ant):
        cx=x0+10+i*(W-20); disc(ic,cx,y0+7,4,'gf','ac%d'%i); disc(ic,cx,y0+7,1,'nk','acc%d'%i)
    return ic,x0,y0,x1,y1
def i7260():
    ic,x0,y0,x1,y1=box(68,58,'pcbG',rad=0,gain=.7)
    for cx in (x0+16,x1-16): disc(ic,cx,y0+7,4,'gf','ac%d'%cx); ic.put(cx,y0+7,R['nk'][3],'acc')
    body(ic,x0+5,y0+14,x1-5,y1-12,'wlab','lbl',gain=.4)
    body(ic,x0+9,y0+22,x0+26,y0+38,'blk','qr',gain=.2)
    for yy in range(y0+20,y1-14,3): hline(ic,x0+32,x1-10,yy,R['gry'][1],'tb')
    for x in range(x0+3,x1-2):
        if abs(x-(x0+22))<2: continue
        for yy in range(y1-8,y1+1): ic.put(x,yy,(R['gf'][3] if yy<y1-5 else R['gf'][2]) if x%2 else R['pg'][0],'fing')
    return ic
def edr():
    ic,x0,y0,x1,y1=box(84,24,'blk',rad=0)
    ears(ic,x0,y0,y1,x1,'alu',6)
    for r_ in range(2):
        for i in range(18): sfp(ic,x0+4+i*4+(i//6)*1,y0+5+r_*8,4,6)
    led(ic,x1-4,y0+4,'grnl',1,2)
    return ic
def nvlink():
    ic,x0,y0,x1,y1=box(90,30,'gun',rad=3)
    body(ic,x0+3,y0+3,x1-3,y1-3,'blk','top',gain=.6,rad=2)
    body(ic,x0+20,y0+12,x1-20,y0+17,'grnl','light',gain=.4)
    for x in range(x0+8,x0+18,2): vline(ic,x,y0+6,y1-6,R['gun'][2],'gr')
    for x in range(x1-17,x1-7,2): vline(ic,x,y0+6,y1-6,R['gun'][2],'gr')
    return ic
def aqc107():
    ic,g=card(72,44,'pcbG','L',cut=8); fingers(ic,PCIE(68,4)); bracket(ic)
    finsV(ic,g.X(.24),g.Y(.06),g.X(.86),g.Y(.7),'alu','hs')
    rjc(ic,g,.3,9,9); caps(ic,[(.3,.82),(.4,.82)]); chip(ic,.9,.3,.98,.5)
    return ic
def nvswitch():
    ic,x0,y0,x1,y1=box(76,76,'pcbF',rad=1)
    body(ic,x0+5,y0+5,x1-5,y1-5,'alu','stiff',gain=.7)
    body(ic,x0+11,y0+11,x1-11,y1-11,'pcbF','sub',gain=.5)
    body(ic,x0+20,y0+20,x1-20,y1-20,'smk','die',gain=.9)
    for i in range(8):
        for (a,b) in ((x0+13+i*6,y0+14),(x0+13+i*6,y1-15)): body(ic,a,b,a+2,b+1,'cap','c%d_%d'%(a,b),gain=.3)
    return ic
def quantum():
    ic,x0,y0,x1,y1=box(84,24,'gun',rad=0)
    ears(ic,x0,y0,y1,x1,'alu')
    body(ic,x0,y0,x1,y0+4,'alu','lid',gain=.6)
    for r_ in range(2):
        for i in range(20): sfp(ic,x0+2+i*4,y0+8+r_*7,4,6,'gry')
    return ic
def m2(pcb,qr_top,qr_right=False):
    ic,x0,y0,x1,y1=box(48,76,pcb,rad=0,gain=.7)
    disc(ic,(x0+x1)//2,y0+3,4,'gf','hole'); disc(ic,(x0+x1)//2,y0+3,2,'pdk','hh')
    for cx in (x0+12,x1-12): disc(ic,cx,y0+12,3,'gf','ac%d'%cx); ic.put(cx,y0+12,R['nk'][3],'acc')
    body(ic,x0+4,y0+18,x1-4,y1-12,'wlab','lbl',gain=.4)
    qy=y0+22 if qr_top else y1-34
    qx=x1-22 if qr_right else x0+7
    body(ic,qx,qy,qx+15,qy+15,'blk','qr',gain=.2)
    for yy in range(y0+22,y1-14,3):
        if not (qy-1<=yy<=qy+16): hline(ic,x0+7,x1-8,yy,R['gry'][1],'tb')
        else: hline(ic,(x0+7) if qr_right else (x0+26),(x1-26) if qr_right else (x1-8),yy,R['gry'][1],'tb')
    nx=x1-10
    for x in range(x0+2,x1-1):
        if abs(x-nx)<2: continue
        for yy in range(y1-8,y1+1): ic.put(x,yy,(R['gf'][3] if yy<y1-5 else R['gf'][2]) if x%2 else R['pg'][0],'fing')
    return ic
def S():
    return {'l-3705':i3705,'n-80103a':s100,'o-cat':cat,'n-micromodem':micromodem,'l-thicknet':thicknet,
     'o-300':lambda:smart(7),'o-vicmodem':vicmodem,'o-1200':lambda:smart(8),'n-3c501':c3c501,'n-localtalk':localtalk,
     'o-2400':s2400,'n-tokenring':trcard,'l-tokenring':mau,'l-ags':ags,'o-hst':hst,'n-ne2000':ne2000,'l-synoptix':synoptix,
     'l-etherswitch':etherswitch,'o-14k':lambda:sport(False,False),'n-3c509':c3c509,'o-28k':lambda:sport(True,True),
     'l-cat5000':cat5000,'n-3c595':c3c595,'n-pro1000':pro1000,'o-56k':m56k,'l-cat6500':cat6500,'n-orinoco':orinoco,
     'n-wmp54g':wmp54g,'n-killer':killer,'l-nexus5000':nexus,'l-is4':is4,'n-7260':i7260,'l-edr':edr,'l-nvlink':nvlink,
     'n-aqc107':aqc107,'l-nvswitch':nvswitch,'l-quantum':quantum,'n-ax200':lambda:m2('pcbG',True,True),'n-be200':lambda:m2('pcbB',False)}
