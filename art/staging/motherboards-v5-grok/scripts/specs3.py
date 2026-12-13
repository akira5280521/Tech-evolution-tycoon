import os
"""Round 3 polish (Andrew, Dec 11 2026). Overrides specs2.S. Seeds still zlib.crc32(key)."""
from specs2 import S
from mbkit import R
import tmpl
R.update({
 'hsgraph':[(20,20,30),(34,34,46),(54,54,68),(82,82,98),(122,122,138),(170,168,174)],   # graphite, bright bevel top
 'hstit':[(30,34,46),(50,54,68),(78,82,96),(112,116,128),(152,154,162),(198,196,196)],  # titanium/gunmetal, brighter
 'olivetan':[(84,78,36),(116,108,52),(146,138,70),(174,166,94),(200,192,124),(224,216,160)],
 'goldenrod':[(110,76,8),(156,110,14),(196,146,24),(222,178,44),(240,206,90),(248,228,150)],
 'amberbr':[(70,38,14),(102,58,20),(134,80,28),(164,104,40),(194,134,64),(220,170,104)],
 'warmochre':[(100,58,22),(140,86,30),(176,114,40),(204,142,58),(226,174,90),(242,206,136)],
 'olivegr':[(30,40,16),(46,60,22),(64,82,30),(86,106,42),(116,134,66),(156,168,100)],
 'bluegr':[(8,34,40),(12,52,60),(18,74,80),(30,98,100),(56,126,124),(96,156,150)],
})
POST=[l.strip() for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'data','order.txt')) if l.strip()][105:]   # #106-#139
SW={'hsblk':'hsgraph','hsgun':'hstit'}
def polish_modern(k):
    s=S[k]; it=[]
    for x in s['items']:
        x=list(x)
        if x[0] in('armor','hs','io') and len(x)>5 and x[5] in SW: x[5]=SW[x[5]]
        if x[0]=='armor' and len(x)>7 and x[7] in SW: x[7]=SW[x[7]]
        # stepped shroud silhouettes: rear I/O cover rises over the top board edge (b460/z490 also over the left edge)
        if x[0] in('armor','hs') and x[1]<=.02 and x[2]<=.03 and x[4]>=.2:
            x[2]=-.035; x[4]+=.035
            if k in('b-b460','b-z490'): x[1]=-.025; x[3]+=.025
        elif x[0]=='armor' and x[2]<=.03 and x[1]>.1 and x[3]>=.3: x[2]=-.03; x[4]+=.03          # wide VRM shroud lifts above the top edge
        it.append(tuple(x))
    s['items']=it; s['kg']=max(s.get('kg',1.0),1.15 if k not in ('b-z370','b-b460','b-z490','b-b650') else 1.3)
for k in POST: polish_modern(k)
# ---------- keyboard computers: own wedge size, body tone, key colour ----------
def setk(k,**kw): S[k].update(kw)
setk('b-520st',pcb='grey',ar=2.5,cap=86)
S['b-520st']['items']=[(('pgram',)+x[1:5]+('keyk',10)) if x[0]=='pgram' else x for x in S['b-520st']['items']]
setk('b-1040st',pcb='platin',ar=1.9,cap=78)
S['b-1040st']['items']=[(x[:5]+('keyg',)+x[6:]) if x[0] in('keys','pgram') else x for x in S['b-1040st']['items']]+[('blk',.0,.0,.03,1,'grey'),('blk',.97,.0,.03,1,'grey')]
setk('b-c128',pcb='beige',ar=2.3,cap=86)
S['b-c128']['items']=S['b-c128']['items']+[('blk',0,.0,1,.06,'keybr')]
setk('b-a1200',ar=3.1,cap=86)
S['b-a1200']['items']=[('blk',0,.88,1,.12,'beige'),('slot',.62,.91,.30,.04,'slotk')]+[x for x in S['b-a1200']['items'] if x[0]!='hlines' and x[0]!='slot']
setk('b-coco',cap=72)
setk('b-trs80m3',pcb='grey',cap=84)
S['b-trs80m3']['items']=[('blk',0,0,1,.16,'platin')]+S['b-trs80m3']['items'][:2]
setk('b-vic20',ar=2.2,cap=80)
setk('b-800xl',cap=82)
S['b-800xl']['items']=S['b-800xl']['items']+[('blk',.0,.92,1,.08,'hsalu')]
setk('b-ti994a',cap=78)
setk('b-zx80',cap=70); setk('b-zx81',cap=66); setk('b-zxspectrum',cap=76)
setk('b-bbcb',ar=1.9)
setk('b-orchard2p',cap=80)
# ---------- beige systems: different proportions / sizes; Deskpro 386 pair drawn as the open cases in the photo ----------
for k,ar,cap in [('b-deskpro86',2.0,86),('b-pcjr',1.5,66),('b-tandy1000',1.7,80),('b-amiga1000',2.5,86),('b-pc1512',2.0,76),
                 ('b-iigs',2.4,70),('b-a2000',1.6,84),('b-a310',2.6,78),('b-a4000',1.7,80),('b-pm6100',3.0,82),('b-ps2m50',1.4,74),('b-pc9801',1.6,82)]:
    setk(k,ar=ar,cap=cap)
S['b-pcjr']['pcb']='platin'
S['b-deskpro']=dict(ar=1.25,mm=None,cap=86,pcb='beige',kg=1.2,items=[   # 1986 full-size, lid off, top-down
 ('blk',.04,.05,.92,.90,'case_k'),                                     # case floor shadow
 ('blk',.06,.07,.56,.60,'emer'),('chips',.10,.36,.30,.24,'chip',6,3),('zif',.40,.10,.12,.15,None),
 ('slot',.10,.10,.26,.03,'slotk'),('slot',.10,.16,.26,.03,'slotk'),('slot',.10,.22,.26,.03,'slotk'),('slot',.10,.28,.26,.03,'slotk'),
 ('blk',.66,.07,.28,.34,'grey'),('caps',.70,.12,.20,.10,'grey'),('hlines',.68,.26,.24,.12,'slotk',2,False),   # PSU
 ('armor',.66,.46,.28,.47,'hsalu',0,None),('slot',.69,.56,.22,.04,'slotk'),('slot',.69,.78,.22,.04,'slotk'),   # 2 full-height bays
 ('blk',.06,.72,.56,.20,'pwhite'),('slot',.10,.78,.48,.03,'slotg'),('slot',.10,.85,.48,.03,'slotg')])          # ISA cards edge-on
S['b-deskpro386s']=dict(ar=2.0,mm=None,cap=86,pcb='cream',kg=1.2,items=[  # 1988 slimline, lid off, top-down
 ('blk',.03,.06,.94,.88,'case_k'),
 ('blk',.05,.10,.50,.80,'kelly'),('chips',.08,.50,.22,.32,'chip',4,3),('lga',.34,.18,.14,.26,None),
 ('armor',.30,.56,.06,.36,'hsalu',0,None),('slot',.38,.58,.16,.05,'slotk'),('slot',.38,.72,.16,.05,'slotk'),   # riser + flat cards
 ('blk',.58,.10,.16,.80,'grey'),('hlines',.60,.16,.12,.68,'slotk',3,False),                                     # PSU strip
 ('armor',.77,.10,.18,.38,'platin',0,None),('slot',.79,.26,.14,.05,'slotk'),
 ('armor',.77,.52,.18,.38,'platin',0,None),('slot',.79,.68,.14,.05,'slotk')])                                   # 2 half-height bays
# ---------- tan / gold boards: distinct PCB hues + one extra landmark each ----------
for k,p in [('b-440lx','olivetan'),('b-440bx','goldenrod'),('b-mvp3','warmochre'),('b-820','olivetan'),('b-kt7','amberbr')]: S[k]['pcb']=p
S['b-440lx']['items']+= [('caps',.62,.44,.30,.03,'slotbl'),('slot',.52,.10,.06,.30,'slotbr')]
S['b-440bx']['items']+= [('caps',.40,.50,.20,.06,'slotk')]
S['b-mvp3']['items']+= [('hs',.62,.52,.20,.18,'hsalu','fin')]
S['b-amd750']['items']+= [('hs',.40,.48,.12,.12,'hsgold','fin'),('caps',.70,.84,.24,.06,'slotbl')]
S['b-be6']['items']+= [('hs',.20,.60,.16,.14,'hsalu','fin'),('caps',.06,.84,.40,.06,'slotk')]
S['b-820']['items']+= [('caps',.10,.52,.36,.06,'keyr'),('hs',.20,.70,.14,.14,'hsgold','fin')]
S['b-kt7']['items']+= [('caps',.10,.48,.18,.06,'slotbl')]
# ---------- green boards: shade + slot colours ----------
for k,p in [('b-430nx','bluegr'),('b-4dx2','olivegr'),('b-kt266a','olivegr'),('b-8rda','bluegr'),('b-nf3gb','olivegr'),('b-pro133a','bluegr'),('b-915btx','olivegr'),('b-440fx','bluegr')]: S[k]['pcb']=p
S['b-850']['items']=[x if not(x[0]=='slot' and x[5]=='slotw') else x[:5]+('sloty',) for x in S['b-850']['items']]
S['b-kt266a']['items']+= [('caps',.20,.36,.30,.04,'slotbl')]
S['b-5150']['items']+= [('caps',.42,.44,.10,.40,'slotbl')]
# ---------- NeXTcube: crisp edges against the ground ----------
S['b-nextcube']['kg']=1.9
S['b-nextcube']['items']=S['b-nextcube']['items']+[
 ('blk',.06,.06,.88,.025,'hsalu'),('blk',.06,.06,.02,.88,'hscu'),          # warm top/left specular edge
 ('blk',.92,.08,.02,.86,'hsblue'),('blk',.08,.92,.86,.02,'hsblue'),        # cool right/bottom rim
 ('blk',.14,.53,.72,.02,'hsalu'),('slot',.20,.60,.60,.03,'slotk'),         # MO bay lip + slot
 ('hlines',.16,.18,.68,.26,'hsalu',3,False)]                               # front vent grille
# ---- QA fixes (macro regions at 64 px)
setk('b-zxspectrum',cap=86); setk('b-iigs',cap=80)
S['b-iigs']['items']=S['b-iigs']['items']+[('blk',.06,.62,.30,.12,'grey')]
S['b-z490']['items']=S['b-z490']['items']+[('neon',.08,.62,.40,.08,'hsalu')]
S['b-z490']['items']=S['b-z490']['items'][:-1]+[('armor',.06,.56,.66,.12,'hstit',0,None),('neon',.70,.86,.20,.06,'rgbc')]
S['b-z490']['kg']=1.6
