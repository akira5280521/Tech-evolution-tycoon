"""Proof sheets for Batch 12B (nearest-neighbour only). Run from anywhere."""
import os,sys,json,subprocess,shutil
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,'scripts')
from PIL import Image,ImageDraw
import specs12b as S
os.makedirs('proofs',exist_ok=True); os.makedirs('var/svg',exist_ok=True)
qa={r['id']:r['status'] for r in json.load(open('qa/qa_12b.json'))}
K=S.ORDER
def ic(k): return Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB')
def at64(k): return ic(k).resize((64,64),Image.NEAREST)
cols=6; cw=150; rh=170
ov=Image.new('RGB',(cols*cw+8,5*rh+8),(30,30,34)); d=ImageDraw.Draw(ov)
for i,k in enumerate(K):
    s=at64(k).resize((128,128),Image.NEAREST); x=(i%cols)*cw+10; y=(i//cols)*rh+6; ov.paste(s,(x,y))
    d.text((x,y+134),k[:22],fill=(240,220,120)); d.text((x,y+148),f'64px (2x)  {qa[k]}',fill=(180,200,190))
ov.save('proofs/overview_12b_64px.png')
for tag in ('128px','64px'):
    cols=5; cw=276 if tag=='128px' else 220; rh=(256 if tag=='128px' else 128)+30
    sh=Image.new('RGB',(cols*cw+10,6*rh+10),(24,24,30)); d=ImageDraw.Draw(sh)
    for i,k in enumerate(K):
        x=(i%cols)*cw+10; y=(i//cols)*rh+8
        if tag=='128px': sh.paste(ic(k).resize((256,256),Image.NEAREST),(x,y))
        else: im=at64(k); sh.paste(im,(x,y)); sh.paste(im.resize((128,128),Image.NEAREST),(x+72,y))
        d.text((x,y+rh-24),f'{k} [{qa[k]}] '+('128 @2x' if tag=='128px' else '64 1x + 2x'),fill=(240,220,120))
    sh.save(f'proofs/tech_12b_{tag}.png')
# before/after: current PNG | current SVG placeholder (rendered) | v5
cur='repo/public/icons/tech/'
def svg(k):
    out=f'var/svg/{k}.png'
    if not os.path.exists(out):
        src=cur+f'placeholder/{k}.svg'
        if shutil.which('rsvg-convert'): subprocess.run(['rsvg-convert','-w','128','-h','128','-o',out,src])
        else:
            import cairosvg; cairosvg.svg2png(url=src,write_to=out,output_width=128,output_height=128)
    return Image.open(out).convert('RGBA')
cols=3; cw=3*132+20; rh=150
sh=Image.new('RGB',(cols*cw+10,10*rh+10),(24,24,30)); d=ImageDraw.Draw(sh)
for i,k in enumerate(K):
    x=(i%cols)*cw+10; y=(i//cols)*rh+8
    a=Image.open(cur+k+'.png').convert('RGB').resize((128,128),Image.NEAREST)
    b=Image.new('RGB',(128,128),(13,14,32))
    try: s=svg(k); b.paste(s,(0,0),s)
    except Exception as e: ImageDraw.Draw(b).text((6,56),'svg n/a',fill=(200,200,200))
    sh.paste(a,(x,y)); sh.paste(b,(x+132,y)); sh.paste(ic(k),(x+264,y)); d.text((x,y+132),f'{k[:24]}: PNG | SVG | v5',fill=(240,220,120))
sh.save('proofs/before_after_12b.png')
for s in range(0,30,3):
    sh=Image.new('RGB',(3*804,830),(24,24,30)); d=ImageDraw.Draw(sh)
    for i,k in enumerate(K[s:s+3]):
        sh.paste(ic(k).crop((14,14,114,114)).resize((800,800),Image.NEAREST),(i*804,0)); d.text((i*804+4,808),f'{k} 8x (crop 14-114)',fill=(240,220,120))
    sh.save(f'proofs/check8x_12b_{s//3+1:02d}.png')
print('sheets ok')
