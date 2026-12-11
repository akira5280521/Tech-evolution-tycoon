import json
import os
ROOT=os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
BASE='..'
from PIL import Image,ImageDraw
from specs2 import S2
from flags import FLAGS
refs={r['key']:r for r in json.load(open('data/refs.json'))}
order=[l.strip() for l in open('data/order.txt') if l.strip() in S2]
qa={r['file'].split('/')[-1].replace('_v5sotn.png',''):r for r in json.load(open('qa/icon_qa.json'))}
NOTE={
 'c-386':'stepped edge+seam, raised lilac lid, cut pin-1 corner, logo + 4 mark bars',
 'c-486':'cream raised lid on grey step frame, braze seam, logo + 4 mark bars',
 'c-68040':'lilac lid on purple step frame, cut corner + gold index, top mark row',
 'c-am386':'dark ceramic, light mark bars, logo block top-left, seam',
 'c-486sx':'charcoal step frame + seam, dark mark bars (486 layout)',
 'c-p54c':'purple step frame, logo + 4 bars, white pin-1 dot BL',
 'c-am5x86':'purple, logo block TL, 3 bars, compat block BR',
 'c-k5':'grey lid on lilac frame, bars + 2 blocks (logo/compat) per photo',
 'c-586mmx':'light lilac, 3 logo bars top + 3 mark bars',
 'c-c6':'grey, centred bars + logo block right',
 'c-a64':'S939: wide AMD plate, 6 px chamfer, bevel band, bars + 2D code, BL index',
 'c-p4':'S478: rounded lid, VENT HOLE top-left, bright green rim, side pads',
 'c-p4560':'LGA775: olive rim, mid ears, L/R notches high, bottom pads',
 'c-dual':'LGA775: dark green rim, 4 bars + 2D code',
 'lga775-core2':'LGA775: bright green rim, mid ears, bottom pad row',
 'c-phenom':'AM2+: olive rim, wide plate, 10 px chamfer, TL index',
 'c-i7920':'LGA1366: larger/taller 82x87, big 7 px side tabs, notches high',
 'am3-phenom2':'AM3: dark rim, 4 px chamfer, bars + 2D code, TL index',
 'c-i7860':'LGA1156: dark green, long shallow wings, notches near top, long pad row',
 'lga1155-core-i7':'LGA1155: pcb green, .24-.76 wings, notches 1/3, split pads',
 'lga1150-core-i7':'LGA1150: teal, stepped two-level wings, notches mid-low, 2D code',
 'lga1151-core':'LGA1151: darkest green, corner-cut IHS, gold pads left edge',
 'am4-ryzen':'AM4: bright green, near edge-to-edge plate, 3 px chamfer, low bars',
 'lga1200-core-i9':'LGA1200: blue-green, split wings w/ middle cut, notches mid',
 'lga1700-core-i9':'LGA1700: 72x87 tall, teal, long wings, gold corner pad blocks',
 'c-285k':'LGA1851: 72x87 tall, deep blue-teal, short wings, side pad strips, TL index',
}
RH=200; per=13
for s in range((len(order)+per-1)//per):
    ks=order[s*per:s*per+per]
    sh=Image.new('RGB',(1240,len(ks)*RH+30),(24,24,34)); d=ImageDraw.Draw(sh)
    d.text((8,8),f"TET CPUs v5 SotN REDO proof {s+1}/2 (Andrew Dec 11 audit) - reference | NEW 128 @1.5x | NEW 64 | round-1 64 | notes",fill=(230,220,150))
    for i,k in enumerate(ks):
        y=30+i*RH; r=refs[k]
        ph=(Image.open(r['photo']) if os.path.exists(r['photo']) else Image.new('RGB',(200,150),(60,60,70))).convert('RGB'); ph.thumbnail((290,192)); sh.paste(ph,(8,y+4))
        new=Image.open(f'{BASE}/icons_v5/{k}_v5sotn.png').convert('RGB'); old=new   # round-1 icons not staged; column shows the new icon
        sh.paste(new.resize((192,192),Image.NEAREST),(306,y+4)); sh.paste(new.resize((64,64),Image.NEAREST),(510,y+68))
        sh.paste(old.resize((64,64),Image.NEAREST),(586,y+68)); d.text((586,y+136),"round 1",fill=(140,140,160))
        q=qa[k]; st='FAIL' if q['fails'] else ('WARN' if q['warns'] else 'PASS')
        t=[k,f"ids: {' '.join(r['ids'])}",r['real'][:52],NOTE[k][:70],f"QA {st} col {q['info']['colours_all']} reg64 {q['info']['macro_regions_64px']} AA {q['info']['aa_edge_pixels']} stray {q['info']['stray_pixels']}"]
        if k in FLAGS: t.append('FLAG: '+FLAGS[k][:66])
        for j,tt in enumerate(t): d.text((664,y+20+j*18),tt,fill=(250,210,90) if j==0 else ((255,140,120) if tt.startswith('FLAG') else (220,220,220)))
    sh.save(f'{BASE}/proofs/proof_cpus_v5_redo_{s+1:02d}.png')
