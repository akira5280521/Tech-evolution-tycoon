# Chipset backfill: standalone motherboards (Dec 8 job, done Dec 10, 2026)

Base: main ae9748d. Branch: feat/chipset-backfill.

Andrew approved (Dec 8, 2026) adding the `chipset` field to **all standalone
motherboards** in `src/lib/benchParts.js`, plus `tier` where it is real and
matches the existing 17. Whole computers are excluded.

**D-12 (Andrew, Dec 10, 2026): the chipset field uses REAL chipset codes.**
The new entries use real codes, and b-nf3gb goes back from the parody
"nFuse3 250Gb" to the real "nForce3 250Gb". Parody maker and product-line
names stay in display names only. This matches the comment at
benchParts.js:48 ("the real chipset code").

## Counts
| Group | Count |
| --- | --- |
| BENCH_BOARDS total | 139 |
| Whole computers (`builtin`: own case and supply) | 50 |
| Standalone motherboards | 89 |
| Standalone with a chipset after this PR | 82 (17 existing + 65 new) |
| Standalone flagged, left blank | 7 |
| Museum-only whole computers (MUSEUM_BOARDS: b-ss1, b-indigo2, b-indy) | 3, no chipset |

The brief says "65 whole computers". The code marks 50 bench boards as
`builtin`; with the 3 museum-only workstations that is 53. No grouping in the
code gives 65, so this PR uses `builtin` as the definition of a whole
computer.

## Tier
No new `tier` values are added. The 11 existing tiers stay as they are
(entry / mainstream / enthusiast). `tier` is catalog-only: no screen shows it,
and board prices ignore it (every board costs `price(year, 0.3)`). There is no
sourced market tier for the other boards, so none was guessed.

## Player-facing text
- The board ? box (src/lib/itemInfo.js:462) puts "`<chipset>` chipset, " in
  front of the socket line when the board has a chipset. The 65 new codes
  now show there.
- How to Play (src/lib/howto.js:66) said "Each board's ? box names its
  chipset." That is not true for whole computers or the 7 flagged boards, so
  it now reads: "A standalone motherboard's ? box names its chipset with the
  real chipset code; whole computers and a few early boards with no named
  chipset don't show one."
- The tutorial does not mention chipsets.

## Flags
1. **7 standalone boards left blank** (in `NO_NAMED_CHIPSET`): b-5160, b-at,
   b-deskpro, b-deskpro386s, b-deskpro486, b-vlb, b-4dx2. No source gives one
   real chipset code for them (details in the table). The test checks that
   exactly these 7 are the standalone boards without a chipset.
2. **Spec lines still use the parody nFuse** while the chipset field is now
   real, so two ? boxes name the chipset both ways:
   - b-8rda spec "2002: nFuse2, dual-channel DDR for Socket A." + "nForce2 chipset, ..."
   - b-lanparty spec "2005: a glowing nFuse4 board for overclockers." + "nForce4 SLI chipset, ..."
   The research rows copy these spec lines. docs/game-rules.md:388 (Claude's
   lane) records "nFuse2" in the 8RDA+ spec line as signed off, so this PR
   leaves the spec lines alone. Andrew to say whether the spec lines should
   switch to the real code.
3. **Parody guard**: tests/unit/parodyNames.test.js blocks "nForce",
   "nForce2", "nForce3", "nForce4" and "SLI" in every game string. To follow
   D-12, the check now skips the `chipset` key only. Display names, spec
   lines and How to Play are still checked.
4. Whole-computer count: 50 builtin (53 with museum-only), not 65 (see Counts).

## Sources table (all 89 standalone motherboards)
| Id | Display name | Year | chipset field | tier | Real chipset | Status | Notes | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| b-at | Inland PC/AT board | 1984 | (blank) | - | no named chipset found | FLAG: left blank | IBM PC/AT 5170 system board: discrete logic; the first AT chipsets (C&T CS8220/CS8221 NEAT) came later, in 1985-86. | [IBM PC/AT Technical Reference](https://wiki.retrotechcollection.com/IBM_PC_AT_5170_Technical_Reference_(September_1985)); [Wikipedia: NEAT chipset](https://en.wikipedia.org/wiki/NEAT_chipset) |
| b-deskpro | Compass Deskpro 386 board | 1986 | (blank) | - | no named chipset found | FLAG: left blank | Compaq Deskpro 386 (1986): Compaq's own design in TTL and PALs; no named chipset found. | [Compaq Deskpro 386 design spec with schematics, 1986 (archive.org)](https://archive.org/details/compaq-deskpro-386-16-technical-spec-1986-scan-2-of-2-photomode); [Wikipedia: Compaq Deskpro 386](https://en.wikipedia.org/wiki/Compaq_Deskpro_386) |
| b-vlb | 486 VL-Bus board | 1992 | (blank) | - | no named chipset found | FLAG: left blank | Generic "486 VL-Bus board" with no maker or model, so no single real chipset (SiS 85C471, OPTi 82C495 and others were common). | [Wikipedia: VESA Local Bus](https://en.wikipedia.org/wiki/VESA_Local_Bus) |
| b-430lx | Chipwright 430LX board | 1993 | `430LX` | - | Intel 430LX (Mercury), Mar 1993 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-nxvl | NexGenesis NxVL board | 1994 | `NxVL` | - | NexGen NxVL | new | NexGen's own chipset for the Nx586. | [The Retro Web: Nexgen NxVL](https://theretroweb.com/motherboards/3965); [TechSpot: NexGen history](https://www.techspot.com/article/2619-nexgen-cpu-history/) |
| b-430fx | Chipwright 430FX board | 1995 | `430FX` | - | Intel 430FX (Triton), Jan 1995 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-440fx | Chipwright 440FX board | 1996 | `440FX` | - | Intel 440FX | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-430tx | Chipwright 430TX board | 1997 | `430TX` | - | Intel 430TX | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-440lx | Chipwright 440LX board | 1997 | `440LX` | - | Intel 440LX | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-mvp3 | Viable Chips MVP3 board | 1998 | `Apollo MVP3` | - | VIA Apollo MVP3 | new | VIA family name kept, as on the existing b-pro133a (Apollo Pro133A). | [Wikipedia: List of VIA chipsets](https://en.wikipedia.org/wiki/List_of_VIA_chipsets) |
| b-440bx | Chipwright 440BX board | 1998 | `440BX` | - | Intel 440BX | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-be6 | Bitty BE6 board | 1999 | `440BX` | - | 440BX | existing, unchanged |  | RAM and chipset pass (#224) |
| b-amd750 | Alder 750 board | 1999 | `AMD-750` | - | AMD-750 (Irongate) | new |  | [Wikipedia: List of AMD chipsets](https://en.wikipedia.org/wiki/List_of_AMD_chipsets) |
| b-kt7 | Bitty KT7 board | 2000 | `KT133` | - | KT133 | existing, unchanged |  | RAM and chipset pass (#224) |
| b-845 | Chipwright 845 board | 2001 | `845` | - | Intel 845 (Brookdale) | new | The SDR version (the board takes PC133 SDRAM). | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-kt266a | Viable Chips KT266A board | 2001 | `Apollo KT266A` | - | VIA Apollo KT266A (VT8366A) | new | VIA family name kept, as on b-pro133a. | [Wikipedia: List of VIA chipsets](https://en.wikipedia.org/wiki/List_of_VIA_chipsets) |
| b-8rda | Epoxy 8RDA+ board | 2002 | `nForce2` | - | NVIDIA nForce2 (SPP northbridge + MCP-T southbridge) | new | Real code per D-12. The board's spec line still says the parody "nFuse2" (see Flags). | [ComputerBase, Nov 15 2002: EP-8RDA+ nForce2 SPP + MCP-T](https://www.computerbase.de/news/mainboards/epox-ep-8rda-plus-nforce2-auf-dem-vormarsch.6589/); [The Retro Web: EPoX EP-8RDA+](https://theretroweb.com/motherboards/13699); [Wikipedia: Comparison of Nvidia nForce chipsets](https://en.wikipedia.org/wiki/Comparison_of_Nvidia_nForce_chipsets) |
| b-875p | Chipwright 875P board | 2003 | `875P` | - | Intel 875P (Canterwood) | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-ic7 | Bitty IC7-MAX3 board | 2003 | `875P` | - | Intel 875P (Canterwood) | new | ABIT IC7-MAX3; the game spec line says "an 875P board". | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-k8t800 | Viable Chips K8T800 board | 2003 | `K8T800` | - | VIA K8T800 | new |  | [Wikipedia: List of VIA chipsets](https://en.wikipedia.org/wiki/List_of_VIA_chipsets) |
| b-nf3 | Raster nFuse3 Ultra board | 2004 | `nForce3 Ultra` | - | NVIDIA nForce3 Ultra | new | Real code per D-12. | [PC Perspective: MSI K8N Neo2 nForce3 Ultra, Socket 939](https://pcper.com/2004/07/msi-k8n-neo2-nforce3-ultra-motherboard/); [Wikipedia: Comparison of Nvidia nForce chipsets](https://en.wikipedia.org/wiki/Comparison_of_Nvidia_nForce_chipsets) |
| b-nf4 | Raster nFuse4 board | 2004 | `nForce4` | - | NVIDIA nForce4 (plain, PCIe, Socket 939) | new | Real code per D-12. Plain nForce4, not Ultra or SLI. | [Wikipedia: Comparison of Nvidia nForce chipsets](https://en.wikipedia.org/wiki/Comparison_of_Nvidia_nForce_chipsets) |
| b-lanparty | DFY LanFiesta nF4 board | 2005 | `nForce4 SLI` | - | NVIDIA nForce4 SLI | new | DFI LANParty NF4 SLI-DR. Real code per D-12; "SLI" is part of the real chipset name. The board's spec line still says the parody "nFuse4" (see Flags). | [PC Perspective, Feb 28 2005: DFI LanParty NF4 SLI-DR nForce4 SLI](https://pcper.com/2005/02/dfi-lanparty-nf4-sli-dr-nforce4-sli-review/); [Wikipedia: Comparison of Nvidia nForce chipsets](https://en.wikipedia.org/wiki/Comparison_of_Nvidia_nForce_chipsets) |
| b-915btx | Chipwright D915GUX board | 2004 | `915G` | - | 915G | existing, unchanged |  | RAM and chipset pass (#224) |
| b-945p | Chipwright 945P board | 2005 | `945P` | - | Intel 945P | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-p965 | Chipwright P965 board | 2006 | `P965` | - | Intel P965 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-p35 | Chipwright P35 board | 2007 | `P35` | - | Intel P35 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-790fx | Alder 790FX board | 2007 | `790FX` | - | AMD 790FX | new |  | [Wikipedia: List of AMD chipsets](https://en.wikipedia.org/wiki/List_of_AMD_chipsets) |
| b-x48 | Chipwright X48 board | 2008 | `X48` | - | Intel X48 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-x58 | Chipwright X58 board | 2008 | `X58` | - | Intel X58 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-x58c | EVBA X58 Redacted | 2009 | `X58` | - | X58 | existing, unchanged |  | RAM and chipset pass (#224) |
| b-p55 | Chipwright P55 board | 2009 | `P55` | - | Intel P55 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-890fx | Alder 890FX board | 2010 | `890FX` | - | AMD 890FX | new |  | [Wikipedia: List of AMD chipsets](https://en.wikipedia.org/wiki/List_of_AMD_chipsets) |
| b-p67 | Chipwright P67 board | 2011 | `P67` | - | Intel P67 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-h67 | Chipwright H67 board | 2011 | `H67` | - | Intel H67 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-z68 | Chipwright Z68 board | 2011 | `Z68` | - | Intel Z68 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-990fx | Alder 990FX board | 2011 | `990FX` | - | AMD 990FX | new |  | [Wikipedia: List of AMD chipsets](https://en.wikipedia.org/wiki/List_of_AMD_chipsets) |
| b-z77 | Chipwright Z77 board | 2012 | `Z77` | - | Intel Z77 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-z87 | Chipwright Z87 board | 2013 | `Z87` | - | Intel Z87 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-h87 | Chipwright H87 board | 2013 | `H87` | - | Intel H87 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-z97 | Chipwright Z97 board | 2014 | `Z97` | - | Intel Z97 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-z170 | Chipwright Z170 board | 2015 | `Z170` | - | Intel Z170 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-z170i | Abacus Z170I mini-ITX board | 2015 | `Z170` | - | Intel Z170 | new | ASUS ROG Strix Z170I Gaming mini-ITX (parody display name "Abacus Z170I"). | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-b150 | Chipwright B150 board | 2015 | `B150` | - | Intel B150 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-z270 | Chipwright Z270 board | 2017 | `Z270` | - | Intel Z270 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-a320 | Alder A320 board | 2017 | `A320` | - | AMD A320 | new |  | [Wikipedia: List of AMD chipsets](https://en.wikipedia.org/wiki/List_of_AMD_chipsets) |
| b-b350 | Alder B350 board | 2017 | `B350` | - | AMD B350 | new |  | [Wikipedia: List of AMD chipsets](https://en.wikipedia.org/wiki/List_of_AMD_chipsets) |
| b-x370 | Alder X370 board | 2017 | `X370` | - | AMD X370 | new |  | [Wikipedia: List of AMD chipsets](https://en.wikipedia.org/wiki/List_of_AMD_chipsets) |
| b-x399 | Alder X399 board | 2017 | `X399` | - | AMD X399 | new |  | [Wikipedia: List of AMD chipsets](https://en.wikipedia.org/wiki/List_of_AMD_chipsets) |
| b-zenith | Abacus Summit Extreme | 2017 | `X399` | - | X399 | existing, unchanged |  | RAM and chipset pass (#224) |
| b-z370 | Chipwright Z370 board | 2017 | `Z370` | - | Intel Z370 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-b360 | Chipwright B360 board | 2018 | `B360` | - | Intel B360 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-z390 | Chipwright Z390 board | 2018 | `Z390` | - | Intel Z390 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-b450 | Alder B450 board | 2018 | `B450` | - | AMD B450 | new |  | [Wikipedia: List of AMD chipsets](https://en.wikipedia.org/wiki/List_of_AMD_chipsets) |
| b-x470 | Alder X470 board | 2018 | `X470` | - | AMD X470 | new |  | [Wikipedia: List of AMD chipsets](https://en.wikipedia.org/wiki/List_of_AMD_chipsets) |
| b-x570 | Abacus ROC Bullseye VIII Shadow Hero | 2019 | `X570` | - | AMD X570 | new | ASUS ROG Crosshair VIII Dark Hero (passively cooled X570). | [ASUS ROG spec page: Chipset AMD X570](https://rog.asus.com/motherboards/rog-crosshair/rog-crosshair-viii-dark-hero-model/spec/); [Wikipedia: List of AMD chipsets](https://en.wikipedia.org/wiki/List_of_AMD_chipsets) |
| b-b550 | Alder B550 board | 2020 | `B550` | - | AMD B550 | new |  | [Wikipedia: List of AMD chipsets](https://en.wikipedia.org/wiki/List_of_AMD_chipsets) |
| b-b550i | Alder B550-I mini-ITX board | 2020 | `B550` | - | AMD B550 | new |  | [Wikipedia: List of AMD chipsets](https://en.wikipedia.org/wiki/List_of_AMD_chipsets) |
| b-z690 | Chipwright Z690 board | 2021 | `Z690` | - | Intel Z690 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-z690d4 | Chipwright Z690 DDR4 board | 2021 | `Z690` | - | Intel Z690 | new | DDR4 version of Z690. | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-b660 | Chipwright B660 board | 2022 | `B660` | - | Intel B660 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-h610 | Chipwright H610 board | 2022 | `H610` | - | Intel H610 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-z790 | Chipwright Z790 board | 2022 | `Z790` | - | Intel Z790 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-z790i | Abacus Z790-I mini-ITX board | 2022 | `Z790` | - | Intel Z790 | new | ASUS ROG Strix Z790-I Gaming WiFi mini-ITX (parody display name "Abacus Z790-I"). | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-x670e | Alder X670E board | 2022 | `X670E` | - | AMD X670E | new |  | [Wikipedia: List of AMD chipsets](https://en.wikipedia.org/wiki/List_of_AMD_chipsets) |
| b-b650 | Alder B650 board | 2022 | `B650` | - | AMD B650 | new |  | [Wikipedia: List of AMD chipsets](https://en.wikipedia.org/wiki/List_of_AMD_chipsets) |
| b-a620 | Alder A620 board | 2023 | `A620` | - | AMD A620 | new |  | [Wikipedia: List of AMD chipsets](https://en.wikipedia.org/wiki/List_of_AMD_chipsets) |
| b-z890 | Chipwright Z890 board | 2024 | `Z890` | - | Intel Z890 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-5160 | Inland PC/XT board | 1983 | (blank) | - | no named chipset found | FLAG: left blank | IBM PC/XT 5160 system board: discrete TTL logic (8284 clock, 8288 bus controller, 8259, 8237, 8255), no chipset product. The Retro Web labels it only "IBM PC/XT chipset", which is a database label, not a chipset code. | [IBM PC/XT Technical Reference, Apr 1983](https://wiki.retrotechcollection.com/IBM_PC_XT_Technical_Reference_(First_Edition)); [The Retro Web: IBM XT 5160](https://theretroweb.com/motherboards/s/ibm-xt-type-5160-256-640kb-62x0770-6181655) |
| b-deskpro386s | Compass Deskpro 386s board | 1988 | (blank) | - | no named chipset found | FLAG: left blank | Compaq Deskpro 386s: The Retro Web and the jumper manuals list the chipset as "Compaq Unidentified" / "Compaq". | [The Retro Web: Compaq Deskpro 386s](https://theretroweb.com/motherboards/s/compaq-deskpro-386s-p-n-000954-and-001143); [Higher Intellect: Deskpro 386s jumper settings](https://wiki.preterhuman.net/Compaq_Deskpro_386s) |
| b-deskpro486 | Compass Deskpro 486/25 board | 1989 | (blank) | - | no named chipset found | FLAG: left blank | Compaq Deskpro 486/25: The Retro Web lists the chipset as "Intel unidentified". | [The Retro Web: Compaq Deskpro 486/25](https://theretroweb.com/motherboards/s/compaq-deskpro-486-25-p-n-001532,-spare-120) |
| b-430nx | Chipwright 430NX board | 1994 | `430NX` | - | Intel 430NX (Neptune), Mar 1994 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-820 | Chipwright 820 board | 1999 | `820` | - | Intel 820 (Camino), Nov 1999 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-neat | Chips & Dips NEAT board | 1986 | `CS8221 NEAT` | - | Chips and Technologies CS8221 NEAT (82C211/82C212/82C215/82C206) | new | The game spec line already names CS8221. | [C&T CS8221 NEAT Data Book (bitsavers)](https://www.bitsavers.org/components/chipsAndTech/CS8221_NEAT_Data_Book_198710.pdf); [Wikipedia: NEAT chipset](https://en.wikipedia.org/wiki/NEAT_chipset) |
| b-4dx2 | Getaway 4DX2-66V board | 1992 | (blank) | - | no named chipset found | FLAG: left blank | Gateway 2000 4DX2-66V: Gateway used several boards (Micronics among them), and no source names the chipset. | [VCF forum: Gateway used several boards for the VLB design](https://forum.vcfed.org/index.php?threads/gateway-2000-4dx2-66v-specs-questions.67368/); [Ancient Electronics: Micronics board](https://ancientelectronics.wordpress.com/2018/11/06/gateway-2000-4dx2-66v-desktop/) |
| b-420tx | Chipwright 420TX board | 1992 | `420TX` | - | Intel 420TX (Saturn), Nov 1992 | new | Intel's first PCI chipset, for 486 boards. | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-bp6 | Bitty BP6 board | 1999 | `440BX` | - | 440BX | existing, unchanged |  | RAM and chipset pass (#224) |
| b-850 | Chipwright 850 board | 2001 | `850` | - | Intel 850 (Tehama), Nov 2000 | new |  | [Wikipedia: List of Intel chipsets](https://en.wikipedia.org/wiki/List_of_Intel_chipsets) |
| b-815e | Chipwright 815E board | 2000 | `815E` | mainstream | 815E | existing, unchanged |  | RAM and chipset pass (#224) |
| b-pro133a | Viable Chips Pro133A board | 2000 | `Apollo Pro133A` | mainstream | Apollo Pro133A | existing, unchanged |  | RAM and chipset pass (#224) |
| b-nf3gb | Raster nFuse3 250Gb board | 2004 | `nForce3 250Gb` | mainstream | NVIDIA nForce3 250Gb | existing, changed (D-12) | Was the parody "nFuse3 250Gb" (renamed in #225). Now the real code. Display name stays "Raster nFuse3 250Gb board". | [docs/hardware/ram-chipset-2026-12-08 proposal](ram-chipset-2026-12-08.md); [Wikipedia: Comparison of Nvidia nForce chipsets](https://en.wikipedia.org/wiki/Comparison_of_Nvidia_nForce_chipsets) |
| b-p45 | Chipwright P45 board | 2008 | `P45` | mainstream | P45 | existing, unchanged |  | RAM and chipset pass (#224) |
| b-790fx-am3 | Alder 790FX AM3 board | 2009 | `790FX` | enthusiast | 790FX | existing, unchanged |  | RAM and chipset pass (#224) |
| b-h55 | Chipwright H55 board | 2010 | `H55` | entry | H55 | existing, unchanged |  | RAM and chipset pass (#224) |
| b-b460 | Chipwright B460 board | 2020 | `B460` | entry | B460 | existing, unchanged |  | RAM and chipset pass (#224) |
| b-z490 | Chipwright Z490 board | 2020 | `Z490` | enthusiast | Z490 | existing, unchanged |  | RAM and chipset pass (#224) |
| b-b560 | Chipwright B560 board | 2021 | `B560` | mainstream | B560 | existing, unchanged |  | RAM and chipset pass (#224) |
| b-z590 | Chipwright Z590 board | 2021 | `Z590` | enthusiast | Z590 | existing, unchanged |  | RAM and chipset pass (#224) |
| b-x870e | Alder X870E board | 2024 | `X870E` | enthusiast | X870E | existing, unchanged |  | RAM and chipset pass (#224) |
