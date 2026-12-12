# Lessons - Sound batch 6 v5 (Dec 12, 2026)
- soundkit.py (on coolkit/storagekit/cpukit) adds card() geometry (true L:H ratio, bracket R for ISA/Apple II slot, L for PCI/PCIe), fingers() (5-row gold so 3 rows survive the 64 px sample), bracket(), chip(), dips(), jacks() (no gaps, so the jack column stays one region), db15(), pot(), caps(), shield(), ledbar().
- Relight by quadrant leaves a hard seam across the PCB. Use a diagonal (u+v) threshold with 4x4 Bayer dither, and run it before AND after finish() (the BR rim brightens the BR quadrant).
- 2 px discs (caps) turn into star/cross shapes at 8x. Use 4x4 squares with a dark centre.
- On black PCBs (Z, ZxR) the macro-region test needs a solid accent of about 20x18 px or more (a red shroud with a small dark centre). A 3 px ring breaks up at 64 px.
- Random gold specks on a shield read as glyphs at 8x. Use a solid shape with a regular spot grid.
- Check every manifest photo is the right object: the s-sb photo was an S3 VGA card, and s-echo2/s-dss/s-covox were an ad, a replica and a DIY clone.
