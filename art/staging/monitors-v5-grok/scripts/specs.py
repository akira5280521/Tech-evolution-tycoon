"""Hardware Batch 8: Monitors (22 icons, 1976-2024) v5 SotN specs. STRAIGHT FRONT ELEVATION for every monitor,
true front screen/bezel/stand W:H. No text, no logos (abstract badge blocks / LEDs only)."""
from monkit import *
ORDER='y-adm3a y-trsvd y-supermod y-mon3 y-5151 y-1701 y-5153 y-5154 y-multisync y-8513 y-1084s y-ms3d y-17sf y-fw900 y-2001fp y-3007 y-vg236h y-pg278q y-p2715q y-pg27uq y-aw3423 y-pg32'.split()
def adm3a():
    ic,x0,y0,x1,y1=BX(78,84)
    blk(ic,x0,y0,x1,y0+52,'cream','case',rad=6,gain=1.1,base=.5)
    recess(ic,x0+6,y0+6,x1-6,y0+46,'tan',rad=3)
    scr(ic,x0+10,y0+10,x1-10,y0+42,'mphd',rad=4)
    lines(ic,x0+13,y0+13,x1-14,y0+38,'mpw','adm',pitch=3,lvl=1)
    sheen(ic,x0+10,y0+10,x1-10,y0+42,('glass',))
    blk(ic,x0+2,y0+53,x1-2,y1-3,'cream','deck',rad=2,gain=.7)
    blk(ic,x0+11,y0+56,x1-11,y1-6,'blk','kbw',gain=.3,tl=False)
    for r_ in range(3):
        y=y0+58+r_*5; off=(r_%2)*2
        for x in range(x0+13+off,x1-15,5): blk(ic,x,y,x+3,y+3,'gun','key%d'%r_,gain=.5)
    blk(ic,x0+26,y1-10,x1-26,y1-8,'gun','spc',gain=.5)
    blk(ic,x0+4,y0+57,x0+8,y0+68,'alu','swp',gain=.5)
    knob(ic,x1-6,y0+59,2,'blk')
    blk(ic,x0+1,y1-2,x1-1,y1,'chr','plinth',gain=.4,tl=False)
    return ic
def trsvd():
    ic,x0,y0,x1,y1=BX(84,70)
    blk(ic,x0,y0,x1,y1-2,'alu','case',rad=3,gain=1.1,base=.5)
    blk(ic,x0+3,y0+3,x0+60,y1-14,'blk','surr',rad=2,gain=.3,tl=False)
    scr(ic,x0+7,y0+7,x0+56,y1-18,'mphd',rad=4)
    lines(ic,x0+10,y0+10,x0+46,y0+30,'mpw','trs',pitch=3,lvl=2,lo=.5,hi=1.0)
    blk(ic,x0+10,y0+33,x0+30,y0+42,'mpw','gfx',gain=.4)
    sheen(ic,x0+7,y0+7,x0+56,y1-18)
    hslots(ic,x0+5,y1-11,x0+58,y1-5,'chr',2)
    blk(ic,x0+64,y0+6,x1-4,y0+16,'blk','badge',gain=.3)
    led(ic,x0+71,y0+21,'amb',2,2)
    knob(ic,x0+67,y1-8,2,'blk'); knob(ic,x0+74,y1-8,2,'blk'); knob(ic,x1-5,y1-8,1,'blk')
    feet(ic,x0,x1,y1-1,'chr',w=8)
    return ic
def supermod():
    ic,x0,y0,x1,y1=BX(86,50)
    blk(ic,x0+22,y0+12,x1,y1,'gry','pcb',rad=1,gain=.6)
    for x in range(x0+24,x0+46,4): P(ic,x,y1-2,R['cu'][2],'via'); P(ic,x+1,y1-2,R['cu'][1],'via')
    blk(ic,x0+26,y0+16,x0+33,y0+18,'cast','res1',gain=.4); P(ic,x0+28,y0+17,R['red'][2],'band'); P(ic,x0+30,y0+17,R['labb'][2],'band')
    blk(ic,x0+26,y0+22,x0+33,y0+24,'cast','res2',gain=.4); P(ic,x0+28,y0+23,R['org'][2],'band'); P(ic,x0+31,y0+23,R['blk'][2],'band')
    disc(ic,x0+30,y0+33,4,'wht','pot'); hline(ic,x0+28,x0+32,y0+33,R['gun'][0],'potslot')
    disc(ic,x0+40,y0+21,3,'org','capd')
    blk(ic,x0+37,y0+28,x0+43,y0+36,'blk','xtr',gain=.4)
    blk(ic,x0+46,y0+4,x1-2,y1-5,'alu','can',rad=1,gain=.7)
    blk(ic,x0+50,y0+8,x1-6,y1-16,'wht','lab',gain=.35)
    for i,yy in enumerate(range(y0+11,y1-18,3)):
        for x in range(x0+53,x1-9):
            if (x+i*3)%9<5: P(ic,x,yy,R['labb'][1],'labbar')
    disc(ic,x1-10,y1-10,3,'gun','rca'); P(ic,x1-10,y1-10,R['pdk'][0],'rcah')
    for i,(rp,yy) in enumerate((('red',y0+20),('org',y0+24),('blk',y0+28),('labb',y0+32))):
        tubeH(ic,x0+7,x0+22,yy,3,rp,'w%d'%i)
    blk(ic,x0,y0+17,x0+6,y0+37,'wht','plug',gain=.4)
    return ic
def mon3():
    ic,x0,y0,x1,y1=BX(80,70)
    blk(ic,x0,y0,x1,y1-3,'apl','case',rad=3,gain=1.1,base=.5)
    recess(ic,x0+4,y0+4,x0+57,y1-8,'tan',rad=2)
    scr(ic,x0+8,y0+8,x0+53,y1-12,'mphd',rad=4)
    lines(ic,x0+11,y0+11,x0+49,y1-17,'mphg','mon3',pitch=3,lvl=1)
    blk(ic,x0+30,y0+30,x0+40,y0+36,'mphg','gblk',gain=.4)
    sheen(ic,x0+8,y0+8,x0+53,y1-12)
    scan(ic,x0+8,y0+8,x0+53,y1-12,'mphd')
    blk(ic,x0+62,y0+32,x1-5,y0+36,'chr','badge',gain=.3)
    tiny(ic,x0+62,y0+46,x0+67,y0+50,'chr','b1'); tiny(ic,x0+70,y0+46,x1-5,y0+50,'chr','b2')
    led(ic,x0+64,y0+42,'rdl',1,1)
    feet(ic,x0,x1,y1-2,'chr',w=8,h=2)
    return ic
def ibm(W,H,rp,base=False):
    ic,x0,y0,x1,y1=BX(W,H)
    by=y1-(5 if base else 3)
    blk(ic,x0,y0,x1,by,rp,'case',rad=3,gain=1.1,base=.5)
    recess(ic,x0+4,y0+4,x1-21,by-5,'ltg',rad=2)
    scr(ic,x0+8,y0+8,x1-25,by-9,'mphd',rad=5)
    return ic,x0,y0,x1,y1,by
def i5151():
    ic,x0,y0,x1,y1,by=ibm(86,64,'gbg')
    lines(ic,x0+11,y0+11,x1-33,by-13,'mphg','5151',pitch=3,lvl=2,lo=.5)
    sheen(ic,x0+8,y0+8,x1-25,by-9); scan(ic,x0+8,y0+8,x1-25,by-9,'mphd')
    blk(ic,x1-14,y0+8,x1-7,y0+12,'ibmb','badge',gain=.3)
    knob(ic,x1-10,by-18,3,'blk'); knob(ic,x1-10,by-9,3,'blk')
    blk(ic,x0+2,by+1,x1-2,y1,'ltg','lip',gain=.4,tl=False)
    return ic
def c1701():
    ic,x0,y0,x1,y1=BX(82,78)
    blk(ic,x0,y0,x1,y1-1,'mb17','case',rad=2,gain=1.1,base=.5)
    blk(ic,x0+3,y0+3,x1-3,y1-21,'blk','surr',rad=2,gain=.3,tl=False)
    scr(ic,x0+8,y0+7,x1-8,y1-25,'mc64l',rad=5)
    scr(ic,x0+15,y0+13,x1-15,y1-31,'mc64',rad=1,tag='field')
    lines(ic,x0+17,y0+15,x1-20,y0+30,'mc64l','c64',pitch=3,lvl=3,lo=.2,hi=.8)
    sheen(ic,x0+8,y0+7,x1-8,y1-25,('glass','field','txt'))
    blk(ic,x0+5,y1-19,x0+18,y1-17,'nk','badge',gain=.3)
    blk(ic,x0+5,y1-15,x1-5,y1-5,'blk','ctl',gain=.3,tl=False)
    for i in range(6): tiny(ic,x0+10+i*7,y1-11,x0+12+i*7,y1-9,'nk','kq%d'%i)
    for i in range(2): disc(ic,x1-16+i*7,y1-10,2,'gf','jk%d'%i); P(ic,x1-16+i*7,y1-10,R['pdk'][0],'jkh')
    feet(ic,x0,x1,y1,'chr',w=8,h=1)
    return ic
def i5153():
    ic,x0,y0,x1,y1,by=ibm(86,66,'putty')
    blk(ic,x0+11,y0+11,x1-29,y0+16,'cyn','cga1',gain=.4)
    blk(ic,x0+11,y0+20,x0+30,by-14,'mag','cga2',gain=.4)
    blk(ic,x0+34,y0+20,x1-29,y0+30,'mpw','cga3',gain=.4)
    lines(ic,x0+34,y0+34,x1-29,by-13,'cyn','5153',pitch=3,lvl=2)
    sheen(ic,x0+8,y0+8,x1-25,by-9,('glass','cga1','cga2','cga3','txt'))
    for i,rp in enumerate(('red','grn','labb')): hline(ic,x1-15,x1-7,y0+8+i,R[rp][2],'cbadge')
    for i in range(3): knob(ic,x1-11,by-26+i*8,3,'blk')
    blk(ic,x0+2,by+1,x1-2,y1,'putty','lip',gain=.4,tl=False)
    return ic
def i5154():
    ic,x0,y0,x1,y1,by=ibm(84,70,'gbg',base=True)
    blk(ic,x0+11,y0+11,x1-34,y0+15,'labb','hdr',gain=.4)
    lines(ic,x0+11,y0+19,x1-33,by-13,'labb','5154',pitch=3,lvl=3,lo=.5)
    hline(ic,x0+11,x0+14,by-13,R['laby'][3],'cur'); hline(ic,x0+11,x0+14,by-12,R['laby'][2],'cur')
    sheen(ic,x0+8,y0+8,x1-25,by-9); scan(ic,x0+8,y0+8,x1-25,by-9,'mphd')
    blk(ic,x1-15,y0+8,x1-8,y0+11,'chr','badge',gain=.3)
    led(ic,x1-11,y0+16,'grnl',2,2)
    for i in range(3): knob(ic,x1-11,by-24+i*8,3,'blk')
    blk(ic,x0+12,by+1,x1-12,y1,'ltg','base',gain=.5,rad=1)
    return ic
def multisync():
    ic,x0,y0,x1,y1=BX(76,84)
    cy1=y1-12
    blk(ic,x0,y0,x1,cy1,'beige','case',rad=3,gain=1.1,base=.5)
    recess(ic,x0+4,y0+4,x1-4,cy1-13,'tan',rad=2)
    scr(ic,x0+7,y0+7,x1-7,cy1-16,'mglk',rad=4)
    cols=['rdl','laby','grn','cyn','labb','mag']
    for i,c in enumerate(cols): blk(ic,x0+11+i*9,y0+11,x0+18+i*9,y0+22,c,'bar%d'%i,gain=.3)
    for i in range(6):
        blk(ic,x0+11+i*9,y0+33,x0+18+i*9,y0+38,['blk','gun','smk','alu','gry','wlab'][i],'gs%d'%i,gain=.2)
    for x in range(x0+9,x1-8,6): vline(ic,x,y0+25,y0+30,R['mglk'][3],'grid')
    hline(ic,x0+9,x1-9,y0+27,R['mglk'][3],'grid')
    sheen(ic,x0+7,y0+7,x1-7,cy1-16,('glass','grid'))
    led(ic,x1-14,cy1-8,'grnl',2,1); tiny(ic,x1-10,cy1-9,x1-6,cy1-7,'chr','btn')
    tiny(ic,x0+6,cy1-9,x0+22,cy1-7,'tan','plate')
    blk(ic,x0+28,cy1+1,x1-28,cy1+5,'tan','neck',gain=.5)
    blk(ic,x0+14,cy1+6,x1-14,y1,'beige','base',gain=.6,rad=2)
    return ic
def i8513():
    ic,x0,y0,x1,y1=BX(72,82)
    cy1=y1-14
    blk(ic,x0,y0,x1,cy1,'wht','case',rad=4,gain=1.1,base=.5)
    hslots(ic,x0+6,y0+2,x1-6,y0+3,'gry',2)
    recess(ic,x0+5,y0+6,x1-5,cy1-11,'gry',rad=3)
    scr(ic,x0+8,y0+9,x1-8,cy1-14,'mglk',rad=5)
    blk(ic,x0+12,y0+14,x1-12,y0+21,'mag','v1',gain=.4)
    blk(ic,x0+12,y0+24,x1-12,y0+31,'mtea','v2',gain=.4)
    blk(ic,x0+12,y0+34,x1-12,y0+41,'laby','v3',gain=.4)
    sheen(ic,x0+8,y0+9,x1-8,cy1-14,('glass','v1','v2','v3'))
    tiny(ic,x1-14,cy1-7,x1-8,cy1-5,'gry','pbtn'); led(ic,x1-18,cy1-6,'grnl',2,1)
    blk(ic,x0+26,cy1+1,x1-26,cy1+7,'gry','neck',gain=.5)
    blk(ic,x0+12,cy1+8,x1-12,y1,'wht','base',gain=.6,rad=2)
    return ic
def c1084s():
    ic,x0,y0,x1,y1=BX(86,76)
    blk(ic,x0,y0,x1,y1-1,'cream','case',rad=3,gain=1.1,base=.5)
    recess(ic,x0+4,y0+4,x1-4,y1-18,'tan',rad=2)
    scr(ic,x0+8,y0+8,x1-8,y1-22,'mami',rad=5)
    blk(ic,x0+12,y0+11,x1-12,y0+14,'mpw','title',gain=.3)
    blk(ic,x1-24,y0+11,x1-12,y0+14,'org','tbar',gain=.3)
    blk(ic,x0+20,y0+20,x1-22,y1-28,'mpw','win',gain=.3)
    blk(ic,x0+23,y0+24,x1-25,y1-31,'mami','winin',gain=.3,tl=False)
    for i in range(3): blk(ic,x0+12,y0+20+i*8,x0+16,y0+24+i*8,'org','ico%d'%i,gain=.3)
    sheen(ic,x0+8,y0+8,x1-8,y1-22,('glass','winin'))
    blk(ic,x0+5,y1-15,x0+18,y1-12,'chr','badge',gain=.3)
    blk(ic,x0+30,y1-15,x1-5,y1-5,'tan','door',gain=.4)
    for i in range(4): blk(ic,x0+34+i*6,y1-11,x0+37+i*6,y1-8,'chr','bt%d'%i,gain=.3)
    led(ic,x1-10,y1-11,'grnl',2,2)
    feet(ic,x0,x1,y1,'chr',w=8,h=1)
    return ic
def ms3d():
    ic,x0,y0,x1,y1=BX(78,84)
    cy1=y1-14
    blk(ic,x0,y0,x1,cy1,'xtiv','case',rad=3,gain=1.1,base=.5)
    recess(ic,x0+4,y0+4,x1-4,cy1-14,'gbg',rad=2)
    scr(ic,x0+7,y0+7,x1-7,cy1-17,'mglk',rad=5)
    blk(ic,x0+10,y0+10,x0+42,y0+32,'gry','win',gain=.5)
    blk(ic,x0+10,y0+10,x0+42,y0+12,'labb','wbar',gain=.3)
    blk(ic,x0+13,y0+15,x0+39,y0+29,'mpw','wfld',gain=.3)
    lines(ic,x0+15,y0+17,x0+37,y0+27,'gun','ms3',pitch=3,lvl=1)
    sheen(ic,x0+7,y0+7,x1-7,cy1-17,w=3); scan(ic,x0+7,y0+7,x1-7,cy1-17,'mglk')
    blk(ic,x1-24,cy1-10,x1-6,cy1-5,'gbg','flap',gain=.3)
    led(ic,x1-28,cy1-8,'amb',2,1)
    tiny(ic,x0+6,cy1-9,x0+16,cy1-7,'ltg','plate')
    blk(ic,x0+26,cy1+1,x1-26,cy1+5,'gbg','neck',gain=.5)
    blk(ic,x0+12,cy1+6,x1-12,y1,'xtiv','base',gain=.6,rad=2)
    return ic
def s17sf():
    ic,x0,y0,x1,y1=BX(80,86)
    cy1=y1-12
    blk(ic,x0,y0,x1,cy1,'gbg','case',rad=2,gain=1.1,base=.5)
    recess(ic,x0+5,y0+5,x1-5,cy1-12,'ltg',rad=1)
    scr(ic,x0+8,y0+8,x1-8,cy1-15,'mtea',rad=1)
    for i in range(3): blk(ic,x0+11,y0+11+i*8,x0+15,y0+15+i*8,'mpw','ic%d'%i,gain=.3)
    blk(ic,x0+8,cy1-19,x1-8,cy1-15,'gry','task',gain=.4,tl=False)
    blk(ic,x0+9,cy1-18,x0+15,cy1-16,'grn','start',gain=.3)
    blk(ic,x0+30,y0+18,x1-16,y0+38,'gry','win',gain=.4)
    blk(ic,x0+30,y0+18,x1-16,y0+20,'navy2','wbar',gain=.3)
    gy=y0+8+(cy1-15-y0-8)//3
    for yy in (gy,gy*2-(y0+8)):
        for x in range(x0+8,x1-7):
            if ic.m[yy][x] in ('glass',): ic.px[yy][x]=R['mtea'][0]
    sheen(ic,x0+8,y0+8,x1-8,cy1-15,('glass','win'))
    for i in range(5): tiny(ic,x0+30+i*5,cy1-8,x0+32+i*5,cy1-6,'ltg','cb%d'%i)
    led(ic,x1-12,cy1-8,'grnl',2,2)
    blk(ic,x0+24,cy1+1,x1-24,cy1+4,'ltg','neck',gain=.5)
    blk(ic,x0+12,cy1+5,x1-12,y1,'gbg','base',gain=.6,rad=2)
    return ic
def fw900():
    ic,x0,y0,x1,y1=BX(86,74)
    cy1=y1-12
    blk(ic,x0,y0,x1,cy1,'nk','case',rad=2,gain=1.1,base=.5)
    recess(ic,x0+4,y0+4,x1-4,cy1-8,'alud',rad=1)
    scr(ic,x0+7,y0+7,x1-7,cy1-11,'navy2',rad=1)
    blk(ic,x0+12,y0+12,x0+40,y0+30,'sky','pic',gain=.5)
    lines(ic,x0+44,y0+13,x1-12,y0+30,'mpw','fw',pitch=3,lvl=0,lo=.4,hi=.9)
    gy=y0+7+(cy1-11-y0-7)//4
    for yy in (gy,cy1-11-(gy-y0-7)):
        for x in range(x0+7,x1-6):
            if ic.m[yy][x] in ('glass','pic','txt'): darken(ic,x,yy,1)
    sheen(ic,x0+7,y0+7,x1-7,cy1-11,('glass','pic'))
    blk(ic,x0+30,cy1-6,x1-30,cy1-3,'gun','ctl',gain=.3,tl=False)
    blk(ic,x0+14,cy1+1,x1-14,y1-3,'gun','base',gain=.6,rad=1)
    blk(ic,x0+24,cy1+3,x1-24,cy1+5,'nk','bstrip',gain=.3)
    blk(ic,x0+8,y1-2,x1-8,y1,'gun','foot',gain=.4,rad=1)
    return ic
def lcd(W,H,ph,bz,rp='blk',chin=None):
    ic,x0,y0,x1,y1=BX(W,H)
    py1=y0+ph
    blk(ic,x0,y0,x1,py1,rp,'panel',rad=1,gain=.7)
    l,t,r_,b=bz
    gx0,gy0,gx1,gy1=x0+l,y0+t,x1-r_,py1-b
    return ic,x0,y0,x1,y1,py1,(gx0,gy0,gx1,gy1)
def d2001fp():
    ic,x0,y0,x1,y1,py1,(a,b,c,d)=lcd(70,86,62,(4,4,4,8))
    scr(ic,a,b,c,d,'sky',base=.6)
    for x in range(a,c+1):
        hy=int(d-12+5*math.cos((x-a)/(c-a)*math.pi*1.1))
        for y in range(hy,d+1): P(ic,x,y,ic.q(R['mxpg'],.5+.6*ic.key(x,y),x,y,.5),'hill')
    blk(ic,a+8,b+6,a+18,b+9,'mpw','cloud',gain=.2)
    gloss(ic,a,b,c,d,14,4,1,{'glass','hill','cloud'})
    for i in range(4): P(ic,c-4-i*4,py1-3,R['nk'][1],'cbtn')
    P(ic,c-1,py1-3,R['labb'][3],'led')
    neckfoot(ic,(x0+x1)//2,py1+1,y1-5,12,46,5,'alu',rad=2)
    return ic
def d3007():
    ic,x0,y0,x1,y1,py1,(a,b,c,d)=lcd(86,70,54,(4,4,4,7))
    scr(ic,a,b,c,d,'mslt',base=.55,gain=.8)
    gloss(ic,a,b,c,d,10,6,1,{'glass'})
    gloss(ic,a,b,c,d,22,2,1,{'glass'})
    P(ic,c-1,py1-3,R['mpw'][3],'led'); P(ic,c-4,py1-3,R['gun'][3],'tb')
    cx=(x0+x1)//2
    blk(ic,cx-7,py1+1,cx+6,y1-4,'alu','neck',gain=.6)
    blk(ic,cx-3,py1+3,cx+2,py1+6,'blk','hole',gain=.2,tl=False)
    blk(ic,cx-14,y1-3,cx+13,y1-2,'alu','foot1',gain=.5)
    blk(ic,x0+10,y1-1,x1-10,y1,'alu','foot',gain=.6)
    return ic
def vg236h():
    ic,x0,y0,x1,y1,py1,(a,b,c,d)=lcd(80,72,52,(4,4,4,7))
    scr(ic,a,b,c,d,'navy2',base=.4,gain=.7)
    for i,rp in enumerate(('blu','sky','mpw')):
        for x in range(a,c+1):
            u=(x-a)/(c-a); y=int(round(d-4-u*u*(d-b-8)-i*4))
            for kk in range(2 if rp!='mpw' else 1):
                if b<=y+kk<=d: P(ic,x,y+kk,R[rp][2+kk if rp!='mpw' else 1],'sw')
    blk(ic,a+5,b+5,a+22,b+12,'blu','blk3d',gain=.5)
    gloss(ic,x0,y0,x1,py1,8,4,1,{'panel'})
    gloss(ic,a,b,c,d,18,3,1,{'glass','sw'})
    P(ic,c-3,py1-3,R['labb'][3],'led')
    cx=(x0+x1)//2
    blk(ic,cx-6,py1+1,cx+5,y1-6,'blk','neck',gain=.6)
    blk(ic,x0+15,y1-5,x1-15,y1,'blk','base',gain=.7,rad=2)
    hline(ic,x0+17,x1-17,y1-4,R['rdl'][2],'ring'); hline(ic,x0+19,x1-19,y1-3,R['rdl'][0],'ring')
    return ic
def pg278q():
    ic,x0,y0,x1,y1,py1,(a,b,c,d)=lcd(86,70,50,(3,3,3,6),'gun')
    scr(ic,a,b,c,d,'rdk',base=.4,gain=.7)
    poly(ic,[(a+30,b),(a+48,b),(a+26,d+1),(a+8,d+1)],'blk','dg1',gain=.4)
    poly(ic,[(a+56,b),(a+60,b),(a+38,d+1),(a+34,d+1)],'rdl','dg2',gain=.4)
    gloss(ic,a,b,c,d,6,3,1,{'glass'})
    blk(ic,(x0+x1)//2-3,py1-3,(x0+x1)//2+2,py1-2,'rdl','emb',gain=.2)
    cx=(x0+x1)//2
    poly(ic,[(cx-4,py1+1),(cx+4,py1+1),(cx+7,y1-5),(cx-7,y1-5)],'gun','neck')
    blk(ic,cx-21,y1-4,cx+20,y1,'gun','base',gain=.6,rad=1)
    hline(ic,cx-12,cx+11,y1-4,R['rdl'][3],'ring'); hline(ic,cx-14,cx+13,y1-3,R['rdl'][1],'ring')
    return ic
def p2715q():
    ic,x0,y0,x1,y1,py1,(a,b,c,d)=lcd(86,72,50,(3,3,3,6))
    hz=b+(d-b)*55//100
    scr(ic,a,b,c,hz,'org',base=.6,gain=.8)
    blk(ic,a,b,c,b+6,'laby','skyhi',gain=.4,tl=False)
    scr(ic,a,hz+1,c,d,'navy2',base=.5,tag='water')
    for tx in (a+18,a+56):
        blk(ic,tx,b+6,tx+3,hz+3,'gun','tow%d'%tx,gain=.3,tl=False)
    blk(ic,a,hz-3,c,hz-1,'gun','deck',gain=.3,tl=False)
    for tx in (a+18,a+56):
        for i in range(1,14):
            for s in (-1,1):
                x=tx+1+s*i*2; y=b+7+i
                if a<=x<=c and y<hz-3: P(ic,x,y,R['gun'][2],'cab')
    gloss(ic,a,b,c,d,8,3,1,{'glass','water','skyhi'})
    P(ic,c-1,py1-3,R['mpw'][2],'led')
    cx=(x0+x1)//2
    blk(ic,cx-5,py1+1,cx+5,y1-4,'alu','neck',gain=.6)
    blk(ic,cx-2,py1+4,cx+2,py1+7,'blk','hole',gain=.2,tl=False)
    blk(ic,cx-22,y1-3,cx+21,y1,'alu','foot',gain=.7,rad=1)
    return ic
def pg27uq():
    ic,x0,y0,x1,y1,py1,(a,b,c,d)=lcd(86,72,50,(3,3,3,7))
    scr(ic,a,b,c,d,'mslt',base=.35,gain=.6)
    poly(ic,[(a+44,b),(c+1,b),(c+1,b+8),(a+20,d+1),(a+6,d+1)],'org','hdr',gain=.6)
    poly(ic,[(a+52,b+14),(c+1,b+8),(c+1,b+12),(a+30,d+1),(a+24,d+1)],'rdl','hdr2',gain=.5)
    gloss(ic,a,b,c,d,6,3,1,{'glass'})
    blk(ic,(x0+x1)//2-3,py1-4,(x0+x1)//2+2,py1-2,'gun','emb',gain=.3)
    cx=(x0+x1)//2
    blk(ic,cx-4,py1+1,cx+3,y1-8,'gun','neck',gain=.6)
    poly(ic,[(cx-3,y1-9),(cx+1,y1-5),(x0+11,y1+1),(x0+8,y1-3)],'gun','legL')
    poly(ic,[(cx+3,y1-9),(cx-1,y1-5),(x1-11,y1+1),(x1-8,y1-3)],'gun','legR')
    hline(ic,cx-8,cx-4,y1,R['rdl'][2],'proj'); hline(ic,cx+4,cx+8,y1,R['rdl'][2],'proj')
    return ic
def aw3423():
    ic,x0,y0,x1,y1=BX(86,60)
    W=x1-x0
    py0,py1=y0+3,y0+40
    for x in range(x0,x1+1):
        e=min(x-x0,x1-x); k=2 if e<8 else (1 if e<22 else 0)
        for y in range(py0-k,py1+k+1): ic.put(x,y,ic.q(R['blk'],.5+.7*ic.key(x,y),x,y,.5),'panel')
    CK.bev(ic,'panel','blk',x0,y0,x1,py1+3)
    for x in range(x0+3,x1-2):
        e=min(x-x0,x1-x); k=2 if e<8 else (1 if e<22 else 0)
        for y in range(py0-k+2,py1+k-2): ic.put(x,y,ic.q(R['navy2'],.45+.6*ic.key(x,y),x,y,.5),'glass')
    blk(ic,x0+10,y0+10,x0+26,y0+20,'cyn','n1',gain=.5)
    blk(ic,x0+32,y0+8,x0+44,y0+30,'mag','n2',gain=.5)
    blk(ic,x0+50,y0+16,x0+70,y0+26,'pur','n3',gain=.5)
    blk(ic,x0+30,y0+32,x1-12,y0+35,'cyn','n4',gain=.4)
    for gx in (x0+14,x1-14):
        for y in range(py0,py1+1):
            for xx in (gx,gx+1):
                if ic.m[y][xx] in ('glass','n1','n2','n3','n4'): lighten(ic,xx,y,1)
    cx=(x0+x1)//2
    blk(ic,cx-4,py1+3,cx+3,y1-4,'wht','neck',gain=.6)
    poly(ic,[(cx-5,y1-5),(cx+5,y1-5),(cx+2,y1-1),(x0+15,y1+1),(x0+9,y1+1)],'blk','legL')
    poly(ic,[(cx-5,y1-5),(cx+5,y1-5),(x1-9,y1+1),(x1-15,y1+1),(cx-2,y1-1)],'blk','legR')
    hline(ic,cx-4,cx+3,y1-5,R['wht'][3],'ntop')
    return ic
def pg32():
    ic,x0,y0,x1,y1,py1,(a,b,c,d)=lcd(84,70,50,(2,2,2,5))
    scr(ic,a,b,c,d,'moled',base=.3,gain=.6)
    hues=['pur','mag','rdl','org','laby','grn','cyn','labb']
    n=c-a
    for x in range(a+2,c-1):
        y=int(round(b+(d-b)*.62+6*math.sin((x-a)/n*math.pi*3)))
        rp=hues[min(7,(x-a)*8//n)]
        for k in range(3): P(ic,x,y+k,R[rp][3-k],'wave')
    for yy in range(b+4,b+12,2):
        for xx in range(c-14,c-4,2): P(ic,xx,yy,R['cyn'][1] if (xx+yy)%4 else R['mag'][2],'grid')
    gloss(ic,a,b,c,d,4,7,1,{'glass'})
    gloss(ic,a,b,c,d,14,2,1,{'glass'})
    cx=(x0+x1)//2
    poly(ic,[(cx-3,py1+1),(cx+4,py1+1),(cx+7,y1-4),(cx-6,y1-4)],'gun','neck')
    poly(ic,[(x0+14,y1+1),(x0+18,y1-3),(x1-18,y1-3),(x1-14,y1+1)],'gun','base')
    hline(ic,cx-3,cx+3,y1-3,R['pur'][3],'baselt')
    return ic
SHADE={'y-adm3a':[('case','cream','tan'),('deck','cream','tan')],'y-trsvd':[('case','alu','alud',-.02)],'y-mon3':[('case','apl','tan')],
 'y-5151':[('case','gbg','ltg',.02),('lip','ltg','alud',.4)],'y-1701':[('case','mb17','mb17d')],'y-5153':[('case','putty','cast')],'y-5154':[('case','gbg','ltg',.02),('base','ltg','alud',.4)],
 'y-multisync':[('case','beige','tan')],'y-8513':[('case','wht','ltg')],'y-1084s':[('case','cream','tan')],'y-ms3d':[('case','xtiv','ltg',.0),('base','xtiv','ltg',.15),('neck','gbg','ltg',.3),('flap','gbg','ltg',.3)],
 'y-17sf':[('case','gbg','ltg')],'y-fw900':[('case','nk','alud')]}
def S():
    D={'y-adm3a':adm3a,'y-trsvd':trsvd,'y-supermod':supermod,'y-mon3':mon3,'y-5151':i5151,'y-1701':c1701,'y-5153':i5153,
     'y-5154':i5154,'y-multisync':multisync,'y-8513':i8513,'y-1084s':c1084s,'y-ms3d':ms3d,'y-17sf':s17sf,'y-fw900':fw900,
     'y-2001fp':d2001fp,'y-3007':d3007,'y-vg236h':vg236h,'y-pg278q':pg278q,'y-p2715q':p2715q,'y-pg27uq':pg27uq,'y-aw3423':aw3423,'y-pg32':pg32}
    def wrap(k,f):
        def g():
            ic=f()
            for e in SHADE.get(k,[]): shade_side(ic,e[0],e[1],e[2],*(e[3:]))
            if k in SHADE:
                gs=[(x,y) for y in range(128) for x in range(128) if ic.m[y][x]=='glass']
                if gs: glare(ic,min(p[0] for p in gs),min(p[1] for p in gs),max(p[0] for p in gs),max(p[1] for p in gs),('glass','txt','field'))
            return ic
        return g
    return {k:wrap(k,f) for k,f in D.items()}
