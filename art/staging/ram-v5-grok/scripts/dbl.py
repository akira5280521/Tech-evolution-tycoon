import os as _os
_os.chdir(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))  # staging root
import hashlib,subprocess,os
from build import ORDER
for d in ('var/b1','var/b2'):
    os.makedirs(d,exist_ok=True); subprocess.run(["python3","scripts/build.py",d],capture_output=True)
subprocess.run(["python3","scripts/build.py","icons_v5"],capture_output=True)
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
same=sum(h(f'var/b1/{k}_v5sotn.png')==h(f'var/b2/{k}_v5sotn.png')==h(f'icons_v5/{k}_v5sotn.png') for k in ORDER)
open('scripts/qa/sha256_out.txt','w').write(''.join(f"{h(f'icons_v5/{k}_v5sotn.png')}  {k}_v5sotn.png\n" for k in ORDER))
print('identical',same,'/',len(ORDER))
