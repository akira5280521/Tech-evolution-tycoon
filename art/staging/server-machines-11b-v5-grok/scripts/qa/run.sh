#!/bin/bash
# icon_qa + rulebook + AA probe + 3x determinism on ../icons_v5. Run from scripts/: bash qa/run.sh [dir]
# Writes fresh QA output to var/qa_out/ so the saved qa/ outputs are not rewritten.
cd "$(dirname "$0")/.." || exit 1
ROOT=..
D=${1:-../icons_v5}
mkdir -p $ROOT/var/qa_out; O=$ROOT/var/qa_out
F=$(for k in $(cat data/order.txt); do echo $D/${k}_v5sotn.png; done)
python3 qa/icon_qa.py $F > $O/icon_qa.txt
python3 qa/icon_qa.py --json $F > $O/icon_qa.json
python3 qa/rulebook_scratch.py $F > $O/rulebook.txt
echo "[Server-Research Machines Batch 11B: 27]"; for s in PASS WARN FAIL; do echo "icon_qa $s $(grep -c "^$s" $O/icon_qa.txt)"; done; tail -1 $O/rulebook.txt; grep ^FAIL $O/rulebook.txt
python3 qa/aa_probe.py $F | python3 -c "import sys;print('aa_probe icons with hits:',sum(1 for l in sys.stdin if not l.rstrip().endswith('{}')))"
python3 -c "
import json;r=json.load(open('$O/icon_qa.json'));print('stray total:',sum(x['info'].get('stray_pixels',0) for x in r),'| aa edges total:',sum(x['info'].get('aa_edge_pixels',0) for x in r),'| colours:',sorted(set(x['info']['colours_all'] for x in r)))"
python3 dbl.py; rm -rf $ROOT/var
