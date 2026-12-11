import os
import json
from PIL import Image,ImageDraw
order=[l.strip() for l in open('data/order.txt') if l.strip()]
P={p['key']:p for p in json.load(open('data/photos.json'))}
Q={r['file'].split('/')[-1][:-11]:r for r in json.load(open('qa/icon_qa.json'))}
FL=json.load(open('../flags.json'))
IDM=json.load(open('../icon_id_map.json'))['map']
n=0
for s in range(0,len(order),11):
    rows=order[s:s+11]; RH=262
    W=Image.new('RGB',(1500,RH*len(rows)+10),(26,26,32)); d=ImageDraw.Draw(W)
    for i,k in enumerate(rows):
        y=i*RH+6
        _p='/workspace/rp/8/'+P[k]['photo']
        ph=(Image.open(_p) if os.path.exists(_p) else Image.new('RGB',(330,250),(60,60,70))).convert('RGB'); ph.thumbnail((330,250)); W.paste(ph,(6,y))
        ic=Image.open(f'../icons_v5/{k}_v5sotn.png'); W.paste(ic.resize((256,256),Image.NEAREST),(345,y)); W.paste(ic.resize((64,64),Image.NEAREST),(612,y))
        q=Q[k]['info']; ids=[a for a,b in IDM.items() if b==k]
        txt=[f"{s+i+1}. {k}  ({P[k]['real']})", f"catalog ids: {', '.join(ids)}",
             f"QA: {'PASS' if not Q[k]['fails'] and not Q[k]['warns'] else 'WARN/FAIL'}  colours {q['colours_all']}  regions@64 {q['macro_regions_64px']}  aa {q.get('aa_edge_pixels')}  iou {q['iou_64']}",
             f"bbox {q['bbox']}"]+[f"flag: {f}" for f in FL.get(k,['photo straight-on, exact item'])]
        for j,tl in enumerate(txt): d.text((690,y+4+j*16),tl[:110],fill=(255,230,120) if j==0 else (210,210,220))
    n+=1; W.save(f'../proofs/proof_motherboards_v5_{n:02d}.png')
print(n)
