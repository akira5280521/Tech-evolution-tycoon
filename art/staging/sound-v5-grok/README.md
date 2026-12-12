# Sound Cards v5 SotN - Grok staging (Batch 6, approved by Andrew Dec 12, 2026)
Staging only: nothing here is wired into public/ or the game.

- icons_v5/<key>_v5sotn.png: 33 approved Sound Card icons (Jun 1981 - Jun 2019), 128x128 on #0D0E20.
- icon_id_map.json: maps all 33 catalog ids to icons_v5/<key>_v5sotn.png.
- proofs/: overview_sound_v5_64px.png, proof_sound_v5_01..04.png, check8x/check8x_sound_01..11.png.
- QA_SUMMARY.md, flags.json (photo sources, mismatches, inferred details, Andrew's 9 decisions in _approvals), LESSONS.md, SOURCES.txt.
- scripts/: generator (build.py, specs.py, soundkit.py, powerkit.py, coolkit.py, storagekit.py, cpukit.py), dbl.py (3 clean builds + sha256),
  sheets.py (overview, proof and 8x sheets), data/ (order.txt, catalog_sound_33.json),
  qa/ (run.sh, icon_qa.py, rulebook_scratch.py + vendored rulebook_check.py, aa_probe.py, saved sha256 and QA outputs).
  Reference photos are not staged. All paths are relative to this folder, so a clean rebuild works anywhere.

Andrew's decisions (Dec 12, 2026):
1. s-sb: Keep as drawn from the CT1320B photo (manifest S3 mismatch noted in flags.json).
2. s-dss: Keep as drawn (ivory speaker + DB25 dongle per catalog; replica/inferred note in flags.json).
3. s-echo2: Keep as drawn (inferred Apple II speech card; ad-photo note in flags.json).
4. s-awe32: Keep as drawn (inferred CT3900 layout from box photo noted in flags.json).
5. s-xmeridian: Keep as drawn (component side inferred from back-side photo noted in flags.json).
6. s-covox: Keep as drawn per photo (modern replica note in flags.json).
7. s-sc55: Keep as drawn (SC-55mkII revision note in flags.json).
8. s-zxr & s-ae7: Approved card-only as drawn (outboard pod/daughterboard/control box omitted).
9. Apple II cards (s-echo2, s-mockingboard): Approved as drawn (no bracket, 50-pin tab bottom-right).

Rebuild + verify, from scripts/:
  python3 build.py /tmp/sound_rebuild   # then compare with ../icons_v5
  bash qa/run.sh                        # icon_qa 33 PASS/0 WARN/0 FAIL, rulebook, AA probe, stray, 3x determinism
Sheets (from scripts/): python3 sheets.py
