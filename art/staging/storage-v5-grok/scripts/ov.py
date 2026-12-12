import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # staging root
import sys,json
from PIL import Image,ImageDraw
from specs_3a import ORDER3A
d=sys.argv[1]; o=sys.argv[2]
cols=6; cw=150; rh=128+40
ov=Image.new('RGB',(cols*cw+8,((len(ORDER3A)+cols-1)//cols)*rh+8),(30,30,34)); dr=ImageDraw.Draw(ov)
for i,k in enumerate(ORDER3A):
    im=Image.open(f'{d}/{k}_v5sotn.png').convert('RGB').resize((64,64),Image.NEAREST).resize((128,128),Image.NEAREST)
    x=(i%cols)*cw+12; y=(i//cols)*rh+6; ov.paste(im,(x,y)); dr.text((x,y+134),f'#{i+1} {k}',fill=(240,220,120))
ov.save(o)
