import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # staging root
import hashlib,subprocess,os
from build import ORDER
for d in ('var/c1','var/c2','var/c3'):
    os.makedirs(d,exist_ok=True); subprocess.run(["python3","scripts/build.py",d],capture_output=True)
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
same=sum(h(f'var/c1/{k}_v5sotn.png')==h(f'var/c2/{k}_v5sotn.png')==h(f'var/c3/{k}_v5sotn.png')==h(f'icons_v5/{k}_v5sotn.png') for k in ORDER)
open('/tmp/storage_sha256_rebuild.txt','w').write(''.join(f"{h(f'icons_v5/{k}_v5sotn.png')}  icons_v5/{k}_v5sotn.png\n" for k in ORDER))
print('identical across 3 clean builds + icons_v5:',same,'/',len(ORDER))
