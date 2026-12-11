# Graphics icons v5 (Pure 32-bit SotN) - Grok v2 polish, approved staging

Status: **approved by Andrew, Dec 10, 2026** (v2 proof sheets, 64 px overview and the Zaffre 280X green PCB lip).
This is a staging folder only. The repo's shipped icons in `public/icons/bench/` are **not** changed here.
Claude will run his own QA and wire these in.

- Base: `main` @ `eba9ac2`
- Branch: `grok/graphics-icons-v5`

## QA counts (final v2)

- icon_qa: **60 PASS / 0 WARN / 0 FAIL**
- rulebook check (repo `scripts/art/rulebook_check.py` thresholds, scratch wrapper): **60 icons, 0 failing**
- Anti-aliasing edge pixels: **0** on all 60 (Andrew's rule is 0; icon_qa only warns above 4)
- Colours: every icon is within 48-64
- Size: 128x128 RGB on #0D0E20
- All 60 were viewed at 8x (`proofs/check8x/check8x_01..10.png`, 6 icons each) and at 64 px (`proofs/overview_graphics_v5_64px_v2.png`)

## Reproduce (from `scripts/`)

```bash
cd art/staging/graphics-v5-grok/scripts
python3 build_v2.py                      # 58 icons -> ../icons/<id>_v5sotn.png (also writes _8x previews; delete them)
python3 legacy/draw_zaffre280x_v2.py v2  # v-zaffre280x  -> ../icons/
python3 legacy/draw_zaffre6900xt.py v2   # v-zaffre6900xt -> ../icons/
rm -f ../icons/*_8x.png scripts/legacy/*_4x.png scripts/legacy/*_8x.png scripts/legacy/v_crop_v2.png
bash qa/run_v2.sh                        # icon_qa counts, rulebook, AA total, problem list
python3 qa/regions.py ../icons/<id>_v5sotn.png   # macro-region breakdown
REGEN=1 python3 sheets_v2.py             # proof sheets; the photo column is a placeholder because photos are not bundled
```

Needs Python 3 with Pillow and numpy. `qa/rulebook_scratch.py` imports the repo's `scripts/art/rulebook_check.py` by relative path.
The rebuild was checked byte-for-byte against the approved icons: all 60 match.
The bare-board trace seed uses `zlib.crc32`, not `hash()`, so builds are deterministic.

## Andrew's decisions applied

1. Each card keeps its **true photo length-to-height ratio** (not the ~46 px rulebook height).
2. **ISA cards keep the bracket on the RIGHT** (Dec 3 rule). v-928 forces the left bracket.
3. On the small 90s boards that were under 3 macro regions, **chips are enlarged slightly, only as much as needed**, to reach 3+ regions at 64 px. The outline ratio and layout positions are unchanged. Factors (see `scripts/data/grow_result.json`):
   - v-ragepro x1.30
   - v-riva128 x1.25
   - v-millennium x1.15
   - v-verite x1.15
   - a-blaster2 x1.10 (it had dropped to 1 region in the finish pass)
   - The bridges br-cf and br-hbsli have no chips. Their parts were enlarged instead: br-cf got a bigger flex, plate and badges; br-hbsli got a bigger LED, wedge and vent fins.
4. The Zaffre 280X gets a full-length green PCB lip, with the fingers moved down 2 px. Its approved layout is otherwise unchanged.

## Photo flags (details to confirm against the real hardware)

- Shared or substitute photos: v-5870, v-7970, v-1080 family shots
- v-928: the photo shows the solder side, so the drawing is mirrored
- a-blaster2: box photo only, so the board layout is inferred
- a-obsidian: flattened from a 3/4 photo
- v-7900xtx: the photo is a Gigabyte partner card
- 290X and 7970: the photos are partner cards
- br-sli: the photo is a 3-way bridge
- v-x1800: the photo is the box
- v-2080: the photo shows the backplate
- v-b580: confirm

## Lessons

### GPU batch v5 -> v2 polish: lessons (Dec 10, 2026)
Macro regions (icon_qa: 64 px nearest, colour family = channel//48, 4-connected >=40 px)
- Family-coherent ramps: snap each ramp's mid steps (1..3) into one //48 family (gpukit._snap). Mid steps that straddle a family boundary shred every material into specks at 64 px.
- Draw traces, chip bevels (gpukit._infam) and DIP seams in the SAME family as the body. A 1 px dark seam in-family keeps a chip bank one landmark.
- Fuse DIP rows into banks with in-family seams (gpukit.dips) instead of separate chips with PCB gaps; odd-column 1 px gaps vanish or split at 64 px.
- Gold fingers: start on an odd row with 3 mid-gold rows so 2 rows survive the downscale (nearest samples odd rows/cols).
- Modern cards: a 4-row PCB/backplate lip in a family different from the shroud gives a reliable 3rd landmark. The 280X got a full-length 3-row green lip with its fingers moved down 2 px (layout otherwise untouched).
- Blowers: solid fan disc (blades and gaps from one ramp family, 9 blades, intake recess ring) reads as one clear fan; fine mesh/fins split it.
- Limits: PCI/AGP boards at true photo scale (ragepro, riva128, verite, virge, millennium) have chips too small to reach 40 px at 64 px without inflating them past the photo. That needed Andrew's call, not a fudge. (Andrew later approved slight chip enlargement; see decision 3.)
Key light
- A right-hand ISA bracket on the shadow side must use darker steel. relight() steps BR mids down and TL mids up in whole ramp steps, in-family only. The deep-shadow band fallback can leave a visible hard block (see v-herc), so review at 8x.
AA = 0
- Half-step mids next to ground or shadow read as AA. balance() skips them, and deaa() turns any rare edge colour on the ground->neighbour line into tinted ink.
Colours
- grain() adds +/-3..6 in-family specks only when an icon is under 48 colours (v-928).

## Finish pass (Dec 10, 2026, 10:30-10:45 PM CT)
- NEVER seed art with hash(str): Python randomises it per run and the QA result flipped between builds. bare.py now uses zlib.crc32; builds are deterministic.
- Small-board macro regions (Andrew approved chip growth): grow.py scales only the chips about their centre until icon_qa shows 3+ regions. Factors: ragepro 1.30, riva128 1.25, millennium 1.15, verite 1.15, blaster2 1.10 (bare_specs.GROW). Outlines, ratios and positions are unchanged.
- Bridges: br-cf got a bigger flex body, plate and badges (3 families: copper, silver, orange); br-hbsli got a bigger LED, silver wedge and vent fins.
- Key light without a hard block: the deep-shadow band is replaced by a dithered step edge (checkerboard within 5 px of the quadrant boundary, gold excluded) on v-herc and v-voodoo3. A darker brown label and a gunmetal heatsink finish the job.
- Vertical headers (v-ega left strip) must draw their pins down the column, not as one stray pixel.

## id-to-file mapping

| # | id | file | name | real product | qa | colours | regions@64 |
|---|---|---|---|---|---|---|---|
| 1 | v-vdm1 | icons/v-vdm1_v5sotn.png | Processed Technology VDM-1 | Processor Technology VDM-1 | PASS | 50 | 3 |
| 2 | v-dazzler | icons/v-dazzler_v5sotn.png | Chromeco Dazzler | Cromemco Dazzler | PASS | 50 | 5 |
| 3 | v-videoterm | icons/v-videoterm_v5sotn.png | Vidiot Videoterm | Videx Videoterm | PASS | 49 | 4 |
| 4 | v-cga | icons/v-cga_v5sotn.png | Inland CGA card | IBM Color Graphics Adapter ISA card | PASS | 50 | 3 |
| 5 | v-mda | icons/v-mda_v5sotn.png | Inland Monochrome Display Adapter | IBM Monochrome Display Adapter | PASS | 49 | 4 |
| 6 | v-herc | icons/v-herc_v5sotn.png | Herculean Graphics Card | Hercules Graphics Card | PASS | 50 | 5 |
| 7 | v-colorplus | icons/v-colorplus_v5sotn.png | Planetronics ColorPlus | Plantronics ColorPlus | PASS | 50 | 3 |
| 8 | v-ega | icons/v-ega_v5sotn.png | Inland EGA card | IBM EGA card | PASS | 50 | 4 |
| 9 | v-vga | icons/v-vga_v5sotn.png | Inland VGA card | IBM PS/2 Display Adapter VGA card | PASS | 50 | 5 |
| 10 | v-et4000 | icons/v-et4000_v5sotn.png | Zeng Labs ET4000 | Tseng Labs ET4000 | PASS | 50 | 5 |
| 11 | v-r4000 | icons/v-r4000_v5sotn.png | Zeng Labs ET4000AX | Tseng Labs ET4000AX graphics card | PASS | 50 | 4 |
| 12 | v-928 | icons/v-928_v5sotn.png | S-Squared 928 | S3 86C928 graphics card | PASS | 49 | 5 |
| 13 | v-millennium | icons/v-millennium_v5sotn.png | Matrocks Millennium | Matrox Millennium | PASS | 50 | 3 |
| 14 | v-virge | icons/v-virge_v5sotn.png | S-Squared ViRGE | S3 ViRGE | PASS | 50 | 3 |
| 15 | a-righteous | icons/a-righteous_v5sotn.png | Orchestra Righteous 3D | Orchid Righteous 3D | PASS | 50 | 3 |
| 16 | v-verite | icons/v-verite_v5sotn.png | Rendezvous V1000 | Rendition V1000 | PASS | 50 | 3 |
| 17 | a-monster | icons/a-monster_v5sotn.png | Rhinestone Monster 3D | Diamond Multimedia Monster 3D | PASS | 50 | 3 |
| 18 | a-apoc3d | icons/a-apoc3d_v5sotn.png | VideoMagic Apocalypse 3D | VideoLogic Apocalypse 3D | PASS | 50 | 4 |
| 19 | v-ragepro | icons/v-ragepro_v5sotn.png | Artix Rage Pro | ATI Rage Pro | PASS | 50 | 3 |
| 20 | a-m3d | icons/a-m3d_v5sotn.png | Matrocks m3D | Matrox m3D | PASS | 50 | 3 |
| 21 | v-riva128 | icons/v-riva128_v5sotn.png | Raster 128 | NVIDIA RIVA 128 | PASS | 50 | 3 |
| 22 | a-apocalypse | icons/a-apocalypse_v5sotn.png | VideoMagic Apocalypse 3Dx | VideoLogic Apocalypse 3Dx | PASS | 50 | 4 |
| 23 | a-blaster2 | icons/a-blaster2_v5sotn.png | Creativox 3D Blare V2 | Creative 3D Blaster Voodoo2 | PASS | 50 | 3 |
| 24 | v-tnt | icons/v-tnt_v5sotn.png | Raster TNT | NVIDIA RIVA TNT | PASS | 50 | 3 |
| 25 | a-voodoo2 | icons/a-voodoo2_v5sotn.png | Rhinestone Monster 3D II | Diamond Monster 3D II Voodoo2 | PASS | 50 | 4 |
| 26 | a-obsidian | icons/a-obsidian_v5sotn.png | Spectral 3D Obsidian2 X-24 | Quantum3D Obsidian2 X-24 | PASS | 50 | 5 |
| 27 | v-gf256 | icons/v-gf256_v5sotn.png | Raster 256 | NVIDIA GeForce 256 | PASS | 50 | 3 |
| 28 | v-voodoo3 | icons/v-voodoo3_v5sotn.png | Threefold 3000 | 3dfx Voodoo3 3000 | PASS | 50 | 4 |
| 29 | v-radeon | icons/v-radeon_v5sotn.png | Artix Rayon DDR | ATI Radeon DDR | PASS | 50 | 4 |
| 30 | v-voodoo5 | icons/v-voodoo5_v5sotn.png | Threefold 5500 | 3dfx Voodoo5 5500 | PASS | 50 | 5 |
| 31 | v-gf3 | icons/v-gf3_v5sotn.png | Raster 3 | NVIDIA GeForce3 | PASS | 50 | 4 |
| 32 | v-9700 | icons/v-9700_v5sotn.png | Artix 9700 Pro | ATI Radeon 9700 Pro | PASS | 50 | 4 |
| 33 | v-ti4600 | icons/v-ti4600_v5sotn.png | Raster 4 Ti 4600 | NVIDIA GeForce4 Ti 4600 | PASS | 50 | 3 |
| 34 | v-6800 | icons/v-6800_v5sotn.png | Raster 6800 Ultra | NVIDIA GeForce 6800 Ultra | PASS | 50 | 5 |
| 35 | br-sli | icons/br-sli_v5sotn.png | Raster Duet bridge | NVIDIA SLI bridge | PASS | 50 | 3 |
| 36 | v-x1800 | icons/v-x1800_v5sotn.png | Artix X1800 XT | ATI Radeon X1800 XT | PASS | 50 | 4 |
| 37 | br-cf | icons/br-cf_v5sotn.png | Artix CrossFlame bridge | ATI CrossFire bridge | PASS | 50 | 4 |
| 38 | v-8800 | icons/v-8800_v5sotn.png | Raster 8800 | NVIDIA GeForce 8800 GTX | PASS | 50 | 5 |
| 39 | v-4870 | icons/v-4870_v5sotn.png | Artix HD 4870 | ATI Radeon HD 4870 | PASS | 50 | 6 |
| 40 | v-gtx280 | icons/v-gtx280_v5sotn.png | Raster GTX 280 | NVIDIA GeForce GTX 280 | PASS | 50 | 4 |
| 41 | v-5870 | icons/v-5870_v5sotn.png | Artix 5870 | ATI Radeon HD 5870 | PASS | 50 | 3 |
| 42 | v-gtx480 | icons/v-gtx480_v5sotn.png | Raster GTX 480 | NVIDIA GeForce GTX 480 | PASS | 50 | 6 |
| 43 | v-7970 | icons/v-7970_v5sotn.png | Alder 7970 | AMD Radeon HD 7970 | PASS | 50 | 6 |
| 44 | v-gtx680 | icons/v-gtx680_v5sotn.png | Raster GTX 680 | NVIDIA GeForce GTX 680 | PASS | 50 | 3 |
| 45 | v-290x | icons/v-290x_v5sotn.png | Alder 290X | AMD Radeon R9 290X | PASS | 50 | 3 |
| 46 | v-zaffre280x | icons/v-zaffre280x_v5sotn.png | Zaffre 280X Noxic | Sapphire R9 280X Toxic | PASS | 50 | 3 |
| 47 | v-gtx980 | icons/v-gtx980_v5sotn.png | Raster GTX 980 | NVIDIA GeForce GTX 980 | PASS | 50 | 4 |
| 48 | v-1080 | icons/v-1080_v5sotn.png | Raster 1080 | NVIDIA GeForce GTX 1080 Founders Edition | PASS | 50 | 4 |
| 49 | br-hbsli | icons/br-hbsli_v5sotn.png | Raster Duet HB bridge | NVIDIA SLI HB bridge | PASS | 50 | 3 |
| 50 | v-vega64 | icons/v-vega64_v5sotn.png | Alder Vega 64 | AMD Radeon RX Vega 64 | PASS | 50 | 3 |
| 51 | v-2080 | icons/v-2080_v5sotn.png | Raster 2080 | NVIDIA GeForce RTX 2080 Founders Edition | PASS | 50 | 4 |
| 52 | br-nvlink | icons/br-nvlink_v5sotn.png | Raster Link bridge | NVIDIA NVLink bridge | PASS | 49 | 4 |
| 53 | v-5700xt | icons/v-5700xt_v5sotn.png | Alder 5700 XT | AMD Radeon RX 5700 XT reference (Gigabyte) | PASS | 50 | 4 |
| 54 | v-6800xt | icons/v-6800xt_v5sotn.png | Alder 6800 XT | AMD Radeon RX 6800 XT | PASS | 50 | 6 |
| 55 | v-3080 | icons/v-3080_v5sotn.png | Raster 3080 | NVIDIA GeForce RTX 3080 Founders Edition | PASS | 50 | 4 |
| 56 | v-zaffre6900xt | icons/v-zaffre6900xt_v5sotn.png | Zaffre 6900 XT Noxic | Sapphire Toxic RX 6900 XT Limited Edition | PASS | 55 | 5 |
| 57 | v-7900xtx | icons/v-7900xtx_v5sotn.png | Alder 7900 XTX | AMD Radeon RX 7900 XTX (partner card) | PASS | 50 | 6 |
| 58 | v-a770 | icons/v-a770_v5sotn.png | Chipwright A770 | Intel Arc A770 | PASS | 50 | 4 |
| 59 | v-4090 | icons/v-4090_v5sotn.png | Raster 4090 | NVIDIA GeForce RTX 4090 Founders Edition | PASS | 50 | 6 |
| 60 | v-b580 | icons/v-b580_v5sotn.png | Chipwright B580 | Intel Arc B580 | PASS | 50 | 3 |

## icon_qa_v2.txt

```
PASS v-vdm1_v5sotn.png {'colours_all': 50, 'bbox': (23, 42, 105, 86), 'iou_64': 0.972, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-dazzler_v5sotn.png {'colours_all': 50, 'bbox': (23, 42, 105, 86), 'iou_64': 0.973, 'macro_regions_64px': 5, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-videoterm_v5sotn.png {'colours_all': 49, 'bbox': (29, 49, 99, 78), 'iou_64': 0.923, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-cga_v5sotn.png {'colours_all': 50, 'bbox': (18, 47, 110, 83), 'iou_64': 0.949, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-mda_v5sotn.png {'colours_all': 49, 'bbox': (18, 47, 110, 83), 'iou_64': 0.947, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-herc_v5sotn.png {'colours_all': 50, 'bbox': (21, 44, 107, 86), 'iou_64': 0.935, 'macro_regions_64px': 5, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-colorplus_v5sotn.png {'colours_all': 50, 'bbox': (18, 47, 110, 83), 'iou_64': 0.948, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-ega_v5sotn.png {'colours_all': 50, 'bbox': (18, 47, 110, 83), 'iou_64': 0.946, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-vga_v5sotn.png {'colours_all': 50, 'bbox': (18, 47, 110, 83), 'iou_64': 0.948, 'macro_regions_64px': 5, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-et4000_v5sotn.png {'colours_all': 50, 'bbox': (24, 43, 104, 87), 'iou_64': 0.922, 'macro_regions_64px': 5, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-r4000_v5sotn.png {'colours_all': 50, 'bbox': (22, 43, 106, 86), 'iou_64': 0.936, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-928_v5sotn.png {'colours_all': 49, 'bbox': (18, 44, 109, 85), 'iou_64': 0.956, 'macro_regions_64px': 5, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-millennium_v5sotn.png {'colours_all': 50, 'bbox': (26, 41, 101, 89), 'iou_64': 0.935, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-virge_v5sotn.png {'colours_all': 50, 'bbox': (27, 41, 101, 89), 'iou_64': 0.951, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS a-righteous_v5sotn.png {'colours_all': 50, 'bbox': (27, 41, 101, 89), 'iou_64': 0.952, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-verite_v5sotn.png {'colours_all': 50, 'bbox': (25, 42, 103, 88), 'iou_64': 0.963, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS a-monster_v5sotn.png {'colours_all': 50, 'bbox': (27, 41, 101, 89), 'iou_64': 0.951, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS a-apoc3d_v5sotn.png {'colours_all': 50, 'bbox': (28, 40, 100, 90), 'iou_64': 0.933, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-ragepro_v5sotn.png {'colours_all': 50, 'bbox': (26, 41, 102, 88), 'iou_64': 0.913, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS a-m3d_v5sotn.png {'colours_all': 50, 'bbox': (30, 37, 97, 93), 'iou_64': 0.933, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-riva128_v5sotn.png {'colours_all': 50, 'bbox': (28, 40, 100, 90), 'iou_64': 0.933, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS a-apocalypse_v5sotn.png {'colours_all': 50, 'bbox': (29, 39, 99, 91), 'iou_64': 0.952, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS a-blaster2_v5sotn.png {'colours_all': 50, 'bbox': (26, 41, 101, 89), 'iou_64': 0.935, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-tnt_v5sotn.png {'colours_all': 50, 'bbox': (27, 40, 101, 89), 'iou_64': 0.973, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS a-voodoo2_v5sotn.png {'colours_all': 50, 'bbox': (26, 41, 101, 89), 'iou_64': 0.935, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS a-obsidian_v5sotn.png {'colours_all': 50, 'bbox': (18, 46, 110, 83), 'iou_64': 0.962, 'macro_regions_64px': 5, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-gf256_v5sotn.png {'colours_all': 50, 'bbox': (27, 41, 101, 89), 'iou_64': 0.95, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-voodoo3_v5sotn.png {'colours_all': 50, 'bbox': (27, 40, 101, 89), 'iou_64': 0.974, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-radeon_v5sotn.png {'colours_all': 50, 'bbox': (27, 41, 101, 89), 'iou_64': 0.963, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-voodoo5_v5sotn.png {'colours_all': 50, 'bbox': (22, 43, 106, 86), 'iou_64': 0.914, 'macro_regions_64px': 5, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-gf3_v5sotn.png {'colours_all': 50, 'bbox': (25, 41, 102, 88), 'iou_64': 0.937, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-9700_v5sotn.png {'colours_all': 50, 'bbox': (26, 41, 101, 89), 'iou_64': 0.945, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-ti4600_v5sotn.png {'colours_all': 50, 'bbox': (24, 42, 104, 87), 'iou_64': 0.956, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-6800_v5sotn.png {'colours_all': 50, 'bbox': (24, 42, 104, 88), 'iou_64': 0.943, 'macro_regions_64px': 5, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS br-sli_v5sotn.png {'colours_all': 50, 'bbox': (29, 53, 98, 76), 'iou_64': 0.915, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-x1800_v5sotn.png {'colours_all': 50, 'bbox': (22, 43, 106, 87), 'iou_64': 0.935, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS br-cf_v5sotn.png {'colours_all': 50, 'bbox': (24, 52, 103, 73), 'iou_64': 0.984, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-8800_v5sotn.png {'colours_all': 50, 'bbox': (20, 44, 108, 86), 'iou_64': 0.942, 'macro_regions_64px': 5, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-4870_v5sotn.png {'colours_all': 50, 'bbox': (22, 43, 106, 87), 'iou_64': 0.935, 'macro_regions_64px': 6, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-gtx280_v5sotn.png {'colours_all': 50, 'bbox': (20, 44, 108, 86), 'iou_64': 0.923, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-5870_v5sotn.png {'colours_all': 50, 'bbox': (20, 44, 107, 86), 'iou_64': 0.942, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-gtx480_v5sotn.png {'colours_all': 50, 'bbox': (20, 44, 109, 86), 'iou_64': 0.928, 'macro_regions_64px': 6, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-7970_v5sotn.png {'colours_all': 50, 'bbox': (18, 44, 108, 86), 'iou_64': 0.932, 'macro_regions_64px': 6, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-gtx680_v5sotn.png {'colours_all': 50, 'bbox': (21, 43, 106, 86), 'iou_64': 0.956, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-290x_v5sotn.png {'colours_all': 50, 'bbox': (18, 45, 109, 85), 'iou_64': 0.958, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-zaffre280x_v5sotn.png {'colours_all': 50, 'bbox': (18, 45, 109, 82), 'iou_64': 0.944, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-gtx980_v5sotn.png {'colours_all': 50, 'bbox': (20, 44, 109, 86), 'iou_64': 0.926, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-1080_v5sotn.png {'colours_all': 50, 'bbox': (20, 44, 107, 86), 'iou_64': 0.929, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS br-hbsli_v5sotn.png {'colours_all': 50, 'bbox': (28, 47, 100, 79), 'iou_64': 0.947, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-vega64_v5sotn.png {'colours_all': 50, 'bbox': (20, 44, 108, 86), 'iou_64': 0.926, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-2080_v5sotn.png {'colours_all': 50, 'bbox': (20, 43, 107, 87), 'iou_64': 0.966, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS br-nvlink_v5sotn.png {'colours_all': 49, 'bbox': (37, 47, 91, 80), 'iou_64': 0.939, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-5700xt_v5sotn.png {'colours_all': 50, 'bbox': (20, 44, 108, 86), 'iou_64': 0.927, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-6800xt_v5sotn.png {'colours_all': 50, 'bbox': (20, 42, 107, 87), 'iou_64': 0.944, 'macro_regions_64px': 6, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-3080_v5sotn.png {'colours_all': 50, 'bbox': (18, 44, 108, 86), 'iou_64': 0.917, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-zaffre6900xt_v5sotn.png {'colours_all': 55, 'bbox': (18, 37, 109, 91), 'iou_64': 0.969, 'macro_regions_64px': 5, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-7900xtx_v5sotn.png {'colours_all': 50, 'bbox': (18, 43, 109, 87), 'iou_64': 0.986, 'macro_regions_64px': 6, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-a770_v5sotn.png {'colours_all': 50, 'bbox': (20, 43, 107, 87), 'iou_64': 0.966, 'macro_regions_64px': 4, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-4090_v5sotn.png {'colours_all': 50, 'bbox': (18, 41, 109, 89), 'iou_64': 0.966, 'macro_regions_64px': 6, 'stray_pixels': 0, 'aa_edge_pixels': 0}
PASS v-b580_v5sotn.png {'colours_all': 50, 'bbox': (19, 43, 107, 86), 'iou_64': 0.966, 'macro_regions_64px': 3, 'stray_pixels': 0, 'aa_edge_pixels': 0}
```
