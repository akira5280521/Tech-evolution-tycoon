import json
SYS_FE='whole system photo: drawn as straight front elevation (game-rules front-panel/system rule), not top-down'
SYS_TD='whole keyboard-computer photo: drawn top face flat to camera (straight-on), not a bare board'
A='3/4 angled photo, flattened to straight top-down'
F={
'b-imsai':['front-panel system: straight front elevation per game-rules (IMSAI named there); photo slightly from above'],
'b-altair680':['open case photographed at 3/4 from above; board drawn top-down (game-rules lists Altair 680 as front-panel system: your call)'],
'b-orchard1':['repo b-orchard1 is the approved style reference; this is a fresh v5 draw from the photo, keep or drop'],
'b-pet':[SYS_FE],'b-trs80':['photo includes a hobby breadboard and wires on the right: board only drawn'],
'b-atari800':[SYS_TD,'lid open showing 4 orange-label modules; photo 3/4 from front'],'b-orchard2p':[SYS_TD,A],
'b-ti994':['board has no visible CPU socket in photo (shielded): silver shields drawn'],
'b-vic20':[SYS_TD,'photo shows the VIC-20 with a monitor; monitor left out'],'b-coco':[SYS_TD,'cluttered photo (books, cartridges, joysticks): computer only'],
'b-trs80m3':['partial: photo is a crop of the keyboard only; drawn as keyboard face (Model III is an all-in-one)'],
'b-zx80':[SYS_TD,A],'b-5150':['WRONG/SUBSTITUTE: manifest says motherboard but photo shows the whole IBM PC system (reused photo); board inferred from the 5150 layout (5 slots) + 5160 photo'],
'b-bbcb':[SYS_TD],'b-osborne':[SYS_FE,A],'b-zx81':[SYS_TD,'RAM pack in photo left out'],'b-ti994a':[SYS_TD,A],'b-c64':[SYS_TD,'peripherals and box in photo left out'],
'b-pc9801':[SYS_FE],'b-zxspectrum':[SYS_TD,A,'rainbow stripe kept (no text)'],'b-800xl':[SYS_TD,A,'joysticks/cartridges left out'],'b-portable':[SYS_FE,A],
'b-orchard2e':['partial: close-up of a few chips only; board layout inferred (7 slots + aux slot)'],'b-lisa':[SYS_FE],
'b-deskpro86':[SYS_FE,'SUBSTITUTE?: photo looks like a 1990s Compaq Deskpro desktop, not the 1984 8086 Deskpro'],
'b-cpc464':[SYS_TD,'monitor in photo left out'],'b-pcjr':[SYS_FE],'b-mac128':['partial: close-up of the 68000 area; logic board layout inferred'],
'b-tandy1000':[SYS_FE,'partial: front crop of the case'],'b-520st':[SYS_TD,'monitor/drives left out'],'b-c128':[SYS_TD,'retail box behind it left out'],
'b-amiga1000':[SYS_FE],'b-turbopc':['partial: close-up (ceramic CPU, P8/P9 power plugs); rest of XT-class board inferred'],
'b-1040st':[SYS_TD,'monitor, boxes left out'],'b-neat':['greyscale scan: PCB colour not confirmed (green inferred)'],
'compaq-deskpro386':['FAMILY-SHARED: one photo for b-deskpro and b-deskpro386s (one icon; game-rules says shared-photo parts get own silhouettes: your call)','open case top-down with drive cage/shield'],
'b-pc1512':[SYS_FE],'b-iigs':[SYS_FE],'b-macplus':[SYS_FE],'b-a2000':[SYS_FE,A],'b-a500':['board shown sitting in the opened bottom case: case tray drawn'],
'b-ps2m30':['partial close-up, slightly angled; rest inferred'],'b-ps2m50':[SYS_FE],'b-a310':[SYS_FE],
'b-nextcube':[SYS_FE,'cube + monitor + keyboard'],'b-vlb':['generic part: representative photo (yellow PCB 486 VLB board)'],
'b-420tx':['photo lighting makes PCB brownish; colour taken as photographed'],'b-a1200':[SYS_TD],'b-a4000':[SYS_FE],
'b-4dx2':['odd L-shaped LPX-style board, drawn with the cut-out'],
'b-430lx':['DOUBTFUL (previously flagged): manifest says "board model not verified"; photo shows a Socket 4 board with a gold-lid Pentium 60/66, 3 PCI + ISA, consistent with 430LX but the exact model is not confirmed'],
'b-430nx':['paper stickers on board left out'],'b-nxvl':[A],'b-pm6100':[SYS_FE],'b-430fx':['slightly angled'],'b-440fx':[A,'partial'],
'b-430tx':['partial close-up',A,'CPU cooler fitted in photo: drawn with fan'],'b-imac':[SYS_FE],
'b-820':[A,'Slot 1 CPU with heatsink fitted'],'b-kt7':['slightly angled, cropped right edge'],
'b-815e':['photo rotated 90 deg (I/O at top): drawn as photographed'],'b-845':['CPU cooler fitted: drawn with fan'],
'b-850':['DOUBTFUL (previously flagged): "board model not verified as D850GB"; photo is an i850-class board (4 RIMM slots, mPGA socket, 5 PCI + AGP), model unconfirmed'],
'b-kt266a':['DOUBTFUL (previously flagged): "board make not verified"; photo shows Socket A + 3 DIMMs + AGP + 5 PCI, consistent with KT266A, maker unknown'],
'b-8rda':['large orange CPU cooler fitted: drawn with it'],'b-ic7':['partial close-up and angled; IC7-MAX3 layout inferred (maroon PCB guess, not confirmed)'],
'b-875p':['photo rotated: drawn as photographed'],'b-k8t800':[A,'pale/cream PCB as photographed'],'b-915btx':['I/O shield in photo left out'],
'b-nf3gb':[A],'b-nf3':['RETAIL BOX: board only visible through window; layout inferred'],
'b-nf4':['slightly angled'],'b-945p':['photo rotated (I/O top): drawn as photographed'],'b-p965':['photo rotated: drawn as photographed'],
'amd-790fx':['FAMILY-SHARED: one photo for b-790fx and b-790fx-am3 (one icon)',A],'b-p35':['photo rotated: drawn as photographed'],'b-p45':['photo rotated: drawn as photographed'],
'b-x48':['RETAIL BOX + angled: board partly hidden; layout inferred'],'b-p55':[A],'b-x58c':['RETAIL BOX + angled'],'b-890fx':[A],
'b-h55':['partial close-up, angled; layout inferred'],'b-990fx':['slightly angled; photo rotated, drawn in standard I/O-top-left orientation'],'b-p67':[A,'on box'],'b-z77':[A],'b-h87':['slightly angled, rotated'],
'b-z87':[A],'b-z97':[A],'b-z170':[A],'b-zenith':['retail box beside board'],'b-z270':['RETAIL BOX ONLY: board not visible; layout inferred from box art'],
'b-z370':['retail box beside board'],'b-b450':['retail box beside board'],'b-b360':[A],'b-b550':['retail box beside board'],'b-b460':['retail box beside board'],
'b-z590':[A],'b-z690':['retail box beside board'],'b-z690d4':[A],'b-z790i':['photo is the box contents spread out'],'b-b650':[A,'retail box behind'],
'b-x670e':['retail box beside board'],'b-z790':['retail box beside board'],
}
json.dump(F,open('flags.json','w'),indent=1); print(len(F))
# ---- Round 2 updates (applied after F is built; re-dumped below)
F.pop('compaq-deskpro386',None); F.pop('amd-790fx',None)
F['b-deskpro']=['SPLIT (Round 2): shares the Compaq Deskpro 386 photo with b-deskpro386s; drawn as the 1986 full-size desktop (wide beige case, two full-height bays, dark bezel stripe)']
F['b-deskpro386s']=['SPLIT (Round 2): shares the Compaq Deskpro 386 photo with b-deskpro; drawn as the 1988 slimline 386s (low case, two half-height bays, side vent strip)']
F['b-790fx']=['SPLIT (Round 2): shares the 790FX photo with b-790fx-am3; AM2+ DDR2 board, black PCB, copper heatpipe chipset cooling',A]
F['b-790fx-am3']=['SPLIT (Round 2): shares the 790FX photo with b-790fx; AM3 DDR3 board, blue PCB, white/blue slots, blue heatsinks',A]
F['b-deskpro86']=[SYS_FE,'PHOTO FLAG: reference photo is a 1990s Compaq Deskpro, not the 1984 8086 Deskpro; Round 2 draws the authentic 1984 chassis (beige two-tone wide desktop, dual 5.25in half-height bays, dark bezel stripe, badge block, no CRT)']
F['b-5150']=['PHOTO FLAG: photo is the whole IBM PC system (reused photo); Round 2 board drawn from the 5150 layout: dark vintage green, 5 black ISA slots lower-left, cassette + keyboard DIN rear ports, 4 banks of 9 DRAM DIPs lower-right, 8088 + empty 8087 socket, power headers (distinct from b-5160 8 slots)']
json.dump(F,open('flags.json','w'),indent=1)
# ---- Round 3 updates
for k in ['b-430nx','b-4dx2','b-kt266a','b-8rda','b-nf3gb','b-pro133a','b-915btx','b-440fx','b-440lx','b-440bx','b-mvp3','b-820','b-kt7']:
    F.setdefault(k,[]).append('ROUND 3: PCB hue shifted from the photo tone to separate it from neighbours at 64 px (Andrew R3 checklist); revert if the true colour matters more')
F['b-deskpro'].append('ROUND 3: drawn as the open case seen top-down in the photo (board, PSU, 2 full-height bays, ISA cards)')
F['b-deskpro386s'].append('ROUND 3: drawn as an open slimline case top-down (riser + flat cards, PSU strip, 2 half-height bays)')
json.dump(F,open('flags.json','w'),indent=1)
