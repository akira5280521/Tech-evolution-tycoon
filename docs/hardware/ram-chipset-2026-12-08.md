# RAM and chipset pass (Dec 8, 2026)

Andrew's decisions of Dec 8, 2026. Company names are parody; model numbers,
dates and specs are the real ones. Every new part keeps its icon hook
(`public/icons/bench/<id>.png`) and showed an ICON SOON placeholder until the
art lane drew it. Since the v5 hardware wiring (PR #244, Dec 13, 2026) every
bench part here has its v5 SotN art, and the three `MUSEUM_BOARDS`
workstations got theirs in the Museum completion (Dec 13, 2026). The ICON SOON
tile and its queues (`ICON_QUEUE`) were then removed; a missing picture still
falls back to `/icons/placeholder-era.png`.

## Memory
| Id | Name | Month | Why |
| --- | --- | --- | --- |
| m-simm72-4 | 4 MB 72-pin SIMM | 1992 Jun | b-430lx (Mar 1993) had no 72-pin stick; the Amiga 4000 takes them |
| m-ddr333 | 512 MB DDR-333 | 2002 Jun | PC2700, DDR SDRAM release 2 (May 2002) |
| m-ddr2-533 | 512 MB DDR2-533 | 2004 Jun | b-915btx (2004, DDR2-533 only) had no DDR2 stick until 2005 |
| m-ddr3-1066 | 1 GB DDR3-1066 | 2007 Jun | c-i7920 is rated DDR3-1066; b-x48 (Mar 2008) had no DDR3 stick |
| m-ddr3-1866 | 4 GB DDR3-1866 | 2011 Jun | c-fx8150 is rated DDR3-1866 |
| m-ddr3-2400 | 8 GB DDR3-2400 | 2013 Dec | top DDR3 kit (G.Skill Trident X DDR3-2400 was announced Apr 23, 2012) |
| m-ddr4-2400 | 8 GB DDR4-2400 | 2016 Jan | c-7700k is rated DDR4-2400 |
| m-ddr4-3000 | 16 GB DDR4-3000 | 2016 Oct | Z170/Z270 overclocking kit |
| m-ddr5-5200 | 16 GB DDR5-5200 | 2022 Jan | c-7950x rating (JEDEC DDR5-5200) |
| m-ddr5-5600 | 16 GB DDR5-5600 | 2022 Mar | c-13900k / c-14900k / c-9950x rating |
| m-ddr5-6400 | 32 GB DDR5-6400 | 2022 Sep | c-285k rating |

- m-ddr5a and the mem-ddr5 project move from Jul 2020 to Nov 2021: the JEDEC
  DDR5 standard came out Jul 14, 2020, but DDR5 sticks reached the shops with
  the 12th-gen desktop chips on Nov 4, 2021.
- m-ddr4c is "Vendetta 16 GB DDR4-3600", locked to one real kit: Corsair
  Vengeance LPX CMK16GX4M1Z3600C18 (1 x 16 GB, DDR4-3600, CL18, 1.35 V,
  XMP 2.0, black low-profile heatspreader).

## Stick price
`cost = price(year, 0.06 x stickPriceMult)`, with
`stickPriceMult = clamp((MB / baseMB)^0.12 x (MT/s / baseMT/s)^0.12, 0.85, 1.25)`.
The base is the first mainstream stick of each type (`STICK_BASE`). Chip banks
(dip) and a computer's own memory keep the plain year price. Board tiers do
not change board prices.

## Boards and CPUs
| Id | Name | Month | Socket | Notes |
| --- | --- | --- | --- | --- |
| b-815e | Chipwright 815E board | 2000 Jun | s370 | Intel 815E (June 2000), PC133, AGP 4x |
| b-pro133a | Viable Chips Pro133A board | 2000 Jun | s370 | VIA Apollo Pro133A, single Socket 370 (ASUS CUV4X class) |
| b-nf3gb | Raster nFuse3 250Gb board | 2004 Mar | s754 | second Socket 754 board after the K8T800 |
| b-p45 | Chipwright P45 board | 2008 Jun | lga775 | mainstream DDR2, PCI Express 2.0 |
| b-790fx-am3 | Alder 790FX AM3 board | 2009 Apr | am3 | first AM3 board; AM3 CPU from Apr 2009: c-ph2-955 Alder X4 955 (added Dec 8, 2026) |
| b-h55 | Chipwright H55 board | 2010 Jan | lga1156 | locked LGA1156 next to P55 |
| b-b460 | Chipwright B460 board | 2020 May | lga1200 | on sale May 27, 2020 (ComputerBase); Comet Lake only |
| b-z490 | Chipwright Z490 board | 2020 May | lga1200 | on sale May 20, 2020 |
| b-b560 | Chipwright B560 board | 2021 Mar | lga1200 | memory overclocking, CPU locked |
| b-z590 | Chipwright Z590 board | 2021 Mar | lga1200 | PCI Express 4.0 with Rocket Lake (Mar 30, 2021) |
| b-x870e | Alder X870E board | 2024 Sep | am5 | USB4 required, DDR5 to 8000 |
| c-10900k | Chipwright i9-10900K | 2020 May | lga1200 | 10C/20T, 125 W, DDR4-2933, PCIe 3.0, up to 5.3 GHz |
| c-11900k | Chipwright i9-11900K | 2021 Mar | lga1200 | 8C/16T, 125 W, DDR4-3200, PCIe 4.0, up to 5.3 GHz |

- c-p3-1000 also fits Socket 370 (Coppermine FC-PGA, 500 MHz to 1.13 GHz).
- lga1200 is added to the six coolers whose real makers list it (NH-D14,
  Dark Rock Pro 4, Peerless Assassin 120, H150i Pro, Liquid Freezer II 420,
  Kraken X73); LGA1200 mounting is the same as LGA115x. Not the NH-D15 (not in
  this pass).
- Boards gain an optional `chipset` code (backfilled on b-be6, b-bp6 440BX,
  b-kt7 KT133, b-915btx 915G, b-x58c X58, b-zenith X399) and optional `tier`.

## Workstations
- Bench (whole computers): Commodious Amiga 2000 (Mar 1987, 68000, 1 MB, 9 MB
  at most), Commodious Amiga 4000 (Oct 21, 1992, 68040 at 25 MHz, 2 MB Chip
  RAM and 16 MB in four 72-pin SIMMs), Sequel Cube (NeXTcube, Sep 18, 1990,
  68040 at 25 MHz, 8 to 64 MB in sixteen 30-pin SIMMs). c-68040 gains the
  `68040` socket key.
- Museum only: Sunrise SPARCstation 1 (1989), Silicon Pictures Indigo2 (1992),
  Silicon Pictures Indy (Jul 12, 1993).

## Skipped or held
- Skipped (no real gap): b-890gx (890FX twin), b-a520 (A320 already covers
  entry AM4 for every Zen), b-b650e (X670E and B650 cover AM5 PCIe 5.0 and
  4.0), b-b760 (B660 twin), b-x570s (fanless X570 twin).
- Held: HEDT (X79, X99, X299, TRX40, WRX80), the 2025 boards (B860, H810,
  B850), the five extra sticks.

## c-ph2-955 added (Andrew, Dec 8, 2026, 5:36 PM CT)
- Alder X4 955 (AMD Phenom II X4 955 Black Edition), launched April 23, 2009
  (Wikipedia list of AMD Phenom processors; Tom's Hardware, SlashGear and
  Silent PC Review reviews dated April 23, 2009). Release month April 2009,
  not February 2009.
- am3 only, gen ph2-am3, 4 cores / 4 threads, 3.2 GHz, 125 W, unlocked,
  DDR2-1066 / DDR3-1333, perf 15 (between the X4 940 at 14.5 and the X6 1100T
  at 16), 2009 year price $57B like the X4 940.
- Research row cpu-ph2-955 (April 2009) follows cpu-ph2; cpu-1100t now
  follows cpu-ph2-955.
- b-790fx-am3 (April 2009) has a CPU from its own month.
- Icon: hook public/icons/bench/c-ph2-955.png, queued for Claude's art lane.
- Museum names Sunrise SPARCstation 1, Silicon Pictures Indigo2 and Silicon
  Pictures Indy stay as they are; Sequel Cube is approved.
