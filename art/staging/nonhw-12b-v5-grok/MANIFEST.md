# Batch 12B manifest (from code, main e3d699c)

## public/icons/tech (the scope)
30 nodes, each with NN-name.png (128x128, 11-111 colours, some with baked text) and placeholder/NN-name.svg (32x32 draft).
src/ and tests/ references: 0 (grep "icons/tech", "groundwood", "placeholder/"). Display size/crop: none in game.
Names/years: docs/art/tech-tree/icons.mjs ICONS[]; drawers: docs/art/tech-tree/a.py b.py c.py (n01..n30).
docs/game-rules.md: "Batch 4: tech and tech/placeholder icons, after checking nothing in src/ uses them".
docs/roadmap.md:811 "Next up for review: the research tech tree (layer 2)".

| # | id | name | year | current PNG | SVG |
|---|---|---|---|---|---|
| 1 | 01-groundwood-pulping | Groundwood pulping | 1844 | 01-groundwood-pulping.png | placeholder/01-groundwood-pulping.svg |
| 2 | 02-paper-machine | Continuous paper machine | 1799 | 02-paper-machine.png | placeholder/02-paper-machine.svg |
| 3 | 03-difference-engine | Difference Engine design | 1822 | 03-difference-engine.png | placeholder/03-difference-engine.svg |
| 4 | 04-analytical-engine | Analytical Engine design | 1837 | 04-analytical-engine.png | placeholder/04-analytical-engine.svg |
| 5 | 05-boolean-algebra | Boolean algebra | 1854 (PNG has a baked '1') | 05-boolean-algebra.png | placeholder/05-boolean-algebra.svg |
| 6 | 06-electric-tabulator | Electric tabulator | 1890 | 06-electric-tabulator.png | placeholder/06-electric-tabulator.svg |
| 7 | 07-telegraph-line | Electric telegraph line | 1844 | 07-telegraph-line.png | placeholder/07-telegraph-line.svg |
| 8 | 08-glass-blowing-machine | Automatic glass-blowing machine | 1903 | 08-glass-blowing-machine.png | placeholder/08-glass-blowing-machine.svg |
| 9 | 09-incandescent-lamp | Incandescent lamp | 1879 | 09-incandescent-lamp.png | placeholder/09-incandescent-lamp.svg |
| 10 | 10-thermionic-emission | Thermionic emission | 1883 | 10-thermionic-emission.png | placeholder/10-thermionic-emission.svg |
| 11 | 11-diode-valve | Two-electrode valve | 1904 | 11-diode-valve.png | placeholder/11-diode-valve.svg |
| 12 | 12-triode | Triode amplifier | 1906 | 12-triode.png | placeholder/12-triode.svg |
| 13 | 13-computable-numbers | On Computable Numbers | 1936 (PNG has baked '10110') | 13-computable-numbers.png | placeholder/13-computable-numbers.svg |
| 14 | 14-electronic-computer | General-purpose electronic computer | 1946 | 14-electronic-computer.png | placeholder/14-electronic-computer.svg |
| 15 | 15-point-contact-transistor | Point-contact transistor | 1947 | 15-point-contact-transistor.png | placeholder/15-point-contact-transistor.svg |
| 16 | 16-zone-refining | Zone refining | 1951 | 16-zone-refining.png | placeholder/16-zone-refining.svg |
| 17 | 17-silicon-transistor | Silicon transistor | 1954 | 17-silicon-transistor.png | placeholder/17-silicon-transistor.svg |
| 18 | 18-planar-process | Planar process | 1959 | 18-planar-process.png | placeholder/18-planar-process.svg |
| 19 | 19-integrated-circuit | Integrated circuit | 1958 (PNG has baked 'IC'; node order puts 1959 before 1958) | 19-integrated-circuit.png | placeholder/19-integrated-circuit.svg |
| 20 | 20-moores-law | Moore's Law | 1965 | 20-moores-law.png | placeholder/20-moores-law.svg |
| 21 | 21-packet-network | Packet-switched network | 1969 | 21-packet-network.png | placeholder/21-packet-network.svg |
| 22 | 22-microprocessor | Single-chip microprocessor | 1971 | 22-microprocessor.png | placeholder/22-microprocessor.svg |
| 23 | 23-gui | Graphical user interface | 1973 | 23-gui.png | placeholder/23-gui.svg |
| 24 | 24-home-computer-kit | Home computer kit | 1975 | 24-home-computer-kit.png | placeholder/24-home-computer-kit.svg |
| 25 | 25-3d-accelerator | Consumer 3D accelerator | 1996 | 25-3d-accelerator.png | placeholder/25-3d-accelerator.svg |
| 26 | 26-programmable-shaders | Programmable shaders | 2001 | 26-programmable-shaders.png | placeholder/26-programmable-shaders.svg |
| 27 | 27-rgb-leds | Addressable RGB LEDs | c. 2013 | 27-rgb-leds.png | placeholder/27-rgb-leds.svg |
| 28 | 28-shors-algorithm | Shor's algorithm | 1994 (PNG has baked '15 3 5'; node order not by year) | 28-shors-algorithm.png | placeholder/28-shors-algorithm.svg |
| 29 | 29-superconducting-qubit | Superconducting qubit | 1999 | 29-superconducting-qubit.png | placeholder/29-superconducting-qubit.svg |
| 30 | 30-quantum-advantage | Quantum advantage claim | 2019 | 30-quantum-advantage.png | placeholder/30-quantum-advantage.svg |

## Mismatches
- "60 entries" = 30 ids in 2 formats. All 30 fit in 12B; 12C has no tech/ icons left.
- Node order is not strictly chronological (18 Planar 1959 before 19 IC 1958; 25-27 1996-2013 before 28 Shor 1994).
- 4 current PNGs carry baked text/digits (05, 13, 19, 28), against the no-text rule.
- The tech-tree nodes do not exist in game code: no data file, no ResearchPage use.

## The in-game research list (for context, NOT in this batch)
src/lib/research.js RESEARCH (+ rows generated from parts) = 753 rows, shown by ResearchPage.jsx in RESEARCH_TABS order
(CPU, GPU, MEMORY, STORAGE, COOLING, POWER, NETWORK, SERVERS, BOARDS, SOUND, CASES), each tab sorted by year then name
(researchRows). Each row's icon is the first part it opens (researchUnlocks(id)[0].icon, 32 css px tile, scale-[1.4] crop);
rows that open no part show a PixelMark instead. 26 rows have no part icon:
cpu-4bit, arm-arm1, arm-7tdmi, arm-a9, arm-a15, arm-n1, mine-opencl, gpu-100, mem-sdram, mem-ddr2, mem-ddr3, mem-ddr6 (soon),
tab-hollerith, store-scsi, store-sata, store-ssd, store-nvme, pwr-altair, pwr-holt, pwr-trs80, pwr-switch, net-imp, net-wifi,
net-n, case-s100, case-plastic. These are a possible 12C (research icons for rows with no part art) if Andrew wants it.
