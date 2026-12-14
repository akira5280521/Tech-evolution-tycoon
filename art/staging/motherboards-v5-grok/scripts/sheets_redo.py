import os
import json,os
from PIL import Image,ImageDraw
order=[l.strip() for l in open('data/order.txt') if l.strip()]
red=[l.strip() for l in open('data/redo_keys.txt') if l.strip()]
P={p['key']:p for p in json.load(open('data/photos.json'))}
Q={r['file'].split('/')[-1][:-11]:r for r in json.load(open('qa/icon_qa.json'))}
FL=json.load(open('../flags.json')); IDM=json.load(open('../icon_id_map.json'))['map']
NOTES=json.load(open('data/redo_notes.json'))
for f in os.listdir('../proofs'):
    if f.startswith('proof_motherboards_v5_redo_'): os.remove('../proofs/'+f)
n=0
for s in range(0,len(red),10):
    rows=red[s:s+10]; RH=262
    W=Image.new('RGB',(1600,RH*len(rows)+30),(26,26,32)); d=ImageDraw.Draw(W)
    d.text((6,6),'ROUND 2 REDO  |  ref photo  |  new 128 @2x  |  new 64  |  round-1 64  |  ID / QA / notes',fill=(255,200,90))
    for i,k in enumerate(rows):
        y=30+i*RH
        _p='/workspace/rp/8/'+P[k]['photo']
        ph=(Image.open(_p) if os.path.exists(_p) else Image.new('RGB',(330,250),(60,60,70))).convert('RGB'); ph.thumbnail((330,250)); W.paste(ph,(6,y))
        ic=Image.open(f'../icons_v5/{k}_v5sotn.png'); W.paste(ic.resize((256,256),Image.NEAREST),(345,y)); W.paste(ic.resize((64,64),Image.NEAREST),(612,y))
        d.text((612,y+68),'new 64',fill=(160,200,160))
        r1=f'data/icons_round1/{k}_v5sotn.png'
        if os.path.exists(r1): W.paste(Image.open(r1).resize((64,64),Image.NEAREST),(690,y)); d.text((690,y+68),'round-1',fill=(200,160,160))
        else: d.text((690,y+24),'NEW\n(split)',fill=(255,150,150))
        q=Q[k]['info']; ids=[a for a,b in IDM.items() if b==k]
        txt=[f"#{order.index(k)+1}. {k}  ({P[k]['real']})", f"catalog ids: {', '.join(ids)}",
             f"QA: {'PASS' if not Q[k]['fails'] and not Q[k]['warns'] else 'WARN/FAIL'}  colours {q['colours_all']}  regions@64 {q['macro_regions_64px']}  aa {q.get('aa_edge_pixels')}",
             f"R2: {NOTES.get(k,'')}"]+[f"flag: {f}" for f in FL.get(k,[])]
        yy=y+4
        for j,tl in enumerate(txt):
            while tl:
                d.text((770,yy),tl[:118],fill=(255,230,120) if j==0 else (210,210,220)); tl=tl[118:]; yy+=15
    n+=1; W.save(f'../proofs/proof_motherboards_v5_redo_{n:02d}.png')
print(n)
