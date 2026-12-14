"""Build Batch 12A icons: python3 scripts/build.py [outdir]. 128 icons via specs12a; museum-32 is a native 32x32 badge."""
import sys,os,zlib
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); os.chdir(os.path.dirname(HERE))
import specs12a as S
from badge32 import museum32
def main():
    out=sys.argv[1] if len(sys.argv)>1 else 'icons_v5'; os.makedirs(out,exist_ok=True)
    for k in S.ORDER:
        ic=S.S[k](); ic.finish(zlib.crc32(k.encode())); S.clear_gaps(ic); n=ic.save(f'{out}/{k}_v5sotn.png'); print(k,n,end='; ')
    print('museum-32',museum32(f'{out}/museum-32_v5sotn.png'))
if __name__=='__main__': main()
