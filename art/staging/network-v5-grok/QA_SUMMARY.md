# QA summary - Hardware Batch 9: Network v5 SotN (39 icons, Mar 1972 - Jan 2024), approved by Andrew Dec 12, 2026
- icon_qa: 39 PASS / 0 WARN / 0 FAIL (qa/icon_qa.txt, qa/icon_qa.json)
- rulebook (repo thresholds + Andrew 18-110 + no #000000): 0 failing (qa/rulebook.txt)
- aa_probe: 0 icons with hits; AA edge pixels 0; stray pixels 0
- Palette: 50 colours on every icon; zero #FFFFFF / #000000; brightest RGB sum 728 (< #FDFBF7 = 751); (7,8,20) only as drop shadow outside the object
- 64 px: >=3 macro regions on all 39; silhouette IoU min 0.93; top-left brighter than bottom-right on all 39
- Safe box: union bbox x18-110 / y18-110
- Determinism: dbl.sh, 3 clean builds, 39/39 SHA-256 identical (qa/sha256_out.txt, qa/sha256_b1..b3.txt); seeds zlib.crc32 only
- 8x review: all 39 inspected on sheets/check8x/check8x_network_01..13.png + overview + proofs; fixed: 3 WARNs (n-localtalk, l-ags, l-edr only 2 macro regions -> grey label/panel, darker cable, taller EDR with wider ears; n-ax200 key light -> data-matrix block moved top-right), thin 1U faces (is4/edr/quantum/synoptix/nexus made 22-30 px tall so cages read at 64 px), solid-gold M.2/mini-PCIe edges (-> pitch-2 contacts with dark gaps), invisible label lines on 7260/BE200
- Untouched: main, public/, PR #229, release builds; no push, no PR
