import sys
import os
ROOT=os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
BASE='..'
from PIL import Image,ImageDraw
from specs2 import S2
tag=sys.argv[1] if len(sys.argv)>1 else ''
order=[l.strip() for l in open('data/order.txt') if l.strip() and l.strip() in S2]
per=6
for s in range((len(order)+per-1)//per):
    ks=order[s*per:s*per+per]
    sh=Image.new('RGB',(3*752,2*768),(40,40,48)); d=ImageDraw.Draw(sh)
    for i,k in enumerate(ks):
        im=Image.open(f'{BASE}/icons_v5/{k}_v5sotn.png').convert('RGB')
        x,y=(i%3)*752,(i//3)*768
        sh.paste(im.crop((12,12,116,116)).resize((728,728),Image.NEAREST),(x+8,y+22)); d.text((x+8,y+6),k,fill=(255,230,120))
        sh.paste(im.resize((64,64),Image.NEAREST),(x+8+728-64,y+22))
    sh.save(f'{BASE}/proofs/check8x/check8x_redo_{s+1:02d}{tag}.png')
print(order)
