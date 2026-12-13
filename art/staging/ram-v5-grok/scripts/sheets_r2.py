import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # staging root
import json
from PIL import Image,ImageDraw
from build import ORDER,ORDER2A
from sheets import Y
qa={r['file'].split('/')[-1][:-11]:('FAIL' if r['fails'] else 'WARN' if r['warns'] else 'PASS') for r in json.load(open('scripts/qa/icon_qa.json'))}
names=json.load(open('scripts/data/names.json'))
CH=['m-2102','m-2107','m-4096','m-4027','m-4116','m-41256','m-cpq1','m-cpq2','m-simm4','m-simm72-4','m-a1200-chip','m-pc66','m-pc100','m-ddr266','m-ddr333']
# overview: 64 px icons at 2x with a 30 px label band under each row (labels never touch icons)
cols=7; cw=148; ich=128; lab=34; rh=ich+lab+10
ov=Image.new('RGB',(cols*cw+8,((len(ORDER2A)+cols-1)//cols)*rh+8),(30,30,34)); dr=ImageDraw.Draw(ov)
for i,k in enumerate(ORDER2A):
    im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB').resize((64,64),Image.NEAREST).resize((128,128),Image.NEAREST)
    x=(i%cols)*cw+14; y=(i//cols)*rh+6; ov.paste(im,(x,y))
    dr.text((x,y+ich+4),f'#{i+1} {k}',fill=(240,220,120)); dr.text((x,y+ich+17),('R2 ' if k in CH else '')+qa[k],fill=(150,220,150) if k in CH else (190,190,200))
ov.save('proofs/overview_ram_2a_v5_r2_64px.png')
# 64 px true-size overview too
ov1=Image.new('RGB',(cols*96+8,((len(ORDER2A)+cols-1)//cols)*(64+30)+8),(30,30,34)); d1=ImageDraw.Draw(ov1)
for i,k in enumerate(ORDER2A):
    im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB').resize((64,64),Image.NEAREST)
    x=(i%cols)*96+14; y=(i//cols)*94+6; ov1.paste(im,(x,y)); d1.text((x,y+68),f'#{i+1}',fill=(240,220,120))
pass  # 1x overview not staged
# proof sheets: changed icons, 6 per sheet: new 128@2x | new 64 | R1 64
per=6; W=256+64+64+40; H=256+40
for s in range(0,len(CH),per):
    ks=CH[s:s+per]; sh=Image.new('RGB',(2*W+8,3*H+8),(24,24,30)); dr=ImageDraw.Draw(sh)
    for i,k in enumerate(ks):
        n=ORDER2A.index(k)+1; x=(i%2)*W+8; y=(i//2)*H+8
        new=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB'); old=Image.open(f'scripts/data/r1/{k}_v5sotn.png').convert('RGB')
        sh.paste(new.resize((256,256),Image.NEAREST),(x,y)); sh.paste(new.resize((64,64),Image.NEAREST),(x+266,y+80)); sh.paste(old.resize((64,64),Image.NEAREST),(x+340,y+80))
        dr.text((x+266,y+148),'new 64',fill=(150,220,150)); dr.text((x+340,y+148),'R1 64',fill=(200,160,160))
        dr.text((x,y+260),f'#{n} {k} {Y[k]}  QA {qa[k]}',fill=(240,220,120)); dr.text((x,y+274),names[k][:48],fill=(200,200,210))
    sh.save(f'proofs/proof_ram_2a_v5_r2_{s//per+1:02d}.png')
# 8x checks of changed icons, 3 per sheet
for s in range(0,len(CH),3):
    ks=CH[s:s+3]; sh=Image.new('RGB',(3*804,830),(24,24,30)); dr=ImageDraw.Draw(sh)
    for i,k in enumerate(ks):
        im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB').crop((14,14,114,114)).resize((800,800),Image.NEAREST)
        sh.paste(im,(i*804,0)); dr.text((i*804+4,808),f'{k} R2 8x (crop 14-114)',fill=(240,220,120))
    sh.save(f'proofs/check8x/check8x_r2_{s//3+1:02d}.png')
