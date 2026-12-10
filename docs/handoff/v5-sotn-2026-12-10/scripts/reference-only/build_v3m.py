"""v3 modular build: base plates + anchored sprites -> state composites, heroes (v5 SotN), tier strips,
dual safe-zone check + overlay, 3x sheet, v2-vs-v3 side-by-side, anchors.json, QA crops."""
import numpy as np, json, os, shutil
from PIL import Image, ImageDraw
import modbuild, b2m, f1m
V3 = '/workspace/mockups/rooms-b2-1f-2026-12-07/v3'; V2 = '/workspace/mockups/rooms-b2-1f-2026-12-07/v2'
SZ0, SZ1 = 76, 167                       # definition A: rows 76-167
BX0, BX1, BY0, BY1 = 90, 269, 30, 169    # definition B: centred 50% W x 70% H box
BG = (11, 13, 20)
FOCAL = {'b2': ['worker_clipboard', 'forklift', 'forklift_load'],
         'f1': ['kiln_body', 'firebox_active', 'firebox_idle', 'ingot_molds_glowing', 'ingot_molds_cold', 'tongs_crucible_hot',
                'tongs_crucible_cold', 'worker_kiln', 'scale_brass', 'calipers', 'hammer_on_bench']}
SIGNATURE_OUTSIDE_BOX = {'b2': ['cage_mesh', 'cage_stock', 'hand_truck', 'cat_on_crate'], 'f1': ['hopper_conveyor', 'sand_mound_high', 'copper_coils_3', 'glass_panes_4']}
PROP_ONLY = {'b2': ['fork', 'tire', 'seat', 'drumr', 'drumb', 'drumg', 'card', 'tape', 'wood', 'cat', 'catd', 'skin', 'coat', 'pant', 'paper', 'cap', 'hair', 'boot'],
             'f1': ['cu', 'verd', 'glass', 'ember', 'bark', 'loge', 'sack', 'belt2', 'skin', 'coatw', 'pantw', 'capw', 'apron', 'glove', 'wood']}
# f1 base legitimately uses kbr (soldier-course window lintels), brass (drawer pulls of the EMPTY bench), sand (spilled grit in the floor planks)
HERO = {'b2': ('tier3_75-100', 'Grok - Room_B2_Vault_v5 SotN', 'Room_B2_Vault_v1'),
        'f1': ('active_full', 'Grok - Room_1F_Refining_v5 SotN', 'Room_1F_Refining_v1')}
X3 = lambda im: im.resize((im.width * 3, im.height * 3), Image.NEAREST)
X2 = lambda im: im.resize((im.width * 2, im.height * 2), Image.NEAREST)

def main():
    for d in ('composites', 'qa', 'base'): os.makedirs(f'{V3}/{d}', exist_ok=True)
    old = [f for f in os.listdir(f'{V3}/sprites') if f.endswith('.png')]
    if old:
        os.makedirs(f'{V3}/sprites/_superseded_monolithic', exist_ok=True)
        for f in old: shutil.move(f'{V3}/sprites/{f}', f'{V3}/sprites/_superseded_monolithic/{f}')
    R, anchors, report = {}, {}, {}
    for key, mod in (('b2', b2m), ('f1', f1m)):
        arch, L, out, comps, bases = modbuild.build_room(key, mod)
        for tag, im in comps.items(): im.save(f'{V3}/composites/{key}_{tag}.png')
        # 1F: kiln glow overlay = active base minus idle base (lights only, no geometry)
        if key == 'f1':
            a, b = bases['active'], bases['idle']; dm = np.any(a != b, axis=2)
            g = Image.fromarray(np.dstack([a, (dm * 255).astype(np.uint8)]), 'RGBA'); g.save(f'{V3}/sprites/f1/f1_kiln_glow_overlay_active.png')
            re = Image.fromarray(b.copy()); re.paste(g, (0, 0), g); assert (np.array(re) == a).all()
            out['kiln_glow_overlay'] = dict(file='sprites/f1/f1_kiln_glow_overlay_active.png', anchor_xy=[0, 0],
                note='full-frame light layer: base_idle + this overlay == base_active (pixel-exact)')
        # base plate holds no props: no prop-only material anywhere on the plate
        used = {n for n, i in arch.ids.items() if (arch.mat == i).any()}
        bad = sorted(used & set(PROP_ONLY[key]))
        hero_tag, hero_name, legacy = HERO[key]
        hero = comps[hero_tag]
        hero.save(f'{V3}/{hero_name}.png'); X3(hero).save(f'{V3}/{hero_name}_3x.png')
        hero.save(f'{V3}/{legacy}.png'); X3(hero).save(f'{V3}/{legacy}_3x.png')
        # dual safe zone
        rows = []
        for n, e in out['sprites'].items():
            y0, y1 = e['pixel_rows']; x0, x1 = e['pixel_cols']
            inA = y0 >= SZ0 and y1 <= SZ1
            inB = x0 >= BX0 and x1 <= BX1 and y0 >= BY0 and y1 <= BY1
            rows.append(dict(name=n, x0=x0, x1=x1, y0=y0, y1=y1, rows_76_167=inA, centre_box=inB, focal=n in FOCAL[key]))
        report[key] = dict(base_materials=sorted(used), prop_only_on_base=bad, sprites=rows,
                           A_all_sprites_pass=all(r['rows_76_167'] for r in rows),
                           B_focal_pass=all(r['centre_box'] for r in rows if r['focal']),
                           B_outside=[r['name'] for r in rows if not r['centre_box']])
        R[key] = dict(hero=hero, comps=comps, out=out, rows=rows, name=hero_name)
        anchors[key] = out
        print(key, 'prop-only materials on base:', bad, '| A pass', report[key]['A_all_sprites_pass'], '| B focal pass', report[key]['B_focal_pass'])
        print('   outside centre box:', report[key]['B_outside'])
        print('   colours in hero:', len(set(map(tuple, np.array(hero).reshape(-1, 3)))))
    json.dump(dict(note='anchor_xy = top-left of each sprite PNG on the 360x200 plate; composite = base[light] -> every *_shadow.png -> bodies by z ascending; nearest-neighbour only',
                   rooms=anchors), open(f'{V3}/anchors.json', 'w'), indent=1)
    for k in ('b2', 'f1'): os.remove(f'{V3}/anchors_{k}.json')
    json.dump(report, open(f'{V3}/qa/safe_zone_check.json', 'w'), indent=1)
    # overlay (3x): rows outside 76-167 checker-dimmed, red row lines, cyan centred box, focal green/red, others grey
    ovs = []
    for key in ('b2', 'f1'):
        a = np.array(R[key]['hero']).copy(); yy, xx = np.mgrid[0:200, 0:360]
        a[((yy < SZ0) | (yy > SZ1)) & ((xx + yy) % 2 == 0)] = BG
        o = X3(Image.fromarray(a)); d = ImageDraw.Draw(o)
        for yl in (SZ0, SZ1 + 1): d.rectangle((0, yl * 3 - 1, 1079, yl * 3), fill=(255, 60, 60))
        d.rectangle((BX0 * 3, BY0 * 3, BX1 * 3 + 2, BY1 * 3 + 2), outline=(60, 220, 255), width=3)
        for r in R[key]['rows']:
            if r['name'] not in R[key]['comps'] and r['name'] not in [s for st in R[key]['out']['states'] if st['tag'] == HERO[key][0] for s in st['sprites']]: continue
            c = ((80, 255, 120) if (r['rows_76_167'] and r['centre_box']) else (255, 40, 40)) if r['focal'] else ((200, 200, 200) if r['rows_76_167'] else (255, 40, 40))
            d.rectangle((r['x0'] * 3, r['y0'] * 3, r['x1'] * 3 + 2, r['y1'] * 3 + 2), outline=c, width=2)
        ovs.append(o)
    ov = Image.new('RGB', (1080, 1212), BG); ov.paste(ovs[0], (0, 0)); ov.paste(ovs[1], (0, 612)); ov.save(f'{V3}/safe_zone_overlay_3x.png')
    # 3x sheet
    P, G1, G2 = 8, 4, 12; Wd = 720 + 2 * P; ch = (SZ1 - SZ0 + 1) * 2; Ht = P + (200 + G1 + ch) * 2 + G2 + P
    sh = Image.new('RGB', (Wd, Ht), BG); y = P
    for key in ('b2', 'f1'):
        im = R[key]['hero']; sh.paste(im, (P + 180, y)); y += 200 + G1
        crop = X2(im.crop((0, SZ0, 360, SZ1 + 1)))
        assert (np.array(crop) == np.array(im.crop((0, SZ0, 360, SZ1 + 1))).repeat(2, 0).repeat(2, 1)).all()
        sh.paste(crop, (P, y)); y += ch + G2
    sh.save(f'{V3}/sheet_b2_1f_v3_1x.png'); X3(sh).save(f'{V3}/sheet_b2_1f_v3_3x.png')
    # v2 vs v3 (2x)
    G = 12; sbs = Image.new('RGB', (360 * 2 + G + 2 * P, 400 + G + 2 * P), BG)
    for j, (v2n, key) in enumerate((('b2_warehouse_1x.png', 'b2'), ('1f_materials_refining_1x.png', 'f1'))):
        sbs.paste(Image.open(f'{V2}/{v2n}').convert('RGB'), (P, P + j * (200 + G))); sbs.paste(R[key]['hero'], (P + 360 + G, P + j * (200 + G)))
    X2(sbs).save(f'{V3}/sheet_v2_vs_v3_2x.png')
    # tier / state strips at 2x (4 states side by side, base plate first)
    for key, base_lt in (('b2', 'on'), ('f1', 'idle')):
        tags = [st['tag'] for st in R[key]['out']['states']]
        base = Image.open(f"{V3}/{R[key]['out']['base'][base_lt]}").convert('RGB')
        ims = [base] + [R[key]['comps'][t] for t in tags]
        st = Image.new('RGB', (len(ims) * 360 + (len(ims) + 1) * 6, 212), BG)
        for i, im in enumerate(ims): st.paste(im, (6 + i * 366, 6))
        X2(st).save(f'{V3}/tier_strip_{key}_2x.png')
    # QA crops: 8x tiles + phone 1x crops + isolated pixels on the heroes
    for key in ('b2', 'f1'):
        im = R[key]['hero']; a = np.array(im).astype(int); k = 0
        for ty in range(0, 200, 50):
            for tx in range(0, 360, 120):
                im.crop((tx, ty, tx + 120, ty + 50)).resize((960, 400), Image.NEAREST).save(f'{V3}/qa/z8_{key}_t{k:02d}.png'); k += 1
        im.crop((0, SZ0, 360, SZ1 + 1)).save(f'{V3}/qa/phone_{key}_safe_crop_1x.png')
        hits = []
        for y in range(1, 199):
            for x in range(1, 359):
                nb = np.delete(a[y - 1:y + 2, x - 1:x + 2].reshape(-1, 3), 4, 0)
                if (nb == nb[0]).all() and not (a[y, x] == nb[0]).all(): hits.append((x, y))
        print(key, 'isolated pixels', len(hits), hits[:30])
main()
