# 3 clean builds into var/c1..c3 + compare SHA-256 with icons_v5 (never rewrites icons_v5 or the saved qa/sha256_*.txt)
import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # staging root
import hashlib,subprocess,os,shutil
from specs import ORDER
for d in ('var/c1','var/c2','var/c3'):
    shutil.rmtree(d,ignore_errors=True); os.makedirs(d); subprocess.run(["python3","scripts/build.py",d],capture_output=True,check=True)
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
same=sum(h(f'var/c1/{k}_v5sotn.png')==h(f'var/c2/{k}_v5sotn.png')==h(f'var/c3/{k}_v5sotn.png')==h(f'icons_v5/{k}_v5sotn.png') for k in ORDER)
saved={l.split()[1].split('/')[-1]:l.split()[0] for l in open('scripts/qa/sha256_out.txt')}
match=sum(saved.get(f'{k}_v5sotn.png')==h(f'icons_v5/{k}_v5sotn.png') for k in ORDER)
print('identical across 3 clean builds + icons_v5:',same,'/',len(ORDER),'| icons_v5 match saved qa/sha256_out.txt:',match,'/',len(ORDER))
