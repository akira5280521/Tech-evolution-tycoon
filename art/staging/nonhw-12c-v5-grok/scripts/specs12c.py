"""Batch 12C non-hardware v5 SotN icons: the 26 research rows that open no part and show a PixelMark (src/lib/research.js).
SCRATCH, Grok Game Dev, Dec 13 2026. Built on the 12B/12A kit chain. Straight front elevation or flat top-down only.
No text, digits, wordmarks or logos. <=50 colours. Seeds: zlib.crc32 only."""
import zlib, math
import specs12b as B
from specs12b import *
import coolkit as CK
for _k in list(R):
    if _k not in HI: HI[_k]=CK._hi(R[_k])
T={}; ORDER=[]
def reg(key):
    def d(f): T[key]=f; ORDER.append(key); return f
    return d
def pins(ic,x0,x1,y0,y1,side,pitch=3,pw=2,rp='spin',base=2):
    ic.comb(x0,x1,y0,y1,pitch,pw,rp,side,base=base)
def fingers(ic,x0,x1,y0,y1,gaps=(),rp='gpin'):
    for x in range(x0,x1+1):
        if any(a<=x<=b for a,b in gaps): continue
        if (x-x0)%3==2: continue
        for y in range(y0,y1+1): P(ic,x,y,R[rp][3 if y==y0 else (2 if y<y1 else 1)],'fing')

@reg('cpu-4bit')
def c4004():   # C4004 white ceramic 16-pin DIP, gold lid, grey stripe traces (top-down)
    ic=CI(22,26,106,102)
    pins(ic,28,100,28,43,'T',pitch=9,pw=4,rp='gpin',base=3); pins(ic,28,100,85,100,'B',pitch=9,pw=4,rp='gpin',base=3)
    blk(ic,22,44,106,84,'cer','body',gain=.6,rad=2)
    for y in (48,80): hline(ic,26,102,y,R['iron'][2],'tr')
    for x in range(30,100,9): vline(ic,x+2,46,50,R['iron'][2],'t1'); vline(ic,x+2,78,82,R['iron'][2],'t2')
    blk(ic,48,54,80,74,'gold2','lid',gain=.7,rad=2); ic.streak(48,54,80,74,'gold2',8,4)
    blk(ic,26,62,29,66,'iron','notch',gain=.2)
    return ic
@reg('arm-arm1')
def arm1():    # ARM1 sample: grey ceramic 84-lead leaded chip carrier, gold cavity lid, leads on 4 sides (top-down)
    ic=CI(24,24,104,104)
    pins(ic,34,94,22,31,'T'); pins(ic,34,94,97,106,'B'); pins(ic,22,31,34,94,'L'); pins(ic,97,106,34,94,'R')
    blk(ic,32,32,96,96,'cerdk','body',gain=.6,rad=3)
    blk(ic,46,46,82,82,'gold2','lid',gain=.7,rad=2); ic.streak(46,46,82,82,'gold2',10,4)
    blk(ic,38,38,41,41,'cer','pin1',gain=.2)
    return ic
@reg('arm-7tdmi')
def arm7():    # ARM7TDMI in a handheld (GBA-class) board: big QFP SoC, RAM chip, cartridge pads, caps (top-down)
    ic=CI(20,24,108,104)
    blk(ic,20,26,108,102,'pcb','board',gain=.6,rad=3)
    pins(ic,46,82,36,43,'T'); pins(ic,46,82,85,92,'B'); pins(ic,36,43,46,82,'L'); pins(ic,85,92,46,82,'R')
    blk(ic,44,44,84,84,'dip','soc',gain=.6); blk(ic,48,48,52,52,'char','p1',gain=.2)
    blk(ic,90,32,104,58,'dip','ram',gain=.5)
    fingers(ic,24,86,94,99,rp='gpin')
    for (x,y) in ((26,32),(26,44),(30,60),(96,66),(100,78)): blk(ic,x,y,x+4,y+2,'cap','c%d%d'%(x,y),gain=.2)
    return ic
@reg('arm-a9')
def a9():      # Tegra 2-class Cortex-A9 SoC: green flip-chip substrate, bare silver die, SMD caps, on a tablet board
    ic=CI(20,20,108,108)
    blk(ic,20,20,108,108,'blueteal','board',gain=.5,rad=3)
    blk(ic,30,30,98,98,'lgreen2','sub',gain=.6)
    blk(ic,48,48,80,80,'chrome','die',gain=.8); ic.streak(48,48,80,80,'chrome',6,5)
    for i in range(6):
        for (x,y) in ((36+i*10,36),(36+i*10,90),(36,40+i*9),(90,40+i*9)):
            if 34<x<94: blk(ic,x,y,x+3,y+1,'cap','k%d%d'%(x,y),gain=.2)
    return ic
@reg('arm-a15')
def a15():     # Exynos 5250-class Cortex-A15: package-on-package with a silver top, blue tablet board, pin-1 corner
    ic=CI(20,20,108,108)
    blk(ic,20,20,108,108,'blue','board',gain=.5,rad=3)
    blk(ic,30,30,98,98,'olive','sub',gain=.5)
    blk(ic,34,34,94,94,'silver','top',gain=.8,rad=2); ic.streak(34,34,94,94,'silver',10,6)
    blk(ic,38,38,43,43,'gold2','p1',gain=.2)
    for x in range(26,104,8): blk(ic,x,102,x+3,104,'cap','r%d'%x,gain=.2)
    return ic
@reg('arm-n1')
def n1():      # Neoverse N1 server chip (Graviton2-class): large LGA substrate, nickel lid, gold SMD pad rows (top-down)
    ic=CI(22,22,106,106)
    blk(ic,22,22,106,106,'dkgreen','sub',gain=.6,rad=2)
    blk(ic,34,34,94,94,'ihs','lid',gain=.8,rad=3); ic.streak(34,34,94,94,'ihs',12,6)
    for i in range(9):
        blk(ic,30+i*8,26,32+i*8,29,'gold2','pt%d'%i,gain=.2); blk(ic,30+i*8,99,32+i*8,102,'gold2','pb%d'%i,gain=.2)
    blk(ic,26,26,29,29,'gold2','tri',gain=.2)
    return ic
@reg('mine-opencl')
def mine():    # SYMBOLIC: OpenCL miner - a gold coin (abstract hex emblem) and coin stack minted over a red/black card edge
    ic=CI(20,20,108,104)
    blk(ic,20,72,108,94,'black','card',gain=.6); blk(ic,24,76,104,82,'redw','stripe',gain=.5)
    fingers(ic,40,92,95,100); blk(ic,20,70,23,100,'silver','brk',gain=.3)
    disc(ic,46,42,22,'gold2','coin'); ring(ic,46,42,22,R['goldd'][0],'cr',w=2); ring(ic,46,42,15,R['goldd'][1],'ci')
    poly(ic,[(46,33),(54,38),(54,47),(46,52),(38,47),(38,38)],'goldd','hex',gain=.3)
    for i,y in enumerate(range(60,40,-5)): blk(ic,74,y,102,y+4,'gold2','st%d'%i,gain=.5,rad=1)
    return ic
@reg('gpu-100')
def v100():    # Raster 100 = Tesla V100 PCIe 16 GB: passive full-length card, silver/gold shroud, fin window, bracket left
    ic=CI(18,30,110,100)
    blk(ic,18,34,23,94,'silver','brk',gain=.4)
    blk(ic,24,40,110,84,'chrome','shroud',gain=.8)
    blk(ic,30,48,104,60,'goldd','band',gain=.5)
    blk(ic,40,64,96,80,'pdk','win',gain=.3)
    for x in range(42,96,3): vline(ic,x,65,79,R['gun'][2],'fin')
    blk(ic,24,84,110,88,'pcb','lip',gain=.3); fingers(ic,34,92,89,94)
    return ic
@reg('mem-sdram')
def sdram():   # SDRAM close-up: olive PC100 stick section, 54-pin TSOP chip, SPD chip, 168-pin fingers with 2 key notches
    ic=CI(20,30,108,100)
    blk(ic,20,32,108,98,'olive','pcb',gain=.6)
    pins(ic,34,94,40,47,'T',pitch=3,pw=2); pins(ic,34,94,73,80,'B',pitch=3,pw=2)
    blk(ic,32,48,96,72,'dip','tsop',gain=.6); blk(ic,36,52,39,55,'char','p1',gain=.2)
    blk(ic,96,36,104,44,'dip','spd',gain=.3)
    fingers(ic,22,106,86,97,gaps=((44,46),(82,84)))
    return ic
@reg('mem-ddr2')
def ddr2():    # DDR2 close-up: green stick section, square FBGA chip (no leads), 240-pin fingers, one key notch right of centre
    ic=CI(20,30,108,100)
    blk(ic,20,32,108,98,'green','pcb',gain=.6)
    blk(ic,40,40,88,78,'dip','fbga',gain=.6); blk(ic,44,44,47,47,'char','p1',gain=.2)
    for x in range(26,36,4): blk(ic,x,44,x+2,48,'cap','r%d'%x,gain=.2)
    fingers(ic,22,106,86,97,gaps=((70,72),))
    return ic
@reg('mem-ddr3')
def ddr3():    # DDR3 close-up: blue-green stick section, two FBGA chips, 240-pin fingers, notch left of centre
    ic=CI(20,30,108,100)
    blk(ic,20,32,108,98,'blueteal','pcb',gain=.7)
    blk(ic,24,42,58,76,'dip','f1',gain=.6); blk(ic,70,42,104,76,'dip','f2',gain=.6)
    fingers(ic,22,106,86,97,gaps=((56,58),))
    return ic
@reg('mem-ddr6')
def ddr6():    # SYMBOLIC: DDR6 is unreleased; drawn as a CAMM2-style compression module (board, 8 chips, pad field, screw holes)
    ic=CI(20,28,108,100)
    blk(ic,20,30,108,98,'dkgreen','pcb',gain=.6,rad=3)
    for i in range(3):
        blk(ic,26+i*12,36,34+i*12,58,'dip','a%d'%i,gain=.5); blk(ic,26+i*12,70,34+i*12,92,'dip','b%d'%i,gain=.5)
        blk(ic,78+i*9,36,84+i*9,58,'dip','c%d'%i,gain=.5); blk(ic,78+i*9,70,84+i*9,92,'dip','d%d'%i,gain=.5)
    blk(ic,62,36,74,92,'gold2','pads',gain=.5)
    for y in range(38,92,4): hline(ic,62,74,y,R['goldd'][0],'pd')
    for (x,y) in ((24,34),(104,34),(24,94),(104,94)): blk(ic,x-1,y-1,x+1,y+1,'chrome','s%d%d'%(x,y),gain=.3)
    return ic
@reg('tab-hollerith')
def holl():    # Hollerith 1890 card press close-up: lever, pin box, census card, mercury cup plate, oak base (front elevation)
    ic=CI(20,20,108,104)
    blk(ic,30,22,108,28,'wood2','lever',gain=.6); disc(ic,102,25,5,'bake','knob')
    blk(ic,30,28,36,90,'iron','post1'); blk(ic,90,28,96,90,'iron','post2')
    blk(ic,40,34,86,52,'brass2','pinbox',gain=.7)
    for x in range(44,84,4): vline(ic,x,52,57,R['chrome'][2],'pin')
    blk(ic,38,58,88,64,'cardst','card',gain=.4)
    for x in range(42,86,8): P(ic,x,61,R['bake'][0],'hole'); P(ic,x+1,61,R['bake'][0],'hole')
    blk(ic,36,66,90,80,'bake','cups',gain=.5)
    for x in range(42,86,8): blk(ic,x-1,72,x+1,74,'chrome','m%d'%x,gain=.3)
    blk(ic,22,88,104,102,'wood2','base',gain=.6)
    back(ic,37,29,89,87)
    return ic
@reg('store-scsi')
def scsi():    # SCSI: 50-way Centronics-style connector face (D-shell, ivory insulator, contact rows), grey ribbon cable
    ic=CI(20,28,108,106)
    poly(ic,[(22,34),(106,34),(98,72),(30,72)],'chrome','shell',gain=.8)
    blk(ic,34,44,94,62,'cream','ins',gain=.5)
    for x in range(36,93,3): vline(ic,x,45,49,R['gf'][2],'ct'); vline(ic,x,57,61,R['gf'][2],'cb')
    blk(ic,46,50,82,56,'cream','mid',gain=.3)
    blk(ic,38,72,90,106,'gry','ribbon',gain=.5)
    for x in range(40,90,3): vline(ic,x,74,106,R['gry'][0],'rib')
    return shift(ic,0,-7)
@reg('store-sata')
def sata():    # SATA: black L-keyed 7-pin data plug with metal latch on a red flat cable (front elevation of the plug face)
    ic=CI(30,20,98,108)
    blk(ic,50,22,78,27,'chrome','latch',gain=.5)
    blk(ic,32,28,96,64,'black','plug',gain=.8,rad=2)
    blk(ic,40,40,88,50,'pdk','slot',gain=.2); blk(ic,40,40,46,58,'pdk','leg',gain=.2)
    for x in range(50,88,5): blk(ic,x,42,x+2,47,'gf','c%d'%x,gain=.3)
    blk(ic,50,64,78,108,'redw','cable',gain=.6)
    for y in range(68,108,6): hline(ic,50,78,y,R['redw'][0],'rb')
    return ic
@reg('store-ssd')
def ssd():     # 2008 SSD opened (top-down): aluminium 2.5in tray, green PCB, ten NAND packages, controller, SATA edge
    ic=CI(20,22,108,104)
    blk(ic,20,24,106,102,'silver','tray',gain=.7,rad=2)
    blk(ic,26,30,98,96,'pcb','pcb',gain=.5)
    for j in range(2):
        for i in range(4): blk(ic,30+i*12,34+j*32,39+i*12,58+j*32,'dip','n%d%d'%(i,j),gain=.5)
    blk(ic,80,52,94,70,'char','ctl',gain=.6)
    blk(ic,98,46,108,80,'black','sata',gain=.4)
    return ic
@reg('store-nvme')
def nvme():    # NVMe: M.2 2280 stick seated in a board's M.2 slot with standoff screw, PCIe lane traces to the slot
    ic=CI(20,28,108,100)
    blk(ic,20,30,108,98,'navy','board',gain=.5)
    for y in range(52,80,4): hline(ic,20,26,y,R['gold2'][1],'ln%d'%y)
    blk(ic,26,46,34,84,'black','slot',gain=.4)
    blk(ic,34,50,100,80,'pcb','stick',gain=.6)
    blk(ic,40,54,58,76,'char','ctl',gain=.5); blk(ic,62,54,78,76,'dip','n1',gain=.5); blk(ic,82,54,96,76,'dip','n2',gain=.5)
    disc(ic,103,65,4,'chrome','screw')
    return ic
@reg('pwr-altair')
def altair():  # Altair 8800 linear supply: big laminated transformer with copper winding, two can capacitors, chassis plate
    ic=CI(20,24,108,104)
    blk(ic,20,92,108,102,'silver','plate',gain=.5)
    blk(ic,24,40,62,92,'iron','core',gain=.6)
    for y in range(44,90,4): hline(ic,26,60,y,R['iron'][0],'lam')
    blk(ic,30,30,56,48,'cu','wind',gain=.6,rad=2)
    cyl_v(ic,68,36,84,92,'blue','cap1'); blk(ic,68,32,84,36,'chrome','t1',gain=.4)
    cyl_v(ic,88,46,104,92,'blue','cap2'); blk(ic,88,42,104,46,'chrome','t2',gain=.4)
    return ic
@reg('pwr-holt')
def holt():    # Holt 1977 switcher (opened, top-down): steel case, green PCB, small ferrite transformer, heatsink, caps
    ic=CI(20,22,108,106)
    blk(ic,20,24,108,104,'silver','case',gain=.6,rad=2)
    blk(ic,26,30,102,98,'pcb','pcb',gain=.5)
    blk(ic,34,40,62,68,'char','core',gain=.5); blk(ic,38,36,58,72,'laby','tape',gain=.5)
    blk(ic,70,36,96,56,'alu','hs',gain=.5)
    for x in range(72,96,3): vline(ic,x,37,55,R['alud'][1],'fin')
    disc(ic,82,80,10,'blue','cap1'); disc(ic,48,86,7,'blue','cap2')
    return ic
@reg('pwr-trs80')
def trs80():   # Model I external supply brick: grey moulded box, dark plate (no text), DIN lead and AC cord (front elevation)
    ic=CI(24,24,104,108)
    blk(ic,28,26,100,80,'mgrey','box',gain=.7,rad=4)
    blk(ic,38,36,90,56,'black','plate',gain=.4)
    blk(ic,38,62,90,66,'dgrey','seam',gain=.2)
    blk(ic,42,80,46,98,'black','dc'); blk(ic,36,96,52,106,'chrome','din',gain=.5)
    blk(ic,84,80,88,96,'blk','ac'); blk(ic,80,96,92,106,'black','plug',gain=.4)
    return ic
@reg('pwr-switch')
def sw():      # generic 1977 switch-mode module: perforated steel cage, screw terminal strip, trim pot, green LED, PCB lip
    ic=CI(20,26,108,104)
    blk(ic,22,30,106,88,'steelp','cage',gain=.8,rad=2)
    perf_over(ic,26,34,102,70,'pdk',kind='sq',pitch=4,lvl=1)
    blk(ic,24,76,70,90,'black','term',gain=.4)
    for x in range(28,68,8): blk(ic,x+1,82,x+3,84,'gf','sc%d'%x,gain=.3)
    disc(ic,86,80,4,'blue','pot'); blk(ic,96,78,100,82,'grn','led',gain=.2)
    blk(ic,20,90,108,100,'pcb','lip',gain=.4)
    return ic
@reg('net-imp')
def imp():     # ARPANET IMP (DDP-516) front panel close-up: grey panel, dark recess, push-button register lamps, toggles
    ic=CI(20,20,108,108)
    blk(ic,20,20,108,108,'gpanel','panel',gain=.7,rad=2)
    blk(ic,28,30,100,74,'gun','rec',gain=.4)
    for j in range(3):
        for i in range(12):
            on=zlib.crc32(f'imp{i}{j}'.encode())%3==0
            blk(ic,32+i*6,34+j*13,35+i*6,41+j*13,'org' if on else 'cream','l%d%d'%(i,j),gain=.3)
    for i in range(10): blk(ic,32+i*7,84,34+i*7,92,'chrome','t%d'%i,gain=.4)
    blk(ic,25,25,27,27,'chrome','e1',gain=.3); blk(ic,101,25,103,25+2,'chrome','e2',gain=.3)
    return ic
@reg('net-wifi')
def wifi():    # 1997 802.11 access point: beige box, two rubber-duck antennas, LED row (front elevation)
    ic=CI(24,20,104,100)
    blk(ic,34,22,39,62,'black','a1',gain=.4,rad=1); blk(ic,89,22,94,62,'black','a2',gain=.4,rad=1)
    blk(ic,32,58,41,64,'gun','h1'); blk(ic,87,58,96,64,'gun','h2')
    blk(ic,24,62,104,94,'beig','box',gain=.7,rad=3)
    blk(ic,24,94,104,98,'beigd','base',gain=.3)
    for i,c in enumerate(('grn','grn','org','grn')): blk(ic,70+i*8,80,73+i*8,83,c,'led%d'%i,gain=.2)
    hslots(ic,30,68,60,84,'beigd',2,0)
    return ic
@reg('net-n')
def wn():      # 2009 Wi-Fi 4 router: dark body with silver front band, three antennas, blue LED bar (front elevation)
    ic=CI(22,20,106,98)
    for x in (28,61,94): blk(ic,x,22,x+6,62,'gun','a%d'%x,gain=.5,rad=1)
    blk(ic,22,62,106,94,'char','body',gain=.8,rad=4)
    blk(ic,26,66,102,70,'chrome','band',gain=.5)
    blk(ic,40,80,88,85,'sky','leds',gain=.4)
    return shift(ic,-1,4)
@reg('case-s100')
def s100():    # S-100 cabinet, lid off (top-down): blue steel chassis, card cage of upright cards, transformer, caps, front panel
    ic=CI(20,20,108,108)
    blk(ic,20,22,108,106,'altb','chassis',gain=.6,rad=2)
    blk(ic,26,28,102,94,'pdk','floor',gain=.2)
    blk(ic,28,66,74,72,'olive','mb',gain=.3)
    for i in range(8): blk(ic,30+i*6,32,32+i*6,66,'pcb','card%d'%i,gain=.4); blk(ic,30+i*6,66,32+i*6,68,'gold2','g%d'%i,gain=.2)
    blk(ic,78,32,100,56,'iron','xf',gain=.6); blk(ic,82,28,96,34,'cu','w',gain=.4)
    disc(ic,86,74,7,'blue','c1'); disc(ic,40,84,6,'blue','c2'); disc(ic,58,84,6,'blue','c3')
    blk(ic,20,96,108,106,'black','fp',gain=.5)
    for x in range(26,104,6): P(ic,x,99,R['redw'][3],'led'); vline(ic,x,102,104,R['chrome'][2],'sw')
    return ic
@reg('case-plastic')
def plastic(): # 1977 moulded plastic case (Apple II-class), top face flat: beige shell, lid vents, built-in keyboard
    ic=CI(22,26,106,102)
    blk(ic,22,28,106,100,'beig','shell',gain=.7,rad=4)
    hslots(ic,32,34,96,46,'beigd',2,0)
    hline(ic,24,104,54,R['beigd'][0],'seam')
    blk(ic,28,60,100,96,'beigd','well',gain=.3)
    for j in range(4):
        for i in range(11):
            x=31+i*6+(j%2)*2
            if x+4<98: blk(ic,x,63+j*8,x+4,68+j*8,'brown','k%d%d'%(i,j),gain=.4)
    blk(ic,44,95,84,97,'brown','space',gain=.2)
    return ic
