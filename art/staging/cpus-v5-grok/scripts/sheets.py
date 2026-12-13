import json
import os
ROOT=os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
BASE='..'
from PIL import Image,ImageDraw
from flags import FLAGS
refs={r['key']:r for r in json.load(open('data/refs.json'))}
order=[l.strip() for l in open('data/order.txt') if l.strip()]
qa={r['file'].split('/')[-1].replace('_v5sotn.png',''):r for r in json.load(open('qa/icon_qa.json'))}
RH=270; per=11; n=(len(order)+per-1)//per
for s in range(n):
    ks=order[s*per:s*per+per]
    sh=Image.new('RGB',(1320,len(ks)*RH+30),(24,24,34)); d=ImageDraw.Draw(sh)
    d.text((8,8),f"TET CPUs v5 SotN SCRATCH proof sheet {s+1}/{n} - reference photo | NEW 128 @2x | NEW 64 (nearest) | notes",fill=(230,220,150))
    for i,k in enumerate(ks):
        y=30+i*RH; r=refs[k]
        ph=(Image.open(r['photo']) if os.path.exists(r['photo']) else Image.new('RGB',(200,150),(60,60,70))).convert('RGB'); ph.thumbnail((400,256)); sh.paste(ph,(8,y+4))
        new=Image.open(f'{BASE}/icons_v5/{k}_v5sotn.png').convert('RGB')
        sh.paste(new.resize((256,256),Image.NEAREST),(418,y+4)); sh.paste(new.resize((64,64),Image.NEAREST),(686,y+100))
        q=qa[k]; st='FAIL' if q['fails'] else ('WARN' if q['warns'] else 'PASS')
        txt=[k, f"ids: {' '.join(r['ids'])}", r['real'][:60], f"photo: {r['status'][:40]}",
             f"QA {st}  colours {q['info']['colours_all']}  regions@64 {q['info']['macro_regions_64px']}",
             f"AA {q['info']['aa_edge_pixels']}  stray {q['info']['stray_pixels']}  bbox {q['info']['bbox']}"]
        if k in FLAGS: txt.append("FLAG: "+FLAGS[k][:62])
        for j,t in enumerate(txt): d.text((766,y+10+j*16),t,fill=(250,210,90) if j==0 else ((255,140,120) if t.startswith('FLAG') else (220,220,220)))
    sh.save(f'{BASE}/proofs/proof_cpus_v5_{s+1:02d}.png')
cols=10; rows=(len(order)+cols-1)//cols
ov=Image.new('RGB',(cols*84+8,rows*90+30),(13,14,32)); d=ImageDraw.Draw(ov); d.text((6,6),"TET CPUs v5 SotN SCRATCH overview - all 75 at 64 px (nearest)",fill=(230,220,150))
for i,k in enumerate(order):
    x,y=6+(i%cols)*84,26+(i//cols)*90
    ov.paste(Image.open(f'{BASE}/icons_v5/{k}_v5sotn.png').convert('RGB').resize((64,64),Image.NEAREST),(x+6,y+14)); d.text((x,y),k[:13],fill=(170,170,190))
ov.save(f'{BASE}/proofs/overview_cpus_v5_64px.png')
print(n)
