"""Motherboards & systems v5 SotN generator (Grok Game Dev). Run from scripts/: python3 build.py [outdir]
Default outdir ../icons_v5. Final Round 3 = specs.py -> specs2.py -> specs3.py. Seeds zlib.crc32 only."""
import sys,os,mbkit
ROOT=os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
from specs3 import S
order=[l.strip() for l in open('data/order.txt') if l.strip()]
out=sys.argv[1] if len(sys.argv)>1 else '../icons_v5'
miss=[k for k in order if k not in S]; print('missing',miss)
for k in order:
    if k in S: mbkit.build(S[k],k,f'{out}/{k}_v5sotn.png')
