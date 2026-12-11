"""v2 proof sheets -> ../proofs/. Run from this folder: python3 sheets_v2.py
Reference photos are NOT included in this folder. If PHOTOS are unavailable the photo column shows a placeholder,
Regenerating without the photos replaces the photo column with a placeholder, so the approved proof PNGs in ../proofs/ are kept as delivered."""
import os,sys
ROOT=os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
ICONDIR=os.path.join(os.path.dirname(ROOT),'icons'); PROOFS=os.path.join(os.path.dirname(ROOT),'proofs')
if os.environ.get('REGEN')!='1': sys.exit('set REGEN=1 to regenerate the proof sheets (photos are not bundled; see QA_SUMMARY.md)')
import json,os
from PIL import Image,ImageDraw
refs={r['id']:r for r in json.load(open('data/cards.json'))}
order=[l.strip() for l in open('data/order.txt')]
qa={r['file'].split('/')[-1].replace('_v5sotn.png',''):r for r in json.load(open('qa/icon_qa_v2.json'))}
REPO=os.path.join(ROOT,'..','..','..','..','public','icons','bench')+os.sep
RH=136
for s in range(6):
    sh=Image.new('RGB',(1280,10*RH+30),(24,24,34)); d=ImageDraw.Draw(sh)
    d.text((8,8),f"TET Graphics v5 SotN SCRATCH proof sheet {s+1}/6 - cols: reference photo | NEW 128 | NEW 64 | NEW 3x | CURRENT repo icon @eba9ac2 (128)",fill=(230,220,150))
    for i,k in enumerate(order[s*10:s*10+10]):
        y=30+i*RH; r=refs[k]
        php=r.get('photo','')
        if php and os.path.exists(php):
            ph=Image.open(php).convert('RGB'); ph.thumbnail((300,128)); sh.paste(ph,(8,y+4))
        else: d.text((8,y+60),"reference photo not bundled",fill=(150,150,170))
        new=Image.open(os.path.join(ICONDIR,f'{k}_v5sotn.png')).convert('RGB')
        sh.paste(new,(318,y+4)); sh.paste(new.resize((64,64),Image.NEAREST),(452,y+36))
        sh.paste(new.crop((14,34,114,94)).resize((300,180),Image.NEAREST).crop((0,25,300,153)),(522,y+4))
        cp=REPO+k+'.png'
        if os.path.exists(cp): sh.paste(Image.open(cp).convert('RGB').resize((128,128),Image.NEAREST),(830,y+4))
        else: d.text((840,y+60),"no repo icon",fill=(200,120,120))
        q=qa[k]; st='FAIL' if q['fails'] else ('WARN' if q['warns'] else 'PASS')
        txt=[k, r['name'], r['real'][:40], f"photo: {r['status']}", f"qa {st} col {q['info']['colours_all']} reg64 {q['info'].get('macro_regions_64px')}"]
        if r['notes']: txt.append(r['notes'][:40])
        for j,t in enumerate(txt): d.text((968,y+6+j*14),t,fill=(220,220,220) if j else (250,210,90))
    sh.save(os.path.join(PROOFS,f'proof_graphics_v5_{s+1:02d}_v2.png'))
ov=Image.new('RGB',(10*76+8,6*86+30),(13,14,32)); d=ImageDraw.Draw(ov); d.text((6,6),"TET Graphics v5 SotN SCRATCH overview - all 60 at 64 px (nearest)",fill=(230,220,150))
for i,k in enumerate(order):
    x,y=6+(i%10)*76,26+(i//10)*86
    ov.paste(Image.open(os.path.join(ICONDIR,f'{k}_v5sotn.png')).convert('RGB').resize((64,64),Image.NEAREST),(x,y+12)); d.text((x,y),k[:12],fill=(170,170,190))
ov.save(os.path.join(PROOFS,'overview_graphics_v5_64px_v2.png'))
