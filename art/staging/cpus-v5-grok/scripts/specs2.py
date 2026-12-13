"""Round-2 redo specs (Andrew Dec 11 audit). Overrides only the 26 flagged keys; every other key keeps its round-1
spec in specs.py. Name map from Andrew's list: c-d965->c-dual (Pentium D 820), lga1155-core->lga1155-core-i7,
lga1150-core->lga1150-core-i7, lga1200-core->lga1200-core-i9, lga1700-core->lga1700-core-i9, lga1851->c-285k,
c-mmx->c-586mmx."""
from pkgs2 import ihs2,cer2
S2={}
M3=[(0,0,22),(0,4,30),(0,8,18),(0,12,26)]      # 4 laser-text lines (abstract bars, varied lengths)
M2=[(0,0,20),(0,4,28),(0,8,16)]
# ---- Socket 478 (35 mm, bright green, rounded lid, vent hole top-left)
S2['c-p4']=lambda:ihs2('c-p4',35,35,'green',[],(.0,.0),amd=0,tri='BL',vent=True,mark=None) if False else ihs2('c-p4',35,35,'green',[(0,1,0)],(.80,.80),tri='BL',vent=True,mark=(12,16,M2),platrad=5,padspec=((.06,.30,2,10),(.90,.30,2,10)))
# ---- LGA775 x3 (37.5 mm, ears at mid-height, notches on L/R near top)
S2['c-p4560']=lambda:ihs2('c-p4560',37.5,37.5,'olive',[(.30,.70,4)],(.72,.70),notches=(('L',.22,3),('R',.22,3)),mark=(8,10,M2),padspec=((.30,.965,16,2),))
S2['c-dual']=lambda:ihs2('c-dual',37.5,37.5,'dkgreen',[(.30,.70,4)],(.72,.70),notches=(('L',.22,3),('R',.22,3)),mark=(8,8,M3),dm=(30,30,6),subbase=.35)
S2['lga775-core2']=lambda:ihs2('lga775-core2',37.5,37.5,'green',[(.30,.70,4)],(.72,.70),notches=(('L',.22,3),('R',.22,3)),mark=(8,12,M3),padspec=((.28,.965,20,2),),subbase=.55)
# ---- LGA1366 (42.5 x 45 mm: larger + taller, big side retention tabs)
S2['c-i7920']=lambda:ihs2('c-i7920',42.5,45,'green',[(.36,.64,7)],(.64,.78),notches=(('L',.14,3),('R',.14,3)),mark=(8,12,M3),padspec=((.30,.97,26,2),),subbase=.5)
# ---- LGA1156 (dark green, long shallow wings, notches high)
S2['c-i7860']=lambda:ihs2('c-i7860',37.5,37.5,'dkgreen',[(.14,.86,3)],(.70,.78),notches=(('L',.12,3),('R',.12,3)),mark=(8,10,M2),padspec=((.25,.965,28,2),),subbase=.6)
# ---- LGA1155 (dark green, wings .24-.76, notches ~1/3, test pads lower edge)
S2['lga1155-core-i7']=lambda:ihs2('lga1155-core-i7',37.5,37.5,'pcb',[(.24,.76,5)],(.72,.76),notches=(('L',.34,3),('R',.34,3)),mark=(8,10,M3),padspec=((.20,.965,10,2),(.62,.965,10,2)),subbase=.42)
# ---- LGA1150 (teal, stepped two-level wings, notches lower)
S2['lga1150-core-i7']=lambda:ihs2('lga1150-core-i7',37.5,37.5,'teal',[(.18,.82,2),(.34,.66,5)],(.74,.74),notches=(('L',.42,3),('R',.42,3)),mark=(8,8,M2),dm=(34,26,6))
# ---- LGA1151 (thin dark substrate, corner-cut IHS, gold pads left edge)
S2['lga1151-core']=lambda:ihs2('lga1151-core',37.5,37.5,'dkgreen',[(.28,.72,4)],(.76,.80),notches=(('L',.30,3),('R',.30,3)),wingcut=5,mark=(8,10,M3),padspec=((.04,.36,2,14),),subbase=.30)
# ---- LGA1200 (blue-green, full-height wings with middle cut-outs, notches at the middle)
S2['lga1200-core-i9']=lambda:ihs2('lga1200-core-i9',37.5,37.5,'blueteal',[(.08,.38,4),(.62,.92,4)],(.74,.80),notches=(('L',.46,3),('R',.46,3)),mark=(8,10,M3),padspec=((.04,.20,2,10),(.93,.66,2,10)),subbase=.5)
# ---- LGA1700 (37.5 x 45 tall, teal, long wings, gold SMD pad clusters at the wing corners)
S2['lga1700-core-i9']=lambda:ihs2('lga1700-core-i9',37.5,45,'teal',[(.16,.84,4)],(.72,.82),notches=(('L',.50,3),('R',.50,3)),
    padspec=((.03,.03,6,6),(.86,.03,6,6),(.03,.90,6,6),(.86,.90,6,6)),mark=(8,10,M3),tri='BL',subbase=.42)
# ---- LGA1851 (37.5 x 45 tall, deeper teal, shorter rounded wings, pad strips mid-sides, pin-1 TL)
S2['c-285k']=lambda:ihs2('c-285k',37.5,45,'blueteal',[(.24,.76,5)],(.70,.84),notches=(('L',.60,3),('R',.60,3)),
    padspec=((.04,.16,3,10),(.89,.06,3,10),(.04,.80,3,10),(.89,.80,3,10)),mark=(8,10,M2),dm=(8,40,6),tri='TL',subbase=.30,platrad=5)
# ---- AMD edge-to-edge IHS with chamfered corners (no ears)
S2['c-a64']=lambda:ihs2('c-a64',40,40,'green',[],None,amd=6,tri='BL',mark=(8,8,M3),dm=(8,30,6),subbase=.5)
S2['c-phenom']=lambda:ihs2('c-phenom',40,40,'olive',[],None,amd=10,tri='TL',mark=(10,10,M2),subbase=.5)
S2['am3-phenom2']=lambda:ihs2('am3-phenom2',40,40,'dkgreen',[],None,amd=4,tri='TL',mark=(8,6,M3),dm=(8,34,6),subbase=.4)
S2['am4-ryzen']=lambda:ihs2('am4-ryzen',40,40,'lgreen2',[],None,amd=3,tri='BL',mark=(8,26,M3),dm=(8,44,6),subbase=.55)
# ---- plain 90s ceramics: stepped edge, braze seam, raised lid, pin-1 index, abstract marking bars per photo
S2['c-386']=lambda:cer2('c-386',37,'cerlil',mark=((.25,.08,.50),(.25,.16,.50),(.06,.50,.55),(.06,.60,.40),(.06,.70,.50),(.06,.80,.35)))
S2['c-486']=lambda:cer2('c-486',44.5,'cergrey','cream',mark=((.30,.06,.36),(.10,.18,.50),(.62,.18,.22),(.20,.52,.40),(.20,.60,.36),(.20,.68,.30),(.20,.78,.42)))
S2['c-486sx']=lambda:cer2('c-486sx',44.5,'char',mark=((.30,.06,.36),(.10,.18,.50),(.62,.18,.20),(.20,.52,.40),(.20,.62,.34),(.20,.72,.30),(.20,.82,.40)),facebase=.42,edgebase=.18)
S2['c-am386']=lambda:cer2('c-am386',37,'cerdk',mark=((.36,.08,.44),(.36,.18,.30),(.36,.28,.40),(.08,.44,.56),(.08,.56,.38),(.08,.66,.42),(.08,.76,.30)),blocks=((.08,.08,8,8),),facebase=.40,edgebase=.15)
S2['c-am5x86']=lambda:cer2('c-am5x86',44.5,'cerpur',mark=((.32,.06,.40),(.32,.14,.30),(.32,.22,.36),(.08,.38,.50),(.08,.48,.62),(.08,.58,.30)),blocks=((.06,.06,10,10),(.66,.70,10,8)),index='tri')
S2['c-p54c']=lambda:cer2('c-p54c',49.5,'cerpur',mark=((.34,.12,.30),(.24,.24,.50),(.22,.56,.46),(.22,.64,.46),(.22,.72,.44),(.22,.80,.40)),index='tri',dot=(.10,.88),facebase=.70)
S2['c-586mmx']=lambda:cer2('c-586mmx',49.5,'cerlil',mark=((.34,.10,.30),(.24,.22,.50),(.24,.32,.40),(.30,.58,.34),(.30,.66,.36),(.30,.74,.30)),index='tri',facebase=.66)
S2['c-k5']=lambda:cer2('c-k5',49.5,'cerlil','cergrey',mark=((.14,.36,.40),(.14,.46,.24),(.14,.56,.44),(.14,.62,.30),(.14,.68,.36),(.14,.74,.28)),blocks=((.60,.10,6,6),(.70,.66,8,10)),index='cut',facebase=.60)
S2['c-c6']=lambda:cer2('c-c6',49.5,'cergrey',mark=((.40,.16,.20),(.38,.30,.30),(.30,.52,.40),(.30,.60,.46),(.30,.68,.36),(.30,.76,.30)),blocks=((.66,.38,8,10),(.16,.52,4,4)),index='tri',facebase=.48,edgebase=.18)
S2['c-68040']=lambda:cer2('c-68040',47.2,'cerpur','cerlil',mark=((.10,.06,.40),(.78,.04,.14),(.78,.10,.14)),blocks=((.06,.06,6,6),),index='cut',facebase=.55)
