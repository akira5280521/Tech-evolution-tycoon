#!/bin/bash
# Re-run icon_qa + rulebook check + AA probe + double-build determinism on ../icons_v5. Run from scripts/: bash qa/run.sh
cd "$(dirname "$0")/.." || exit 1
D=${1:-../icons_v5}
F=$(for k in $(cat data/order.txt); do echo $D/${k}_v5sotn.png; done)
python3 qa/icon_qa.py $F > qa/icon_qa.txt
python3 qa/icon_qa.py --json $F > qa/icon_qa.json
python3 qa/rulebook_scratch.py $F > qa/rulebook_scratch.txt
python3 qa/aa_probe.py $F > qa/aa_probe.txt
for s in PASS WARN FAIL; do echo $s $(grep -c "^$s" qa/icon_qa.txt); done; tail -1 qa/rulebook_scratch.txt
echo "AA probe icons with hits: $(awk '{ if ($2!="{}") b++ } END {print b+0}' qa/aa_probe.txt)"
echo "AA edge pixels total (icon_qa): $(python3 -c "
import json;print(sum(r['info'].get('aa_edge_pixels',0) for r in json.load(open('qa/icon_qa.json'))))")"
T=$(mktemp -d); python3 build.py $T >/dev/null
echo "double build vs $D: $(python3 - "$T" "$D" <<'PY'
import hashlib,sys,os
t,d=sys.argv[1],sys.argv[2]
ks=[l.strip() for l in open('data/order.txt') if l.strip()]
print(sum(hashlib.sha256(open(os.path.join(t,k+'_v5sotn.png'),'rb').read()).digest()==hashlib.sha256(open(os.path.join(d,k+'_v5sotn.png'),'rb').read()).digest() for k in ks),'of',len(ks),'identical')
PY
)"
rm -rf $T
echo "sha256 file match: $(cd $D && sha256sum -c ../scripts/qa/sha256_out.txt --quiet && echo all_ok || echo MISMATCH)"
python3 -c "
import json
for r in json.load(open('qa/icon_qa.json')):
  if r['fails'] or r['warns'] or r['info'].get('aa_edge_pixels'): print(r['file'].split('/')[-1][:-11], r['info']['macro_regions_64px'], 'aa',r['info'].get('aa_edge_pixels'), [m[:60] for m in r['fails']+r['warns']])"
