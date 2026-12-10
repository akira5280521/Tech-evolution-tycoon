# Reference Sheet Sync v1 (Dec 9, 2026)

Errata and decisions for "Claude - Per-Item Hardware Art Reference Sheet (SotN 128px)" (Drive), checked against the game catalog (`src/lib/benchParts.js`, unchanged) and the Master Art Rulebook (`docs/art-rulebook.md`). The Drive sheet itself is read-only to this connector (Drive allows edits only to files this connector created), so the fixes live here; where this file and the sheet disagree, this file and the rulebook win. No game data or math changes.

## 1. Decisions
- **Projection**: top-down for every bench part, including drives and external boxes; straight front elevation only for case and PSU front faces (rulebook section 1). The sheet marks 9 drawn parts as elevation (r-8inch, r-sa400, s-typetalk, r-ctr41, r-disk2, r-atari410, s-covox, s-mt32, s-dss); they stay top-down, matching the signed-off r-8inch, r-sa400, r-datasette and r-ctr41. Front-bezel views of drives would need the owner to change the rulebook.
- **Dimensions**: the sheet sizes each kind to fill the frame (CPUs ~66-74 px, 3.5"/5.25" drives 64-66 x 92 upright, SIMMs 84x18 / 90x21, cards 92 x 37-49). The rulebook keeps relative scale across kinds (cards ~2.0-2.3:1, 3.5" visibly smaller than 5.25", SIMMs slim at one shared scale, LGA1366 the largest LGA). Icons follow the rulebook; the sheet's pixel targets are read as proportions only. The canvas rules are the same in both: 128x128, landmarks in 17-110, 48-64 colours, #FDFBF7 at most, warm key top left, cool bounce lower right, no text or logos.
- **Catalog wins over the sheet** on bus and form factor: n-tokenring 8-bit ISA (sheet: 16-bit); n-localtalk the serial-port connector box (sheet: an ISA card); n-pro1000 the 1998 fibre card (sheet: the 2000 copper "T"); v-6800 PCI Express (sheet: AGP with two Molex); s-sbpro 8-bit ISA (sheet: 16-bit); n-orinoco PCI, drawn as the one-piece PCI card carrying its PC Card (sheet: the bare PC Card).
- **Compact parts and small boards** (owner, Dec 9): n-localtalk is drawn to fill the safe zone (body 84x62 px; 88x71 with its shadow and rim) so it reads at 64 px; this is now the rulebook's rule for dongles and adapters (it replaced "about 28% smaller than a card"). Small boards are sized against the drawn ATX boards by real dimensions: micro-ATX (244 mm square, 0.8 of ATX's 305 mm) at 76x76 (77x77 measured with the rim) for b-h67, b-h87, b-b150 and b-a320; mini-ITX (170 mm square) at 60x60 (61x61 measured) for b-z170i. The sheet lists b-h87 and b-b150 as ATX; the catalog says micro-ATX, so micro-ATX is drawn.
- **c-1950x** keeps its orange carrier frame (it is fitted to the chip for installation). **n-orinoco** follows its catalog entry (PCI): one PCI card carrying its PC Card radio.
- **Standalone pieces** (owner, Dec 9): no coolers, sockets, cables, packaging or media beside a part. c-1950x keeps its orange carrier frame (owner, Dec 9).

## 2. Sheet rows that do not match the catalog
- 137 rows carry scrambled 8-letter IDs instead of part IDs (e.g. `gkeqhaki` for v-gtx480). Matched by name for the drawn parts in the table below.
- Rows under other IDs: `s-mocking` (s-mockingboard), `h-alpha` (h-pal8045). Rows with other icon paths: memory/m-s30-256k.png, m-s30-1m, m-s30-4m, m-s72-4m, m-s72-8m (game: bench/m-simm256, m-simm1, m-simm4, m-simm72-4, m-simm72).
- The sheet's `c-ph2` row describes the Phenom II X4 955 BE; the game's c-ph2 is the X4 940 and c-ph2-955 is the 955.
- 23 rows for drawn parts still say [DUPLICATE ART] although each now has its own icon (e.g. d-cp3044, d-lps540, b-p67, b-z87, b-x370): all drawn parts have unique art.
- Drawn parts with no row in the sheet (18): v-8800, m-4027, m-16mcs, m-cpq1, m-cpq2, m-cpq4, m-cpq8, d-hardcard, m-a310-1, m-a310-4, m-a1200-chip, m-a1200-fast4, s-cms, s-lapc, s-sb, s-pas, b-790fx-am3, b-h55.
- Real-world names in the sheet occasionally differ from the catalog (s-echo2 is the Echo II, not the Echo Plus; s-cms is Creative's Music System, not Mountain's).

## 3. Batch B and C parts, sheet against drawn icon

| Part | Sheet row | Sheet projection | Sheet size | Rulebook size rule | Drawn (px, measured with shadow and rim) |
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
| n-localtalk | n-localtalk | Planar -> Planar | - | part to real proportion inside 17-110 | 88x71 |
| n-ne2000 | n-ne2000 | Planar -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x52 |
| n-3c509 | n-3c509 | Planar -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 78x49 |
| n-3c595 | n-3c595 | Planar -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 78x49 |
| n-pro1000 | n-pro1000 | Planar -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 88x52 |
| n-orinoco | n-orinoco | Planar -> Planar | - | card ~2.0-2.3:1 (full ~93x46-50, short ~64-72x42) | 92x52 |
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
| b-h67 | b-h67 | Planar -> Planar | 244 × 244 mm (1:1) → 84 × 84 px (microATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 77x77 |
| b-z68 | b-z68 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-990fx | b-990fx | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-z77 | b-z77 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-z87 | b-z87 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-h87 | b-h87 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 77x77 |
| b-z97 | b-z97 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-z170 | b-z170 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-z170i | b-z170i | Planar -> Planar | 170 × 170 mm (1:1) → 68 × 68 px (Mini-ITX) | board to form factor (ATX, mATX smaller, ITX smallest) | 61x61 |
| b-b150 | b-b150 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 77x77 |
| b-z270 | b-z270 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-a320 | b-a320 | Planar -> Planar | 244 × 244 mm (1:1) → 84 × 84 px (microATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 77x77 |
| b-b350 | b-b350 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-x370 | b-x370 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-x399 | b-x399 | Planar -> Planar | 305 × 272 mm (1.12:1) → 92 × 82 px (E-ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |
| b-zenith | b-zenith | Planar -> Planar | 305 × 277 mm (1.10:1) → 92 × 84 px (E-ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x91 |
| b-z370 | b-z370 | Planar -> Planar | 305 × 244 mm (1.25:1) → 92 × 74 px (ATX) | board to form factor (ATX, mATX smaller, ITX smallest) | 93x89 |

## 4. The 137 scrambled sheet IDs, mapped to catalog IDs

Mapped by the row's own icon path where that names a catalog part (94), by name and spec where the row uses the sheet's own memory IDs or another spelling (22), and left unmapped where the catalog has no such part (21: sheet-only capacities and parts the game does not have). Unmapped rows need no art; they are listed so the sheet can be cleaned.

The 22 name-and-spec mappings were approved by the owner on Dec 9, 2026. Mappings 1-21 match the catalog part's capacity, type and speed exactly. frontier maps to the in-game id "frontier", which is a facility (src/lib/facilities.js) and a compute record (src/lib/compute.js), not a bench part in src/lib/benchParts.js.

| Sheet ID | Sheet name | Sheet icon stem | Catalog ID | Matched by |
|---|---|---|---|---|
| kaabnavz | MOS 6510 | c-6510 | c-6510 | icon path |
| bbxexbmz | Processor Technology VDM-1 | v-vdm1 | v-vdm1 | icon path |
| eaytqjbu | GeForce 256 DDR | v-gf256 | v-gf256 | icon path |
| qfvxjnbw | 3dfx Voodoo5 5500 | v-voodoo5 | v-voodoo5 | icon path |
| egnvufjz | NVIDIA SLI Bridge | br-sli | br-sli | icon path |
| lfndupep | ATI CrossFire Ribbon Bridge | br-cf | br-cf | icon path |
| xqshoezg | GeForce 8800 GTX | v-8800 | v-8800 | icon path |
| mupmtdda | ATI Radeon HD 4870 | v-4870 | v-4870 | icon path |
| heknfhim | GeForce GTX 280 | v-gtx280 | v-gtx280 | icon path |
| kmgzfxun | ATI Radeon HD 5870 | v-5870 | v-5870 | icon path |
| gkeqhaki | GeForce GTX 480 (Fermi) | v-gtx480 | v-gtx480 | icon path |
| nfjnurxo | AMD Radeon HD 7970 | v-7970 | v-7970 | icon path |
| eetqymiq | GeForce GTX 680 | v-gtx680 | v-gtx680 | icon path |
| ntyxlywm | AMD Radeon R9 290X | v-290x | v-290x | icon path |
| gzqpasap | GeForce GTX 980 | v-gtx980 | v-gtx980 | icon path |
| fwzudfyx | GeForce GTX 1080 Founders Edition | v-1080 | v-1080 | icon path |
| btckrcie | NVIDIA High-Bandwidth SLI Bridge (HB-SLI) | br-hbsli | br-hbsli | icon path |
| fcvupinm | AMD Radeon RX Vega 64 Limited Edition | v-vega64 | v-vega64 | icon path |
| jbpqxzaq | GeForce RTX 2080 Founders Edition | v-2080 | v-2080 | icon path |
| helrzlsm | GeForce RTX NVLink Bridge | br-nvlink | br-nvlink | icon path |
| aaufnsep | GeForce RTX 3080 Founders Edition | v-3080 | v-3080 | icon path |
| wkkhfkgo | AMD Radeon RX 6800 XT | v-6800xt | v-6800xt | icon path |
| swqhdesi | Intel Arc A770 Limited Edition | v-a770 | v-a770 | icon path |
| uvsvgeyq | GeForce RTX 4090 Founders Edition | v-4090 | v-4090 | icon path |
| yjjyithw | AMD Radeon RX 7900 XTX | v-7900xtx | v-7900xtx | icon path |
| hlngtlju | Intel Arc B580 Limited Edition | v-b580 | v-b580 | icon path |
| waxhpigq | Inland 1311 Disk Storage (IBM 1311) | disk1311 | no catalog part | none |
| nearline | StorageSilo 4400 (StorageTek 4400) | nearline | nearline | icon path |
| teqjgkla | FilerArray 400 (NetApp FAServer 400) | faserver | faserver | icon path |
| bxtctmat | Fujiyama MPG3409AT (Fujitsu MPG3409AT) | d-caviar | d-caviar | icon path |
| wsorjoqs | Sunburst X4500 Thumper (Sun Fire X4500) | thumper | thumper | icon path |
| eelgfnzj | OC-Zone Vertex 120GB (OCZ Vertex SSD) | d-x25m | d-x25m | icon path |
| nkxudckv | Backblaze Storage Pod 2.0 (Backblaze Storage Pod 2.0) | pod | pod | icon path |
| mxgicpyx | OceanGate Barracuda XT 3TB (Seagate Barracuda 3TB) | d-3tb | d-3tb | icon path |
| ekeccbhy | Samsonic SM951 M.2 (Samsung SM951) | d-sm951 | no catalog part | none |
| usicoykk | Chipwright 750 NVMe 1.2TB (Intel 750 SSD) | d-750 | no catalog part | none |
| jiwsqyff | Samsonic 950 PRO (Samsung 950 PRO) | d-950pro | d-950pro | icon path |
| wotsyaez | Chipwright Optane 900P (Intel Optane 900P) | d-optane900 | d-900p | name and spec |
| egywyfrr | Corsair Force MP600 (Corsair MP600 Gen4) | d-mp600 | d-mp600 | icon path |
| ofhzykpp | OceanGate Exos X18 18TB (Seagate Exos X18) | d-3tb | d-3tb | icon path |
| dmnzjulx | Westering Black SN850 (WD Black SN850) | d-sn850 | d-sn850 | icon path |
| mowjsylu | Samsonic 990 PRO (Samsung 990 PRO) | d-970evo | d-970evo | icon path |
| ptsymymy | Crucial T700 Gen5 (Crucial T700) | d-t700 | d-t700 | icon path |
| xojbucen | OceanGate IronWolf Pro 24TB (Seagate IronWolf 24TB) | d-3tb | d-3tb | icon path |
| zjzoxhqp | Commodious 1530 Datasette (Commodore 1530) | r-datasette | r-datasette | icon path |
| qfdqydjv | Radio Shed Expansion Interface (TRS-80 EI) | x-trsei | x-trsei | icon path |
| jzwfsyuh | Atomari 410 Program Recorder (Atari 410) | r-atari410 | r-atari410 | icon path |
| imncjqlx | Atomari 810 Disk Drive (Atari 810) | r-810 | r-810 | icon path |
| mmidptwy | Orchard Language Card (Apple II Language Card) | x-langcard | x-langcard | icon path |
| fkwmmwdz | Micro-Soft Z80 SoftCard (Microsoft Z80 SoftCard) | x-softcard | x-softcard | icon path |
| tsttiqib | Inland 360 KB 5.25-inch Floppy (IBM 360K FDD) | r-360k | r-360k | icon path |
| mankissb | Commodious 1541 Disk Drive (Commodore 1541) | r-1541 | r-1541 | icon path |
| lmsacief | AST SixPakPlus (AST SixPakPlus) | x-sixpak | x-sixpak | icon path |
| pcseveol | Inland 1.2 MB 5.25-inch High Density FDD (IBM 1.2M) | r-12mb | r-12mb | icon path |
| uuyjdxvm | Roland MPU-401 (Roland MPU-401) | x-mpu401 | x-mpu401 | icon path |
| ttgyecew | Chipwright Above Board (Intel Above Board) | x-aboveboard | x-aboveboard | icon path |
| kkcfnydt | Inland 1.44 MB 3.5-inch Floppy Drive (IBM 1.44M) | r-144 | r-144 | icon path |
| ubesvhst | Adaptek AHA-1540 (Adaptec AHA-1540 SCSI) | x-aha1540 | x-aha1540 | icon path |
| ujcrxuwr | NEC MultiSpin 2X CD-ROM (NEC 2X CD-ROM) | r-cd2x | r-cd2x | icon path |
| gdwxpffh | Hauppauge WinTV ISA (Hauppauge WinTV) | x-wintv | x-wintv | icon path |
| byadzudd | Iomega Zip 100 Drive (Iomega Zip 100) | r-zip | r-zip | icon path |
| xtnfemun | SyQuest EZ135 Drive (SyQuest EZ135) | r-ez135 | r-ez135 | icon path |
| rscpraze | Iomega Jaz 1GB Drive (Iomega Jaz 1GB) | r-ez135 | r-ez135 | icon path |
| iboddikj | Toshiba SD-M1212 DVD-ROM (Toshiba 1st Gen DVD-ROM) | r-dvd | r-dvd | icon path |
| zjyynupn | Imation SuperDisk LS-120 (Imation LS-120) | r-ls120 | r-ls120 | icon path |
| rlntxqzd | Hauppauge WinTV PCI (Hauppauge WinTV PCI) | x-wintvpci | x-wintvpci | icon path |
| soscmcro | HP SureStore CD-Writer Plus 7200 (HP SureStore 7200) | r-cdrw | r-cdrw | icon path |
| rnundfro | Promise FastTrak66 (Promise FastTrak66 IDE RAID) | x-fasttrak | x-fasttrak | icon path |
| lloirgay | Creative 52X CD-ROM (Creative 52X CD-ROM) | r-cd2x | r-cd2x | icon path |
| qblbiwal | Trek ThumbDrive 8MB (Trek 2000 ThumbDrive) | r-usbkey | r-usbkey | icon path |
| tuucqzkt | Pioneer DVR-104 (Pioneer DVR-A04 DVD-RW) | r-dvdrw | r-dvdrw | icon path |
| xvoysaxk | AGEIA PhysX PPU Card (AGEIA PhysX 128MB) | x-physx | x-physx | icon path |
| swslxoni | Sony BWU-100A Blu-ray Writer (Sony BWU-100A) | r-bd | r-bd | icon path |
| qbafjcyj | Toshiba SD-H802A HD-DVD-ROM (Toshiba HD-DVD) | r-hddvd | r-hddvd | icon path |
| pbyctfjt | Adaptek RAID 5805 (Adaptec 5805 SAS/SATA RAID) | x-raid5805 | x-raid5805 | icon path |
| essukimq | Hauppauge WinTV-HVR-2250 (Hauppauge Dual Tuner) | x-wintvhd | x-wintvhd | icon path |
| lxqrwvht | Elgato Game Capture HD60 Pro (Elgato HD60 Pro) | x-hd60 | x-hd60 | icon path |
| kmyqeoqt | Elgato 4K60 Pro MK.2 (Elgato 4K60 Pro MK.2) | x-hd60 | x-hd60 | icon path |
| ujejukid | Chipwright 2102 SRAM (Intel 2102 1K SRAM DIP) | m-2102 | m-2102 | icon path |
| zpssdztn | Mostek MK4116 DRAM (Mostek 4116 16K DRAM) | m-4116 | m-4116 | icon path |
| yynelilr | Mostek MK4164 DRAM (Mostek 4164 64K DRAM) | m-4164 | m-4164 | icon path |
| zgnpddvs | Mostek MK41256 DRAM (Mostek 41256 256K DRAM) | m-41256 | m-41256 | icon path |
| uqktdcuj | 256 KB 30-pin SIMM (30-pin SIMM 256KB) | m-s30-256k | m-simm256 | name and spec |
| vzytjqtz | 1 MB 30-pin SIMM (30-pin SIMM 1MB) | m-s30-1m | m-simm1 | name and spec |
| zbcwavmx | 4 MB 30-pin SIMM (30-pin SIMM 4MB) | m-s30-4m | m-simm4 | name and spec |
| brizwfet | 4 MB 72-pin SIMM (72-pin SIMM 4MB FPM) | m-s72-4m | m-simm72-4 | name and spec |
| bjwldlrj | 8 MB 72-pin SIMM (72-pin SIMM 8MB FPM) | m-s72-8m | m-simm72 | name and spec |
| wsjezean | 16 MB 72-pin SIMM (72-pin SIMM 16MB EDO) | m-s72-16m | m-edo | name and spec |
| ylozzhkj | COAST 256 KB L2 Cache (COAST L2 Cache Module) | m-coast | q-coast256 | name and spec |
| jqdmsurj | 32 MB 72-pin SIMM (72-pin SIMM 32MB EDO) | m-s72-32m | no catalog part | none |
| xyngwhez | 32 MB PC66 SDRAM DIMM (168-pin PC66 SDRAM) | m-sdr-32m | m-pc66 | name and spec |
| fjkwgspx | 64 MB PC100 SDRAM DIMM (168-pin PC100 SDRAM) | m-sdr-64m | m-pc100 | name and spec |
| okvceksc | 128 MB PC100 SDRAM DIMM (168-pin PC100 SDRAM) | m-sdr-128m | no catalog part | none |
| lhmehune | 128 MB PC800 RDRAM RIMM (184-pin Direct RDRAM) | m-rd-128m | m-rimm800 | name and spec |
| yjzywpwe | 256 MB PC133 SDRAM DIMM (168-pin PC133 SDRAM) | m-sdr-256m | no catalog part | none |
| jhsyyilp | 256 MB DDR-266 DIMM (184-pin DDR SDRAM) | m-ddr-256m | m-ddr266 | name and spec |
| noqaurcz | 512 MB PC133 SDRAM DIMM (168-pin PC133 SDRAM) | m-sdr-512m | no catalog part | none |
| btcczbak | 256 MB PC800 RDRAM RIMM (184-pin Direct RDRAM) | m-rd-256m | no catalog part | none |
| aehxrizd | 512 MB DDR-333 DIMM (184-pin DDR SDRAM) | m-ddr-512m | m-ddr333 | name and spec |
| ycxhtvbr | 1 GB DDR-400 DIMM (184-pin DDR-400) | m-ddr-1g | no catalog part | none |
| njvuswnk | 512 MB DDR2-533 DIMM (240-pin DDR2 SDRAM) | m-ddr2-512m | m-ddr2-533 | name and spec |
| hedmbndh | 1 GB DDR2-667 DIMM (240-pin DDR2 SDRAM) | m-ddr2-1g | no catalog part | none |
| zmnrzvhn | 2 GB DDR2-800 DIMM (240-pin DDR2 SDRAM) | m-ddr2-2g | no catalog part | none |
| mwowgiwe | 1 GB DDR3-1066 DIMM (240-pin DDR3 SDRAM) | m-ddr3-1g | m-ddr3-1066 | name and spec |
| xybxgpgt | 4 GB DDR2-800 DIMM (240-pin DDR2 SDRAM) | m-ddr2-4g | no catalog part | none |
| nqqqexzk | 2 GB DDR3-1333 DIMM (240-pin DDR3 SDRAM) | m-ddr3-2g | m-ddr3a | name and spec |
| zlaxowxn | Corsair Dominator 6GB DDR3-1600 (Corsair Dominator 3x2GB) | m-ddr3a | m-ddr3a | icon path |
| stjuuscy | 2 GB DDR3-1333 mining stick | m-ddr3a | m-ddr3a | icon path |
| vhtincuh | 4 GB DDR3-1600 DIMM (240-pin DDR3 SDRAM) | m-ddr3-4g | no catalog part | none |
| xojqyfvt | G.Skill RipjawsX 8GB DDR3-2133 (G.Skill RipjawsX 2x4GB) | m-ddr3b | m-ddr3b | icon path |
| iztidyzb | 8 GB DDR3-1600 DIMM (240-pin DDR3 SDRAM) | m-ddr3-8g | m-ddr3b | name and spec |
| bgppuqaw | Kingston HyperX Beast 16GB DDR3-2400 (HyperX Beast 2x8GB) | m-ddr3b | m-ddr3b | icon path |
| knzpxsey | 4 GB DDR4-2133 DIMM (288-pin DDR4 SDRAM) | m-ddr4-4g | no catalog part | none |
| eifixnea | Corsair Vengeance LPX 16GB DDR4-2666 (Vengeance LPX 2x8GB) | m-ddr4a | m-ddr4a | icon path |
| ttowhmog | 8 GB DDR4-2400 DIMM (288-pin DDR4 SDRAM) | m-ddr4-8g | m-ddr4-2400 | name and spec |
| zzwogsax | 8 GB DDR4-2666 OEM (288-pin DDR4-2666) | m-ddr4a | m-ddr4a | icon path |
| qslhigpg | 16 GB DDR4-2666 DIMM (288-pin DDR4 SDRAM) | m-ddr4-16g | no catalog part | none |
| qgypyght | 16 GB DDR4-3200 mining stick | ddr4_16 | ddr4_16 | icon path |
| njffdyug | G.Skill Trident Z RGB 16GB DDR4-3200 (Trident Z RGB 2x8GB) | m-ddr4b | m-ddr4b | icon path |
| egvyiepy | G.Skill Trident Z Royal 32GB DDR4-3600 (Trident Z Royal 2x16GB) | m-ddr4b | m-ddr4b | icon path |
| lqhvapml | 32 GB DDR4-3200 DIMM (288-pin DDR4 SDRAM) | m-ddr4-32g | no catalog part | none |
| tfifcnzo | 32 GB DDR4-3200 server DIMM | ddr4_16 | ddr4_16 | icon path |
| xbmetnqp | 16 GB DDR5-4800 DIMM (288-pin DDR5 SDRAM) | m-ddr5-16g | m-ddr5a | name and spec |
| cyggplty | Corsair Dominator Platinum RGB DDR5-5600 (32GB 2x16GB) | m-ddr5a | m-ddr5a | icon path |
| kkfvpzmd | 32 GB DDR5-5600 DIMM (288-pin DDR5 SDRAM) | m-ddr5-32g | no catalog part | none |
| edhtgpfm | G.Skill Trident Z5 RGB 32GB DDR5-6000 (Trident Z5 2x16GB) | m-ddr5b | m-ddr5b | icon path |
| wilvvzwj | G.Skill Trident Z5 RGB 64GB DDR5-6400 (Trident Z5 2x32GB) | m-ddr5b | m-ddr5b | icon path |
| kfhbeobp | 48 GB DDR5-5600 Non-Binary DIMM (288-pin DDR5) | m-ddr5-48g | no catalog part | none |
| ikdgzxgc | 128 GB DDR5-5600 server RDRAM | ddr5_128 | ddr5_128 | icon path |
| hotaisle | APC Hot Aisle Containment Pod (Data Center Containment) | hotaisle | hotaisle | icon path |
| flywheel | Active Power CleanSource 300Z (Flywheel UPS 300 kVA) | flywheel | no catalog part | none |
| megapack | Tesla Megapack 2XL (3.9 MWh Battery BESS) | megapack | no catalog part | none |
| ascialki | ASCI Red Supercomputer Node (Intel ASCI Red Supercomputer) | ascialki | asciRed | name and spec |
| asciblue | Inland ASCI Blue Pacific (IBM ASCI Blue Pacific RS/6000) | asciblue | no catalog part | none |
| earthsim | NEC Earth Simulator Supercomputer (NEC SX-6 Vector) | earthsim | earthsim | icon path |
| bluegene | Inland Blue Gene/L Supercomputer (IBM Blue Gene/L) | bluegene | bgl | name and spec |
| frontier | HPE Cray Frontier Supercomputer (OLCF Frontier ExaFLOPS) | frontier | frontier (facility, not a bench part) | name and spec |

## 5. Batch D (in review: PR #229, not on main yet)

The 51 batch D icons (5-category batch D: 9 CPUs, the last 6 graphics cards,
9 storage, 9 memory, 9 sound, 9 boards of 2018-2021) are drawn on the
`claude/icon-batch-d` branch and wait for the owner's art review. Until that
PR merges, the game shows these parts' current icons. Owner decisions logged
there (Dec 9): c-2990wx keeps the orange TR4 carrier frame, b-x570 keeps its
chipset fan, the bronze b-x470, white b-b550, black-bezel r-cd52 and blue
s-vortex colours stay, m-ddr400 is a green DDR1 stick and m-ddr2-667 a black
DDR2 one. Every icon follows the factory-integral rule in `docs/game-rules.md`
(a graphics card's own fans and shroud are part of it).

How the sheet's rows line up with batch D:

| Match | Parts |
| --- | --- |
| Row under the part id | c-8700k, c-2700x, c-2990wx, c-9900k, c-3950x, c-5950x, c-12900k, c-7950x, c-13900k, d-16gp, d-fireball, d-75gxp, s-sc55, s-sb16, s-gus, s-tropez, b-b360, b-z390, b-b450, b-x470, b-x570, b-b550, b-b550i, b-z690, b-z690d4 |
| Row under a scrambled id (section 4) | m-edo (wsjezean), m-pc66 (xyngwhez), m-pc100 (fjkwgspx), m-rimm800 (lhmehune), m-ddr266 (jhsyyilp) |
| Row found by its icon path only | v-3080, v-6800xt, v-a770, v-4090, v-7900xtx, v-b580, r-ls120, r-dvd, r-cdrw, r-usbkey |
| No row in the sheet (11) | d-mpg, r-cd52, m-a1200-fast8, m-pc133, m-ddr400, m-ddr2-667, s-awe32, s-soundscape, s-awe64, s-vortex, s-audiopci |
| Stale [DUPLICATE ART] flag (10) | d-16gp, d-fireball, d-75gxp, b-b360, b-z390, b-b450, b-x470, b-x570, b-b550, b-z690d4: each has its own icon in batch D |
| Sheet says front elevation (4) | r-ls120, r-dvd, r-cdrw, s-sc55: drawn top-down per the rulebook (section 1) |

The real hardware behind the 26 catalog items the Dec 8 audit listed as
"unknown" is in `docs/hardware/real-counterparts-2026-12-09.md`.
