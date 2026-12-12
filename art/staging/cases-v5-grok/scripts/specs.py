"""Hardware Batch 7: Cases (36 icons, 1983-2024) v5 SotN specs. STRAIGHT FRONT ELEVATION for every case
(desktops, towers, SFF cubes, glass towers, open bench). True front W:H ratio. No CRT, no text, no logos."""
from casekit import *
ORDER='k-xt k-atdesk k-attower k-babyat k-atxmid k-matx k-pc60 k-xaser k-atxfull k-sonata k-btx k-stacker k-p180 k-cosmos k-haf932 k-800d k-torture k-phantom k-airflow k-r4 k-900d k-itx k-h440 k-m1 k-defines k-570x k-meshifyc k-o11 k-mesh k-o11xl k-nr200 k-lancool k-north k-y60 k-o11v k-northxl'.split()
def T(W,H,rp,rad=1,gain=.8,base=.55,cy=62):
    x0,y0,x1,y1=fbox(W,H,cy); ic=CI(x0,y0,x1,y1); body(ic,x0,y0,x1,y1,rp,'case',rad=rad,gain=gain,base=base); return ic,x0,y0,x1,y1
def xt():
    ic,x0,y0,x1,y1=T(86,26,'xtiv',cy=62)
    feet(ic,x0,x1,y1+1,'chr',w=8)
    body(ic,x0+4,y0+4,x0+13,y0+8,'ibmb','badge',gain=.3)
    vslots(ic,x0+4,y0+13,x0+34,y1-4,'xtiv',2)
    body(ic,x0+40,y0+3,x1-3,y1-3,'blk','bayrec',gain=.3,tl=False)
    for i,(a,b) in enumerate(((x0+42,x0+61),(x0+64,x1-5))):
        body(ic,a,y0+5,b,y1-5,'gun','drv%d'%i,gain=.6)
        hline(ic,a+2,b-2,y0+10,R['pdk'][0],'slot%d'%i); body(ic,(a+b)//2-2,y0+11,(a+b)//2+2,y0+13,'nk','lev%d'%i,gain=.3)
    led(ic,x0+42+2,y1-7,'rdl',1,1)
    return ic
def atdesk():
    ic,x0,y0,x1,y1=T(86,28,'putty')
    feet(ic,x0,x1,y1+1,'chr',w=8)
    vslots(ic,x0+4,y0+5,x0+30,y1-5,'putty',2)
    body(ic,x0+33,y0+4,x0+44,y1-4,'putty','lpan',gain=.3)
    keylock(ic,x0+38,y0+9); led(ic,x0+36,y0+16,'grnl'); led(ic,x0+40,y0+16,'rdl')
    body(ic,x0+48,y0+3,x1-3,y1-3,'chr','bayrec',gain=.3,tl=False)
    body(ic,x0+50,y0+5,x1-5,y0+13,'gun','fdd',gain=.6); hline(ic,x0+53,x1-8,y0+9,R['pdk'][0],'s'); body(ic,x0+66,y0+10,x0+70,y0+12,'nk','lev',gain=.3)
    body(ic,x0+50,y0+15,x1-5,y1-5,'putty','blank',gain=.4); hline(ic,x0+52,x1-7,y1-7,R['putty'][0],'s2')
    return ic
def attower():
    ic,x0,y0,x1,y1=T(36,86,'putty',rad=1)
    feet(ic,x0,x1,y1+1,'chr',w=6,h=2)
    bay(ic,x0+4,y0+4,x1-4,'putty','fdd',acc='grnl'); bay(ic,x0+4,y0+12,x1-4,'putty','blank'); bay(ic,x0+4,y0+20,x1-4,'putty','blank')
    body(ic,x0+4,y0+30,x1-4,y0+44,'chr','panel',gain=.4)
    body(ic,x0+7,y0+32,x0+16,y0+37,'rdl','mhz',gain=.3)
    keylock(ic,x1-9,y0+35); led(ic,x0+7,y0+40,'grnl'); led(ic,x0+11,y0+40,'amb'); led(ic,x0+15,y0+40,'rdl')
    body(ic,x1-12,y0+40,x1-7,y0+42,'gun','turbo',gain=.2)
    hslots(ic,x0+5,y0+50,x1-5,y1-8,'putty',3)
    body(ic,x0+1,y1-5,x1-1,y1-1,'chr','plinth',gain=.4,tl=False)
    return ic
def babyat():
    ic,x0,y0,x1,y1=T(42,82,'ybg',rad=2)
    feet(ic,x0,x1,y1+1,'chr')
    bay(ic,x0+5,y0+5,x1-5,'gbg','cd',h=8); bay(ic,x0+5,y0+14,x1-5,'ybg','blank',h=8)
    fdd35(ic,x0+9,y0+27,x1-9,'gbg',h=6)
    button(ic,x0+9,y0+40,2,'ltg'); button(ic,x0+16,y0+40,1,'ltg'); led(ic,x1-12,y0+39,'grnl'); led(ic,x1-8,y0+39,'amb')
    body(ic,x0+5,y0+48,x1-5,y1-8,'ybg','door',gain=.5)
    vslots(ic,x0+12,y1-6,x1-12,y1-3,'ybg',2)
    return ic
def atxmid():
    ic,x0,y0,x1,y1=T(40,86,'gbg',rad=2)
    feet(ic,x0,x1,y1+1,'chr')
    for i in range(3): bay(ic,x0+4,y0+4+i*9,x1-4,'xtiv','cd',h=8,acc='grnl')
    fdd35(ic,x0+9,y0+33,x1-9,'xtiv',h=6)
    button(ic,(x0+x1)//2,y0+48,4,'pur','ltg'); led(ic,x0+8,y0+47,'grnl')
    for i in range(3):
        y=y0+60+i*7; body(ic,x0+5,y,x1-5,y+5,'gbg','rid%d'%i,gain=.5,rad=2); button(ic,x0+10,y+3,1,'pur')
    return ic
def matx():
    ic,x0,y0,x1,y1=T(86,30,'ltg',rad=3)
    feet(ic,x0,x1,y1+1,'chr',w=8)
    body(ic,x0+5,y0+5,x0+44,y0+14,'chr','cdr',gain=.4,tl=False)
    body(ic,x0+7,y0+7,x0+42,y0+12,'gbg','cd',gain=.4); hline(ic,x0+9,x0+36,y0+9,R['gbg'][0],'tray'); led(ic,x0+38,y0+10,'grnl',1,1)
    fdd35(ic,x0+50,y0+7,x0+72,'gbg',h=6)
    button(ic,x1-8,y0+10,3,'blu','chr'); led(ic,x1-10,y0+17,'grnl',2,1)
    hslots(ic,x0+6,y0+20,x1-6,y1-4,'ltg',2)
    return ic
def pc60():
    ic,x0,y0,x1,y1=T(38,86,'alu',rad=1)
    feet(ic,x0,x1,y1+1,'chr')
    for i in range(4): bay(ic,x0+3,y0+3+i*8,x1-3,'alu','blank',h=7)
    fdd35(ic,x0+3,y0+36,x1-12,'alud',h=5); button(ic,x1-7,y0+38,2,'alud'); led(ic,x1-8,y0+44,'blu',2,1)
    body(ic,x0+3,y0+48,x1-3,y1-4,'blu','glow',gain=.6,base=.3)
    fan(ic,(x0+x1)//2,y0+64,12,frame='blk',blade='blu',hub='gun',shape=None,lip=False,gap='navy2',tag='bf')
    for y in range(y0+49,y1-4,3): hline(ic,x0+3,x1-3,y,HI['alu'][0] if y<y0+70 else R['alu'][2],'slat'); hline(ic,x0+3,x1-3,y+1,R['alud'][0],'slat')
    return ic
def xaser():
    ic,x0,y0,x1,y1=T(40,86,'alu',rad=2)
    feet(ic,x0,x1,y1+1,'chr')
    body(ic,x0+4,y0+3,x1-4,y0+12,'gun','lcdp',gain=.4); body(ic,x0+7,y0+5,x1-14,y0+10,'cyn','lcd',gain=.3)
    for i in range(3): button(ic,x1-11+i*3,y0+8,1,'alud')
    cx=(x0+x1)//2
    body(ic,cx-5,y0+16,cx+5,y1-14,'gun','spine',gain=.6)
    for y in range(y0+16,y1-14):
        t=abs((y-(y0+16+y1-14)/2))/((y1-30-y0)/2); w=int(3+5*t)
        for x in range(cx-5-w,cx-5): P(ic,x,y,ic.q(R['red'],.5+.6*ic.key(x,y),x,y),'red')
        for x in range(cx+6,cx+6+w): P(ic,x,y,ic.q(R['red'],.4+.6*ic.key(x,y),x,y),'red')
    hslots(ic,x0+5,y1-10,x1-5,y1-4,'alu',2)
    return ic
def atxfull():
    ic,x0,y0,x1,y1=T(34,86,'alud',rad=1)
    feet(ic,x0,x1,y1+1,'chr')
    for i in range(4): bay(ic,x0+4,y0+4+i*8,x1-4,'gun','blank',h=7)
    fdd35(ic,x0+7,y0+37,x1-7,'gun',h=5); fdd35(ic,x0+7,y0+43,x1-7,'gun',h=5)
    button(ic,(x0+x1)//2,y0+54,3,'gun','blu')
    body(ic,x0+4,y0+62,x1-4,y1-4,'gun','mesh',gain=.5); perf_over(ic,x0+5,y0+63,x1-5,y1-5,'pdk','sq',2)
    vline(ic,x0+1,y0+3,y1-3,HI['alud'][1]); 
    return ic
def sonata():
    ic,x0,y0,x1,y1=T(40,86,'gun',rad=4,gain=1.0,base=.6)
    feet(ic,x0,x1,y1+1,'blk')
    gloss(ic,x0,y0,x1,y1,10,6,1,{'case'}); gloss(ic,x0,y0,x1,y1,20,2,1,{'case'})
    body(ic,x0+3,y0+40,x1-3,y0+46,'chr','port',gain=.4)
    for x in (x0+8,x0+14): body(ic,x,y0+42,x+3,y0+43,'nk','usb%d'%x,gain=.2)
    led(ic,x1-8,y0+42,'blu')
    for y in range(y0+49,y1-2):
        cur=int(3*math.sin((y-y0-49)/6))
        for x in range(x0+3,x1-2):
            if y>y0+49+ (x-x0)//6: P(ic,x,y,ic.q(R['alud'],.5+.7*ic.key(x,y),x,y),'door')
    return ic
def btx():
    ic,x0,y0,x1,y1=T(40,86,'alu',rad=1)
    feet(ic,x0,x1,y1+1,'chr')
    bay(ic,x0+4,y0+3,x1-4,'alud','mesh',h=6); bay(ic,x0+4,y0+10,x1-4,'alud','mesh',h=6)
    body(ic,x0+3,y0+18,x1-3,y1-3,'alud','door',gain=.6)
    for i in range(3): fan(ic,(x0+x1)//2,y0+29+i*21,9,frame='alud',blade='alu',hub='gun',shape='sq',fw=1,tag='bf%d'%i,frad=2)
    return ic
def stacker():
    ic,x0,y0,x1,y1=T(36,86,'alu',rad=1)
    feet(ic,x0,x1,y1+1,'chr')
    for i in range(10):
        y=y0+3+i*8
        if i in (6,7,8): continue
        bay(ic,x0+4,y,x1-4,'chr','mesh',h=7)
    body(ic,x0+4,y0+51,x1-4,y0+74,'chr','mod',gain=.4)
    fan(ic,(x0+x1)//2,y0+62,9,frame='chr',blade='alud',hub='gun',shape=None,lip=True,tag='mf')
    return ic
def p180():
    ic,x0,y0,x1,y1=T(34,86,'alu',rad=1,gain=.9)
    feet(ic,x0,x1,y1+1,'chr')
    body(ic,x0,y0,x1,y0+5,'gun','top',gain=.5)
    for x in (x0+2,x1-3):
        body(ic,x,y0+8,x+1,y1-6,'blk','vent%d'%x,gain=.2,tl=False)
        for y in range(y0+9,y1-6,3): P(ic,x,y,R['gun'][2],'rib'); P(ic,x+1,y,R['gun'][1],'rib')
    for y in range(y0+10,y1-8,6): hline(ic,x0+6,x1-6,y,R['alu'][1],'brush')
    body(ic,x0,y1-5,x1,y1,'gun','base',gain=.4)
    led(ic,(x0+x1)//2-1,y0+2,'blu',2,1)
    return ic
def cosmos():
    x0,y0,x1,y1=fbox(40,86); ic=CI(x0,y0,x1,y1)
    body(ic,x0+4,y0+5,x1-4,y1-5,'gun','front',gain=.7)
    for i in range(5): bay(ic,x0+7,y0+9+i*7,x1-7,'chr','mesh',h=6)
    perf_over(ic,x0+7,y0+48,x1-7,y1-9,'pdk','sq',2); 
    body(ic,x0,y0,x1,y0+4,'alu','rt',gain=.8,rad=1); body(ic,x0,y1-4,x1,y1,'alu','rb',gain=.6,rad=1)
    body(ic,x0,y0+4,x0+3,y1-4,'alu','lt',gain=.6); body(ic,x1-3,y0+4,x1,y1-4,'alu','rtt',gain=.5)
    led(ic,(x0+x1)//2-1,y0+46,'blu',2,1)
    return ic
def haf932():
    ic,x0,y0,x1,y1=T(38,86,'gun',rad=1,gain=.9,base=.6)
    feet(ic,x0,x1,y1+1,'blk')
    for i in range(6): bay(ic,x0+5,y0+4+i*7,x1-5,'chr','mesh',h=6)
    body(ic,x0+4,y0+48,x1-4,y1-4,'rdk','grill',gain=.4,base=.4)
    fan(ic,(x0+x1)//2,y0+64,13,frame='rdk',blade='red',hub='blk',shape=None,lip=False,gap='rdk',tag='rf')
    perf_over(ic,x0+4,y0+48,x1-4,y1-4,'blk','hex')
    for x in (x0,x1-1): body(ic,x,y0+8,x+1,y1-8,'chr','rib%d'%x,gain=.4)
    return ic
def d800():
    ic,x0,y0,x1,y1=T(34,86,'gun',rad=1,gain=.9,base=.62)
    feet(ic,x0,x1,y1+1,'blk')
    for y in range(y0+3,y0+30,2): hline(ic,x0+3,x1-3,y,R['gun'][1],'brush')
    hline(ic,x0+2,x1-2,y0+31,R['blk'][0],'door')
    for i in range(4): bay(ic,x0+5,y0+35+i*6,x1-5,'chr','sled',h=5,acc='blu')
    body(ic,x0+4,y0+62,x1-4,y1-4,'chr','intake',gain=.4); perf_over(ic,x0+5,y0+63,x1-5,y1-5,'blk','sq',2)
    led(ic,x1-6,y0+4,'blu',1,2)
    return ic
def torture():
    x0,y0,x1,y1=fbox(76,62,cy=63); ic=CI(x0,y0,x1,y1)
    body(ic,x0,y1-4,x1,y1,'glsw','base',gain=.6)
    body(ic,x0,y0,x0+3,y1-4,'glsw','upl',gain=.6); body(ic,x1-3,y0+12,x1,y1-4,'glsw','upr',gain=.5)
    body(ic,x0+4,y0+28,x1-4,y0+31,'glsw','tray',gain=.5)
    body(ic,x0+30,y0+20,x1-6,y0+27,'pcbG','board',gain=.5)
    for x in range(x0+34,x1-8,5): body(ic,x,y0+6,x+2,y0+20,'nk','brk%d'%x,gain=.4)
    body(ic,x0+4,y0+32,x0+30,y1-5,'gls','front',gain=.5)
    for cx in (x0+11,x0+23): ring(ic,cx,y0+45,6,lambda x,y,a:(HI['glsw'][0] if a>180 else R['glsw'][1]),'hole',w=2)
    body(ic,x0,y0,x0+28,y0+3,'glsw','handle',gain=.6); 
    for x in range(x0+8,x0+22): P(ic,x,y0+1,R['gls'][0],'slot'); P(ic,x,y0+2,R['gls'][0],'slot')
    for x in (x0+6,x0+26,x1-8): body(ic,x,y0+25,x+1,y0+27,'gf','so%d'%x,gain=.2)
    return ic
def phantom():
    x0,y0,x1,y1=fbox(36,86); ic=CI(x0,y0,x1,y1)
    body(ic,x0,y0+14,x1,y1-12,'wht','case',gain=.8)
    body(ic,x0-2,y0,x1+2,y0+13,'wht','top',gain=.8,cut=4,rad=2)
    body(ic,x0+4,y0+3,x1-4,y0+11,'chr','mesh',gain=.4); perf_over(ic,x0+5,y0+4,x1-5,y0+10,'blk','sq',2)
    for i in range(5): body(ic,x0+6+i*5,y0+17,x0+8+i*5,y0+19,'chr','fc%d'%i,gain=.2)
    body(ic,x0-2,y1-11,x1+2,y1,'wht','bot',gain=.6,rad=2)
    body(ic,x0+5,y1-22,x1-5,y1-3,'chr','intake',gain=.4,cut=6); perf_over(ic,x0+6,y1-21,x1-6,y1-4,'blk','hex',tags={'intake'})
    return ic
def airflow():
    ic,x0,y0,x1,y1=T(40,86,'gun',rad=1,gain=.9,base=.62)
    feet(ic,x0,x1,y1+1,'blk')
    bay(ic,x0+4,y0+4,x1-4,'chr','blank',h=7); bay(ic,x0+4,y0+12,x1-4,'chr','blank',h=7)
    body(ic,x0+4,y0+21,x1-4,y1-4,'pdk','mesh',gain=.3)
    perf_over(ic,x0+4,y0+21,x1-4,y1-4,'blk','chk',tags={'mesh'})
    for cy in (y0+36,y0+64): litfan(ic,(x0+x1)//2,cy,11,'sky',blade='chr',tag='af%d'%cy)
    return ic
R['ttn']=[(106,112,126),(116,122,134),(126,132,140),(138,142,143)]   # Define R4 Titanium Grey (cool neutral), one //48 family
HI['ttn']=[(176,182,190),(206,210,214)]
assert len({fam(c) for c in R['ttn']})==1
def r4():
    ic,x0,y0,x1,y1=T(38,86,'gun',rad=1,gain=1.0,base=.62)
    feet(ic,x0,x1,y1+1,'blk')
    for x in (x0+2,x1-4):
        body(ic,x,y0+6,x+2,y1-6,'blk','vent%d'%x,gain=.2,tl=False)
        for y in range(y0+7,y1-6,2): P(ic,x+1,y,R['chr'][1],'rib')
    # Titanium Grey brushed door panel between the vent strips
    body(ic,x0+5,y0+4,x1-7,y1-5,'ttn','door',gain=.55,base=.55)
    body(ic,x0+7,y0+5,x1-9,y0+8,'chr','hinge',gain=.3)
    for y in range(y0+12,y1-7,3): hline(ic,x0+6,x1-8,y,R['ttn'][0],'brush')
    led(ic,(x0+x1)//2-1,y0+2,'wht',3,1)
    return ic
def d900():
    ic,x0,y0,x1,y1=T(32,86,'gun',rad=1,gain=1.0,base=.62)
    for i in range(3): bay(ic,x0+4,y0+4+i*7,x1-4,'chr','blank',h=6)
    for y in range(y0+26,y0+50,2): hline(ic,x0+3,x1-3,y,R['gun'][1],'brush')
    body(ic,x0+3,y0+52,x1-3,y1-3,'rdk','intake',gain=.4,base=.35)
    perf_over(ic,x0+3,y0+52,x1-3,y1-3,'blk','row')
    for cy in (y0+61,y0+75): litfan(ic,(x0+x1)//2,cy,6,'rdl',blade='rdk',gap='blk',tag='rf%d'%cy,w=1)
    led(ic,x1-6,y0+4,'blu',1,1)
    return ic
def itx():
    ic,x0,y0,x1,y1=T(80,84,'gun',rad=7,gain=.9,base=.62)
    feet(ic,x0+6,x1-6,y1+1,'blk')
    body(ic,x0+5,y0+5,x1-5,y1-5,'chr','face',gain=.6,rad=5)
    litfan(ic,(x0+x1)//2-3,(y0+y1)//2,30,'alud',blade='gun',tag='bf',w=2)
    perf_over(ic,x0+5,y0+5,x1-5,y1-5,'blk','sq',2)
    disc(ic,x1-14,y1-14,3,'alu','emb'); P(ic,x1-14,y1-14,R['blk'][1],'embc')
    return ic
def h440():
    ic,x0,y0,x1,y1=T(36,86,'gun',rad=1,gain=.9,base=.62)
    feet(ic,x0,x1,y1+1,'blk')
    body(ic,x0+3,y0+5,x1-3,y1-12,'wht','panel',gain=.7)
    body(ic,x0+3,y1-10,x1-3,y1-4,'alud','plate',gain=.4)
    led(ic,(x0+x1)//2-1,y0+2,'wht',3,1)
    return ic
def m1():
    ic,x0,y0,x1,y1=T(56,84,'alud',rad=2,gain=.8)
    feet(ic,x0,x1,y1+1,'blk',w=8)
    body(ic,x0+4,y0+7,x1-4,y1-3,'gun','front',gain=.8,base=.6)
    body(ic,x0+4,y0+2,x1-4,y0+5,'chr','top',gain=.3); perf_over(ic,x0+4,y0+2,x1-4,y0+5,'blk','sq',2)
    for y in range(y0+12,y1-12,5): hline(ic,x0+7,x1-7,y,R['gun'][1],'brush')
    body(ic,x1-18,y1-9,x1-7,y1-6,'blk','io',gain=.2); P(ic,x1-16,y1-8,R['nk'][2],'u'); P(ic,x1-13,y1-8,R['nk'][2],'u'); led(ic,x1-10,y1-8,'blu',1,1)
    return ic
def defines():
    ic,x0,y0,x1,y1=T(42,84,'gun',rad=1,gain=1.0,base=.6)
    feet(ic,x0,x1,y1+1,'blk')
    for x in (x0+2,x1-6):
        body(ic,x,y0+4,x+4,y1-4,'chr','vent%d'%x,gain=.3)
        perf_over(ic,x,y0+4,x+4,y1-4,'blk','chk')
    gloss(ic,x0,y0,x1,y1,30,3,1,{'case'})
    led(ic,(x0+x1)//2-1,y0+3,'blu',3,1)
    return ic
def x570():
    ic,x0,y0,x1,y1=T(42,86,'gun',rad=1,gain=.9,base=.62)
    feet(ic,x0,x1,y1+1,'blk')
    glass(ic,x0+3,y0+3,x1-3,y1-7)
    for cy in (y0+17,y0+40,y0+63): hexring(ic,(x0+x1)//2,cy,10,'ice',w=2,tag='hx%d'%cy); disc(ic,(x0+x1)//2,cy,3,'gun','hb%d'%cy)
    gloss(ic,x0+3,y0+3,x1-3,y1-7,8,4,1,{'glass'})
    body(ic,x0+3,y1-6,x1-3,y1-2,'chr','base',gain=.3)
    return ic
def meshifyc():
    ic,x0,y0,x1,y1=T(42,84,'gun',rad=1,gain=.9,base=.6)
    feet(ic,x0,x1,y1+1,'blk')
    fx0,fy0,fx1,fy1=x0+3,y0+3,x1-3,y1-3
    for y in range(fy0,fy1+1):
        for x in range(fx0,fx1+1):
            u=(x-fx0)/7.0; v=(y-fy0)/9.0
            cell=(int(u)+int(v))%2; diag=(u%1)>(v%1)
            light=((int(u)%2)==0)^diag
            rp='chr' if light else 'blk'
            P(ic,x,y,ic.q(R[rp],.5+.6*ic.key(x,y),x,y),'facet%d'%light)
    perf_over(ic,fx0,fy0,fx1,fy1,'pdk','sq',2)
    return ic
def glass_tower(W,H,frame,pillar,fans,cool,gpu='gun',feetc='blk',pillar_rgb=None):
    ic,x0,y0,x1,y1=T(W,H,frame,rad=1,gain=.9,base=.62)
    feet(ic,x0,x1,y1+1,feetc)
    gx1=x1-3-(6 if pillar else 0)
    glass(ic,x0+3,y0+3,gx1,y1-6)
    for i in range(3):
        a=x0+5+i*((gx1-x0-6)//3); body(ic,a,y1-11,a+(gx1-x0-6)//3-3,y1-8,fans,'bf%d'%i,gain=.4)
        body(ic,a,y0+5,a+(gx1-x0-6)//3-3,y0+7,fans,'tf%d'%i,gain=.4)
    body(ic,x0+6,y0+46,gx1-4,y0+53,gpu,'gpu',gain=.6); hline(ic,x0+7,gx1-5,y0+46,R[fans][3],'gpul')
    disc(ic,x0+16,y0+26,7,cool,'pump'); disc(ic,x0+16,y0+26,4,'gun','pc')
    vline(ic,x0+5,y0+10,y1-14,R['blk'][2],'tray')
    gloss(ic,x0+3,y0+3,gx1,y1-6,14,4,1,{'glass'})
    if pillar:
        body(ic,gx1+1,y0+3,x1-3,y1-6,pillar,'pillar',gain=.6)
        if pillar_rgb:
            for y in range(y0+6,y1-8):
                h=pillar_rgb[((y-y0)//6)%len(pillar_rgb)]; P(ic,gx1+3,y,R[h][3],'strip'); P(ic,gx1+4,y,R[h][2],'strip')
        else: button(ic,gx1+3,y0+8,1,'gun')
    body(ic,x0+3,y1-5,x1-3,y1-2,frame,'base',gain=.3)
    return ic
def o11():
    ic=glass_tower(52,84,'gun','alud','pur','mag'); x0,y0,x1,y1=fbox(52,84); gloss(ic,x0+3,y0+3,x1-9,y1-6,4,6,1,{'glass'}); return ic
def mesh():
    ic,x0,y0,x1,y1=T(40,86,'chr',rad=1,gain=.9,base=.6)
    feet(ic,x0,x1,y1+1,'blk')
    body(ic,x0+3,y0+6,x1-3,y1-4,'pdk','mesh',gain=.3)
    perf_over(ic,x0+3,y0+6,x1-3,y1-4,'blk','hex',tags={'mesh'})
    for cy in (y0+20,y0+43,y0+66): litfan(ic,(x0+x1)//2,cy,9,'wmesh',blade='chr',tag='mf%d'%cy,w=1)
    body(ic,x0+3,y0+2,x1-3,y0+4,'alud','io',gain=.3)
    return ic
def o11xl(): return glass_tower(48,86,'gun','gun','cyn','cyn',pillar_rgb=['rdl','amb','yel','grnl','cyn','blu','pur','mag'])
def nr200():
    ic,x0,y0,x1,y1=T(54,80,'wht',rad=2,gain=.7,cy=60)
    body(ic,x0+2,y1+1,x0+9,y1+6,'wht','fl',gain=.4); body(ic,x1-9,y1+1,x1-2,y1+6,'wht','fr',gain=.3)
    body(ic,x0+3,y0+2,x1-3,y0+8,'chr','top',gain=.4)
    for y in range(y0+3,y0+8,2):
        for x in range(x0+5,x1-4,2): P(ic,x,y,R['blk'][2],'hole')
    body(ic,x0+3,y1-6,x1-3,y1-3,'ltg','bot',gain=.3)
    body(ic,x0+3,y0+7,x0+6,y1-6,'ltg','sl',gain=.4); body(ic,x1-6,y0+7,x1-3,y1-6,'ltg','sr',gain=.3)
    body(ic,x1-17,y1-12,x1-6,y1-9,'blk','io',gain=.2); button(ic,x1-10,y1-18,2,'ltg')
    return ic
def lancool():
    ic,x0,y0,x1,y1=T(40,86,'gun',rad=1,gain=.9,base=.62)
    feet(ic,x0,x1,y1+1,'blk')
    body(ic,x0+3,y0+3,x1-3,y1-9,'pdk','mesh',gain=.3)
    hues=['rdl','amb','yel','grnl','cyn','blu','pur','mag']
    for i,cy in enumerate((y0+16,y0+38,y0+60)): rgbfan(ic,(x0+x1)//2,cy,8,hues,blade='chr',tag='lf%d'%i)
    perf_over(ic,x0+3,y0+3,x1-3,y1-9,'blk','chk',tags={'mesh'})
    body(ic,x0+3,y1-8,x1-3,y1-3,'chr','shroud',gain=.4)
    return ic
def north(frame,wood,gap):
    def f(W,H):
        ic,x0,y0,x1,y1=T(W,H,frame,rad=1,gain=.8,base=.6)
        feet(ic,x0,x1,y1+1,'wal' if wood=='wal' else 'oak',w=4,h=3)
        slats(ic,x0+4,y0+4,x1-4,y1-4,wood,gap)
        return ic
    return f
def y60():
    ic,x0,y0,x1,y1=T(52,84,'red',rad=1,gain=.8,base=.6)
    feet(ic,x0,x1,y1+1,'blk')
    glass(ic,x0+3,y0+3,x1-3,y1-10)
    body(ic,x0+3,y0+3,x0+9,y1-10,'glsw','corner',gain=.5)
    gx0=(x0+x1)//2-8; body(ic,gx0,y0+8,gx0+18,y1-14,'gun','gpu',gain=.6)
    for cy in (y0+18,y0+38,y0+58): fan(ic,gx0+9,cy,7,frame='gun',blade='chr',hub='blk',shape=None,lip=True,tag='g%d'%cy)
    gloss(ic,x0+3,y0+3,x1-3,y1-10,16,3,1,{'glass'})
    body(ic,x0+3,y1-9,x1-3,y1-3,'blk','base',gain=.3); perf_over(ic,x0+4,y1-8,x1-4,y1-4,'pdk','sq',2)
    return ic
def o11v():
    x0,y0,x1,y1=fbox(56,84); ic=CI(x0,y0,x1,y1)
    body(ic,x0,y0,x1,y0+4,'wht','top',gain=.6); body(ic,x0,y1-6,x1,y1,'wht','base',gain=.5)
    feet(ic,x0,x1,y1+1,'wht',w=6,h=2)
    glass(ic,x0,y0+5,x1,y1-7,'glsw')
    body(ic,x0+4,y0+40,x1-4,y1-8,'wht','shroud',gain=.5)
    fan(ic,x0+20,y0+22,11,frame='wht',blade='wht',hub='wht',shape='sq',fw=2,gap='wmesh',tag='wf')
    for y in range(y1-17,y1-9,2): hline(ic,x0+30,x1-6,y,R['wmesh'][0],'vent')
    gloss(ic,x0,y0+5,x1,y1-7,20,4,1,{'glass'})
    return ic
def S():
    return {'k-xt':xt,'k-atdesk':atdesk,'k-attower':attower,'k-babyat':babyat,'k-atxmid':atxmid,'k-matx':matx,'k-pc60':pc60,
     'k-xaser':xaser,'k-atxfull':atxfull,'k-sonata':sonata,'k-btx':btx,'k-stacker':stacker,'k-p180':p180,'k-cosmos':cosmos,
     'k-haf932':haf932,'k-800d':d800,'k-torture':torture,'k-phantom':phantom,'k-airflow':airflow,'k-r4':r4,'k-900d':d900,
     'k-itx':itx,'k-h440':h440,'k-m1':m1,'k-defines':defines,'k-570x':x570,'k-meshifyc':meshifyc,'k-o11':o11,'k-mesh':mesh,
     'k-o11xl':o11xl,'k-nr200':nr200,'k-lancool':lancool,'k-north':lambda:north('wht','oak','ltg')(42,86),'k-y60':y60,
     'k-o11v':o11v,'k-northxl':lambda:north('gun','wal','pdk')(42,86)}
