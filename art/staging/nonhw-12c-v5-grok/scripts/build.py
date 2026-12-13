"""Build Batch 12C icons: python3 scripts/build.py [outdir]. 26 research-row icons at 128x128."""
import sys,os,zlib
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); os.chdir(os.path.dirname(HERE))
import specs12c as S
def main():
    out=sys.argv[1] if len(sys.argv)>1 else 'icons_v5'; os.makedirs(out,exist_ok=True)
    for k in S.ORDER:
        ic=S.T[k](); ic.finish(zlib.crc32(k.encode())); n=ic.save(f'{out}/{k}_v5sotn.png'); print(k,n,end='; ')
if __name__=='__main__': main()
