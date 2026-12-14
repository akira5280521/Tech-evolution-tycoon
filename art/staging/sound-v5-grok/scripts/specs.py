"""Hardware Batch 6: Sound (33 icons, Jun 1981 - Jun 2019) v5 SotN specs. Straight-on only."""
from soundkit import *
from storagekit import C
ORDER=['s-typetalk','s-echo2','s-mockingboard','s-covox','s-mt32','s-adlib','s-cms','s-lapc','s-sb','s-dss','s-sbpro',
 's-pas','s-sc55','s-sb16','s-gus','s-awe32','s-soundscape','s-tropez','s-awe64','s-vortex','s-audiopci','s-vortex2',
 's-mx300','s-live','s-audigy','s-audigy2','s-xfi','s-xmeridian','s-stx','s-z','s-zxr','s-ae5','s-ae7']
ISA8=[(.55,.93)]; ISA16=[(.52,.93),(.2,.48)]
def PCI(Lmm): return [(42/Lmm,52/Lmm),(55/Lmm,(55+66)/Lmm)]
def PCIE(Lmm): return [(15/Lmm,26/Lmm),(28/Lmm,40/Lmm)]
# ---------- external boxes ----------
def typetalk():
    ic=C(); body(ic,20,44,108,82,'ivory','case',rad=2,gain=.8)
    body(ic,22,82,30,86,'gun','ft1',gain=.3); body(ic,98,82,106,86,'gun','ft2',gain=.3)
    for x in range(22,107): ic.px[48][x]=R['ivory'][0]
    body(ic,26,56,33,63,'blk','sw',gain=.4); disc(ic,44,60,4,'blk','din')
    for xx,yy in ((43,59),(45,59),(44,61)): ic.put(xx,yy,R['nk'][3],'dinp')
    body(ic,54,55,82,66,'nk','db25sh',gain=.5); body(ic,56,57,80,64,'gun','db25',gain=.3)
    for x in range(58,79,2): ic.put(x,59,R['gf'][2],'p'); ic.put(x+1,62,R['gf'][1],'p')
    body(ic,86,57,96,63,'blk','baud',gain=.3); disc(ic,102,60,3,'blk','spk'); ic.put(102,60,R['pdk'][0],'h')
    return ic
def covox():
    ic=C(); body(ic,24,34,40,96,'nk','dbsh',gain=.8,rad=2)
    body(ic,28,40,36,90,'gun','dbin',gain=.4)
    for y in range(42,89,3): ic.put(31,y,R['gf'][3],'p'); ic.put(33,y+1,R['gf'][1],'p')
    body(ic,40,38,98,92,'ivory','pcb',gain=.8)
    for i in range(8):
        y=44+i*5; body(ic,48,y,78,y+2,'labb','res%d'%i,gain=.3)
        ic.put(46,y+1,R['nk'][2],'ld'); ic.put(80,y+1,R['nk'][2],'ld')
    body(ic,84,44,94,58,'red','dip',gain=.5)
    for y in range(46,57,3): ic.put(88,y,HI['red'][1],'sw'); ic.put(89,y,HI['red'][1],'sw')
    body(ic,82,70,104,86,'blk','jack',gain=.5); disc(ic,93,78,3,'gun','jh')
    return ic
def mt32():
    ic=C(); body(ic,20,48,108,80,'gun','case',rad=1,gain=.9)
    body(ic,20,80,108,82,'blk','skirt',gain=.3)
    body(ic,24,54,58,68,'blk','bez',gain=.4); body(ic,27,57,55,65,'lcd','lcd',gain=.6)
    for r_ in range(2):
        for c_ in range(3): body(ic,64+c_*7,56+r_*7,68+c_*7,60+r_*7,'blk','b%d%d'%(r_,c_),gain=.3)
    for r_ in range(2): body(ic,86,56+r_*7,94,60+r_*7,'blk','c%d'%r_,gain=.3)
    disc(ic,101,65,5,'blk','knob'); ic.put(99,62,HI['blk'][1],'kh')
    return ic
def dss():
    ic=C(); body(ic,24,30,72,96,'ivory','box',rad=3,gain=.8)
    disc(ic,48,58,17,'gun','grille')
    for y in range(43,74,3):
        for x in range(33,64):
            if (x-48)**2+(y-58)**2<15*15: ic.put(x,y,R['pdk'][1],'slot')
    body(ic,32,82,64,90,'gry','lbl',gain=.4); disc(ic,66,86,1,'grn','led')
    tubeH(ic,73,84,78,2,'gun','cable'); tubeV(ic,84,60,80,2,'gun','cable2')
    body(ic,80,42,104,62,'gry','dongle',gain=.7,rad=1); body(ic,84,46,100,58,'nk','dsh',gain=.4)
    for x in range(86,99,2): ic.put(x,50,R['gun'][0],'p'); ic.put(x+1,54,R['gun'][0],'p')
    return ic
def sc55():
    ic=C(); body(ic,20,50,108,80,'blk','case',rad=1,gain=1.0,base=.6)
    for x in range(21,108): ic.px[52][x]=HI['blk'][0]
    body(ic,24,56,38,76,'gun','lp',gain=.4); disc(ic,31,61,3,'blk','din'); disc(ic,34,71,2,'blk','vol')
    body(ic,42,56,76,72,'lcdg','lcd',gain=.6)
    for x in range(46,72,3): ic.put(x,60,R['org'][2],'seg'); ic.put(x,66,R['org'][1],'seg')
    body(ic,42,74,76,76,'red','band',gain=.3)
    for r_ in range(4):
        for c_ in range(2): body(ic,82+c_*12,56+r_*5,91+c_*12,58+r_*5,'gry','k%d%d'%(r_,c_),gain=.3)
    return ic
# ---------- Apple II cards ----------
def echo2():
    ic,g=card(64,34,'pcbF',br=None); fingers(ic,[(.52,.86)])
    chip(ic,.06,.14,.5,.5,'blk','tb'); chip(ic,.56,.14,.74,.5); dips(ic,.06,.62,.46,.84,3); blk(ic,.78,.14,.96,.4,'laby','lbl',gain=.3)
    hdrU(ic,.78,.56,.96,.84)
    return ic
def mockingboard():
    ic,g=card(80,30,'pcbG',br=None); fingers(ic,[(.6,.9)])
    chip(ic,.08,.18,.36,.56,'blk','tb'); chip(ic,.42,.18,.7,.56,'blk','tb')
    blk(ic,.76,.12,.86,.5,'org','capo',rad=1); blk(ic,.88,.12,.96,.5,'org','capo2',rad=1)
    dips(ic,.1,.66,.5,.84,3); caps(ic,[(.6,.76)],'labb')
    return ic
# ---------- ISA (bracket right) ----------
def adlib():
    ic,g=card(68,46,'pcbF'); fingers(ic,ISA8); bracket(ic)
    blk(ic,.05,.12,.2,.38,'wlab','logo',gain=.3)
    chip(ic,.26,.1,.66,.34); chip(ic,.48,.46,.76,.66); dips(ic,.04,.46,.42,.64,3); dips(ic,.04,.74,.5,.88,4)
    pot(ic,.84,.24,5,'labb'); jacks(ic,['blk','blk'],.48,.84,6); caps(ic,[(.66,.82),(.74,.82)])
    return ic
def cms():
    ic,g=card(70,46,'pcbL'); fingers(ic,ISA8); bracket(ic)
    chip(ic,.24,.12,.4,.62,'blk','lr'); dips(ic,.04,.14,.18,.86,6,vert=True)
    chip(ic,.48,.12,.66,.3); chip(ic,.48,.42,.66,.6)
    disc(ic,g.X(.82),g.Y(.28),6,'blk','buzz'); ring(ic,g.X(.82),g.Y(.28),3,R['gun'][2],'bz')
    jacks(ic,['blk','blk'],.5,.86,6); caps(ic,[(.56,.8),(.66,.8),(.74,.72)],'labb')
    return ic
def lapc():
    ic,g=card(86,31,'pcbF'); fingers(ic,ISA16); bracket(ic)
    chip(ic,.06,.14,.2,.62,'blk','q'); chip(ic,.3,.16,.44,.62,'blk','q'); dips(ic,.5,.14,.74,.4,3)
    dips(ic,.24,.72,.66,.86,5); xtal(ic,.48,.5,.56,.62); db15(ic,.12,.7,'blk',6)
    hdrU(ic,.76,.14,.86,.62)
    return ic
def sb():
    ic,g=card(80,43,'pcbG'); fingers(ic,[(.52,.92)]); bracket(ic)
    blk(ic,.06,.06,.26,.16,'wlab','silk',gain=.2)
    dips(ic,.04,.24,.3,.4,3); dips(ic,.04,.54,.3,.7,3); chip(ic,.34,.08,.56,.22,'blk','tb')
    chip(ic,.38,.42,.6,.56); dips(ic,.34,.72,.6,.84,3)
    disc(ic,g.X(.83),g.Y(.2),5,'blk','pot'); db15(ic,.38,.92,'blk',6); caps(ic,[(.68,.36),(.72,.5),(.66,.62)],'labb')
    return ic
def sbpro():
    ic,g=card(84,38,'pcbE'); fingers(ic,[(.55,.93),(.3,.42)]); bracket(ic)
    dips(ic,.04,.14,.36,.3,4); dips(ic,.04,.5,.3,.66,3); chip(ic,.4,.14,.56,.42,'blk','q')
    chip(ic,.62,.14,.74,.34); chip(ic,.36,.6,.52,.76); hdrU(ic,.02,.76,.2,.92)
    jacks(ic,['blk','blk','blk'],.06,.42,6); db15(ic,.48,.94,'blk',6); caps(ic,[(.66,.6),(.74,.62)])
    return ic
def pas():
    ic,g=card(78,46,'pcbB'); fingers(ic,ISA16); bracket(ic)
    hdrU(ic,.0,.08,.07,.6); chip(ic,.12,.36,.34,.7,'blk','q'); chip(ic,.42,.36,.64,.7,'blk','q')
    dips(ic,.1,.1,.4,.24,3); dips(ic,.46,.1,.7,.24,2); jacks(ic,['blk','blk','blk','blk'],.06,.5,6)
    db15(ic,.56,.96,'blk',6); caps(ic,[(.74,.4),(.78,.6),(.7,.8)],'cu')
    return ic
def sb16():
    ic,g=card(82,46,'pcbG'); fingers(ic,ISA16); bracket(ic)
    blk(ic,.04,.04,.24,.2,'wlab','silk',gain=.3)
    chip(ic,.12,.42,.3,.64,'blk','q'); chip(ic,.4,.36,.54,.54,'blk','q'); dips(ic,.32,.06,.6,.18,3)
    hdrU(ic,.62,.06,.8,.18); jacks(ic,['jcy','red','jcy'],.06,.5,6); db15(ic,.55,.96,'blk',6)
    caps(ic,[(.62,.5),(.68,.66),(.58,.74)])
    return ic
def gus():
    ic,g=card(86,30,'pcbR')
    g.key=1; fingers(ic,ISA16); bracket(ic)
    dips(ic,.02,.12,.14,.82,4,vert=True); dips(ic,.16,.12,.28,.82,4,vert=True)
    chip(ic,.34,.12,.48,.56,'blk','q'); blk(ic,.52,.12,.66,.4,'wlab','lbl',gain=.3)
    dips(ic,.54,.56,.76,.8,3); jacks(ic,['blk','blk','blk','blk'],.06,.84,5); caps(ic,[(.72,.2),(.8,.2)],'labb')
    return ic
def awe32():
    ic,g=card(86,31,'pcbE'); fingers(ic,ISA16); bracket(ic)
    hdrU(ic,.01,.08,.2,.24); hdrU(ic,.01,.3,.16,.46,'gun')
    blk(ic,.06,.58,.3,.7,'wlab','simm1',gain=.3); blk(ic,.06,.76,.3,.88,'wlab','simm2',gain=.3)
    chip(ic,.36,.16,.52,.6,'blk','q'); chip(ic,.58,.16,.7,.46,'blk','q'); dips(ic,.36,.72,.6,.86,3)
    jacks(ic,['blk','blk','blk'],.06,.5,6); db15(ic,.56,.96,'blk',6)
    return ic
def soundscape():
    ic,g=card(86,33,'pcbT'); fingers(ic,ISA16); bracket(ic)
    dips(ic,.04,.1,.38,.3,4); chip(ic,.08,.42,.3,.82,'blk','q'); chip(ic,.36,.42,.52,.78,'blk','q')
    hdrU(ic,.42,.06,.64,.2); blk(ic,.58,.3,.74,.5,'wlab','lbl',gain=.3)
    jacks(ic,['blk','blk','blk'],.06,.5,6); db15(ic,.56,.96,'blk',6); caps(ic,[(.66,.7),(.72,.84)])
    return ic
def tropez():
    ic,g=card(84,36,'pcbG'); fingers(ic,ISA16); bracket(ic)
    for i,u in enumerate((.02,.1)):
        blk(ic,u,.04,u+.07,.94,'pcbE','simm%d'%i,gain=.4)
        for v in (.1,.32,.54,.76): blk(ic,u+.01,v,u+.06,v+.14,'blk','sc%d%f'%(i,v),gain=.3)
    chip(ic,.24,.2,.38,.6,'blk','q'); chip(ic,.46,.16,.58,.46,'blk','q'); dips(ic,.24,.72,.56,.86,3)
    jacks(ic,['blk','blk','blk','blk'],.06,.5,6); db15(ic,.56,.96,'blk',6)
    return ic
def awe64():
    ic,g=card(72,45,'pcbG'); fingers(ic,ISA16); bracket(ic)
    chip(ic,.08,.4,.32,.66,'blk','q'); chip(ic,.38,.12,.6,.36,'blk','q'); chip(ic,.4,.52,.56,.68)
    dips(ic,.08,.1,.3,.24,2); jacks(ic,['blk','blk','blk'],.06,.5,6); db15(ic,.55,.96,'blk',6)
    caps(ic,[(.64,.56),(.7,.72)])
    return ic
# ---------- PCI / PCIe (bracket left) ----------
def vortex():
    ic,g=card(70,42,'pcbE','L',cut=10); fingers(ic,PCI(120)); bracket(ic)
    jacks(ic,['labb','red','teal'],.06,.5,6); db15(ic,.54,.96,'blk',6)
    chip(ic,.52,.42,.72,.68,'blk','q'); blk(ic,.3,.08,.42,.24,'teal','spdif',gain=.4)
    caps(ic,[(.2,.3),(.26,.5),(.36,.62),(.44,.36)],'gf'); xtal(ic,.6,.2,.7,.3)
    return ic
def audiopci():
    ic,g=card(60,44,'pcbL','L'); fingers(ic,PCI(105)); bracket(ic)
    jacks(ic,['blk','blk','blk'],.06,.42,6); db15(ic,.46,.92,'blk',6)
    for i in range(3): blk(ic,.26+i*.14,.04,.36+i*.14,.2,'blk','cd%d'%i,gain=.3)
    chip(ic,.56,.44,.82,.72,'blk','q'); blk(ic,.72,.24,.92,.34,'wlab','lbl',gain=.3)
    return ic
def vortex2():
    ic,g=card(72,45,'pcbG','L',cut=12); fingers(ic,PCI(125)); bracket(ic)
    jacks(ic,['labb','red','teal'],.06,.42,6); db15(ic,.46,.94,'red',6)
    blk(ic,.22,.06,.32,.2,'blk','cd',gain=.3); blk(ic,.36,.06,.48,.2,'jgr','cd2',gain=.3); blk(ic,.52,.08,.6,.2,'wlab','cd3',gain=.3)
    chip(ic,.58,.46,.8,.72,'blk','q'); caps(ic,[(.22,.4),(.3,.5),(.24,.62),(.4,.56)],'blk')
    return ic
def mx300():
    ic,g=card(82,46,'pcbE','L'); fingers(ic,PCI(150)); bracket(ic)
    jacks(ic,['blk','blk','blk','blk'],.06,.5,6); db15(ic,.54,.96,'blk',6)
    chip(ic,.56,.52,.74,.76,'blk','q'); chip(ic,.34,.2,.46,.36); hdrU(ic,.94,.08,1.0,.6,'blk')
    blk(ic,.68,.1,.88,.2,'wlab','lbl',gain=.3); xtal(ic,.48,.56,.54,.68)
    return ic
def live():
    ic,g=card(76,46,'pcbO','L'); fingers(ic,PCI(140)); bracket(ic)
    jacks(ic,['labb','jpk','jgr','blk'],.06,.52,6); db15(ic,.56,.96,'blk',6)
    blk(ic,.82,.04,.98,.2,'laby','logo',gain=.3); chip(ic,.6,.46,.78,.72,'blk','q')
    blk(ic,.48,.34,.56,.46,'nk','can',gain=.4,rad=1); hdrU(ic,.2,.04,.4,.14)
    caps(ic,[(.22,.4),(.3,.56),(.38,.42),(.26,.7)],'blk')
    return ic
def audigy():
    ic,g=card(78,47,'pcbK','L'); fingers(ic,PCI(150)); bracket(ic)
    jacks(ic,['gf','gf','gf'],.06,.4,6); blk(ic,g.x0 and 0,.44,.08,.54,'gun','fw',gain=.4); db15(ic,.58,.96,'blk',6)
    chip(ic,.5,.4,.72,.68,'gun','q'); hdrU(ic,.56,.04,.76,.14,'gun'); blk(ic,.82,.04,.98,.16,'nk','plate',gain=.4)
    caps(ic,[(.2,.3),(.28,.44),(.36,.3),(.24,.62),(.4,.6)],'nk')
    return ic
def audigy2():
    ic,g=card(80,46,'pcbK','L'); fingers(ic,PCI(150)); bracket(ic)
    jacks(ic,['jgr','blk','labb','blk'],.06,.56,6)
    blk(ic,.78,.04,.98,.2,'gf','plate',gain=.5); chip(ic,.48,.44,.68,.72,'gun','q')
    hdrU(ic,.3,.04,.5,.14,'gun'); caps(ic,[(.2,.3),(.28,.46),(.2,.6),(.36,.6),(.3,.76)],'nk')
    return ic
def xfi():
    ic,g=card(86,43,'pcbK','L'); fingers(ic,PCI(170)); bracket(ic)
    jacks(ic,['gf','gf','gf','gf'],.04,.5,6); db15(ic,.56,.9,'gf',6)
    for y in range(g.Y(.5),g.Y(.86),2):
        for x in range(g.X(.5),g.X(.7)): ic.put(x,y,R['alu'][2] if x%2 else R['alu'][1],'hsk')
    for y in range(g.Y(.5)+1,g.Y(.86),2):
        for x in range(g.X(.5),g.X(.7)): ic.put(x,y,R['alu'][0],'hsk')
    dips(ic,.52,.18,.7,.36,2,'gun'); blk(ic,.86,.04,.98,.2,'gun','cap',gain=.5)
    caps(ic,[(.2,.3),(.28,.44),(.36,.3),(.26,.66),(.38,.58)],'gf')
    return ic
def xmeridian():
    ic,g=card(84,42,'pcbK','L'); fingers(ic,PCI(160)); bracket(ic)
    jacks(ic,['gf','gf','gf','gf'],.06,.62,6)
    for i in range(4): blk(ic,.22+i*.14,.2,.32+i*.14,.5,'gun','opamp%d'%i,gain=.5)
    chip(ic,.4,.6,.56,.84,'gun','q'); blk(ic,.7,.62,.92,.8,'cu','relay',gain=.4)
    blk(ic,.86,.04,.98,.14,'laby','tag',gain=.3)
    return ic
def stx():
    ic,g=card(74,44,'pcbK','L'); fingers(ic,PCIE(170)); bracket(ic)
    x0,y0,x1,y1=shield(ic,.04,.02,.72,.5,'blk',cut=0)
    cx,cy=x0+20,(y0+y1)//2+1
    for y in range(y0+4,y1-2):
        for x in range(x0+6,x0+36):
            if ((x-cx)/15)**2+((y-cy)/(0.42*(y1-y0)))**2<=1:
                spot=((x//4+y//4)%3==0) and (x%4 in (1,2)) and (y%4 in (1,2))
                ic.put(x,y,R['blk'][1] if spot else (R['gf'][3] if (x+y)%5==0 else R['gf'][2]),'gold')
    jacks(ic,['gf','gf','gf'],.56,.96,6); caps(ic,[(.3,.66),(.42,.62),(.5,.74),(.82,.2),(.86,.34)],'lav')
    chip(ic,.6,.58,.76,.82,'gun','q')
    return ic
def z():
    ic,g=card(66,48,'pcbK','L'); fingers(ic,PCIE(130)); bracket(ic)
    jacks(ic,['gf','gf','gf','gf','gf'],.1,.7,6)
    x0,y0,x1,y1=shield(ic,.44,.24,.78,.64,'red'); body(ic,x0+6,y0+6,x1-6,y1-6,'blk','chipc',gain=.4)
    caps(ic,[(.22,.2),(.3,.3),(.24,.44),(.36,.5),(.3,.7)],'gf'); dips(ic,.78,.16,.92,.3,1,'gun')
    return ic
def zxr():
    ic,g=card(70,48,'blk','L'); fingers(ic,PCIE(140)); bracket(ic)
    jacks(ic,['gf','gf','gf','gf'],.1,.62,6)
    cx,cy=g.X(.7),g.Y(.42)
    ring(ic,cx,cy,15,R['red'][1],'arc',w=2,arc=(180,330)); ring(ic,cx,cy,11,R['red'][2],'arc2',w=1,arc=(150,340))
    x0,y0,x1,y1=shield(ic,.56,.24,.86,.6,'red'); body(ic,x0+6,y0+6,x1-6,y1-6,'blk','chipc',gain=.4)
    for u,v in ((.24,.28),(.34,.5),(.44,.3)): ring(ic,g.X(u),g.Y(v),4,R['rdk'][3],'hex',w=2)
    return ic
def ae5():
    ic,g=card(74,46,'blk','L'); fingers(ic,PCIE(150)); bracket(ic)
    jacks(ic,['gf','gf','gf','gf'],.12,.66,6)
    ledbar(ic,g.x0+12,g.x1-4,g.y0+2,['red','org','yel','lime','cyn','rgbV','mag'])
    blk(ic,.34,.3,.62,.48,'red','xa',gain=.5)
    for i in range(10): 
        y=g.Y(.3)+i; ic.put(g.X(.46)+i,y,R['blk'][2],'cutx')
    body(ic,g.X(.7),g.Y(.56),g.X(.94),g.Y(.82),'gun','vent',gain=.4)
    return ic
def ae7():
    ic,g=card(78,40,'gun','L',cut=12); fingers(ic,PCIE(150)); bracket(ic)
    jacks(ic,['gf','gf','gf','gf','gf'],.1,.78,6); blk(ic,.1,.82,.2,.96,'blk','opt',gain=.3)
    for x in range(g.x0+14,g.x1-12): ic.put(x,g.y0+6,HI['gun'][0],'crease'); ic.put(x,g.y0+7,R['blk'][1],'crease')
    blk(ic,.36,.42,.74,.56,'alud','badge',gain=.5); blk(ic,.78,.2,.96,.34,'blk','vent',gain=.3)
    return ic
FN={'s-typetalk':typetalk,'s-echo2':echo2,'s-mockingboard':mockingboard,'s-covox':covox,'s-mt32':mt32,'s-adlib':adlib,
 's-cms':cms,'s-lapc':lapc,'s-sb':sb,'s-dss':dss,'s-sbpro':sbpro,'s-pas':pas,'s-sc55':sc55,'s-sb16':sb16,'s-gus':gus,
 's-awe32':awe32,'s-soundscape':soundscape,'s-tropez':tropez,'s-awe64':awe64,'s-vortex':vortex,'s-audiopci':audiopci,
 's-vortex2':vortex2,'s-mx300':mx300,'s-live':live,'s-audigy':audigy,'s-audigy2':audigy2,'s-xfi':xfi,
 's-xmeridian':xmeridian,'s-stx':stx,'s-z':z,'s-zxr':zxr,'s-ae5':ae5,'s-ae7':ae7}
def S(): return FN
