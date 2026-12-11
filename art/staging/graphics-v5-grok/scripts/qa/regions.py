import sys,numpy as np
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from icon_qa import components
from PIL import Image
def regs(path):
    a=np.array(Image.open(path).convert('RGB').resize((64,64),Image.NEAREST)).astype(int)
    k=a//48; key=k[...,0]*100+k[...,1]*10+k[...,2]
    g=~((a==[13,14,32]).all(2)|(a==[7,8,20]).all(2)); out=[]
    for v in np.unique(key[g]):
        for c in components((key==v)&g):
            if c[0]>=12: out.append((c[0],int(v),c[1:]))
    return sorted(out,reverse=True)[:6]
for f in sys.argv[1:]: print(f.split('/')[-1][:-11],regs(f))
