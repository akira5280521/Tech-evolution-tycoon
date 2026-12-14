import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # staging root
import json
from PIL import Image,ImageDraw
from build import ORDER,ORDER2A
from specs_2b import ORDER2B
qa={r['file'].split('/')[-1][:-11]:('FAIL' if r['fails'] else 'WARN' if r['warns'] else 'PASS') for r in json.load(open('scripts/qa/icon_qa.json'))}
names=json.load(open('scripts/data/names.json'))
yr={r[0]:r[2].split('/')[-1].strip() for r in json.load(open('scripts/data/catalog_memory_62.json'))}
def overview(ks,out,num0=0,cols=7):
    cw=148; rh=128+48
    ov=Image.new('RGB',(cols*cw+8,((len(ks)+cols-1)//cols)*rh+8),(30,30,34)); dr=ImageDraw.Draw(ov)
    for i,k in enumerate(ks):
        im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB').resize((64,64),Image.NEAREST).resize((128,128),Image.NEAREST)
        x=(i%cols)*cw+14; y=(i//cols)*rh+6; ov.paste(im,(x,y))
        dr.text((x,y+134),f'#{num0+i+1} {k}',fill=(240,220,120)); dr.text((x,y+148),f'{yr[k]}  {qa[k]}',fill=(180,200,190))
    ov.save(out)
overview(ORDER2B,'proofs/overview_ram_2b_v5_64px.png',34)
overview(ORDER,'proofs/overview_ram_all62_v5_64px.png',0,9)
per=10; W=256+64+40; H=256+44
for s in range(0,len(ORDER2B),per):
    ks=ORDER2B[s:s+per]; sh=Image.new('RGB',(2*W+8,5*H+8),(24,24,30)); dr=ImageDraw.Draw(sh)
    for i,k in enumerate(ks):
        n=ORDER.index(k)+1; x=(i%2)*W+8; y=(i//2)*H+8
        im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB')
        sh.paste(im.resize((256,256),Image.NEAREST),(x,y)); sh.paste(im.resize((64,64),Image.NEAREST),(x+266,y+96))
        dr.text((x+266,y+164),'64 px',fill=(150,220,150))
        dr.text((x,y+260),f'#{n} {k}  {yr[k]}  QA {qa[k]}',fill=(240,220,120)); dr.text((x,y+274),names[k][:50],fill=(200,200,210))
    sh.save(f'proofs/proof_ram_2b_v5_{s//per+1:02d}.png')
for s in range(0,len(ORDER2B),3):
    ks=ORDER2B[s:s+3]; sh=Image.new('RGB',(3*804,830),(24,24,30)); dr=ImageDraw.Draw(sh)
    for i,k in enumerate(ks):
        im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB').crop((14,14,114,114)).resize((800,800),Image.NEAREST)
        sh.paste(im,(i*804,0)); dr.text((i*804+4,808),f'{k} 8x (crop 14-114)',fill=(240,220,120))
    sh.save(f'proofs/check8x/check8x_2b_{s//3+1:02d}.png')
