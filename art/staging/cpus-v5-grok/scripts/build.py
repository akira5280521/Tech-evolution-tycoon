"""CPUs v5 SotN generator (Grok Game Dev). Run from scripts/: python3 build.py [outdir]
Default outdir is ../icons_v5. Order comes from data/order.txt. Round-1 specs (specs.py) are overridden by the
approved round-2 redo specs (specs2.py) for the 26 flagged keys. Seeds use zlib.crc32 only."""
import sys,os,zlib
ROOT=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,ROOT); os.chdir(ROOT)
from specs import S
from specs2 import S2
S.update(S2)
out=sys.argv[1] if len(sys.argv)>1 else '../icons_v5'
os.makedirs(out,exist_ok=True)
order=[l.strip() for l in open('data/order.txt') if l.strip()]
miss=[k for k in order if k not in S]; assert not miss,miss
for k in order:
    c=S[k](); c.finish(zlib.crc32(k.encode())); n=c.save(f'{out}/{k}_v5sotn.png')
print('built',len(order))
