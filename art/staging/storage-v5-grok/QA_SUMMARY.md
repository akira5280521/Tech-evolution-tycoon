# Storage drives v5 SotN - Batch 3A (1951-2006) QA summary (Dec 11, 2026, scratch only)
Folder: /workspace/scratch/storage-batch-v5/  Icons: icons_v5/<key>_v5sotn.png (30)
Untouched: main, public/, PR #229, builds/PRs. Nothing pushed.

Catalog: Drives section of docs/catalog/hardware-catalog.md (eba9ac2) = 56 items (>50) -> split.
- Batch 3A (built): 30 items, Mar 1951 - Jul 2006 (vintage, mechanical, mainframe storage, PATA/SCSI/first SATA, tape cartridges).
- Batch 3B (next): 26 items, 2007-2023 (iodrive, hdd1t, d-7k1000, d-spinpoint, d-vraptor, d-x25m, pod, d-vertex, d-3tb, d-840pro, he6,
  d-850evo, flasharray, ssd2t, d-950pro, d-10tb, d-900p, d-mx500, d-mp600, d-970evo, d-18tb, d-980pro, d-sn850, d-990pro, d-t700, d-24tb).
- Floppy/optical/cassette/Zip drives (r-* items) are catalogued under "Other", not Drives; not included.

QA (all 30):
- icon_qa: 30 PASS / 0 WARN / 0 FAIL (macro regions at 64 px 3-19; TL key-light pass on all)
- rulebook_scratch: 30 icons, 0 failing
- aa_probe: 0 icons with hits; icon_qa AA edge pixels 0; stray pixels 0
- Palette: 50 colours on every icon; no #FFFFFF / #000000; brightest RGB sum 728 (limit 751, < #FDFBF7)
- Safe box: art bbox x19-109 / y19-109 on #0D0E20 (inside 18-110)
- Determinism: zlib.crc32 seeds; 3 clean builds (var/b1..b3) 30/30 SHA-256 identical to icons_v5 (qa/sha256_out.txt)
- 8x: all 30 inspected (sheets/check8x/check8x_3a_01..10) + 64 px overview; fixed dome rings spilling past
  the cover (d-16gp, d-75gxp), circle nubs on discs, invisible LPS S-groove, look-alike silver drives.

Sheets: sheets/overview_storage_3a_v5_64px.png, sheets/proof_storage_3a_v5_01..03.png, sheets/check8x/check8x_3a_01..10.png

# Batch 3B (2007-2023, 26 icons) - built Dec 11, 2026 PM; Batch 3A LOCKED
- Locked 3A: qa/locked_3a_sha256.txt (30 hashes, saved before 3B work); sha256sum -c -> 30/30 OK after final build.
- New file specs_3b.py (3A code untouched); build.py builds ORDER = ORDER3A + ORDER3B (56).
- icon_qa 3B: 26 PASS / 0 WARN / 0 FAIL; combined 56 PASS / 0 WARN / 0 FAIL (qa/icon_qa_ORDER3B.*, qa/icon_qa_ORDER.*)
- rulebook_scratch: 26 / 56 icons, 0 failing; aa_probe 0 hits; AA edge pixels 0; stray 0
- Palette 50 colours on every icon; no #FFFFFF/#000000; brightest RGB sum 728 (<751)
- Safe box: 3B bbox x19-109 / y25-100; all 56 x19-109 / y19-109
- Determinism: 3 clean builds (var/c1..c3) 56/56 SHA-256 identical (qa/sha256_out.txt)
- 8x: all 26 checked (check8x_3b_01..09) + both 64 px overviews; fixed M.2 regions, TL light on iodrive/hdd1t, T700 PCB stubs.
- Sheets: overview_storage_3b_v5_64px.png, overview_storage_all56_v5_64px.png, proof_storage_3b_v5_01..03.png
