import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # staging root
import json
from PIL import Image,ImageDraw
from build import ORDER
Y={'m-2102':'1972','m-2107':'1972','m-4096':'1973','m-tms4030':'1973','m-4mcd':'1975','m-4027':'1976','m-16mcs':'1976','m-4116':'1977','m-4164':'1980','q-ext80':'1983','m-41256':'1984','m-simm256':'1986','m-cpq1':'1986','m-cpq2':'1986','m-cpq4':'1986','m-cpq8':'1986','m-a310-1':'1987','m-simm1':'1988','m-a310-4':'1990','m-simm4':'1991','m-simm72-4':'1992','m-a1200-chip':'1992','m-a1200-fast4':'1993','m-simm72':'1993','m-a1200-fast8':'1993','m-edo':'1995','q-coast256':'1995','q-coast512':'1996','m-pc66':'1997','m-pc100':'1998','m-pc133':'1999','m-rimm800':'1999','m-ddr266':'2000','m-ddr333':'2002'}
qa={r['file'].split('/')[-1][:-11]:('FAIL' if r['fails'] else 'WARN' if r['warns'] else 'PASS') for r in json.load(open('scripts/qa/icon_qa.json'))}
names=json.load(open('scripts/data/names.json'))
if __name__=='__main__':
    for s in range(0,len(ORDER),12):
        ks=ORDER[s:s+12]; W=256+64+24; H=256+30
        sh=Image.new('RGB',(3*W,4*H),(24,24,30)); dr=ImageDraw.Draw(sh)
        for i,k in enumerate(ks):
            im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB'); x=(i%3)*W+4; y=(i//3)*H+4
            sh.paste(im.resize((256,256),Image.NEAREST),(x,y)); sh.paste(im.resize((64,64),Image.NEAREST),(x+264,y+96))
            dr.text((x,y+258),f'#{s+i+1} {k} {Y[k]} {qa[k]}',fill=(240,220,120)); dr.text((x,y+270),names[k][:44],fill=(200,200,210))
        sh.save(f'proofs/proof_ram_2a_v5_{s//12+1:02d}.png')
    for s in range(0,len(ORDER),6):
        ks=ORDER[s:s+6]; sh=Image.new('RGB',(3*1032,2*1044),(24,24,30)); dr=ImageDraw.Draw(sh)
        for i,k in enumerate(ks):
            im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB').crop((14,14,114,114)).resize((800,800),Image.NEAREST)
            x=(i%3)*1032+4; y=(i//3)*1044+4; sh.paste(im,(x,y)); dr.text((x,y+804),f'#{s+i+1} {k} (8x, crop 14-114)',fill=(240,220,120))
        sh.save(f'proofs/check8x/check8x_{s//6+1:02d}.png')
