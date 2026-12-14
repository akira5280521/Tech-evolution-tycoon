import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # staging root
import json,sys
from PIL import Image,ImageDraw
from build import ORDER,ORDER3B
from ov2 import overview
qa={r['file'].split('/')[-1][:-11]:('FAIL' if r['fails'] else 'WARN' if r['warns'] else 'PASS') for r in json.load(open('scripts/qa/icon_qa_ORDER.json'))}
cat={r['id']:r for r in json.load(open('scripts/data/catalog_drives_56.json'))}
overview(ORDER3B,'proofs/overview_storage_3b_v5_64px.png',30,7,qa)
overview(ORDER,'proofs/overview_storage_all56_v5_64px.png',0,8,qa)
per=10; W=256+64+30+170; Hh=256+40
for s in range(0,len(ORDER3B),per):
    ks=ORDER3B[s:s+per]; sh=Image.new('RGB',(2*W+8,5*Hh+8),(24,24,30)); dr=ImageDraw.Draw(sh)
    for i,k in enumerate(ks):
        n=ORDER.index(k)+1; x=(i%2)*W+8; y=(i//2)*Hh+8
        im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB')
        sh.paste(im.resize((256,256),Image.NEAREST),(x,y)); sh.paste(im.resize((64,64),Image.NEAREST),(x+266,y+20))
        dr.text((x+266,y+88),'64 px',fill=(150,220,150))
        dr.text((x+266,y+110),f'#{n} {k}',fill=(240,220,120)); dr.text((x+266,y+124),cat[k]['era'].split('/')[-1].strip()+f'  QA {qa[k]}',fill=(200,220,200))
        nm=cat[k]['name']
        for j in range(0,len(nm),28): dr.text((x+266,y+140+(j//28)*14),nm[j:j+28],fill=(200,200,210))
    sh.save(f'proofs/proof_storage_3b_v5_{s//per+1:02d}.png')
for s in range(0,len(ORDER3B),3):
    ks=ORDER3B[s:s+3]; sh=Image.new('RGB',(3*804,830),(24,24,30)); dr=ImageDraw.Draw(sh)
    for i,k in enumerate(ks):
        im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB').crop((14,14,114,114)).resize((800,800),Image.NEAREST)
        sh.paste(im,(i*804,0)); dr.text((i*804+4,808),f'{k} 8x (crop 14-114)',fill=(240,220,120))
    sh.save(f'proofs/check8x/check8x_3b_{s//3+1:02d}.png')
