"""Proof sheets for Batch 12A (nearest-neighbour only). Run from anywhere."""
import os,sys,json
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,'scripts')
from PIL import Image,ImageDraw
import specs12a as S
qa={r['id']:r['status'] for r in json.load(open('qa/qa_12a.json'))}
M=json.load(open('icon_id_map.json'))
GR={'materials':S.ORDER[:15],'facilities':['servers','bench','mine','cluster','rigs','museum-32'],'eras':S.ORDER[20:]}
ALL=GR['materials']+GR['facilities']+GR['eras']
def ic(k): return Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB')
def at64(k):
    im=ic(k); return im if im.size==(32,32) else im.resize((64,64),Image.NEAREST)
# overview: every icon at 64 px (32 badge at native 32), shown 2x
cols=9; cw=150; rh=170
ov=Image.new('RGB',(cols*cw+8,((len(ALL)+cols-1)//cols)*rh+8),(30,30,34)); d=ImageDraw.Draw(ov)
for i,k in enumerate(ALL):
    s=at64(k); s=s.resize((s.width*2,s.height*2),Image.NEAREST); x=(i%cols)*cw+10; y=(i//cols)*rh+6; ov.paste(s,(x,y))
    d.text((x,y+134),f'{k}',fill=(240,220,120)); d.text((x,y+148),f'{M[k]["group"]}  {qa[k]}',fill=(180,200,190))
ov.save('proofs/overview_12a_64px.png')
# per group: 128 px sheet (native, 2x) and 64 px sheet (64 native shown 1x and 2x)
for g,ks in GR.items():
    cols=5
    for tag,fn,sc in (('128px',lambda k: ic(k),2),('64px',at64,2)):
        cw=128*sc+20 if tag=='128px' else 64*sc+80; rh=(128*sc if tag=='128px' else 64*sc)+36
        sh=Image.new('RGB',(cols*cw+10,((len(ks)+cols-1)//cols)*rh+10),(24,24,30)); d=ImageDraw.Draw(sh)
        for i,k in enumerate(ks):
            im=fn(k); x=(i%cols)*cw+10; y=(i//cols)*rh+8
            if tag=='64px': sh.paste(im,(x,y)); big=im.resize((im.width*sc,im.height*sc),Image.NEAREST); sh.paste(big,(x+70,y))
            else: sh.paste(im.resize((im.width*sc,im.height*sc),Image.NEAREST) if im.width==128 else im.resize((256,256),Image.NEAREST),(x,y))
            d.text((x,y+rh-30),f'{k} [{qa[k]}] {"native 32 badge" if k=="museum-32" else tag+(" @2x" if tag=="128px" else " 1x + 2x")}',fill=(240,220,120))
        sh.save(f'proofs/{g}_12a_{tag}.png')
# before / after (current repo icon vs v5), both shown at 2x of their native grid scaled to 128 box
cur='repo/public/icons/'
cols=6; cw=2*128+30; rh=150
sh=Image.new('RGB',(cols*cw+10,((len(ALL)+cols-1)//cols)*rh+10),(24,24,30)); d=ImageDraw.Draw(sh)
for i,k in enumerate(ALL):
    x=(i%cols)*cw+10; y=(i//cols)*rh+8
    src=M[k]['current_file']
    if src.endswith('.png') and os.path.exists('repo/'+src):
        a=Image.open('repo/'+src).convert('RGB'); a=a.resize((128,128),Image.NEAREST)
    else:
        a=Image.new('RGB',(128,128),(35,29,77)); ImageDraw.Draw(a).text((8,56),'SVG fallback',fill=(143,134,201))
    b=ic(k); b=b.resize((128,128),Image.NEAREST)
    sh.paste(a,(x,y)); sh.paste(b,(x+132,y)); d.text((x,y+132),f'{k}: before | v5',fill=(240,220,120))
sh.save('proofs/before_after_12a.png')
# 8x zoom check sheets (crop 14-114), 3 per sheet
ks=[k for k in ALL if k!='museum-32']
for s in range(0,len(ks),3):
    sh=Image.new('RGB',(3*804,830),(24,24,30)); d=ImageDraw.Draw(sh)
    for i,k in enumerate(ks[s:s+3]):
        sh.paste(ic(k).crop((14,14,114,114)).resize((800,800),Image.NEAREST),(i*804,0)); d.text((i*804+4,808),f'{k} 8x (crop 14-114)',fill=(240,220,120))
    sh.save(f'proofs/check8x_12a_{s//3+1:02d}.png')
ic('museum-32').resize((256,256),Image.NEAREST).save('proofs/check8x_12a_museum-32.png')
# before / after for the Dec 13 changed icons: repo current | 12A first pass (prev12a, pre-review) | final
CH=['consoles','mine','silicon','germanium','radios','supercomputers','laptops']
sh=Image.new('RGB',(len(CH)*3*136//2*2//2+10,10),(0,0,0))
cw=3*132+16; sh=Image.new('RGB',(4*cw+10,((len(CH)+3)//4)*168+10),(24,24,30)); d=ImageDraw.Draw(sh)
for i,k in enumerate(CH):
    x=(i%4)*cw+8; y=(i//4)*168+6
    a=Image.open('repo/'+M[k]['current_file']).convert('RGB').resize((128,128),Image.NEAREST)
    p='prev12a/%s_v5sotn.png'%k
    b=Image.open(p).convert('RGB') if os.path.exists(p) else a
    sh.paste(a,(x,y)); sh.paste(b,(x+132,y)); sh.paste(ic(k),(x+264,y)); d.text((x,y+134),k+': repo | 12A pass 1 | final',fill=(240,220,120))
sh.save('proofs/before_after_changed_12a.png')
print('sheets ok')
