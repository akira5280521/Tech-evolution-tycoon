import sys
import os
ROOT=os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
BASE='..'
from PIL import Image,ImageDraw
D=sys.argv[1] if len(sys.argv)>1 else 'icons_v5'; tag=sys.argv[2] if len(sys.argv)>2 else ''
order=[l.strip() for l in open('data/order.txt') if l.strip()]
per=6
for s in range((len(order)+per-1)//per):
    ks=order[s*per:s*per+per]
    sh=Image.new('RGB',(3*(744+8),2*(744+24)),(40,40,48)); d=ImageDraw.Draw(sh)
    for i,k in enumerate(ks):
        im=Image.open(f'{BASE}/{D}/{k}_v5sotn.png').convert('RGB').crop((12,12,116,116))
        x,y=(i%3)*752,(i//3)*768
        sh.paste(im.resize((104*7,104*7),Image.NEAREST),(x+8,y+22)); d.text((x+8,y+6),k,fill=(255,230,120))
        sh.paste(Image.open(f'{BASE}/{D}/{k}_v5sotn.png').convert('RGB').resize((64,64),Image.NEAREST),(x+8+728-64,y+22))
    sh.save(f'{BASE}/proofs/check8x/check8x_{s+1:02d}{tag}.png')
