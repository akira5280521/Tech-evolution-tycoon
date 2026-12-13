import numpy as np,sys
from PIL import Image
from collections import Counter
for f in sys.argv[1:]:
  rgb=np.array(Image.open(f).convert('RGB')).astype(int)
  g=np.array((13,14,32),float); cols=Counter(map(tuple,rgb.reshape(-1,3)))
  gm=(rgb==[13,14,32]).all(2)|(rgb==[7,8,20]).all(2); out=Counter()
  for y in range(1,127):
    for x in range(1,127):
      if gm[y,x] or (rgb[y,x]==[7,8,20]).all() or cols[tuple(rgb[y,x])]>12: continue
      if not any(gm[y+dy,x+dx] for dx,dy in((1,0),(-1,0),(0,1),(0,-1))): continue
      p=rgb[y,x].astype(float)
      for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
        if gm[y+dy,x+dx]: continue
        q=rgb[y+dy,x+dx]-g
        if q@q<1: continue
        t=(p-g)@q/(q@q)
        if .1<t<.9 and np.abs(p-(g+t*q)).sum()<=6: out[(tuple(rgb[y,x]),tuple(rgb[y+dy,x+dx]))]+=1;break
  print(f,dict(out))
