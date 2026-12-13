"""Per-card specs (fractions u along card left->right, v top->bottom). Each reads its manifest_v2 reference photo."""
from gpukit import card, R
S={}
def spec(id_,**kw):
    def d(f): S[id_]=(f,kw); return f
    return d
# ---------- 1975-1990 bare boards ----------
@spec('v-vdm1')
def _(c):
    c.pcb('green',seed=3); c.dips(.04,.12,.62,.88,8,4); c.dips(.66,.12,.96,.5,4,2)
    for u in(.07,.2,.33,.46): c.fill(u,.04,u+.05,.11,'red',.5,.4,'cap')
    c.fins(.72,.06,.86,.4,'black',pitch=2); c.fingers('s100')
@spec('v-dazzler')
def _(c):
    c.pcb('green',seed=5); c.dips(.06,.18,.94,.42,12,1); c.dips(.06,.5,.94,.74,12,1)
    c.fill(.86,.04,.98,.2,'silver',.6,.4,'plate'); c.fill(.02,.04,.1,.16,'silver',.6,.4,'plate'); c.fingers('s100')
@spec('v-videoterm')
def _(c):
    c.pcb('green',seed=7); c.chip(.08,.25,.34,.7); c.dips(.38,.2,.92,.62,6,2); c.fill(.04,.72,.2,.9,'beige',.5,.4,'conn'); c.fingers('apple')
@spec('v-cga',bracket='R')
def _(c):
    c.pcb('green',seed=9); c.dips(.04,.14,.8,.86,13,3); c.chip(.5,.2,.62,.5,'chip'); c.fill(.86,.3,.97,.7,'steel',.5,.4,'conn')
    c.bracket([('db9',.25,.5),('rca',.6,.75)]); c.fingers('isa8')
@spec('v-mda',bracket='R')
def _(c):
    c.pcb('green',seed=11); c.dips(.04,.14,.84,.86,14,3); c.chip(.3,.16,.44,.5); c.fill(.4,.6,.48,.86,'yellow',.5,.4,'cap')
    c.bracket([('db9',.3,.62)]); c.fingers('isa8')
@spec('v-herc',bracket='R')
def _(c):
    c.pcb('green',seed=13); c.chip(.28,.12,.5,.6,'chip'); c.dips(.04,.12,.24,.86,2,5); c.dips(.54,.12,.86,.86,4,4)
    c.fill(.6,.04,.7,.14,'red',.5,.4,'sw'); c.bracket([('db9',.3,.6)]); c.fingers('isa8')
@spec('v-colorplus',bracket='R')
def _(c):
    c.pcb('blue',seed=15); c.dips(.04,.14,.86,.86,16,3); c.chip(.4,.6,.52,.86,'cer',False); c.bracket([('db9',.25,.5),('db9',.6,.85)]); c.fingers('isa8')
@spec('v-ega',bracket='R')
def _(c):
    c.pcb('green',seed=17); c.dips(.04,.12,.8,.86,12,3); c.fill(.3,.1,.62,.5,'dkgreen',.5,.4,'daughter'); c.dips(.32,.14,.6,.46,4,1)
    c.fill(.82,.14,.9,.34,'orange',.5,.4,'sw'); c.bracket([('db9',.3,.6),('rca',.7,.82)]); c.fingers('isa8')
@spec('v-vga',bracket='R')
def _(c):
    c.pcb('green',seed=19); c.chip(.6,.2,.78,.7,'cer',False); c.dips(.04,.14,.56,.86,9,3); c.fill(.0,.0,.06,.24,'blue',.5,.4,'clip'); c.fill(.84,.16,.92,.36,'vga',.5,.4,'conn')
    c.bracket([('vga',.35,.65)]); c.fingers('isa16')
@spec('v-et4000',bracket='L')
def _(c):
    c.pcb('green',seed=21); c.chip(.4,.3,.62,.72); c.dips(.66,.14,.96,.86,3,3); c.dips(.1,.14,.36,.4,3,1); c.fill(.7,.7,.92,.86,'blue',.6,.3,'label')
    c.bracket([('vga',.3,.6)]); c.fingers('isa16')
@spec('v-r4000',bracket='R')
def _(c):
    c.pcb('dkgreen',seed=23); c.dips(.04,.14,.34,.86,4,4); c.chip(.4,.12,.54,.38); c.fill(.4,.46,.56,.7,'white',.5,.3,'lbl')
    c.dips(.6,.14,.84,.5,3,2); c.fill(.86,.24,.92,.36,'red',.5,.4,'sw'); c.bracket([('vga',.3,.6)]); c.fingers('isa16')
@spec('v-928',bracket='L')
def _(c):
    c.pcb('green',seed=25); c.chip(.32,.2,.46,.56); c.dips(.5,.1,.94,.5,8,2); c.dips(.08,.6,.3,.86,3,1); c.bracket([('vga',.3,.6)]); c.fingers('vlb')
# ---------- 1995-1999 PCI/AGP ----------
@spec('v-millennium')
def _(c):
    c.pcb('green',seed=27); c.fins(.3,.16,.6,.76,'black',pitch=2); c.fill(.66,.1,.96,.34,'chip',.4,.3,'sodimm'); c.dips(.66,.44,.94,.8,3,2)
    c.bracket([('vga',.3,.6)]); c.fingers('pci')
@spec('v-virge')
def _(c):
    c.pcb('green',seed=29); c.chip(.36,.42,.56,.78); c.dips(.6,.14,.96,.6,4,1); c.dips(.6,.62,.96,.86,2,1); c.fill(.2,.06,.42,.16,'black',.5,.3,'hdr')
    c.fill(.86,.7,.96,.86,'lime',.5,.3,'lbl'); c.bracket([('vga',.35,.65)]); c.fingers('pci')
@spec('a-righteous')
def _(c):
    c.pcb('green',seed=31); c.chip(.36,.16,.56,.46); c.chip(.36,.54,.56,.84); c.dips(.62,.12,.96,.86,2,5); c.fill(.12,.12,.26,.36,'white',.5,.3,'logo')
    c.bracket([('vga',.15,.4),('vga',.55,.8)]); c.fingers('pci')
@spec('v-verite')
def _(c):
    c.pcb('green',seed=33); c.chip(.32,.16,.54,.46); c.fill(.4,.52,.58,.86,'silver',.6,.4,'heat'); c.dips(.64,.16,.96,.86,2,4)
    c.bracket([('vga',.2,.5)]); c.fingers('pci')
@spec('a-monster')
def _(c):
    c.pcb('green',seed=35); c.chip(.3,.18,.46,.44); c.chip(.3,.54,.46,.8); c.dips(.52,.12,.96,.86,4,3); c.bracket([('vga',.2,.45),('vga',.6,.85)]); c.fingers('pci')
@spec('a-apoc3d')
def _(c):
    c.pcb('dkgreen',seed=37); c.fill(.08,.1,.3,.5,'lime',.4,.3,'pcbpatch'); c.chip(.36,.3,.62,.72); c.dips(.7,.12,.96,.86,1,3); c.bracket([('vga',.3,.55)]); c.fingers('pci')
@spec('v-ragepro')
def _(c):
    c.pcb('green',seed=39); c.chip(.4,.34,.6,.72); c.dips(.68,.2,.92,.86,2,3); c.fill(.2,.04,.5,.14,'black',.5,.3,'hdr'); c.chip(.46,.08,.56,.24,'cer',False)
    c.bracket([('vga',.3,.6)]); c.fingers('agp')
@spec('a-m3d')
def _(c):
    c.pcb('dkgreen',seed=41); c.chip(.34,.22,.7,.74); c.dips(.76,.14,.96,.86,1,3); c.fill(.06,.12,.24,.5,'white',.5,.3,'lbl'); c.bracket([]); c.fingers('pci')
@spec('v-riva128')
def _(c):
    c.pcb('green',seed=43); c.chip(.36,.38,.58,.74); c.dips(.3,.06,.9,.3,4,1); c.dips(.66,.4,.92,.86,1,2); c.bracket([('vga',.55,.85)]); c.fingers('agp')
@spec('a-apocalypse')
def _(c):
    c.pcb('green',seed=45); c.chip(.4,.3,.66,.7); c.dips(.72,.12,.96,.86,1,3); c.chip(.24,.14,.34,.3,'silver',False); c.bracket([]); c.fingers('pci')
@spec('a-blaster2')
def _(c):
    c.pcb('green',seed=47); c.chip(.24,.16,.4,.44); c.chip(.24,.54,.4,.82); c.chip(.46,.16,.62,.44); c.dips(.66,.1,.96,.86,3,4); c.bracket([('vga',.2,.45),('vga',.6,.85)]); c.fingers('pci')
@spec('a-voodoo2')
def _(c):
    c.pcb('dkgreen',seed=49); c.chip(.22,.2,.38,.44); c.chip(.42,.2,.58,.44); c.chip(.22,.56,.38,.8); c.dips(.62,.1,.96,.86,3,4); c.dips(.42,.56,.58,.86,2,1)
    c.bracket([('vga',.15,.4),('vga',.55,.8)]); c.fingers('pci')
@spec('v-tnt')
def _(c):
    c.pcb('green',seed=51); c.fins(.34,.3,.62,.72,'alu'); c.dips(.66,.08,.96,.86,2,4); c.dips(.2,.06,.62,.22,4,1); c.bracket([('vga',.55,.85)]); c.fingers('agp')
@spec('a-obsidian')
def _(c):
    c.pcb('blue',seed=53,v1=.92); c.fill(.3,0,1,.56,'black',.4,.4,'daughter',cut=1); c.dips(.34,.06,.98,.5,7,2,kind='gun'); c.chip(.24,.62,.38,.86); c.bracket([('vga',.55,.85)]); c.fingers('pci')
@spec('v-gf256')
def _(c):
    c.pcb('green',seed=55); c.fill(.42,.28,.66,.74,'black',.4,.3,'hs'); c.fan(.54,.51,6,7,'black','black','gun','lime',solid=True); c.dips(.7,.1,.96,.86,2,4); c.dips(.12,.08,.4,.22,3,1)
    c.bracket([('vga',.45,.75)]); c.fingers('agp')
@spec('v-voodoo3')
def _(c):
    c.pcb('dkgreen',seed=57); c.fins(.34,.22,.86,.78,'alu'); c.dips(.88,.14,.98,.86,1,4); c.fill(.08,.2,.24,.4,'white',.5,.3,'lbl'); c.bracket([('vga',.25,.55)]); c.fingers('agp')
@spec('v-radeon')
def _(c):
    c.pcb('green',seed=59); c.fill(.46,.2,.76,.74,'black',.35,.3,'hs'); c.fan(.61,.47,7,7,'black','black','gun','red',solid=True); c.dips(.2,.24,.4,.86,2,3); c.dips(.8,.14,.98,.86,1,4)
    c.bracket([('sv',.08,.22),('vga',.36,.62),('dvi',.66,.86)]); c.fingers('agp')
@spec('v-voodoo5')
def _(c):
    c.pcb('green',seed=61); c.fill(.26,.24,.48,.74,'black',.4,.3,'hs'); c.fan(.37,.49,7,7,'black','black','gun','yellow',solid=True); c.fill(.52,.24,.74,.74,'black',.4,.3,'hs'); c.fan(.63,.49,7,7,'black','black','gun','yellow',solid=True)
    c.dips(.2,.06,.8,.18,6,1); c.fill(.86,.08,.96,.24,'white',.5,.3,'molex'); c.bracket([('vga',.4,.7)]); c.fingers('agp')
@spec('v-gf3')
def _(c):
    c.pcb('green',seed=63); c.fins(.34,.2,.64,.78,'lime',pitch=3); c.fan(.49,.49,6,7,'black','black','gun','lime',solid=True); c.dips(.7,.1,.96,.86,2,4); c.bracket([('vga',.2,.45),('dvi',.55,.85)]); c.fingers('agp')
@spec('v-9700')
def _(c):
    c.pcb('red',seed=65); c.fill(.42,.18,.76,.82,'black',.35,.4,'hs'); c.fan(.59,.5,8,7,'black','black','gun','red',solid=True); c.dips(.8,.12,.98,.86,1,4); c.chip(.1,.1,.2,.3,'copper',False)
    c.fill(.1,.5,.36,.86,'black',.3,.3,'caps'); c.bracket([('dvi',.2,.5),('vga',.6,.85)]); c.fingers('agp')
@spec('v-ti4600')
def _(c):
    c.pcb('green',seed=67); c.fill(.32,.14,.66,.86,'silver',.5,.5,'hs',cut=3); c.fins(.34,.2,.64,.8,'silver',pitch=2); c.fan(.49,.5,7,9,'black','black','silver','cyan',solid=True); c.dips(.7,.1,.98,.86,2,4)
    c.bracket([('vga',.12,.36),('dvi',.5,.82)]); c.fingers('agp')
@spec('v-6800')
def _(c):
    c.pcb('green',seed=69); c.fill(.1,.08,.8,.92,'silver',.5,.5,'shroud',cut=2); c.fan(.36,.5,11,11,'gun','black','silver',solid=True); c.fins(.66,.12,.8,.88,'alu'); c.dips(.84,.14,.98,.86,1,4)
    c.bracket([('dvi',.12,.44),('dvi',.56,.88)]); c.plug(.86,1,'white'); c.fingers('pcie')
@spec('v-x1800')
def _(c):
    c.pcb('red',seed=71); c.fill(.04,.06,.96,.94,'red',.42,.5,'shroud',cut=2); c.fill(.08,.14,.66,.86,'copper',.45,.4,'core'); c.fins(.1,.18,.64,.82,'copper',vert=False,pitch=5); c.fan(.82,.5,10,9,'black','black','gun',sweep=.9,ringw=1.6,intake=2,solid=True)
    c.bracket([('dvi',.12,.44),('dvi',.56,.88)]); c.plug(.86,1); c.fingers('pcie')
@spec('v-8800')
def _(c):
    c.pcb('black',seed=73); c.fill(.03,.04,.99,.96,'black',.4,.5,'shroud',cut=2); c.poly([(.4,.08),(.7,.08),(.56,.92),(.26,.92)],'lime',.35,.3)
    c.fan(.83,.5,11,9,'gun','black','gun','lime',sweep=.9,ringw=1.6,intake=2,solid=True); c.bracket([('dvi',.12,.44),('dvi',.56,.88)]); c.plug(.84,2); c.fingers('pcie')
@spec('v-4870')
def _(c):
    c.pcb('red',seed=75); c.fill(.03,.06,.99,.94,'red',.42,.5,'shroud',cut=2); c.fill(.06,.3,.6,.62,'black',.3,.3,'stripe'); c.fan(.8,.5,13,9,'black','black','red','red',sweep=.9,ringw=1.6,intake=2,solid=True)
    c.bracket([('dvi',.12,.44),('dvi',.56,.88)]); c.plug(.82,2); c.fingers('pcie')
@spec('v-gtx280')
def _(c):
    c.fill(.02,.04,.99,.96,'black',.38,.5,'shroud',cut=2); c.poly([(.1,.1),(.5,.1),(.4,.5),(.1,.6)],'gun',.5,.4); c.poly([(.12,.6),(.6,.3),(.62,.36),(.14,.66)],'lime',.4,.3)
    c.fan(.82,.5,12,9,'gun','black','gun',sweep=.9,ringw=1.6,intake=2,solid=True); c.bracket([('dvi',.12,.44),('dvi',.56,.88)]); c.plug(.8,2); c.fingers('pcie')
@spec('v-5870')
def _(c):
    c.fill(.02,.06,.99,.94,'black',.4,.5,'shroud',cut=2); c.fill(.02,.36,.7,.42,'red',.5,.3,'stripe'); c.fill(.04,.8,.6,.86,'red',.45,.3,'stripe'); c.fill(.93,.14,.99,.86,'red',.5,.4,'vent')
    c.fan(.8,.5,13,9,'red','black','red','red',sweep=.9,ringw=1.6,intake=2,solid=True); c.bracket([('dvi',.1,.4),('hdmi',.48,.62),('dp',.68,.82)]); c.plug(.86,2); c.fingers('pcie')
@spec('v-gtx480')
def _(c):
    c.fill(.02,.04,.99,.96,'black',.4,.5,'shroud',cut=2); c.fins(.06,.14,.7,.82,'gun',vert=False,pitch=5); c.pipes(.1,.6,0,.12,4,'silver'); c.fan(.84,.5,11,9,'gun','black','gun','gun',sweep=.9,ringw=1.6,intake=2,solid=True)
    c.bracket([('dvi',.12,.44),('dvi',.5,.82)]); c.plug(.86,2); c.fingers('pcie')
@spec('v-7970')
def _(c):
    c.fill(.02,.06,.99,.94,'black',.42,.5,'shroud',cut=2); c.fill(.02,.8,.99,.94,'red',.4,.3,'pcbedge'); c.fan(.3,.45,13,9,'silver','black','silver','red',solid=True); c.fan(.7,.45,13,9,'silver','black','silver','red',solid=True)
    c.bracket([('dvi',.1,.4),('hdmi',.46,.6),('dp',.66,.82)]); c.plug(.86,2); c.fingers('pcie')
@spec('v-gtx680')
def _(c):
    c.fill(.02,.04,.99,.96,'gun',.45,.5,'shroud',cut=2); c.poly([(.02,.04),(.56,.04),(.42,.96),(.02,.96)],'black',.35,.4); c.fill(.08,.08,.5,.16,'lime',.4,.3,'stripe')
    c.fan(.8,.52,12,9,'black','black','gun',sweep=.9,ringw=1.6,intake=2,solid=True); c.bracket([('dvi',.1,.38),('dvi',.42,.62),('hdmi',.66,.76),('dp',.8,.9)]); c.plug(.86,2); c.fingers('pcie')
@spec('v-290x')
def _(c):
    c.fill(.02,.06,.99,.92,'black',.4,.5,'shroud',cut=2); c.fill(.02,.82,.99,.92,'yellow',.45,.3,'pcbedge')
    for u in(.2,.5,.8): c.fan(u,.46,12.5,11,'black','black','yellow','yellow',inner='copper',solid=True)
    c.bracket([('dvi',.1,.4),('dvi',.44,.62),('hdmi',.66,.76),('dp',.8,.9)]); c.plug(.86,2); c.fingers('pcie')
@spec('v-gtx980')
def _(c):
    c.fill(.02,.04,.99,.96,'silver',.5,.5,'shroud',cut=2); c.fill(.08,.2,.64,.8,'black',.3,.3,'window'); c.fill(.68,.06,.99,.94,'gun',.45,.3,'fanbay')
    c.fan(.83,.5,12,9,'black','black','silver',sweep=.9,ringw=1.6,intake=2,solid=True); c.bracket([('dvi',.1,.4),('hdmi',.46,.6),('dp',.66,.9)]); c.plug(.86,2); c.fingers('pcie')
@spec('v-1080')
def _(c):
    c.fill(.02,.04,.99,.96,'silver',.5,.5,'shroud',cut=2); c.poly([(.02,.04),(.5,.04),(.3,.96),(.02,.96)],'black',.32,.4); c.poly([(.5,.04),(.6,.04),(.4,.96),(.3,.96)],'gun',.5,.4)
    c.fan(.8,.5,13,9,'black','black','silver',sweep=.9,ringw=1.6,intake=2,solid=True); c.bracket([('dvi',.1,.38),('hdmi',.44,.58),('dp',.62,.9)]); c.plug(.86,1); c.fingers('pcie')
@spec('v-vega64')
def _(c):
    c.fill(.02,.04,.99,.96,'silver',.5,.55,'shroud',cut=2); c.fill(.02,.04,.99,.1,'red',.5,.3,'accent'); c.poly([(.2,.3),(.34,.3),(.28,.62)],'red',.5,.4)
    c.fan(.82,.5,12,9,'gun','black','silver',sweep=.9,ringw=1.6,intake=2,solid=True); c.bracket([('hdmi',.12,.26),('dp',.3,.9)]); c.plug(.86,2); c.fingers('pcie')
@spec('v-2080')
def _(c):
    c.fill(.02,.04,.99,.96,'silver',.52,.5,'shroud',cut=2); c.fill(.02,.42,.99,.58,'black',.3,.2,'bar')
    c.fan(.27,.5,13,13,'black','black','gun',solid=True); c.fan(.73,.5,13,13,'black','black','gun',solid=True); c.bracket([('dp',.1,.5),('hdmi',.56,.7),('dp',.74,.88)]); c.plug(.86,2); c.fingers('pcie')
@spec('v-5700xt')
def _(c):
    c.fill(.02,.04,.99,.96,'gun',.45,.5,'shroud',cut=2); c.poly([(.02,.04),(.6,.04),(.66,.5),(.6,.96),(.02,.96)],'silver',.42,.5); c.fill(.08,.44,.6,.56,'black',.3,.2,'dent')
    c.fan(.82,.5,12,9,'black','black','gun','red',sweep=.9,ringw=1.6,intake=2,solid=True); c.bracket([('hdmi',.12,.26),('dp',.3,.9)]); c.plug(.86,2); c.fingers('pcie')
@spec('v-6800xt')
def _(c):
    c.fill(.02,.04,.99,.96,'gun',.45,.5,'shroud',cut=2); c.fill(.02,.82,.99,.96,'red',.4,.3,'stripe')
    for u in(.18,.5,.82): c.fan(u,.45,12.5,9,'silver','black','silver',solid=True)
    c.bracket([('hdmi',.12,.26),('dp',.32,.64)]); c.plug(.86,2); c.fingers('pcie')
@spec('v-3080')
def _(c):
    c.fill(.02,.04,.99,.96,'silver',.5,.5,'frame',cut=3); c.fill(.06,.12,.95,.88,'black',.3,.4,'shroud',cut=2)
    c.poly([(.42,.12),(.58,.12),(.52,.5),(.58,.88),(.42,.88),(.48,.5)],'silver',.55,.4); c.fan(.24,.5,13,9,'gun','black','gun',solid=True); c.fins(.68,.14,.94,.86,'gun',pitch=2)
    c.bracket([('hdmi',.12,.26),('dp',.32,.88)]); c.plug(.5,1,'black'); c.fingers('pcie')
@spec('v-7900xtx')
def _(c):
    c.fill(.02,.04,.99,.96,'gun',.42,.5,'shroud',cut=2); c.fill(.02,.84,.99,.96,'silver',.45,.3,'stripe')
    for u in(.18,.5,.82): c.fan(u,.44,12.5,11,'black','black','gun','orange',solid=True)
    c.bracket([('hdmi',.12,.26),('dp',.32,.88)]); c.plug(.84,2); c.fingers('pcie')
@spec('v-a770')
def _(c):
    c.fill(.02,.04,.99,.96,'black',.38,.5,'shroud',cut=3)
    for u in(.27,.73): c.fan(u,.5,13,11,'black','black','cyan','cyan',ringw=1.6,solid=True)
    c.bracket([('hdmi',.12,.26),('dp',.32,.88)]); c.plug(.86,2); c.fingers('pcie')
@spec('v-4090')
def _(c):
    c.fill(.02,.04,.99,.96,'silver',.5,.5,'frame',cut=3); c.fill(.06,.12,.95,.88,'black',.3,.4,'shroud',cut=2)
    c.poly([(.42,.12),(.56,.12),(.5,.5),(.56,.88),(.42,.88),(.48,.5)],'silver',.55,.4); c.fan(.24,.5,14,11,'gun','black','gun',solid=True); c.fins(.66,.14,.94,.86,'gun',pitch=2)
    c.bracket([('hdmi',.12,.26),('dp',.32,.88)]); c.plug(.5,1,'black'); c.fingers('pcie')
@spec('v-b580')
def _(c):
    c.fill(.02,.04,.99,.96,'black',.4,.5,'shroud',cut=3); c.fill(.02,.04,.99,.12,'gun',.5,.3,'rim')
    for u in(.28,.72): c.fan(u,.52,12.5,9,'black','black','gun','white',solid=True)
    c.bracket([('hdmi',.12,.26),('dp',.32,.88)]); c.plug(.88,1); c.fingers('pcie')
# ---------- bridges (flat, no bracket) ----------
@spec('br-sli',bracket=None)
def _(c):
    c.fill(.02,.12,.98,.88,'gun',.45,.5,'body',cut=4); c.fill(.08,.28,.92,.72,'silver',.5,.4,'cover',cut=2); c.fill(.4,.36,.6,.64,'lime',.45,.3,'lens')
    for u in(.06,.72): c.fill(u,.88,u+.22,1,'black',.4,.3,'conn'); c.fill(u+.04,.9,u+.18,.98,'gold',.6,.3,'pins')
    for u in(.12,.84): c.fill(u,.36,u+.04,.64,'steel',.6,.3,'screw')
    c.fill(.1,.3,.36,.7,'purple',.5,.3,'emblemplate'); c.fill(.64,.3,.9,.7,'teal',.5,.3,'emblemplate')
@spec('br-cf',bracket=None)
def _(c):
    c.fill(.0,.3,.12,.62,'beige',.6,.4,'tab'); c.fill(.88,.3,1,.62,'beige',.6,.4,'tab'); c.fill(.06,.06,.94,.94,'copper',.5,.5,'flex',cut=1); c.fill(.14,.26,.86,.72,'silver',.45,.4,'plate')
    c.fill(.18,.34,.4,.64,'red',.5,.3,'badge'); c.fill(.44,.34,.82,.64,'orange',.45,.3,'badge')
    for u in(.02,.92): c.fill(u,.4,u+.05,.52,'steel',.6,.3,'hole')
    c.fill(.12,.78,.88,.88,'brown',.5,.3,'flexedge')
@spec('br-hbsli',bracket=None)
def _(c):
    c.fill(.02,.06,.98,.8,'black',.42,.6,'body',cut=3); c.fins(.08,.12,.3,.42,'gun',pitch=2); c.fins(.7,.12,.92,.42,'gun',pitch=2); c.poly([(.34,.34),(.66,.28),(.6,.52),(.4,.54)],'silver',.5,.4)
    for u in(.04,.24,.6,.8): c.fill(u,.8,u+.16,.98,'gun',.4,.3,'conn'); c.fill(u+.03,.84,u+.13,.94,'gold',.6,.3,'pins')
    c.fill(.38,.54,.62,.78,'lime',.45,.3,'led'); c.fill(.34,.06,.66,.14,'steel',.5,.3,'rib')
@spec('br-nvlink',bracket=None)
def _(c):
    c.fill(.06,.06,.94,.86,'black',.42,.6,'body',cut=3); c.fill(.1,.1,.24,.82,'gun',.5,.4,'slot'); c.fill(.76,.1,.9,.82,'gun',.5,.4,'slot'); c.fill(.3,.3,.7,.6,'lime',.35,.3,'strip')
    for u in(.1,.76): c.fill(u,.86,u+.14,1,'gold',.6,.3,'pins')
