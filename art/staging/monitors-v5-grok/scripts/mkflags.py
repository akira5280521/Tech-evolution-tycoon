import json,csv,subprocess,io
from PIL import Image
from specs import ORDER
cat={c['id']:c for c in json.load(open('refs/catalog_monitors_22.json'))}
man={r['id']:r for r in csv.DictReader(open('/workspace/ref-photos/Grok - Reference photos manifest_v2.csv')) if r['category']=='Monitors'}
V='straight front elevation (front face of bezel/screen/stand only, true front W:H, no 3/4)'
F={
 'y-adm3a':'PARTIAL PHOTO: photo shows only the keyboard deck and the bottom edge of the screen hood. Hood, screen surround and white-phosphor (P4) screen INFERRED from the known ADM-3A front. Whole terminal drawn as one front elevation (kb-asr33 precedent): cream hood, tan recessed bezel, dark glass with abstract text bars, black key rows, left switch plate, right knob.',
 'y-trsvd':'Photo matches (TRS-80 Model I Video Display, slight 3/4, shown with keyboard + cassette; monitor only drawn). Silver cabinet, black screen surround, white text bars + block graphic, lower vent slats, right badge (plain dark plate) + amber lamp + knobs. Radio Shack badge text not drawn.',
 'y-supermod':'NOT A MONITOR: the Sup\'R\'Mod II is an RF modulator board. Drawn like a card: straight-on component face (PCB laid face-to-camera, as the approved card icons), tin can with a plain label plate (abstract blue bars, NO text), RCA jack, resistors, trimmer, cap, 4-wire lead to a white plug. Label text "SUP \'R\' MOD II / M&R ENTERPRISES" NOT drawn.',
 'y-mon3':'Photo matches (Apple Monitor III on an Apple III), monitor only drawn. Cream body, tan recessed bezel, green phosphor text bars (no maze/game graphics), right panel with plain badge plate (rainbow Apple logo NOT drawn), 2 square buttons, red LED.',
 'y-5151':'Photo matches (IBM 5151, screen off/grey glass). Drawn with green text bars per catalog spec ("green text on black"), as the deliberate separator from the 5153/5154. IBM badge -> plain blue block; 2 knobs.',
 'y-1701':'Photo matches (Commodore 1701 front). Brown-beige cabinet, deep black screen surround, C64 light-blue border + blue field with light-blue text bars (abstract, no READY. text), control strip with 6 knobs + 2 jacks. Commodore stripe badge -> plain silver plate.',
 'y-5153':'Photo matches (IBM 5153) but is a 3/4 view; front drawn flat. Putty body, CGA palette-1 blocks (cyan bar, magenta panel, white panel, cyan text bars), tiny abstract RGB stripe badge, 3 knobs.',
 'y-5154':'Photo matches (IBM 5154 front, EGA DOS screen; govdeals watermark ignored). Grey putty body on a base plinth, blue EGA header + blue text bars + yellow cursor, green power LED, 3 knobs.',
 'y-multisync':'REVISION MISMATCH: photo is a NEC MultiSync 3V (c.1993; manifest notes model not verified), not the 1985 original (JC-1401P3A). Body/stand shape follows the photo with squarer era proportions (INFERRED); test-chart screen (6 colour bars, grid, grey steps) from the photo. NEC/MultiSync wordmarks NOT drawn.',
 'y-8513':'REAR-ONLY PHOTO: photo shows the back (label, cables). Front INFERRED from the PS/2 8513 design: pearl-white body with top vent grooves, grey recessed bezel, VGA colour bars (magenta/teal/yellow), small power button + green LED, tilt-swivel pedestal. Andrew call: keep inferred front or source a front photo?',
 'y-1084s':'Photo matches (Commodore 1084S, slight 3/4). Cream body, Amiga Workbench-blue screen (abstract white title bar + orange gadget, window outline, 3 orange icon blocks; no text), lower control door with 4 buttons + green LED, plain badge plate.',
 'y-ms3d':'Photo matches (NEC MultiSync 3D, screen off). Off-white body, wide chin with control flap + amber LED, tilt-swivel stand. A small grey window (abstract) added to the dark glass so the screen is not an empty slab (screen content INFERRED). Wordmark NOT drawn.',
 'y-17sf':'REVISION NOTE: photo is the Multiscan 17sf II (later revision, 3/4 view). Off-white body, FLAT Trinitron glass (small corner radius) with 2 aperture-grille damper-wire lines, 1995 teal desktop with grey window + taskbar (abstract, no text), button row + green LED, swivel puck base. SONY/Trinitron marks NOT drawn.',
 'y-fw900':'Photo matches (Sony GDM-FW900 front). Silver 16:10 widescreen tube, 2 damper-wire lines, navy desktop with abstract picture + text bars, dark control strip, dark plinth base with silver strip. SONY/Trinitron marks NOT drawn.',
 'y-2001fp':'Photo matches (Dell 2001FP front; date stamp and cables ignored). 4:3 black bezel, abstract blue-sky/green-hill desktop, button row + blue LED, silver neck and round silver base. DELL logo NOT drawn.',
 'y-3007':'MAKER RENDER (white background) of the 3007WFP front. 16:10 black bezel, slate gradient glass with diagonal glass sheen, white power LED, silver neck with cable hole, wide flat silver foot. DELL logo NOT drawn.',
 'y-vg236h':'PROMO RENDER, 3/4 view, with 3D glasses + IR emitter (not drawn). Glossy black bezel with gloss sweep, blue screen with abstract light swooshes (screen "3D LCD MONITOR VG236" text NOT drawn), black neck, round black base with red ring.',
 'y-pg278q':'PROMO RENDER (front + rear, red glow cutout). Gunmetal thin bezel, red/black diagonal-panel screen (ROG eye logo and slogan NOT drawn), angular gunmetal neck, base with red ring light, tiny red chin emblem block.',
 'y-p2715q':'MAKER RENDER (near-front). Thin black bezel, abstract sunset-and-bridge screen (amber sky, steel towers + cables, navy water; media bar not drawn), silver neck with cable hole, rectangular silver foot. DELL logo NOT drawn.',
 'y-pg27uq':'USER PHOTO (front, ROG wallpaper + desktop icons). Thin dark bezel, HDR amber/red diagonal blade screen (ROG logo/text and icons NOT drawn), gunmetal neck, tripod legs, red logo-projection light as 2 tiny red pixels-dashes under the hub (projected ROG logo NOT drawn).',
 'y-aw3423':'USER PHOTO (front). 34" 21:9 curved QD-OLED: curvature cue = ends 1-2 px taller top and bottom plus 2 vertical glass sheen bands (straight front, no 3/4). Neon cyan/magenta/violet abstract blocks (game scene not drawn), white neck, dark V legs. Alienware wordmark NOT drawn.',
 'y-pg32':'REAR-VIEW PROMO: photo shows the back (ROG LED matrix logo). Front INFERRED: ultra-thin black bezel, glossy deep-violet OLED glass with specular sweep, rainbow wavelength + small pixel-grid patch (abstract test content), angular gunmetal neck, wide base with tiny violet light. ROG logo NOT drawn. Andrew call: keep inferred front or source a front photo?',
}
NEED={'y-8513','y-pg32','y-supermod','y-multisync','y-adm3a','y-5151'}
APPROVED_NOV23={'y-17sf','y-2001fp','y-3007','y-5151','y-5153','y-5154','y-8513','y-aw3423','y-fw900','y-ms3d','y-p2715q','y-pg278q','y-pg27uq','y-pg32','y-vg236h'}
def cur_cols(k):
    b=subprocess.run(['git','-C','/workspace/gpu-batch/repo','show',f'origin/main:public/icons/bench/{k}.png'],capture_output=True).stdout
    return len(Image.open(io.BytesIO(b)).convert('RGB').getcolors(1<<16))
out={}
for k in ORDER:
    c=cat[k]; m=man.get(k,{}); n=cur_cols(k)
    if k in APPROVED_NOV23: prior=f'commit labelled approved: 34ce477 (Nov 23, "Add the bench room, Monitor Display, approved part icons"; first added 299fb82 Nov 21); pre-v5, {n} colours - replacing needs Andrew OK'
    elif k=='y-1084s': prior=f'placeholder (6fd29c4, Nov 29 P1 audit parts; {n} colours)'
    else: prior=f'first-draft placeholder (3809c1f, Nov 29 "105 first-draft icons"; {n} colours)'
    out[k]=dict(name=c['name'],real=c['real'],year=c['era'].split('/')[-1].strip(),view=V,photo=m.get('photo_filename',''),
      source=m.get('source_url',''),manifest_status=m.get('status',''),manifest_notes=m.get('notes',''),flag=F[k],
      needs_call=k in NEED,repo_icon_now=c['icon'],prior_icon=prior,decision='OPEN - awaiting Andrew audit',
      note_bench_room=('public/rooms/bench/sprites/monitor-5151.png / monitor-vga.png / monitor-ms3d.png and screens/*.png are separate hand-made room sprites keyed in src/lib/rooms/benchSlots.js; no script slices public/icons/bench/y-*.png (room_anim.py reads screens/ only), so wiring these icons does NOT change the bench room' if k in ('y-5151','y-8513','y-ms3d') else 'no room sprite script slices monitor icons'))
out['_approvals']={'note':'Batch 8 Monitors - SCRATCH ONLY, not yet audited by Andrew. main, public/, PR #229 and release builds untouched; no push, no PR.',
 'room_sprite_dependency':'None. Unlike bench_case_fronts.py for k-*, no script in scripts/art reads public/icons/bench/y-*.png. Bench monitors use separate sprites (monitor-5151/vga/ms3d.png + screens/<id>-<mode>(-strip).png via room_anim.py).',
 'catalog_scope_note':'Catalog Monitors (22) has no 32:9 super-ultrawide (Odyssey G9) and no Apple Pro Display XDR; those brief examples were not drawn.',
 'decisions':{},'open_calls':sorted(NEED)}
json.dump(out,open('flags.json','w'),indent=1)
json.dump({k:[k] for k in ORDER},open('icon_id_map.json','w'),indent=1)
print(len(ORDER),'entries;',len(NEED),'needs_call')
