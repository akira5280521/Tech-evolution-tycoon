import sys,json
from gpukit import card
import specs
DIM={'v-vdm1':(254,127),'v-dazzler':(254,127),'v-videoterm':(180,72),'v-cga':(335,107),'v-mda':(335,107),'v-herc':(254,107),
'v-colorplus':(335,107),'v-ega':(335,107),'v-vga':(335,107),'v-et4000':(220,107),'v-r4000':(240,107),'v-928':(280,107),
'v-millennium':(190,107),'v-virge':(185,107),'a-righteous':(185,107),'v-verite':(205,107),'a-monster':(185,107),'a-apoc3d':(170,107),
'v-ragepro':(195,107),'a-m3d':(140,107),'v-riva128':(170,107),'a-apocalypse':(160,107),'a-blaster2':(190,107),'v-tnt':(180,107),
'a-voodoo2':(190,107),'a-obsidian':(320,107),'v-gf256':(185,107),'v-voodoo3':(180,107),'v-radeon':(185,107),'v-voodoo5':(240,107),
'v-gf3':(200,107),'v-9700':(190,107),'v-ti4600':(215,107),'v-6800':(220,111),'v-x1800':(240,111),'v-8800':(267,111),'v-4870':(241,111),
'v-gtx280':(267,111),'v-5870':(267,111),'v-gtx480':(267,111),'v-7970':(280,111),'v-gtx680':(254,111),'v-290x':(305,113),
'v-gtx980':(267,111),'v-1080':(267,111),'v-vega64':(267,111),'v-2080':(267,116),'v-5700xt':(267,111),'v-6800xt':(267,120),
'v-3080':(285,112),'v-7900xtx':(331,136),'v-a770':(267,115),'v-4090':(304,137),'v-b580':(272,115),
'br-sli':(80,30),'br-cf':(100,30),'br-hbsli':(84,40),'br-nvlink':(70,40)}
def main():
  ids=sys.argv[1:] or list(specs.S)
  res={}
  for k in ids:
    f,kw=specs.S[k]; L,H=DIM[k]
    if k.startswith('br-'):
        c=card(L,H,None,scale=0.9 if L<90 else 0.8)
    else: c=card(L,H,kw.get('bracket','L'))
    f(c); c.finish(); res[k]=c.save(f'out/{k}_v5sotn.png')
  print(res)
if __name__=='__main__': main()
