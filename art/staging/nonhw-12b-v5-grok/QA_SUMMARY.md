# Batch 12B QA (Dec 13 2026 CT)
Result: 25 PASS / 5 WARN / 0 FAIL. Determinism: 3 clean builds, 30/30 SHA-256 identical to icons_v5.

All 30: 128x128, ground #0D0E20, 48-50 colours, no #FFFFFF / #000000, brightest RGB sum 728 (<751), 0 stray pixels,
0 AA edge pixels, 0 caption/text rows, >=3 macro regions at 64 px (min 3), bbox inside x18-110 / y18-110,
object centre within 1.5 px (x) / 3.5 px (y) of (64,64).

WARN (all the same recommendation-level check: top-left quadrant not brighter than bottom-right):
- 08 glass-blowing machine (glowing bottle centre-right), 10 thermionic emission (bright galvanometer face right),
  14 ENIAC (light knob row along the bottom), 17 silicon transistor (bright header/leads low), 27 RGB LEDs (dark reel left).

8x + 64 px review: fixed the cool rim floating inside gaps (dark back panels on 06, 07, 08, 10, 13, 14, 15, 16, 21, 27),
re-centred 02, 10, 16, 21, 24, rebuilt 04 card chain, 09 lamp (lit glass, solid base), 12 triode plate, 26 sphere nubs, 27 strip.
Not run: tesseract text check (not installed); built-in caption check found 0.

## Per icon
```
PASS 01-groundwood-pulping size=(128, 128) col=48 max_sum=701 ground=True white=False black=False macro64=7 stray=0 aa=0 text_rows=0 bbox=(21, 23, 110, 108) | 
PASS 02-paper-machine size=(128, 128) col=48 max_sum=707 ground=True white=False black=False macro64=11 stray=0 aa=0 text_rows=0 bbox=(19, 31, 110, 98) | 
PASS 03-difference-engine size=(128, 128) col=48 max_sum=690 ground=True white=False black=False macro64=4 stray=0 aa=0 text_rows=0 bbox=(21, 21, 110, 108) | 
PASS 04-analytical-engine size=(128, 128) col=48 max_sum=691 ground=True white=False black=False macro64=4 stray=0 aa=0 text_rows=0 bbox=(18, 21, 110, 110) | 
PASS 05-boolean-algebra size=(128, 128) col=48 max_sum=678 ground=True white=False black=False macro64=5 stray=0 aa=0 text_rows=0 bbox=(19, 25, 110, 106) | 
PASS 06-electric-tabulator size=(128, 128) col=48 max_sum=698 ground=True white=False black=False macro64=6 stray=0 aa=0 text_rows=0 bbox=(19, 21, 110, 108) | 
PASS 07-telegraph-line size=(128, 128) col=48 max_sum=599 ground=True white=False black=False macro64=5 stray=0 aa=0 text_rows=0 bbox=(18, 19, 110, 108) | 
WARN 08-glass-blowing-machine size=(128, 128) col=48 max_sum=678 ground=True white=False black=False macro64=10 stray=0 aa=0 text_rows=0 bbox=(19, 19, 110, 108) | top-left quadrant is not brighter than bottom-right: key light should be warm top-left (rec; not valid for emissive-heavy icons)
PASS 09-incandescent-lamp size=(128, 128) col=48 max_sum=705 ground=True white=False black=False macro64=3 stray=0 aa=0 text_rows=0 bbox=(41, 18, 90, 110) | 
WARN 10-thermionic-emission size=(128, 128) col=48 max_sum=698 ground=True white=False black=False macro64=6 stray=0 aa=0 text_rows=0 bbox=(22, 26, 107, 101) | top-left quadrant is not brighter than bottom-right: key light should be warm top-left (rec; not valid for emissive-heavy icons)
PASS 11-diode-valve size=(128, 128) col=48 max_sum=678 ground=True white=False black=False macro64=3 stray=0 aa=0 text_rows=0 bbox=(31, 19, 100, 110) | 
PASS 12-triode size=(128, 128) col=48 max_sum=690 ground=True white=False black=False macro64=3 stray=0 aa=0 text_rows=0 bbox=(43, 18, 88, 108) | 
PASS 13-computable-numbers size=(128, 128) col=48 max_sum=691 ground=True white=False black=False macro64=6 stray=0 aa=0 text_rows=0 bbox=(18, 27, 110, 106) | 
WARN 14-electronic-computer size=(128, 128) col=48 max_sum=678 ground=True white=False black=False macro64=11 stray=0 aa=0 text_rows=0 bbox=(19, 19, 110, 110) | top-left quadrant is not brighter than bottom-right: key light should be warm top-left (rec; not valid for emissive-heavy icons)
PASS 15-point-contact-transistor size=(128, 128) col=48 max_sum=690 ground=True white=False black=False macro64=8 stray=0 aa=0 text_rows=0 bbox=(23, 19, 108, 110) | 
PASS 16-zone-refining size=(128, 128) col=48 max_sum=639 ground=True white=False black=False macro64=9 stray=0 aa=0 text_rows=0 bbox=(18, 39, 110, 90) | 
WARN 17-silicon-transistor size=(128, 128) col=48 max_sum=678 ground=True white=False black=False macro64=3 stray=0 aa=0 text_rows=0 bbox=(31, 21, 100, 110) | top-left quadrant is not brighter than bottom-right: key light should be warm top-left (rec; not valid for emissive-heavy icons)
PASS 18-planar-process size=(128, 128) col=48 max_sum=678 ground=True white=False black=False macro64=7 stray=0 aa=0 text_rows=0 bbox=(22, 23, 108, 108) | 
PASS 19-integrated-circuit size=(128, 128) col=48 max_sum=682 ground=True white=False black=False macro64=5 stray=0 aa=0 text_rows=0 bbox=(19, 31, 110, 100) | 
PASS 20-moores-law size=(128, 128) col=48 max_sum=701 ground=True white=False black=False macro64=7 stray=0 aa=0 text_rows=0 bbox=(21, 21, 110, 110) | 
PASS 21-packet-network size=(128, 128) col=48 max_sum=678 ground=True white=False black=False macro64=5 stray=0 aa=0 text_rows=0 bbox=(24, 18, 107, 108) | 
PASS 22-microprocessor size=(128, 128) col=48 max_sum=696 ground=True white=False black=False macro64=10 stray=0 aa=0 text_rows=0 bbox=(21, 18, 110, 110) | 
PASS 23-gui size=(128, 128) col=48 max_sum=698 ground=True white=False black=False macro64=10 stray=0 aa=0 text_rows=0 bbox=(23, 19, 108, 110) | 
PASS 24-home-computer-kit size=(128, 128) col=48 max_sum=594 ground=True white=False black=False macro64=4 stray=0 aa=0 text_rows=0 bbox=(19, 34, 110, 95) | 
PASS 25-3d-accelerator size=(128, 128) col=48 max_sum=678 ground=True white=False black=False macro64=8 stray=0 aa=0 text_rows=0 bbox=(19, 29, 110, 100) | 
PASS 26-programmable-shaders size=(128, 128) col=48 max_sum=667 ground=True white=False black=False macro64=7 stray=0 aa=0 text_rows=0 bbox=(21, 21, 110, 108) | 
WARN 27-rgb-leds size=(128, 128) col=50 max_sum=728 ground=True white=False black=False macro64=3 stray=0 aa=0 text_rows=0 bbox=(18, 39, 110, 96) | top-left quadrant is not brighter than bottom-right: key light should be warm top-left (rec; not valid for emissive-heavy icons)
PASS 28-shors-algorithm size=(128, 128) col=48 max_sum=667 ground=True white=False black=False macro64=5 stray=0 aa=0 text_rows=0 bbox=(18, 23, 110, 108) | 
PASS 29-superconducting-qubit size=(128, 128) col=48 max_sum=678 ground=True white=False black=False macro64=4 stray=0 aa=0 text_rows=0 bbox=(18, 29, 110, 102) | 
PASS 30-quantum-advantage size=(128, 128) col=48 max_sum=678 ground=True white=False black=False macro64=8 stray=0 aa=0 text_rows=0 bbox=(21, 21, 110, 110) | 
```

## Update Dec 13 2026 (after Andrew's calls on the 12B review)
Final: 25 PASS / 5 WARN / 0 FAIL. Determinism: 3 clean builds, 30/30 SHA-256 identical to icons_v5 (qa/sha256_b1-3.txt, sha256_out.txt).
Re-run in full: 128x128 on #0D0E20, 48-50 colours (max 50), no #FFFFFF/#000000, brightest RGB sum max 728 (<751), 0 stray, 0 AA, 0 text rows,
>=3 macro regions at 64 px (min 3), bbox inside x18-110 / y18-110, 8x zoom sheets (proofs/check8x_12b_01-10) and 64 px phone-size overview reviewed.
ADVISORY (accepted by Andrew, Dec 13): the 5 key-light WARNs on 08, 10, 14, 17 and 27 are glow/contrast WARNs on emissive-heavy icons
(glowing bottle, galvanometer face, light knob row, bright header, lit LED strip) and stay as drawn.
Changed icons: 05 redrawn as the Jevons logic piano (macro 5); 09, 15, 19, 30 scaled up; 26 redrawn as one big shaded sphere (macro 7);
28 redrawn as the 2001 IBM NMR sample tube (macro 5). Look-alikes 16, 22, 25 kept as drawn (notes in flags.json).
