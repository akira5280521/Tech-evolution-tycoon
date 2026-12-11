import os
import json
from PIL import Image,ImageDraw
order=[l.strip() for l in open('data/order.txt') if l.strip()]
ch=[l.strip() for l in open('data/r3_keys.txt') if l.strip()]
P={p['key']:p for p in json.load(open('data/photos.json'))}
Q={r['file'].split('/')[-1][:-11]:r for r in json.load(open('qa/icon_qa.json'))}
G=[('POST-2015 DARK BOARDS #106-#139',lambda i,k:i>=106),
   ('NeXTcube',lambda i,k:k=='b-nextcube'),
   ('KEYBOARD COMPUTERS',lambda i,k:k in 'b-orchard2p b-vic20 b-coco b-trs80m3 b-zx80 b-bbcb b-zx81 b-ti994a b-800xl b-520st b-c128 b-1040st b-a1200'.split()),
   ('BEIGE / OPEN-CASE SYSTEMS',lambda i,k:k in 'b-pc9801 b-pcjr b-tandy1000 b-amiga1000 b-deskpro b-deskpro386s b-pc1512 b-iigs b-a2000 b-ps2m50 b-a310 b-a4000 b-pm6100'.split()),
   ('TAN / GOLD BOARDS',lambda i,k:k in 'b-440lx b-440bx b-mvp3 b-amd750 b-be6 b-820 b-kt7'.split()),
   ('GREEN BOARDS',lambda i,k:k in 'b-5150 b-4dx2 b-430nx b-440fx b-pro133a b-850 b-kt266a b-8rda b-915btx b-nf3gb'.split())]
pages=[];used=set()
for name,f in G:
    ks=[k for k in ch if f(order.index(k)+1,k) and k not in used]; used|=set(ks)
    for s in range(0,len(ks),12): pages.append((name+(f'  (part {s//12+1})' if len(ks)>12 else ''),ks[s:s+12]))
assert used==set(ch),set(ch)-used
CW,CH=400,330
for n,(name,ks) in enumerate(pages,1):
    W=Image.new('RGB',(4*CW,40+3*CH),(26,26,32)); d=ImageDraw.Draw(W)
    d.text((8,10),f'ROUND 3 POLISH  |  {name}  |  new 128 @2x  |  new 64  |  round-2 64  |  sheet {n}/{len(pages)}',fill=(255,200,90))
    for i,k in enumerate(ks):
        x=(i%4)*CW+8; y=40+(i//4)*CH
        ic=Image.open(f'../icons_v5/{k}_v5sotn.png'); W.paste(ic.resize((256,256),Image.NEAREST),(x,y))
        W.paste(ic.resize((64,64),Image.NEAREST),(x+266,y)); d.text((x+266,y+66),'new 64',fill=(160,200,160))
        W.paste(Image.open(f'data/icons_round2/{k}_v5sotn.png').resize((64,64),Image.NEAREST),(x+266,y+86)); d.text((x+266,y+152),'round 2',fill=(200,160,160))
        q=Q[k]; ok='PASS' if not q['fails'] and not q['warns'] else 'WARN/FAIL'
        d.text((x,y+262),f"#{order.index(k)+1}  {k}",fill=(255,230,120)); d.text((x,y+278),P[k]['real'][:44],fill=(210,210,220))
        d.text((x,y+294),f"QA {ok}  colours {q['info']['colours_all']}  regions@64 {q['info']['macro_regions_64px']}  aa {q['info'].get('aa_edge_pixels')}",fill=(170,200,170))
    W.save(f'../proofs/proof_motherboards_v5_r3_{n:02d}.png')
print(len(pages))
