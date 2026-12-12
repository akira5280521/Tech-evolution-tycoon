"""Batch 3B (2007-2023, 26 drives) v5 SotN specs. New file: the 30 locked 3A icons are never touched.
HDD/SSD/M.2: straight top-down LANDSCAPE, connector/fingers RIGHT. PCIe AIC: component side, fingers down, bracket LEFT
(PCI/PCIe convention). Enclosures: pod top-down open chassis, flasharray front elevation."""
from storagekit import *
from specs_3a import hdd35, H, P, B, HOLE
import math
R.update({
 'org':[(200,110,20),(210,120,26),(220,130,32),(232,140,40)],
 'teal':[(20,150,150),(26,158,158),(32,168,168),(40,178,178)],
 'rdk':[(100,20,24),(110,26,30),(122,32,36),(134,38,42)],
 'pdk':[(8,14,20),(12,20,26),(18,26,32),(24,32,40)],
})
HI.update({'org':[(244,170,80),(248,200,130)],'teal':[(90,200,200),(140,220,220)],'rdk':[(170,70,70),(200,110,100)],
 'pdk':[(54,62,72),(84,92,100)]})
def sata(ic,x,y0):
    hdr(ic,x,x+5,y0,y0+10); hdr(ic,x,x+5,y0+14,y0+34)
def m2(draw=(),pcb='pdk',y0=51,y1=76,fy=None):
    ic=C(); body(ic,20,y0,97,y1,pcb,'pcb',gain=.5)
    cy=(y0+y1)//2
    for y in range(cy-3,cy+4):
        for x in range(20,25):
            if (x-20)**2+(y-cy)**2<=10: ic.px[y][x]=BG; ic.m[y][x]=None
    for f in draw: f(ic)
    g=R['gf']; mid=cy
    for y in range(y0+1,y1):
        if y in (y1-5,y1-4): continue
        for x in range(97,105):
            if y%2==1:
                i=2 if x==97 else 1
                if y>mid and B4[y%4][x%4]/16<(y-mid)/max(1,y1-mid)+.25: i=max(0,i-1)
                ic.put(x,y,g[i],'fing')
            else: ic.put(x,y,R['pdk'][0],'fgap')
    return ic
def ctrl(x,y,s=16,rp='alu'): return lambda ic: (body(ic,x,y,x+s,y+s,rp,'ctl%d'%x,gain=.5), ic.put(x+2,y+2,R[rp][0],'m1'))
def nand(x,y,w=18,h=16,rp='gun'): return lambda ic: body(ic,x,y,x+w,y+h,rp,'nd%d'%x,gain=.4)
def ssd25(shell_,frame=None,draw=()):
    ic=C()
    if frame: body(ic,21,33,98,92,frame,'frame',rad=2)
    body(ic,24 if frame else 21,36 if frame else 33,95 if frame else 98,89 if frame else 92,shell_,'shell',rad=2)
    for f in draw: f(ic)
    sata(ic,99,44)
    return ic
def fins(x0,x1,y0,y1,rpa,rpb,pitch=4,horiz=False):
    def f(ic):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                k=(y-y0) if horiz else (x-x0)
                rp=rpa if k%pitch<pitch//2 else rpb
                r=R[rp]; ic.put(x,y,ic.q(r,.5+.7*ic.key(x,y),x,y,.5),'fin'+rp)
        bev(ic,'fin'+rpa,rpa,x0,y0,x1,y1)
    return f
def hsink(x0,y0,x1,y1,base,groove,pitch=4,horiz=False,cut=0,rad=0):
    def f(ic):
        body(ic,x0,y0,x1,y1,base,'hs',gain=.7,cut=cut,rad=rad)
        for y in range(y0+2,y1-1):
            for x in range(x0+2,x1-1):
                k=y if horiz else x
                if k%2==0 and (k%pitch==0) and ic.m[y][x]=='hs': ic.px[y][x]=R[groove][0]; ic.m[y][x]='groove'
    return f
def S():
    D={}
    # ===== PCIe add-in cards (bracket LEFT, fingers down)
    def iodrive():
        ic=C(); body(ic,26,40,104,80,'pdk','pcb',gain=.5)
        body(ic,20,30,25,94,'alud','brk',gain=.3)
        for i in range(4): nand(62+i*10,46,7,10,'gun')(ic); nand(62+i*10,62,7,10,'gun')(ic)
        hsink(30,44,58,74,'alu','alud',4)(ic)
        for x in range(34,92):
            if x in (44,45): continue
            for y in range(81,86): ic.put(x,y,R['gf'][1] if x%2 else R['pdk'][0],'fing')
        body(ic,86,76,96,79,'red','led',gain=.3)
        return ic
    D['iodrive']=iodrive
    def p900():
        ic=C(); body(ic,26,34,104,84,'blk','shroud',gain=.6,cut=10)
        body(ic,20,26,25,96,'alud','brk',gain=.3)
        for i in range(8):
            x=34+i*6; body(ic,x,40,x+2,74,'gun','f%d'%i,gain=.4)
        body(ic,84,40,100,70,'alu','plate',gain=.5,cut=6)
        body(ic,30,77,98,80,'labb','strip',gain=.3)
        for x in range(36,90):
            if x in (46,47): continue
            for y in range(86,90): ic.put(x,y,R['gf'][1] if x%2 else R['pdk'][0],'fing')
        return ic
    D['d-900p']=p900
    # ===== 3.5 / 2.5 HDDs
    def hdd1t():  # server sled: black hot-swap tray + handle left, silver drive
        ic=C(); body(ic,20,32,40,93,'gun','tray',gain=.9)
        for y in range(38,88,4): hline(ic,23,37,y,R['gun'][0],'vent')
        body(ic,41,32,98,93,'alu','cover',rad=2); plate(ic,44,38,80,80,'wlab','label'); body(ic,84,40,95,86,'gun','rec',gain=.4)
        body(ic,24,56,30,68,'laby','latch',gain=.3)
        sata(ic,99,44)
        for (x,y) in ((43,34),(94,34),(43,90),(94,90)): screw(ic,x,y)
        return ic
    D['hdd1t']=hdd1t
    D['d-7k1000']=lambda: hdd35('alu','sata',dome=False,draw=(P(26,38,92,86,'wlab'),B(26,38,48,48,'blk','logo',gain=.3),B(70,78,90,84,'labb','tag',gain=.3)))
    D['d-spinpoint']=lambda: hdd35('alu','sata',hubxy=(42,56),draw=(H(42,56,6),B(60,40,94,62,'alud','emb',gain=.4),P(60,66,94,86,'wlab'),B(60,66,94,70,'labb','bnd',gain=.3)))
    def vraptor():
        ic=C(); body(ic,21,33,98,92,'blk','ice',rad=2)
        fins(23,96,35,90,'blk','gun',4)(ic)
        body(ic,34,44,84,82,'alu','d25',rad=2); hub(ic,48,62,5); plate(ic,60,50,80,76,'wlab','lab')
        sata(ic,99,44)
        return ic
    D['d-vraptor']=vraptor
    D['d-3tb']=lambda: hdd35('alu','sata',dome=False,draw=(P(26,46,80,88,'wlab'),B(26,38,80,45,'blk','hd',gain=.3),H(88,62,5)))
    def he6():  # sealed helium: flat welded lid, inset weld seam, no top screws, small label, teal tag
        ic=hdd35('alud','sata',dome=False,draw=(lambda ic: [hline(ic,25,94,37,HI['alud'][1],'weld'),hline(ic,25,94,88,R['gun'][2],'weld'),vline(ic,25,37,88,HI['alud'][1],'weld'),vline(ic,94,37,88,R['gun'][2],'weld')],
            P(30,42,62,66,'wlab'),B(30,70,50,78,'teal','tag',gain=.3)))
        return ic
    D['he6']=he6
    D['d-10tb']=lambda: hdd35('alu','sata',dome=False,draw=(P(26,38,92,86,'wlab'),B(26,38,92,46,'red','band',gain=.3),B(28,48,40,56,'blk','wolf',gain=.3)))
    def exos():
        def c(ic):
            ring(ic,44,58,18,lambda x,y,a: HI['alu'][1] if 150<=a<=300 else R['gun'][2],'emb',w=2)
        return hdd35('alu','sata',dome=False,draw=(c,H(44,58,6),P(66,40,94,86,'wlab'),B(66,40,94,46,'teal','tb',gain=.3)))
    D['d-18tb']=exos
    D['d-24tb']=lambda: hdd35('gun','sata',dome=False,draw=(P(28,40,90,82,'wlab'),B(28,76,90,82,'red','rb',gain=.3),B(30,42,42,50,'rdk','rl',gain=.3)))
    # ===== 2.5 SATA SSDs
    D['d-x25m']=lambda: ssd25('alud','alu',draw=(B(34,46,84,78,'alud','rec',gain=.3),B(40,52,52,64,'labb','em',gain=.3)))
    def vertex():
        def br(ic):
            for y in range(40,86,3): hline(ic,28,90,y,R['alu'][1],'brush')
        return ssd25('alu','blk',draw=(br,B(30,42,46,52,'blk','em',gain=.3)))
    D['d-vertex']=vertex
    D['d-840pro']=lambda: ssd25('gun',None,draw=(B(28,40,48,60,'org','sq',gain=.3),B(28,68,92,86,'blk','ln',gain=.4)))
    D['d-850evo']=lambda: ssd25('blk',None,draw=(B(28,40,50,62,'alud','sq',gain=.3),B(56,48,92,86,'gun','ln',gain=.4)))
    def s2t():
        def diag(ic):
            for y in range(33,93):
                for x in range(21,99):
                    d=(x-21)-(y-33)
                    if 52<=d<=60 and ic.m[y][x]=='shell': ic.put(x,y,ic.q(R['rdk'],.6+.5*ic.key(x,y),x,y,.5),'stripe')
        return ssd25('blk',None,draw=(diag,B(28,40,46,58,'alud','sq',gain=.3)))
    D['ssd2t']=s2t
    def mx500():
        def diag(ic):
            for y in range(33,93):
                for x in range(21,99):
                    d=(x-21)+(y-33)
                    if 60<=d<=74 and ic.m[y][x]=='shell': ic.put(x,y,ic.q(R['labb'],.5+.5*ic.key(x,y),x,y,.5),'band')
        return ssd25('alu',None,draw=(diag,B(28,40,44,50,'gun','em',gain=.3)))
    D['d-mx500']=mx500
    # ===== M.2 2280 NVMe
    D['d-950pro']=lambda: m2(draw=(B(28,53,93,74,'gun','lab',gain=.5),B(30,54,50,73,'red','acc',gain=.3),ctrl(70,55,17)))
    D['d-970evo']=lambda: m2(draw=(B(28,53,93,74,'gun','lab',gain=.5),B(30,54,48,72,'org','acc',gain=.3),B(54,64,93,74,'cu','cu',gain=.4)))
    D['d-980pro']=lambda: m2(draw=(B(28,53,93,74,'gun','lab',gain=.5),ctrl(30,54,18),B(54,56,93,63,'wlab','w',gain=.3),B(54,67,93,69,'red','r',gain=.2)))
    def mp600():
        ic=m2(y0=49,y1=78,draw=(hsink(26,44,94,83,'gun','blk',4),B(26,44,94,51,'alud','cap',gain=.4),B(36,60,62,72,'blk','badge',gain=.4)))
        return ic
    D['d-mp600']=mp600
    def sn850():
        ic=m2(y0=50,y1=77,draw=(lambda ic: body(ic,26,46,94,81,'blk','hs',gain=.7,cut=10),B(26,62,86,71,'gun','facet',gain=.4),B(30,50,44,58,'org','led',gain=.3)))
        return ic
    D['d-sn850']=sn850
    def p990():
        ic=m2(y0=50,y1=77,draw=(B(26,46,94,81,'gun','hs',gain=.7,rad=3),B(32,51,88,59,'alu','bar',gain=.4),B(32,68,88,75,'alud','sc',gain=.4)))
        return ic
    D['d-990pro']=p990
    def t700():
        ic=m2(y0=50,y1=77,draw=(B(20,38,95,89,'alu','base',gain=.6),fins(29,86,44,83,'gun','blk',4,horiz=True),B(40,58,76,68,'blk','plate',gain=.4)))
        return ic
    D['d-t700']=t700
    # ===== enclosures
    def pod():
        ic=C(); body(ic,20,30,105,96,'red','chassis',gain=.6)
        for j,(y0,y1) in enumerate(((36,52),(56,72),(76,92))):
            body(ic,40,y0,101,y1,'pdk','row%d'%j,gain=.3)
            for i in range(15): x=42+i*4; body(ic,x,y0+2,x+2,y1-2,'alud','dr%d%d'%(j,i),gain=.3)
        for cy in (44,64,84): disc(ic,29,cy,6,'gun','fan%d'%cy); ring(ic,29,cy,3,R['blk'][2],'fh%d'%cy)
        return ic
    D['pod']=pod
    def flash():
        ic=C(); body(ic,20,44,105,84,'alu','frame',gain=.5)
        body(ic,26,48,99,72,'blk','bezel',gain=.5)
        for y in range(50,71):
            for x in range(46,80):
                if ((x-46)+(y-50))%6<3: ic.put(x,y,ic.q(R['org'],.5+.6*ic.key(x,y),x,y,.5),'org')
        for i in range(10): x=27+i*7; body(ic,x,74,x+5,81,'gun','cd%d'%i,gain=.3); ic.put(x+4,76,R['org'][3],'led')
        return ic
    D['flasharray']=flash
    return D
ORDER3B=['iodrive','hdd1t','d-7k1000','d-spinpoint','d-vraptor','d-x25m','pod','d-vertex','d-3tb','d-840pro','he6','d-850evo','flasharray','ssd2t','d-950pro','d-10tb','d-900p','d-mx500','d-mp600','d-970evo','d-18tb','d-980pro','d-sn850','d-990pro','d-t700','d-24tb']
