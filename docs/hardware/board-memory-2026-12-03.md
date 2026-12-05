# Board memory: the Deskpro 386, the A310 and the A1200 (Dec 3, 2026)

Three bench boards could never reach their CPU's memory need: the Compass Deskpro 386
(`b-deskpro`, CPUs want 2/4/4 MB), the Oaken Archimedes A310 (`b-a310`, ARM2 wants 1 MB) and the
Commodious Amiga 1200 (`b-a1200`, 68020/68030/68040 want 1/4/8 MB). The pairings were right; the
board data held only the generic 256 KB chip banks. Each now has the memory the real machine
took, as parts that fit that board only (`only`), at most one of each (`maxOwn`), with the real
total as `memCap`.

| Board | Real hardware | Game parts (MB) | Cap |
|---|---|---|---|
| Deskpro 386 (1986) | 32-bit system memory board, 1 MB soldered, sockets for a second 1 MB (2 MB); a 4 to 8 MB 32-bit "piggyback" expansion board; Compaq's top at launch was 10 MB. 16-bit ISA memory boards were slower and are left out. | m-cpq1 (1), m-cpq2 (2), m-cpq4 (4), m-cpq8 (8) | 10 |
| Archimedes A310 (1987) | 1 MB as shipped (A305: 512 KB). Third-party boards (Simtec 340, CJE, AVIE/Atomwide 1990) replace the stock RAM to reach 4 MB, the most the MEMC chip can address. | m-a310-1 (1), m-a310-4 (4, 1990) | 4 |
| Amiga 1200 (1992) | 2 MB Chip RAM soldered; Fast RAM on a card in the trapdoor, 8 MB at most on a plain 68EC020 card because of its 24-bit address bus (accelerator cards for the 68030/68040 carry far more). | m-a1200-chip (2), m-a1200-fast4 (4), m-a1200-fast8 (8, 1993) | 10 |

The Deskpro 386 keeps `mem: "dip"`: Compaq's boards carried socketed 1 Mbit chips, so saves with
the old 256 KB banks on it still load. The A1200 went from 1 to 2 memory places (Chip RAM and the
trapdoor).

Each part has its own icon (drawn Dec 4, 2026 from the real boards; see
`docs/hardware/icons-gd51-2026-12-04.md`).

## Sources
- Wikipedia, Compaq Deskpro 386: https://en.wikipedia.org/wiki/Compaq_Deskpro_386 (daughtercard with
  1 MB, expandable to 2 MB; piggyback with 4 MB, upgradable to 8 MB; 10 MB at launch).
- Compaq Deskpro 386 Features/Specifications (Sept 1986): http://www.1000bit.it/ad/bro/compaq/CompaqDeskpro386SPEC.pdf
- Compaq Deskpro 386 Maintenance and Service Guide: https://www.minuszerodegrees.net/manuals/Compaq/Compaq%20DeskPro%20386%20-%20Maintenance%20and%20Service%20Guide.pdf
- Compaq Deskpro 386 QRG (memory upgrade chart, 10 MB with the 4 to 8 MB board): https://www.minuszerodegrees.net/manuals/Compaq/Compaq%20DeskPro%20386%20-%20Information%20from%20the%20CSQRG.pdf
- Simtec 305/310 RAM upgrade fitting instructions ("total of 4MB"): https://chrisacorns.computinghistory.org.uk/docs/Simtec/Simtec_A310_memory_fitting.pdf
- Simtec 340 (A310 shipped with 1 MB; MEMC can address 4 MB): https://www.retro-kit.co.uk/page.cfm/content/Simtec-4MB-RAM-expansion/index.html
- CJE Micros A310 1-4 MB upgrade: https://www.cjemicros.co.uk/micros/individual/newprodpages/prodinfo.php?prodcode=CJE-A310-1-4
- AVIE/Atomwide 4 MB upgrade for the A310, 1990: https://www.computinghistory.org.uk/det/41911/AVIE%204MB%20Upgrade%20for%20the%20A310/
- Amiga Hardware Database, Amiga 1200: http://amiga.resource.cx/mod/a1200.html
- Wikipedia, Amiga 1200: https://en.wikipedia.org/wiki/Amiga_1200
- A1200 8 MB Fast RAM expansion (wiki.amiga.org): https://wiki.amiga.org/index.php/A1200_8MB_Fast_Memory_Expansion

## Guard
`tests/unit/priorityBatch2.test.js` runs every board against every CPU that fits it, starts from the
worst bench, follows the memory advice and requires the CPU's memory to be reached, with no
"Memory limited" dead end.
