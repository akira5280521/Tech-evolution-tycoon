import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # staging root
import sys,json
from PIL import Image,ImageDraw
from build import ORDER,ORDER3B
cat={r['id']:r for r in json.load(open('scripts/data/catalog_drives_56.json'))}
def overview(ks,out,num0,cols,qa=None):
    cw=150; rh=128+40
    ov=Image.new('RGB',(cols*cw+8,((len(ks)+cols-1)//cols)*rh+8),(30,30,34)); dr=ImageDraw.Draw(ov)
    for i,k in enumerate(ks):
        im=Image.open(f'icons_v5/{k}_v5sotn.png').convert('RGB').resize((64,64),Image.NEAREST).resize((128,128),Image.NEAREST)
        x=(i%cols)*cw+12; y=(i//cols)*rh+6; ov.paste(im,(x,y))
        dr.rectangle((x-4,y+130,x+136,y+160),fill=(22,22,26))
        dr.text((x,y+133),f'#{ORDER.index(k)+1} {k}',fill=(240,220,120)); dr.text((x,y+146),cat[k]['era'].split('/')[-1].strip()+('  '+qa[k] if qa else ''),fill=(180,200,190))
    ov.save(out)
if __name__=='__main__':
    overview(ORDER3B,sys.argv[1],30,7)
