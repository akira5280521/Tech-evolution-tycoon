import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # staging root
from PIL import Image
from build import ORDER
cs=[];mx=0;bb=[999,999,0,0]
for k in ORDER:
    im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB'); px=list(im.getdata()); cs.append(len(set(px)))
    mx=max(mx,max(sum(p) for p in px))
    for i,p in enumerate(px):
        if p not in((13,14,32),):
            x,y=i%128,i//128; bb=[min(bb[0],x),min(bb[1],y),max(bb[2],x),max(bb[3],y)]
print(min(cs),max(cs),mx,bb)
