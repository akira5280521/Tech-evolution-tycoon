"""Hardware Batch 4: Cooling (39 icons, 1951-2024) v5 SotN specs. Straight-on only: front elevation for cabinets,
towers (fan face), fans, radiators/AIOs, cases; flat top-down for low-profile HSFs (h-clip, h-586fan, h-orb, h-cnps7000,
h-wraith), the 1U fan tray (labfan) and the cold-plate loop (dlc)."""
from coolkit import *
ORDER=['roomac','crac','freon','h-systemsaver','fluorinert','chiller','h-clip','labfan','h-586fan','fans','h-slot','h-orb',
 'h-pal8045','h-vapochill','tower','h-cnps7000','hotaisle','rdhx','h-ninja','liquid','h-212','a-h50','h-d14','freeair',
 'a-h100','a-x61','h-d15','cdu','h-tr4','h-wraith','h-drp4','a-h150','dlc','a-lf420','a-x73','h-pa120','immersion',
 'a-lf3','h-d15g2']
def roomac():
    ic=C(); body(ic,34,22,94,98,'hgr','body',rad=2)
    grilleH(ic,38,26,90,46,'alud','gun')
    body(ic,38,50,90,60,'cream','panel',gain=.4)
    disc(ic,48,55,4,'wlab','g1'); disc(ic,62,55,4,'wlab','g2'); vline(ic,48,52,55,R['blk'][1]); vline(ic,62,53,55,R['blk'][1])
    disc(ic,80,55,2,'red','lamp')
    grilleV(ic,38,64,90,92,'alud','gun')
    body(ic,32,98,96,104,'gun','plinth',gain=.4); return ic
def crac():
    ic=C(); body(ic,36,20,92,104,'gun','body',rad=1)
    grilleH(ic,40,24,88,44,'smk','blk')
    body(ic,40,48,88,100,'gun','door',gain=.5); vline(ic,64,49,99,R['blk'][0])
    body(ic,44,52,60,62,'teal','lcd',gain=.4); body(ic,44,65,60,68,'alu','btn',gain=.3)
    for y in (58,74,90): hline(ic,68,84,y,R['alud'][1])
    return ic
def freon():
    ic=C(); finsH(ic,26,22,46,96,'alu','cold',pitch=4)
    tubeV(ic,48,26,92,4,'cu'); tubeH(ic,48,80,26,4,'cu'); tubeV(ic,77,26,58,4,'cu')
    disc(ic,74,74,16,'ig','comp')
    body(ic,56,90,100,100,'gun','skid',gain=.5)
    disc(ic,92,40,6,'wlab','gauge'); vline(ic,92,36,40,R['blk'][1]); tubeV(ic,91,47,60,3,'cu')
    return ic
def systemsaver():
    ic=C(); body(ic,22,40,106,90,'apl','body',rad=3)
    body(ic,52,44,100,86,'tan','grbox',gain=.3)
    for r in (8,12,16,20): ring(ic,76,65,r,R['nbr'][0],'slot',w=2)
    disc(ic,76,65,4,'gun','hub')
    body(ic,28,48,44,58,'blk','sw1',gain=.4); body(ic,28,64,44,74,'blk','sw2',gain=.4)
    disc(ic,36,82,2,'red','led'); return ic
def fluorinert():
    ic=C(); body(ic,30,22,98,88,'wht','cab',rad=1)
    grilleH(ic,34,26,94,38,'wlab','alud'); vline(ic,64,40,86,R['alud'][0])
    body(ic,38,44,56,54,'gun','ctl',gain=.4); disc(ic,44,49,2,'lime','l1')
    body(ic,26,88,102,94,'blk','frame',gain=.6); body(ic,28,94,34,104,'blk','leg1'); body(ic,94,94,100,104,'blk','leg2')
    tubeH(ic,26,102,76,6,'sky'); body(ic,58,72,66,84,'gun','valve',gain=.4); return ic
def chiller():
    ic=C(); tubeH(ic,24,104,24,10,'ig','hdr'); tubeV(ic,28,30,98,12,'ig','p1'); tubeV(ic,80,30,98,12,'ig','p2')
    for y in (36,62): body(ic,26,y,41,y+3,'alu','fl%d'%y,gain=.3)
    ring(ic,34,50,9,R['blk'][2],'wheel',w=2); hline(ic,26,42,50,R['blk'][2]); vline(ic,34,42,58,R['blk'][2])
    body(ic,46,66,74,92,'red','pump',rad=3); disc(ic,60,79,6,'rdk','motor')
    tubeH(ic,92,104,70,8,'sky','blue'); body(ic,22,98,106,104,'conc','pad',gain=.4); return ic
def hclip():
    ic=C(); body(ic,32,32,96,96,'gf','hs',rad=2)
    for x in range(34,95):
        if x%2==0:
            for y in range(34,95): 
                if ic.m[y][x]=='hs': ic.px[y][x]=R['gf'][0]
    fan(ic,64,64,22,frame='blk',blade='gun',hub='apl',n=7,fw=3,emb='dot',embc=R['blk'][1])
    body(ic,26,60,102,66,'alu','clip',gain=.6); return ic
def labfan():
    ic=C(); body(ic,26,38,102,90,'gun','tray',rad=1)
    body(ic,20,38,26,90,'alu','earL'); body(ic,102,38,108,90,'alu','earR')
    for i,cx in enumerate((40,64,88)):
        for cy in (52,76):
            disc(ic,cx,cy,10,'blk','fh%d%d'%(cx,cy))
            for r in (4,7,10): ring(ic,cx,cy,r,R['alud'][2],'guard')
            disc(ic,cx,cy,2,'alud','gh%d%d'%(cx,cy))
    return ic
def p586():
    ic=C(); body(ic,28,28,100,100,'alu','hs',rad=1)
    for y in range(30,99):
        if y%2==0:
            for x in range(30,99):
                if ic.m[y][x]=='hs' and not (36<x<92 and 36<y<92): ic.px[y][x]=R['alu'][0]
    fan(ic,64,64,26,frame='blk',blade='gun',hub='gun',n=9,fw=2,emb='bar')
    body(ic,22,60,30,68,'gun','lugL'); body(ic,98,60,106,68,'gun','lugR'); return ic
def fans():
    ic=C(); fan(ic,64,64,36,frame='blk',blade='gun',hub='alud',n=7,fw=4,pads='gun',emb='tri',frad=6); return ic
def hslot():
    ic=C(); body(ic,22,30,106,88,'gun','cart',rad=2)
    finsH(ic,28,34,100,82,'alu','hs')
    fan(ic,46,58,16,frame='blk',blade='gun',hub='gun',n=7,fw=3,tag='a')
    fan(ic,82,58,16,frame='blk',blade='gun',hub='gun',n=7,fw=3,tag='b')
    for x in range(30,100):
        if x%2==1 and not 62<=x<=64:
            for y in (90,91,92,93): P(ic,x,y,R['gf'][1] if y<93 else R['gf'][0],'fing')
    body(ic,30,88,99,89,'pg','pcb',bev=False) if False else hline(ic,30,99,89,R['pg'][1],'pcb')
    return ic
def horb():
    ic=C(); disc(ic,64,64,40,'gf','fins')
    for y in range(24,105):
        for x in range(24,105):
            if ic.m[y][x]=='fins':
                a=math.degrees(math.atan2(y-64,x-64)); d=math.hypot(x-64,y-64)
                if int((a+d*1.6)/9)%2==0 and d>22: ic.px[y][x]=R['gf'][0]
    disc(ic,64,64,24,'cu','orbrim'); fan(ic,64,64,20,frame='gf',blade='ice',hub='red',n=7,shape='none',gap='alud',hubr=11,emb='chev',embc=R['yel'][2]); return ic
def pal8045():
    ic=C(); body(ic,30,26,98,40,'gun','fan',gain=.8,base=.6,rad=2)
    for x in (34,93): body(ic,x,29,x+1,37,'gun','sc%d'%x)
    finsV(ic,36,42,92,88,'alu'); body(ic,34,88,94,96,'cu','base',gain=.5)
    tubeV(ic,30,40,100,2,'alud','rodL'); tubeV(ic,96,40,100,2,'alud','rodR'); return ic
def vapo():
    ic=C(); body(ic,38,20,90,104,'alu','case',rad=3)
    body(ic,46,24,82,100,'gun','bezel',rad=6)
    for y in (30,36,42): body(ic,52,y,76,y+2,'blk','vent%d'%y,gain=.2)
    body(ic,50,52,78,58,'alud','bay1',gain=.4); body(ic,50,62,78,68,'alud','bay2',gain=.4)
    disc(ic,64,84,4,'alu','pwr'); disc(ic,64,92,1,'sky','led'); return ic
def towergen():
    ic=C(); tower(ic,26,102,20,88,'alu',cap='blk',capH=6,tipxs=(34,46,58,68,80,92),tiprp='nk',tipH=4,pipe='nk',pipexs=(46,56,70,80),by1=104,bx=(40,88))
    fan(ic,64,59,24,frame='blk',blade='wht',hub='blk',n=7,fw=4,emb='dia',embc=R['alu'][2]); return ic
def cnps():
    ic=C(); disc(ic,64,64,40,'pcu','fins')
    for y in range(24,105):
        for x in range(24,105):
            if ic.m[y][x]=='fins':
                a=math.degrees(math.atan2(y-64,x-64)); d=math.hypot(x-64,y-64)
                if int(a/6)%2==0 and d>24: ic.px[y][x]=R['pcu'][0]
    fan(ic,64,64,22,frame='blk',blade='blk',hub='alu',n=7,shape='round',fw=3,gap='alud',hubr=8,emb='bar',embc=R['gun'][1])
    body(ic,72,58,104,68,'alu','bar',gain=.5); return ic
def hotaisle():
    ic=C(); body(ic,20,24,108,34,'smk','roof',gain=.5)
    perf(ic,22,36,50,98,'gun','blk','rL'); perf(ic,78,36,106,98,'gun','blk','rR')
    body(ic,52,36,76,98,'smk','door',gain=.4)
    for y in range(40,95):
        for x in range(55,74):
            if (x+y)%2==0 or y>70: P(ic,x,y,R['rdk'][1 if (x+y)%2 else 2],'hot')
    vline(ic,64,38,97,R['alu'][2],'seam'); body(ic,20,98,108,104,'conc','floor',gain=.4); return ic
def rdhx():
    ic=C(); body(ic,34,20,94,98,'gun','rack',rad=1)
    perf(ic,40,26,88,92,'alud','blk','mesh')
    for x in (52,64,76): vline(ic,x,27,91,R['gun'][0],'coil')
    tubeV(ic,48,98,106,5,'sky','hb'); tubeV(ic,76,98,106,5,'red','hr'); return ic
def ninja():
    ic=C(); tower(ic,24,104,20,92,'alu',tipxs=(32,40,86,94),tiprp='nk',tipH=5,pipe='nk',pipexs=(54,72),by1=104,bx=(48,80))
    fan(ic,64,60,26,frame='smk',blade='gun',hub='smk',n=7,fw=4,emb='dot',embc=R['alu'][2])
    tubeV(ic,30,34,86,2,'alud','clipL'); tubeV(ic,96,34,86,2,'alud','clipR'); return ic
def aio(ic,nf,s,radrp,fk,y0=24,tubes='blk',pump=None,px=None,py=None,tx=None):
    W=nf*s+10; x0=64-W//2; x1=x0+W-1
    body(ic,x0,y0,x1,y0+s+3,radrp,'rad',rad=1)
    for i in range(nf):
        fan(ic,x0+4+i*s+s//2,y0+2+s//2,s//2-4,fw=3,tag='f%d'%i,**fk)
    return x0,x1,y0+s+3
def liquid():
    ic=C(); x0,x1,yb=aio(ic,3,26,'wht',dict(frame='wht',blade='ice',hub='wht',n=7,rgb=['mag','yel','lime','cyn','pur','red'],frad=2),y0=26)
    tubeV(ic,80,yb+1,72,4,'wht','t1'); tubeV(ic,88,yb+1,72,4,'wht','t2')
    body(ic,56,70,96,102,'wht','pump',rad=3); body(ic,60,74,92,98,'pdk','lcd',gain=.4)
    hue_ring(ic,76,86,8,10,['mag','cyn','yel','pur']); body(ic,72,82,80,90,'cyn','scr',gain=.3); return ic
def h212():
    ic=C(); tower(ic,36,92,20,90,'gun',cap='blk',capH=5,tipxs=(44,56,68,80),tiprp='cu',tipH=4,pipe='cu',pipexs=(50,58,68,76),by1=104,bx=(46,82))
    fan(ic,64,60,22,frame='blk',blade='pur',hub='blk',n=9,fw=3,rgb=['mag','pur','cyn','pur']); return ic
def h50():
    ic=C(); x0,x1,yb=aio(ic,1,50,'blk',dict(frame='blk',blade='gun',hub='blk',n=7,emb='sail',embc=R['alu'][2]),y0=22)
    tubeV(ic,62,yb+1,88,5,'blk','t1'); ribs(ic,'t1','blk'); tubeH(ic,62,74,84,5,'blk','t2')
    disc(ic,88,86,16,'blk','pump'); ring(ic,88,86,12,R['alu'][2],'pr',w=2); emblem(ic,88,86,R['alu'][3],'sail'); return ic
def d14():
    ic=C(); tower(ic,24,104,20,90,'alu',tipxs=(30,40,50,76,86,96),tiprp='nk',tipH=5,pipe='nk',pipexs=(50,58,70,78),by1=104,bx=(44,86))
    fan(ic,64,58,22,frame='nbg',blade='nbr',hub='nbg',n=7,fw=4,pads='nbr',emb='dot',embc=R['nbr'][1]); return ic
def freeair():
    ic=C(); body(ic,22,44,106,92,'ig','unit',rad=1)
    for x0 in (26,54,82): grilleH(ic,x0,50,x0+20,86,'igd','igd')
    body(ic,30,32,56,44,'alu','fan1',gain=.5); body(ic,72,32,98,44,'alu','fan2',gain=.5)
    body(ic,20,92,108,100,'conc','skid',gain=.4); return ic
def h100():
    ic=C(); x0,x1,yb=aio(ic,2,38,'blk',dict(frame='blk',blade='alud',hub='blk',n=7,emb='sail',embc=R['alu'][2]),y0=22)
    tubeV(ic,92,yb+1,84,5,'blk','t1'); ribs(ic,'t1','blk'); tubeH(ic,74,92,80,5,'blk','t2')
    body(ic,44,72,72,100,'blk','pump',rad=5); ring(ic,58,86,10,R['alu'][2],'pr',w=2); emblem(ic,58,86,R['alu'][3],'sail'); return ic
def x61():
    ic=C(); x0,x1,yb=aio(ic,2,40,'blk',dict(frame='blk',blade='wht',hub='blk',n=7,emb='dot',embc=R['wht'][2]),y0=20)
    tubeV(ic,30,yb+1,90,5,'blk','t1'); ribs(ic,'t1','blk'); tubeH(ic,30,52,88,5,'blk','t2')
    disc(ic,72,88,15,'blk','pump'); ring(ic,72,88,13,lambda x,y,a:R['sky'][3] if (x+y)%2 else R['sky'][1],'blue',w=3); return ic
def d15():
    ic=C(); tower(ic,22,106,20,88,'alu',tipxs=(28,38,48,80,90,100),tiprp='nk',tipH=4,pipe='nk',pipexs=(48,56,72,80),by1=104,bx=(42,88))
    fan(ic,64,58,30,frame='nbg',blade='nbr',hub='nbg',n=7,shape='round',fw=3,emb='dot',embc=R['nbr'][1])
    for cx,cy in ((32,26),(92,26),(32,88),(92,88)): body(ic,cx-3,cy-3,cx+3,cy+3,'nbr','pad%d%d'%(cx,cy),gain=.3)
    return ic
def cdu():
    ic=C(); body(ic,36,20,92,104,'gun','cab',rad=1)
    body(ic,42,26,86,40,'wht','disp',gain=.4); body(ic,48,30,64,36,'teal','scr',gain=.3)
    body(ic,42,46,86,78,'pdk','win',gain=.5)
    disc(ic,54,62,9,'sky','pumpA'); disc(ic,76,62,9,'sky','pumpB')
    disc(ic,54,62,3,'alu','ha'); disc(ic,76,62,3,'alu','hb')
    grilleH(ic,42,84,86,100,'blk','gun'); return ic
def tr4():
    ic=C(); tower(ic,32,96,20,84,'alu',tipxs=(38,48,58,70,80,90),tiprp='nk',tipH=4)
    fan(ic,64,56,26,frame='nbg',blade='nbr',hub='nbg',n=7,shape='round',fw=3,emb='dot',embc=R['nbr'][1])
    pipesV(ic,(44,52,74,82),85,92,'nk'); body(ic,26,92,102,104,'cu','plate',gain=.6); return ic
def wraith():
    ic=C(); body(ic,24,24,104,104,'gun','shroud',rad=10)
    fan(ic,64,64,30,frame='gun',blade='smk',hub='blk',n=9,shape='none',rgb=['mag','red','org','yel','lime','cyn','sky','pur'],emb='tri',embc=R['red'][3])
    return ic
def drp4():
    ic=C(); tower(ic,26,102,20,90,'gun',cap='blk',capH=10,tipxs=(),pipe='nk',pipexs=(50,58,70,78),by1=104,bx=(44,86))
    hline(ic,30,98,25,R['alud'][3],'acc2')
    fan(ic,64,60,22,frame='blk',blade='blk',hub='gun',n=7,fw=3,gap='pdk',emb='dia',embc=R['alu'][1]); return ic
def h150():
    ic=C(); x0,x1,yb=aio(ic,3,26,'blk',dict(frame='blk',blade='gun',hub='blk',n=7,emb='sail',embc=R['alu'][2]),y0=24)
    tubeV(ic,94,yb+1,84,4,'blk','t1'); ribs(ic,'t1','blk'); tubeH(ic,74,94,80,4,'blk','t2')
    body(ic,46,64,74,96,'blk','pump',rad=4); hue_ring(ic,60,80,9,12,['mag','cyn','yel','lime','pur','red']); disc(ic,60,80,8,'gun','cap'); emblem(ic,60,80,R['alu'][3],'sail'); return ic
def dlc():
    ic=C(); body(ic,28,24,100,40,'blk','man',rad=2); body(ic,40,28,88,36,'gun','lbl',gain=.4)
    for x in (36,44): tubeV(ic,x,41,74,4,'wht','tL%d'%x)
    for x in (84,92): tubeV(ic,x,41,74,4,'wht','tR%d'%x)
    for cx in (30,78):
        body(ic,cx,74,cx+22,98,'cu','cp%d'%cx,gain=.7); body(ic,cx-3,82,cx+25,88,'blk','br%d'%cx,gain=.4)
    return ic
def lf420():
    ic=C(); x0,x1,yb=aio(ic,3,28,'gun',dict(frame='blk',blade='alud',hub='gun',n=9,emb='tri',embc=R['alu'][2]),y0=22)
    tubeV(ic,28,yb+1,86,6,'blk','t1'); ribs(ic,'t1','blk'); tubeH(ic,28,52,84,6,'blk','t2')
    body(ic,54,64,92,102,'blk','pump',rad=2); fan(ic,73,83,11,frame='blk',blade='gun',hub='blk',n=7,fw=2,tag='vf'); return ic
def x73():
    ic=C(); x0,x1,yb=aio(ic,3,26,'blk',dict(frame='blk',blade='gun',hub='blk',n=7,rgb=['mag','pur','cyn','lime','yel','org']),y0=24)
    tubeV(ic,92,yb+1,84,4,'blk','t1'); ribs(ic,'t1','blk'); tubeH(ic,74,92,80,4,'blk','t2')
    disc(ic,58,82,16,'blk','pump'); hue_ring(ic,58,82,12,15,['cyn','pur','mag','org','yel','lime']); disc(ic,58,82,7,'pur','mir'); ring(ic,58,82,5,R['mag'][3],'m2'); return ic
def pa120():
    ic=C(); tower(ic,26,102,20,88,'alu',tipxs=(32,42,52,74,84,94),tiprp='nk',tipH=5,pipe='nk',pipexs=(48,56,72,80),by1=104,bx=(42,88))
    fan(ic,64,58,24,frame='blk',blade='blk',hub='gun',n=9,fw=4,pads='gun',emb='dia',embc=R['alu'][2]); return ic
def immersion():
    ic=C()
    for x in (24,100): body(ic,x,20,x+4,58,'yel','post%d'%x,gain=.5)
    body(ic,24,20,104,25,'yel','beam',gain=.5)
    for i,x in enumerate(range(34,94,10)): body(ic,x,34,x+7,58,'alu','sled%d'%i,gain=.5); P(ic,x+3,38,R['sky'][3],'led')
    body(ic,22,56,106,62,'teal','fluid',gain=.4)
    body(ic,22,62,106,100,'gun','tank',rad=1); body(ic,28,70,100,92,'blk','panel',gain=.4)
    for x in (40,64,88): vline(ic,x,70,92,R['gun'][2],'seam')
    return ic
def lf3():
    ic=C(); x0,x1,yb=aio(ic,3,26,'blk',dict(frame='blk',blade='gun',hub='pdk',n=9,hubr=6),y0=24)
    for i in range(3):
        cx=x0+4+i*26+13; hue_ring(ic,cx,24+2+13,3,6,['mag','cyn','yel','lime','pur','red'],a0=i*60)
    tubeV(ic,94,yb+1,84,4,'blk','t1'); ribs(ic,'t1','blk'); tubeH(ic,76,94,80,4,'blk','t2')
    disc(ic,60,82,15,'blk','pump'); hue_ring(ic,60,82,10,13,['red','mag','pur','cyn','lime','yel']); disc(ic,60,82,7,'gun','pc'); return ic
def d15g2():
    ic=C(); tower(ic,22,106,20,88,'gun',cap='blk',capH=6,tipxs=(),pipe='blk',pipexs=(48,56,72,80),by1=104,bx=(42,88))
    fan(ic,64,60,30,frame='blk',blade='alud',hub='blk',n=7,shape='round',fw=3,emb='dot',embc=R['gun'][3])
    for cx,cy in ((32,30),(96,30),(32,90),(96,90)): body(ic,cx-3,cy-3,cx+3,cy+3,'blk','pad%d%d'%(cx,cy),gain=.3)
    return ic
def S():
    return {'roomac':roomac,'crac':crac,'freon':freon,'h-systemsaver':systemsaver,'fluorinert':fluorinert,'chiller':chiller,
     'h-clip':hclip,'labfan':labfan,'h-586fan':p586,'fans':fans,'h-slot':hslot,'h-orb':horb,'h-pal8045':pal8045,
     'h-vapochill':vapo,'tower':towergen,'h-cnps7000':cnps,'hotaisle':hotaisle,'rdhx':rdhx,'h-ninja':ninja,'liquid':liquid,
     'h-212':h212,'a-h50':h50,'h-d14':d14,'freeair':freeair,'a-h100':h100,'a-x61':x61,'h-d15':d15,'cdu':cdu,'h-tr4':tr4,
     'h-wraith':wraith,'h-drp4':drp4,'a-h150':h150,'dlc':dlc,'a-lf420':lf420,'a-x73':x73,'h-pa120':pa120,
     'immersion':immersion,'a-lf3':lf3,'h-d15g2':d15g2}
