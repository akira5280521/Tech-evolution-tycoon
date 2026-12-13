"""Batch 11B: Server/Research Machines Part 2 (27 icons, Apr 1995 - Jun 2006) v5 SotN specs (SCRATCH, Grok Game Dev,
Dec 12 2026). Straight-on only: cabinets/racks/blade chassis = front elevation; CPUs/MCM/DIMMs/cards/blade board = top-down
component face. No text, no logos, no wordmarks. Seeds: zlib.crc32 only."""
import zlib
from srvkit import *
from srvkit import mk
import coolkit as CK
NEW={'ivory':(212,208,194),'starg':(66,68,80),'stpur':(112,92,172),'zblu':(40,124,236),'bgnav':(26,28,56),
 'bglav':(150,140,222),'esblu':(36,72,172),'eswht':(200,204,212),'esred':(222,70,40),'t3nav':(30,36,64),
 'pcbB':(22,42,112),'cork':(150,110,70),'maroon':(112,52,72),'subol':(92,88,42),'sgib':(44,72,150),
 'ivgry':(140,140,132),'dlgr':(84,88,96),'putg':(186,182,160),'pewt':(150,154,162),'blk2':(30,30,40)}
for k,c in NEW.items():
    R[k]=mk(c); HI[k]=CK._hi(R[k])
for k in NEW: assert len({fam(c) for c in R[k]})==1,k
for k in list(R):
    if k not in HI: HI[k]=CK._hi(R[k])
S={}
def reg(f): S[f.__name__.replace('_','-')]=f; return f
def grid(ic,x0,y0,x1,y1,rp,lvl,px=2,py=2):
    for y in range(y0,y1+1,py):
        for x in range(x0,x1+1,px): P(ic,x,y,R[rp][lvl],'grid')
@reg
def alpha8400():
    # INFERRED cabinet (photo = internal board close-up); follows the repo's own alpha8400 room sprite: off-white cabinet,
    # dark front panel, teal accent bar
    ic=CI(34,18,94,108)
    panel(ic,36,20,92,104,'ivory','cab',gain=1.0,base=.4)
    panel(ic,42,26,86,86,'cdark','door',gain=.6)
    panel(ic,42,26,86,34,'teal','head',gain=.6)
    for y in range(40,82,5): hline(ic,46,82,y,R['dgrey'][1],'slot')
    lamps(ic,46,29,6,1,3,3,'grnl','a84',2)
    panel(ic,42,92,86,95,'teal','bar',gain=.6)
    panel(ic,36,99,92,104,'ivgry','plinth',gain=.4,base=.3)
    return ic
@reg
def t90():
    ic=CI(20,20,106,106)
    panel(ic,68,22,104,100,'blk2','tower',gain=.9,base=.55)
    panel(ic,94,28,100,92,'orange','glow',gain=.5,base=.35)
    for y in range(30,92,4): hline(ic,94,100,y,R['brown'][1],'gl')
    for x in (76,84): seam(ic,x,24,98,'pdk',0)
    panel(ic,22,54,78,92,'craysv','cool',gain=1.1,base=.5,rad=3)
    hseam(ic,26,74,66,'gry',0); seam(ic,50,68,90,'gry',0)
    for y in range(57,64,2): hline(ic,30,70,y,R['craysv'][3],'rib')
    panel(ic,22,93,82,104,'navyc','plinth',gain=.5,base=.35)
    panel(ic,68,101,104,104,'navyc','pl2',gain=.4,base=.3)
    return ic
@reg
def sc_ppro():
    ic=CI(28,22,100,106)
    panel(ic,30,24,98,104,'cergrey','cer',gain=.8)
    panel(ic,36,32,92,84,'gold','slug',gain=.8)
    seam(ic,64,34,82,'gold',0)
    for x in range(34,95,4): P(ic,x,92,R['cerdk'][1],'mk'); P(ic,x+1,92,R['cerdk'][1],'mk')
    tiny(ic,36,95,52,98,'cerdk','plate')
    for c in ((33,27),(93,27),(33,99),(93,99)): tiny(ic,c[0]-1,c[1]-1,c[0]+1,c[1]+1,'gold','cap')
    return ic
@reg
def t3e():
    ic=CI(22,20,106,106)
    panel(ic,24,26,102,100,'t3nav','cab',gain=.8)
    for x in (72,88): seam(ic,x,28,98,'pdk',0)
    panel(ic,24,22,56,100,'cred','red',gain=.9,base=.5)
    panel(ic,24,40,50,100,'t3nav','door',gain=.6,base=.4)
    for y in range(44,98,4): hline(ic,26,48,y,R['pdk'][1],'louv')
    panel(ic,22,101,104,104,'cdark','base',gain=.4)
    return ic
@reg
def origin2000():
    ic=CI(26,18,102,108)
    panel(ic,28,20,100,104,'craysv','frame',gain=1.1,base=.42)
    panel(ic,48,26,94,58,'sgib','d1',gain=.7); panel(ic,48,72,94,100,'sgib','d2',gain=.6,base=.4)
    hslots(ic,48,61,94,69,'dgrey',2,0)
    panel(ic,32,26,44,100,'gry','strip',gain=.6)
    panel(ic,34,32,42,40,'mglc','lcd',gain=.5)
    lamps(ic,52,30,4,1,3,3,'grnl','o2k',1)
    return ic
@reg
def asciRed():
    ic=CI(18,22,110,104)
    for i,x in enumerate((20,50,80)):
        panel(ic,x,24,x+26,100,'ivory','c%d'%i,gain=.9,base=.42)
        for y in (32,38,44): panel(ic,x+6,y,x+20,y+1,'ivgry','h%d%d'%(i,y),gain=.3)
        seam(ic,x+13,52,98,'ivgry',0)
    panel(ic,20,101,106,104,'ivgry','base',gain=.4,base=.3)
    return ic
@reg
def e10k():
    ic=CI(20,22,108,104)
    panel(ic,22,24,104,100,'starg','cab',gain=.9,rad=6)
    panel(ic,30,30,96,56,'dgrey','up',gain=.5); panel(ic,30,70,96,94,'dgrey','lo',gain=.5)
    for x in range(34,94,4): vline(ic,x,32,54,R['pdk'][1],'g1'); vline(ic,x,72,92,R['pdk'][1],'g2')
    panel(ic,22,58,104,67,'gun','band',gain=.6)
    for x in range(48,80,7): panel(ic,x,57,x+3,68,'stpur','st%d'%x,gain=.6)
    return ic
@reg
def deepblue():
    ic=CI(34,18,94,108)
    for i,x in enumerate((36,66)):
        panel(ic,x,20,x+26,100,'blk2','t%d'%i,gain=.8)
        panel(ic,x+4,24,x+12,28,'gry','lab%d'%i,gain=.3)
        seam(ic,x+13,32,98,'pdk',0)
        for y in range(34,96,6): hline(ic,x+3,x+10,y,R['chr'][1],'v')
        L(ic,x+20,26,'grnl'); L(ic,x+22,26,'amb')
    panel(ic,34,101,94,104,'cdark','plinth',gain=.4)
    return ic
def dimm(ic,y0,h,body,chips=9):
    panel(ic,20,y0,106,y0+h,body,'pcb',gain=.7)
    for x in range(22,105,2): P(ic,x,y0+h-3,R['gold'][3],'fing'); P(ic,x,y0+h-2,R['gold'][2],'fing'); P(ic,x,y0+h-1,R['gold'][1],'fing')
    P(ic,62,y0+h-3,R[body][0],'notch'); P(ic,62,y0+h-2,R[body][0],'notch'); P(ic,62,y0+h-1,R[body][0],'notch')
@reg
def sm_rdimm():
    ic=CI(18,46,108,82)
    dimm(ic,50,28,'green')
    for i in range(9): panel(ic,23+i*9,53,29+i*9,66,'blk','ch%d'%i,gain=.5)
    for x in (48,74): panel(ic,x,68,x+5,72,'blk','reg%d'%x,gain=.4)
    panel(ic,58,68,68,71,'wlab','lab',gain=.3)
    return ic
@reg
def sc_zeon400():
    ic=CI(20,24,106,104)
    panel(ic,22,30,104,96,'alu','cart',gain=.9)
    panel(ic,28,34,98,74,'blk','sink',gain=.6)
    for x in range(30,97,3): panel(ic,x,34,x+1,74,'gun','fin%d'%x,gain=.5)
    for x in (34,90): tiny(ic,x-1,52,x+1,54,'alu','scr%d'%x)
    panel(ic,26,80,100,86,'cdark','edge',gain=.4)
    for x in range(28,99,2):
        if x not in (60,61,62): P(ic,x,90,R['gold'][3],'f'); P(ic,x,91,R['gold'][2],'f'); P(ic,x,92,R['gold'][1],'f')
    panel(ic,22,26,104,29,'gry','lip',gain=.4)
    return ic
def u2(ic,x0,y0,x1,y1,rp):
    panel(ic,x0-3,y0,x0-1,y1,rp,'earL',gain=.5); panel(ic,x1+1,y0,x1+3,y1,rp,'earR',gain=.4)
    tiny(ic,x0-3,y0+3,x0-1,y0+5,'pdk','eh1'); tiny(ic,x1+1,y0+3,x1+3,y0+5,'pdk','eh2')
@reg
def rack2u():
    ic=CI(18,46,110,82)
    panel(ic,24,49,102,75,'putg','face',gain=1.0,base=.45); u2(ic,24,49,102,75,'putg')
    panel(ic,28,54,50,70,'ltg','vent',gain=.4); perf_over(ic,29,55,49,69,'pdk','sq',2,1)
    for j in range(3): panel(ic,54,53+j*6,84,57+j*6,'ybg','bay%d'%j,gain=.5)
    panel(ic,88,54,98,70,'ltg','ctl',gain=.4); led(ic,90,57,'grnl'); tiny(ic,92,63,94,65,'gry','pw')
    return ic
@reg
def corkboard():
    ic=CI(18,22,110,104)
    for x in (20,104): panel(ic,x,24,x+2,100,'alu','up%d'%x,gain=.6)
    for t,y in enumerate((26,52,78)):
        panel(ic,23,y+18,103,y+21,'cork','sh%d'%t,gain=.7)
        panel(ic,26,y+4,46,y+17,'alu','hd%d'%t,gain=.8); hline(ic,28,44,y+10,R['gry'][0],'hl')
        panel(ic,52,y+6,88,y+17,'pcbG','mb%d'%t,gain=.6)
        for i in range(4): panel(ic,54+i*8,y+9,58+i*8,y+13,'blk','c%d%d'%(t,i),gain=.4)
        panel(ic,92,y+8,100,y+17,'blk','ps%d'%t,gain=.4)
        for x in range(30,80): P(ic,x,y+2+(x//4)%2,R['grnl'][3 if (x//2)%2 else 1],'cab')
    return ic
@reg
def dl380():
    ic=CI(18,46,110,82)
    panel(ic,24,49,102,75,'dlgr','face',gain=.9); u2(ic,24,49,102,75,'dlgr')
    panel(ic,28,53,52,58,'blk','cd',gain=.4); panel(ic,28,61,46,64,'blk','fd',gain=.4)
    hslots(ic,28,66,52,71,'pdk',2,1)
    for c in range(2):
        for j in range(3):
            x=56+c*22; y=53+j*6; panel(ic,x,y,x+19,y+4,'alu','tr%d%d'%(c,j),gain=.6)
            led(ic,x+16,y+1,'grnl',2,2)
    panel(ic,100-0,52,101,72,'gun','hnd',gain=.3)
    return ic
@reg
def z900():
    ic=CI(22,18,106,108)
    panel(ic,24,22,58,104,'blk2','fL',gain=.8)
    panel(ic,60,20,104,104,'blk2','fR',gain=.9)
    panel(ic,60,20,66,104,'zblu','light',gain=.6)
    for x in range(72,102,5): seam(ic,x,24,102,'pdk',0)
    for y in range(28,100,6): hline(ic,28,54,y,R['chr'][1],'v')
    panel(ic,44,22,56,30,'gry','lab',gain=.3)
    return ic
@reg
def rlx():
    ic=CI(18,44,110,84)
    panel(ic,24,46,102,78,'blk2','face',gain=.9); u2(ic,24,46,102,78,'blk2')
    for y in range(64,77,3):
        for x in range(28,99,3): P(ic,x,y,R['gun'][3],'hole'); P(ic,x+1,y,R['gun'][1],'hole')
    disc(ic,63,58,6,'alu','badge',gain=.8); disc(ic,63,58,3,'blk','bdc',gain=.4)
    for i in range(3): tiny(ic,40+i*6,51,42+i*6,53,'gun','b%d'%i)
    L(ic,32,52,'rdl'); L(ic,34,52,'rdl')
    disc(ic,92,56,3,'gun','pwr',gain=.7)
    return ic
@reg
def sc_power4():
    ic=CI(22,22,106,106)
    panel(ic,24,24,104,104,'maroon','cer',gain=.8)
    for qx in (30,66):
        for qy in (30,66):
            panel(ic,qx,qy,qx+31,qy+31,'gold','q%d%d'%(qx,qy),gain=.6)
            for y in range(qy+2,qy+30,3):
                for x in range(qx+2,qx+30,3): P(ic,x,y,R['gold'][0],'pad')
    return ic
@reg
def earthsim():
    ic=CI(18,20,110,106)
    for i,x in enumerate((20,64)):
        panel(ic,x,22,x+40,104,'esblu','fr%d'%i,gain=.8)
        panel(ic,x+6,28,x+34,96,'eswht','pn%d'%i,gain=.8,base=.45)
        poly(ic,[(x+20,42),(x+26,52),(x+24,66),(x+20,74),(x+16,66),(x+14,54)],'esred','em%d'%i,gain=.5)
        vline(ic,x+2,30,100,R['esred'][3],'ls'); vline(ic,x+38,30,100,R['esred'][2],'ls')
    return ic
@reg
def bladecenter():
    ic=CI(20,32,108,96)
    panel(ic,24,34,102,92,'blk2','ch',gain=.9); u2(ic,24,34,102,92,'blk2')
    panel(ic,28,37,98,43,'gun','mesh1',gain=.4); perf_over(ic,29,38,97,42,'pdk','sq',2,1)
    for i in range(14):
        x=28+i*5; panel(ic,x,46,x+3,80,'chr','bl%d'%i,gain=.6)
        panel(ic,x,76,x+3,79,'alu','h%d'%i,gain=.4); L(ic,x+1,48,'grnl',i%3!=1)
    panel(ic,28,83,98,89,'gun','mesh2',gain=.4); perf_over(ic,29,84,97,88,'pdk','sq',2,1)
    return ic
@reg
def sc_optimon():
    ic=CI(24,24,104,104)
    panel(ic,26,26,102,102,'subol','sub',gain=.7)
    panel(ic,31,31,97,97,'ihs','ihs',gain=.9,rad=3)
    for i in range(5):
        for j in range(5-i): P(ic,27+j,98-i,R['gold'][3],'tri')
    return ic
@reg
def xt3():
    ic=CI(22,18,106,108)
    panel(ic,24,20,40,104,'tred','side',gain=.8)
    panel(ic,42,20,46,104,'lgrey','edge',gain=.5)
    panel(ic,48,20,102,104,'blk2','cab',gain=.9)
    panel(ic,54,28,96,96,'chr','grille',gain=.4); perf_over(ic,55,29,95,95,'pdk','sq',2,1)
    panel(ic,54,98,96,101,'gun','kick',gain=.3)
    return ic
@reg
def bgl():
    ic=CI(18,26,110,102)
    poly(ic,[(50,32),(54,32),(70,100),(50,100)],'gun','plen',gain=.6)
    for i,x in enumerate((24,70)):
        panel(ic,x,30,x+30,100,'bgnav','r%d'%i,gain=.8)
        for y in range(38,96,5): hline(ic,x+3,x+27,y,R['blk'][1],'nc')
        lamps(ic,x+4,33,7,1,3,3,'grnl','bg%d'%i,2)
    panel(ic,20,30,22,100,'bglav','end',gain=.5)
    return ic
@reg
def sa_csx600():
    ic=CI(18,36,110,96)
    panel(ic,20,38,25,88,'alu','brk',gain=.6)
    panel(ic,26,40,104,82,'pcbB','pcb',gain=.7)
    for x in (36,64): panel(ic,x,48,x+20,68,'cerdk','chip%d'%x,gain=.6); panel(ic,x+5,53,x+15,63,'die','die%d'%x,gain=.5)
    for i in range(4): panel(ic,90,44+i*8,100,49+i*8,'blk','m%d'%i,gain=.4)
    for x in range(30,88,2): P(ic,x,72,R['gold'][2],'tr')
    for x in range(30,100,2):
        if x not in (52,54): P(ic,x,84,R['gold'][3],'f'); P(ic,x,85,R['gold'][2],'f'); P(ic,x,86,R['gold'][1],'f')
    panel(ic,30,83,100,83,'pcbB','fe',gain=.2)
    return ic
@reg
def t2000():
    ic=CI(18,46,110,82)
    panel(ic,24,49,102,75,'pewt','face',gain=1.0,base=.45); u2(ic,24,49,102,75,'pewt')
    panel(ic,28,52,62,72,'gry','grille',gain=.4)
    for y in range(53,72,2):
        for x in range(29+(y//2)%2,62,2): P(ic,x,y,R['pdk'][1],'hex')
    panel(ic,65,53,73,57,'mami','badge',gain=.5)
    for j in range(4): panel(ic,76,52+j*5,98,55+j*5,'gry','d%d'%j,gain=.5)
    return ic
@reg
def sm_fbdimm():
    ic=CI(18,44,108,84)
    dimm(ic,48,30,'green')
    panel(ic,21,50,105,70,'blk','spr',gain=.7)
    panel(ic,52,52,74,68,'gun','amb',gain=.6)
    for x in range(54,73,3): vline(ic,x,53,67,R['blk'][1],'fin')
    panel(ic,26,54,46,60,'wlab','lab',gain=.3)
    return ic
@reg
def sc_5160():
    ic=CI(24,24,104,104)
    panel(ic,26,26,102,102,'dkgreen','sub',gain=.7)
    poly(ic,[(40,32),(88,32),(88,38),(94,38),(94,88),(88,88),(88,94),(40,94),(40,88),(34,88),(34,38),(40,38)],'ihs','ihs',gain=.9)
    for c in ((29,29),(98,29),(29,98),(98,98)): tiny(ic,c[0]-1,c[1]-1,c[0]+1,c[1]+1,'gold','g%d%d'%c)
    tiny(ic,58,97,70,99,'blk','pad')
    return ic
@reg
def pe2950():
    ic=CI(18,46,110,82)
    panel(ic,24,49,102,75,'blk','face',gain=.9); u2(ic,24,49,102,75,'blk')
    panel(ic,28,52,76,55,'chr','dvd',gain=.4); panel(ic,80,52,96,55,'gun','vent',gain=.3)
    for j in range(2):
        for c in range(3):
            x=28+c*22; y=57+j*8; panel(ic,x,y,x+19,y+6,'gun','cd%d%d'%(c,j),gain=.6)
            panel(ic,x+4,y+2,x+15,y+4,'alu','hd%d%d'%(c,j),gain=.5)
    panel(ic,94,58,99,72,'gun','ctl',gain=.4); panel(ic,95,60,98,63,'blu','lcd',gain=.4)
    return ic
@reg
def bladeB2():
    ic=CI(18,30,110,98)
    panel(ic,20,32,30,94,'blk2','bez',gain=.6)
    panel(ic,22,40,28,58,'alu','hdl',gain=.5); led(ic,24,70,'grnl')
    panel(ic,31,34,104,92,'pcbG','pcb',gain=.7)
    panel(ic,36,40,58,62,'alu','hs1',gain=.7); [vline(ic,x,41,61,R['gry'][0],'f1') for x in range(38,58,3)]
    panel(ic,64,40,86,62,'cu','hs2',gain=.7); [vline(ic,x,41,61,R['brown'][1],'f2') for x in range(66,86,3)]
    for i in range(4): panel(ic,90+i*3,38,91+i*3,88,'grn','dm%d'%i,gain=.5)
    panel(ic,36,68,84,86,'blk','duct',gain=.5)
    for x in range(40,82,4): P(ic,x,77,R['gry'][1],'d')
    return ic
ORDER=['alpha8400','t90','sc-ppro','t3e','origin2000','asciRed','e10k','deepblue','sm-rdimm','sc-zeon400','rack2u',
 'corkboard','dl380','z900','rlx','sc-power4','earthsim','bladecenter','sc-optimon','xt3','bgl','sa-csx600','t2000',
 'sm-fbdimm','sc-5160','pe2950','bladeB2']
assert set(ORDER)==set(S) and len(ORDER)==27, set(ORDER)^set(S)
