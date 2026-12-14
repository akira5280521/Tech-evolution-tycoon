"""Provenance only: needs the box reference manifest and scratch refs/, and would REWRITE flags.json (which now carries Andrew's decisions). Do not run after approval."""
import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # staging root
import json,csv
from specs import ORDER
cat={c['id']:c for c in json.load(open('scripts/data/catalog_network_39.json'))}
hist=json.load(open('refs/repo_icon_history.json'))
man={r['id']:r for r in csv.DictReader(open('/workspace/ref-photos/Grok - Reference photos manifest_v2.csv')) if r['category']=='Network'}
CARD_R='straight component face, fingers down, ISA bracket RIGHT, true L:H'
CARD_L='straight component face, fingers down, PCI/PCIe bracket LEFT, true L:H'
FRONT='straight front elevation (faceplate only, no top/side faces)'
TOP='straight top-down (flat desktop object; front elevation would be a thin featureless strip)'
V={'l-3705':FRONT,'n-80103a':'straight component face, fingers down, S-100 (no bracket; S-100 cards have none) - BUS EXCEPTION','o-cat':TOP,
'n-micromodem':'straight component face, fingers down, Apple II slot (no bracket, as approved for s-echo2/s-mockingboard) - BUS EXCEPTION',
'l-thicknet':FRONT,'o-300':FRONT,'o-vicmodem':TOP+' (user-port cartridge)','o-1200':FRONT,'n-3c501':CARD_R,'n-localtalk':TOP,'o-2400':FRONT,
'n-tokenring':CARD_R,'l-tokenring':FRONT,'l-ags':FRONT,'o-hst':FRONT,'n-ne2000':CARD_R,'l-synoptix':FRONT+', rack ears','l-etherswitch':FRONT,
'o-14k':FRONT,'n-3c509':CARD_R,'o-28k':FRONT,'l-cat5000':FRONT+', rack ears','n-3c595':CARD_L,'n-pro1000':CARD_L+' (64-bit PCI edge)','o-56k':FRONT,
'l-cat6500':FRONT+', rack ears','n-orinoco':CARD_L,'n-wmp54g':CARD_L+', antenna straight up off the bracket','n-killer':CARD_L,
'l-nexus5000':FRONT+' (port side), rack ears','l-is4':FRONT+' (port side), rack ears','n-7260':'straight component face, half-size Mini PCIe (no bracket) - BUS EXCEPTION',
'l-edr':FRONT+' (port side), rack ears','l-nvlink':TOP+' (bridge top face)','n-aqc107':CARD_L+' (PCIe x4)','l-nvswitch':'straight top-down (chip package, like the CPU icons)',
'l-quantum':FRONT+' (port side), rack ears','n-ax200':'straight component face, M.2 2230 E-key (no bracket) - BUS EXCEPTION','n-be200':'straight component face, M.2 2230 E-key (no bracket) - BUS EXCEPTION'}
F={
'l-3705':'WRONG OBJECT: photo is a small grey IBM plastic part next to a tape measure, not the 3705 cabinet. Drawn INFERRED from the known 3705 front: putty frame, control panel strip with lamp row + toggle row, two IBM-blue doors with handles, plinth. Logo not drawn.',
'n-80103a':'B/W magazine ad scan (board image + person). Board layout (dense DIP grid, long 100-pin S-100 edge, top header) taken from the ad; PCB/chip colours INFERRED (no colour photo).',
'o-cat':'BOX SHOT: photo is the retail box (cat art), not the modem. Coupler INFERRED: dark case seen top-down with twin black rubber handset cups, red trim stripe (abstract nod to box colours), 3 red LEDs. Cat art + wordmark not drawn.',
'n-micromodem':'Photo matches (Micromodem II, Apple II card). Green PCB, two red DAA blocks left, chips, 50-pin Apple II edge offset right. Silkscreen "MICROMODEM II / D.C. Hayes" not drawn.',
'l-thicknet':'GENERIC part, representative photo (vampire tap on yellow cable, hand-held, close-up). Drawn as a 10BASE5 MAU front elevation: grey box with LED row + DB15 AUI socket, clamp + tap bolt on the yellow coax.',
'o-300':'SHARED PHOTO with o-1200 (Hayes Smartmodem, front 3/4; v1 per-id photo is the same image). Brushed-aluminium top, black faceplate, plain badge block, 7 red LEDs (AA CD OH RD SD TR MR; the 300 has no HS lamp). Hayes wordmark not drawn.',
'o-vicmodem':'Photo matches (VICModem cartridge, 3/4). Drawn top-down: dark-brown shell, black edge section, maroon label with silver stripes + blue block (abstract), red LED. VICMODEM / Commodore text not drawn.',
'o-1200':'SHARED PHOTO with o-300 (same image). Same Smartmodem body; separated only by 8 LEDs (HS added) and LED spacing. Near-identical real fronts - see open call.',
'n-3c501':'Photo matches (3Com EtherLink 3C501, 8-bit ISA). Large grey PLCC, DIP rows, BNC + DB15 on the right bracket. 3Com marks not drawn.',
'n-localtalk':'BOX SHOT: photo is the LocalTalk Locking Cable Kit box (cable coil visible). Connector box INFERRED top-down: beige module with two 3-pin mini-DIN network sockets, grey plate, dark cable to round 8-pin plug. Apple marks not drawn.',
'o-2400':'Photo matches (Smartmodem 2400 front). Aluminium top, black face, wide smoked-red LED window with 9 lamps (separates it from the 300/1200 discrete LEDs). Wordmark not drawn.',
'n-tokenring':'REVISION MISMATCH + CROP: photo is a 1990s IBM Auto 16/4 Token Ring ISA card (16-bit, close-up of the label area). Drawn as the 1985 8-bit IBM Token-Ring PC Adapter INFERRED: dark-green PCB, two big square chips, DIP rows, blue label block (no text), DB9-style port on the right bracket, 8-bit ISA edge per catalog.',
'l-tokenring':'Photo matches (IBM 8228 MAU, slight high angle; front drawn flat). Putty body, 8 lobe ports, red RI and blue RO ports, base strip.',
'l-ags':'Photo matches (Cisco AGS, 3/4). Front drawn flat: putty cube, vent grille, grey lower panel with 2 LEDs, plinth. The red Golden Gate bridge mark IS the Cisco logo, so only 2 plain red pinstripes kept as the accent; wordmark not drawn.',
'o-hst':'Photo matches (Courier HST, 3/4 top view). Front face drawn: charcoal body, smoke lid band, red LED window, dark plate (COURIER HST text not drawn).',
'n-ne2000':'Photo matches (NE2000, 16-bit ISA, manifest notes photo reused from box). Green PCB, DIP grid, big controller, PROM label, BNC + DB15 on right bracket.',
'l-synoptix':'REAR-ONLY PHOTO (power inlet, terminal port, expansion connector). Front INFERRED: 10BASE-T hub with blue left panel, 12 RJ45 lobe ports + green link LEDs, rack ears. SynOptics text not drawn.',
'l-etherswitch':'Photo matches (Kalpana EtherSwitch, 3/4). White box, LED matrix panel, 15 RJ45 ports in 3 groups, AUI port. Kalpana logo not drawn.',
'o-14k':'SHARED REAR PHOTO with o-28k (Sportster rear panel: RJ11 x2, DIP switches, DB25, power). The v1 per-id file is the same rear image. Front INFERRED: early ivory Sportster, plain lid band, smoked LED strip with 8 red LEDs, brown badge block.',
'o-28k':'Uses the v1 per-id FRONT photo (o-28k__U.S._Robotics_Sportster_28800_modem.jpg; the v2 manifest photo is the shared rear). Ivory body with ribbed top, teal front band with 8 LED windows, blue badge block. Wordmark not drawn.',
'n-3c509':'Photo matches (EtherLink III 3C509, 16-bit ISA). Bright-green PCB, single square ASIC, empty boot-ROM socket, label block, BNC + DB15 on right bracket.',
'l-cat5000':'PHOTO LIKELY WRONG CHASSIS: photo shows a 9-slot chassis with two round-fan PSUs (5509/6509-class), the Catalyst 5000 is 5-slot. Drawn as 5 slots (supervisor + 4 RJ45 line cards) + 2 PSUs + rack ears so it separates from the 9-slot l-cat6500. INFERRED.',
'n-3c595':'Photo matches (3C595 PCI, partly covered by packaging). Green PCB, cut top corner, central ASIC, label, RJ45 + magnetics at the left bracket. 3Com marks not drawn.',
'n-pro1000':'REVISION MISMATCH: photo is a later copper PRO/1000 (low-profile RJ45). Catalog says the 1998 card was fibre, so drawn INFERRED as the PRO/1000 Gigabit Server Adapter: 64-bit PCI edge, white SC duplex fibre connector with blue ports at the bracket, big controller.',
'o-56k':'Photo matches (USR 56K Message Modem, 3/4). Front drawn: charcoal humped body with vent row, red badge block (logo shape not drawn), 8 LEDs.',
'l-cat6500':'Photo matches (Catalyst 6509 with rack rails). 9-slot-class: 7 dense port blades + red supervisor bar, 2 round-fan PSUs, silver rack ears.',
'n-orinoco':'PHOTO IS THE PC CARD ONLY (Orinoco Silver PCMCIA). Catalog bus is PCI, so drawn as the PCI carrier card with the PC card seated: silver card body + blue label (no text) on a green PCI board, black antenna cap past the left bracket. INFERRED.',
'n-wmp54g':'BOX SHOT (card shown on the box). Linksys-blue PCB, silver mini-PCI radio shield, chip, black antenna straight up off the left bracket. Box text not drawn.',
'n-killer':'REVISION MISMATCH: photo is a later Killer Xeno-style card (PCIe x1, black perforated shroud). Drawn INFERRED as the Oct 2006 original Killer NIC on PCI: black PCB, big red finned heatsink with dark core, RJ45 at the bracket. Bigfoot logo not drawn.',
'l-nexus5000':'PHOTO LIKELY A LATER NEXUS (1U, 48 copper RJ45 + SFP uplinks). Nexus 5000 (5020, 2008) drawn INFERRED: 2U black port side, 2 rows of SFP+ cages, 2 expansion-module bays with green LEDs, silver lid strip + rack ears.',
'l-is4':'Photo matches (InfiniScale IV 1U switch). Silver chassis, power inlet, blue port bezel with 18 QSFP cages, rack ears. Mellanox text not drawn.',
'n-7260':'Photo matches (7260HMW, half-size Mini PCIe). Green PCB, two gold antenna connectors, white label with dark data-matrix block + abstract lines (no text), gold edge with key notch.',
'l-edr':'Photo matches (Switch-IB EDR, black 1U). Black chassis, 2 rows of 18 QSFP28 cages in 3 groups, green status LED, silver rack ears.',
'l-nvlink':'SHARED PHOTO with br-nvlink (Graphics): bare bridge underside (two connector slots); v1 per-id file is a box shot. Drawn top face INFERRED: gunmetal frame, black top, green light bar (matches the repo icon colour check of Dec 8: dark shroud, silver edges, green light), grille ends. NVIDIA logo not drawn.',
'n-aqc107':'PHOTO MISMATCH: photo is an SFP+ 10G card with optics accessories; the AQC107 is a 10GBASE-T copper chip. Drawn INFERRED as a typical AQC107 card: PCIe x4, big silver finned heatsink (from photo), RJ45 at the left bracket.',
'l-nvswitch':'PRODUCT MISMATCH: photo is a 2022 NVLink Switch (1RU, 32 OSFP) slide render; the catalog item is the 2018 NVSwitch chip (DGX-2/HGX-2). Drawn INFERRED as the NVSwitch package top-down: green substrate, silver stiffener ring, big die, SMD cap rows. Alternative: draw the 1RU NVLink Switch as photographed.',
'l-quantum':'PARTIAL PHOTO (front close-up with large Mellanox logo). Gunmetal 1U, silver lid strip, 2 rows of 20 QSFP56 cages, rack ears. Logo not drawn.',
'n-ax200':'Photo matches (AX200 M.2 2230 + accessories). Green PCB, screw half-hole, 2 antenna connectors, white label with data-matrix block top-right + abstract lines, E-key edge.',
'n-be200':'Photo matches (BE200NGW M.2 2230). Separated from AX200 by darker blue-green PCB and data-matrix block bottom-left (as on its real label). Near-identical real cards - see open call.',
}
NEED={'l-3705','o-cat','n-tokenring','n-localtalk','l-synoptix','o-14k','o-1200','l-cat5000','n-pro1000','n-orinoco','n-killer','l-nexus5000','n-aqc107','l-nvswitch','n-be200','n-80103a','n-micromodem','n-7260','n-ax200'}
APPROVED_NOV23={'l-synoptix','l-cat5000','l-cat6500','l-nexus5000','l-is4','l-edr','l-quantum'}
out={}
for k in ORDER:
    c=cat[k]; m=man.get(k,{}); h=hist[k]; log=h['log']; cols=h['info'][1] if len(h['info'])>1 else None
    if k in APPROVED_NOV23: prior=f'commit labelled approved: cf0630f (Nov 23, "approved real-model server icons"; first added 0084a67 Nov 21); pre-v5, {cols} colours - replacing needs Andrew OK'
    elif any('Claude' in l or l.split()[0] in ('cdfdaca','1c3ad9e','c83a497','5209404','6d04bfd','dc4db06','254d00c','cb4ed65','80dc845','9088e01') for l in log[:1]): prior=f'Claude Dec 8-9 redraw ({log[0][:80]}); {cols} colours, no recorded Andrew approval in the commit - replacing needs Andrew OK'
    else: prior=f'placeholder/first draft ({log[-1][:70]}); {cols} colours'
    out[k]=dict(name=c['name'],real=c['real'],year=c['era'].split('/')[-1].strip(),view=V[k],photo=m.get('photo_filename',''),
      source=m.get('source_url',''),manifest_status=m.get('status',''),manifest_notes=m.get('notes',''),flag=F[k],
      needs_call=k in NEED,repo_icon_now=c['icon'],prior_icon=prior,decision='OPEN - awaiting Andrew audit',
      note_room=('servers room uses its own sprite /rooms/servers/sprites/'+k+'.png (serversRoom.js, LED sites in roomLeds.js / room_leds.py); no script slices public/icons/parts/'+k+'.png, so wiring this icon does NOT change the room' if k in APPROVED_NOV23 else 'no room sprite script slices this icon'))
out['_approvals']={'note':'Batch 9 Network - SCRATCH ONLY, not yet audited by Andrew. main, public/, PR #229 and release builds untouched; no push, no PR.',
 'room_sprite_dependency':'None. The 7 servers-room network sprites (l-synoptix, l-cat5000, l-cat6500, l-nexus5000, l-is4, l-edr, l-quantum) are separate files under public/rooms/servers/sprites/ read by room_leds.py; nothing slices public/icons/*/l-*, n-*, o-* (unlike bench_case_fronts.py for k-*).',
 'catalog_scope_note':'Catalog Network (39) at e3d699c has no Linksys WRT54G router, no Wi-Fi 6E/7 routers/APs and no 400GbE optics; those brief examples were not drawn. The 39 are 12 cards, 4 small-form cards/modules, 11 external modems/couplers, 11 switches/hubs/routers/transceivers, 1 chip.',
 'class_split':'Camera by class: expansion cards = component face; external modems/routers/switches/hubs/MAUs = front elevation; flat desktop objects (o-cat coupler, o-vicmodem cartridge, n-localtalk box, l-nvlink bridge, l-nvswitch chip) = top-down.',
 'ratio_note':'1U/2U switches drawn 18-30 px tall on an 84 px face (true 1U is ~10:1, i.e. ~8 px) so ports read at 64 px; same stylisation as earlier rack icons. Cards keep true L:H.',
 'decisions':{},'open_calls':sorted(NEED)}
json.dump(out,open('flags.json','w'),indent=1)
json.dump({k:[k] for k in ORDER},open('icon_id_map.json','w'),indent=1)
print(len(ORDER),'entries;',len(NEED),'needs_call')
