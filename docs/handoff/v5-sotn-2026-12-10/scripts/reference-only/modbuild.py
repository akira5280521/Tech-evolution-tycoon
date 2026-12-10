"""Build v3 modular rooms: base plates, lit sprite + shadow PNGs, anchors.json, state composites."""
import os, json, numpy as np
from PIL import Image
import comp3
V3 = '/workspace/mockups/rooms-b2-1f-2026-12-07/v3'

def build_room(key, mod):
    sp_dir = f'{V3}/sprites/{key}'; os.makedirs(sp_dir, exist_ok=True)
    os.makedirs(f'{V3}/base', exist_ok=True)
    arch = mod.arch()
    L = mod.sprites(arch)
    names = [s.name for s in L]; assert len(set(names)) == len(names), names
    lights = sorted(set(st['light'] for st in mod.STATES))
    out = dict(room=key, size=[arch.W, arch.H], safe_rows=[76, 167], base={}, sprites={}, states=[])
    bases, layers = {}, {}
    for lt in lights:
        Lw, Lc = mod.lights(arch, lt)
        a, bimg = comp3.render_base(arch, Lw, Lc); bases[lt] = bimg
        bp = f'{V3}/base/{key}_base_{lt}.png'; Image.fromarray(bimg).save(bp)
        out['base'][lt] = os.path.relpath(bp, V3)
        for s in L:
            if getattr(s, 'lights', None) and lt not in s.lights: continue
            m, img = comp3.render_body(arch, Lw, Lc, s)
            im, (x, y) = comp3.crop_rgba(img, m, (s.x, s.y, s.s.W, s.s.H))
            suf = '' if len(lights) == 1 else f'_{lt}'
            p = f'{sp_dir}/{key}_{s.name}{suf}.png'; im.save(p)
            e = out['sprites'].setdefault(s.name, dict(z=s.z, anchor_xy=[x, y], size=[im.width, im.height], files={}, shadows={}))
            assert e['anchor_xy'] == [x, y]
            e['files'][lt] = os.path.relpath(p, V3)
            lay = [(s.z, 'body', im, (x, y))]
            if s.shadow:
                sm, simg = comp3.render_shadow(arch, Lw, Lc, m, bimg, s.contact)
                sim, sxy = comp3.crop_rgba(simg, sm)
                if sim is not None:
                    sp = f'{sp_dir}/{key}_{s.name}{suf}_shadow.png'; sim.save(sp)
                    e['shadows'][lt] = dict(file=os.path.relpath(sp, V3), anchor_xy=list(sxy))
                    lay.append((s.z, 'shadow', sim, sxy))
            if getattr(s, 'glow', False): lay = [(s.z, 'glow', im, (x, y))]
            layers[(s.name, lt)] = lay
            ys, xs = np.nonzero(m)
            e['pixel_rows'] = [int(ys.min()), int(ys.max())]; e['pixel_cols'] = [int(xs.min()), int(xs.max())]
    comps = {}
    for st in mod.STATES:
        lt = st['light']
        act = [s.name for s in L if s.when(st) and (s.name, lt) in layers]
        lay = sum((layers[(n, lt)] for n in act), [])
        img = comp3.composite(bases[lt], lay)
        tag = mod.state_tag(st); comps[tag] = img
        out['states'].append(dict(tag=tag, state=st, sprites=act))
    for n, e in out['sprites'].items():
        e['when'] = [d['tag'] for d in out['states'] if n in d['sprites']]
    json.dump(out, open(f'{V3}/anchors_{key}.json', 'w'), indent=1)
    return arch, L, out, comps, bases
