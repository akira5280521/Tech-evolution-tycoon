# Reference Sheet Sync v1 (Dec 9, 2026)

Errata and decisions for "Claude - Per-Item Hardware Art Reference Sheet (SotN 128px)" (Drive), checked against the game catalog (`src/lib/benchParts.js`, unchanged) and the Master Art Rulebook (`docs/art-rulebook.md`). The Drive sheet itself is read-only to this connector, so the fixes live here; where this file and the sheet disagree, this file and the rulebook win. No game data or math changes.

## 1. Decisions
- **Projection**: top-down for every bench part, including drives and external boxes; straight front elevation only for case and PSU front faces (rulebook section 1). The sheet marks 9 drawn parts as elevation (r-8inch, r-sa400, s-typetalk, r-ctr41, r-disk2, r-atari410, s-covox, s-mt32, s-dss); they stay top-down, matching the signed-off r-8inch, r-sa400, r-datasette and r-ctr41. Front-bezel views of drives would need the owner to change the rulebook.
- **Dimensions**: the sheet sizes each kind to fill the frame (CPUs ~66-74 px, 3.5"/5.25" drives 64-66 x 92 upright, SIMMs 84x18 / 90x21, cards 92 x 37-49). The rulebook keeps relative scale across kinds (cards ~2.0-2.3:1, 3.5" visibly smaller than 5.25", SIMMs slim at one shared scale, LGA1366 the largest LGA). Icons follow the rulebook; the sheet's pixel targets are read as proportions only. The canvas rules are the same in both: 128x128, landmarks in 17-110, 48-64 colours, #FDFBF7 at most, warm key top left, cool bounce lower right, no text or logos.
- **Catalog wins over the sheet** on bus and form factor: n-tokenring 8-bit ISA (sheet: 16-bit); n-localtalk the serial-port connector box (sheet: an ISA card); n-pro1000 the 1998 fibre card (sheet: the 2000 copper "T"); v-6800 PCI Express (sheet: AGP with two Molex); s-sbpro 8-bit ISA (sheet: 16-bit); n-orinoco PCI, drawn as the one-piece PCI card carrying its PC Card (sheet: the bare PC Card).
- **Compact parts and small boards** (owner, Dec 9, 13:10): n-localtalk is drawn to fill the safe zone (84x62) so it reads at 64 px; this overrides the rulebook's "about 28% smaller than a card" line until the owner updates the rulebook. Small boards are sized against the drawn ATX boards (92x88) by real dimensions: micro-ATX (244 mm square, 0.8 of ATX) at 76x76 for b-h67, b-h87, b-b150 and b-a320; mini-ITX (170 mm square) at 60x60 for b-z170i. The sheet lists b-h87 and b-b150 as ATX; the catalog says micro-ATX, so micro-ATX is drawn.
- **c-1950x** keeps its orange carrier frame (it is fitted to the chip for installation). **n-orinoco** follows its catalog entry (PCI): one PCI card carrying its PC Card radio.
- **Standalone pieces** (owner, Dec 9): no coolers, sockets, cables, packaging or media beside a part. c-1950x keeps its orange carrier frame (owner, Dec 9).

## 2. Sheet rows that do not match the catalog
- 137 rows carry scrambled 8-letter IDs instead of part IDs (e.g. `gkeqhaki` for v-gtx480). Matched by name for the drawn parts in the table below.
- Rows under other IDs: `s-mocking` (s-mockingboard), `h-alpha` (h-pal8045). Rows with other icon paths: memory/m-s30-256k.png, m-s30-1m, m-s30-4m, m-s72-4m, m-s72-8m (game: bench/m-simm256, m-simm1, m-simm4, m-simm72-4, m-simm72).
- The sheet's `c-ph2` row describes the Phenom II X4 955 BE; the game's c-ph2 is the X4 940 and c-ph2-955 is the 955.
- 23 rows still say [DUPLICATE ART] for parts that now have their own icon (e.g. d-cp3044, d-lps540, b-p67, b-z87, b-x370): all drawn parts have unique art.
- Drawn parts with no row in the sheet: v-8800, m-4027, m-16mcs, m-cpq1, m-cpq2, m-cpq4, m-cpq8, d-hardcard, m-a310-1, m-a310-4, m-a1200-chip, m-a1200-fast4, s-cms, s-lapc, s-sb, s-pas, b-790fx-am3, b-h55.
- Real-world names in the sheet occasionally differ from the catalog (s-echo2 is the Echo II, not the Echo Plus; s-cms is Creative's Music System, not Mountain's).

## 3. Batch B and C parts, sheet against drawn icon

| Part | Sheet row | Sheet projection | Sheet size | Rulebook size rule | Drawn (px) |
|---|---|---|---|---|---|
| c-dual | c-dual | Planar -> Planar | 37.5 × 37.5 mm (1:1) → 66 × 66 px (LGA775) | package to scale; LGA1366 largest of the LGAs | 85x84 |
| c-q6600 | c-q6600 | Planar -> Planar | 37.5 × 37.5 mm (1:1) → 66 × 66 px (LGA775) | package to scale; LGA1366 largest of the LGAs | 85x84 |
| c-phenom | c-phenom | Planar -> Planar | 40 × 40 mm (1:1) → 68 × 68 px (Socket AM2+) | package to scale; LGA1366 largest of the LGAs | 85x84 |
| c-q9650 | c-q9650 | Planar -> Planar | 37.5 × 37.5 mm (1:1) → 66 × 66 px (LGA775) | package to scale; LGA1366 largest of the LGAs | 85x84 |
| c-i7920 | c-i7920 | Planar -> Planar | 42.5 × 45 mm (1:1.06) → 70 × 74 px (LGA1366) | package to scale; LGA1366 largest of the LGAs | 92x91 |
| c-ph2 | c-ph2 | Planar -> Planar | 40 × 40 mm (1:1) → 68 × 68 px (Socket AM3) | package to scale; LGA1366 largest of the LGAs | 85x84 |
| c-i7860 | c-i7860 | Planar -> Planar | 37.5 × 37.5 mm (1:1) → 66 × 66 px (LGA1156) | package to scale; LGA1366 largest of the LGAs | 85x84 |
| c-ph2-955 | c-ph2 (name match) | Planar -> Planar | 40 × 40 mm (1:1) → 68 × 68 px (Socket AM3) | package to scale; LGA1366 largest of the LGAs | 89x88 |
| c-1100t | c-1100t | Planar -> Planar | 40 × 40 mm (1:1) → 68 × 68 px (Socket AM3) | package to scale; LGA1366 largest of the LGAs | 85x84 |
| v-gf3 | v-gf3 | Planar -> Planar | 190 × 105 mm (1.81:1) → 88 × 49 px (AGP) | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 90x52 |
| v-9700 | v-9700 | Planar -> Planar | 200 × 105 mm (1.90:1) → 88 × 46 px (AGP) | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 90x52 |
| v-ti4600 | v-ti4600 | Planar -> Planar | 215 × 107 mm (2.01:1) → 90 × 45 px (AGP) | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x52 |
| v-6800 | v-6800 | Planar -> Planar | 220 × 111 mm (1.98:1) → 90 × 45 px (Dual-Slot AGP) | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x56 |
| v-x1800 | v-x1800 | Planar -> Planar | 240 × 111 mm (2.16:1) → 92 × 43 px (PCIe Dual-Slot) | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x56 |
| v-8800 | none | - -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x56 |
| v-gtx280 | heknfhim (name match) | Planar -> Planar | 267 × 111 mm (2.41:1) → 92 × 38 px (Dual-Slot) | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x56 |
| v-4870 | mupmtdda (name match) | Planar -> Planar | 240 × 111 mm (2.16:1) → 92 × 43 px (PCIe) | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x56 |
| v-5870 | kmgzfxun (name match) | Planar -> Planar | 282 × 111 mm (2.54:1) → 92 × 36 px (PCIe Dual-Slot) | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x56 |
| r-disk2 | r-disk2 | Elevation -> Planar | 146 × 82.5 mm (1.77:1) → 84 × 48 px (5.25" FH) | part to real proportion inside 17-110 | 84x91 |
| r-atari410 | jzwfsyuh (name match) | Elevation -> Planar | 150 × 195 mm (1:1.30) → 71 × 92 px (Cassette) | part to real proportion inside 17-110 | 88x89 |
| r-810 | imncjqlx (name match) | Elevation -> Planar | 155 × 110 mm (1.41:1) → 84 × 60 px (External) | part to real proportion inside 17-110 | 88x93 |
| d-st412 | d-st412 | Planar -> Planar | 146 × 203 mm (1:1.39) → 66 × 92 px (5.25" FH) | 5.25" > 3.5" (3.5" ~14 px shorter) | 88x89 |
| r-360k | tsttiqib (name match) | Elevation -> Planar | 146 × 82.5 mm (1.77:1) → 84 × 48 px (5.25" FH) | part to real proportion inside 17-110 | 88x79 |
| r-1541 | mankissb (name match) | Elevation -> Planar | 200 × 97 mm (2.06:1) → 86 × 42 px (C1541) | part to real proportion inside 17-110 | 88x85 |
| d-ro352 | d-ro352 | Planar -> Planar | 101.6 × 146 mm (1:1.44) → 64 × 92 px (3.5" HDD) | 5.25" > 3.5" (3.5" ~14 px shorter) | 66x65 |
| d-st225 | d-st225 | Planar -> Planar | 146 × 203 mm (1:1.39) → 66 × 92 px (5.25" HH) | 5.25" > 3.5" (3.5" ~14 px shorter) | 88x81 |
| r-12mb | pcseveol (name match) | Elevation -> Planar | 146 × 41.3 mm (3.54:1) → 88 × 25 px (5.25" HH) | part to real proportion inside 17-110 | 88x79 |
| m-4027 | none | - -> Planar | - | part to real proportion inside 17-110 | 92x45 |
| m-16mcs | none | - -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 90x52 |
| m-4116 | zpssdztn (name match) | Planar -> Planar | 19 × 6.4 mm (2.97:1) → 66 × 22 px (DIP-16) | part to real proportion inside 17-110 | 78x78 |
| m-4164 | yynelilr (name match) | Planar -> Planar | 19 × 6.4 mm (2.97:1) → 66 × 22 px (DIP-16) | part to real proportion inside 17-110 | 74x81 |
| m-41256 | zgnpddvs (name match) | Planar -> Planar | 19 × 6.4 mm (2.97:1) → 66 × 22 px (DIP-16) | part to real proportion inside 17-110 | 56x86 |
| m-cpq1 | none | - -> Planar | - | part to real proportion inside 17-110 | 78x49 |
| m-cpq2 | none | - -> Planar | - | part to real proportion inside 17-110 | 78x49 |
| m-cpq4 | none | - -> Planar | - | part to real proportion inside 17-110 | 92x52 |
| m-cpq8 | none | - -> Planar | - | part to real proportion inside 17-110 | 92x52 |
| n-3c501 | n-3c501 | Planar -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x52 |
| n-tokenring | n-tokenring | Planar -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 84x52 |
| n-localtalk | n-localtalk | Planar -> Planar | - | part to real proportion inside 17-110 | 52x47 |
| n-ne2000 | n-ne2000 | Planar -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x52 |
| n-3c509 | n-3c509 | Planar -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 78x49 |
| n-3c595 | n-3c595 | Planar -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 78x49 |
| n-pro1000 | n-pro1000 | Planar -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 88x52 |
| n-orinoco | n-orinoco | Planar -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 90x52 |
| n-wmp54g | n-wmp54g | Planar -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 80x52 |
| c-2600k | c-2600k | Planar -> Planar | 37.5 × 37.5 mm (1:1) → 66 × 66 px (LGA1155) | package to scale; LGA1366 largest of the LGAs | 85x84 |
| c-fx8150 | c-fx8150 | Planar -> Planar | 40 × 40 mm (1:1) → 68 × 68 px (Socket AM3+) | package to scale; LGA1366 largest of the LGAs | 85x84 |
| c-3770k | c-3770k | Planar -> Planar | 37.5 × 37.5 mm (1:1) → 66 × 66 px (LGA1155) | package to scale; LGA1366 largest of the LGAs | 85x84 |
| c-4770k | c-4770k | Planar -> Planar | 37.5 × 37.5 mm (1:1) → 66 × 66 px (LGA1150) | package to scale; LGA1366 largest of the LGAs | 85x84 |
| c-4790k | c-4790k | Planar -> Planar | 37.5 × 37.5 mm (1:1) → 66 × 66 px (LGA1150) | package to scale; LGA1366 largest of the LGAs | 85x84 |
| c-6700k | c-6700k | Planar -> Planar | 37.5 × 37.5 mm (1:1) → 66 × 66 px (LGA1151) | package to scale; LGA1366 largest of the LGAs | 85x84 |
| c-7700k | c-7700k | Planar -> Planar | 37.5 × 37.5 mm (1:1) → 66 × 66 px (LGA1151) | package to scale; LGA1366 largest of the LGAs | 85x84 |
| c-1800x | c-1800x | Planar -> Planar | 40 × 40 mm (1:1) → 70 × 70 px (Socket AM4) | package to scale; LGA1366 largest of the LGAs | 89x88 |
| c-1950x | c-1950x | Planar -> Planar | 58.5 × 75.4 mm (1:1.29) → 72 × 92 px (Socket TR4) | package to scale; LGA1366 largest of the LGAs | 92x82 |
| v-gtx480 | gkeqhaki (name match) | Planar -> Planar | 267 × 111 mm (2.41:1) → 92 × 38 px (Dual-Slot) | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x56 |
| v-7970 | nfjnurxo (name match) | Planar -> Planar | 275 × 111 mm (2.48:1) → 92 × 37 px (PCIe) | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 93x56 |
| v-gtx680 | eetqymiq (name match) | Planar -> Planar | 254 × 111 mm (2.29:1) → 92 × 40 px (Dual-Slot) | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x56 |
| v-290x | ntyxlywm (name match) | Planar -> Planar | 275 × 111 mm (2.48:1) → 92 × 37 px (PCIe) | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x56 |
| v-gtx980 | gzqpasap (name match) | Planar -> Planar | 267 × 111 mm (2.41:1) → 92 × 38 px (Dual-Slot NVTTM) | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x56 |
| v-1080 | fwzudfyx (name match) | Planar -> Planar | 267 × 111 mm (2.41:1) → 92 × 38 px (Dual-Slot FE) | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x56 |
| v-vega64 | fcvupinm (name match) | Planar -> Planar | 272 × 112 mm (2.43:1) → 92 × 38 px (Dual-Slot) | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x56 |
| v-2080 | jbpqxzaq (name match) | Planar -> Planar | 267 × 116 mm (2.30:1) → 92 × 40 px (Dual-Axial) | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x56 |
| v-5700xt | v-5700xt | Planar -> Planar | 272 × 111 mm (2.45:1) → 92 × 38 px (Dual-Slot) | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x56 |
| d-hardcard | none | - -> Planar | - | 5.25" > 3.5" (3.5" ~14 px shorter) | 92x52 |
| r-144 | kkcfnydt (name match) | Elevation -> Planar | 101.6 × 25.4 mm (4.00:1) → 84 × 21 px (3.5" Bezel) | part to real proportion inside 17-110 | 66x65 |
| d-cp3044 | d-cp3044 | Planar -> Planar | 101.6 × 146 mm (1:1.44) → 64 × 92 px (3.5" HDD) | 5.25" > 3.5" (3.5" ~14 px shorter) | 66x77 |
| r-cd2x | ujcrxuwr (name match) | Elevation -> Planar | 146 × 41.3 mm (3.54:1) → 88 × 25 px (5.25" HH) | part to real proportion inside 17-110 | 88x79 |
| d-lps540 | d-lps540 | Planar -> Planar | 101.6 × 146 mm (1:1.44) → 64 × 92 px (3.5" HDD) | 5.25" > 3.5" (3.5" ~14 px shorter) | 66x70 |
| r-zip | byadzudd (name match) | Elevation -> Planar | 135 × 38 mm (3.55:1) → 84 × 24 px (Zip Box) | part to real proportion inside 17-110 | 66x71 |
| r-ez135 | xtnfemun (name match) | Elevation -> Planar | 140 × 45 mm (3.11:1) → 84 × 27 px (External) | part to real proportion inside 17-110 | 70x68 |
| d-caviar | d-caviar | Planar -> Planar | 101.6 × 146 mm (1:1.44) → 64 × 92 px (3.5" HDD) | 5.25" > 3.5" (3.5" ~14 px shorter) | 66x70 |
| r-jaz | rscpraze (name match) | Elevation -> Planar | 140 × 45 mm (3.11:1) → 84 × 27 px (External) | part to real proportion inside 17-110 | 82x77 |
| m-simm256 | uqktdcuj (name match) | Planar -> Planar | 89 × 19 mm (4.68:1) → 84 × 18 px (30-pin) | slim stick, one shared scale (30-pin 72x15, 72-pin 88x20) | 82x27 |
| m-a310-1 | none | - -> Planar | - | part to real proportion inside 17-110 | 90x79 |
| m-simm1 | vzytjqtz (name match) | Planar -> Planar | 89 × 19 mm (4.68:1) → 84 × 18 px (30-pin) | slim stick, one shared scale (30-pin 72x15, 72-pin 88x20) | 82x27 |
| m-a310-4 | none | - -> Planar | - | part to real proportion inside 17-110 | 90x85 |
| m-simm4 | zbcwavmx (name match) | Planar -> Planar | 89 × 19 mm (4.68:1) → 84 × 18 px (30-pin) | slim stick, one shared scale (30-pin 72x15, 72-pin 88x20) | 82x27 |
| m-a1200-chip | none | - -> Planar | - | part to real proportion inside 17-110 | 76x85 |
| m-simm72-4 | brizwfet (name match) | Planar -> Planar | 108 × 25 mm (4.32:1) → 90 × 21 px (72-pin) | slim stick, one shared scale (30-pin 72x15, 72-pin 88x20) | 92x31 |
| m-simm72 | bjwldlrj (name match) | Planar -> Planar | 108 × 25 mm (4.32:1) → 90 × 21 px (72-pin) | slim stick, one shared scale (30-pin 72x15, 72-pin 88x20) | 92x31 |
| m-a1200-fast4 | none | - -> Planar | - | part to real proportion inside 17-110 | 86x81 |
| s-covox | s-covox | Elevation -> Planar | - | part to real proportion inside 17-110 | 80x62 |
| s-adlib | s-adlib | Planar -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 76x49 |
| s-cms | none | - -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 78x49 |
| s-mt32 | s-mt32 | Elevation -> Planar | - | part to real proportion inside 17-110 | 92x73 |
| s-lapc | none | - -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x52 |
| s-sb | none | - -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x52 |
| s-dss | s-dss | Elevation -> Planar | - | part to real proportion inside 17-110 | 78x86 |
| s-pas | none | - -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x52 |
| s-sbpro | s-sbpro | Planar -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x52 |
| b-x58c | b-x58c | Planar -> Planar | 305 × 262 mm (1.16:1) → 92 × 79 px (XL-ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x93 |
| b-p55 | b-p55 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-790fx-am3 | none | - -> Planar | - | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-890fx | b-890fx | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-h55 | none | - -> Planar | - | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-p67 | b-p67 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-h67 | b-h67 | Planar -> Planar | 244 × 244 mm (1:1) → 84 × 84 px (microATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 81x81 |
| b-z68 | b-z68 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-990fx | b-990fx | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-z77 | b-z77 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-z87 | b-z87 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-h87 | b-h87 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 81x81 |
| b-z97 | b-z97 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-z170 | b-z170 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-z170i | b-z170i | Planar -> Planar | 170 × 170 mm (1:1) → 68 × 68 px (Mini-ITX) | board to form factor (ATX, mATX smaller, ITX smallest) | 71x69 |
| b-b150 | b-b150 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 81x81 |
| b-z270 | b-z270 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-a320 | b-a320 | Planar -> Planar | 244 × 244 mm (1:1) → 84 × 84 px (microATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 81x81 |
| b-b350 | b-b350 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-x370 | b-x370 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-x399 | b-x399 | Planar -> Planar | 305 × 272 mm (1.12:1) → 92 × 82 px (E-ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-zenith | b-zenith | Planar -> Planar | 305 × 277 mm (1.10:1) → 92 × 84 px (E-ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x91 |
| b-z370 | b-z370 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
