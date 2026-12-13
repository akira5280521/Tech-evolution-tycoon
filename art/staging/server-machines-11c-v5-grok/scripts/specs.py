"""Batch 11C: Server/Research Machines Part 3 (43 icons, Jun 2007 - Mar 2024) v5 SotN specs (SCRATCH, Grok Game Dev,
Dec 13 2026). Straight-on only. No text, logos or wordmarks. Seeds: zlib.crc32 only.
Cards use gpukit (the approved Graphics v5 card kit); machines/chips use the 11A/11B server kit."""
import zlib
from srvkit import *
from srvkit import mk
import coolkit as CK
from b11 import dimm,u2,grid
import gpukit
NEW={'xtgrn':(60,170,70),'xkgrn':(70,150,60),'xcwht':(208,210,214),'xcblu':(40,90,190),'exgry':(96,100,110),
 'kred':(206,48,40),'fgred':(190,40,44),'rrmesh':(120,124,134),'galv':(176,180,182),'ocpbl':(50,120,220),
 'cssil':(184,186,190),'ztri':(54,56,66),'nvgrn':(90,160,40),'epblu':(50,90,200),'sub7':(160,96,52),
 'mipk':(200,60,150),'mitl':(40,150,170),'hbm':(46,48,58),'gbtr':(40,42,52),'trgrn':(110,190,60)}
for k,c in NEW.items():
    R[k]=mk(c); HI[k]=CK._hi(R[k])
for k in list(R):
    if k not in HI: HI[k]=CK._hi(R[k])
S={}
def reg(f): S[f.__name__.replace('_','-')]=f; return f
def regas(name):
    def d(f): S[name]=f; return f
    return d
# ---------------- cards (gpukit) ----------------
import importlib.util,sys
import os as _o
_sp=importlib.util.spec_from_file_location('gspecs',_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'gspecs.py')); gspecs=importlib.util.module_from_spec(_sp); _sp.loader.exec_module(gspecs)
def approved(vid,L,H):
    def f():
        fn,kw=gspecs.S[vid]; c=gpukit.card(L,H,kw.get('bracket','L')); c.lip='gun'; fn(c); return c
    return f
S['artix5870']=approved('v-5870',267,111)
S['alder7970']=approved('v-7970',280,111)
S['raster1080']=approved('v-1080',267,111)
S['raster4090']=approved('v-4090',304,137)
@reg
def sa_c870():
    c=gpukit.card(267,111,'L')
    c.fill(.02,.04,.99,.96,'black',.4,.5,'shroud',cut=2); c.fill(.02,.06,.7,.2,'silver',.55,.4,'band')
    c.fill(.06,.3,.66,.86,'dark',.3,.3,'window'); c.fins(.1,.36,.62,.8,'gun',pitch=3)
    c.fan(.83,.5,12,9,'gun','black','silver',sweep=.9,ringw=1.6,intake=2,solid=True)
    c.bracket([]); c.plug(.9,2); c.fingers('pcie'); return c
@reg
def artix5970():
    c=gpukit.card(305,111,'L')
    c.fill(.02,.06,.99,.94,'black',.4,.5,'shroud',cut=2); c.fill(.02,.26,.8,.38,'red',.55,.35,'stripe'); c.fill(.02,.6,.8,.7,'red',.5,.3,'stripe2'); c.fill(.04,.08,.5,.2,'gun',.5,.4,'plate')
    c.fill(.93,.1,.99,.9,'red',.5,.4,'vent')
    c.fan(.84,.5,12,9,'red','black','red','red',sweep=.9,ringw=1.6,intake=2,solid=True)
    c.bracket([('dvi',.1,.4),('dvi',.48,.78)]); c.plug(.88,2); c.fingers('pcie'); return c
@reg
def sa_m2050():
    c=gpukit.card(248,111,None)
    c.pcb('green',seed=21); c.fill(.02,.04,.98,.78,'silver',.55,.45,'sink',cut=1); c.fins(.06,.14,.94,.7,'gun',pitch=2); c.fill(.02,.04,.98,.12,'alu',.6,.3,'lid')
    c.fill(.02,.78,.98,.86,'black',.4,.3,'edge'); c.fingers('pcie'); return c
@reg
def alder6990():
    c=gpukit.card(305,111,'L')
    c.fill(.02,.06,.99,.94,'black',.4,.5,'shroud',cut=2); c.fill(.02,.1,.3,.18,'red',.5,.3,'accL'); c.fill(.7,.82,.99,.9,'red',.5,.3,'accR')
    c.fins(.06,.3,.32,.8,'gun',pitch=3); c.fins(.68,.24,.94,.74,'gun',pitch=3)
    c.fan(.5,.48,14,9,'black','black','red','red',sweep=.9,ringw=1.8,intake=2,solid=True)
    c.bracket([('dvi',.1,.4),('dp',.5,.86)]); c.plug(.9,2); c.fingers('pcie'); return c
@reg
def sa_k20x():
    c=gpukit.card(267,111,'L')
    c.fill(.02,.04,.99,.96,'black',.4,.5,'shroud',cut=2); c.poly([(.02,.04),(.4,.04),(.3,.96),(.02,.96)],'gun',.45,.4)
    c.fins(.06,.2,.26,.8,'silver',pitch=2); c.fill(.42,.42,.96,.5,'silver',.5,.3,'line1'); c.fill(.46,.66,.96,.72,'silver',.45,.3,'line2')
    c.bracket([]); c.plug(.9,2); c.fingers('pcie'); return c
@reg
def raster3090():
    c=gpukit.card(313,138,'L')
    c.fill(.02,.04,.99,.96,'gun',.45,.5,'frame',cut=3); c.fill(.06,.12,.95,.88,'black',.3,.4,'shroud',cut=2)
    c.poly([(.4,.12),(.6,.12),(.53,.5),(.6,.88),(.4,.88),(.47,.5)],'gun',.5,.4); c.fan(.22,.5,14,11,'black','black','gun',solid=True); c.fins(.66,.14,.94,.86,'gun',pitch=2)
    c.bracket([('hdmi',.12,.26),('dp',.32,.88)]); c.plug(.5,1,'black'); c.fingers('pcie'); return c
@reg
def raster3060():
    c=gpukit.card(242,112,'L')
    c.fill(.02,.04,.99,.96,'silver',.5,.5,'frame',cut=3); c.fill(.06,.12,.95,.88,'black',.3,.4,'shroud',cut=2)
    c.fan(.28,.5,13,11,'gun','black','gun',solid=True); c.fan(.72,.5,13,11,'gun','black','gun',solid=True)
    c.bracket([('hdmi',.12,.26),('dp',.32,.88)]); c.plug(.5,1,'black'); c.fingers('pcie'); return c
# ---------------- machines (srvkit) ----------------
def cab(ic,x0,y0,x1,y1,rp,tag,gain=.8,base=.5):
    panel(ic,x0,y0,x1,y1,rp,tag,gain=gain,base=base)
def plinth(ic,x0,x1,y,rp='cdark'):
    panel(ic,x0,y,x1,y+3,rp,'pl%d'%x0,gain=.4)
@reg
def xt5():
    ic=CI(20,22,108,106)
    for i,x in enumerate((22,50,78)):
        cab(ic,x,26,x+26,100,'blk2','c%d'%i,gain=.7)
        cab(ic,x+3,30,x+23,96,'xtgrn','g%d'%i,gain=1.0)
        for y in range(34,94,4): hline(ic,x+4,x+22,y,R['xtgrn'][0],'gl')
        panel(ic,x,22,x+26,25,'gun','top%d'%i,gain=.4)
    poly(ic,[(30,96),(58,40),(84,30),(64,48),(40,96)],'vwht','swoosh',gain=.6)
    plinth(ic,20,104,101)
    return ic
@reg
def roadrunner():
    ic=CI(20,20,108,106)
    for i,x in enumerate((22,50,78)):
        cab(ic,x,22,x+26,100,'blk','r%d'%i,gain=.8)
        panel(ic,x+3,26,x+23,96,'rrmesh','m%d'%i,gain=.7); perf_over(ic,x+4,27,x+22,95,'pdk','sq',2,1)
        for y in range(30,94,8): L(ic,x+5,y,'blu',(y//8+i)%2==0)
    plinth(ic,20,106,101)
    return ic
@reg
def sc_x5570():
    ic=CI(26,24,102,104)
    panel(ic,28,26,100,102,'dkgreen','sub',gain=.7)
    poly(ic,[(36,34),(92,34),(92,46),(96,46),(96,82),(92,82),(92,94),(36,94),(36,82),(32,82),(32,46),(36,46)],'ihs','ihs',gain=.9)
    for c in ((31,29),(97,29),(31,99),(97,99)): tiny(ic,c[0]-1,c[1]-1,c[0]+1,c[1]+1,'gold','g%d%d'%c)
    for i in range(4):
        for j in range(4-i): P(ic,30+j,100-i,R['gold'][3],'tri')
    return ic
@reg
def r710():
    ic=CI(18,46,110,82)
    panel(ic,24,49,102,75,'gun','face',gain=.9); u2(ic,24,49,102,75,'gun')
    panel(ic,30,52,92,72,'silver','bezel',gain=.9,rad=2); perf_over(ic,34,54,88,70,'pdk','hex' if False else 'sq',2,1)
    panel(ic,26,53,29,71,'blu','lcd',gain=.4)
    panel(ic,94,52,100,72,'blk','ctl',gain=.4); L(ic,97,55,'grnl'); L(ic,97,59,'blu')
    return ic
@reg
def sm_ddr3r():
    ic=CI(18,44,108,84)
    dimm(ic,48,32,'dkgreen')
    for i in range(9): panel(ic,23+i*9,52,29+i*9,66,'blk','ch%d'%i,gain=.5)
    panel(ic,56,68,70,73,'blk','reg',gain=.4)
    return ic
@reg
def ocp1():
    ic=CI(20,20,108,106)
    for i,x in enumerate((22,50,78)):
        cab(ic,x,22,x+26,100,'galv','f%d'%i,gain=.9)
        for j in range(9):
            y=27+j*8; panel(ic,x+3,y,x+23,y+5,'gun','s%d%d'%(i,j),gain=.5)
            hline(ic,x+4,x+22,y+5,R['ocpbl'][2 if (i+j)%2 else 3],'glow')
    plinth(ic,20,106,101,'gun')
    return ic
@reg
def kcomputer():
    ic=CI(20,22,108,106)
    for i,x in enumerate((22,50,78)):
        cab(ic,x,24,x+26,100,'lgrey','k%d'%i,gain=.9)
        cab(ic,x+3,30,x+23,96,'kred','d%d'%i,gain=1.0)
        seam(ic,x+13,32,94,'kred',0)
    tiny(ic,61,56,67,64,'eswht','emb')
    plinth(ic,20,106,101)
    return ic
@reg
def sc_e52670():
    ic=CI(22,30,106,100)
    panel(ic,24,32,104,98,'pcbG','sub',gain=.7)
    poly(ic,[(34,38),(94,38),(94,44),(98,44),(98,86),(94,86),(94,92),(34,92),(34,86),(30,86),(30,44),(34,44)],'ihs','ihs',gain=.9)
    for x in range(40,90,6): P(ic,x,95,R['gold'][2],'cap'); P(ic,x+1,95,R['gold'][2],'cap')
    return ic
@reg
def rack1():
    ic=CI(18,52,110,78)
    panel(ic,24,55,102,71,'alu','face',gain=1.0); u2(ic,24,55,102,71,'alu')
    for i in range(4): panel(ic,28+i*12,58,38+i*12,68,'gun','bay%d'%i,gain=.5); L(ic,30+i*12,60,'grnl',i!=2)
    panel(ic,78,58,98,68,'gry','vent',gain=.4); perf_over(ic,79,59,97,67,'pdk','sq',2,1)
    return ic
@reg
def rack4():
    ic=CI(18,30,110,98)
    panel(ic,24,33,102,95,'blk2','face',gain=.9); u2(ic,24,33,102,95,'blk2')
    for j in range(3):
        for c in range(4):
            x=28+c*18; y=38+j*18; panel(ic,x,y,x+15,y+14,'alu','b%d%d'%(c,j),gain=.7)
            panel(ic,x+2,y+3,x+13,y+6,'blk','h%d%d'%(c,j),gain=.4); L(ic,x+12,y+10,'blu',(c+j)%3!=0)
    return ic
@reg
def calx():
    ic=CI(20,24,108,104)
    panel(ic,22,26,106,100,'alu','tray',gain=1.0)
    panel(ic,26,30,102,96,'gun','floor',gain=.5)
    for j in range(3):
        for i in range(6):
            x=29+i*12; y=33+j*21; panel(ic,x,y,x+9,y+17,'pcbG','n%d%d'%(i,j),gain=.6)
            panel(ic,x+2,y+3,x+7,y+8,'alu','hs%d%d'%(i,j),gain=.5)
    return ic
@reg
def xk7():
    ic=CI(20,22,108,106)
    for i,x in enumerate((22,50,78)):
        cab(ic,x,26,x+26,100,'blk','c%d'%i,gain=.8)
        cab(ic,x+3,64,x+23,96,'xkgrn','g%d'%i,gain=.9)
        for y in range(66,95,3):
            for xx in range(x+4,x+23,3): P(ic,xx+(y//3)%2,y,R['blk'][1],'lat')
        panel(ic,x+3,30,x+23,58,'gry','u%d'%i,gain=.8,base=.55)
        panel(ic,x,22,x+26,25,'gun','top%d'%i,gain=.4)
    plinth(ic,20,104,101)
    return ic
@reg
def xc30():
    ic=CI(20,22,108,106)
    for i,x in enumerate((22,50,78)):
        cab(ic,x,24,x+26,100,'xcwht','c%d'%i,gain=1.0)
        seam(ic,x+26,26,98,'gry',0)
    poly(ic,[(22,70),(60,52),(104,46),(104,52),(62,58),(22,78)],'xcblu','sw',gain=.6)
    panel(ic,20,101,106,104,'blk','base',gain=.4)
    return ic
@reg
def rack_4u8():
    ic=CI(18,30,110,98)
    panel(ic,24,33,102,95,'dlgr','face',gain=.9); u2(ic,24,33,102,95,'dlgr')
    panel(ic,28,36,98,62,'alu','grille',gain=.9,base=.6); perf_over(ic,29,37,97,61,'pdk','sq',2,1)
    for i in range(24):
        x=28+i*3 - (0); panel(ic,x,66,x+1,90,'blk' if i%2 else 'gun','d%d'%i,gain=.3,base=.35)
    L(ic,96,70,'grnl'); L(ic,96,74,'blu')
    return ic
def tframe(ic,rp,y0,y1,x0=22,x1=106,w=3):
    panel(ic,x0+w,y0+w,x1-w,y1-w,'cdark','back',gain=.3,base=.3)
    panel(ic,x0,y0,x0+w,y1,rp,'pL',gain=.8); panel(ic,x1-w,y0,x1,y1,rp,'pR',gain=.6)
    panel(ic,x0,y0,x1,y0+w,rp,'top',gain=.8); panel(ic,x0,y1-w,x1,y1,rp,'bot',gain=.6)
@reg
def rack_t6():
    ic=CI(20,28,108,102)
    tframe(ic,'alu',30,98)
    panel(ic,26,52,102,55,'alu','mid',gain=.6)
    for i in range(6): panel(ic,30+i*12,34,38+i*12,50,'gun','card%d'%i,gain=.5)
    panel(ic,30,74,68,92,'pcbG','mb',gain=.6); panel(ic,74,78,98,92,'blk','psu',gain=.5)
    return ic
@reg
def rack_t12():
    ic=CI(20,24,108,104)
    tframe(ic,'blk2',26,100)
    for y in (54,78):
        panel(ic,26,y,102,y+4,'blk2','sh%d'%y,gain=.7)
        for x in range(30,100,5): P(ic,x,y+2,R['pdk'][0],'hole')
    panel(ic,26,40,102,42,'blk2','rail',gain=.5)
    panel(ic,30,44,58,53,'alu','psu',gain=.8,base=.6); panel(ic,62,84,96,96,'pcbG','mb1',gain=.5,base=.4)
    return ic
@reg
def rack_t8():
    ic=CI(20,24,108,104)
    tframe(ic,'blk',40,100)
    panel(ic,22,26,106,40,'blk','fanbar',gain=.6)
    for i in range(5):
        cx=31+i*16; panel(ic,cx-6,28,cx+6,38,'gun','fan%d'%i,gain=.5); tiny(ic,cx-1,32,cx+1,34,'red','hub%d'%i)
    panel(ic,26,70,102,73,'blk','shelf',gain=.6)
    panel(ic,30,78,64,94,'pcbG','mb',gain=.6); panel(ic,70,82,98,94,'gun','psu',gain=.5)
    return ic
@reg
def tensorP100():
    ic=CI(22,22,106,106)
    panel(ic,24,24,104,104,'mitl','sub',gain=.8)
    panel(ic,32,32,96,96,'gry','frame',gain=.6)
    panel(ic,48,40,80,88,'alu','die',gain=.9)
    for x in (36,84):
        for y in (40,66): panel(ic,x,y,x+8,y+20,'hbm','h%d%d'%(x,y),gain=.5)
    return ic
@reg
def tensorV100():
    ic=CI(18,34,110,96)
    panel(ic,20,36,108,94,'pcbG','pcb',gain=.7)
    panel(ic,46,42,86,88,'gold','frame',gain=.7)
    panel(ic,56,50,76,80,'alu','die',gain=.9)
    for y in (48,68): panel(ic,49,y,54,y+14,'hbm','hl%d'%y,gain=.5); panel(ic,78,y,83,y+14,'hbm','hr%d'%y,gain=.5)
    for x in range(24,42,5): panel(ic,x,42,x+3,88,'blk','vl%d'%x,gain=.4)
    for x in range(90,104,5): panel(ic,x,42,x+3,88,'blk','vr%d'%x,gain=.4)
    return ic
@reg
def sc_epic7601():
    ic=CI(20,22,108,106)
    panel(ic,22,24,106,104,'epblu','carrier',gain=.9)
    panel(ic,30,32,98,96,'sub7','sub',gain=.6)
    panel(ic,34,36,94,92,'ihs','ihs',gain=.9,rad=2)
    for y in (40,86): panel(ic,24,y,28,y+6,'epblu','tab%d'%y,gain=.5)
    return ic
@reg
def sc_epyc7742():
    ic=CI(26,22,102,106)
    panel(ic,28,24,100,104,'sub7','sub',gain=.7)
    panel(ic,32,28,96,100,'ihs','ihs',gain=.9,rad=2)
    for i in range(5):
        for j in range(5-i): P(ic,29+j,103-i,R['gold'][3],'tri')
    return ic
@reg
def sa_cs1():
    ic=CI(24,18,104,108)
    panel(ic,26,20,102,104,'cssil','box',gain=1.0)
    for x in (30,54):
        panel(ic,x,26,x+20,98,'gry','g%d'%x,gain=.6); perf_over(ic,x+1,27,x+19,97,'pdk','sq',2,1)
    panel(ic,78,26,98,98,'blk','side',gain=.5)
    for y in range(32,94,10): L(ic,88,y,'blu')
    panel(ic,24,104,104,107,'cdark','base',gain=.4)
    return ic
@reg
def altra():
    ic=CI(18,52,110,78)
    panel(ic,24,55,102,71,'gry','face',gain=1.0); u2(ic,24,55,102,71,'gry')
    for i in range(6):
        x=28+i*12; panel(ic,x,58,x+10,68,'blk','b%d'%i,gain=.5); tiny(ic,x+1,59,x+3,67,'orange' if i>=4 else 'blu','t%d'%i)
    return ic
@reg
def fugaku():
    ic=CI(20,22,108,106)
    for i,x in enumerate((22,50,78)):
        cab(ic,x,24,x+26,100,'blk','c%d'%i,gain=.8)
        cab(ic,x+3,62,x+23,96,'fgred','r%d'%i,gain=.6,base=.38)
        panel(ic,x+3,28,x+23,58,'gry','t%d'%i,gain=.8,base=.55)
        for y in range(32,56,4): hline(ic,x+5,x+21,y,R['gun'][1],'v')
    tiny(ic,61,74,67,82,'eswht','emb')
    plinth(ic,20,106,101)
    return ic
@reg
def tensorA100():
    ic=CI(18,30,110,98)
    panel(ic,20,32,108,96,'cdark','pcb',gain=.7)
    panel(ic,44,40,88,88,'gold','frame',gain=.7)
    panel(ic,56,48,76,80,'alu','die',gain=.9)
    for k,y in enumerate((46,58,70)): panel(ic,47,y,53,y+9,'hbm','hl%d'%k,gain=.5); panel(ic,79,y,85,y+9,'hbm','hr%d'%k,gain=.5)
    for y in range(36,94,6): panel(ic,24,y,38,y+3,'gold','il%d'%y,gain=.5); panel(ic,92,y,104,y+3,'gold','ir%d'%y,gain=.5)
    return ic
@reg
def crayex():
    ic=CI(20,20,108,106)
    for i,x in enumerate((22,50,78)):
        cab(ic,x,22,x+26,100,'blk2','c%d'%i,gain=.8)
        for xx in (x+6,x+13,x+20): panel(ic,xx,26,xx+2,96,'exgry','s%d'%xx,gain=.6)
    tiny(ic,24,27,28,28,'grnl','emb')
    plinth(ic,20,106,101)
    return ic
@reg
def sa_mi250x():
    ic=CI(18,24,110,104)
    panel(ic,20,26,108,40,'alu','sink',gain=.8)
    for x in range(22,107,3): vline(ic,x,27,39,R['gry'][0],'fin')
    panel(ic,20,42,108,102,'cdark','pcb',gain=.7)
    panel(ic,36,50,96,94,'gry','frame',gain=.7)
    for x in (44,70): panel(ic,x,60,x+18,84,'mipk','die%d'%x,gain=.7)
    for x in (42,52,72,82):
        panel(ic,x,52,x+7,57,'hbm','ht%d'%x,gain=.5); panel(ic,x,87,x+7,92,'hbm','hb%d'%x,gain=.5)
    return ic
@reg
def z16():
    ic=CI(34,18,94,108)
    panel(ic,36,20,92,102,'ztri','frame',gain=.8)
    for j in range(4):
        y=24+j*19
        poly(ic,[(40,y),(88,y),(64,y+17)],'gun','tu%d'%j,gain=.7)
        poly(ic,[(40,y+2),(62,y+17),(40,y+17)],'blk','tl%d'%j,gain=.5)
    panel(ic,34,103,94,106,'cdark','base',gain=.4)
    return ic
@reg
def tensorH100():
    ic=CI(18,30,110,98)
    panel(ic,20,32,108,96,'blk','pcb',gain=.7)
    for y in range(36,94,4):
        for x in range(24,106,4):
            if (x*7+y*3)%5: P(ic,x,y,R['gold'][2],'pad')
    panel(ic,34,42,58,86,'hbm','padL',gain=.6); panel(ic,70,42,94,86,'hbm','padR',gain=.6)
    for c in ((24,36),(102,36),(24,92),(102,92)): panel(ic,c[0]-2,c[1]-2,c[0]+2,c[1]+2,'gold','r%d%d'%c,gain=.6)
    return ic
@reg
def sa_mi300x():
    ic=CI(18,26,110,102)
    panel(ic,20,28,108,100,'cdark','pcb',gain=.7)
    panel(ic,34,36,94,92,'gry','frame',gain=.7)
    for j in range(2):
        for i in range(4): panel(ic,46+i*9,48+j*15,52+i*9,60+j*15,'mitl' if (i+j)%2 else 'orange','x%d%d'%(i,j),gain=.6)
    for y in (40,52,66,78): panel(ic,37,y,43,y+9,'hbm','hl%d'%y,gain=.5); panel(ic,85,y,91,y+9,'hbm','hr%d'%y,gain=.5)
    return ic
@reg
def tensorB200():
    ic=CI(18,30,110,98)
    panel(ic,20,32,108,96,'gbtr','pcb',gain=.7)
    panel(ic,34,40,94,88,'nvgrn','frame',gain=.7)
    for x in (48,66): panel(ic,x,48,x+14,80,'alu','die%d'%x,gain=.9)
    for y in (44,56,68,80) if False else (46,57,68,78): panel(ic,38,y,45,y+7,'hbm','hl%d'%y,gain=.5); panel(ic,83,y,90,y+7,'hbm','hr%d'%y,gain=.5)
    return ic
@reg
def sa_gb200():
    ic=CI(34,18,94,108)
    panel(ic,36,20,92,104,'gbtr','rack',gain=.8)
    for j in range(8): y=23+j*4; panel(ic,39,y,89,y+2,'gun','ct%d'%j,gain=.6); L(ic,86,y+1,'trgrn')
    for j in range(5): y=57+j*4; panel(ic,39,y,89,y+2,'silver','sw%d'%j,gain=.7)
    for j in range(5): y=79+j*4; panel(ic,39,y,89,y+2,'gun','cb%d'%j,gain=.6); L(ic,86,y+1,'trgrn')
    panel(ic,34,104,94,107,'cdark','base',gain=.4)
    return ic
ORDER=['sa-c870','xt5','roadrunner','sc-x5570','r710','artix5870','artix5970','sa-m2050','sm-ddr3r','alder6990','ocp1','kcomputer',
'alder7970','sc-e52670','rack1','rack4','calx','xk7','xc30','sa-k20x','rack-4u8','rack-t6','raster1080','tensorP100','sc-epic7601',
'tensorV100','rack-t12','rack-t8','sc-epyc7742','sa-cs1','altra','fugaku','raster3090','tensorA100','raster3060','crayex','sa-mi250x',
'z16','tensorH100','raster4090','sa-mi300x','tensorB200','sa-gb200']
assert set(ORDER)==set(S) and len(ORDER)==43, set(ORDER)^set(S)
