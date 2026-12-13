import sys,zlib,os
import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # staging root
_os.sys.path.insert(0,_os.path.dirname(_os.path.abspath(__file__)))
import specs
from specs import ORDER
def make(k):
    ic=specs.S[k]()
    if hasattr(ic,'fingers') and hasattr(ic,'br'):   # gpukit card
        ic.finish(); return ic
    ic.finish(zlib.crc32(k.encode())); return ic
def main():
    out=sys.argv[1] if len(sys.argv)>1 else 'icons_v5'
    for k in (sys.argv[2:] or ORDER):
        ic=make(k); p=f'{out}/{k}_v5sotn.png'; n=ic.save(p)
        if os.path.exists(p[:-4]+'_8x.png'): os.remove(p[:-4]+'_8x.png')  # gpukit side output
        print(k,n,end='; ')
if __name__=='__main__': main()
