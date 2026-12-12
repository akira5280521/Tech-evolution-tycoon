import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # staging root
import sys,zlib
import specs
from specs import ORDER
def main():
    out=sys.argv[1] if len(sys.argv)>1 else 'icons_v5'
    D=specs.S()
    for k in (sys.argv[2:] or ORDER):
        ic=D[k](); ic.finish(zlib.crc32(k.encode())); n=ic.save(f'{out}/{k}_v5sotn.png'); print(k,n,end='; ')
if __name__=='__main__': main()
