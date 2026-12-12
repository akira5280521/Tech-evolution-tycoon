"""Provenance only: needs the box reference manifest and scratch refs/, and would REWRITE flags.json (which now carries Andrew's decisions). Do not run after approval."""
import json,csv
from specs import ORDER
cat={c['id']:c for c in json.load(open('refs/catalog_other_39_raw.json'))}
hist=json.load(open('refs/repo_icon_history.json'))
man={r['id']:r for r in csv.DictReader(open('/workspace/ref-photos/Grok - Reference photos manifest_v2.csv')) if r['category']=='Expansion cards and media'}
CR='straight component face, fingers down, ISA bracket RIGHT, true L:H'
CL='straight component face, fingers down, PCI/PCIe bracket LEFT, true L:H'
FI='straight front elevation of the drive faceplate (internal bay drive; no top/side faces)'
FE='straight front elevation (external drive / box front face)'
TD='straight top-down (flat desktop object; landmarks are on the top face)'
BX='straight component face, fingers down, no bracket - BUS EXCEPTION'
V={'r-8inch':FI,'x-88sio':BX+' (S-100)','r-sa400':FI,'r-ctr41':TD+' (cassette recorder)','r-datasette':TD+' (cassette recorder)',
'x-trsei':FE,'r-disk2':FE,'r-810':FE,'x-langcard':BX+' (Apple II slot)','r-atari410':TD+' (cassette recorder)','x-softcard':BX+' (Apple II slot)',
'r-360k':FI,'r-1541':FE,'x-sixpak':CR+' (8-bit ISA)','x-mpu401':FE+' - EXCEPTION: the MPU-401 interface box, not its ISA card','r-12mb':FI,
'x-aboveboard':CR+' (8-bit ISA)','r-144':FI+' (3.5-inch)','x-aha1540':CR+' (16-bit ISA)','r-cd2x':FI+' (5.25 optical)','x-wintv':CR+' (16-bit ISA)',
'r-zip':TD+' (external cartridge drive)','r-ez135':TD+' (external cartridge drive)','r-jaz':FI+' (3.5-inch)','r-dvd':FI+' (5.25 optical)',
'x-wintvpci':CL+' (PCI)','r-ls120':FI+' (3.5-inch)','r-cdrw':FI+' (5.25 optical)','x-fasttrak':CL+' (PCI)','r-cd52':FI+' (5.25 optical)',
'r-usbkey':TD+' (USB stick, plug left)','r-dvdrw':FI+' (5.25 optical)','x-physx':CL+' (PCI)','r-bd':FI+' (5.25 optical)','r-hddvd':FE+' (external optical)',
'x-raid5805':CL+' (PCIe x8 low-profile)','x-wintvhd':CL+' (PCIe x1)','x-hd60':CL+' (PCIe x1)','x-4k60':CL+' (PCIe x4)'}
F={
'r-8inch':'SUBSTITUTE photo (manifest): generic 8-inch drive, not the IBM 33FD. Front drawn from it: black bezel, grey top bar, door strip, big horizontal slot, lever, red LED. v1 rejected candidates were an IBM logo and an IBM PC photo (unusable).',
'x-88sio':'Photo matches (MITS 88-SIO, S-100). Green PCB, UART + DIP rows, crystal, long 100-pin edge, top header. No bracket (S-100 has none).',
'r-sa400':'WRONG PHOTO: v2 photo is a label close-up of a later Shugart SA455 half-height drive. Drawn from the Commons SA 400 front photo used for the approved Dec 2 icon (/workspace/mockups/next-five-2/ref/sa400/): dark-brown full-height bezel, slot, vertical latch, red LED. INFERRED colour depth.',
'r-ctr41':'MODEL MISMATCH: photo label reads CTR-66 (a later Radio Shack recorder), not the CTR-41. Drawn top-down from the photo (black body, speaker grille, cassette window, piano keys with red record key), flagged as a later sibling.',
'r-datasette':'Photo matches (Commodore C2N Datasette; reused from box). Top-down: cream body, cassette door + window, 6 black keys, counter. Wordmark not drawn.',
'x-trsei':'Photo matches (TRS-80 Expansion Interface, front). Grey body with raised side wings, vent slots, red LED, dark badge plate (no text), ribbon cable stub.',
'r-disk2':'Photo matches (Disk II, 3/4 with board on top). Front drawn flat: beige top lip, black face, slot, door + flap, red IN USE LED, tiny six-stripe abstract badge (no apple shape, no text).',
'r-810':'Photo matches (Atari 810 front). Tan case, brown face, door + latch, 2 red LEDs, power button, amber badge block (no text), feet.',
'x-langcard':'PRODUCT MISMATCH: photo is a third-party A.P.P.L.E. "16K RAM CARD" clone, not the Apple Language Card. Drawn from the photo layout (8+6 DIP rows, ROM, strap/connector block, 50-pin Apple II edge offset right). INFERRED as the Apple card.',
'r-atari410':'Photo matches (Atari 410, box behind). Top-down: tan body, brown top strip + red LED, cassette window with orange hubs, grey band, 5 brown keys with red record key.',
'x-softcard':'Photo matches (Z-80 SoftCard; reused from box). Bright-green PCB, big Z80 DIP, DIP rows, red DIP switch, white plate. Apple II edge, no bracket.',
'r-360k':'GENERIC part, photo is a bare drive seen from the TOP (no front). Front INFERRED: black half-height bezel, horizontal turn lever, red LED.',
'r-1541':'Photo matches (1541, 3/4). Front drawn: tan case, brown top band with abstract rainbow stripe, brown face, slot, lever, green LED. Wordmark not drawn.',
'x-sixpak':'BOX SHOT (retail box with a small card picture). Card INFERRED: 8-bit ISA, two DIP RAM rows, clock chip + battery, DB25-style serial + game port on the right bracket.',
'x-mpu401':'Photo is the MPU-401 interface BOX (catalog: a box plus an 8-bit card). Drawn the box front elevation (cream, 4 MIDI DINs, 3 sync/tape jacks, grey + blue bands; Roland text not drawn) instead of the card. See open call.',
'r-12mb':'PRODUCT MISMATCH: photo is an IBM EXTERNAL 5.25 drive (PS/2-era 4869-style), not the PC/AT internal 1.2 MB drive. Drawn INFERRED as the internal AT half-height drive: charcoal bezel, light lever, green LED, so it separates from r-360k (black, dark lever, red LED).',
'x-aboveboard':'Photo matches (Above Board, blue card-guide ends). Long 8-bit ISA card, two DIP RAM rows, controller chips, blue guide on the left end, right bracket.',
'r-144':'GENERIC part, photo matches (3.5 drive, 3/4). Front drawn: silver chassis frame, black bezel, slot + shutter flap, eject button, green LED. Prior icon history includes 34ce477 (Nov 23 "approved part icons"), later overwritten by Claude batch C (5b3a9c8).',
'x-aha1540':'REVISION MISMATCH: photo looks like a later AHA-1540C/1542C-era card (shorter), not the 1987 full-length AHA-1540A/B. Drawn as photographed: teal-green PCB (shifted from green for neighbour separation), 50-pin internal header, big chips with white labels, external SCSI connector on the right bracket, 16-bit ISA edge.',
'r-cd2x':'Photo matches (beige 2x CD-ROM, tray). Front: beige bezel, tan tray recess, disc mark (ring, no text), jack + volume, amber LED, eject.',
'x-wintv':'Photo matches (WinTV ISA, cables beside). Olive PCB shift for separation, tuner can with yellow sticker block, heatsinked chip, BNC/RF + jacks on the right bracket, 16-bit ISA edge.',
'r-zip':'Photo matches (external Zip 100, 3/4). Catalog interface is ide (internal), photo is the external parallel/SCSI unit; drawn top-down as photographed: blue ribbed body, window with disk + label, front lip with slot, button, green LED.',
'r-ez135':'MEDIA PHOTO: photo shows EZ135 cartridges in retail packs, not the drive. Drive INFERRED top-down: charcoal body, vent grille, front mouth with a navy cartridge half-inserted, 2 LEDs. Alternative: draw the cartridge itself (media).',
'r-jaz':'Photo matches (internal Jaz, top view with black front). Front drawn: black bezel, silver top plate, small red badge block, wide slot + flap, eject, green LED.',
'r-dvd':'Photo matches (Pioneer DVD-114 class, beige). Front: putty bezel, tray, gold abstract format block (no DVD text), jack, green LED, eject.',
'x-wintvpci':'Photo matches (WinTV PCI). Green PCB, shielded tuner with plain label, decoder chips, RF can, 3 jacks on the left bracket, PCI edge.',
'r-ls120':'MEDIA PHOTO: photo is a SuperDisk 120 MB disk in retail pack, not the drive. Drive INFERRED: beige 3.5 bezel, wide slot + flap, grey eject, amber LED, blue badge block (no text).',
'r-cdrw':'GENERIC part, photo is an ASUS 52x24x52 CD-RW (~2001, later than 1998; reused from box). Front: white bezel, tray, grey lower band with red write + green read LEDs, eject. Text/labels not drawn.',
'x-fasttrak':'Photo matches (FastTrak66). Green PCB, two IDE headers on top, BIOS chip with plain label, controller, crystal, PCI edge, left bracket.',
'r-cd52':'GENERIC part, photo matches (ASUS 52x). v1 alternative is an unrelated slide image. Front: light bezel, silver tray, disc mark, jack, blue LED, eject. ASUS text not drawn.',
'r-usbkey':'Photo matches (IBM DiskOnKey 8 MB, v2). v1 alternative is the driver CD. Top-down: silver body with grey grip, black cap with ring, USB-A plug; drawn plug LEFT (mirrored) so the bright metal carries the top-left key light. IBM text not drawn.',
'r-dvdrw':'PHOTO MISMATCH: photo is a modern slim external USB DVD drive promo. 2003 internal DVD+/-RW drawn INFERRED: black bezel, tray, disc mark, amber + blue LEDs.',
'x-physx':'Photo matches (BFG PhysX P1; reused from box). Navy-teal PCB, silver fin heatsink with tiny abstract hub emblem, purple caps, aux power plug, PCI edge, left bracket.',
'r-bd':'GENERIC part, photo is a later LG Blu-ray burner (M-DISC era). Front: black brushed bezel, tray line, blue abstract format block, blue LED, eject. LG / format text not drawn.',
'r-hddvd':'GENERIC part, photo is an HP external HD DVD drive render. Front: black rounded shell with silver face, slot-tray, 2 blue LEDs, small button. HP/HD DVD text not drawn.',
'x-raid5805':'Photo matches (Adaptec 5805, watermark ignored). Dark-green low-profile PCB, finned heatsink, battery/cache module block, 2 SAS ports, PCIe x8 edge, left bracket.',
'x-wintvhd':'BOX SHOT (card shown on retail box). Card INFERRED: bright-green PCB, 2 tuner shields, 2 chips, 2 F-connectors at the left bracket, PCIe x1 edge.',
'x-hd60':'Photo matches (HD60 Pro render). Black shroud on dark board, tiny abstract ring emblem (logo shape not copied), vent slats, HDMI ports at bracket, PCIe x1 (short card).',
'x-4k60':'BOX SHOT (card shown on retail box). Card INFERRED from the box image: longer black shroud with 3 vertical ribs, ring emblem, 2 HDMI, blue accent line, PCIe x4. Catalog notes x-hd60/x-4k60 currently share art; drawn as two distinct icons (length, fins, x1 vs x4 edge).',
}
SIGNED={'r-8inch':'Claude mixed batch 1 (9088e01, Dec 9), header of scripts/art/icon_mixed_topdown.py says "signed off as-is Dec 9"',
 'r-sa400':'Claude mixed batch 1 (9088e01, Dec 9), "signed off as-is Dec 9" in icon_mixed_topdown.py header',
 'r-datasette':'Claude 5-category batch A (26635f7, Dec 9), "Signed off as-is Dec 9" in icon_mixed_topdown.py header',
 'r-ctr41':'Claude 5-category batch A (26635f7, Dec 9), "Signed off as-is Dec 9" in icon_mixed_topdown.py header'}
CLB={'r-disk2','r-atari410','r-810','r-360k','r-1541','r-12mb'}; CLC={'r-144','r-cd2x','r-zip','r-ez135','r-jaz'}
NEED={'r-8inch','r-sa400','r-ctr41','x-langcard','r-360k','x-sixpak','x-mpu401','r-12mb','x-aha1540','r-zip','r-ez135','r-ls120','r-dvdrw','x-wintvhd','x-4k60','x-88sio','x-softcard','r-datasette'}
out={}
for k in ORDER:
    c=cat[k]; m=man.get(k,{}); h=hist[k]; cols=h['info'][1] if len(h['info'])>1 else None
    if k in SIGNED: prior=f'PREVIOUSLY SIGNED OFF: {SIGNED[k]}; {cols} colours, pre-v5 - replacing needs Andrew OK'
    elif k in CLB: prior=f'Claude 5-category batch B draft (c83a497 Dec 9; later cdfdaca Art v3 for some); {cols} colours; no recorded sign-off in commits'
    elif k in CLC: prior=f'Claude 5-category batch C draft (5b3a9c8 Dec 9); {cols} colours; no recorded sign-off'+(' (history also has 34ce477 Nov 23 "approved part icons" before the Dec 9 overwrite)' if k=='r-144' else '')
    else: prior=f'placeholder/first draft ({h["log"][-1][:60]}); {cols} colours'
    room='bench room uses its own sprite /rooms/bench/sprites/drive-'+k.replace('-','')+'.png (benchSlots.js unlockId); no script slices public/icons/bench/'+k+'.png, so wiring the icon does NOT change the room' if k in ('r-360k','r-144') else 'no room sprite script slices this icon'
    out[k]=dict(name=c['name'],real=c['real'],year=c['era'].split('/')[-1].strip(),view=V[k],photo=m.get('photo_filename',''),source=m.get('source_url',''),
      manifest_status=m.get('status',''),manifest_notes=m.get('notes',''),flag=F[k],needs_call=k in NEED,repo_icon_now=c['icon'],prior_icon=prior,
      decision='OPEN - awaiting Andrew audit',note_room=room)
out['_approvals']={'note':'Batch 10 Other - SCRATCH ONLY, not yet audited by Andrew. main, public/, PR #229 and release builds untouched; no push, no PR.',
 'room_sprite_dependency':'None. benchSlots.js shows r-360k and r-144 with separate room sprites under /rooms/bench/sprites/ (drive-r360k.png etc.); no script slices public/icons/bench/r-* or x-* (unlike bench_case_fronts.py for k-*). icon_mixed_topdown.py / icon_batch0.py are Claude icon generators that WRITE these icons, so wiring v5 means those scripts must stop regenerating r-* ids.',
 'catalog_scope_note':'Catalog Other (39) at e3d699c has NO loose removable media items (no floppy disks, discs, LTO or SD cards): 23 r-* are drives (incl. 3 cassette recorders and a USB key) and 16 x-* are cards/boxes. Catalog row order is not strictly by date (datasette/ctr41, disk2/trsei, 410/810, 12mb/mpu401); ORDER here is true release date.',
 'class_split':'Expansion cards: component face (ISA bracket RIGHT; PCI/PCIe LEFT; S-100 + Apple II no bracket). Internal bay drives (8in, 5.25 floppy, 3.5 floppy/cartridge, all optical): faceplate front elevation. External floppy/optical boxes (Disk II, 810, 1541, HD DVD) and interface boxes (TRS-80 EI, MPU-401): front elevation. Cassette recorders (CTR-41, Datasette, 410), flat cartridge drives (Zip, EZ135) and the USB key: top-down.',
 'ratio_note':'Cards true L:H. Half-height 5.25 faces 86x26-28 (true 146x41 mm), full-height 86x48-50; 3.5 faces drawn 78-84 wide x 22-30 tall (slightly taller than true 4:1 so slot/LED/eject read at 64 px), flagged as stylisation.',
 'decisions':{},'open_calls':sorted(NEED)}
json.dump(out,open('flags.json','w'),indent=1)
json.dump({k:[k] for k in ORDER},open('icon_id_map.json','w'),indent=1)
print(len(ORDER),'entries;',len(NEED),'needs_call')
