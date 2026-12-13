"""Per-board specs, one per reference photo (refs/photos.json). Notes = what the photo shows."""
from tmpl import sbc,retro,modern,kbd,aio,desk
S={}
# ---- 1975-1981 boards and systems ----
S['b-imsai']=dict(ar=1.25,mm=None,pcb='pblue',items=[('blk',0,.40,1,.30,'keyk'),  # front panel (front elevation, photo slightly from above)
  *[('blk',.06+i*.055,.50,.03,.12,'keyr' if (i//3)%2==0 else 'keybl') for i in range(16)],('blk',0,.70,1,.30,'cream'),
  ('blk',.06,.76,.40,.18,'beige'),('blk',.54,.76,.40,.18,'beige'),('slot',.10,.84,.32,.03,'slotk'),('slot',.58,.84,.32,.03,'slotk')])
S['b-altair680']=sbc(1.35,'kelly',[(.10,.30,.55,.40,'chip',6,3),(.70,.30,.22,.25,'chip',2,2)],
  [('blk',.42,.08,.16,.10,'slotw'),('slot',.12,.86,.76,.06,'slotk'),('hs',.72,.62,.18,.18,'hsblk','fin'),('caps',.10,.10,.24,.08,'slotr')],mm=300)
S['b-altair']=sbc(1.7,'kelly',[(.06,.10,.70,.66,'chip',6,5),(.80,.10,.12,.66,'cer',1,6)],fingers=(.12,.76),mm=254)
S['b-orchard1']=sbc(1.6,'kelly',[(.20,.30,.56,.44,'chip',6,4),(.08,.72,.30,.12,'chip',3,1)],
  [('blk',.80,.12,.14,.12,'hsblk'),('caps',.62,.08,.14,.12,'hsblue'),('blk',.56,.82,.18,.08,'zif'),('blk',.04,.10,.10,.80,'phen')],mm=380)
S['b-pet']=aio(1.0,'cream','screen',(.18,.06,.64,.44),[('blk',.04,.60,.92,.36,'beige'),('keys',.48,.66,.44,.26,'keyg',6,4,[]),('blk',.08,.66,.34,.18,'keyk')])
S['b-orchard2']=sbc(.8,'kelly',[(.06,.36,.88,.46,'chip',8,4),(.06,.84,.40,.10,'chip',3,1)],
  [*[('slot',.10+i*.105,.04,.04,.26,'slotk') for i in range(8)],('blk',.60,.86,.30,.08,'slotk')],mm=380)
S['b-trs80']=sbc(1.33,'forest',[(.08,.44,.56,.40,'chip',5,3),(.70,.50,.24,.34,'chip',2,3)],
  [('hs',.08,.08,.26,.22,'hsalu','fin'),('blk',.40,.10,.18,.20,'chip'),('caps',.62,.10,.30,.16,'hsblue'),('slot',.06,.90,.88,.05,'slotk')],mm=330)
S['b-atari800']=kbd(1.15,'beige','keyk',14,5,[(0,13,13,'keyo'),(1,13,13,'keyo'),(2,13,13,'keyo'),(3,13,13,'keyo')],(.06,.50,.78,.44),
  [('blk',.10,.06,.80,.36,'keyk'),*[('blk',.14+i*.19,.08,.14,.32,'keyo') for i in range(4)],('blk',.86,.50,.10,.44,'beige')])
S['b-orchard2p']=kbd(1.0,'beige','keyk',12,4,[],(.10,.66,.80,.28),[('blk',.06,.06,.88,.52,'beige'),('streak',.06,.06,.88,.52,'beige',20,4),('blk',.40,.42,.20,.06,'keyc')])
S['b-ti994']=sbc(2.5,'kelly',[(.30,.18,.40,.60,'chip',4,3)],[('hs',.04,.16,.22,.66,'hsalu','plate'),('hs',.74,.16,.20,.42,'hsalu','plate'),('slot',.74,.66,.20,.14,'slotk')],mm=380)
S['b-vic20']=kbd(2.1,'cream','keybr',16,5,[(0,15,15,'keyo'),(1,15,15,'keyo'),(2,15,15,'keyo'),(3,15,15,'keyo')],(.05,.30,.90,.62))
S['b-coco']=kbd(1.6,'grey','keyk',13,4,[(3,12,12,'keyr')],(.10,.40,.70,.52),[('blk',.84,.20,.12,.40,'keyk'),('blk',.10,.08,.80,.22,'platin')],space=True)
# ---- 1980-1984 ----
S['b-trs80m3']=kbd(1.9,'platin','keyk',15,5,[(1,14,14,'sloty'),(2,14,14,'keyr')],(.04,.18,.72,.70),[('keys',.80,.18,.16,.70,'keyk',3,5,[])])
S['b-zx80']=kbd(1.35,'cream','keybl',10,4,[],(.10,.48,.80,.44),[('blk',.08,.06,.84,.36,'cream'),('streak',.08,.06,.84,.36,'cream',14,4)],space=False)
S['b-5150']=sbc(1.25,'forest',[(.36,.44,.58,.48,'chip',7,4),(.40,.08,.36,.26,'chip',4,2)],
  [*[('slot',.04+i*.055,.08,.03,.48,'slotk') for i in range(5)],('blk',.80,.08,.14,.16,'cer'),('blk',.04,.88,.10,.08,'slotk')],mm=305)
S['b-bbcb']=kbd(1.6,'cream','keyk',14,5,[(0,1,10,'keyr')],(.06,.30,.84,.58),[('blk',.10,.06,.20,.12,'grey')])
S['b-osborne']=aio(1.45,'beige','scrgrn',(.40,.12,.20,.26),[('blk',.06,.12,.30,.30,'beige'),('blk',.64,.12,.30,.30,'beige'),('slot',.08,.24,.26,.04,'slotk'),('slot',.66,.24,.26,.04,'slotk'),('blk',0,.56,1,.42,'grey'),('keys',.08,.62,.84,.30,'keyk',13,3,[])])
S['b-zx81']=kbd(1.15,'case_k','keyk',10,4,[],(.10,.30,.80,.60),[('blk',.08,.08,.84,.16,'case_k'),('blk',.70,.10,.18,.05,'keyr')],space=False)
S['b-ti994a']=kbd(1.7,'platin','keyk',12,4,[],(.06,.42,.62,.50),[('blk',.04,.06,.92,.30,'case_k'),('blk',.74,.42,.22,.30,'platin'),('slot',.76,.52,.18,.06,'slotk')])
S['b-c64']=kbd(2.3,'phen','keybr',16,5,[(0,15,15,'keyc'),(1,15,15,'keyc'),(2,15,15,'keyc'),(3,15,15,'keyc')],(.05,.32,.90,.60),[('streak',0,0,1,.28,'phen',10,3)])
S['b-pc9801']=aio(1.2,'cream','screen',(.20,.04,.60,.36),[('blk',.08,.48,.84,.20,'beige'),('slot',.14,.56,.30,.04,'slotk'),('slot',.54,.56,.30,.04,'slotk'),('keys',.04,.76,.92,.20,'keyc',14,2,[])])
S['b-zxspectrum']=kbd(1.6,'case_k','keyg',10,4,[],(.08,.30,.80,.58),[('stripe',.80,.70,.16,.24)],space=False)
S['b-800xl']=kbd(2.1,'case_k','keyk',15,5,[],(.05,.40,.90,.52),[('blk',.04,.04,.92,.30,'grey'),('blk',.30,.08,.40,.18,'keybr'),('blk',.88,.10,.06,.18,'keyo')])
S['b-portable']=aio(1.3,'cream','scramb',(.10,.10,.30,.30),[('blk',.48,.10,.44,.12,'beige'),('blk',.48,.26,.44,.12,'beige'),('slot',.52,.15,.36,.03,'slotk'),('slot',.52,.31,.36,.03,'slotk'),('blk',.02,.56,.96,.40,'beige'),('keys',.06,.62,.88,.30,'keyc',14,3,[])])
S['b-5160']=sbc(1.38,'forest',[(.36,.40,.58,.52,'chip',7,5),(.40,.06,.30,.28,'chip',4,2)],
  [*[('slot',.04+i*.04,.06,.024,.56,'slotk') for i in range(8)],('blk',.80,.06,.14,.14,'cer'),('blk',.04,.88,.08,.08,'slotk')],mm=305)
S['b-orchard2e']=sbc(.95,'kelly',[(.06,.40,.88,.40,'chip',7,3),(.06,.84,.50,.10,'chip',4,1)],
  [*[('slot',.10+i*.11,.04,.04,.28,'slotk') for i in range(7)],('slot',.86,.10,.10,.04,'slotk'),('blk',.70,.84,.20,.08,'cerp')],mm=380)
S['b-lisa']=aio(1.25,'beige','screen',(.06,.08,.50,.46),[('blk',.62,.10,.32,.18,'beige'),('slot',.66,.18,.24,.04,'slotk'),('blk',.04,.66,.92,.30,'beige'),('keys',.08,.70,.84,.22,'keyc',14,2,[])])
S['b-deskpro86']=desk(1.5,'cream',[(.50,.30,.40,.14,'beige'),(.50,.48,.40,.14,'beige')],[('blk',.06,.30,.10,.52,'platin'),('blk',.06,.06,.88,.14,'cream'),('caps',.20,.80,.10,.04,'keyr')])
S['b-cpc464']=kbd(2.2,'case_k','keyk',14,5,[(1,13,13,'keyr'),(0,0,13,'keyk'),(4,12,13,'keybl')],(.04,.20,.62,.72),
  [('keys',.68,.20,.10,.72,'keybl',2,5,[]),('blk',.80,.20,.18,.70,'grey'),('slot',.82,.40,.14,.06,'slotk'),*[('blk',.81+i*.035,.70,.025,.06,'keyr') for i in range(4)]])
S['b-at']=sbc(1.33,'forest',[(.06,.06,.36,.56,'chip',5,6),(.06,.66,.88,.28,'chip',9,2)],
  [*[('slot',.48,.06+i*.065,.48,.035,'slotk') for i in range(8)],('blk',.44,.62,.12,.10,'cer'),('batt',.62,.64,.06)],mm=330)
S['b-pcjr']=aio(1.0,'cream','screen',(.16,.04,.68,.40),[('blk',.08,.56,.84,.18,'beige'),('slot',.40,.62,.36,.04,'slotk'),('blk',.10,.80,.80,.16,'cream'),('keys',.14,.82,.72,.12,'keyc',12,2,[])])
S['b-mac128']=sbc(1.2,'kelly',[(.10,.10,.80,.24,'chip',8,2),(.10,.70,.80,.22,'chip',8,2)],[('blk',.20,.40,.60,.22,'cerp'),('chip',.24,.44,.06,.06,'chip')],mm=300)
S['b-tandy1000']=desk(1.6,'cream',[(.50,.18,.44,.20,'beige')],[('blk',.04,.18,.40,.10,'beige'),('blk',.04,.70,.30,.18,'beige'),('caps',.08,.74,.20,.08,'keyr'),('blk',.88,.46,.06,.06,'keyr')])
S['b-520st']=kbd(2.3,'platin','keyg',16,5,[(0,0,9,'keyg')],(.04,.20,.74,.70),[('keys',.80,.20,.16,.70,'keyg',3,5,[])])
S['b-c128']=kbd(2.4,'beige','keyc',18,5,[],(.04,.24,.72,.68),[('keys',.80,.24,.16,.68,'keyc',3,5,[]),('blk',.04,.06,.92,.12,'cream')])
S['b-amiga1000']=aio(1.25,'cream','scrblue',(.20,.04,.60,.36),[('blk',.04,.48,.92,.20,'cream'),('slot',.62,.56,.28,.04,'slotk'),('blk',.04,.76,.92,.20,'cream'),('keys',.08,.78,.84,.16,'keyc',15,2,[])])
S['b-turbopc']=sbc(1.33,'forest',[(.06,.50,.50,.40,'chip',5,3),(.62,.50,.32,.40,'chip',3,3)],
  [('blk',.30,.06,.16,.10,'zif'),('blk',.50,.06,.16,.10,'zif'),('blk',.34,.24,.26,.16,'cerp'),('blk',.40,.28,.14,.08,'cer'),*[('slot',.70,.06+i*.08,.26,.04,'slotk') for i in range(5)]],mm=305)
S['b-1040st']=kbd(2.3,'beige','keyc',16,5,[(0,0,9,'keyc')],(.04,.20,.74,.70),[('keys',.80,.20,.16,.70,'keyc',3,5,[]),('blk',.04,.04,.30,.10,'keyk')])
S['b-neat']=sbc(1.69,'forest',[(.40,.30,.54,.60,'chip',8,4),(.06,.06,.32,.20,'chip',4,2)],
  [*[('slot',.06,.32+i*.075,.30,.04,'slotk') for i in range(8)],('blk',.52,.08,.12,.16,'chip'),('batt',.86,.08,.07)],mm=330)
S['compaq-deskpro386']=dict(ar=1.25,mm=None,pcb='grey',items=[('blk',.06,.08,.88,.84,'kelly'),('hs',.56,.12,.34,.46,'hsalu','fin'),('blk',.10,.12,.36,.34,'pwhite'),('blk',.10,.62,.80,.26,'hsalu'),
  ('chips',.40,.50,.14,.10,'chip',2,1),('caps',.14,.66,.70,.18,'keyk')])
S['b-pc1512']=aio(.95,'cream','screen',(.14,.04,.72,.46),[('blk',.04,.64,.92,.30,'cream'),('blk',.10,.70,.34,.12,'pwhite'),('blk',.54,.70,.34,.12,'pwhite'),('slot',.12,.75,.30,.03,'slotk'),('slot',.56,.75,.30,.03,'slotk')])
S['b-iigs']=aio(1.15,'platin','screen',(.16,.04,.56,.38),[('blk',.10,.50,.68,.14,'platin'),('blk',.80,.40,.18,.24,'platin'),('slot',.82,.46,.14,.03,'slotk'),('blk',.04,.72,.70,.22,'pwhite'),('keys',.08,.74,.62,.18,'keyc',13,2,[])])
S['b-macplus']=aio(.85,'cream','screen',(.18,.08,.56,.32),[('slot',.48,.54,.24,.03,'slotk'),('blk',.04,.72,.92,.24,'beige'),('keys',.08,.74,.84,.18,'keyc',12,2,[])])
S['b-a2000']=desk(1.8,'beige',[(.56,.16,.38,.16,'cream'),(.56,.38,.38,.16,'cream')],[('blk',.06,.70,.88,.20,'cream'),('caps',.08,.20,.10,.04,'keyr')])
S['b-a500']=dict(ar=1.5,mm=None,pcb='pwhite',items=[('blk',.04,.06,.62,.88,'kelly'),('chips',.08,.30,.50,.40,'chip',5,3),('blk',.10,.12,.20,.12,'chip'),('slot',.06,.80,.56,.06,'slotk'),('blk',.70,.40,.24,.40,'cream'),('io',.30,.06,.30,.06)])
S['b-ps2m30']=sbc(1.15,'forest',[(.10,.40,.40,.30,'chip',3,2),(.56,.44,.36,.40,'chip',3,3)],[('blk',.12,.10,.24,.20,'chip'),('blk',.48,.08,.20,.16,'pwhite'),('blk',.10,.80,.30,.10,'slotr'),('caps',.74,.08,.18,.12,'slotk')],mm=280)
S['b-ps2m50']=desk(1.6,'grey',[(.40,.20,.44,.18,'platin')],[('blk',.06,.20,.24,.30,'platin'),('blk',.04,.62,.92,.30,'platin'),('caps',.10,.70,.80,.16,'grey')])
S['b-a310']=aio(1.0,'cream','screen',(.18,.04,.64,.42),[('blk',.08,.54,.84,.14,'cream'),('slot',.50,.60,.30,.03,'slotk'),('blk',.02,.74,.96,.22,'beige'),('keys',.06,.76,.88,.18,'keyc',14,2,[(0,1,10,'keyr')])])
# ---- 1987-1995 boards ----
S['b-mac2']=sbc(1.26,'kelly',[(.40,.10,.50,.30,'chip',5,2),(.40,.70,.30,.20,'chip',3,1)],
  [*[('slot',.04+i*.055,.10,.03,.78,'slotk') for i in range(6)],('blk',.48,.46,.14,.16,'cer'),*[('slot',.74,.44+i*.06,.20,.03,'slotw') for i in range(4)]],mm=330)
S['b-deskpro486']=sbc(2.2,'forest',[(.40,.12,.50,.36,'chip',6,2),(.40,.60,.30,.28,'chip',3,2)],[('blk',.10,.14,.22,.52,'chip'),('blk',.14,.24,.14,.30,'cer'),('slot',.04,.86,.92,.08,'gpin'),('caps',.76,.60,.18,.26,'keyk')],mm=330)
S['b-nextcube']=aio(1.3,'case_k','screen',(.52,.06,.40,.40),[('blk',.04,.10,.40,.62,'case_k'),('streak',.04,.10,.40,.62,'case_k',12,3),('blk',.10,.80,.80,.16,'case_k'),('keys',.12,.82,.76,.12,'keyk',14,2,[])])
S['b-vlb']=retro(1.07,'ochre',['slotk','slotk','slotk','slotk','slotk'],('zif',.60,.08,.26),(.62,.56,.34,.30,4,'slotw',False),
  [('slot',.04,.06,.08,.40,'slotbr'),('slot',.14,.06,.08,.40,'slotbr'),('slot',.24,.06,.08,.40,'slotbr'),('chips',.40,.36,.18,.16,'chip',3,2)],slot_area=(.04,.06,.34,.86),vert=True)
S['b-420tx']=retro(1.25,'phen',['slotw','slotw','slotw','slotk','slotk','slotk'],('zif',.62,.08,.22),(.62,.50,.34,.20,4,'slotw',False),[('hs',.40,.20,.14,.14,'hsalu','fin'),('chips',.40,.52,.18,.12,'chip',2,2)],mm=305)
S['b-a1200']=kbd(2.0,'cream','keyg',16,5,[(0,0,9,'keyg')],(.06,.18,.88,.62),[('blk',.06,.84,.88,.10,'cream'),('slot',.40,.86,.20,.04,'slotk')])
S['b-a4000']=aio(1.15,'cream','scrblue',(.20,.04,.60,.36),[('blk',.04,.48,.92,.22,'cream'),('slot',.60,.54,.30,.04,'slotk'),('slot',.60,.62,.30,.04,'slotk'),('blk',.04,.76,.92,.20,'beige'),('keys',.08,.78,.84,.16,'keyc',15,2,[])])
S['b-4dx2']=dict(ar=1.5,mm=None,pcb='kelly',notch=[(.0,.62,.36,.38)],items=[('blk',.40,.10,.20,.24,'chip'),('chips',.10,.10,.24,.40,'chip',2,3),('chips',.64,.12,.30,.30,'chip',3,2),('slot',.40,.88,.36,.06,'slotk'),('caps',.70,.56,.20,.20,'keyk'),('io',.92,.40,.06,.30)])
S['b-430lx']=retro(1.5,'emer',['slotw','slotw','slotw','slotk','slotk','slotk'],('cpu',.66,.54,.20,'cer'),(.70,.06,.26,.30,4,'slotw',False),[('chips',.36,.20,.24,.14,'chip',3,2),('blk',.40,.08,.10,.08,'chip')],slot_area=(.04,.48,.56,.48))
S['b-430nx']=retro(1.33,'forest',['slotw','slotw','slotw','slotbr','slotk','slotk'],('zif',.66,.48,.22),(.20,.04,.40,.10,2,'slotw',False),[('chips',.30,.20,.30,.18,'chip',4,2),('blk',.70,.08,.14,.10,'chip')],slot_area=(.06,.40,.54,.54),vert=True)
S['b-nxvl']=retro(1.33,'forest',['slotk','slotk','slotk','slotk','slotw','slotw'],('zif',.18,.40,.18),(.04,.08,.30,.24,4,'slotw',False),[('zif',.40,.40,.12,.14),('chips',.12,.72,.30,.20,'chip',3,2)],slot_area=(.56,.06,.40,.88),vert=True)
S['b-pm6100']=aio(1.25,'platin','screen',(.20,.04,.60,.38),[('blk',.04,.50,.92,.20,'platin'),('slot',.60,.58,.28,.03,'slotk'),('blk',.04,.76,.92,.20,'pwhite'),('keys',.08,.78,.84,.16,'keyc',15,2,[])])
S['b-430fx']=retro(1.33,'kelly',['slotw','slotw','slotw','slotw','slotk','slotk','slotk'],('cpu',.68,.56,.20,'cerp'),(.62,.06,.34,.26,4,'slotk',False),[('chips',.36,.40,.24,.12,'chip',3,1),('batt',.50,.06,.07)],slot_area=(.04,.14,.56,.80))
S['b-440fx']=retro(.95,'forest',['slotw','slotw','slotw','slotk','slotk'],('fan',.08,.10,.30,'hsblk'),(.54,.06,.40,.24,3,'slotk',False),[('io',.04,.40,.06,.30),('chips',.50,.40,.26,.12,'chip',2,1)],slot_area=(.14,.58,.80,.38))
S['b-430tx']=retro(1.6,'emer',['slotw','slotw','slotw','slotk'],('fan',.04,.08,.34,'hsblue'),(.42,.06,.06,.80,2,'slotk',True),[('chips',.50,.40,.10,.20,'chip',1,2)],slot_area=(.62,.06,.34,.88),vert=True)
# ---- 1997-2004 ----
S['b-440lx']=retro(.95,'ochre',['slotk','slotw','slotw','slotw','slotw','slotbr'],('slot1',.52,.10,.06,'slotbr'),(.62,.48,.32,.40,3,'slotk',True),[('chips',.30,.40,.16,.12,'chip',2,1),('io',.86,.04,.10,.36)],slot_area=(.04,.06,.42,.86),vert=True)
S['b-440bx']=retro(1.3,'ochre',['slotk','slotw','slotw','slotw','slotw','slotbr'],('slot1',.66,.10,.04,'slotk'),(.40,.60,.50,.20,3,'slotg',False),[('chips',.44,.30,.14,.14,'chip',1,1),('io',.90,.10,.08,.40),('slot',.60,.86,.30,.05,'slotk')],slot_area=(.04,.06,.32,.88),vert=True)
S['b-imac']=aio(1.0,'bondi','screen',(.18,.10,.64,.46),[('blk',.10,.66,.80,.10,'bondi'),('blk',.10,.80,.80,.16,'pwhite'),('keys',.14,.82,.72,.12,'keyk',12,2,[])])
S['b-mvp3']=retro(1.1,'ochre',['slotk','slotk','slotw','slotw','slotw','slotbr'],('zif',.60,.48,.24),(.60,.06,.34,.30,3,'slotk',False),[('chips',.36,.30,.14,.12,'chip',1,1),('caps',.40,.46,.14,.10,'keyk')],slot_area=(.04,.06,.46,.88),vert=True)
S['b-amd750']=retro(1.5,'ochre',['slotk','slotk','slotw','slotw','slotw','slotw','slotbr'],('slot1',.52,.10,.06,'slotk'),(.70,.40,.26,.40,3,'slotk',True),[('blk',.40,.38,.10,.18,'pwhite'),('io',.88,.04,.10,.30)],slot_area=(.04,.06,.36,.88),vert=True)
S['b-be6']=retro(1.5,'phen',['slotk','slotw','slotw','slotw','slotw','slotw','slotbr'],('slot1',.06,.12,.40,'slotk'),(.06,.24,.40,.22,3,'slotk',False),
  [('blk',.24,.52,.10,.10,'hsgold'),('io',.20,.86,.28,.10),('blk',.04,.86,.12,.10,'slotp')],slot_area=(.52,.06,.44,.88),vert=True)
S['b-bp6']=retro(.75,'ochre',['slotw','slotw','slotw','slotw','slotw','slotbr'],('zif',.08,.06,.26),(.70,.06,.26,.40,3,'slotk',True),[('zif',.38,.06,.26,.26),('hs',.30,.44,.16,.12,'hsgold','fin'),('io',.02,.40,.08,.20)],slot_area=(.06,.56,.80,.40))
S['b-820']=retro(1.3,'ochre',['slotw','slotw','slotw','slotw','slotbr'],('slot1',.10,.12,.40,'hsblk'),(.10,.30,.40,.18,2,'slotbl',False),[('hs',.12,.06,.36,.06,'hsblk','fin'),('io',.02,.10,.06,.40)],slot_area=(.54,.06,.42,.88),vert=True)
S['b-kt7']=retro(2.0,'phen',['slotw','slotw','slotw','slotw','slotw','slotbr'],('zif',.10,.16,.14),(.30,.10,.20,.34,3,'slotk',True),[('io',.04,.70,.30,.24),('blk',.12,.74,.08,.12,'slotp'),('hs',.30,.52,.08,.12,'hsalu','fin')],slot_area=(.56,.06,.40,.88),vert=True)
S['b-815e']=retro(.75,'pblue',['slotw','slotw','slotw','slotbr'],('zif',.12,.64,.30),(.04,.08,.30,.40,2,'slotk',True),[('io',.30,.02,.40,.10),('chips',.48,.40,.14,.10,'chip',1,1)],slot_area=(.62,.50,.34,.46),vert=True)
S['b-pro133a']=retro(.7,'kelly',['slotbr','slotw','slotw','slotw','slotw','slotw'],('zif',.24,.06,.28),('slot1',0,0,0,'slotk') and (.60,.06,.30,.30,3,'slotk',True),
  [('slot',.28,.26,.30,.04,'slotk'),('io',.02,.06,.12,.30),('chips',.40,.38,.14,.08,'chip',1,1)],slot_area=(.06,.48,.80,.48))
S['b-845']=retro(1.0,'pblue',['slotbr','slotw','slotw','slotw'],('fan',.24,.06,.36,'hsblk'),(.70,.06,.26,.42,2,'slotk',True),[('io',.02,.10,.14,.40),('hs',.30,.48,.14,.12,'hsblk','fin')],slot_area=(.10,.64,.80,.32))
S['b-850']=retro(.84,'kelly',['slotbr','slotw','slotw','slotw','slotw','slotw'],('zif',.24,.08,.28),(.62,.06,.32,.40,4,'slotk',True),[('io',.02,.04,.14,.30),('hs',.30,.40,.14,.10,'hsalu','fin')],slot_area=(.06,.54,.80,.42))
S['b-kt266a']=retro(.82,'kelly',['slotbr','slotw','slotw','slotw','slotw','slotw'],('zif',.24,.06,.28),(.64,.06,.24,.40,3,'slotk',True),[('io',.02,.04,.14,.30),('slot',.90,.50,.06,.20,'slotbl'),('hs',.30,.42,.12,.08,'hsalu','fin')],slot_area=(.06,.54,.78,.42))
S['b-8rda']=retro(.83,'kelly',['slotbr','slotw','slotw','slotw','slotw'],('fan',.28,.20,.44,'hsorg'),(.80,.04,.16,.40,3,'slotk',True),[('io',.02,.04,.14,.36),('slot',.16,.06,.10,.05,'slotr')],slot_area=(.06,.62,.70,.34))
S['b-ic7']=modern('pmaroon','zif',ar=.8,dimm=('slotbl','slotbl','slotbl','slotbl'),pcie=('slotbr','pci','pci','pci','pci','pci'),io='hsalu',vrm='hsalu',chip='hscu',m2=0)
S['b-875p']=modern('pblack','zif',ar=.8,dimm=('slotbl','slotk','slotbl','slotk'),pcie=('slotbr','pci','pci','pci','pci','pci'),io='hsalu',vrm='hsalu',chip='hsalu',m2=0,rot=1)
S['b-k8t800']=modern('cream','zif',ar=1.6,dimm=('slotbl','slotk','slotbl'),pcie=('slotbr','pci','pci','pci','pci'),io='hsalu',vrm='cream',chip='hsalu',m2=0,rot=1,sockr='slotg')
S['b-915btx']=modern('kelly','lga',ar=.82,dimm=('slotbl','slotk','slotbl','slotk'),pcie=('slotk','x1','pci','x1','pci'),io='hsalu',vrm='kelly',chip='hsalu',m2=0)
S['b-nf3gb']=modern('kelly','zif',ar=1.5,dimm=('slotk','slotk','slotk'),pcie=('slotbr','pci','pci','pci','pci'),io='hsalu',vrm='kelly',chip='hsblk',m2=0,rot=1)
S['b-nf3']=modern('forest','zif',ar=.8,dimm=('slotbl','slotbl','slotk'),pcie=('slotbr','pci','pci','pci','pci'),io='hsalu',vrm='forest',chip='hsgold',m2=0)
# ---- 2004-2012 ----
S['b-nf4']=modern('pblack','zif',dimm=('slotbl','slotk','slotbl','slotk'),pcie=('slotbl','x1','pci','slotbl','pci'),io='hsalu',vrm='hscu',chip='hscu',m2=0,extra=[('hs',.60,.42,.06,.30,'hscu','pipe')])
S['b-945p']=modern('pblue','lga',dimm=('slotbl','slotk','slotbl','slotk'),pcie=('slotk','x1','pci','pci','pci'),io='hsalu',vrm='pblue',chip='hsalu',m2=0,rot=1,extra=[('hs',.36,.40,.24,.12,'hsalu','fin')])
S['b-lanparty']=modern('pblack','zif',ar=.81,dimm=('sloty','sloto','sloty','sloto'),pcie=('sloty','x1','sloty','sloty','sloty'),io='hsalu',vrm='hsalu',chip='hsalu',m2=0,sockr='sloty')
S['b-p965']=modern('pblue','lga',ar=.75,dimm=('sloty','slotr','sloty','slotr'),pcie=('slotbl','x1','pci','slotk','pci'),io='hsalu',vrm='hsgold',chip='hsgold',m2=0,rot=1)
S['amd-790fx']=modern('pblack','am',dimm=('slotbl','slotw','slotbl','slotw'),pcie=('slotw','x1','slotbl','slotw','pci'),io='hsalu',vrm='hsalu',chip='hsblue',m2=0,sockr='pwhite')
S['b-p35']=modern('pblue','lga',ar=.72,dimm=('sloto','sloty','sloto','sloty'),pcie=('slotbl','x1','pci','x1','pci','pci'),io='hsalu',vrm='hsgold',chip='hsgold',m2=0,rot=1)
S['b-p45']=modern('pblue','lga',ar=1.0,dimm=('slotr','sloty','slotr','sloty'),pcie=('slotbl','x1','slotbl','pci','pci'),io='hsalu',vrm='hscu',chip='hscu',m2=0,rot=1,extra=[('hs',.40,.20,.04,.40,'hscu','pipe'),('hs',.22,.38,.40,.05,'hscu','pipe')])
S['b-x48']=modern('pblack','lga',dimm=('slotbl','sloty','slotbl','sloty'),pcie=('sloty','x1','slotbl','pci','sloty'),io='hsalu',vrm='hscu',chip='hscu',m2=0)
S['b-x58']=modern('pblack','lga',ar=.75,dimm=('slotbl','pwhite','slotbl','pwhite','slotbl','pwhite'),pcie=('slotr','slotbl','slotr','pci','slotbl'),io='hsalu',vrm='hsgold',chip='hsgold',m2=0)
S['b-p55']=modern('pblack','lga',dimm=('slotk','slotg','slotk','slotg'),pcie=('slotk','x1','slotg','pci','slotk'),io='hsalu',vrm='hsalu',chip='hsalu',m2=0,style='strip')
S['b-x58c']=modern('pblack','lga',form='eatx',dimm=('slotk','slotr','slotk','slotr','slotk','slotr'),pcie=('slotr','slotr','slotr','slotr','slotr'),io='hsalu',vrm='hsblk',chip='hsblk',m2=0)
S['b-890fx']=modern('pblue','am',dimm=('slotbl','pwhite','slotbl','pwhite'),pcie=('slotbl','pwhite','slotbl','pwhite','pci'),io='hsalu',vrm='hsblue',chip='hsblue',m2=0,sockr='pwhite')
S['b-h55']=modern('pnavy','lga',form='matx',dimm=('slotbl','pwhite','slotbl','pwhite'),pcie=('slotbl','x1','pci','x1'),io='hsalu',vrm='hsalu',chip='hsblue',m2=0)
S['b-990fx']=modern('pblack','am',dimm=('slotg','slotk','slotg','slotk'),pcie=('slotg','x1','slotk','x1','slotg'),io='hsalu',vrm='hsblk',chip='hsblk',m2=0,sockr='slotk',rot=1)
S['b-h67']=modern('pnavy','lga',form='matx',dimm=('slotbl','slotbl','slotbl','slotbl'),pcie=('slotbl','x1','pci','x1'),io='hsalu',vrm='pnavy',chip='hsalu',m2=0)
S['b-p67']=modern('pblack','lga',dimm=('slotbl','slotk','slotbl','slotk'),pcie=('slotbl','x1','slotbl','x1','pci'),io='hsalu',vrm='hsblue',chip='hsblue',m2=0,style='msi')
S['b-z68']=modern('pblue','lga',ar=.78,dimm=('pwhite','slotbl','pwhite','slotbl'),pcie=('slotbl','pwhite','slotbl','pci','pci'),io='hsalu',vrm='hsblue',chip='hsalu',m2=0)
S['b-z77']=modern('pblack','lga',dimm=('slotbl','slotk','slotbl','slotk'),pcie=('slotbl','x1','slotbl','x1','slotk'),io='hsalu',vrm='hsblk',chip='hsblk',m2=0,extra=[('hs',.62,.68,.04,.20,'hsblue','plate')],style='msi')
S['b-h87']=modern('pblack','lga',dimm=('sloty','slotk','sloty','slotk'),pcie=('slotk','x1','slotk','x1','slotk'),io='hsalu',vrm='hsgold',chip='hsgold',m2=0,rot=1)
S['b-z87']=modern('pblack','lga',dimm=('slotk','slotk','slotk','slotk'),pcie=('slotbl','x1','slotbl','x1','slotk'),io='hsalu',vrm='hsblue',chip='hsblue',m2=0,style='asrock',acc='hsblue')
S['b-z97']=modern('pblack','lga',dimm=('slotk','slotg','slotk','slotg'),pcie=('slotg','x1','slotg','x1','slotk'),io='hswht',vrm='hswht',chip='hswht',m2=1,armor='hswht',style='giga')
S['b-z170i']=modern('pblack','lga',form='itx',dimm=('slotk','slotk'),pcie=('slotr',),io='hsblk',vrm='hsred',chip='hsred')
S['b-b150']=modern('pblack','lga',ar=.82,dimm=('slotk','slotg','slotk','slotg'),pcie=('slotr','x1','slotk','x1','slotk'),io='hsblk',vrm='hsred',chip='hsred',armor='hsred',style='rog',acc='slotr')
S['b-z170']=modern('pblack','lga',dimm=('slotk','slotg','slotk','slotg'),pcie=('hsalu','x1','hsalu','x1','slotk'),io='hsblk',vrm='hsgold',chip='hsblk',armor='hsgold',style='strip')
S['b-zenith']=modern('pblack','tr4',form='eatx',dimm=('slotk','slotg','slotk','slotg','slotk','slotg','slotk','slotg'),pcie=('hsalu','x1','hsalu','hsalu'),io='hsblk',vrm='hsblk',chip='hsblk',armor='hsblk',extra=[('hs',.66,.62,.30,.30,'rgbp','plate')],style='rog',acc='rgbp')
S['b-a320']=modern('pblack','am',form='matx',dimm=('slotk','slotk'),pcie=('slotk','x1','pci'),io='hsblk',vrm='hsalu',chip='hsalu',m2=1,sockr='pwhite',armor='hswht',deco=7)
S['b-b350']=modern('pblack','am',form='matx',dimm=('slotr','slotk','slotr','slotk'),pcie=('slotr','x1','slotk','x1'),io='hsblk',vrm='hsblk',chip='hsblk',sockr='slotk',armor='hsblk',style='msi',acc='slotr')
S['b-x370']=modern('pwhite','am',dimm=('pwhite','slotg','pwhite','slotg'),pcie=('hsalu','x1','hsalu','x1','pwhite'),io='hswht',vrm='hswht',chip='hswht',sockr='pwhite',armor='hsblk',style='msi')
S['b-x399']=modern('pblack','tr4',form='eatx',dimm=('slotk','slotg','slotk','slotg','slotk','slotg','slotk','slotg'),pcie=('hsalu','x1','hsalu','hsalu'),io='rgbp',vrm='hsblk',chip='hsalu',armor='hsalu',style='aorus',acc='rgbp')
S['b-z270']=modern('pblack','lga',dimm=('slotk','slotg','slotk','slotg'),pcie=('hsalu','x1','slotk','x1','slotk'),io='hswht',vrm='hsblk',chip='hsalu',armor='hswht',deco=11)
S['b-z370']=modern('pblack','lga',dimm=('slotk','slotg','slotk','slotg'),pcie=('hsalu','x1','hsalu','x1','slotk'),io='hsred',vrm='hsblk',chip='hsred',armor='hsblk',style='asrock',acc='slotr')
S['b-b450']=modern('pblack','am',form='matx',dimm=('slotk','slotg','slotk','slotg'),pcie=('hsalu','x1','slotk','x1'),io='hsblk',vrm='hsblk',chip='hsalu',sockr='slotk',style='msi')
S['b-x470']=modern('pblack','am',dimm=('sloto','slotk','sloto','slotk'),pcie=('hsalu','x1','hsalu','x1','slotk'),io='hsblk',vrm='hsorg',chip='hsalu',sockr='slotk',armor='hsorg',style='aorus',acc='hsorg')
S['b-b360']=modern('pblack','lga',form='matx',dimm=('slotk','slotg','slotk','slotg'),pcie=('slotk','x1','slotk','x1'),io='hsblk',vrm='hsalu',chip='hsalu',deco=7)
S['b-z390']=modern('pblack','lga',dimm=('slotk','slotg','slotk','slotg'),pcie=('hsalu','x1','slotk','x1','hsalu'),io='hsblk',vrm='hsblk',chip='hsalu',armor='hsalu',deco=13)
S['b-x570']=modern('pblack','am',dimm=('slotk','slotg','slotk','slotg'),pcie=('hsalu','x1','hsalu','x1','slotk'),io='hsblk',vrm='hsblk',chip='hspur',sockr='slotk',armor='hsblk',extra=[('hs',.04,.20,.10,.10,'rgbp','plate')],style='rog',acc='rgbp')
S['b-b550']=modern('pblack','am',dimm=('slotk','slotg','slotk','slotg'),pcie=('hsalu','x1','slotk','x1','slotk'),io='hsblk',vrm='hsblk',chip='hsorg',sockr='slotk',armor='hsblk',style='aorus',acc='hsorg')
S['b-b550i']=modern('pblack','am',form='itx',dimm=('slotk','slotk'),pcie=('hsalu',),io='hsalu',vrm='hsalu',chip='hsalu',sockr='slotk')
S['b-b460']=modern('pblack','lga',form='matx',dimm=('slotk','slotk','slotk','slotk'),pcie=('slotk','x1','slotk'),io='hsblk',vrm='hsalu',chip='hsblk',extra=[('hs',.04,.20,.10,.20,'keygr','plate')],style='strip',acc='keygr')
S['b-z490']=modern('pblack','lga',form='itx',dimm=('slotk','slotk'),pcie=('hsalu',),io='hsblk',vrm='hsblk',chip='hsalu')
S['b-b560']=modern('pblack','lga',dimm=('slotk','slotg','slotk','slotg'),pcie=('hsalu','x1','slotk','x1','slotk'),io='hsblk',vrm='hsblk',chip='hsblk',armor='hsblk',extra=[('hs',.02,.20,.08,.10,'rgbp','plate')],style='rog',acc='rgbp')
S['b-z590']=modern('pblack','lga',form='matx',dimm=('slotk','slotg','slotk','slotg'),pcie=('hsalu','x1','slotk'),io='hsblk',vrm='hsalu',chip='hsalu',armor='hsalu',style='msi')
S['b-z690']=modern('pblack','lga',ar=.78,dimm=('slotk','slotg','slotk','slotg'),pcie=('hsalu','x1','hsalu','slotk'),io='hsblk',vrm='hsblk',chip='hsblk',armor='hsblk',extra=[('hs',.94,.30,.04,.50,'rgbc','plate')],style='asrock',acc='rgbc')
S['b-z690d4']=modern('pblack','lga',dimm=('slotk','slotk','slotk','slotk'),pcie=('hsalu','x1','slotk','slotk'),io='hsblk',vrm='hsblk',chip='hsblk',armor='hsalu',style='giga')
S['b-z790i']=modern('pblack','lga',form='itx',dimm=('slotk','slotk'),pcie=('hsalu',),io='hsalu',vrm='hsblk',chip='rgbp')
S['b-b650']=modern('pblack','am5',form='matx',dimm=('slotk','slotg','slotk','slotg'),pcie=('hsalu','x1','slotk'),io='hsblk',vrm='hsblk',chip='hsblk',armor='hsblk',style='msi',acc='slotr')
S['b-x670e']=modern('pblack','am5',dimm=('slotk','slotg','slotk','slotg'),pcie=('hsalu','-','hsalu','-','hsalu'),io='hswht',vrm='hswht',chip='hswht',armor='hswht',style='aorus')
S['b-b660']=modern('pwhite','lga',form='matx',dimm=('slotg','pwhite','slotg','pwhite'),pcie=('hsalu','x1','slotg'),io='hswht',vrm='hswht',chip='hswht',armor='hsalu',extra=[('hs',.94,.20,.04,.60,'rgbc','plate')],style='asrock',acc='rgbc')
S['b-h610']=modern('pblack','lga',form='matx',ar=.7,dimm=('slotk','slotk'),pcie=('slotk','x1','slotk'),io='hsblk',vrm='pblack',chip='hsalu',m2=0,deco=9,style='strip')
S['b-z790']=modern('pblack','lga',dimm=('slotk','slotg','slotk','slotg'),pcie=('hsalu','-','hsalu','x1','slotk'),io='hsblk',vrm='hsblk',chip='hsblk',armor='hsalu',extra=[('hs',.20,.90,.40,.05,'hsorg','plate')],style='aorus',acc='hsorg')
S['b-a620']=modern('pblack','am5',form='matx',dimm=('slotk','slotk'),pcie=('slotk','x1','slotk'),io='hsalu',vrm='hsalu',chip='hsalu',m2=0,style='strip')
S['b-x870e']=modern('pblack','am5',dimm=('slotk','slotg','slotk','slotg'),pcie=('hsalu','-','hsalu','x1'),io='hsblk',vrm='hsblk',chip='hsalu',armor='hsalu',extra=[('hs',.94,.40,.04,.40,'rgbc','plate')],style='giga',acc='rgbc')
S['b-z890']=modern('pblack','lga',form='eatx',dimm=('slotk','slotg','slotk','slotg'),pcie=('hsalu','-','slotk'),io='rgbc',vrm='hsblk',chip='rgbp',armor='rgbp',extra=[('hs',.06,.72,.86,.20,'rgbp','plate')],style='asrock',acc='rgbc')

for k in ['b-imsai','b-altair','b-ti994a','b-lisa','b-cpc464','b-pcjr','b-pc1512','b-iigs','b-a500','b-a310','b-vlb','b-be6','b-820']: S[k]['kg']=1.8
# self-audit fixes (round 1 QA): key light and 64 px landmarks
S['b-lisa']['kg']=2.6; S['b-pc1512']['kg']=2.6; S['b-b450']['kg']=1.8; S['b-x870e']['kg']=1.8
S['b-a320']=modern('pblack','am',form='matx',dimm=('slotk','slotk'),pcie=('slotk','x1','pci'),io='hsalu',vrm='hsalu',chip='hsalu',m2=1,sockr='pwhite',armor='hswht',deco=7,style='strip')
S['b-b650']=modern('pblack','am5',form='matx',dimm=('slotk','slotg','slotk','slotg'),pcie=('hsalu','x1','slotk'),io='hsblk',vrm='hsblk',chip='hsalu',armor='hsalu',style='msi',acc='slotr')
S['b-h610']=modern('pblack','lga',form='matx',ar=.7,dimm=('slotk','slotk'),pcie=('slotk','x1','slotk'),io='hsalu',vrm='hsalu',chip='hsalu',m2=0,style='strip',deco=13)
S['b-h610']=modern('pblack','lga',form='matx',ar=.7,dimm=('slotk','slotk'),pcie=('slotk','x1','slotk'),io='hsalu',vrm='hsalu',chip='hsalu',m2=0,style='strip')
S['b-lisa']=aio(1.25,'beige','screen',(.06,.08,.50,.46),[('blk',.62,.10,.32,.18,'cream'),('slot',.66,.18,.24,.04,'slotk'),('blk',.04,.66,.92,.30,'beige'),('keys',.08,.70,.84,.22,'keyg',14,2,[])]); S['b-lisa']['kg']=2.6
S['b-h610']=modern('pblack','lga',form='matx',ar=.7,dimm=('slotk','slotk'),pcie=('slotk','x1','slotk'),io='hsalu',vrm='hsalu',chip='hsalu',m2=1,armor='hsalu',kg=1.4)
S['b-h610']=modern('pblack','lga',form='matx',ar=.7,dimm=('slotk','slotk'),pcie=('slotk','x1','slotk'),io='hsalu',vrm='hsalu',chip='hsalu',m2=0,kg=1.4,extra=[('hs',.52,.62,.44,.30,'hsalu','plate'),('armor',.01,.02,.18,.40,'hsalu',0,None)])
# 8x review fixes: chips/caps that overlapped slot rows, and b-850 vs b-kt266a separation
S['b-440lx']['items']=[x if x[:3]!=('chips',.30,.40) else ('chips',.62,.32,.16,.10,'chip',2,1) for x in S['b-440lx']['items']]
S['b-430fx']['items']=[x if x[:3]!=('chips',.36,.40) else ('chips',.66,.38,.24,.10,'chip',3,1) for x in S['b-430fx']['items']]
S['b-mvp3']['items']=[x for x in S['b-mvp3']['items'] if x[0] not in('chips','caps')]+[('chips',.62,.40,.14,.06,'chip',1,1),('caps',.80,.40,.14,.06,'keyk')]
S['b-850']=retro(.84,'kelly',['slotbr','slotw','slotw','slotw','slotw','slotw'],('zif',.20,.10,.22),(.58,.04,.36,.42,4,'slotg',True),
  [('io',.02,.04,.14,.30),('hs',.24,.34,.18,.12,'hsalu','fin'),('blk',.88,.48,.08,.06,'slotk')],slot_area=(.06,.54,.80,.42))
# 64 px self-audit: separate near-clones
S['b-z490']=modern('pblack','lga',form='itx',dimm=('slotg','slotg'),pcie=('hsalu',),io='hswht',vrm='hsalu',chip='hsblk',kg=1.2)
S['b-z690d4']=modern('pblack','lga',dimm=('slotk','slotk','slotk','slotk'),pcie=('hsalu','x1','slotk','slotk'),io='hsalu',vrm='hsalu',chip='hsblk',armor='hsblk',style='msi',acc='hsred')
S['b-z690d4']=modern('pblack','lga',dimm=('slotk','slotk','slotk','slotk'),pcie=('hsalu','x1','slotk','slotk'),io='hsalu',vrm='hsalu',chip='hsalu',armor='hsalu',style='msi',acc='hsred')
S['b-z690d4']=modern('pblack','lga',dimm=('slotk','slotk','slotk','slotk'),pcie=('hsalu','x1','slotk','slotk'),io='hsalu',vrm='hsalu',chip='hsblk',armor='hsalu',style='giga',acc='hsred')
S['b-990fx']=modern('pblack','am',dimm=('slotg','slotk','slotg','slotk'),pcie=('slotg','x1','slotk','x1','slotg'),io='hsalu',vrm='hsblk',chip='hsblk',m2=0,sockr='slotg',style='giga',armor='hsblk')
S['b-420tx']=retro(1.25,'phen',['slotw','slotw','slotw','slotk','slotk','slotk'],('zif',.62,.08,.22),(.62,.56,.34,.20,4,'slotw',False),[('hs',.40,.10,.14,.14,'hsalu','fin'),('chips',.40,.30,.18,.10,'chip',2,1)],slot_area=(.04,.46,.52,.50),mm=305)
# before-stop pass: p45 heatpipe no longer crosses the socket; z690d4 split from the x870e/z590 look
S['b-p45']['items']=[x for x in S['b-p45']['items'] if not (x[0]=='hs' and x[6:7]==('pipe',))]+[('hs',.06,.20,.04,.40,'hscu','pipe')]
S['b-z690d4']=modern('pblack','lga',dimm=('slotk','slotk','slotk','slotk'),pcie=('hsalu','x1','slotk','slotk'),io='hsalu',vrm='hsalu',chip='hsblk',armor='hsalu',style='aorus')
