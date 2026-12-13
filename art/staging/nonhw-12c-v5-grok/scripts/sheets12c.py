"""Proof sheets for Batch 12C (nearest-neighbour only). Run from anywhere."""
import os,sys,json,colorsys,subprocess
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,'scripts')
from PIL import Image,ImageDraw
import specs12c as S
os.makedirs('proofs',exist_ok=True)
qa={r['id']:r['status'] for r in json.load(open('qa/qa_12c.json'))} if os.path.exists('qa/qa_12c.json') else {}
K=S.ORDER; N=len(K)
def ic(k): return Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB')
def at64(k): return ic(k).resize((64,64),Image.NEAREST)
PM=json.load(open('var/pixelmark.json'))   # cells from the real JS loop (var/pixelmark.mjs, ResearchPage.jsx PixelMark)
def pixelmark(id):
    im=Image.new('RGB',(16,16),(0x14,0x12,0x2a))
    for x,y,h,l in PM[id]:
        r,g,b=colorsys.hls_to_rgb(h/360,l/100,.7); im.putpixel((x,y),(int(r*255+.5),int(g*255+.5),int(b*255+.5)))
    return im.resize((128,128),Image.NEAREST)
NEAR=json.load(open('var/nearest.json'))
cols=7; cw=150; rh=170
ov=Image.new('RGB',(cols*cw+8,4*rh+8),(30,30,34)); d=ImageDraw.Draw(ov)
for i,k in enumerate(K):
    s=at64(k).resize((128,128),Image.NEAREST); x=(i%cols)*cw+10; y=(i//cols)*rh+6; ov.paste(s,(x,y))
    d.text((x,y+134),k[:22],fill=(240,220,120)); d.text((x,y+148),f'64px (2x)  {qa.get(k,"")}',fill=(180,200,190))
ov.save('proofs/overview_12c_64px.png')
for tag in ('128px','64px'):
    cols=5; cw=276 if tag=='128px' else 220; rh=(256 if tag=='128px' else 128)+30
    sh=Image.new('RGB',(cols*cw+10,((N+cols-1)//cols)*rh+10),(24,24,30)); d=ImageDraw.Draw(sh)
    for i,k in enumerate(K):
        x=(i%cols)*cw+10; y=(i//cols)*rh+8
        if tag=='128px': sh.paste(ic(k).resize((256,256),Image.NEAREST),(x,y))
        else: im=at64(k); sh.paste(im,(x,y)); sh.paste(im.resize((128,128),Image.NEAREST),(x+72,y))
        d.text((x,y+rh-24),f'{k} [{qa.get(k,"")}] '+('128 @2x' if tag=='128px' else '64 1x + 2x'),fill=(240,220,120))
    sh.save(f'proofs/research_12c_{tag}.png')
cols=2; cw=3*132+20; rh=150
sh=Image.new('RGB',(cols*cw+10,13*rh+10),(24,24,30)); d=ImageDraw.Draw(sh)
for i,k in enumerate(K):
    x=(i%cols)*cw+10; y=(i//cols)*rh+8
    sh.paste(pixelmark(k),(x,y))
    nf=NEAR.get(k)
    b=Image.new('RGB',(128,128),(13,14,32))
    if nf and os.path.exists(nf[0]): b=Image.open(nf[0]).convert('RGB').resize((128,128),Image.NEAREST)
    sh.paste(b,(x+132,y)); sh.paste(ic(k),(x+264,y))
    d.text((x,y+132),f'{k}: PixelMark | {(nf[1] if nf else "none")[:20]} | v5',fill=(240,220,120))
sh.save('proofs/before_after_12c.png')
for s in range(0,N,3):
    sh=Image.new('RGB',(3*804,830),(24,24,30)); d=ImageDraw.Draw(sh)
    for i,k in enumerate(K[s:s+3]):
        sh.paste(ic(k).crop((14,14,114,114)).resize((800,800),Image.NEAREST),(i*804,0)); d.text((i*804+4,808),f'{k} 8x (crop 14-114)',fill=(240,220,120))
    sh.save(f'proofs/check8x_12c_{s//3+1:02d}.png')
# phone-size: 56 css box at 1.4x zoom on a dpr-3 phone ~ the 32 px tech row slot; show each at 32 and 48 px nearest
sh=Image.new('RGB',(N*52+10,70),(24,24,30))
for i,k in enumerate(K): sh.paste(ic(k).resize((48,48),Image.NEAREST),(10+i*52,10))
sh.save('proofs/phone_12c_48px.png')
print('sheets ok')
