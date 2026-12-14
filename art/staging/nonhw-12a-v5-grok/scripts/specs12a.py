"""Batch 12A non-hardware v5 SotN icons (SCRATCH, Grok Game Dev, Dec 13 2026). 39 staged icons: 15 materials (14 GAME rows + placeholder-era), 5 facilities (+ museum-32 native badge), 18 eras. Originals kept by Andrew (Dec 13): timber, paper, filament, tubes, cpu. Built on the approved 11C kit chain
(srvkit/monkit/casekit/coolkit/storagekit/cpukit). Straight front elevation or flat top-down only. No text, no logos.
<=50 colours (balance patched to 48..50). Seeds: zlib.crc32 only."""
import zlib, math
import cpukit as K
K.Icon.balance.__defaults__=(48,50)
from srvkit import *
from srvkit import mk
import coolkit as CK
NEW={'logend':(200,150,92),'bark':(96,60,36),'pine':(40,104,60),'sandr':(196,160,104),'pebble':(120,110,96),
 'rock':(92,88,98),'ore':(200,110,60),'mala':(40,150,110),'brick':(150,64,44),'mortar':(110,84,70),'glow':(236,140,40),
 'hot':(244,200,90),'bjar':(150,176,190),'brass2':(170,124,50),'bake':(40,34,38),'tung':(240,190,90),
 'cardst':(214,200,160),'cardsh':(166,150,116),'iron':(70,72,84),'si':(110,120,140),'sih':(150,160,180),
 'wpur':(130,70,170),'wtea':(40,150,160),'wgol':(200,170,70),'wmag':(190,70,140),'cer':(206,202,190),
 'dip':(34,34,44),'leg':(170,172,176),'beig':(200,186,150),'beigd':(150,136,104),'scrg':(30,90,50),'scrl':(70,200,90),
 'pcb':(30,110,60),'redw':(170,40,40),'navyd':(30,36,70),'crayb':(40,80,170),'crayr':(180,40,40),'cush':(190,160,110),
 'wood2':(140,90,50),'lcd':(120,140,110),'lcdd':(70,90,70),'phbk':(26,26,34),'app1':(220,70,60),'app2':(60,170,90),
 'app3':(60,120,220),'app4':(230,180,50),'vrw':(214,214,210),'vrg':(110,112,120),'cloud':(206,218,236),'cldd':(150,170,200),
 'bub1':(70,170,90),'bub2':(120,124,140),'nv':(110,200,40),'fib':(220,170,40),'cyan2':(50,190,220),'vio':(130,80,200),
 'gold2':(220,180,70),'goldd':(160,120,40),'chrome':(180,182,190),'bag':(150,156,168),'bagp':(170,120,140),
 'steelp':(120,126,140),'mus':(214,170,60),'musd':(150,110,40)}
for k,c in NEW.items():
    R[k]=mk(c); HI[k]=CK._hi(R[k])
for k in NEW: assert len({fam(c) for c in R[k]})==1,k
S={}
def reg(f): S[f.__name__.replace('_','-')]=f; return f
def ell(ic,cx,cy,rx,ry,rp,tag,base=.5,gain=.8):
    for y in range(int(cy-ry)-1,int(cy+ry)+2):
        for x in range(int(cx-rx)-1,int(cx+rx)+2):
            if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1.0:
                u=((cx-x)/rx+(cy-y)/ry)/2; ic.put(x,y,ic.q(R[rp],base+gain*u*.5,x,y,.5),tag)
    CK.bev(ic,tag,rp,int(cx-rx)-1,int(cy-ry)-1,int(cx+rx)+1,int(cy+ry)+1)
def cyl_h(ic,x0,y0,x1,y1,rp,tag):
    """horizontal cylinder in elevation: vertical shading bands top->bottom (lit top)"""
    r=R[rp]; h=HI[rp]
    for y in range(y0,y1+1):
        t=(y-y0)/max(1,y1-y0)
        for x in range(x0,x1+1):
            v=.95-1.1*t+.15*ic.key(x,y)
            c=h[0] if (y==y0+1 and t<.5) else ic.q(r,v,x,y,.6)
            ic.put(x,y,c,tag)
def cyl_v(ic,x0,y0,x1,y1,rp,tag):
    r=R[rp]; h=HI[rp]
    for x in range(x0,x1+1):
        t=(x-x0)/max(1,x1-x0)
        for y in range(y0,y1+1):
            v=.95-1.1*t+.12*ic.key(x,y)
            c=h[1] if (x==x0+2 and y>y0+1) else ic.q(r,v,x,y,.6)
            ic.put(x,y,c,tag)
def rack(ic,x0,y0,x1,y1,rp,unit,led1,led2,seed,pitch=6):
    blk(ic,x0,y0,x1,y1,rp,'rk%d'%x0,gain=.6)
    for i,y in enumerate(range(y0+3,y1-4,pitch)):
        blk(ic,x0+3,y,x1-3,y+pitch-2,unit,'u%d_%d'%(x0,y),gain=.4)
        on=zlib.crc32(f'{seed}{i}'.encode())%3
        led(ic,x0+5,y+1,led1 if on else 'pdk',2,1); led(ic,x0+9,y+1,led2,2,1)
        hline(ic,x0+14,x1-6,y+2,R['pdk'][1],'sl%d_%d'%(x0,y))

# ------------------------------------------------ materials / resources (GAME rows)
@reg
def loom():     # Jacquard loom: thick posts, jacquard head, red warp, card chain on the right
    ic=CI(20,18,108,108)
    blk(ic,24,30,30,104,'wood2','post1'); blk(ic,78,30,84,104,'wood2','post2'); blk(ic,22,26,86,32,'wood2','beam')
    blk(ic,32,20,76,30,'bark','head'); hslots(ic,36,23,72,27,'pdk',2,0)
    for x in range(34,76,3): vline(ic,x,34,70,R['redw'][2 if x%2 else 1],'warp%d'%x)
    blk(ic,32,70,76,82,'redw','cloth',gain=.5); blk(ic,30,84,82,88,'wood2','breast'); blk(ic,22,98,88,104,'bark','sill')
    for i,y in enumerate(range(24,100,8)):
        blk(ic,90,y,104,y+5,'cardst','jc%d'%i,gain=.3); P(ic,93+(i%3)*3,y+2,R['bark'][0],'h'); P(ic,99-(i%2)*2,y+3,R['bark'][0],'h')
    return ic
@reg
def punchcards():   # Punch Cards: stack of tabulating cards, top-down; regular punched column grid (no glyphs)
    ic=CI(20,28,108,102)
    for k,(dx,dy) in enumerate([(6,8),(3,4),(0,0)]):
        x0,y0=22+dx,30+dy
        poly(ic,[(x0+8,y0),(x0+80,y0),(x0+80,y0+56),(x0,y0+56),(x0,y0+8)],'cardst' if k==2 else 'cardsh','cd%d'%k,gain=.5)
    for c in range(6,78,4):
        for r in range(4):
            rr=(zlib.crc32(f'pc{c}'.encode())>>r)%3
            if rr==0: blk(ic,22+c,38+r*12+(c%3)*2,23+c,41+r*12+(c%3)*2,'bark','ho%d_%d'%(c,r),gain=.1,tl=False)
    hline(ic,30,98,36,R['redw'][1],'rl')
    return ic
@reg
def sand():     # Sand Quarry: raw sand mound with pebbles and a shovel (front elevation)
    ic=CI(20,24,108,104)
    poly(ic,[(64,46),(106,102),(22,102)],'sandr','mound',gain=.9)
    for i in range(26):
        h=zlib.crc32(f'sp{i}'.encode()); x=30+h%70; y=70+(h>>8)%30
        if abs(x-64)<(y-46)*0.7: blk(ic,x,y,x+1,y+1,'pebble','pb%d'%i,gain=.2,tl=False)
    blk(ic,70,24,73,62,'wood2','shh'); blk(ic,66,22,77,25,'wood2','grip'); poly(ic,[(64,60),(80,60),(78,74),(66,74)],'iron','blade')
    return ic
@reg
def copper():   # Copper Seam: raw ore boulder with native copper and malachite patches (front elevation)
    ic=CI(22,30,106,100)
    blk(ic,22,94,106,100,'iron','ledge',gain=.4)
    poly(ic,[(30,58),(46,36),(78,32),(100,50),(104,80),(86,96),(42,96),(24,82)],'rock','rk')
    for (a,b) in [((36,70),(60,52)),((60,52),(82,60)),((60,52),(66,80)),((66,80),(92,84)),((48,88),(66,80))]:
        n=24
        for t in range(n+1):
            x=int(a[0]+(b[0]-a[0])*t/n); y=int(a[1]+(b[1]-a[1])*t/n)
            blk(ic,x,y,x+3,y+2,'ore','v%d%d%d'%(x,y,t),gain=.3)
    blk(ic,54,46,70,58,'ore','nug',gain=.5,rad=3)
    for (x,y) in [(38,42),(80,40),(86,66),(40,76)]: blk(ic,x,y,x+11,y+7,'mala','ml%d'%x,gain=.4,rad=2)
    return ic
@reg
def glass():    # Glassworks: brick beehive furnace, glowing glory hole, blowpipe with gather
    ic=CI(20,20,108,106)
    for y in range(24,100):
        w=int(36*math.sqrt(max(0,1-((max(0,62-y))/38)**2)))
        if w>0:
            for x in range(60-w,61+w):
                br=(y//4)%2; m=(y%4==0) or ((x+br*4)%8==0)
                ic.put(x,y,ic.q(R['mortar' if m else 'brick'],.5+.6*ic.key(x,y),x,y),'kiln')
    blk(ic,20,96,100,104,'iron','plinth')
    for y in range(60,90):
        for x in range(46,75):
            if (x-60)**2/196+(y-74)**2/196<=1 and y<=88: ic.put(x,y,R['glow' if (x-60)**2+(y-74)**2>40 else 'hot'][2 if (x+y)%2 else 3],'hole')
    blk(ic,66,72,108,74,'iron','pipe'); disc(ic,104,73,5,'glow','gather')
    return ic
@reg
def germanium():    # Germanium Refinery: zone-refining quartz tube, ingot boat, RF coil molten zone (front elevation)
    ic=CI(20,36,108,100)
    blk(ic,26,80,32,100,'iron','l1'); blk(ic,96,80,102,100,'iron','l2'); blk(ic,22,96,106,100,'iron','bs')
    cyl_h(ic,20,48,108,76,'bjar','tube'); blk(ic,26,60,102,70,'bark','boat',gain=.3); cyl_h(ic,30,56,98,64,'si','ingot')
    for x in range(56,76,4): blk(ic,x,44,x+2,80,'cu','coil%d'%x,gain=.4)
    blk(ic,58,57,74,63,'glow','zone',gain=.3)
    ic.gaps=[(33,77,95,95)]
    return ic
@reg
def transistors():  # Transistors: TO-5 metal can, tab, three leads into a green board strip (front elevation)
    ic=CI(30,20,98,108)
    blk(ic,26,94,102,106,'pcb','board',gain=.6)
    cyl_v(ic,40,28,88,70,'chrome','can'); blk(ic,36,70,92,76,'chrome','flange'); blk(ic,88,66,96,72,'chrome','tab')
    blk(ic,40,22,88,28,'chrome','cap',gain=.4,rad=2)
    for x in (50,63,76): blk(ic,x,77,x+2,94,'leg','lead%d'%x,gain=.3); blk(ic,x-2,95,x+4,98,'leg','pad%d'%x,gain=.2)
    blk(ic,44,34,54,42,'redw','dot',gain=.2)
    return ic
@reg
def silicon():  # Silicon Still: grown silicon boule (seed cone + tail cone) on wooden cradles (front elevation), centred
    ic=CI(20,20,108,98); oy=-9; ox=-2
    cyl_h(ic,34+ox,44+oy,90+ox,80+oy,'si','boule')
    for i in range(12):
        x=33+ox-i
        for y in range(44+oy+i,80+oy-i+1): ic.put(x,y,ic.q(R['si'],.9-1.1*(y-44-oy)/36,x,y,.6),'cone')
    for i in range(14):
        for y in range(48+oy+i,77+oy-i): ic.put(91+ox+i,y,ic.q(R['si'],.9-1.1*(y-44-oy)/36,91+ox+i,y,.6),'tail')
    blk(ic,102+ox,60+oy,106+ox,63+oy,'si','seed'); blk(ic,40+ox,82+oy,54+ox,98+oy,'wood2','cr1'); blk(ic,74+ox,82+oy,88+ox,98+oy,'wood2','cr2'); blk(ic,24+ox,95+oy,106+ox,103+oy,'cu','sh',gain=.5)
    ic.gaps=[(22+ox,58+oy,106+ox,94+oy)]
    return ic
@reg
def wafers():   # Wafer Bench: polished wafer with a die grid and interference colours, flat at the bottom (top-down)
    ic=CI(20,20,108,108)
    hues=['wpur','wtea','wgol','wmag']
    for y in range(20,109):
        for x in range(20,109):
            d=math.hypot(x-64,y-64)
            if d<=43 and y<=102:
                if d>41: ic.put(x,y,R['chrome'][1],'rim'); continue
                if (x-22)%8==0 or (y-22)%8==0: ic.put(x,y,R['steelp'][0],'street'); continue
                k=int(((x+y)/22+(B4[y%4][x%4]/16)))%4
                ic.put(x,y,R[hues[k]][2 if (x//8+y//8)%2 else 1],'die')
    hline(ic,40,88,102,R['chrome'][1],'flat')
    return ic
@reg
def ics():      # Integrated Circuits: 14-pin DIP on a green board, top-down, pin-1 notch, no markings
    ic=CI(20,26,108,102)
    blk(ic,20,26,108,102,'pcb','board',gain=.5)
    for i in range(7):
        x=32+i*10; blk(ic,x,32,x+4,42,'leg','pt%d'%i,gain=.3); blk(ic,x,86,x+4,96,'leg','pb%d'%i,gain=.3)
    blk(ic,28,40,100,43,'leg','sht',gain=.2); blk(ic,28,85,100,88,'leg','shb',gain=.2)
    blk(ic,24,44,104,84,'dip','body',gain=.6,rad=2)
    disc(ic,26,64,6,'pdk','notch'); disc(ic,36,52,2,'pdk','pin1')
    return ic
@reg
def homepc():   # Home Computers: beige all-in-one (CRT is the chassis), keyboard wedge as key fronts
    ic=CI(22,20,106,106)
    blk(ic,28,22,100,78,'beig','case',gain=.8,rad=3); blk(ic,36,28,92,68,'pdk','bez',gain=.3,rad=2)
    scr(ic,40,32,88,64,'scrg',rad=2); lines(ic,44,36,82,60,'scrl',7,pitch=4)
    blk(ic,22,80,106,104,'beigd','wedge',gain=.6)
    for r,y in enumerate((84,90,96)):
        for x in range(26+r*2,102,6): blk(ic,x,y,x+4,y+3,'beig','k%d_%d'%(x,y),gain=.3)
    return ic
@reg
def gpu():      # Graphics Cards (1999): AGP card, bracket left, black heatsink with fan, memory chips
    ic=CI(18,30,110,96)
    blk(ic,26,40,108,84,'pcb','pcb',gain=.6); blk(ic,20,32,24,96,'steelp','brk',gain=.4); disc(ic,22,46,2,'app3','vga')
    blk(ic,48,46,82,80,'blk','hs',gain=.6); CK.fan(ic,65,63,13,frame='blk',blade='gun',hub='gun',n=7,shape=None,lip=False)
    for x in (88,98): blk(ic,x,46,x+7,56,'dip','m%d'%x); blk(ic,x,66,x+7,76,'dip','n%d'%x)
    for x in range(50,96,2): vline(ic,x,85,90,R['gf'][2],'fg%d'%x)
    return ic
@reg
def rgb():      # RGB Battlestations: black tower front, three hue-ring fans, light bar (straight front)
    ic=CI(34,18,94,108)
    blk(ic,38,20,90,104,'blk','case',gain=.9,base=.55,rad=2)
    for i,cy in enumerate((38,62,86)): CK.fan(ic,64,cy,9,frame='blk',blade='gun',hub='gun',n=7,shape=None,lip=False,rgb=['mag','pur','cyn'],tag='f%d'%i)
    blk(ic,42,22,46,102,'cyn','bar',gain=.4); feet(ic,38,90,105,'blk')
    return ic
@reg
def quantum():  # Quantum Servers: dilution-refrigerator gold chandelier, coax lines, chip mount (front elevation)
    ic=CI(22,18,106,108)
    blk(ic,60,18,68,24,'chrome','hang')
    for i,(y,w) in enumerate([(24,40),(44,32),(62,24),(78,16)]):
        blk(ic,64-w,y,64+w,y+5,'gold2','pl%d'%i,gain=.7)
        if i<3:
            for x in range(64-w+6,64+w-4,8): vline(ic,x,y+6,y+18,R['chrome'][2 if x<64 else 1],'cx%d_%d'%(i,x))
    for x in (54,62,70): vline(ic,x,84,96,R['cu'][2],'cl%d'%x)
    blk(ic,52,96,76,104,'goldd','mount'); blk(ic,58,98,70,102,'si','qc',gain=.2)
    return ic
@reg
def placeholder_era():  # v5 candidate for the 'ICON SOON' fallback: a sealed anti-static shielding bag (generic, no glyphs)
    ic=CI(30,18,98,108)
    blk(ic,32,30,96,106,'bag','bag',gain=.8,rad=2)
    blk(ic,32,22,96,30,'bagp','seal',gain=.5); hline(ic,34,94,26,R['bagp'][0],'zip')
    blk(ic,46,48,82,90,'steelp','ghost',gain=.3,rad=3); hslots(ic,50,54,78,84,'bag',6,1)
    gloss(ic,34,34,94,104,10,4)
    return ic

# ------------------------------------------------ facilities
@reg
def servers():  # Research Servers: reel-to-reel tape cabinet (left) + rack cabinet of servers (right), front elevation
    ic=CI(20,20,108,106)
    blk(ic,22,40,64,104,'beig','tape',gain=.8); blk(ic,26,44,60,74,'pdk','win',gain=.3)
    for cx in (35,51): disc(ic,cx,58,7,'chrome','reel%d'%cx); disc(ic,cx,58,2,'pdk','hub%d'%cx)
    for i in range(4): led(ic,28+i*6,80,'rdl' if i%2 else 'grnl',3,2)
    blk(ic,26,88,60,100,'beigd','door',gain=.4)
    rack(ic,68,20,106,104,'gry','dgrey','grnl','amb','srv',6)
    return ic
@reg
def bench():    # PC Build Bench: timber workbench, beige tower, green board in a stand, screwdriver
    ic=CI(20,24,108,106)
    blk(ic,20,78,108,84,'wood2','top',gain=.6); blk(ic,24,84,30,106,'bark','lg1'); blk(ic,98,84,104,106,'bark','lg2'); blk(ic,30,96,98,99,'bark','rail')
    blk(ic,28,30,58,77,'beig','tower',gain=.8,rad=1); bay(ic,32,36,54,'beigd','fdd',6); bay(ic,32,44,54,'beigd','cd',6); led(ic,34,70,'grnl',2,2)
    blk(ic,66,40,100,72,'pcb','board',gain=.6); blk(ic,72,46,82,56,'dip','sock'); blk(ic,86,44,90,66,'leg','dimm',gain=.3); blk(ic,70,62,96,64,'blk','slot')
    blk(ic,64,72,102,77,'iron','stand'); blk(ic,44,74,60,76,'redw','scr',gain=.3)
    return ic
@reg
def mine():     # Bitbark Mine: open aluminium rig frame, two tiers of face-out graphics cards with visible fans (no edge-on bars, no coin)
    ic=CI(20,22,108,106)
    blk(ic,24,26,104,102,'pdk','back',gain=.3)
    for x in (20,104): blk(ic,x,22,x+4,106,'alu','post%d'%x,gain=.5)
    blk(ic,20,22,108,27,'alu','trail',gain=.5); blk(ic,20,62,108,66,'alu','mrail',gain=.5); blk(ic,20,100,108,106,'alu','brail',gain=.5)
    for ty,acc in ((30,'redw'),(68,'cyan2')):
        for cx0,col in ((26,'blk'),(66,'blk')):
            blk(ic,cx0,ty,cx0+36,ty+28,col,'cd%d_%d'%(cx0,ty),gain=.7,rad=2)
            for fx in (cx0+10,cx0+26):
                CK.fan(ic,fx,ty+13,8,frame='blk',blade='gun',hub='gun',n=9,shape=None,lip=True,tag='f%d_%d'%(fx,ty))
            blk(ic,cx0+2,ty+24,cx0+34,ty+26,acc,'ac%d_%d'%(cx0,ty),gain=.3)
        for x in (44,84): vline(ic,x,ty+29,ty+31,R['redw'][1],'cab%d_%d'%(x,ty))
    return ic
@reg
def cluster():  # Training Cluster: three black GPU racks, cyan/violet light bars, honeycomb bezels
    ic=CI(20,20,108,106)
    for j,x in enumerate((22,52,82)):
        top=26 if j!=1 else 20
        blk(ic,x,top,x+24,104,'blk','r%d'%j,gain=.7)
        for k,y in enumerate(range(top+4,100,10)):
            blk(ic,x+3,y,x+21,y+7,'gun','n%d_%d'%(j,k),gain=.4); hline(ic,x+4,x+20,y+6,R['cyan2' if (j+k)%2 else 'vio'][2],'lb%d_%d'%(j,k))
            perf_over(ic,x+5,y+1,x+19,y+4,'pdk','hex')
    return ic
@reg
def rigs():     # RIGS garage: two saved builds side by side on a riser (beige tower + black RGB tower)
    ic=CI(20,20,108,106)
    blk(ic,20,96,108,104,'wood2','riser',gain=.5)
    blk(ic,24,36,60,95,'beig','t2',gain=.8,rad=1); bay(ic,28,42,56,'beigd','cd',6); bay(ic,28,50,56,'beigd','fdd',6); led(ic,30,88,'grnl',2,2); vslots(ic,32,62,52,82,'beigd',3,0)
    blk(ic,68,22,104,95,'blk','t1',gain=.9,rad=2); CK.fan(ic,86,42,8,frame='blk',n=7,shape=None,lip=False,rgb=['mag','cyn'],tag='a'); CK.fan(ic,86,70,8,frame='blk',n=7,shape=None,lip=False,rgb=['cyn','pur'],tag='b')
    return ic

# ------------------------------------------------ eras
@reg
def radios():   # Radio Valves c.1920: dark wood box, bakelite panel + two dials, two valves on top, brass horn speaker with a throat
    ic=CI(20,20,108,104)
    blk(ic,22,58,84,100,'bark','box',gain=.7); blk(ic,28,64,78,92,'bake','pnl',gain=.5)
    for cx in (40,66): disc(ic,cx,76,8,'bake','d%d'%cx); ring(ic,cx,76,8,R['brass2'][2],'dr%d'%cx); knob(ic,cx,76,3,'brass2')
    for x in (42,60): blk(ic,x,38,x+10,57,'bjar','v%d'%x,gain=.5,rad=3); blk(ic,x+3,44,x+7,54,'glow','vf%d'%x,gain=.2); blk(ic,x+1,57,x+9,58,'brass2','vb%d'%x,gain=.2)
    blk(ic,82,58,98,64,'iron','elbow',gain=.4); blk(ic,91,44,97,64,'iron','neck',gain=.4)
    disc(ic,94,32,14,'brass2','bell'); disc(ic,94,32,11,'iron','flare'); disc(ic,94,32,8,'bake','throat'); disc(ic,94,32,4,'pdk','deep')
    return ic
@reg
def relay():    # Relay Computers 1941: steel frame with a grid of relays and red wiring (front elevation)
    ic=CI(22,20,106,106)
    blk(ic,24,20,104,104,'iron','frame',gain=.6); blk(ic,30,26,98,98,'wood2','board',gain=.4)
    for r in range(6):
        for c in range(6):
            x=34+c*11; y=30+r*11
            blk(ic,x,y,x+6,y+7,'blk','rl%d%d'%(r,c),gain=.4); blk(ic,x+1,y+1,x+5,y+3,'cu','co%d%d'%(r,c),gain=.3); P(ic,x+7,y+2,R['chrome'][3],'ct')
    for y in range(36,98,11): hline(ic,32,96,y+4,R['redw'][2],'w%d'%y)
    return ic
@reg
def mainframes():   # Mainframes 1951: three grey tube cabinets, Williams-tube CRT windows, glowing valve rows
    ic=CI(20,24,108,104)
    for j,x in enumerate((22,52,82)):
        blk(ic,x,26,x+24,102,'gry','c%d'%j,gain=.8)
        disc(ic,x+12,42,8,'scrg','crt%d'%j); 
        for k in range(3): P(ic,x+9+k*3,40+k%2*3,R['scrl'][3],'dot')
        for r in range(3):
            for c in range(4): blk(ic,x+3+c*5,58+r*12,x+6+c*5,66+r*12,'glow','t%d%d%d'%(j,r,c),gain=.3,rad=1)
    return ic
@reg
def minis():    # Minicomputers 1965: Maynard Equipment 8 (PDP-8) front panel: lamp rows, coloured toggle groups
    ic=CI(20,24,108,104)
    blk(ic,22,26,106,102,'gry','cab',gain=.8); blk(ic,26,32,102,62,'bake','glass',gain=.4)
    lamps(ic,32,38,22,3,3,6,'amb','pdp8',2)
    blk(ic,26,66,102,84,'navyd','swp',gain=.4)
    for i in range(12):
        x=30+i*6; c='org' if (i//3)%2==0 else 'ybg'
        blk(ic,x,70,x+3,80,c,'sw%d'%i,gain=.3)
    blk(ic,26,88,102,98,'beigd','tape',gain=.4); disc(ic,40,93,3,'chrome','rd')
    return ic
@reg
def consoles(): # Game Consoles 1977: wood-cabinet CRT TV (rabbit ears, game on screen) with the woodgrain 2600 in front + joystick (front elevation)
    ic=CI(18,18,110,104)
    for (x0,y0,x1,y1) in [(55,25,43,19),(70,25,84,19)]:
        n=abs(x1-x0)
        for i in range(n+1):
            x=x0+(x1-x0)*i//n; y=y0+(y1-y0)*i//n; blk(ic,x,y,x+1,y+1,'chrome','ant%d%d'%(x,y),gain=.2,tl=False)
    blk(ic,22,26,92,84,'wal','tv',gain=.8,rad=3); blk(ic,28,32,74,76,'phbk','bez',gain=.3,rad=3)
    scr(ic,31,35,71,73,'mglk',rad=2)
    blk(ic,36,44,38,56,'app4','pad1',gain=.2,tl=False); blk(ic,64,50,66,62,'app4','pad2',gain=.2,tl=False); blk(ic,50,52,52,54,'app1','ball',gain=.1,tl=False)
    hline(ic,34,68,40,R['app2'][2],'sc1'); hline(ic,34,68,70,R['app2'][1],'sc2')
    blk(ic,78,34,88,76,'bark','ctl',gain=.5)
    disc(ic,83,44,4,'chrome','k1'); disc(ic,83,58,4,'chrome','k2'); P(ic,83,41,R['pdk'][0],'kp1'); P(ic,85,58,R['pdk'][0],'kp2'); vslots(ic,80,68,86,74,'pdk',2,0)
    blk(ic,26,84,32,88,'bark','f1'); blk(ic,82,84,88,88,'bark','f2')
    blk(ic,20,78,98,84,'blk','top',gain=.7); hslots(ic,22,79,96,82,'pdk',2,0)
    slats(ic,20,84,98,98,'wal','pdk',4,1); blk(ic,20,98,98,102,'blk','base',gain=.4)
    for x in (26,36,78,88): blk(ic,x,86,x+4,90,'chrome','s%d'%x,gain=.3)
    blk(ic,40,86,70,92,'blk','slot',gain=.5); blk(ic,44,87,66,90,'pdk','slotd',gain=.2)
    blk(ic,102,92,110,104,'blk','jb',gain=.5); blk(ic,105,76,107,92,'blk','stick',gain=.4); disc(ic,106,74,3,'redw','ball2')
    return ic
@reg
def supercomputers():   # Supercomputers 1982: Chippewa X-MP tower banks (blue / silver panels) + padded bench (straight-on, panels compress at edges)
    ic=CI(20,22,108,104)
    xs=[20,26,34,44,56,68,80,90,98,104,108]
    for i in range(len(xs)-1):
        blk(ic,xs[i],24,xs[i+1]-1,82,'crayb' if i%2==0 else 'craysv','p%d'%i,gain=.7)
    for i in range(len(xs)-1): blk(ic,xs[i],84,xs[i+1]-1,98,'crayb','b%d'%i,gain=.6,rad=1)
    blk(ic,20,99,108,104,'iron','plinth',gain=.4)
    return ic
@reg
def workstations():     # Workstations 1985: smaller bitmapped mono monitor (left) + Sunrise-3 deskside tower (right, dominant)
    ic=CI(20,20,108,106)
    blk(ic,22,44,66,84,'putty','mon',gain=.7,rad=2); scr(ic,26,48,62,78,'mglk',rad=1)
    blk(ic,30,52,50,64,'wht','win1',gain=.2); blk(ic,40,62,58,74,'gry','win2',gain=.2)
    neckfoot(ic,44,85,92,10,30,4,'putty')
    blk(ic,70,22,106,104,'chr','tower',gain=.8,rad=1); vslots(ic,76,30,100,60,'pdk',3,0); led(ic,76,92,'grnl',2,2); bay(ic,76,66,100,'gun','blank',8)
    return ic
@reg
def laptops():  # Laptops 1988: Compass SLT/286 open (beige), lid face with supertwist LCD, key fronts strip, base slab with floppy slot
    ic=CI(20,24,108,104)
    blk(ic,26,26,102,80,'beig','lid',gain=.8,rad=2); scr(ic,32,32,96,74,'lcd',rad=1); lines(ic,36,36,88,70,'lcdd',3,pitch=4)
    for x in range(26,102,5): blk(ic,x,82,x+3,85,'beigd','k%d'%x,gain=.2)
    blk(ic,20,86,108,100,'beig','base',gain=.7,rad=1); hline(ic,24,104,96,R['beigd'][0],'seam'); blk(ic,72,92,100,94,'pdk','fdd',gain=.2); led(ic,30,90,'grnl',2,2)
    return ic
@reg
def dialup():   # Dial-up Web 1991: desk telephone + external modem with status LEDs, coiled cord
    ic=CI(20,28,108,102)
    poly(ic,[(28,60),(62,60),(68,92),(22,92)],'beig','phone'); blk(ic,24,48,66,58,'beigd','hand',gain=.6,rad=4)
    for r in range(3):
        for c in range(3): blk(ic,36+c*7,66+r*7,40+c*7,69+r*7,'gry','kp%d%d'%(r,c),gain=.2)
    for x in range(66,78,3): blk(ic,x,84,x+1,88,'beigd','cord%d'%x,gain=.1)
    blk(ic,74,72,108,96,'beig','modem',gain=.8,rad=1); blk(ic,78,78,104,84,'pdk','lw',gain=.2)
    for i in range(5): led(ic,80+i*5,80,['rdl','grnl','amb','grnl','rdl'][i],2,2)
    for k,r in enumerate((6,10,14)): ring(ic,92,60,r,R['cyan2'][2+(k%2)],'wv%d'%k,arc=(210,330))
    return ic
@reg
def multimedia():   # Multimedia PCs 1993: speakers, external CD-ROM drive, CD standing up
    ic=CI(20,24,108,104)
    for x in (20,86):
        blk(ic,x,40,x+22,100,'beig','sp%d'%x,gain=.8,rad=1); disc(ic,x+11,58,6,'blk','tw%d'%x); disc(ic,x+11,82,9,'blk','wf%d'%x); disc(ic,x+11,82,3,'gun','dc%d'%x)
    blk(ic,46,28,82,52,'beig','cdrom',gain=.8); hline(ic,50,76,36,R['pdk'][0],'tray'); led(ic,50,44,'grnl',2,1); tiny(ic,72,42,78,46,'beigd')
    for y in range(58,101):
        for x in range(44,85):
            d=math.hypot(x-64,y-80)
            if d<=20:
                if d<3: continue
                k=int((math.degrees(math.atan2(y-80,x-64))%360)/60+B4[y%4][x%4]/16)%4
                ic.put(x,y,R['chrome'][2] if d<6 else R[['wpur','wtea','wgol','wmag'][k]][2],'cd')
    return ic
@reg
def accel3d():  # 3D Accelerators 1996: Threefold Add-in (Voodoo1) PCI card, two big chips, EDO banks, no fan
    ic=CI(18,30,110,96)
    blk(ic,26,40,106,84,'pcb','pcb',gain=.6); blk(ic,20,32,24,96,'steelp','brk',gain=.4); disc(ic,22,44,2,'app3','v1'); disc(ic,22,56,2,'app3','v2')
    blk(ic,36,50,54,68,'dip','fbi',gain=.5); blk(ic,62,50,80,68,'dip','tmu',gain=.5)
    for x in range(34,102,8): blk(ic,x,72,x+5,79,'dip','e%d'%x,gain=.3)
    for x in (88,96): blk(ic,x,46,x+5,64,'dip','f%d'%x,gain=.3)
    for x in range(40,100,2): vline(ic,x,85,90,R['gf'][2],'fg%d'%x)
    return ic
@reg
def cloud():    # Cloud Datacenters 2006: pixel cloud over two racks, network drops
    ic=CI(20,20,108,106)
    for (cx,cy,r) in [(46,40,13),(66,32,16),(86,42,12),(62,46,14)]: disc(ic,cx,cy,r,'cloud','cl%d'%cx)
    blk(ic,34,46,98,56,'cloud','clb',gain=.4)
    for x in (52,64,76): vline(ic,x,57,68,R['cyan2'][2],'drop%d'%x)
    rack(ic,30,68,60,106,'blk','gun','grnl','cyan2','cl1',6); rack(ic,68,68,98,106,'blk','gun','grnl','cyan2','cl2',6)
    return ic
@reg
def phones():   # Smartphones 2007: Orchard Handset slab, chrome bezel, app grid, home button
    ic=CI(38,18,90,108)
    blk(ic,40,18,88,108,'chrome','bez',gain=.7,rad=6); blk(ic,43,21,85,105,'phbk','face',gain=.4,rad=5)
    for r in range(4):
        for c in range(3): blk(ic,48+c*12,32+r*13,56+c*12,40+r*13,['app1','app2','app3','app4'][(r+c)%4],'a%d%d'%(r,c),gain=.4,rad=1)
    blk(ic,46,88,82,92,'app3','dock',gain=.2); ring(ic,64,99,3,R['chrome'][2],'home')
    return ic
@reg
def tablets():  # Tablets 2010: Orchard Slate landscape, black bezel, aluminium edge, app grid, home button right
    ic=CI(18,30,110,98)
    blk(ic,18,32,110,96,'chrome','edge',gain=.7,rad=5); blk(ic,21,35,107,93,'phbk','bez',gain=.4,rad=4)
    blk(ic,30,40,96,88,'navyd','scr',gain=.4)
    for r in range(3):
        for c in range(5): blk(ic,34+c*12,44+r*14,41+c*12,51+r*14,['app2','app4','app1','app3'][(r+c)%4],'a%d%d'%(r,c),gain=.4,rad=1)
    ring(ic,102,64,3,R['chrome'][2],'home')
    return ic
@reg
def ai():       # AI Accelerators 2016: Tensor Foundry T1 package top-down, systolic MAC array die, BGA substrate
    ic=CI(20,20,108,108)
    blk(ic,22,22,106,106,'pcb','sub',gain=.5)
    for x in range(26,104,4): P(ic,x,24,R['gf'][2],'ball'); P(ic,x,104,R['gf'][1],'ball')
    blk(ic,30,30,98,98,'chrome','ihs',gain=.5,rad=2)
    blk(ic,38,38,90,90,'dip','die',gain=.3)
    for r in range(8):
        for c in range(8):
            on=(r+c)%4
            blk(ic,40+c*6,40+r*6,44+c*6,44+r*6,'cyan2' if on in (0,1) else 'wgol','m%d%d'%(r,c),gain=.3)
    return ic
@reg
def vr():       # VR Headsets 2020: Visor Q2 front, four tracking cameras, strap, facial interface, controller
    ic=CI(20,24,108,104)
    blk(ic,20,40,28,74,'vrg','st1',gain=.4); blk(ic,100,40,108,74,'vrg','st2',gain=.4); blk(ic,36,22,92,30,'vrg','st3',gain=.4)
    blk(ic,26,30,102,76,'vrw','visor',gain=.7,rad=8)
    for (x,y) in [(32,36),(92,36),(32,68),(92,68)]: disc(ic,x,y,2,'phbk','cam%d%d'%(x,y))
    blk(ic,34,76,94,88,'phbk','face',gain=.4,rad=2)
    blk(ic,52,92,76,106,'vrg','ctl',gain=.5,rad=3); blk(ic,60,94,68,100,'phbk','thumb',gain=.2,rad=1)
    return ic
@reg
def chatbots(): # Chatbots 2022: flat monitor with chat bubbles (abstract bars), typing bar, stand
    ic=CI(20,20,108,106)
    blk(ic,20,20,108,84,'phbk','mon',gain=.5,rad=2); blk(ic,24,24,104,80,'navyd','scr',gain=.3)
    for i,(x0,x1,rp) in enumerate([(28,70,'bub2'),(58,100,'bub1'),(28,76,'bub2'),(52,100,'bub1')]):
        y=28+i*12; blk(ic,x0,y,x1,y+8,rp,'b%d'%i,gain=.3,rad=2); lines(ic,x0+3,y+3,x1-4,y+5,'pdk',i,pitch=3,lvl=1)
    blk(ic,28,76,96,79,'gun','inp',gain=.2); blk(ic,32,77,33,78,'cyan2','cur',gain=0)
    neckfoot(ic,64,85,96,10,40,5,'gun')
    return ic
@reg
def supercluster():     # AI Superclusters 2024: long row of black GPU racks, green-lit nodes, overhead fibre tray
    ic=CI(18,20,110,106)
    blk(ic,18,22,110,28,'iron','tray',gain=.4)
    for x in range(22,108,5): vline(ic,x,29,34,R['fib'][2 if x%2 else 1],'f%d'%x)
    for j in range(6):
        x=18+j*15; blk(ic,x,36,x+13,106,'blk','r%d'%j,gain=.7)
        for k,y in enumerate(range(40,102,8)):
            blk(ic,x+2,y,x+11,y+5,'gun','n%d%d'%(j,k),gain=.3); hline(ic,x+3,x+10,y+4,R['nv'][2+(k+j)%2],'g%d%d'%(j,k))
    return ic
ORDER=['loom','punchcards','sand','copper','glass','germanium','transistors','silicon','wafers','ics','homepc','gpu','rgb','quantum','placeholder-era',
 'servers','bench','mine','cluster','rigs',
 'radios','relay','mainframes','minis','consoles','supercomputers','workstations','laptops','dialup','multimedia','accel3d','cloud','phones','tablets','ai','vr','chatbots','supercluster']

def clear_gaps(ic):
    """v5 polish (Andrew Dec 13): drop the cool slab/rim bounce band and its outer ink inside open leg gaps; keep the 1px ink hugging real object pixels."""
    gaps=getattr(ic,'gaps',None)
    if not gaps: return
    BGc=K.BG; band=('ink','slab','rim')
    for (x0,y0,x1,y1) in gaps:
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                if ic.m[y][x] in band:
                    solid=any(0<=y+b<128 and 0<=x+a<128 and ic.m[y+b][x+a] not in (None,)+band for a,b in((1,0),(-1,0),(0,1),(0,-1)))
                    if not solid: ic.px[y][x]=BGc; ic.m[y][x]=None
