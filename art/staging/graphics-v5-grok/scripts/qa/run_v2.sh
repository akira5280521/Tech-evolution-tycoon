#!/bin/bash
# Re-run icon_qa + rulebook checks on ../icons. Run from scripts/: bash qa/run_v2.sh
cd "$(dirname "$0")/.." || exit 1
F=$(for k in $(cat data/order.txt); do echo ../icons/${k}_v5sotn.png; done)
python3 qa/icon_qa.py $F > qa/icon_qa_v2.txt
python3 qa/icon_qa.py --json $F > qa/icon_qa_v2.json
python3 qa/rulebook_scratch.py $F > qa/rulebook_scratch_v2.txt
for s in PASS WARN FAIL; do echo $s $(grep -c "^$s" qa/icon_qa_v2.txt); done; tail -1 qa/rulebook_scratch_v2.txt
echo "AA edge pixels total: $(python3 -c "
import json;print(sum(r['info'].get('aa_edge_pixels',0) for r in json.load(open('qa/icon_qa_v2.json'))))")"
python3 -c "
import json
for r in json.load(open('qa/icon_qa_v2.json')):
  if r['fails'] or r['warns'] or r['info'].get('aa_edge_pixels'): print(r['file'].split('/')[-1][:-11], r['info']['macro_regions_64px'], 'aa',r['info'].get('aa_edge_pixels'), [m[:40] for m in r['fails']+r['warns']])"
