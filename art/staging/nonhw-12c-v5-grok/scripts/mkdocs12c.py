"""Writes icon_id_map.json, flags.json, SOURCES.txt, MANIFEST.md for Batch 12C. Run after QA."""
import json,os,sys,shutil
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,'scripts')
import specs12c as S
rows={e['id']:e for e in json.load(open('var/rows.json'))}
SUBJ={'cpu-4bit':'C4004 white ceramic 16-pin DIP, gold lid (top-down)','arm-arm1':'ARM1 in a grey ceramic 84-lead chip carrier, gold lid (top-down)',
'arm-7tdmi':'ARM7TDMI SoC (QFP) on a handheld board, GBA-class (top-down)','arm-a9':'Tegra 2-class dual Cortex-A9 SoC, bare die on green substrate (top-down)',
'arm-a15':'Exynos 5250-class Cortex-A15 package-on-package, silver top (top-down)','arm-n1':'Neoverse N1 server chip, Graviton2-class LGA package with lid (top-down)',
'mine-opencl':'Gold coin + coin stack over a red/black graphics card edge (front)','gpu-100':'Raster 100 = Tesla V100 PCIe 16 GB passive card (front elevation)',
'mem-sdram':'SDRAM stick close-up: TSOP chip, SPD chip, 168-pin fingers, 2 notches','mem-ddr2':'DDR2 stick close-up: FBGA chip, 240-pin fingers, 1 notch',
'mem-ddr3':'DDR3 stick close-up: two FBGA chips, 240-pin fingers, offset notch','mem-ddr6':'CAMM2-style compression module (DDR6 is unreleased)',
'tab-hollerith':'Hollerith card press: lever, pin box, card, mercury cups (front)','store-scsi':'50-way Centronics SCSI connector face + grey ribbon (front)',
'store-sata':'SATA L-keyed data plug on a red cable (front)','store-ssd':'2008 2.5in SSD opened: NAND packages, controller, SATA edge (top-down)',
'store-nvme':'M.2 NVMe stick seated in a board M.2 slot with standoff (top-down)','pwr-altair':'Altair linear supply: laminated transformer + 2 can capacitors (front)',
'pwr-holt':'Holt flyback switcher opened: ferrite transformer, heatsink, caps (top-down)','pwr-trs80':'Model I external supply brick with DIN lead and AC cord (front)',
'pwr-switch':'Generic 1977 switch-mode module in a perforated cage (front)','net-imp':'IMP (DDP-516) front panel close-up: register lamps, toggles (front)',
'net-wifi':'1997 802.11 access point, beige, two antennas (front)','net-n':'2009 Wi-Fi 4 router, three antennas, blue LED bar (front)',
'case-s100':'S-100 cabinet lid off: card cage, transformer, caps, front panel (top-down)','case-plastic':'Apple II-class moulded plastic case with built-in keyboard (top face flat)'}
F={
'cpu-4bit':['PHOTO-CHECKED','Intel C4004 photo: white ceramic, gold lid, grey traces, 16 pins. No markings drawn. Look-alike: c-8080 (also white/gold ceramic) - 16 vs 40 pins and bigger body separate them'],
'arm-arm1':['INFERRED','Commons hit was an unrelated building photo. ARM1 (VLSI 1985) samples were 84-pin ceramic chip carriers; lid colour and lead style inferred. Look-alike: c-arm2 (PLCC) - gold lid is the separator'],
'arm-7tdmi':['PHOTO-CHECKED','Game Boy Advance mainboard photo (ARM7TDMI inside the CPU AGB): QFP SoC, RAM chip, cartridge edge; board simplified, no markings'],
'arm-a9':['PHOTO-CHECKED','Motorola Xoom board, NVIDIA Tegra 2 (dual Cortex-A9 1 GHz): green substrate, bare die, caps. Board colour changed to blue-teal for contrast'],
'arm-a15':['PHOTO-CHECKED','Samsung Exynos 5250 (Nexus 10, dual A15) photo: silver top on substrate, blue board; markings omitted. Look-alike: arm-n1 (also silver lid square) - blue board vs green substrate'],
'arm-n1':['INFERRED','Commons hit was the Graviton logo. Drawn as a Graviton2/Altra-class LGA package with nickel lid and pad rows. Look-alike: arm-a15 and the Alder/LGA CPU icons'],
'mine-opencl':['SYMBOLIC','The row is software (OpenCL miner). Coin uses an abstract hex emblem, no currency logo; card edge is generic red/black (not a copy of v-5870). Mining-rig photo viewed for context'],
'gpu-100':['INFERRED','Commons hit was a text logo. Tesla V100 PCIe: full-height passive card, silver shroud with gold band, fin window, bracket left (from known product shots). Look-alike: parts/tensorV100 shows the SXM2 module, not this card'],
'mem-sdram':['PHOTO-CHECKED','SDRAM DIMM slot photo: olive/green PC100-era sticks, TSOP-II chips, 168-pin edge with two key notches. Close-up framing to avoid duplicating m-pc66'],
'mem-ddr2':['PHOTO-CHECKED','Nanya DDR2 module photo: FBGA chips, single notch. Close-up framing; look-alike risk vs mem-sdram/mem-ddr3 handled by PCB hue, chip type and notch position'],
'mem-ddr3':['PHOTO-CHECKED','Assorted DDR3 desktop modules photo; blue-green PCB is a separation choice (many launch DDR3 sticks are green) - flag'],
'mem-ddr6':['SYMBOLIC','DDR6 does not exist yet (row is soon:true). Drawn as a CAMM2-style module (Teamgroup CAMM2 photo) because JEDEC is expected to use compression modules; flag as a guess'],
'tab-hollerith':['INFERRED','No Commons hit for the press alone; uses the CHM Hollerith 1890 photo from 12B. Close-up of the card press so it does not duplicate 12B 06 (whole tabulator) or parts/tab601'],
'store-scsi':['PHOTO-CHECKED','Centronics 50 SCSI connector photo: metal D-shell, ivory insulator with two contact rows; grey ribbon added'],
'store-sata':['PHOTO-CHECKED','SATA data cable photo: red flat cable, black L-keyed plug, metal latch; 7 contacts shown as 8 bars at icon scale'],
'store-ssd':['INFERRED','Intel X25-M photo shows the closed case only; the opened PCB layout (10 NAND + controller) is inferred so it does not duplicate d-x25m'],
'store-nvme':['INFERRED','Commons hit was an ExpressCard-to-M.2 adapter (wrong subject). M.2 2280 in a board slot with standoff drawn from known layouts; look-alike vs d-970evo/d-990pro handled by the slot/board context'],
'pwr-altair':['PHOTO-CHECKED','Altair 8800 chassis photo: big transformer and can capacitors on the base; three transformers simplified to one'],
'pwr-holt':['INFERRED','Commons hit showed Apple II cards and motherboard, not the supply. Holt flyback layout (small ferrite transformer, no fan) inferred; steel case open'],
'pwr-trs80':['INFERRED','No usable Commons photo fetched. Grey external brick with DIN and AC leads from the row spec; body colour inferred'],
'pwr-switch':['INFERRED','Generic row; photo was an open-frame SMPS. Drawn as an enclosed perforated module so it does not repeat pwr-holt'],
'net-imp':['INFERRED','IMP museum photo too small for panel detail. Panel close-up chosen so it does not duplicate 12B 21 (whole IMP cabinet); lamp layout simplified'],
'net-wifi':['INFERRED','No Commons hit. 1997-99 access points (WavePOINT-class) drawn as a beige box with two antennas; avoids the n-orinoco PC Card look'],
'net-n':['INFERRED','No Commons hit. Generic 2009 three-antenna 802.11n router; no brand shape'],
'case-s100':['INFERRED','No Commons hit fetched. Lid-off top-down of an Altair/IMSAI-style cabinet so it does not duplicate 12B 24 (Altair front) or b-altair (board)'],
'case-plastic':['PHOTO-CHECKED','Apple II photo: beige moulded case, lid vents, built-in keyboard with brown keys; drawn top face flat (keyboard-computer rule), no logo'],
}
WARN={'net-wifi':'TL key advisory: symmetric antennas + LEDs right','net-n':'TL key advisory: dark body with bright LED bar low-centre'}
m={k:{'research_id':k,'name':rows[k]['name'],'year':rows[k]['year'],'month':rows[k]['month'],'tab':rows[k]['tab'],'file':f'icons_v5/{k}_v5sotn.png',
      'today':'PixelMark (ResearchPage.jsx:41), because researchUnlocks(id)[0].icon is empty','proposed_target':f'public/icons/research/{k}.png (new folder; needs a wiring change, see README)'} for k in S.ORDER}
json.dump(m,open('icon_id_map.json','w'),indent=1)
# flags.json is maintained after review (var/accept12c.py); never overwrite Andrew's logged decisions
if not os.path.exists('flags.json'): json.dump({k:{'status':F[k][0],'note':F[k][1]} for k in S.ORDER},open('flags.json','w'),indent=1)
P=json.load(open('var/photos.json'))
with open('SOURCES.txt','w') as f:
    f.write('Batch 12C photo check (Wikimedia Commons API search, Dec 13 2026). Reference only: no photo pixels copied.\n'
            'proofs/refphotos_12c_thumbs.png shows the first image hit per row (blank = fetch failed or no hit).\n\n')
    for k in S.ORDER:
        v=P.get(k,{}); f.write(f"{k}  [{F[k][0]}]  query: \"{v.get('q','')}\"\n")
        h=[x for x in v.get('hits',[]) if not x[0].lower().endswith(('.pdf','.djvu','.svg','.ogv','.webm'))][:3]
        for t,u in h: f.write(f'   {u}\n')
        if not h: f.write('   (no Commons hit)\n')
with open('MANIFEST.md','w') as f:
    f.write('# Batch 12C manifest (26 research rows with no part icon)\n\n| # | research id | name in game | year | icon subject | flag |\n|---|---|---|---|---|---|\n')
    for i,k in enumerate(S.ORDER,1):
        e=rows[k]; yr=e['year'] if e['year']>1000 else '1890 (row year field is 1)'
        f.write(f"| {i} | {k} | {e['name']} | {yr} | {SUBJ[k]} | {F[k][0]} |\n")
shutil.copy('var/refthumbs_v1.png','proofs/refphotos_12c_thumbs.png')
print('docs ok')
