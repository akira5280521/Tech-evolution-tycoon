import sys,os
from PIL import Image,ImageDraw
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0,'scripts'); import specs12a as S
ks=S.ORDER+['museum-32']; cols=9; cw=260; out=sys.argv[1]; sc=int(sys.argv[2]) if len(sys.argv)>2 else 2
sh=Image.new('RGB',(cols*cw,((len(ks)+cols-1)//cols)*(cw+14)),(30,30,34)); d=ImageDraw.Draw(sh)
for i,k in enumerate(ks):
    im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB')
    im=im.resize((256,256),Image.NEAREST)
    x=(i%cols)*cw;y=(i//cols)*(cw+14); sh.paste(im,(x,y)); d.text((x+2,y+258),k,fill=(240,220,120))
sh.save(out)
