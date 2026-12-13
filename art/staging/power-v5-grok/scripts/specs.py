"""Hardware Batch 5: Power (24 icons, 1951-2024) v5 SotN specs. Straight-on only.
Front elevation: mgset, ups, generator, smartups. PC PSUs: the fan face straight-on (rear fan face for 1983-2002
XT/AT/ATX; bottom fan face in plan for 2004+ ATX/SFX, cable end right). Proportions ~true ratio."""
from powerkit import *
ORDER=['mgset','ups','p-xt130','psuAT','p-at150','generator','p-at230','smartups','p-atx250','psu400','p-atx12v',
 'p-atx400','p-500','p-750','psu750','p-1000','psu1200','p-sfx450','p-1200','psu1600','p-sf750','p-atx3','p-sf1000','p-1600']
def mgset():
    ic=C(); body(ic,22,90,106,100,'conc','plinth',gain=.5)
    body(ic,24,84,104,90,'gun','bed',gain=.5)
    # motor (left drum) + generator (right drum), ribbed, end bells
    for (a,b,t) in ((26,60,'m'),(68,98,'g')):
        body(ic,a,48,b,84,'hgr','dr'+t,rad=5,gain=.8)
        for x in range(a+4,b-3,4):
            for y in range(52,81): 
                if ic.m[y][x]=='dr'+t: ic.px[y][x]=R['hgr'][0]
        body(ic,a+6,40,b-6,48,'gun','tb'+t,gain=.5)
    body(ic,60,62,68,70,'nk','shaft',gain=.5)
    body(ic,98,58,106,76,'gun','exc',rad=2)
    body(ic,34,30,52,40,'cu','box',gain=.5); body(ic,76,32,90,40,'cu','box2',gain=.5)
    return ic
def ups():
    ic=C(); body(ic,22,22,58,104,'beige','cab',rad=1)
    body(ic,28,30,52,40,'teal','disp',gain=.4)
    for i in range(3):
        for j in range(3): body(ic,30+j*7,46+i*5,34+j*7,49+i*5,'gun','k%d%d'%(i,j),gain=.3)
    disc(ic,47,66,3,'laby','warn')
    grilleH(ic,28,74,52,98,'beige','gun')
    body(ic,60,22,106,104,'alud','rack',gain=.6)
    for i,y in enumerate((26,52,78)):
        body(ic,62,y+18,104,y+21,'alu','sh%d'%i,gain=.4)
        for x in (63,77,91):
            body(ic,x,y+4,x+12,y+17,'gun','bat%d%d'%(i,x),gain=.7)
            ic.put(x+2,y+3,R['red'][2],'term'); ic.put(x+3,y+3,R['red'][2],'term')
            ic.put(x+9,y+3,R['blk'][3],'term'); ic.put(x+10,y+3,R['blk'][3],'term')
    return ic
def xt130():
    ic=C(); rear_psu(ic,22,34,98,94,'zinc')
    stamp_grille(ic,46,64,22,'zinc')
    iec(ic,76,44); iec(ic,76,58,False)
    for x in range(74,94,3): vline(ic,x,74,88,R['zinc'][0])
    body(ic,99,44,106,62,'red','paddle',gain=.6); body(ic,99,62,104,66,'blk','pbase',gain=.3)
    return ic
def at_face(ic,rp,grille='stamp',paddle='red',x0=22,y0=30,x1=98,y1=96):
    rear_psu(ic,x0,y0,x1,y1,rp)
    cx=x0+26; cy=(y0+y1)//2
    if grille=='stamp': stamp_grille(ic,cx,cy,22,rp)
    else: psu_fan(ic,cx,cy,22,'wire',rp,'gun','gun','alu')
    iec(ic,x1-22,y0+8); iec(ic,x1-22,y0+22,False)
    return cx,cy
def psuAT():
    ic=C(); body(ic,20,92,108,100,'gun','sled',gain=.6)
    body(ic,20,70,24,92,'gun','earL'); body(ic,104,70,108,92,'gun','earR')
    screw(ic,21,74); screw(ic,105,74)
    at_face(ic,'alu',y0=26,y1=90,x0=28,x1=96)
    for x in range(74,92,3): vline(ic,x,64,84,R['alu'][0])
    body(ic,97,34,104,58,'red','paddle',gain=.6); return ic
def at150():
    ic=C(); at_face(ic,'alu')
    body(ic,74,70,94,90,'laby','label',gain=.4)
    for y in (75,80,85): hline(ic,77,91,y,R['laby'][0])
    body(ic,99,36,106,56,'red','paddle',gain=.6); body(ic,99,56,104,62,'blk','pbase',gain=.3); return ic
def generator():
    ic=C(); body(ic,20,92,108,100,'blk','skid',gain=.9,base=.6)
    body(ic,22,40,40,92,'gun','rad',gain=.8)
    grilleH(ic,24,44,38,88,'gun','blk',pitch=2)
    body(ic,40,48,78,92,'cat','eng',gain=.8)
    for x in (44,52,60,68): body(ic,x,40,x+6,48,'cat','vc%d'%x,gain=.5)
    body(ic,78,52,106,92,'cat','alt',rad=2,gain=.8)
    body(ic,84,58,100,72,'gun','panel',gain=.5); disc(ic,89,65,2,'lime','l1'); disc(ic,95,65,2,'red','l2')
    tubeV(ic,64,22,40,5,'gun','stack'); body(ic,62,22,70,25,'gun','cap',gain=.4)
    return ic
def at230():
    ic=C(); at_face(ic,'alud','wire')
    slider(ic,80,66); 
    for y in range(78,92,3): hline(ic,74,94,y,R['alud'][0])
    body(ic,99,40,105,58,'blk','paddle',gain=.6); return ic
def smartups():
    ic=C(); body(ic,34,20,94,104,'gry','tower',rad=2,gain=.8)
    body(ic,40,26,88,84,'smk','bezel',rad=1,gain=.7)
    for i,y in enumerate(range(32,62,6)):
        body(ic,46,y,49,y+2,'lime' if i<3 else 'org','led%d'%i,gain=.2)
    body(ic,56,32,82,56,'gry','pnl',gain=.4)
    rocker(ic,46,66,'gun',6,8)
    body(ic,40,88,88,100,'red','logo',gain=.5)
    for x in range(48,82,6): hline(ic,x,x+3,94,R['red'][0])
    return ic
def atx_rear(ic,rp,grille,x0=22,x1=106,y0=40,y1=88):
    rear_psu(ic,x0,y0,x1,y1,rp); cy=(y0+y1)//2
    return cy
def atx250():
    ic=C(); cy=atx_rear(ic,'alu','stamp'); stamp_grille(ic,44,cy,20,'alu')
    iec(ic,74,48); slider(ic,90,50)
    for x in range(74,102,3): vline(ic,x,64,82,R['alu'][0])
    return ic
def psu400():
    ic=C(); cy=atx_rear(ic,'tan','wire')
    psu_fan(ic,36,cy,12,'wire','tan','gun','gun','alu'); psu_fan(ic,62,cy,12,'wire','tan','gun','gun','alu')
    iec(ic,82,46); rocker(ic,86,62,'grn',6,9)
    return ic
def atx12v():
    ic=C(); cy=atx_rear(ic,'nk','wire'); psu_fan(ic,44,cy,20,'wire','nk','gun','gun','alu')
    iec(ic,72,46); rocker(ic,86,46); slider(ic,94,46)
    perf(ic,72,62,102,84,'nk','pdk')
    return ic
def atx400():
    ic=C(); cy=atx_rear(ic,'gun','hex')
    perf(ic,24,42,104,86,'gun','pdk')
    psu_fan(ic,44,cy,20,'wire','gun','navy2','sky','alu')
    iec(ic,78,46); rocker(ic,94,46,'blk')
    return ic
def p500():
    ic=C(); x0,y0,x1,y1=top_psu(ic,62,rp='gun',ro=22,grille='wire',grp='alu',badge_rp=None,extra=20,fanx=64-41+26)
    bundle(ic,x1+1,x1+22,58,8,'blk','wlab',7,14); stripe(ic,x1-11,y0+5,x1-4,y0+40,'wlab'); return ic
def p750():
    ic=C(); x0,y0,x1,y1=top_psu(ic,70,rp='blk',ro=25,grille='wire',grp='gun',badge_rp='gf',extra=12,base=.6,gain=1.1)
    bundle(ic,x1+1,x1+14,48,5,'blk','blk',5,10); bundle(ic,x1+1,x1+12,70,4,'blk','blk',5,8); stripe(ic,x1-9,y0+15,x1-5,y1-6,'gf'); return ic
def psu750():
    ic=C(); x0,y0,x1,y1=top_psu(ic,70,rp='nk',ro=24,grille='stamp',grp='nk',badge_rp='gf',extra=14)
    for i,rp in enumerate(('laby','red','blk','laby','blk')): tubeH(ic,x1+1,x1+9,50+i*3,2,rp,'w%d'%i)
    body(ic,x1+10,48,x1+15,66,'wlab','mlx',gain=.3); stripe(ic,x0+4,y1-9,x1-4,y1-5,'alud'); return ic
def p1000():
    ic=C(); x0,y0,x1,y1=top_psu(ic,75,rp='blk',ro=26,grille='hex',grp='smk',badge_rp='plat',base=.6,gain=1.1)
    body(ic,x0+4,y1-9,x1-4,y1-5,'smk','stripe',gain=.4); return ic
def psu1200():
    ic=C(); x0,y0,x1,y1=top_psu(ic,82,rp='blk',ro=27,grille='wire',grp='gun',blade='rdk',hub='red',badge_rp='plat',base=.6,gain=1.1)
    stripe(ic,x0+4,y0+4,x1-14,y0+9,'red'); return ic
def sfx450():
    ic=C(); x0,y0,x1,y1=top_psu(ic,48,H=60,rp='alu',ro=19,grille='wire',grp='nk',badge_rp=None,extra=18,fanx=None)
    bundle(ic,x1+1,x1+19,58,8,'blk','wlab',7,14); stripe(ic,x0+4,y1-9,x1-4,y1-4,'cu'); return ic
def p1200():
    ic=C(); x0,y0,x1,y1=top_psu(ic,75,rp='blk',ro=26,grille='slot',grp='gun',badge_rp='tit',base=.6,gain=1.1)
    stripe(ic,x0+4,y0+4,x1-14,y0+9,'alu'); return ic
def psu1600():
    ic=C(); x0,y0,x1,y1=top_psu(ic,86,rp='gun',ro=28,grille='hex',grp='alu',badge_rp='tit')
    return ic
def sf750():
    ic=C(); x0,y0,x1,y1=top_psu(ic,48,H=60,rp='blk',ro=20,grille='hex',grp='gun',badge_rp=None,base=.6,gain=1.1,fdy=4)
    stripe(ic,x0+4,y0+3,x1-4,y0+10,'plat'); return ic
def atx3():
    ic=C(); x0,y0,x1,y1=top_psu(ic,70,rp='blk',ro=25,grille='hex',grp='smk',badge_rp='gf',extra=16,base=.6,gain=1.1)
    cable16(ic,x1+1,x1+17,62); stripe(ic,x0+4,y1-9,x1-14,y1-5,'smk'); return ic
def sf1000():
    ic=C(); x0,y0,x1,y1=top_psu(ic,48,H=60,rp='blk',ro=20,grille='hex',grp='smk',badge_rp=None,extra=18,base=.6,gain=1.1,fdy=4)
    stripe(ic,x0+4,y0+3,x1-4,y0+9,'tit'); cable16(ic,x1+1,x1+18,62); return ic
def p1600():
    ic=C(); x0,y0,x1,y1=top_psu(ic,86,rp='blk',ro=28,grille='wire',grp='gun',badge_rp='plat',yc=58,base=.6,gain=1.1)
    tubeV(ic,x1-6,y1+1,y1+8,3,'blk','c16v'); tubeH(ic,x0+12,x1-4,y1+6,3,'blk','c16h')
    body(ic,x0+3,y1+3,x0+11,y1+10,'blk','p16',gain=.5,base=.55)
    for xx in range(x0+5,x0+11,2): ic.put(xx,y1+5,R['gf'][2],'pin16'); ic.put(xx,y1+7,R['gf'][1],'pin16')
    return ic
FN={'mgset':mgset,'ups':ups,'p-xt130':xt130,'psuAT':psuAT,'p-at150':at150,'generator':generator,'p-at230':at230,
 'smartups':smartups,'p-atx250':atx250,'psu400':psu400,'p-atx12v':atx12v,'p-atx400':atx400,'p-500':p500,'p-750':p750,
 'psu750':psu750,'p-1000':p1000,'psu1200':psu1200,'p-sfx450':sfx450,'p-1200':p1200,'psu1600':psu1600,'p-sf750':sf750,
 'p-atx3':atx3,'p-sf1000':sf1000,'p-1600':p1600}
def S(): return FN
