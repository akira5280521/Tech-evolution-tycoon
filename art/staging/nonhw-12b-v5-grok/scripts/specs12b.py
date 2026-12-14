"""Batch 12B non-hardware v5 SotN icons: the 30 research tech-tree nodes (public/icons/tech/NN-*.png), node order 01-30.
SCRATCH, Grok Game Dev, Dec 13 2026. Built on the 12A kit chain (specs12a helpers -> srvkit/monkit/casekit/coolkit/
storagekit/cpukit). Straight front elevation or flat top-down only. No text, digits or logos. <=50 colours. Seeds: zlib.crc32."""
import zlib, math
import specs12a as A
from specs12a import *
from specs12a import ell, cyl_h, cyl_v
import coolkit as CK
NEWB={'ger':(120,124,134),'oxp':(120,80,160),'quartz':(170,190,200),'sapph':(60,90,130),'ivory':(214,204,176),
 'altb':(50,90,160),'impg':(130,136,130),'eniac':(40,40,48),'neon':(236,120,50),'ledr':(220,50,60),'ledg':(60,200,90),
 'ledb':(60,110,230),'flex':(30,30,40),'slab':(46,52,70),'chalk':(26,44,40),'gate':(150,90,200),'meter':(214,190,120),
 'felt':(90,104,80),'stone':(140,136,150),'water':(60,110,150),'gpap':(206,214,190),'grid2':(150,180,160),'ink2':(40,80,60)}
for k,c in NEWB.items():
    R[k]=mk(c); HI[k]=CK._hi(R[k])
for k in NEWB: assert len({fam(c) for c in R[k]})==1,k
T={}; ORDER=[]
def reg(key):
    def d(f): T[key]=f; ORDER.append(key); return f
    return d
def bulb(ic,cx,top,bot,w,tag,rp='bjar',fill='iron',fg=.2,neck=10):
    for y in range(top,bot+1):
        if y<top+w: ww=int(w*math.sqrt(max(0,1-((top+w-y)/w)**2)))
        elif y>bot-neck: ww=max(neck//2+2,int(w-(y-(bot-neck))*1.2))
        else: ww=w
        for x in range(cx-ww,cx+ww+1):
            edge=abs(x-cx)>=ww-1 or y==top
            ic.put(x,y,(HI[rp][0] if x<cx else R[rp][0]) if edge else ic.q(R[fill],fg+.25*ic.key(x,y),x,y),tag)
def gear(ic,cx,cy,ro,ri,n,rp,tag):
    for y in range(int(cy-ro)-1,int(cy+ro)+2):
        for x in range(int(cx-ro)-1,int(cx+ro)+2):
            d=math.hypot(x-cx,y-cy); a=math.atan2(y-cy,x-cx)
            tooth=(math.floor(a/(2*math.pi)*n*2)%2)==0
            if d<=ri or (d<=ro and tooth):
                u=((cx-x)+(cy-y))/(2*ro); ic.put(x,y,ic.q(R[rp],.5+.7*u,x,y,.5),tag)
    disc(ic,cx,cy,max(2,int(ri*.3)),'pdk',tag+'h')

def back(ic,x0,y0,x1,y1):
    '''dark back panel in gaps inside an object so the cool bounce rim never floats inside it'''
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if ic.px[y][x]==BG: ic.put(x,y,R['pdk'][0],'back')
def shift(ic,dx,dy):
    px=[[BG]*128 for _ in range(128)]; m=[[None]*128 for _ in range(128)]
    for y in range(128):
        for x in range(128):
            if ic.px[y][x]!=BG and 0<=x+dx<128 and 0<=y+dy<128: px[y+dy][x+dx]=ic.px[y][x]; m[y+dy][x+dx]=ic.m[y][x]
    ic.px=px; ic.m=m; return ic

@reg('01-groundwood-pulping')
def n01():   # Keller/Voelter grinder: grindstone in an iron housing, log pocket with screw press, pulp trough
    ic=CI(20,20,108,106)
    blk(ic,22,92,106,104,'iron','base'); blk(ic,26,82,102,92,'water','trough',gain=.4)
    disc(ic,70,54,30,'stone','stone'); ring(ic,70,54,30,R['iron'][0],'rim',w=2); disc(ic,70,54,6,'iron','axle')
    for a in range(0,360,30):
        x=int(70+18*math.cos(math.radians(a))); y=int(54+18*math.sin(math.radians(a))); P(ic,x,y,R['stone'][0],'grit')
    blk(ic,22,40,42,64,'iron','pocket'); blk(ic,26,44,40,60,'logend','log',gain=.5); ring(ic,33,52,4,R['logend'][0],'lr')
    blk(ic,24,24,40,38,'brass2','press',gain=.6); blk(ic,30,30,34,44,'leg','screw',gain=.3)
    for x in range(30,100,8): blk(ic,x,84,x+3,86,'gpap','pulp%d'%x,gain=.2)
    return ic
@reg('02-paper-machine')
def n02():   # Fourdrinier: headbox, wire table, press rolls, drying cylinders, reel (side elevation)
    ic=CI(18,30,110,100)
    blk(ic,20,62,32,84,'iron','headbox'); blk(ic,20,58,34,62,'water','vat',gain=.3)
    blk(ic,32,74,70,78,'gpap','wire',gain=.4); disc(ic,36,80,4,'iron','wr1'); disc(ic,68,80,4,'iron','wr2')
    for cx in (52,74,96): disc(ic,cx,48,10,'chrome','dc%d'%cx)
    disc(ic,78,74,6,'felt','pr1'); disc(ic,78,86,6,'felt','pr2')
    blk(ic,30,60,108,62,'gpap','web',gain=.2)
    disc(ic,100,84,9,'cardst','reel'); ring(ic,100,84,4,R['cardsh'][0],'rr')
    blk(ic,20,94,108,100,'iron','bed')
    return shift(ic,0,-6)
@reg('03-difference-engine')
def n03():   # Difference Engine: columns of stacked brass figure wheels between bronze frames, crank right
    ic=CI(20,20,108,106)
    blk(ic,22,22,100,28,'bark','top'); blk(ic,22,96,100,104,'bark','bot')
    for x in (36,61,86):
        blk(ic,x-1,28,x+1,96,'chrome','sh%d'%x,gain=.3)
        for y in range(32,92,9): blk(ic,x-10,y,x+10,y+5,'brass2','w%d_%d'%(x,y),gain=.8,rad=2)
    blk(ic,100,54,104,58,'chrome','cs'); blk(ic,104,46,108,58,'iron','arm'); disc(ic,106,44,3,'wood2','knob')
    return ic
@reg('04-analytical-engine')
def n04():   # Analytical Engine mill (plan view): ring of figure-wheel columns round the big centre gear, card chain in
    ic=CI(20,20,108,108)
    disc(ic,66,64,40,'iron','plate')
    gear(ic,66,64,15,12,14,'brass2','cg')
    for i in range(8):
        a=math.radians(i*45+22); gear(ic,int(66+28*math.cos(a)),int(64+28*math.sin(a)),7,5,8,'gold2','g%d'%i)
    blk(ic,18,22,31,108,'cardst','chain',gain=.4)
    for i,y in enumerate(range(30,108,9)):
        hline(ic,19,30,y,R['cardsh'][0],'seam'); P(ic,21+(i%3)*3,y-5,R['bark'][0],'h'); P(ic,27-(i%2)*3,y-3,R['bark'][0],'h')
    ring(ic,66,64,40,R['iron'][0],'orim',w=3)
    return ic
@reg('05-boolean-algebra')
def n05():   # Jevons logic piano (1866): tall mahogany cabinet, figured panel, four rows of ivory letter tiles (blank here), knob rail, keyboard shelf (front elevation)
    ic=CI(32,20,96,108)
    blk(ic,42,20,86,92,'wood2','cab',gain=.7)
    blk(ic,46,24,82,43,'wal','upan',gain=.5)
    for i in range(8): disc(ic,50+i*4+(i>3)*0,47,1,'ivory','kn%d'%i,gain=.4)
    for r in range(4):
        y=51+r*8
        blk(ic,46,y,82,y+5,'bake','row%d'%r,gain=.3)
        for i in range(9): blk(ic,47+i*4,y+1,49+i*4,y+3,'ivory','t%d_%d'%(r,i),gain=.3)
    blk(ic,46,83,82,92,'wal','lpan',gain=.5)
    blk(ic,34,88,94,99,'wood2','board',gain=.6)
    blk(ic,32,99,96,108,'bake','recess',gain=.3)
    for i in range(14): blk(ic,35+i*4,100,37+i*4,104,'ivory','k%d'%i,gain=.3)
    return ic
@reg('06-electric-tabulator')
def n06():   # Hollerith 1890: dial counter panel on an oak cabinet, card press on the desk, sorting box right
    ic=CI(18,20,110,108)
    blk(ic,22,22,92,66,'wood2','cab',gain=.6)
    for j in range(3):
        for i in range(4):
            cx=32+i*17; cy=32+j*12; disc(ic,cx,cy,5,'ivory','d%d%d'%(i,j)); a=zlib.crc32(f'h{i}{j}'.encode())%8
            P(ic,cx,cy,R['bake'][0],'hd'); P(ic,cx+[1,1,0,-1,-1,-1,0,1][a],cy+[0,1,1,1,0,-1,-1,-1][a],R['bake'][0],'hd')
    blk(ic,20,68,94,74,'bark','desk'); blk(ic,26,74,32,104,'bark','lg1'); blk(ic,82,74,88,104,'bark','lg2')
    blk(ic,36,60,62,68,'iron','press'); blk(ic,46,52,50,60,'chrome','lever'); blk(ic,64,62,80,68,'cardst','card',gain=.3)
    blk(ic,94,40,110,104,'oak','sorter',gain=.5); 
    for y in range(46,100,9): hline(ic,96,108,y,R['wal'][1],'lid%d'%y)
    back(ic,31,75,81,91)
    back(ic,93,30,93,67)
    return ic
@reg('07-telegraph-line')
def n07():   # Morse line: pole with crossarm and glass insulators, wires; brass Morse key on a base
    ic=CI(20,18,108,108)
    blk(ic,60,20,67,104,'wood2','pole',gain=.5); blk(ic,30,30,98,35,'bark','arm')
    for x in (34,48,78,92): blk(ic,x,24,x+5,30,'mala','ins%d'%x,gain=.5,rad=1)
    for x0,x1,y in ((18,34,27),(39,48,27),(83,92,27),(97,110,27)):
        for x in range(x0,x1+1): P(ic,x,y+int(2*math.sin((x-x0)/max(1,x1-x0)*math.pi)),R['cu'][2],'wire')
    blk(ic,58,42,69,46,'bark','arm2'); blk(ic,22,90,56,104,'wood2','kb',gain=.5)
    blk(ic,26,84,52,88,'brass2','lev',gain=.6); disc(ic,30,82,4,'bake','knob'); blk(ic,44,88,48,90,'brass2','pv')
    blk(ic,72,94,104,104,'bark','sounder'); blk(ic,76,86,100,92,'brass2','sbar',gain=.5)
    back(ic,57,47,59,104)
    back(ic,68,92,71,104)
    return ic
@reg('08-glass-blowing-machine')
def n08():   # Owens-style press-and-blow head: iron frame, blowhead, split mould with glowing bottle, rotary table
    ic=CI(20,18,108,106)
    blk(ic,22,22,30,96,'iron','c1'); blk(ic,98,22,106,96,'iron','c2'); blk(ic,22,20,106,28,'iron','xh')
    blk(ic,58,28,70,40,'chrome','blow',gain=.5); blk(ic,62,40,66,46,'chrome','noz')
    blk(ic,36,46,58,90,'gun','m1',gain=.6); blk(ic,70,46,92,90,'gun','m2',gain=.6)
    poly(ic,[(60,46),(68,46),(68,54),(74,62),(74,88),(54,88),(54,62),(60,54)],'glow','bottle',gain=.6)
    blk(ic,58,62,62,80,'hot','gl',gain=.3)
    blk(ic,20,92,108,104,'brass2','table',gain=.6)
    back(ic,31,29,97,91)
    return ic
@reg('09-incandescent-lamp')
def n09():   # Edison 1879 carbon-filament lamp: big pear glass, exhaust tip, carbon loop, screw base (scaled up to match the old PNG weight)
    ic=CI(32,18,96,108)
    blk(ic,62,18,66,23,'bjar','tip')
    bulb(ic,64,22,86,30,'bulb',fill='brass2',fg=.45,neck=16)
    for t in range(70):
        a=math.pi*t/69; x=int(64-15*math.cos(a)); y=int(58-24*math.sin(a)); ic.put(x,y,R['hot'][3],'fil'); ic.put(x,y+1,R['glow'][2],'fil'); ic.put(x+1,y,R['glow'][2],'fil')
    for y in range(58,86):
        k=(y-58)/27; ic.put(int(49+10*k),y,R['leg'][2],'l1'); ic.put(int(79-10*k),y,R['leg'][1],'l2')
    sheen(ic,42,30,56,70,tags=('bulb',),w=3)
    blk(ic,48,84,80,93,'ivory','ins',gain=.4)
    blk(ic,50,92,78,105,'brass2','thr',gain=.6)
    for y in range(95,105,4): hline(ic,51,77,y,R['brass2'][0],'grv')
    blk(ic,56,106,72,109,'bake','foot')
    return ic
@reg('10-thermionic-emission')
def n10():   # Edison effect: bulb with filament and a metal plate, lead to a galvanometer with needle
    ic=CI(20,20,108,104)
    bulb(ic,46,22,82,20,'bulb',fill='bake',fg=.1,neck=10)
    for t in range(40):
        a=math.pi*t/39; x=int(46-7*math.cos(a)); y=int(70-12*math.sin(a)); ic.put(x,y,R['hot'][3],'fil')
    blk(ic,36,36,56,46,'chrome','plate',gain=.6); vline(ic,46,26,36,R['leg'][2],'pl')
    blk(ic,36,82,56,92,'brass2','base',gain=.5)
    for x in range(56,78): P(ic,x,40,R['cu'][2],'lead')
    disc(ic,88,62,18,'brass2','gal'); disc(ic,88,62,14,'ivory','face')
    for t in range(12): P(ic,88+int(t*.6),62-t,R['redw'][2],'needle')
    disc(ic,88,62,2,'bake','pivot'); blk(ic,72,82,104,90,'wood2','gbase')
    back(ic,66,44,71,88)
    return shift(ic,-3,5)
@reg('11-diode-valve')
def n11():   # Fleming oscillation valve: round bulb, cylindrical anode around the filament, two-pin base
    ic=CI(30,18,98,108)
    for y in range(20,86):
        for x in range(30,99):
            d=math.hypot(x-64,y-52)
            if d<=32:
                edge=d>30.5; ic.put(x,y,(HI['bjar'][0] if x<64 else R['bjar'][0]) if edge else ic.q(R['bake'],.15+.3*ic.key(x,y),x,y),'bulb')
    cyl_v(ic,52,38,76,66,'chrome','anode'); blk(ic,62,44,66,62,'hot','fil',gain=.3)
    vline(ic,64,22,38,R['leg'][2],'top'); blk(ic,56,84,72,90,'bjar','stem',gain=.3)
    blk(ic,48,90,80,102,'bake','base',rad=2); blk(ic,54,102,57,108,'brass2','p1'); blk(ic,71,102,74,108,'brass2','p2')
    sheen(ic,40,28,56,64,tags=('bulb',),w=2)
    return ic
@reg('12-triode')
def n12():   # De Forest Audion: tubular bulb, plate, zigzag grid, filament, three leads, candelabra base
    ic=CI(38,18,90,108)
    for y in range(20,90):
        w=20 if y>30 else int(20*math.sqrt(max(0,1-((30-y)/10)**2)))
        for x in range(64-w,65+w):
            edge=abs(x-64)>=w-1 or y==20
            ic.put(x,y,(HI['bjar'][0] if x<64 else R['bjar'][0]) if edge else ic.q(R['slab'],.25+.3*ic.key(x,y),x,y),'bulb')
    blk(ic,48,32,80,50,'chrome','plate',gain=.6)
    for i in range(14):
        x=50+i*2; y0=54 if i%2 else 58; vline(ic,x,y0,y0+4,R['nk'][2],'grid')
    blk(ic,52,66,76,70,'hot','fil',gain=.3)
    vline(ic,64,14,38,R['leg'][2],'top'); vline(ic,54,70,90,R['leg'][2],'l1'); vline(ic,74,70,90,R['leg'][1],'l2')
    blk(ic,46,90,82,104,'brass2','base',gain=.6,rad=1)
    sheen(ic,48,26,58,80,tags=('bulb',),w=2)
    return ic
@reg('13-computable-numbers')
def n13():   # SYMBOLIC: Turing machine - paper tape of marked/blank cells under a read-write head carriage
    ic=CI(18,24,110,104)
    blk(ic,18,62,110,80,'cardst','tape',gain=.5)
    for i,x in enumerate(range(20,110,10)):
        vline(ic,x,62,80,R['cardsh'][0],'cell')
        if zlib.crc32(f't{i}'.encode())%2: blk(ic,x+3,67,x+7,75,'bake','mk%d'%i,gain=.2)
    blk(ic,44,28,84,58,'brass2','head',gain=.7,rad=2); blk(ic,50,34,78,48,'iron','win'); disc(ic,64,41,4,'glow','lamp')
    poly(ic,[(58,58),(70,58),(64,64)],'iron','ptr')
    disc(ic,28,92,10,'wood2','sp1'); disc(ic,100,92,10,'wood2','sp2'); disc(ic,28,92,3,'iron','a1'); disc(ic,100,92,3,'iron','a2')
    back(ic,39,81,89,90)
    return ic
@reg('14-electronic-computer')
def n14():   # ENIAC: three black panel units with neon lamp grids and plug cables, function-table knob rows below
    ic=CI(18,18,110,108)
    for k,x in enumerate((20,50,80)):
        blk(ic,x,20,x+27,82,'eniac','pan%d'%k,gain=.7)
        for j in range(5):
            for i in range(5): P(ic,x+5+i*4,26+j*4,R['neon'][3 if zlib.crc32(f'e{k}{i}{j}'.encode())%3 else 0],'lamp')
        for j in range(3): blk(ic,x+4,50+j*9,x+23,53+j*9,'gun','sock%d%d'%(k,j),gain=.3)
    for x in range(26,104,13): blk(ic,x,82,x+3,90,'bark','cab%d'%x,gain=.2)
    blk(ic,20,90,108,106,'gun','ft',gain=.6)
    for x in range(26,104,8): disc(ic,x,98,3,'chrome','kn%d'%x)
    back(ic,20,83,107,89)
    return ic
@reg('15-point-contact-transistor')
def n15():   # 1947 point-contact: germanium slab on a base, plastic wedge with gold foil tip, spring clip above (scaled up)
    ic=CI(22,18,106,108)
    blk(ic,24,92,104,104,'brass2','base',gain=.6); blk(ic,36,76,92,92,'ger','ge',gain=.6)
    poly(ic,[(42,34),(86,34),(64,80)],'quartz','wedge',gain=.6)
    poly(ic,[(56,56),(72,56),(64,80)],'gold2','foil'); blk(ic,62,66,66,80,'gold2','foilt')
    for t in range(44):
        x=int(30+68*t/43); y=int(30-10*math.sin(math.pi*t/43)); blk(ic,x,y,x+2,y+2,'chrome','spr',gain=.2)
    blk(ic,26,30,33,92,'chrome','post1',gain=.3); blk(ic,95,30,102,92,'chrome','post2',gain=.3)
    blk(ic,28,104,34,108,'cu','lead1'); blk(ic,94,104,100,108,'cu','lead2')
    back(ic,34,36,94,91)
    return ic
@reg('16-zone-refining')
def n16():   # Pfann 1951 multi-pass: long quartz tube, graphite boat, three heater rings with three molten zones, rail carriage
    ic=CI(18,36,110,100)
    blk(ic,18,88,110,96,'iron','rail'); blk(ic,18,58,30,88,'gun','motor',gain=.6); disc(ic,24,66,3,'ledr','mled')
    cyl_h(ic,30,56,110,76,'quartz','tube'); blk(ic,32,66,108,72,'bake','boat',gain=.3); cyl_h(ic,34,62,106,68,'ger','ingot')
    for x in (46,70,94):
        blk(ic,x-5,50,x+5,82,'cu','coil%d'%x,gain=.5)
        for y in range(52,82,3): hline(ic,x-5,x+5,y,R['cu'][0],'ct%d'%x)
        blk(ic,x-3,62,x+3,68,'glow','z%d'%x,gain=.3)
    for x in (46,70,94): blk(ic,x-2,82,x+2,88,'iron','cl%d'%x)
    back(ic,30,77,110,87)
    return shift(ic,0,-10)
@reg('17-silicon-transistor')
def n17():   # TI 1954 grown-junction silicon: n-p-n bar welded to three posts on a round header under a glass cap
    ic=CI(28,18,100,108)
    blk(ic,32,84,96,94,'chrome','header',gain=.7,rad=2)
    for y in range(22,85):
        w=28 if y>34 else int(28*math.sqrt(max(0,1-((34-y)/12)**2)))
        for x in range(64-w,65+w):
            edge=abs(x-64)>=w-1 or y==22
            ic.put(x,y,(HI['bjar'][0] if x<64 else R['bjar'][0]) if edge else ic.q(R['slab'],.2+.3*ic.key(x,y),x,y),'cap')
    for x in (50,64,78): blk(ic,x-1,52,x+1,84,'nk','post%d'%x,gain=.3)
    blk(ic,58,36,70,50,'si','n1',gain=.4); blk(ic,58,50,70,54,'oxp','p',gain=.2); blk(ic,58,54,70,68,'si','n2',gain=.4)
    for x in range(51,58): P(ic,x,52,R['gold2'][2],'w1')
    for x in range(71,78): P(ic,x,60,R['gold2'][2],'w2')
    for x in (50,64,78): blk(ic,x-1,94,x+1,108,'leg','lead%d'%x,gain=.2)
    sheen(ic,42,30,56,80,tags=('cap',),w=2)
    return ic
@reg('18-planar-process')
def n18():   # Hoerni planar transistor die (top-down): oxide square, base ring, emitter dot, aluminium pads, gold bonds
    ic=CI(20,20,108,108)
    blk(ic,24,24,104,104,'oxp','die',gain=.7)
    disc(ic,64,64,26,'teal','base'); disc(ic,64,64,12,'wtea','emit')
    for x in range(40,90,8): hline(ic,26,102,x-14,R['oxp'][0],'scr%d'%x) if False else None
    blk(ic,44,60,56,68,'chrome','pe',gain=.5,rad=2); blk(ic,72,44,84,52,'chrome','pb',gain=.5,rad=2)
    for t in range(22): blk(ic,44-t,62,45-t,63,'gold2','bw1',gain=.2)
    for t in range(20): blk(ic,84+t,46-t//2,85+t,47-t//2,'gold2','bw2',gain=.2)
    return ic
@reg('19-integrated-circuit')
def n19():   # Kilby 1958 (top-down): germanium sliver on a glass slide, black wax blobs, gold flying wires (scaled up)
    ic=CI(20,22,108,104)
    blk(ic,20,24,108,102,'quartz','slide',gain=.6)
    blk(ic,32,46,96,82,'ger','bar',gain=.6)
    for (x,y,r) in ((44,52,8),(86,78,9),(64,50,6)): disc(ic,x,y,r,'bake','wax%d'%x)
    def wire(x0,y0,x1,y1,tag):
        for t in range(34):
            x=int(x0+(x1-x0)*t/33); y=int(y0+(y1-y0)*t/33-6*math.sin(math.pi*t/33)); P(ic,x,y,R['gold2'][3],tag); P(ic,x,y+1,R['gold2'][2],tag); P(ic,x+1,y,R['gold2'][2],tag)
    wire(33,38,46,56,'fw1'); wire(33,92,60,80,'fw2'); wire(95,38,80,56,'fw3'); wire(95,92,88,82,'fw4'); wire(64,94,64,82,'fw5')
    for (x,y) in ((26,29),(26,87),(92,29),(92,87),(60,92)): blk(ic,x,y,x+8,y+8,'gold2','pad%d%d'%(x,y),gain=.4)
    return ic
@reg('20-moores-law')
def n20():   # SYMBOLIC: log-grid graph paper, rising line whose data points are ever-denser chip squares
    ic=CI(20,20,108,108)
    blk(ic,22,22,106,106,'gpap','paper',gain=.5)
    for v in range(30,106,10): vline(ic,v,24,104,R['grid2'][0],'gv%d'%v); hline(ic,24,104,v,R['grid2'][0],'gh%d'%v)
    blk(ic,26,24,28,100,'ink2','ax',gain=.2); blk(ic,26,100,104,102,'ink2','ay',gain=.2)
    pts=[(36,92,3),(52,80,4),(68,64,5),(86,44,6)]
    for (a,b) in zip(pts,pts[1:]):
        for t in range(24): x=int(a[0]+(b[0]-a[0])*t/23); y=int(a[1]+(b[1]-a[1])*t/23); blk(ic,x,y,x+1,y+1,'ink2','ln',gain=.2)
    for i,(x,y,r) in enumerate(pts):
        blk(ic,x-r,y-r,x+r,y+r,'bake','ch%d'%i,gain=.4)
        for k in range(r): P(ic,x-r+1+2*k if x-r+1+2*k<=x+r-1 else x,y-r-1,R['leg'][2],'pin')
    poly(ic,[(92,34),(102,28),(100,40)],'ink2','arr')
    return ic
@reg('21-packet-network')
def n21():   # ARPANET IMP: ruggedized grey DDP-516 cabinet, lifting eyes, lamp/toggle panel, cable trunk to a second node
    ic=CI(20,18,108,108)
    blk(ic,30,26,78,104,'impg','cab',gain=.7,rad=1); disc(ic,36,22,3,'chrome','e1'); disc(ic,72,22,3,'chrome','e2')
    blk(ic,34,32,74,52,'slab','panel',gain=.4)
    lamps(ic,37,35,12,2,3,4,'amb','imp',dens=2); toggles(ic,37,44,12,3,'chrome',h=4)
    for y in range(58,98,8): hseam(ic,34,74,y,'gun',1)
    blk(ic,34,62,46,72,'gun','vent',gain=.3)
    blk(ic,78,80,94,84,'bark','trunk',gain=.3); blk(ic,92,60,108,104,'impg','n2',gain=.5); blk(ic,95,64,105,72,'slab','p2',gain=.3)
    lamps(ic,97,67,4,1,2,1,'ledg','n2',dens=2)
    back(ic,79,60,91,79)
    back(ic,79,85,91,104)
    return shift(ic,-5,0)
@reg('22-microprocessor')
def n22():   # 4004-style die (top-down): silicon die with abstract functional blocks, bond pads, wires to lead frame
    ic=CI(20,20,108,108)
    blk(ic,22,22,106,106,'cer','pkg',gain=.6,rad=2); blk(ic,36,36,92,92,'gold2','cav',gain=.6)
    blk(ic,42,42,86,86,'nbr','die',gain=.6)
    for (x0,y0,x1,y1,rp) in ((46,46,62,62,'sapph'),(66,46,82,58,'mala'),(46,66,58,82,'teal'),(62,62,82,82,'sapph')):
        blk(ic,x0,y0,x1,y1,rp,'blk%d%d'%(x0,y0),gain=.4)
    for i in range(4):
        for (x,y) in ((44+i*12,40),(44+i*12,86),(40,44+i*12),(86,44+i*12)): blk(ic,x,y,x+2,y+2,'chrome','bp%d%d'%(x,y),gain=.2)
    for i in range(8):
        x=26+i*10; blk(ic,x,18,x+3,24,'gold2','lt%d'%i,gain=.3); blk(ic,x,104,x+3,110,'gold2','lb%d'%i,gain=.3)
    return ic
@reg('23-gui')
def n23():   # Xerox Alto: portrait display with windows and pointer, keyboard strip, three-button mouse
    ic=CI(22,18,106,108)
    blk(ic,34,20,86,92,'ivory','case',gain=.7,rad=2); blk(ic,38,24,82,86,'pdk','bez',gain=.3)
    scr(ic,40,26,80,84,'wlab',base=.55,gain=.4)
    blk(ic,44,32,70,50,'gry','win1',gain=.3); blk(ic,44,32,70,34,'gun','tb1'); blk(ic,54,56,78,78,'gry','win2',gain=.3); blk(ic,54,56,78,58,'gun','tb2')
    poly(ic,[(48,58),(48,72),(51,69),(54,75),(56,74),(53,68),(57,68)],'bake','ptr',gain=.2)
    blk(ic,24,94,84,104,'beigd','kbd',gain=.5)
    for x in range(27,82,5): blk(ic,x,96,x+3,99,'ivory','k%d'%x,gain=.2)
    blk(ic,90,90,104,106,'gun','mouse',gain=.6,rad=3)
    for i in range(3): blk(ic,92+i*4,92,94+i*4,96,'blk','mb%d'%i,gain=.2)
    return ic
@reg('24-home-computer-kit')
def n24():   # Altair 8800-style kit: light-blue case frame, dark front panel, red LED rows, silver toggle rows
    ic=CI(18,36,110,96)
    blk(ic,20,40,108,92,'altb','case',gain=.6,rad=1); blk(ic,22,44,106,88,'gun','panel',gain=.5)
    for row,y in enumerate((46,52)):
        for i in range(16): blk(ic,26+i*5,y,27+i*5,y+1,'ledr','l%d%d'%(row,i),gain=.2) if zlib.crc32(f'a{row}{i}'.encode())%3 else blk(ic,26+i*5,y,27+i*5,y+1,'rdk','o%d%d'%(row,i),gain=.1)
    for row,y in enumerate((64,76)):
        for i in range(16): toggles(ic,26+i*5,y,1,5,'chrome',h=6)
    blk(ic,22,92,32,96,'blk','f1'); blk(ic,96,92,106,96,'blk','f2')
    return shift(ic,0,-5)
@reg('25-3d-accelerator')
def n25():   # 1996 consumer 3D add-in (PCI): green board, bracket left, two big graphics chips, memory, gold fingers
    ic=CI(18,30,110,98)
    blk(ic,26,36,108,84,'pcb','pcb',gain=.6); blk(ic,20,30,25,96,'steelp','brk',gain=.4)
    for y in (42,70): blk(ic,21,y,24,y+6,'blk','port%d'%y)
    blk(ic,40,46,62,68,'blk','fbi',gain=.6); blk(ic,70,46,92,68,'blk','tmu',gain=.6)
    for c in (51,81): blk(ic,c-5,52,c+5,62,'chrome','cl%d'%c,gain=.4)
    for x in range(36,100,8): blk(ic,x,38,x+5,43,'dip','m%d'%x); blk(ic,x,72,x+5,78,'dip','n%d'%x)
    for x in range(44,104,2):
        if x not in (70,72): vline(ic,x,85,92,R['gf'][2],'fg%d'%x)
    blk(ic,44,84,104,85,'pcb','lip',gain=.2)
    return ic
@reg('26-programmable-shaders')
def n26():   # Programmable shaders: one big shaded, specular sphere on a checker floor (per-pixel lit; CRT removed for 64 px impact)
    ic=CI(22,20,106,108)
    cx,cy,r=64,57,37
    Lr=[R['navyd'][0],R['navyd'][2],R['gate'][0],R['gate'][1],R['gate'][2],R['gate'][3]]
    for y in range(cy-r,cy+r+1):
        for x in range(cx-r,cx+r+1):
            nx=(x-cx)/r; ny=(y-cy)/r; d2=nx*nx+ny*ny
            if d2>1.0: continue
            nz=math.sqrt(1-d2); l=max(0,(-.52*nx-.6*ny+.6*nz))
            c=ic.q(Lr,.12+.95*l,x,y,.7)
            if d2>.8 and nx+ny>.45: c=R['cyn'][1] if (x+y)%2 else R['navyd'][2]
            ic.put(x,y,c,'sph')
    blk(ic,46,34,53,38,'meter','spec1',gain=.1); blk(ic,44,38,48,42,'meter','spec2',gain=.1)
    blk(ic,24,96,104,108,'slab','floor',gain=.5)
    for y in range(97,108):
        for x in range(25,104):
            if ((x//8)+((y-97)//4))%2: ic.put(x,y,R['teal'][1],'chk')
    for y in range(95,100):
        for x in range(36,98):
            if (x-66)**2/900+(y-97)**2/9<=1: ic.put(x,y,R['bake'][0],'shd')
    return ic
@reg('27-rgb-leds')
def n27():   # Addressable RGB strip: reel at left, flexible strip with 5050 LED packages lit in sequence, copper cut pads
    ic=CI(18,26,110,102)
    disc(ic,36,62,22,'blk','reel'); disc(ic,36,62,15,'flex','wound'); disc(ic,36,62,6,'chrome','hub')
    blk(ic,34,72,110,92,'flex','strip',gain=.5)
    for i,rp in enumerate(['ledr','amb','ledg','cyn','ledb']):
        x=42+i*14; blk(ic,x,75,x+9,88,'wlab','pk%d'%i,gain=.2); blk(ic,x+2,77,x+7,86,rp,'led%d'%i,gain=.3)
        blk(ic,x+11,79,x+12,84,'cu','pad%d'%i,gain=.1)
    back(ic,36,64,58,71)
    return ic
@reg('28-shors-algorithm')
def n28():   # 2001 IBM 7-spin NMR quantum computer: sample tube (cap, spinner turbine, liquid with seven spin atoms) rising from the magnet dewar (front elevation; tube width exaggerated)
    ic=CI(22,20,106,108)
    blk(ic,54,20,74,32,'grn','cap',gain=.5)
    blk(ic,50,32,78,94,'quartz','tube',gain=.5)
    blk(ic,51,58,77,94,'amb','liquid',gain=.5)
    for y in (64,72,80,88): hline(ic,51,77,y,R['amb'][0],'mn%d'%y)
    pts=[(58,64),(70,62),(59,73),(71,74),(58,83),(70,85),(64,78)]
    for a,b in ((0,2),(1,3),(2,6),(3,6),(4,6),(5,6),(2,3)):
        (x0,y0),(x1,y1)=pts[a],pts[b]
        for t in range(11): P(ic,int(x0+(x1-x0)*t/10),int(y0+(y1-y0)*t/10),R['gun'][1],'bd')
    for i,(x,y) in enumerate(pts): disc(ic,x,y,3,'cyn' if i<5 else 'meter','at%d'%i,gain=.6)
    blk(ic,42,34,86,54,'ivory','turb',gain=.6)
    for x in (47,54,61,68,75,81): vline(ic,x,37,51,R['ivory'][0],'fin%d'%x)
    blk(ic,22,92,106,108,'gun','dewar',gain=.6,rad=2)
    blk(ic,22,99,106,102,'altb','band',gain=.4)
    blk(ic,44,88,84,94,'chrome','bore',gain=.5)
    return ic
@reg('29-superconducting-qubit')
def n29():   # 1999 Cooper-pair-box qubit chip in a gold-plated copper sample box with two SMA ports (top-down)
    ic=CI(18,24,110,104)
    blk(ic,26,30,102,98,'gold2','box',gain=.7,rad=3); blk(ic,40,44,88,84,'goldd','well',gain=.4)
    blk(ic,48,50,80,78,'sapph','chip',gain=.5)
    for i in range(6): hline(ic,50,78,52+i*4,R['chrome'][1],'mea%d'%i)
    blk(ic,60,74,68,77,'nk','island',gain=.2); blk(ic,63,70,65,74,'nk','jj',gain=.1)
    for x0,x1 in ((18,30),(98,110)):
        blk(ic,x0,58,x1,70,'chrome','sma%d'%x0,gain=.5); blk(ic,x0+3,61,x1-3,67,'gun','smai%d'%x0)
    for (x,y) in ((30,34),(94,34),(30,90),(94,90)): disc(ic,x,y,2,'cu','sc%d%d'%(x,y))
    return ic
@reg('30-quantum-advantage')
def n30():   # Sycamore-style processor: square chip with a 4x4 lattice of big cross-shaped qubits, gold frame, ring of coax ports (scaled up)
    ic=CI(20,20,108,108)
    blk(ic,22,22,106,106,'gold2','frame',gain=.6,rad=2)
    for i in range(7):
        for (x,y) in ((30+i*11,24),(30+i*11,100),(24,30+i*11),(100,30+i*11)): blk(ic,x,y,x+4,y+4,'chrome','cx%d%d'%(x,y),gain=.3)
    blk(ic,32,32,96,96,'slab','chip',gain=.5)
    xs=(41,56,72,87)
    for j in range(4):
        for i in range(4):
            if i<3: hline(ic,xs[i]+6,xs[i+1]-6,xs[j],R['chrome'][1],'ch%d%d'%(i,j)); 
            if j<3: vline(ic,xs[i],xs[j]+6,xs[j+1]-6,R['chrome'][1],'cv%d%d'%(i,j))
    for j in range(4):
        for i in range(4):
            cx,cy=xs[i],xs[j]
            on=zlib.crc32(f'q{i}{j}'.encode())%4
            rp='cyn' if on else 'teal'
            blk(ic,cx-1,cy-5,cx+1,cy+5,rp,'q%d%d'%(i,j),gain=.2); blk(ic,cx-5,cy-1,cx+5,cy+1,rp,'r%d%d'%(i,j),gain=.2)
    return ic
