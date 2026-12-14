"""Batch 3A (1951-2006, 30 drives) v5 SotN specs. Hard drives: straight top-down, LANDSCAPE, spindle left,
connector edge right (Andrew Dec 3). Cabinets, packs, HDAs, silo, 4U: straight front elevation. Cartridges: top-down."""
from storagekit import *
import math
def hdd35(cover='alu',conn='ide',pcb=False,dome=True,hubxy=(44,58),ribs=False,draw=(),y0=34,y1=91,cx1=98):
    ic=C()
    if pcb: body(ic,22,y1-2,cx1+2,y1+3,'pg','pcbs',gain=.3)
    body(ic,21,y0,cx1,y1,cover,'cover',rad=2)
    r=R[cover]
    if ribs:
        for yy in range(y0+6,y1-3,6): hline(ic,23,cx1-3,yy,r[0],'rib'); hline(ic,23,cx1-3,yy+1,HI[cover][0],'rib')
    if dome:
        hx,hy=hubxy
        for yy in range(y0+2,y1-1):
            for xx in range(23,cx1-2):
                d=math.hypot(xx-hx,yy-hy)
                if 21<d<=23:
                    a=math.degrees(math.atan2(yy-hy,xx-hx))%360
                    ic.put(xx,yy,HI[cover][1] if 150<=a<=300 else R['gun'][2],'dome')
    for f in draw: f(ic)
    for (x,y) in ((23,y0+2),(cx1-4,y0+2),(23,y1-3),(cx1-4,y1-3)): screw(ic,x,y)
    if conn=='ide': hdr(ic,cx1+1,104,y0+4,y0+34); molex(ic,cx1+1,y0+38,y0+52)
    elif conn=='scsi': hdr(ic,cx1+1,104,y0+3,y0+44); body(ic,cx1+1,y0+47,104,y0+54,'wlab','pw',gain=.3)
    elif conn=='sca': hdr(ic,cx1+1,103,y0+8,y0+48,'gun')
    elif conn=='sata': hdr(ic,cx1+1,104,y0+8,y0+20); hdr(ic,cx1+1,104,y0+24,y0+42)
    elif conn=='mfm': body(ic,cx1+1,y0+4,104,y0+50,'pg','tongue',gain=.3); fingers_v(ic,cx1+3,104,y0+6,y0+48,notch=((y0+30,y0+32),))
    elif conn=='scsi68': hdr(ic,cx1+1,104,y0+4,y0+40,'alud'); body(ic,cx1+1,y0+44,104,y0+52,'wlab','pw',gain=.3)
    return ic
def H(*a): return lambda ic: hub(ic,*a)
def P(x0,y0,x1,y1,rp='wlab',bars=True,tag='label'): return lambda ic: plate(ic,x0,y0,x1,y1,rp,tag,bars)
def B(x0,y0,x1,y1,rp,tag,rad=0,gain=.5): return lambda ic: body(ic,x0,y0,x1,y1,rp,tag,rad=rad,gain=gain)
def HOLE(cx,cy,rad,rp='alu'): return lambda ic: (disc(ic,cx,cy,rad,rp,'hole'+str(cx)), ring(ic,cx,cy,rad+1,R['gun'][1],'hr'))
def hdd525(cover,draw=(),bezel='blk',y0=30,y1=95):
    ic=C()
    body(ic,20,y0-2,27,y1+2,bezel,'bezel')
    for yy in range(y0+6,y1-4,4): hline(ic,22,25,yy,R[bezel][0],'louv')
    ic.put(23,y0+3,R['red'][3],'led'); ic.put(24,y0+3,R['red'][2],'led')
    body(ic,28,y0,98,y1,cover,'cover')
    for f in draw: f(ic)
    body(ic,99,y0+6,104,y1-6,'pg','tongue',gain=.3); fingers_v(ic,100,104,y0+8,y0+34,notch=((y0+22,y0+23),)); fingers_v(ic,100,104,y0+40,y1-8)
    return ic
def S():
    D={}
    def tape():
        ic=C(); body(ic,38,20,90,105,'gry','cab')
        body(ic,42,25,86,70,'gun','glass',gain=.5)
        for cy in (36,59):
            disc(ic,64,cy,10,'alu','reel'+str(cy)); disc(ic,64,cy,6,'cu','tape'+str(cy)); hub(ic,64,cy,2)
        body(ic,42,74,86,101,'ibmb','door')
        for x in (50,74): body(ic,x,77,x+5,99,'gun','col'+str(x),gain=.3)
        for i,c in enumerate(('red','grn','laby','grn')): ic.put(58+i*3,80,R[c][3],'lamp'); ic.put(58+i*3,81,R[c][1],'lamp')
        return ic
    D['tape']=tape
    def ramac():
        ic=C(); body(ic,22,26,104,100,'gry','cab'); body(ic,22,26,104,32,'alud','top',gain=.3)
        body(ic,28,37,76,94,'gun','win',gain=.4)
        for y in range(40,92,2): hline(ic,32,72,y,R['alu'][2] if y%4==0 else R['alu'][0],'plat')
        body(ic,50,38,54,93,'alud','spin',gain=.3)
        body(ic,82,38,99,94,'ibmb','panel')
        for y in range(44,90,5): hline(ic,85,96,y,R['ibmb'][0],'vent')
        return ic
    D['ramac']=ramac
    def pack2311():
        ic=C(); body(ic,58,36,70,44,'alu','knob',rad=2)
        body(ic,24,45,104,57,'cream','cover',rad=3)
        for i in range(6):
            y=60+i*4; body(ic,22,y,104,y+2,'alu','pl'+str(i),gain=.4); hline(ic,24,102,y+3,R['cu'][1],'gap')
        body(ic,26,84,100,89,'gun','base',gain=.3)
        return ic
    D['pack2311']=pack2311
    def pack3330():
        ic=C(); body(ic,56,22,72,30,'gry','knob',rad=2)
        body(ic,26,31,102,42,'smk','cover',rad=3)
        for i in range(11):
            y=44+i*5; body(ic,22,y,104,y+2,'cu','pl'+str(i),gain=.5)
            hline(ic,24,102,y+3,R['gun'][0],'gap'); hline(ic,24,102,y+4,R['gun'][1],'gap')
        body(ic,28,99,100,104,'alud','base',gain=.3)
        return ic
    D['pack3330']=pack3330
    def disk3380():
        ic=C(); body(ic,26,34,90,80,'gun','dome',rad=16,gain=.9)
        body(ic,46,48,72,72,'cu','win',gain=.5)
        for y in range(51,71,3): hline(ic,49,69,y,R['cu'][0],'winl')
        body(ic,88,54,104,82,'blk','act')
        body(ic,20,81,105,89,'alud','plate',gain=.4)
        body(ic,28,90,96,93,'cu','rail',gain=.3)
        return ic
    D['disk3380']=disk3380
    def disk3390():
        ic=C(); body(ic,22,36,50,88,'alu','act')
        for y in range(42,84,6): hline(ic,26,46,y,R['alu'][0],'actl')
        for i in range(9):
            y=38+i*5; body(ic,52,y,104,y+2,'cu','pl'+str(i),gain=.6); hline(ic,52,104,y+3,R['blk'][1],'g'); hline(ic,52,104,y+4,R['blk'][2],'g')
        body(ic,74,30,82,37,'alud','hubtop',gain=.4)
        body(ic,20,89,105,95,'alud','plate',gain=.4)
        return ic
    D['disk3390']=disk3390
    def st506():
        return hdd525('alud',draw=(B(64,32,97,93,'pg','pcb',gain=.4),
            lambda ic: disc(ic,54,62,26,'alu','dcov'), H(54,62,5),
            B(80,36,94,52,'blk','step',gain=.5), B(80,72,95,88,'blk','chip',gain=.4)))
    D['d-st506']=st506
    def st412():
        def cutc(ic):
            for y in range(30,48):
                for x in range(81,99):
                    if (x-80)**2+(48-y)**2>18**2: ic.px[y][x]=BG; ic.m[y][x]=None
        ic=hdd525('cream',draw=(B(34,38,48,54,'red','stk',gain=.4), P(54,70,80,88,'beige',True,'wl'), cutc,
            B(86,60,96,90,'gun','vent',gain=.4)))
        for y in range(62,90,3): hline(ic,88,94,y,R['gun'][0],'vl')
        return ic
    D['d-st412']=st412
    def st225():
        ic=C(); body(ic,20,34,27,92,'blk','bezel')
        for yy in range(38,90,3): hline(ic,22,25,yy,R['blk'][0],'louv')
        body(ic,28,36,98,90,'tan','cover',rad=18)
        plate(ic,34,40,74,56,'wlab','label'); body(ic,40,62,62,74,'cream','st',gain=.3)
        disc(ic,80,66,9,'grn','emb'); ring(ic,80,66,10,R['gun'][0],'embr')
        body(ic,99,44,104,82,'pg','tongue',gain=.3); fingers_v(ic,100,104,46,80,notch=((60,61),))
        return ic
    D['d-st225']=st225
    D['d-ro352']=lambda: hdd35('alud','mfm',pcb=True,hubxy=(46,60),draw=(H(46,60,7),B(70,70,92,86,'alu','actc',rad=3,gain=.4)))
    D['d-cp3044']=lambda: hdd35('pg','ide',dome=False,draw=(B(28,40,50,56,'alud','shld',gain=.5),B(56,42,68,50,'gun','c2',gain=.4),
            B(28,64,40,78,'gun','c3',gain=.4),B(62,58,86,82,'blk','asic',gain=.4),B(44,80,58,86,'blk','c4',gain=.4)))
    D['barracuda2']=lambda: hdd35('cast','scsi',pcb=True,ribs=True,dome=False,draw=(lambda ic: disc(ic,46,62,12,'alu','cap'),H(46,62,7)))
    def lps():
        def s(ic):
            ring(ic,48,62,23,R['gun'][2],'sg',arc=(90,360))
        return hdd35('alu','ide',dome=False,draw=(lambda ic: disc(ic,48,62,22,'alud','well'),lambda ic: disc(ic,48,62,11,'alu','in'),s,H(48,62,5),P(74,70,94,86,'wlab',False)))
    D['d-lps540']=lps
    D['disk10k']=lambda: hdd35('blk','scsi68',dome=False,draw=(lambda ic: disc(ic,86,62,10,'alud','cap',gain=.5),P(28,40,74,84,'wlab'),B(30,42,42,48,'gun','lg',gain=.3)))
    D['d-caviar']=lambda: hdd35('alu','ide',dome=False,draw=(P(28,38,92,86,'wlab'),B(28,38,92,44,'labb','band',gain=.3),
        B(30,76,42,83,'laby','st1',gain=.3),B(46,78,56,84,'laby','st2',gain=.3)))
    D['d-16gp']=lambda: hdd35('alu','ide',hubxy=(42,54),y1=86,draw=(H(42,54,6),P(60,40,94,78,'wlab'),B(21,87,98,92,'blk','base',gain=.3)))
    D['d-fireball']=lambda: hdd35('alu','ide',hubxy=(50,62),draw=(H(50,62,7),P(76,38,95,52,'laby',False),B(21,86,98,91,'gun','fr',gain=.3),B(21,34,25,85,'gun','frl',gain=.2)))
    D['cheetah15']=lambda: hdd35('alu','sca',dome=False,draw=(lambda ic: ring(ic,36,62,13,R['alu'][0],'sd'),H(36,62,5),P(52,38,94,88,'wlab')))
    D['d-mpg']=lambda: hdd35('alu','ide',dome=False,y1=86,draw=(P(28,38,92,82,'wlab'),B(32,41,46,47,'red','logo',gain=.3),B(21,87,98,93,'blk','frm',gain=.3)))
    D['d-75gxp']=lambda: hdd35('alu','ide',hubxy=(40,66),y1=86,draw=(H(40,66,6),P(56,38,94,64,'wlab'),B(56,38,94,42,'labb','bb',gain=.3),B(21,87,98,92,'lav','edge',gain=.3)))
    D['d-dm9']=lambda: hdd35('alu','ide',dome=False,draw=(P(24,37,95,88,'wlab'),B(28,40,46,46,'red','logo',gain=.3),HOLE(42,58,7),HOLE(72,78,4)))
    D['d-raptor']=lambda: hdd35('gun','sata',hubxy=(44,60),pcb=True,draw=(H(44,60,6),P(56,42,90,78,'wlab'),B(56,42,90,52,'blk','lb',gain=.3)))
    D['d-7200-10']=lambda: hdd35('alu','sata',dome=False,draw=(H(34,44,5),P(26,54,94,88,'wlab'),B(26,54,40,60,'grn','sg',gain=.3)))
    def hardcard():
        ic=C(); body(ic,56,40,98,86,'pg','pcb',gain=.4)
        body(ic,20,38,62,84,'gun','hda',gain=.9)
        for x,y,w,h in ((68,46,10,8),(82,46,12,6),(68,60,8,8),(80,58,14,10),(70,74,20,5)): body(ic,x,y,x+w,y+h,'gun','ic%d%d'%(x,y),gain=.4)
        for x in range(64,96):
            if x in (86,87): continue
            for y in range(87,92): ic.put(x,y,R['gf'][1] if x%2 else R['pg'][0],'fing')
        body(ic,100,30,104,94,'gun','brk',gain=.3)
        return ic
    D['d-hardcard']=hardcard
    def t3480():
        ic=C(); body(ic,26,30,100,96,'smk','shell',rad=3)
        disc(ic,60,64,25,'cu','tape'); disc(ic,60,64,8,'alu','hubd'); hub(ic,60,64,4)
        body(ic,83,31,99,47,'gry','leader',gain=.3)
        for x in (90,94): vline(ic,x,70,92,R['smk'][0],'rib')
        return ic
    D['tape3480']=t3480
    def lto():
        ic=C(); body(ic,28,28,100,98,'blk','shell',cut=12)
        body(ic,34,38,58,90,'alud','rec',gain=.3); plate(ic,36,42,56,86,'cream','label')
        body(ic,30,92,38,96,'red','wp',gain=.3)
        for y in range(46,90,4): hline(ic,84,96,y,R['blk'][3],'grip')
        return ic
    D['lto1']=lto
    def nearline():
        ic=C(); body(ic,22,24,44,102,'tan','fl'); body(ic,84,24,104,102,'tan','fr',gain=.3)
        body(ic,45,22,83,104,'beige','fc')
        for y in range(28,38,2): hline(ic,24,102,y,R['tan'][0],'vent')
        hline(ic,22,104,40,R['red'][2],'stripe'); hline(ic,22,104,41,R['red'][1],'stripe')
        body(ic,54,50,74,66,'gun','win',gain=.4); body(ic,54,70,74,98,'cream','door',gain=.3)
        body(ic,70,80,72,84,'alud','hand',gain=.2)
        return ic
    D['nearline']=nearline
    def symm():
        ic=C(); body(ic,40,20,88,105,'blk','cab',gain=.5); body(ic,40,20,88,25,'alu','top',gain=.3)
        for r_ in range(7):
            for c_ in range(3):
                x=44+c_*15; y=29+r_*8; body(ic,x,y,x+12,y+5,'alud','d%d%d'%(r_,c_),gain=.4); ic.put(x+10,y+3,R['grn'][3],'led')
        for y in range(88,102,3): hline(ic,44,84,y,R['gun'][1],'vent')
        return ic
    D['symm']=symm
    def fas():
        ic=C(); body(ic,40,22,88,104,'beige','case')
        body(ic,45,58,83,100,'gun','bay',gain=.4)
        for i in range(6):
            y=61+i*6; body(ic,48,y,80,y+3,'alud','b%d'%i,gain=.3); ic.put(77,y+1,R['grn'][3],'led')
        for y in range(30,52,3): hline(ic,46,82,y,R['tan'][0],'gr')
        body(ic,46,26,50,28,'laby','pwr',gain=.2)
        return ic
    D['faserver']=fas
    def thumper():
        ic=C(); body(ic,20,44,105,84,'alu','frame')
        for y0 in (49,66):
            body(ic,26,y0,99,y0+13,'gun','gr%d'%y0,gain=.3)
            for y in range(y0+2,y0+12,2):
                for x in range(28+(y//2)%2,98,2): ic.put(x,y,R['blk'][1],'hole')
        body(ic,56,63,68,65,'lav','emb',gain=.2)
        for i in range(4): ic.put(28+i*3,46,R['grn'][3],'led')
        return ic
    D['thumper']=thumper
    return D
ORDER3A=['tape','ramac','pack2311','pack3330','disk3380','d-st506','d-st412','d-ro352','tape3480','d-st225','d-hardcard','nearline','d-cp3044','disk3390','symm','barracuda2','faserver','d-lps540','disk10k','d-caviar','d-16gp','d-fireball','cheetah15','d-mpg','d-75gxp','lto1','d-dm9','d-raptor','d-7200-10','thumper']
