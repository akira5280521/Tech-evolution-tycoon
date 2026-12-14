"""Batch 12B QA: icon_qa.py (11C, unchanged) + Andrew's batch rules (<=50 colours, brightest RGB sum <751, no #FFFFFF/#000000,
ground #0D0E20) + text heuristic (icon_qa caption rows) + 3 clean deterministic builds. Writes qa/ outputs. Run from batch root."""
import json,subprocess,sys,os,hashlib,shutil
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0,'scripts'); sys.path.insert(0,'scripts/qa')
import specs12b as S, icon_qa as Q
import numpy as np
from PIL import Image
os.makedirs('qa',exist_ok=True)
rows=[]; G=(13,14,32)
for k in S.ORDER:
    p=f'icons_v5/{k}_v5sotn.png'; im=Image.open(p).convert('RGB'); a=np.array(im).reshape(-1,3)
    cols={tuple(c) for c in a}; bright=int(a.sum(1).max()); badge=False
    r={'id':k,'size':im.size,'colours':len(cols),'ground':tuple(a[0])==G,'white':(255,255,255) in cols,'black':(0,0,0) in cols,'brightest_sum':bright,'fails':[],'warns':[]}
    if not badge:
        q=Q.check_icon(p,G,Q.SHADOW_DEFAULT); I=q['info']
        r.update(bbox=I.get('bbox'),macro64=I.get('macro_regions_64px'),stray=I.get('stray_pixels'),aa=I.get('aa_edge_pixels'),iou64=I.get('iou_64'),text_rows=len(I.get('caption_rows',[])),keyTLvsBR=I.get('lum_topleft_vs_bottomright'))
        r['fails']+=q['fails']; r['warns']+=q['warns']
        if r['stray']: r['fails'].append('stray pixels')
        if r['aa']: r['fails'].append('AA edge pixels')
        if (r['macro64'] or 0)<3: r['fails'].append('<3 macro regions at 64')
        bb=r['bbox']
        if bb:
            cx=(bb[0]+bb[2])/2; cy=(bb[1]+bb[3])/2; r['center']=(cx,cy)
            if abs(cx-64)>4 or abs(cy-64)>4: r['warns'].append('object centre (%.1f,%.1f) >4 px off (64,64)'%(cx,cy))
            if bb[0]<18 or bb[1]<18 or bb[2]>111 or bb[3]>111: r['fails'].append('outside x18-110/y18-110')
    else:
        if im.size!=(32,32): r['fails'].append('badge not 32x32')
        r['warns'].append('native 32x32 UI badge by design (title icon, test-locked 32); 128 rules for macro/64px n/a')
    if r['colours']>50: r['fails'].append('>50 colours')
    if r['white'] or r['black']: r['fails'].append('pure white/black')
    if bright>=751: r['fails'].append('brightest sum >=751')
    if not r['ground']: r['fails'].append('corner not ground')
    r['status']='FAIL' if r['fails'] else 'WARN' if r['warns'] else 'PASS'; rows.append(r)
json.dump(rows,open('qa/qa_12b.json','w'),indent=1,default=str)
with open('qa/qa_12b.txt','w') as f:
    for r in rows: f.write(f"{r['status']} {r['id']} size={r['size']} col={r['colours']} max_sum={r['brightest_sum']} ground={r['ground']} white={r['white']} black={r['black']} macro64={r.get('macro64')} stray={r.get('stray')} aa={r.get('aa')} text_rows={r.get('text_rows')} bbox={r.get('bbox')} | {'; '.join(r['fails']+r['warns'])}\n")
from collections import Counter
print(Counter(r['status'] for r in rows))
for r in rows:
    if r['status']!='PASS': print(r['status'],r['id'],r['fails'],r['warns'])
# determinism: 3 clean builds
H=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
ks=S.ORDER; sums=[]
for i in (1,2,3):
    d=f'var/build{i}'; shutil.rmtree(d,ignore_errors=True); subprocess.run(['python3','scripts/build.py',d],check=True,capture_output=True)
    sums.append({k:H(f'{d}/{k}_v5sotn.png') for k in ks})
    open(f'qa/sha256_b{i}.txt','w').write(''.join(f'{sums[-1][k]}  {k}_v5sotn.png\n' for k in ks))
same=sum(sums[0][k]==sums[1][k]==sums[2][k]==H(f'icons_v5/{k}_v5sotn.png') for k in ks)
open('qa/sha256_out.txt','w').write(''.join(f'{H(f"icons_v5/{k}_v5sotn.png")}  {k}_v5sotn.png\n' for k in ks))
print('identical across 3 clean builds + icons_v5:',same,'/',len(ks))
