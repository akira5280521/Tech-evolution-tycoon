import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # staging root
import json
from PIL import Image,ImageDraw
from specs_3a import ORDER3A
qa={r['file'].split('/')[-1][:-11]:('FAIL' if r['fails'] else 'WARN' if r['warns'] else 'PASS') for r in json.load(open('scripts/qa/icon_qa.json'))}
M=json.load(open('scripts/data/catalog_3a.json'))
# overview: labels in their own band under each row
cols=6; cw=150; rh=128+40
ov=Image.new('RGB',(cols*cw+8,((len(ORDER3A)+cols-1)//cols)*rh+8),(30,30,34)); dr=ImageDraw.Draw(ov)
for i,k in enumerate(ORDER3A):
    im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB').resize((64,64),Image.NEAREST).resize((128,128),Image.NEAREST)
    x=(i%cols)*cw+12; y=(i//cols)*rh+6; ov.paste(im,(x,y))
    dr.rectangle((x-4,y+130,x+136,y+160),fill=(22,22,26))
    dr.text((x,y+133),f'#{i+1} {k}',fill=(240,220,120)); dr.text((x,y+146),f"{M[k]['year']}  {qa[k]}",fill=(180,200,190))
ov.save('proofs/overview_storage_3a_v5_64px.png')
per=12; W=256+64+30+150; Hh=256+40
for s in range(0,len(ORDER3A),per):
    ks=ORDER3A[s:s+per]; sh=Image.new('RGB',(2*W+8,6*Hh+8),(24,24,30)); dr=ImageDraw.Draw(sh)
    for i,k in enumerate(ks):
        n=ORDER3A.index(k)+1; x=(i%2)*W+8; y=(i//2)*Hh+8
        im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB')
        sh.paste(im.resize((256,256),Image.NEAREST),(x,y)); sh.paste(im.resize((64,64),Image.NEAREST),(x+266,y+20))
        dr.text((x+266,y+88),'64 px',fill=(150,220,150))
        dr.text((x+266,y+110),f'#{n} {k}',fill=(240,220,120)); dr.text((x+266,y+124),f"{M[k]['year']}  QA {qa[k]}",fill=(200,220,200))
        nm=M[k]['name']
        for j in range(0,len(nm),26): dr.text((x+266,y+140+(j//26)*14),nm[j:j+26],fill=(200,200,210))
        dr.text((x+266,y+190),M[k]['view'],fill=(160,170,200))
    sh.save(f'proofs/proof_storage_3a_v5_{s//per+1:02d}.png')
for s in range(0,len(ORDER3A),3):
    ks=ORDER3A[s:s+3]; sh=Image.new('RGB',(3*804,830),(24,24,30)); dr=ImageDraw.Draw(sh)
    for i,k in enumerate(ks):
        im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB').crop((14,14,114,114)).resize((800,800),Image.NEAREST)
        sh.paste(im,(i*804,0)); dr.text((i*804+4,808),f'{k} 8x (crop 14-114)',fill=(240,220,120))
    sh.save(f'proofs/check8x/check8x_3a_{s//3+1:02d}.png')
