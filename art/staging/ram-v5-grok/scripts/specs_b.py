from specs import *
def card(seed,W,H,pr,tab,fr='gpin',fh=5,keys=(),dy=0):
    """card body + finger tab below (tab=(u0,u1) fractions of W)"""
    ic,x0,y0,x1,y1=C(W,H,dy); pcb(ic,x0,y0,x1,y1-fh,pr,seed)
    ta=x0+round(tab[0]*W); tb=x0+round(tab[1]*W)
    pcb(ic,ta,y1-fh-1,tb,y1,pr,seed+'t',0)
    fingers(ic,ta+1,tb-1,y1-fh+2,y1,fr,[(x0+k,2) for k in keys])
    for k in keys: notch(ic,x0+k,2,y1,fh-1)
    ic.streak(x0,y0,x1,y1,pr,0,12,'pcb',1)
    return ic,x0,y0,x1,y1
def B():
    D={}
    def mcd4():   # MITS 88-4MCD: 4 KB dynamic, sparse
        ic,x0,y0,x1,y1=card('4mcd',86,48,'pcbg',(.08,.92),keys=(38,))
        for i in range(8): dip_v(ic,x0+6+i*7,y0+5,5,14,'cerg')
        for i in range(5): dip_v(ic,x0+8+i*10,y0+25,7,10,'tsop')
        ic.rect(x1-18,y0+4,x1-5,y0+16,'hsalu',.5,.6,'hs'); 
        for y in range(y0+5,y0+16,2): ic.put(x1-12,y,R['hsalu'][0],'mark')
        caps(ic,[(x1-14,y0+26),(x1-10,y0+30),(x0+64,y0+30)],'capb')
        return ic
    def mcs16():  # MITS 88-16MCS: 16 KB static, dense rows + twin regulators
        ic,x0,y0,x1,y1=card('16mcs',86,48,'pcbe',(.08,.92),keys=(38,))
        ic.rect(x0+3,y0+2,x0+20,y0+8,'hsblk',.5,.6,'hs'); ic.rect(x1-20,y0+2,x1-3,y0+8,'hsblk',.5,.6,'hs')
        for r_ in range(3):
            for i in range(10): chip(ic,x0+4+i*8,y0+11+r_*9,x0+9+i*8,y0+17+r_*9,'tsop',mark=False)
        return ic
    def ext80():  # Apple IIe Extended 80-Column Card (aux slot), short card, chip row
        ic,x0,y0,x1,y1=card('ext80',78,40,'pcbg',(.30,.86),keys=(),dy=0)
        for i in range(8): dip_v(ic,x0+5+i*8,y0+4,6,14,'tsop')
        dip_h(ic,x0+6,y0+23,22,6,'tsop'); dip_h(ic,x0+34,y0+23,14,6,'tsop')
        caps(ic,[(x1-10,y0+24),(x1-14,y0+28)],'capt')
        return ic
    def s30(seed,n,rp,pr,fr,wide=False):
        ic,x0,y0,x1,y1=stick(seed,72,24,pr,fr,5,[],side='L')
        hole(ic,x0+3,y0+4); hole(ic,x1-4,y0+4)
        if wide: row(ic,n,x0+9,x1-9,y0+3,y1-8,rp,3,'h',True)
        else: row(ic,n,x0+8,x1-8,y0+5,y1-9,rp,2,'h',True)
        return ic
    def s72(seed,n,rp,pr,fr,lab=None,two=False):
        ic,x0,y0,x1,y1=stick(seed,86,24,pr,fr,5,[(42,3)],side='L')
        hole(ic,x0+3,y0+4); hole(ic,x1-4,y0+4)
        if lab:
            ic.rect(x0+8,y0+3,x0+24,y0+13,lab,.5,.5,'label'); xa=x0+28
        else: xa=x0+8
        row(ic,n,xa,x1-8,y0+4,y1-9,rp,2,'h',True)
        return ic
    def coast(seed,n,pr,tag=True):
        ic,x0,y0,x1,y1=card(seed,82,30,pr,(.06,.94),keys=(50,),fh=5)
        k=4 if n==2 else 3
        p,w=(16,12) if n==2 else (13,10)
        xs=[x0+5+i*p for i in range(n)]
        for x in xs: chip(ic,x,y0+5,x+w,y0+16,'sram','hv')
        if tag: chip(ic,x1-23,y0+6,x1-15,y0+13,'tsop','h')
        ic.dot(x1-8,y0+9,3,'xtal',.5,.6,'xt')
        resist(ic,x0+6,y0+20,10)
        return ic
    def dimm(seed,H,n,pr,chipr,spd=True,reg=False,lab=None):
        ic,x0,y0,x1,y1=stick(seed,86,H,pr,'gpin',5,[(18,2),(56,2)])
        ic.px[y0+H//2][x0]=K.BG; ic.px[y0+H//2][x1]=K.BG
        top=y0+3; bot=y1-9 if not reg else y1-12
        row(ic,n,x0+5,x1-5,top,min(bot,top+(6 if (lab and H<28) else 11)),chipr,2,'h')
        if spd: chip(ic,x1-16,y1-10,x1-11,y1-7,'tsop',mark=False)
        if reg:
            for i in range(3): chip(ic,x0+20+i*16,y1-11,x0+27+i*16,y1-8,'tsop',mark=False)
        resist(ic,x0+6,y1-8,5)
        if lab: ic.rect(x1-30,y1-12 if not reg else y1-14,x1-8,y1-7 if not reg else y1-9,lab,.5,.5,'label')
        return ic
    def rimm(seed,spread):
        ic,x0,y0,x1,y1=stick(seed,86,28,'pcbg','gpin',5,[(39,2),(45,2)])
        for e in (x0,x1): pass
        ic.rect(x0+3,y0+1,x1-3,y1-7,spread,.45,.6,'spread',rad=1)
        for x in range(x0+8,x1-8,10): 
            for y in range(y0+4,y1-9): ic.put(x,y,R[spread][1],'ridge'); ic.put(x+1,y,R[spread][4],'ridge')
        ic.rect(x0+28,y0+5,x1-28,y0+15,'label',.5,.5,'plate'); ic.streak(x0+3,y0+1,x1-3,y1-7,spread,14,3,'spread')
        for x in (x0+1,x1-1): ic.rect(x-1,y0+2,x+1,y0+8,'brk',.5,.5,'tab')
        return ic
    def ddr(seed,n,pr,spread=None):
        ic,x0,y0,x1,y1=stick(seed,86,22,pr,'gpin',5,[(48,2)])
        ic.px[y0+11][x0]=K.BG; ic.px[y0+11][x1]=K.BG
        if spread:
            ic.rect(x0+3,y0+1,x1-3,y1-7,spread,.45,.6,'spread')
            ic.rect(x0+6,y0+4,x0+26,y0+9,'hsred',.5,.5,'plate')
            for x in range(x0+30,x1-6,4): ic.put(x,y0+3,R[spread][4],'ridge'); ic.put(x,y1-9,R[spread][1],'ridge')
        else:
            row(ic,n,x0+5,x1-5,y0+3,y0+10,'tsop',3,'h',True); ic.rect(x0+20,y1-9,x0+44,y1-6,'label',.5,.5,'label')
        return ic
    def cpq(seed,n,rows,pr):   # Compaq 32-bit memory board: long card, chip grid, bracket RIGHT
        ic,x0,y0,x1,y1=card(seed,86,36,pr,(.06,.80),fr='gpin',keys=(30,))
        ic.rect(x1-5,y0-2,x1,y1-6,'brk',.5,.4,'brk'); 
        for r_ in range(rows):
            for i in range(n): chip(ic,x0+4+i*(70//n),y0+3+r_*8,x0+3+(i+1)*(70//n),y0+9+r_*8,'tsop',mark=False)
        return ic
    def piggy(seed,n,pr,rows=3):
        ic,x0,y0,x1,y1=card(seed,80,42,pr,(.04,.40),fr='gpin',fh=4)
        if rows==2: ic.rect(x0+4,y0+22,x1-6,y0+27,'slotw',.5,.5,'sock')
        for r_ in range(rows):
            for i in range(n): chip(ic,x0+4+i*(72//n),y0+4+r_*9,x0+1+(i+1)*(72//n),y0+9+r_*9,'tsop',mark=False)
        ic.rect(x0+40,y1-11,x1-4,y1-6,'slotk',.4,.5,'hdr')
        return ic
    def a310_1():   # Archimedes A310 on-board DRAM, top-down: 4x8 DIP field
        ic,x0,y0,x1,y1=C(84,72); pcb(ic,x0,y0,x1,y1,'pcbg','a3101')
        for r_ in range(4):
            for i in range(8): dip_v(ic,x0+4+i*10,y0+4+r_*17,6,12,'tsop')
        return ic
    def a310_4():   # A310 4 MB upgrade daughterboard, top-down
        ic,x0,y0,x1,y1=C(80,58); pcb(ic,x0,y0,x1,y1,'pcbb','a3104')
        for r_ in range(2):
            for i in range(8): dip_v(ic,x0+4+i*9,y0+5+r_*18,5,13,'tsop')
        ic.rect(x0+6,y1-14,x0+22,y1-4,'tsop',.4,.6,'plcc'); ic.rect(x0+28,y1-9,x1-6,y1-5,'slotk',.4,.5,'hdr')
        for x in range(x0+29,x1-6,2): ic.put(x,y1-7,R['gpin'][2],'pin')
        return ic
    def a1200c():   # A1200 motherboard chip RAM area, top-down: 4 SOJ + Alice PLCC
        ic,x0,y0,x1,y1=C(84,64); pcb(ic,x0,y0,x1,y1,'pcbe','a12c')
        for i in range(4): chip(ic,x0+6+i*13,y0+6,x0+14+i*13,y0+30,'tsop','v')
        ic.rect(x1-26,y0+8,x1-6,y0+28,'cerdk',.4,.6,'plcc')
        for x in range(x1-24,x1-7,2): ic.put(x,y0+7,R['spin'][2],'pin'); ic.put(x,y0+29,R['spin'][1],'pin')
        caps(ic,[(x0+8,y1-12),(x0+16,y1-12),(x0+24,y1-12),(x0+32,y1-12)],'capb'); resist(ic,x0+44,y1-12,8)
        return ic
    def trap(seed,n,batt):  # A1200 trapdoor Fast RAM card, front with 150-pin edge on the left
        ic,x0,y0,x1,y1=C(84,46); pcb(ic,x0+5,y0,x1,y1,'pcbg',seed)
        fing=R['gpin']
        for y in range(y0+3,y1-2):
            for x in range(x0,x0+5): ic.put(x,y,fing[3] if y%2==0 else fing[0],'pin')
        for i in range(n): chip(ic,x0+12+i*(64//n),y0+5,x0+8+(i+1)*(64//n),y0+18,'tsop','h')
        ic.rect(x0+12,y0+26,x0+34,y0+38,'cerdk',.4,.6,'plcc')
        if batt: ic.dot(x1-12,y1-12,7,'xtal',.5,.6,'batt')
        else: chip(ic,x1-26,y0+26,x1-6,y0+38,'tsop','v')
        return ic
    D.update({
     'm-4mcd':mcd4,'m-16mcs':mcs16,'q-ext80':ext80,
     'm-simm256':lambda: s30('s256',9,'tsop','pcbg','spin'),
     'm-cpq1':lambda: cpq('cpq1',6,1,'pcbbr'),'m-cpq2':lambda: cpq('cpq2',8,2,'pcbbr'),
     'm-cpq4':lambda: piggy('cpq4',5,'pcbe',2),'m-cpq8':lambda: piggy('cpq8',9,'pcbe',3),
     'm-a310-1':a310_1,'m-simm1':lambda: s30('s1',3,'tsop','pcbe','gpin',True),
     'm-a310-4':a310_4,'m-simm4':lambda: s30('s4',8,'tsop','pcbb','gpin'),
     'm-simm72-4':lambda: s72('s724',8,'tsop','pcbg','spin'),
     'm-a1200-chip':a1200c,'m-a1200-fast4':lambda: trap('f4',2,False),
     'm-simm72':lambda: s72('s728',6,'tsop','pcbb','gpin',lab='labely'),
     'm-a1200-fast8':lambda: trap('f8',4,True),
     'm-edo':lambda: s72('edo',4,'tsop','pcbe','gpin',lab='label'),
     'q-coast256':lambda: coast('c256',2,'pcbg'),'q-coast512':lambda: coast('c512',4,'pcbbr'),
     'm-pc66':lambda: dimm('pc66',30,8,'pcbo','tsop',lab='label'),'m-pc100':lambda: dimm('pc100',24,4,'pcbb','tsop',spd=False,lab='labely'),
     'm-pc133':lambda: dimm('pc133',30,9,'pcbe','tsop',reg=True),
     'm-rimm800':lambda: rimm('rimm','spread'),
     'm-ddr266':lambda: ddr('d266',8,'pcbg'),'m-ddr333':lambda: ddr('d333',8,'pcbk','spreadk'),
    })
    return D
def dip_v(ic,x,y,w,h,rp):  # small top-down DIP stood vertical (pins left/right)
    for yy in range(y+1,y+h,2): ic.put(x-1,yy,R['spin'][2],'pinbase'); ic.put(x+w,yy,R['spin'][1],'pinbase')
    ic.rect(x,y,x+w-1,y+h-1,rp,.4,.6,'chip'); ic.put(x+w//2,y,R[rp][0],'mark')
def dip_h(ic,x,y,w,h,rp):
    for xx in range(x+1,x+w,2): ic.put(xx,y-1,R['spin'][2],'pinbase'); ic.put(xx,y+h,R['spin'][1],'pinbase')
    ic.rect(x,y,x+w-1,y+h-1,rp,.4,.6,'chip'); ic.put(x,y+h//2,R[rp][0],'mark')
