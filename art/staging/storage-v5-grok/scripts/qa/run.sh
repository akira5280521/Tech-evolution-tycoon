#!/bin/bash
# icon_qa + rulebook + AA probe + 3x determinism + locked 3A check on ../icons_v5. Run from scripts/: bash qa/run.sh [dir]
cd "$(dirname "$0")/.." || exit 1
ROOT=..
D=${1:-../icons_v5}
F=$(for k in $(cat data/order.txt); do echo $D/${k}_v5sotn.png; done)
python3 qa/icon_qa.py $F > qa/icon_qa_ORDER.txt
python3 qa/icon_qa.py --json $F > qa/icon_qa_ORDER.json
python3 qa/rulebook_scratch.py $F > qa/rulebook_ORDER.txt
B3=$(python3 -c "from specs_3b import ORDER3B;print(' '.join('$D/'+k+'_v5sotn.png' for k in ORDER3B))")
python3 qa/icon_qa.py $B3 > qa/icon_qa_ORDER3B.txt
python3 qa/rulebook_scratch.py $B3 > qa/rulebook_ORDER3B.txt
echo "[combined 56]"; for s in PASS WARN FAIL; do echo "icon_qa $s $(grep -c "^$s" qa/icon_qa_ORDER.txt)"; done; tail -1 qa/rulebook_ORDER.txt
echo "[Batch 3B 26]"; for s in PASS WARN FAIL; do echo "icon_qa $s $(grep -c "^$s" qa/icon_qa_ORDER3B.txt)"; done; tail -1 qa/rulebook_ORDER3B.txt
python3 qa/aa_probe.py $F | python3 -c "import sys;print('aa_probe icons with hits:',sum(1 for l in sys.stdin if not l.rstrip().endswith('{}')))"
python3 -c "
import json;r=json.load(open('qa/icon_qa_ORDER.json'));print('stray total:',sum(x['info'].get('stray_pixels',0) for x in r),'| aa edges total:',sum(x['info'].get('aa_edge_pixels',0) for x in r))"
rm -rf $ROOT/var; python3 dbl.py; rm -rf $ROOT/var
echo "locked 3A byte-identical: $(cd $ROOT && sha256sum -c scripts/qa/locked_3a_sha256.txt 2>/dev/null | grep -c ': OK')/30"
echo "sha256 file match: $(cd $ROOT && sha256sum -c scripts/qa/sha256_out.txt --quiet && echo all_ok || echo MISMATCH)"
