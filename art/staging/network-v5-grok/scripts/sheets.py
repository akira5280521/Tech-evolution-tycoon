import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # staging root
import json,subprocess
from PIL import Image,ImageDraw
from specs import ORDER
md=subprocess.run(['git','-C','/workspace/gpu-batch/repo','show','origin/main:docs/catalog/hardware-catalog.md'],capture_output=True,text=True).stdout
sec=md.split('## Network (39)')[1].split('\n## ')[0]
cat={}
for l in sec.splitlines():
    if l.startswith('| ') and not l.startswith('| Part ID') and not l.startswith('| ---'):
        c=[x.strip() for x in l.strip('|').split('|')]
        cat[c[0]]=dict(id=c[0],name=c[1],real=c[2],era=c[3],spec=c[4],icon=c[5])
assert len(cat)==39 and set(cat)==set(ORDER),(len(cat),set(cat)^set(ORDER))
json.dump([cat[k] for k in ORDER],open('scripts/data/catalog_network_39.json','w'),indent=1)
qa={r['file'].split('/')[-1][:-11]:('FAIL' if r['fails'] else 'WARN' if r['warns'] else 'PASS') for r in json.load(open('scripts/qa/icon_qa.json'))}
yr=lambda k: cat[k]['era'].split('/')[-1].strip()
# overview at 64 px (shown 2x nearest), chronological
cols=6; cw=150; rh=172
ov=Image.new('RGB',(cols*cw+8,((len(ORDER)+cols-1)//cols)*rh+8),(30,30,34)); dr=ImageDraw.Draw(ov)
for i,k in enumerate(ORDER):
    im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB').resize((64,64),Image.NEAREST).resize((128,128),Image.NEAREST)
    x=(i%cols)*cw+12; y=(i//cols)*rh+6; ov.paste(im,(x,y))
    dr.rectangle((x-4,y+131,x+136,y+163),fill=(22,22,26))
    dr.text((x,y+134),f'#{i+1} {k}',fill=(240,220,120)); dr.text((x,y+148),f'{yr(k)}  {qa[k]}',fill=(180,200,190))
ov.save('proofs/overview_network_v5_64px.png')
# proof sheets 10 per sheet
per=10; W=256+64+30+190; Hh=256+40
for s in range(0,len(ORDER),per):
    ks=ORDER[s:s+per]; sh=Image.new('RGB',(2*W+8,5*Hh+8),(24,24,30)); dr=ImageDraw.Draw(sh)
    for i,k in enumerate(ks):
        n=ORDER.index(k)+1; x=(i%2)*W+8; y=(i//2)*Hh+8
        im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB')
        sh.paste(im.resize((256,256),Image.NEAREST),(x,y)); sh.paste(im,(x+266,y)); sh.paste(im.resize((64,64),Image.NEAREST),(x+266,y+134))
        dr.text((x+340,y+150),'64 px',fill=(150,220,150)); dr.text((x+400,y+20),'128 px',fill=(150,220,150))
        dr.text((x+266,y+206),f'#{n} {k}  {yr(k)}  QA {qa[k]}',fill=(240,220,120))
        nm=cat[k]['name']+' = '+cat[k]['real'].replace(' (standard or generic part)',' (generic)')
        for j in range(0,min(len(nm),96),32): dr.text((x+266,y+222+(j//32)*13),nm[j:j+32],fill=(200,200,210))
    sh.save(f'proofs/proof_network_v5_{s//per+1:02d}.png')
# 8x check sheets, 3 per sheet, crop 14-114
for s in range(0,len(ORDER),3):
    ks=ORDER[s:s+3]; sh=Image.new('RGB',(3*804,830),(24,24,30)); dr=ImageDraw.Draw(sh)
    for i,k in enumerate(ks):
        im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB').crop((14,14,114,114)).resize((800,800),Image.NEAREST)
        sh.paste(im,(i*804,0)); dr.text((i*804+4,808),f'#{ORDER.index(k)+1} {k} 8x (crop 14-114)',fill=(240,220,120))
    sh.save(f'proofs/check8x/check8x_network_{s//3+1:02d}.png')
print('sheets ok')
