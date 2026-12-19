// The PC build bench: one PC at a time, built from parts that really fit
// together. A board takes one CPU socket and one memory type; a CPU needs a
// board with its socket; memory sticks go in the board's slots. Each part
// opens in its real year once researched on TECH. Company names are parody
// (Chipwright for Intel, Alder for AMD); model numbers, years and specs are
// the real ones.
//
// perf is a game number (roughly the fourth root of the chip's MIPS), not a
// real benchmark. ramMb is the memory a PC of that chip's day ran with.

import { BUSINESSES } from "./gameConfig.js";
import { ERA_YEAR } from "./eraYear.js";

// What a part of a given year costs: the base cost of the era of that year,
// so a 1977 board costs about as much as a Home Computer, and a 2024 board
// about as much as an AI Supercluster.
function eraCostAt(year) {
  const points = BUSINESSES.map((b) => [ERA_YEAR[b.id], b.baseCost]).filter(([y]) => y >= 1970).sort((a, b) => a[0] - b[0]);
  let lo = points[0];
  let hi = points[points.length - 1];
  for (let i = 0; i < points.length - 1; i++) {
    if (year >= points[i][0] && year <= points[i + 1][0]) {
      lo = points[i];
      hi = points[i + 1];
      break;
    }
  }
  if (year <= lo[0]) return lo[1];
  if (year >= hi[0]) return hi[1];
  const t = hi[0] === lo[0] ? 0 : (year - lo[0]) / (hi[0] - lo[0]);
  return Math.exp(Math.log(lo[1]) + t * (Math.log(hi[1]) - Math.log(lo[1])));
}

export const price = (year, share) => {
  const raw = eraCostAt(year) * share;
  const digits = Math.pow(10, Math.max(0, Math.floor(Math.log10(raw)) - 1));
  return Math.round(raw / digits) * digits;
};

const base = { fits: ["bench"], coef: 1 };
const icon = (id) => `/icons/bench/${id}.png`;

// A board: its socket, the CPU families its chipset supports (BIOS updates
// included where the maker shipped them), memory type and slots, the fastest
// memory it runs (memMax, MT/s; 0 before SDRAM), whether it can overclock the
// CPU (oc) and whether memory is held to the CPU's rated speed (memLock), the
// graphics slot (gpuSlot) and its PCI Express generation (pcie).
// `extra` holds the optional catalog fields: the real chipset code
// (chipset: "Z490", "440BX") and the board's tier (tier: "entry" |
// "mainstream" | "enthusiast"). Neither changes the price.
function board(id, name, year, socket, supports, mem, slots, memMax, flags, gpuSlot, pcie, spec, extra = {}) {
  return {
    ...base, id, kind: "board", name, year, research: `board-${id.slice(2)}`, socket, supports, mem, slots, memMax,
    oc: flags.includes("oc"), memLock: flags.includes("lock"), gpuSlot, pcie, icon: icon(id), cost: price(year, 0.3), spec,
    ...(extra.chipset ? { chipset: extra.chipset } : {}), ...(extra.tier ? { tier: extra.tier } : {}),
  };
}
// A CPU: socket(s), family (gen, what chipsets list), perf, the memory a PC
// of its day ran with (ramMb), the memory types and rated speeds of its own
// memory controller (memSpeed; null when the board's chipset drives memory),
// whether it's unlocked for overclocking, and its PCI Express generation.
function cpu(id, name, year, research, sockets, gen, perf, ramMb, memSpeed, unlocked, pcie, spec) {
  const list = Array.isArray(sockets) ? sockets : [sockets];
  return {
    ...base, id, kind: "cpu", name, year, research, socket: list[0], sockets: list, gen, perf, ramMb,
    memSpeed: memSpeed || null, unlocked: !!unlocked, pcie: pcie || 0, icon: icon(id), cost: price(year, 0.5), spec,
  };
}
// A memory stick costs its year's price (price(year, 0.06)) times a light
// speed and capacity multiplier, so a faster or bigger stick of the same
// year costs a little more. Each memory type is measured against its first
// mainstream stick (STICK_BASE: MB, MT/s); the exponents are small and the
// result is held between STICK_MULT.min and STICK_MULT.max, so late-era
// prices never jump. Chip banks (dip) and a board's own memory keep the
// plain year price.
export const STICK_BASE = {
  simm30: [1, 0], simm72: [8, 0], sdram: [32, 66], rdram: [128, 800],
  ddr: [256, 266], ddr2: [512, 667], ddr3: [2048, 1333], ddr4: [8192, 2133], ddr5: [16384, 4800],
};
export const STICK_MULT = { capacity: 0.12, speed: 0.12, min: 0.85, max: 1.25 };
export function stickPriceMult(mem, mb, speed, only = false) {
  const ref = STICK_BASE[mem];
  if (only || !ref) return 1;
  const [baseMb, baseSpeed] = ref;
  const cap = Math.pow(mb / baseMb, STICK_MULT.capacity);
  const fast = baseSpeed && speed ? Math.pow(speed / baseSpeed, STICK_MULT.speed) : 1;
  return Math.min(STICK_MULT.max, Math.max(STICK_MULT.min, cap * fast));
}
function stick(id, name, year, research, mem, mb, speed, spec) {
  return { ...base, id, kind: "stick", name, year, research, mem, mb, speed, icon: icon(id), cost: price(year, 0.06 * stickPriceMult(mem, mb, speed)), spec };
}

const S7 = ["s7-single", "s7-split", "k62"];
const AM4 = ["zen1", "zen+", "zen2", "zen3"];
const LGA1700 = ["adl", "rpl", "rpl-r"];

export const BENCH_BOARDS = [
  board("b-altair", "Mighty Systems Altair 8800 board", 1975, "8080", ["8080"], "dip", 4, 0, [], "s100", 0, "1975: the kit computer on the S-100 bus that started the hobby."),
  board("b-orchard2", "Orchard II board", 1977, "6502", ["6502"], "dip", 3, 0, [], "apple", 0, "1977: three banks of 16 KB chips, 48 KB at most, and eight card slots."),
  board("b-trs80", "Radio Shed Model I board", 1977, "z80", ["z80"], "dip", 2, 0, [], "none", 0, "1977: the Z80 board under the Model I's keyboard."),
  board("b-5150", "Inland PC board", 1981, "8088", ["8088"], "dip", 4, 0, [], "isa8", 0, "1981: the Inland PC's board, five 8-bit ISA slots, four banks of memory chips."),
  board("b-at", "Inland PC/AT board", 1984, "286", ["286"], "dip", 2, 0, [], "isa16", 0, "1984: 16-bit ISA slots and 512 KB on the board."),
  board("b-deskpro", "Compass Deskpro 386 board", 1986, "386", ["386"], "dip", 4, 0, [], "isa16", 0, "1986: the first 386 PC, beating Inland to the chip; 10 MB at most, 2 MB on the board and 8 MB on a 32-bit expansion board."),
  board("b-vlb", "486 VL-Bus board", 1992, "486", ["486"], "simm30", 8, 0, [], "vlb", 0, "1992: a 486 socket, eight 30-pin SIMM slots and the VESA local bus."),
  board("b-430lx", "Chipwright 430LX board", 1993, "socket4", ["p5"], "simm72", 4, 0, [], "pci", 0, "1993: the first 586 boards, PCI slots and 72-pin SIMMs."),
  board("b-nxvl", "NexGenesis NxVL board", 1994, "nx586", ["nx586"], "simm72", 4, 0, [], "vlb", 0, "1994: NexGenesis's own chipset, because the Nx586 fit no other board."),
  board("b-430fx", "Chipwright 430FX board", 1995, "socket7", ["s7-single"], "simm72", 4, 0, [], "pci", 0, "1995: Socket 7 and EDO, but one CPU voltage only, so no MMX-era chips."),
  board("b-440fx", "Chipwright 440FX board", 1996, "socket8", ["p6"], "simm72", 4, 0, [], "pci", 0, "1996: Socket 8 for the 586 Pro."),
  board("b-430tx", "Chipwright 430TX board", 1997, "socket7", ["s7-single", "s7-split", "k62"], "sdram", 3, 66, [], "pci", 0, "1997: split CPU voltage for MMX-era chips, and SDRAM."),
  board("b-440lx", "Chipwright 440LX board", 1997, "slot1", ["p2"], "sdram", 3, 66, [], "agp-3.3", 0, "1997: Slot 1, SDRAM and the first AGP slot, at a 66 MHz bus."),
  board("b-mvp3", "Viable Chips MVP3 board", 1998, "socket7", S7, "sdram", 3, 100, [], "agp-3.3", 0, "1998: Super Socket 7, a 100 MHz bus and AGP."),
  board("b-440bx", "Chipwright 440BX board", 1998, "slot1", ["p2", "p3"], "sdram", 4, 100, [], "agp-3.3", 0, "1998: Slot 1, a 100 MHz bus and PC100 SDRAM."),
  board("b-be6", "Bitty BE6 board", 1999, "slot1", ["p2", "p3"], "sdram", 3, 133, ["oc"], "agp-3.3", 0, "1999: a 440BX board that set clocks without jumpers and added two ATA-66 ports."),
  board("b-amd750", "Alder 750 board", 1999, "slota", ["k7"], "sdram", 3, 100, [], "agp-3.3", 0, "1999: Slot A for the first K7 chips."),
  board("b-kt7", "Bitty KT7 board", 2000, "socketa", ["tbird"], "sdram", 3, 133, ["oc"], "agp-1.5", 0, "2000: Socket A with PC133, for chips on a 100 MHz bus."),
  board("b-845", "Chipwright 845 board", 2001, "s478", ["p4-400"], "sdram", 3, 133, [], "agp-1.5", 0, "2001: the first Socket 478 board, still on PC133 SDRAM."),
  board("b-kt266a", "Viable Chips KT266A board", 2001, "socketa", ["tbird", "xp"], "ddr", 3, 266, [], "agp-1.5", 0, "2001: Socket A with DDR and a 133 MHz bus."),
  board("b-8rda", "Epoxy 8RDA+ board", 2002, "socketa", ["tbird", "xp"], "ddr", 3, 400, ["oc"], "agp-1.5", 0, "2002: nFuse2, dual-channel DDR for Socket A."),
  board("b-875p", "Chipwright 875P board", 2003, "s478", ["p4-400", "p4-800"], "ddr", 4, 400, [], "agp-1.5", 0, "2003: an 800 MHz bus, dual-channel DDR-400 and AGP 8x."),
  board("b-ic7", "Bitty IC7-MAX3 board", 2003, "s478", ["p4-400", "p4-800"], "ddr", 4, 400, ["oc"], "agp-1.5", 0, "2003: an 875P board built for overclocking."),
  board("b-k8t800", "Viable Chips K8T800 board", 2003, "s754", ["k8"], "ddr", 3, 400, [], "agp-1.5", 0, "2003: Socket 754 for the first 64-bit chips, one channel of DDR-400 and AGP 8x."),
  board("b-nf3", "Raster nFuse3 Ultra board", 2004, "s939", ["k8", "k8x2"], "ddr", 4, 400, ["oc"], "agp-1.5", 0, "2004: Socket 939 with an AGP slot."),
  board("b-nf4", "Raster nFuse4 board", 2004, "s939", ["k8", "k8x2"], "ddr", 4, 400, ["oc"], "pcie", 1, "2004: Socket 939 with PCI Express graphics."),
  board("b-lanparty", "DFY LanFiesta nF4 board", 2005, "s939", ["k8", "k8x2"], "ddr", 4, 500, ["oc"], "pcie", 1, "2005: a glowing nFuse4 board for overclockers."),
  board("b-915btx", "Chipwright D915GUX board", 2004, "lga775", ["p4-775"], "ddr2", 4, 533, [], "pcie", 1, "2004: a BTX board, built for the layout that was meant to replace ATX."),
  board("b-945p", "Chipwright 945P board", 2005, "lga775", ["p4-775", "pd"], "ddr2", 4, 667, [], "pcie", 1, "2005: LGA775 and DDR2 for the first dual cores."),
  board("b-p965", "Chipwright P965 board", 2006, "lga775", ["p4-775", "pd", "c2"], "ddr2", 4, 800, ["oc"], "pcie", 1, "2006: DDR2-800 and support for the new two-core chips."),
  board("b-p35", "Chipwright P35 board", 2007, "lga775", ["c2", "c2-45"], "ddr2", 4, 1066, ["oc"], "pcie", 1, "2007: the 45 nm chips, but no more NetBurst ones."),
  board("b-790fx", "Alder 790FX board", 2007, "am2", ["phenom", "ph2", "ph2-am3"], "ddr2", 4, 1066, ["oc"], "pcie", 2, "2007: AM2+, DDR2 and PCI Express 2.0."),
  board("b-x48", "Chipwright X48 board", 2008, "lga775", ["c2", "c2-45"], "ddr3", 4, 1600, ["oc"], "pcie", 2, "2008: LGA775 with DDR3 and PCI Express 2.0."),
  board("b-x58", "Chipwright X58 board", 2008, "lga1366", ["nehalem"], "ddr3", 6, 2000, ["oc"], "pcie", 2, "2008: LGA1366 and triple-channel DDR3 in six slots."),
  board("b-x58c", "EVBA X58 Redacted", 2009, "lga1366", ["nehalem"], "ddr3", 6, 2200, ["oc"], "pcie", 2, "2009: an E-ATX board with room for four graphics cards; it needs a full tower."),
  board("b-p55", "Chipwright P55 board", 2009, "lga1156", ["lynnfield"], "ddr3", 4, 2133, ["oc"], "pcie", 2, "2009: LGA1156, the first board with no northbridge."),
  board("b-890fx", "Alder 890FX board", 2010, "am3", ["ph2-am3"], "ddr3", 4, 1600, ["oc"], "pcie", 2, "2010: AM3 and DDR3; FX chips came later, on the next boards."),
  board("b-p67", "Chipwright P67 board", 2011, "lga1155", ["snb", "ivb"], "ddr3", 4, 2133, ["oc"], "pcie", 2, "2011: LGA1155 for overclocking, with no use for on-chip graphics."),
  board("b-h67", "Chipwright H67 board", 2011, "lga1155", ["snb", "ivb"], "ddr3", 4, 1333, ["lock"], "pcie", 2, "2011: on-chip graphics, no overclocking, memory at rated speed."),
  board("b-z68", "Chipwright Z68 board", 2011, "lga1155", ["snb", "ivb"], "ddr3", 4, 2133, ["oc"], "pcie", 2, "2011: overclocking and on-chip graphics together."),
  board("b-990fx", "Alder 990FX board", 2011, "am3", ["ph2-am3", "bulldozer"], "ddr3", 4, 1866, ["oc"], "pcie", 2, "2011: AM3+ for the FX chips."),
  board("b-z77", "Chipwright Z77 board", 2012, "lga1155", ["snb", "ivb"], "ddr3", 4, 2800, ["oc"], "pcie", 3, "2012: PCI Express 3.0 with the 3000-series chips."),
  board("b-z87", "Chipwright Z87 board", 2013, "lga1150", ["hsw"], "ddr3", 4, 3000, ["oc"], "pcie", 3, "2013: LGA1150, but not the 2014 4790K."),
  board("b-h87", "Chipwright H87 board", 2013, "lga1150", ["hsw"], "ddr3", 4, 1600, ["lock"], "pcie", 3, "2013: no overclocking, memory at rated speed."),
  board("b-z97", "Chipwright Z97 board", 2014, "lga1150", ["hsw", "hsw-r"], "ddr3", 4, 3200, ["oc"], "pcie", 3, "2014: the 4790K, and an M.2 slot."),
  board("b-z170", "Chipwright Z170 board", 2015, "lga1151", ["skl", "kbl"], "ddr4", 4, 3600, ["oc"], "pcie", 3, "2015: LGA1151, DDR4 and M.2."),
  board("b-z170i", "Abacus Z170I mini-ITX board", 2015, "lga1151", ["skl", "kbl"], "ddr4", 2, 3600, ["oc"], "pcie", 3, "2015: the whole board in 17 cm square, two memory slots and one card slot."),
  board("b-b150", "Chipwright B150 board", 2015, "lga1151", ["skl", "kbl"], "ddr4", 4, 2133, ["lock"], "pcie", 3, "2015: a budget board: no overclocking, memory held at 2133."),
  board("b-z270", "Chipwright Z270 board", 2017, "lga1151", ["skl", "kbl"], "ddr4", 4, 4000, ["oc"], "pcie", 3, "2017: more lanes for the 7000-series chips."),
  board("b-a320", "Alder A320 board", 2017, "am4", AM4, "ddr4", 2, 2667, ["lock"], "pcie", 3, "2017: the cheapest AM4 board, no overclocking."),
  board("b-b350", "Alder B350 board", 2017, "am4", AM4, "ddr4", 4, 3200, ["oc"], "pcie", 3, "2017: AM4 with overclocking at a mid price."),
  board("b-x370", "Alder X370 board", 2017, "am4", AM4, "ddr4", 4, 3200, ["oc"], "pcie", 3, "2017: AM4's first top board; later chips came by BIOS update."),
  board("b-x399", "Alder X399 board", 2017, "tr4", ["zen1-tr", "zen+-tr"], "ddr4", 8, 3600, ["oc"], "pcie", 3, "2017: the 4,094-pin TR4 socket and eight DDR4 slots."),
  board("b-zenith", "Abacus Summit Extreme", 2017, "tr4", ["zen1-tr", "zen+-tr"], "ddr4", 8, 3600, ["oc"], "pcie", 3, "2017: an E-ATX X399 board, wider than ATX, for a full tower."),
  board("b-z370", "Chipwright Z370 board", 2017, "lga1151v2", ["cfl", "cfl-r"], "ddr4", 4, 4000, ["oc"], "pcie", 3, "2017: the same socket shape as Z170, but only 8000-series chips and later."),
  board("b-b360", "Chipwright B360 board", 2018, "lga1151v2", ["cfl", "cfl-r"], "ddr4", 4, 2666, ["lock"], "pcie", 3, "2018: no overclocking, memory held at 2666."),
  board("b-z390", "Chipwright Z390 board", 2018, "lga1151v2", ["cfl", "cfl-r"], "ddr4", 4, 4400, ["oc"], "pcie", 3, "2018: the board for the 9900K."),
  board("b-b450", "Alder B450 board", 2018, "am4", AM4, "ddr4", 4, 3466, ["oc"], "pcie", 3, "2018: the long-lived budget AM4 board."),
  board("b-x470", "Alder X470 board", 2018, "am4", AM4, "ddr4", 4, 3600, ["oc"], "pcie", 3, "2018: AM4's top board for the 2000-series."),
  board("b-x570", "Abacus ROC Bullseye VIII Shadow Hero", 2019, "am4", ["zen+", "zen2", "zen3"], "ddr4", 4, 4400, ["oc"], "pcie", 4, "2019: an X570 board with PCI Express 4.0; no 1000-series chips."),
  board("b-b550", "Alder B550 board", 2020, "am4", ["zen2", "zen3"], "ddr4", 4, 4400, ["oc"], "pcie", 4, "2020: PCI Express 4.0 for the graphics slot; 3000-series chips and later only."),
  board("b-b550i", "Alder B550-I mini-ITX board", 2020, "am4", ["zen2", "zen3"], "ddr4", 2, 4400, ["oc"], "pcie", 4, "2020: a small AM4 board for shoebox cases."),
  board("b-z690", "Chipwright Z690 board", 2021, "lga1700", LGA1700, "ddr5", 4, 6400, ["oc"], "pcie", 5, "2021: LGA1700, DDR5 and PCI Express 5.0."),
  board("b-z690d4", "Chipwright Z690 DDR4 board", 2021, "lga1700", LGA1700, "ddr4", 4, 4000, ["oc"], "pcie", 5, "2021: the same chipset with DDR4 slots instead."),
  board("b-b660", "Chipwright B660 board", 2022, "lga1700", LGA1700, "ddr5", 4, 5600, [], "pcie", 4, "2022: no CPU overclocking, but memory can run past rated speed."),
  board("b-h610", "Chipwright H610 board", 2022, "lga1700", LGA1700, "ddr4", 2, 3200, ["lock"], "pcie", 4, "2022: the cheapest LGA1700 board, two DDR4 slots."),
  board("b-z790", "Chipwright Z790 board", 2022, "lga1700", LGA1700, "ddr5", 4, 7200, ["oc"], "pcie", 5, "2022: faster DDR5 for the 13000-series."),
  board("b-z790i", "Abacus Z790-I mini-ITX board", 2022, "lga1700", LGA1700, "ddr5", 2, 7600, ["oc"], "pcie", 5, "2022: DDR5 on a mini-ITX board, with M.2 slots stacked on top."),
  board("b-x670e", "Alder X670E board", 2022, "am5", ["zen4", "zen5"], "ddr5", 4, 6400, ["oc"], "pcie", 5, "2022: AM5, DDR5 only, PCI Express 5.0 graphics."),
  board("b-b650", "Alder B650 board", 2022, "am5", ["zen4", "zen5"], "ddr5", 4, 6400, ["oc"], "pcie", 4, "2022: AM5 with PCI Express 4.0 graphics."),
  board("b-a620", "Alder A620 board", 2023, "am5", ["zen4", "zen5"], "ddr5", 2, 6000, [], "pcie", 4, "2023: the cheapest AM5 board, no CPU overclocking."),
  board("b-z890", "Chipwright Z890 board", 2024, "lga1851", ["arl"], "ddr5", 4, 8000, ["oc"], "pcie", 5, "2024: LGA1851."),
  // Added in 0.0.x from the hardware audit: the whole home computers of 1975-1987, and boards for orphan chips and memory.
  board("b-altair680", "Mighty Systems Altair 680 board", 1975, "6800", ["6800"], "dip", 2, 0, [], "none", 0, "1975: Mighty Systems' second kit, built round the Rotorola 6800 in a smaller box."),
  board("b-orchard1", "Orchard I board", 1976, "6502", ["6502"], "dip", 2, 0, [], "none", 0, "1976: a bare, hand-built board: 4 KB to start, room for 8 KB, and a cassette card."),
  board("b-pet", "Commodious PET 2001", 1977, "6502", ["6502"], "dip", 2, 0, [], "none", 0, "1977: keyboard, 9-inch screen and cassette deck in one steel case; 4 or 8 KB."),
  board("b-ti994", "Taxes Instruments TI-99/4 board", 1979, "tms9900", ["tms9900"], "dip", 1, 0, [], "none", 0, "1979: a 16-bit TMS9900 home computer with 16 KB, sold with a 13-inch color monitor."),
  board("b-atari800", "Atomari 800", 1979, "6502", ["6502"], "dip", 3, 0, [], "none", 0, "1979: a 1.79 MHz 6502B, ANTIC and CTIA graphics, POKEY sound, three 16 KB memory slots."),
  board("b-trs80m3", "Radio Shed Model III board", 1980, "z80", ["z80"], "dip", 3, 0, [], "none", 0, "1980: a 2 MHz Z80 with the 12-inch screen and keyboard in one case."),
  board("b-vic20", "Commodious VIC-20", 1980, "6502", ["6502"], "dip", 1, 0, [], "none", 0, "1980: 5 KB and the VIC chip for color and sound; the first computer to sell a million."),
  board("b-c64", "Commodious 64", 1982, "6510", ["6510"], "dip", 1, 0, [], "none", 0, "1982: 64 KB, VIC-II sprites and the SID sound chip; the best-selling single computer model."),
  board("b-orchard2e", "Orchard IIe board", 1983, "6502", ["6502"], "dip", 1, 0, [], "apple", 0, "1983: 64 KB on the board, seven slots and an auxiliary slot for 80 columns."),
  board("b-5160", "Inland PC/XT board", 1983, "8088", ["8088"], "dip", 4, 0, [], "isa8", 0, "1983: eight 8-bit slots, room for a hard disk, and a 130 W supply in an XT case."),
  board("b-deskpro86", "Compass Deskpro board", 1984, "8086", ["8086"], "dip", 4, 0, [], "isa8", 0, "1984: an 8 MHz 8086 in Compass' own desktop, faster than the Inland XT."),
  board("b-mac128", "Orchard Macintosh board", 1984, "68000", ["68000"], "dip", 2, 0, [], "none", 0, "1984: a 7.8 MHz 68000, 128 KB, a 9-inch 512 by 342 screen and a mouse; no slots."),
  board("b-amiga1000", "Commodious Amiga 1000", 1985, "68000", ["68000"], "dip", 1, 0, [], "none", 0, "1985: a 7.16 MHz 68000 with the Agnus, Denise and Paula chips; 256 KB."),
  board("b-520st", "Atomari 520ST", 1985, "68000", ["68000"], "dip", 2, 0, [], "none", 0, "1985: an 8 MHz 68000, 512 KB and MIDI ports built in, for less than a Mac."),
  board("b-ps2m30", "Inland PS/2 Model 30 board", 1987, "8086", ["8086"], "dip", 4, 0, [], "isa8", 0, "1987: an 8 MHz 8086, MCGA graphics on the board and three 8-bit ISA slots."),
  board("b-deskpro386s", "Compass Deskpro 386s board", 1988, "386sx", ["386sx"], "dip", 4, 0, [], "isa16", 0, "1988: the first 386SX PC, at 16 MHz, for less than a full 386."),
  board("b-deskpro486", "Compass Deskpro 486/25 board", 1989, "486", ["486"], "simm30", 8, 0, [], "isa16", 0, "1989: the first 486 PC, at 25 MHz, with EISA slots and 30-pin SIMMs."),
  board("b-430nx", "Chipwright 430NX board", 1994, "socket5", ["s7-single"], "simm72", 4, 0, [], "pci", 0, "1994: Socket 5 for the 3.3 V 586 75 to 100, PCI and 72-pin SIMMs."),
  board("b-820", "Chipwright 820 board", 1999, "slot1", ["p3"], "rdram", 2, 800, [], "agp-1.5", 0, "1999: RDRAM on two RIMM slots and 4x AGP; dear memory that never caught on."),
  // Added from the second hardware audit (P1): more whole computers 1975-1998, and four boards.
  board("b-imsai", "IMSANE 8080", 1975, "8080", ["8080"], "dip", 4, 0, [], "none", 0, "1975: the Altair's rival, a 2 MHz 8080 behind a front panel of paddle switches, 22 S-100 slots."),
  board("b-orchard2p", "Orchard II Plus", 1979, "6502", ["6502"], "dip", 3, 0, [], "none", 0, "1979: the Orchard II with 48 KB and Applesoft BASIC in ROM, eight slots."),
  board("b-coco", "Radio Shed Color Computer", 1980, "6809", ["6809"], "dip", 1, 0, [], "none", 0, "1980: a 0.89 MHz 6809E, 4 KB to start, MC6847 color video and a cartridge slot."),
  board("b-zx80", "Sunclare ZX80", 1980, "z80", ["z80"], "dip", 1, 0, [], "none", 0, "1980: a 3.25 MHz Z80 and 1 KB behind a touch keyboard, the first computer sold built for under 100 pounds."),
  board("b-zx81", "Sunclare ZX81", 1981, "z80", ["z80"], "dip", 1, 0, [], "none", 0, "1981: the ZX80 cut to four chips, 1 KB, with a 16 KB pack on the back."),
  board("b-ti994a", "Taxes Instruments TI-99/4A", 1981, "tms9900", ["tms9900"], "dip", 1, 0, [], "none", 0, "1981: the TI-99/4 with a real keyboard and the TMS9918A video chip, 16 KB."),
  board("b-bbcb", "Oaken Broadcast Micro B", 1981, "6502", ["6502"], "dip", 1, 0, [], "none", 0, "1981: a 2 MHz 6502A, 32 KB, a network port and a Tube port for a second processor; made for a TV series."),
  board("b-osborne", "Osbird 1", 1981, "z80", ["z80"], "dip", 1, 0, [], "none", 0, "1981: a 4 MHz Z80 and 64 KB in a 24-pound case with a 5-inch screen and two floppy drives, $1,795."),
  board("b-pc9801", "Nexec PC-9801", 1982, "8086", ["8086"], "dip", 4, 0, [], "none", 0, "1982: a 5 MHz 8086 with sharp graphics for Japanese text; Japan's best-selling PC for fifteen years."),
  board("b-zxspectrum", "Sunclare ZX Spectrum", 1982, "z80", ["z80"], "dip", 1, 0, [], "none", 0, "1982: a 3.5 MHz Z80A, 16 or 48 KB, eight colors at 256 by 192 and rubber keys."),
  board("b-800xl", "Atomari 800XL", 1983, "6502", ["6502"], "dip", 1, 0, [], "none", 0, "1983: a 1.79 MHz 6502C, 64 KB and BASIC built in, in a slim case."),
  board("b-lisa", "Orchard Lisa", 1983, "68000", ["68000"], "dip", 2, 0, [], "none", 0, "1983: a 5 MHz 68000, 1 MB, a 12-inch screen and a mouse; $9,995, and few sold."),
  board("b-portable", "Compass Portable", 1983, "8088", ["8088"], "dip", 2, 0, [], "none", 0, "1983: the first PC clone that ran every Inland PC program, a 28-pound case with a 9-inch green screen."),
  board("b-tandy1000", "Radio Shed 1000", 1984, "8088", ["8088"], "dip", 4, 0, [], "none", 0, "1984: a 4.77 MHz 8088, 128 KB, sixteen-color graphics and three-voice sound, copied from the PCjr."),
  board("b-pcjr", "Inland PCjr", 1984, "8088", ["8088"], "dip", 1, 0, [], "none", 0, "1984: an 8088 with cartridge slots, sixteen colors and three-voice sound; a famous flop."),
  board("b-cpc464", "Hamstrad CPC 464", 1984, "z80", ["z80"], "dip", 1, 0, [], "none", 0, "1984: a 4 MHz Z80A, 64 KB and a cassette deck built in, sold with its own monitor."),
  board("b-c128", "Commodious 128", 1985, "8502", ["8502"], "dip", 1, 0, [], "none", 0, "1985: a 2 MHz 8502 and a Z80 for CP/M, 128 KB, 80-column text and a Commodious 64 mode."),
  board("b-turbopc", "Dellwood Turbo PC", 1985, "8088", ["8088"], "dip", 4, 0, [], "none", 0, "1985: an 8 MHz turbo 8088 clone with 640 KB, sold by mail order for $795; the maker's first computer."),
  board("b-iigs", "Orchard IIGS", 1986, "65c816", ["65c816"], "dip", 1, 0, [], "none", 0, "1986: a 2.8 MHz 65C816, 256 KB, 4,096 colors and a 32-voice Unsoniq sound chip; runs Orchard II programs."),
  board("b-macplus", "Orchard Macintosh Plus", 1986, "68000", ["68000"], "simm30", 4, 0, [], "none", 0, "1986: 1 MB on four SIMM slots (4 MB at most), an 800 KB floppy and the first Mac SCSI port."),
  board("b-1040st", "Atomari 1040ST", 1986, "68000", ["68000"], "dip", 2, 0, [], "none", 0, "1986: an 8 MHz 68000 and 1 MB, the drive and supply built in; the first computer under $1,000 with 1 MB."),
  board("b-pc1512", "Hamstrad PC1512", 1986, "8086", ["8086"], "dip", 4, 0, [], "none", 0, "1986: an 8 MHz 8086 with 512 KB, a mouse and a monitor that held the supply, for 499 pounds."),
  board("b-neat", "Chips & Dips NEAT board", 1986, "286", ["286"], "dip", 4, 0, [], "isa16", 0, "1986: the whole AT in a handful of chips (CS8221), so clone 286 boards got cheap and fast."),
  board("b-a500", "Commodious Amiga 500", 1987, "68000", ["68000"], "dip", 1, 0, [], "none", 0, "1987: a 7.09 MHz 68000, 512 KB and a trapdoor for 512 KB more; the best-selling Amiga."),
  board("b-mac2", "Orchard Macintosh II", 1987, "68020", ["68020"], "simm30", 8, 0, [], "none", 0, "1987: a 16 MHz 68020, a 68881 math chip and six NuBus slots; the first color Mac."),
  board("b-ps2m50", "Inland PS/2 Model 50", 1987, "286", ["286"], "simm30", 2, 0, [], "none", 0, "1987: a 10 MHz 286, 1 MB, VGA on the board and four Micro Channel slots."),
  // The 1978 Chipwright 8086 had no board until the 1982 PC-9801. The first
  // 8086 board to ship was this S-100 CPU card (November 1979). Its maker,
  // Seattle Computer Products, has no approved parody yet, so the part is
  // named by its real model number until Andrew picks one.
  board("b-scp200b", "200B 8086 S-100 CPU board", 1979, "8086", ["8086"], "dip", 4, 0, [], "s100", 0, "1979: the first 8086 board to ship, an S-100 CPU card at 4 or 8 MHz that ran in 8- or 16-bit bus mode, on sale from November 1979."),
  board("b-a310", "Oaken Archimedes A310", 1987, "arm2", ["arm2"], "dip", 1, 0, [], "none", 0, "1987: an 8 MHz ARM2, 1 MB (4 MB with an upgrade board) and 256 colors; the first home computer on an ARM chip."),
  board("b-4dx2", "Getaway 4DX2-66V board", 1992, "486", ["486"], "simm30", 8, 0, [], "vlb", 0, "1992: a 66 MHz 486DX2 with VL-Bus graphics, sold by mail in a cow-spotted box."),
  board("b-420tx", "Chipwright 420TX board", 1992, "486", ["486"], "simm30", 8, 0, [], "pci", 0, "1992: the first PCI chipset, for 486 boards, with ISA slots beside the new ones."),
  board("b-a1200", "Commodious Amiga 1200", 1992, "68ec020", ["68020", "68030", "68040"], "dip", 2, 0, [], "none", 0, "1992: a 14 MHz 68EC020, 2 MB Chip RAM and AGA graphics with 256 colors; a trapdoor takes Fast RAM and faster CPU cards, 10 MB in all on a plain card."),
  board("b-pm6100", "Orchard Power Macintosh 6100", 1994, "ppc601", ["ppc601"], "simm72", 2, 0, [], "none", 0, "1994: a 60 MHz PowerPC 601, 8 MB and two 72-pin slots; the Mac moves to PowerPC."),
  board("b-imac", "Orchard iMac", 1998, "ppc750", ["ppc750"], "sdram", 2, 66, [], "none", 0, "1998: a 233 MHz PowerPC 750, 32 MB, a 15-inch screen and USB only, no floppy, in Bondi Blue."),
  board("b-bp6", "Bitty BP6 board", 1999, "s370", ["p2"], "sdram", 3, 100, ["oc"], "agp-3.3", 0, "1999: two Socket 370 sockets on a 440BX board, for a cheap dual-CPU PC."),
  board("b-850", "Chipwright 850 board", 2001, "s478", ["p4-400"], "rdram", 4, 800, [], "agp-1.5", 0, "2001: dual-channel RDRAM for the P4, on four RIMM slots."),
  // RAM and chipset pass (Dec 8, 2026): boards that close a socket or era
  // gap, the LGA1200 socket, and three 68k workstations for the bench.
  board("b-815e", "Chipwright 815E board", 2000, "s370", ["p3"], "sdram", 3, 133, [], "agp-1.5", 0, "2000: Socket 370 for one P-III chip, PC133 memory and 4x AGP.", { chipset: "815E", tier: "mainstream" }),
  board("b-pro133a", "Viable Chips Pro133A board", 2000, "s370", ["p2", "p3"], "sdram", 3, 133, ["oc"], "agp-1.5", 0, "2000: a single Socket 370 with PC133 and 4x AGP, for the 300A and the P-III.", { chipset: "Apollo Pro133A", tier: "mainstream" }),
  board("b-nf3gb", "Raster nFuse3 250Gb board", 2004, "s754", ["k8"], "ddr", 3, 400, ["oc"], "agp-1.5", 0, "2004: Socket 754 with gigabit networking on the chipset and AGP 8x.", { chipset: "nForce3 250Gb", tier: "mainstream" }),
  board("b-p45", "Chipwright P45 board", 2008, "lga775", ["c2", "c2-45"], "ddr2", 4, 1066, ["oc"], "pcie", 2, "2008: DDR2 and PCI Express 2.0 graphics for the 45 nm chips, at a mainstream price.", { chipset: "P45", tier: "mainstream" }),
  board("b-790fx-am3", "Alder 790FX AM3 board", 2009, "am3", ["ph2-am3"], "ddr3", 4, 1600, ["oc"], "pcie", 2, "2009: the 790FX chipset on the new AM3 socket, with DDR3 for the AM3 chips.", { chipset: "790FX", tier: "enthusiast" }),
  board("b-h55", "Chipwright H55 board", 2010, "lga1156", ["lynnfield"], "ddr3", 4, 1333, ["lock"], "pcie", 2, "2010: LGA1156 with no overclocking and memory at rated speed.", { chipset: "H55", tier: "entry" }),
  board("b-b460", "Chipwright B460 board", 2020, "lga1200", ["cml"], "ddr4", 4, 2933, ["lock"], "pcie", 3, "2020: LGA1200 on a budget: no overclocking, memory held to the CPU's rating.", { chipset: "B460", tier: "entry" }),
  board("b-z490", "Chipwright Z490 board", 2020, "lga1200", ["cml", "rkl"], "ddr4", 4, 4800, ["oc"], "pcie", 3, "2020: the new LGA1200 socket for the ten-core 10900K, with overclocking.", { chipset: "Z490", tier: "enthusiast" }),
  board("b-b560", "Chipwright B560 board", 2021, "lga1200", ["cml", "rkl"], "ddr4", 4, 4400, [], "pcie", 4, "2021: memory may run past rated speed on a B board for the first time; the CPU stays locked.", { chipset: "B560", tier: "mainstream" }),
  board("b-z590", "Chipwright Z590 board", 2021, "lga1200", ["cml", "rkl"], "ddr4", 4, 5000, ["oc"], "pcie", 4, "2021: PCI Express 4.0 from the CPU with the 11000-series chips.", { chipset: "Z590", tier: "enthusiast" }),
  board("b-x870e", "Alder X870E board", 2024, "am5", ["zen4", "zen5"], "ddr5", 4, 8000, ["oc"], "pcie", 5, "2024: USB4 on every board and faster DDR5 for the 9000-series chips.", { chipset: "X870E", tier: "enthusiast" }),
  board("b-a2000", "Commodious Amiga 2000", 1987, "68000", ["68000"], "dip", 4, 0, [], "none", 0, "1987: a 7.16 MHz 68000 and 1 MB in a big desktop case with Zorro II card slots; 9 MB at most with Fast RAM cards."),
  board("b-a4000", "Commodious Amiga 4000", 1992, "68040", ["68040"], "simm72", 4, 0, [], "none", 0, "1992: a 25 MHz 68040, 2 MB of Chip RAM, AGA graphics and four 72-pin SIMM slots for up to 16 MB of Fast RAM."),
  board("b-nextcube", "Sequel Cube", 1990, "68040", ["68040"], "simm30", 16, 0, [], "none", 0, "1990: a 25 MHz 68040, 8 MB to start and sixteen 30-pin SIMM slots for up to 64 MB, in a one-foot magnesium cube."),
];

// The real chipset of the boards whose name doesn't say it (catalog only).
// Chipset backfill (Dec 8 job, done Dec 10, 2026): the real chipset code of
// every standalone motherboard (D-12: real codes, see docs/hardware/chipset-backfill-2026-12-08.md).
// Standalone boards with no verifiable chipset code are listed in NO_NAMED_CHIPSET and left blank.
const CHIPSET = {
  "b-be6": "440BX", "b-bp6": "440BX", "b-kt7": "KT133", "b-915btx": "915G", "b-x58c": "X58", "b-zenith": "X399",
  "b-neat": "CS8221 NEAT", "b-420tx": "420TX", "b-430lx": "430LX", "b-nxvl": "NxVL", "b-430nx": "430NX",
  "b-430fx": "430FX", "b-440fx": "440FX", "b-430tx": "430TX", "b-440lx": "440LX", "b-mvp3": "Apollo MVP3",
  "b-440bx": "440BX", "b-amd750": "AMD-750", "b-820": "820", "b-845": "845", "b-850": "850",
  "b-kt266a": "Apollo KT266A", "b-8rda": "nForce2", "b-875p": "875P", "b-ic7": "875P", "b-k8t800": "K8T800",
  "b-nf3": "nForce3 Ultra", "b-nf4": "nForce4", "b-lanparty": "nForce4 SLI", "b-945p": "945P", "b-p965": "P965",
  "b-p35": "P35", "b-790fx": "790FX", "b-x48": "X48", "b-x58": "X58", "b-p55": "P55", "b-890fx": "890FX",
  "b-p67": "P67", "b-h67": "H67", "b-z68": "Z68", "b-990fx": "990FX", "b-z77": "Z77", "b-z87": "Z87",
  "b-h87": "H87", "b-z97": "Z97", "b-z170": "Z170", "b-z170i": "Z170", "b-b150": "B150", "b-z270": "Z270",
  "b-a320": "A320", "b-b350": "B350", "b-x370": "X370", "b-x399": "X399", "b-z370": "Z370", "b-b360": "B360",
  "b-z390": "Z390", "b-b450": "B450", "b-x470": "X470", "b-x570": "X570", "b-b550": "B550", "b-b550i": "B550",
  "b-z690": "Z690", "b-z690d4": "Z690", "b-b660": "B660", "b-h610": "H610", "b-z790": "Z790", "b-z790i": "Z790",
  "b-x670e": "X670E", "b-b650": "B650", "b-a620": "A620", "b-z890": "Z890",
};
// Standalone boards whose real chipset could not be pinned to one code (flagged, no guess).
export const NO_NAMED_CHIPSET = ["b-5160", "b-at", "b-deskpro", "b-deskpro386s", "b-deskpro486", "b-vlb", "b-4dx2"];
for (const b of BENCH_BOARDS) if (CHIPSET[b.id]) b.chipset = CHIPSET[b.id];

// Drive connections, for the drive stage: fastest IDE mode (MB/s, 0 for none;
// 16 is PIO mode 4), SATA generation (1 = 1.5 Gbit/s, 2 = 3, 3 = 6) and M.2
// PCI Express generation. Drives run at the slower of drive and port.
const DRIVES = {
  "b-vlb": [16, 0, 0], "b-430lx": [16, 0, 0], "b-nxvl": [16, 0, 0], "b-430fx": [16, 0, 0], "b-440fx": [16, 0, 0],
  "b-430tx": [33, 0, 0], "b-440lx": [33, 0, 0], "b-mvp3": [66, 0, 0], "b-440bx": [33, 0, 0], "b-be6": [66, 0, 0],
  "b-amd750": [66, 0, 0], "b-kt7": [100, 0, 0], "b-845": [100, 0, 0], "b-kt266a": [100, 0, 0], "b-8rda": [133, 0, 0],
  "b-875p": [100, 1, 0], "b-ic7": [100, 1, 0], "b-nf3": [133, 1, 0], "b-nf4": [133, 2, 0], "b-lanparty": [133, 2, 0],
  "b-915btx": [100, 1, 0], "b-x58c": [133, 2, 0], "b-z170i": [0, 3, 3], "b-zenith": [0, 3, 3], "b-b550i": [0, 3, 4], "b-z790i": [0, 3, 4],
  "b-945p": [100, 2, 0], "b-p965": [133, 2, 0], "b-p35": [133, 2, 0], "b-790fx": [133, 2, 0], "b-x48": [133, 2, 0],
  "b-x58": [133, 2, 0], "b-p55": [133, 2, 0], "b-890fx": [133, 3, 0], "b-p67": [0, 3, 0], "b-h67": [0, 3, 0],
  "b-z68": [0, 3, 0], "b-990fx": [133, 3, 0], "b-z77": [0, 3, 0], "b-z87": [0, 3, 0], "b-h87": [0, 3, 0],
  "b-z97": [0, 3, 2], "b-z170": [0, 3, 3], "b-b150": [0, 3, 3], "b-z270": [0, 3, 3], "b-a320": [0, 3, 3],
  "b-b350": [0, 3, 3], "b-x370": [0, 3, 3], "b-x399": [0, 3, 3], "b-z370": [0, 3, 3], "b-b360": [0, 3, 3],
  "b-z390": [0, 3, 3], "b-b450": [0, 3, 3], "b-x470": [0, 3, 3], "b-x570": [0, 3, 4], "b-b550": [0, 3, 4],
  "b-z690": [0, 3, 4], "b-z690d4": [0, 3, 4], "b-b660": [0, 3, 4], "b-h610": [0, 3, 4], "b-z790": [0, 3, 4],
  "b-x670e": [0, 3, 5], "b-b650": [0, 3, 4], "b-a620": [0, 3, 4], "b-z890": [0, 3, 5],
  "b-430nx": [16, 0, 0], "b-820": [66, 0, 0],
  "b-4dx2": [16, 0, 0], "b-420tx": [16, 0, 0], "b-bp6": [66, 0, 0], "b-850": [100, 0, 0], "b-imac": [33, 0, 0],
  "b-815e": [100, 0, 0], "b-pro133a": [66, 0, 0], "b-nf3gb": [133, 1, 0], "b-p45": [133, 2, 0], "b-790fx-am3": [133, 2, 0], "b-h55": [133, 2, 0],
  "b-b460": [0, 3, 3], "b-z490": [0, 3, 3], "b-b560": [0, 3, 4], "b-z590": [0, 3, 4], "b-x870e": [0, 3, 5],
};
for (const b of BENCH_BOARDS) {
  const [ide, sata, m2] = DRIVES[b.id] || [0, 0, 0];
  Object.assign(b, { ide, sata, m2 });
}

export const BENCH_CPUS = [
  cpu("c-8080", "Chipwright 8080", 1974, "cpu-8080", "8080", "8080", 0.74, 0.016, null, false, 0, "1974: 8-bit, 2 MHz."),
  cpu("c-6502", "Moth Tech 6502", 1975, "cpu-6502", "6502", "6502", 0.81, 0.016, null, false, 0, "1975: 8-bit, about 1 MHz, sold for $25 when rivals cost $150 or more."),
  cpu("c-z80", "Zylar Z80", 1976, "cpu-z80", "z80", "z80", 0.87, 0.016, null, false, 0, "1976: 8-bit, runs 8080 programs, 2.5 MHz at launch."),
  cpu("c-8088", "Chipwright 8088", 1979, "cpu-8088", "8088", "8088", 0.76, 0.064, null, false, 0, "1979: a 16-bit chip on an 8-bit bus; the Inland PC ran it at 4.77 MHz."),
  cpu("c-286", "Chipwright 286", 1982, "cpu-286", "286", "286", 1.07, 0.512, null, false, 0, "1982: 16-bit, protected mode, 6 to 12 MHz."),
  cpu("c-386", "Chipwright 386", 1985, "cpu-386", "386", "386", 1.5, 2, null, false, 0, "1985: 32-bit, 12 MHz at launch; the first 386 PCs ran it at 16 MHz."),
  cpu("c-486", "Chipwright 486", 1989, "cpu-486", "486", "486", 2.6, 4, null, false, 0, "1989: cache and floating point on the chip, 25 MHz at launch."),
  cpu("c-am386", "Alder 386DX-40", 1991, "cpu-am386", "386", "386", 2.2, 4, null, false, 0, "1991: a 386 at 40 MHz, faster than any Chipwright 386."),
  cpu("c-cx486dlc", "Cyclix 486DLC", 1992, "cpu-cx486dlc", "386", "386", 2.3, 4, null, false, 0, "1992: 486 instructions on a chip that drops into a 386 board."),
  cpu("c-am486", "Alder 486DX2-66", 1993, "cpu-am486", "486", "486", 3, 8, null, false, 0, "1993: a 486 doubling its 33 MHz bus to 66 MHz inside."),
  cpu("c-586", "Chipwright 586", 1993, "cpu-pentium", "socket4", "p5", 3.4, 8, null, false, 0, "1993: superscalar, 60 MHz, about 3.1 million transistors."),
  cpu("c-nx586", "NexGenesis Nx586", 1994, "cpu-nx586", "nx586", "nx586", 3.3, 8, null, false, 0, "1994: a 586 rival that fit no other maker's board."),
  cpu("c-cx5x86", "Cyclix 5x86-100", 1995, "cpu-cx5x86", "486", "486", 3.4, 8, null, false, 0, "1995: close to a 586, on a 486 board."),
  cpu("c-586pro", "Chipwright 586 Pro", 1995, "cpu-586pro", "socket8", "p6", 4, 16, null, false, 0, "1995: out-of-order, with its cache in the same package."),
  cpu("c-k5", "Alder K5 PR100", 1996, "cpu-k5", "socket7", "s7-single", 3.7, 16, null, false, 0, "1996: Alder's own design, rated against a 100 MHz 586."),
  cpu("c-6x86", "Cyclix 6x86 PR166+", 1996, "cpu-6x86", "socket7", "s7-single", 3.9, 16, null, false, 0, "1996: runs at 133 MHz, rated against a 166 MHz 586."),
  cpu("c-586mmx", "Chipwright 586 MMX", 1997, "cpu-586mmx", "socket7", "s7-split", 4, 16, null, false, 0, "1997: 57 new instructions for media, and a split core voltage."),
  cpu("c-k6", "Alder K6-200", 1997, "cpu-k6", "socket7", "s7-split", 4.1, 16, null, false, 0, "1997: 200 MHz, MMX, on Socket 7."),
  cpu("c-6x86mx", "Cyclix 6x86MX PR233", 1997, "cpu-6x86mx", "socket7", "s7-split", 4.2, 32, null, false, 0, "1997: MMX and a bigger cache."),
  cpu("c-c6", "Minotaur C6-200", 1997, "cpu-c6", "socket7", "s7-single", 3.9, 16, null, false, 0, "1997: a small, cheap Socket 7 chip with one core voltage."),
  cpu("c-p2", "Chipwright P-II 300", 1997, "cpu-p2", "slot1", "p2", 4.5, 32, null, false, 0, "1997: a cartridge for Slot 1, 300 MHz."),
  cpu("c-300a", "Chipwright 300A", 1998, "cpu-300a", ["slot1", "s370"], "p2", 4.6, 32, null, true, 0, "1998: the budget chip famous for running at 450 MHz."),
  cpu("c-k62", "Alder K6-2 300", 1998, "cpu-k62", "socket7", "k62", 4.4, 32, null, false, 0, "1998: 3DNow instructions for 3D math and a 100 MHz bus."),
  cpu("c-mii", "Cyclix MII-300", 1998, "cpu-mii", "socket7", "s7-split", 4.4, 32, null, false, 0, "1998: the last chip Cyclix designed."),
  cpu("c-mp6", "Riser mP6 266", 1998, "cpu-mp6", "socket7", "s7-split", 4.1, 32, null, false, 0, "1998: a Socket 7 chip that reached few PCs before the company left the market."),
  cpu("c-k7", "Alder K7 600", 1999, "cpu-k7", "slota", "k7", 5.6, 64, null, false, 0, "1999: the first chip of its kind to beat Chipwright at the top."),
  cpu("c-p3", "Chipwright P-III 500", 1999, "cpu-p3", "slot1", "p3", 5.4, 64, null, false, 0, "1999: 500 MHz, a 100 MHz bus and SSE instructions."),
  cpu("c-tbird", "Alder T-1000", 2000, "cpu-tbird", "socketa", "tbird", 6.2, 128, null, false, 0, "2000: 1 GHz on Socket A, a 100 MHz bus."),
  cpu("c-p4a", "Chipwright P4 2.0", 2001, "cpu-p4a", "s478", "p4-400", 6.2, 256, null, false, 0, "2001: 2 GHz on a 400 MHz bus."),
  cpu("c-xp", "Alder 1800+", 2001, "cpu-xp", "socketa", "xp", 6.8, 256, null, false, 0, "2001: 1.53 GHz on a 133 MHz bus, rated against a 1.8 GHz rival."),
  cpu("c-p4", "Chipwright P4 3.0C", 2003, "cpu-p4", "s478", "p4-800", 7.3, 512, null, false, 0, "2003: 3 GHz, an 800 MHz bus and two threads on one core."),
  cpu("c-p4560", "Chipwright P4 560", 2004, "cpu-p4560", "lga775", "p4-775", 7.9, 1024, null, false, 0, "2004: 3.6 GHz on the new LGA775 socket, pins in the board instead of the chip."),
  cpu("c-a64", "Alder 64", 2003, "cpu-alder64", ["s754", "s939"], "k8", 7.6, 512, { ddr: 400 }, false, 0, "2003: the first 64-bit PC chip, memory controller on the chip. It launched on Socket 754; Socket 939 followed in 2004."),
  cpu("c-x2", "Alder X2 4800+", 2005, "cpu-x2", "s939", "k8x2", 9.2, 1024, { ddr: 400 }, false, 0, "2005: two cores, 2.4 GHz."),
  cpu("c-dual", "Chipwright Dual", 2005, "cpu-dual", "lga775", "pd", 8.8, 1024, null, false, 0, "2005: two cores in one package, 2.8 GHz."),
  cpu("c-e6600", "Chipwright E6600", 2006, "cpu-e6600", "lga775", "c2", 10.5, 1024, null, false, 0, "2006: two cores, 2.4 GHz, far more done per clock."),
  cpu("c-q6600", "Chipwright Q6600", 2007, "cpu-q6600", "lga775", "c2", 12.6, 2048, null, false, 0, "2007: four cores at 2.4 GHz."),
  cpu("c-phenom", "Alder X4 9600", 2007, "cpu-phenom", "am2", "phenom", 11.8, 2048, { ddr2: 1066 }, false, 2, "2007: four cores on one die."),
  cpu("c-q9650", "Chipwright Q9650", 2008, "cpu-q9650", "lga775", "c2-45", 14, 4096, null, false, 0, "2008: four 45 nm cores at 3 GHz."),
  cpu("c-i7920", "Chipwright i7-920", 2008, "cpu-i7920", "lga1366", "nehalem", 15, 3072, { ddr3: 1066 }, false, 2, "2008: four cores, eight threads, memory controller on the chip."),
  cpu("c-ph2", "Alder X4 940", 2009, "cpu-ph2", "am2", "ph2", 14.5, 4096, { ddr2: 1066 }, true, 2, "2009: four cores at 3 GHz; an AM2+ chip only."),
  cpu("c-i7860", "Chipwright i7-860", 2009, "cpu-i7860", "lga1156", "lynnfield", 15.5, 4096, { ddr3: 1333 }, false, 2, "2009: PCI Express on the chip itself."),
  cpu("c-ph2-955", "Alder X4 955", 2009, "cpu-ph2-955", "am3", "ph2-am3", 15, 4096, { ddr2: 1066, ddr3: 1333 }, true, 2, "2009: four cores at 3.2 GHz, unlocked; the first of its line on the AM3 socket, with DDR3."),
  cpu("c-1100t", "Alder X6 1100T", 2010, "cpu-1100t", ["am3", "am2"], "ph2-am3", 16, 4096, { ddr2: 1066, ddr3: 1333 }, true, 2, "2010: six cores; fits AM2+ and AM3 boards, with DDR2 or DDR3."),
  cpu("c-2600k", "Chipwright i7-2600K", 2011, "cpu-2600k", "lga1155", "snb", 17, 8192, { ddr3: 1333 }, true, 2, "2011: graphics on the chip, 3.4 GHz, unlocked."),
  cpu("c-fx8150", "Alder FX-8150", 2011, "cpu-fx8150", "am3", "bulldozer", 17, 8192, { ddr3: 1866 }, true, 2, "2011: eight cores in four pairs."),
  cpu("c-3770k", "Chipwright i7-3770K", 2012, "cpu-3770k", "lga1155", "ivb", 18, 8192, { ddr3: 1600 }, true, 3, "2012: 22 nm, PCI Express 3.0 on Z77 boards."),
  cpu("c-4770k", "Chipwright i7-4770K", 2013, "cpu-4770k", "lga1150", "hsw", 19.5, 8192, { ddr3: 1600 }, true, 3, "2013: voltage regulation on the chip."),
  cpu("c-4790k", "Chipwright i7-4790K", 2014, "cpu-4790k", "lga1150", "hsw-r", 20, 8192, { ddr3: 1600 }, true, 3, "2014: 4 GHz out of the box; needs a 9-series board."),
  cpu("c-6700k", "Chipwright i7-6700K", 2015, "cpu-6700k", "lga1151", "skl", 20.5, 16384, { ddr4: 2133 }, true, 3, "2015: DDR4, 4 GHz."),
  cpu("c-7700k", "Chipwright i7-7700K", 2017, "cpu-7700k", "lga1151", "kbl", 21.5, 16384, { ddr4: 2400 }, true, 3, "2017: 4.2 GHz, the last four-core top chip."),
  cpu("c-1800x", "Alder 1800X", 2017, "cpu-1800x", "am4", "zen1", 23, 16384, { ddr4: 2667 }, true, 3, "2017: eight cores, sixteen threads, back in the race."),
  cpu("c-1950x", "Alder 1950X", 2017, "cpu-1950x", "tr4", "zen1-tr", 28, 32768, { ddr4: 2667 }, true, 3, "2017: sixteen cores on a desktop."),
  cpu("c-8700k", "Chipwright i7-8700K", 2017, "cpu-8700k", "lga1151v2", "cfl", 23, 16384, { ddr4: 2666 }, true, 3, "2017: six cores, the first six-core chip of its line."),
  cpu("c-2700x", "Alder 2700X", 2018, "cpu-2700x", "am4", "zen+", 24, 16384, { ddr4: 2933 }, true, 3, "2018: eight cores at 12 nm, clocked higher."),
  cpu("c-2990wx", "Alder 2990WX", 2018, "cpu-2990wx", "tr4", "zen+-tr", 31, 65536, { ddr4: 2933 }, true, 3, "2018: 32 cores on a desktop board."),
  cpu("c-9900k", "Chipwright i9-9900K", 2018, "cpu-9900k", "lga1151v2", "cfl-r", 25, 16384, { ddr4: 2666 }, true, 3, "2018: eight cores, up to 5 GHz."),
  cpu("c-3950x", "Alder 3950X", 2019, "cpu-3950x", "am4", "zen2", 30, 32768, { ddr4: 3200 }, true, 4, "2019: sixteen cores on AM4, made from small chiplets."),
  cpu("c-5950x", "Alder 5950X", 2020, "cpu-5950x", "am4", "zen3", 32, 32768, { ddr4: 3200 }, true, 4, "2020: sixteen cores, eight to each shared cache."),
  cpu("c-12900k", "Chipwright i9-12900K", 2021, "cpu-12900k", "lga1700", "adl", 33, 32768, { ddr4: 3200, ddr5: 4800 }, true, 5, "2021: big and small cores together, DDR4 or DDR5."),
  cpu("c-7950x", "Alder 7950X", 2022, "cpu-7950x", "am5", "zen4", 35, 32768, { ddr5: 5200 }, true, 5, "2022: sixteen cores, up to 5.7 GHz, on AM5."),
  cpu("c-13900k", "Chipwright i9-13900K", 2022, "cpu-13900k", "lga1700", "rpl", 35, 32768, { ddr4: 3200, ddr5: 5600 }, true, 5, "2022: 24 cores, up to 5.8 GHz."),
  cpu("c-14900k", "Chipwright i9-14900K", 2023, "cpu-14900k", "lga1700", "rpl-r", 36, 32768, { ddr4: 3200, ddr5: 5600 }, true, 5, "2023: 24 cores, up to 6 GHz."),
  cpu("c-9950x", "Alder 9950X", 2024, "cpu-9950x", "am5", "zen5", 38, 65536, { ddr5: 5600 }, true, 5, "2024: sixteen cores, wider cores than the 7950X."),
  cpu("c-285k", "Chipwright Ultra 9 285K", 2024, "cpu-285k", "lga1851", "arl", 37, 65536, { ddr5: 6400 }, true, 5, "2024: 24 cores and no second thread on any of them."),
  cpu("c-6800", "Rotorola 6800", 1974, "cpu-6800", "6800", "6800", 0.72, 0.016, null, false, 0, "1974: 8-bit, 1 MHz, in the Altair 680 and SWTPC 6800."),
  cpu("c-tms9900", "Taxes Instruments TMS9900", 1976, "cpu-tms9900", "tms9900", "tms9900", 0.85, 0.016, null, false, 0, "1976: one of the first one-chip 16-bit CPUs, 3 MHz."),
  cpu("c-8086", "Chipwright 8086", 1978, "cpu-8086", "8086", "8086", 0.82, 0.064, null, false, 0, "1978: the full 16-bit bus the 8088 cut to eight; 5 to 10 MHz."),
  cpu("c-68000", "Rotorola 68000", 1979, "cpu-68000", "68000", "68000", 1.0, 0.128, null, false, 0, "1979: 32-bit inside, 16-bit outside, 8 MHz at launch, about 68,000 transistors."),
  cpu("c-6510", "Moth Tech 6510", 1982, "cpu-6510", "6510", "6510", 0.82, 0.064, null, false, 0, "1982: a 6502 with an I/O port on the chip, 1 MHz, for the Commodious 64."),
  cpu("c-v20", "Nexec V20", 1982, "cpu-v20", "8088", "8088", 0.84, 0.064, null, false, 0, "1982: drops into an 8088 socket, faster on each clock, and runs 8080 code too."),
  cpu("c-386sx", "Chipwright 386SX", 1988, "cpu-386sx", "386sx", "386sx", 1.35, 1, null, false, 0, "1988: a 32-bit 386 on a 16-bit bus, 16 MHz, for cheaper boards."),
  cpu("c-486sx", "Chipwright 486SX", 1991, "cpu-486sx", "486", "486", 2.3, 4, null, false, 0, "1991: a 486 with its floating point switched off, 20 MHz, $258."),
  cpu("c-p54c", "Chipwright 586 100", 1994, "cpu-p54c", ["socket5", "socket7"], "s7-single", 3.6, 8, null, false, 0, "1994: the 3.3 V 586 at 100 MHz on a 0.6 micron process, for Socket 5 and 7."),
  // Added from the second hardware audit (P1), and the chips its new computers need.
  cpu("c-6809", "Rotorola 6809", 1978, "cpu-6809", "6809", "6809", 0.86, 0.016, null, false, 0, "1978: 8-bit with 16-bit sums, 1 to 2 MHz, in the Color Computer and many arcade games."),
  cpu("c-68020", "Rotorola 68020", 1984, "cpu-68020", ["68020", "68ec020"], "68020", 1.45, 1, null, false, 0, "1984: the 68000 made fully 32-bit, with a 256-byte cache, 16 to 33 MHz."),
  cpu("c-65c816", "Mesa Design 65C816", 1984, "cpu-65c816", "65c816", "65c816", 0.95, 0.256, null, false, 0, "1984: a 16-bit 6502 with 24-bit addresses; 2.8 MHz in the Orchard IIGS."),
  cpu("c-8502", "Moth Tech 8502", 1985, "cpu-8502", "8502", "8502", 0.9, 0.128, null, false, 0, "1985: a 6510 that runs at 2 MHz, for the Commodious 128."),
  cpu("c-arm2", "Oaken ARM2", 1986, "cpu-arm2", "arm2", "arm2", 1.4, 1, null, false, 0, "1986: 8 MHz, about 30,000 transistors and 4 MIPS; the first ARM chip in a computer you could buy."),
  cpu("c-68030", "Rotorola 68030", 1987, "cpu-68030", "68ec020", "68030", 1.9, 4, null, false, 0, "1987: a memory manager on the chip, 16 to 50 MHz; fits the Amiga 1200 on a trapdoor CPU card."),
  cpu("c-68040", "Rotorola 68040", 1990, "cpu-68040", ["68ec020", "68040"], "68040", 2.6, 8, null, false, 0, "1990: floating point and 8 KB of cache on the chip, 25 to 40 MHz; the Amiga 4000 and the Sequel Cube, or the Amiga 1200 on a CPU card."),
  cpu("c-486dx2", "Chipwright 486DX2-66", 1992, "cpu-486dx2", "486", "486", 3, 8, null, false, 0, "1992: a 486 doubling its 33 MHz bus to 66 MHz inside, 1.2 million transistors."),
  cpu("c-ppc601", "Rotorola PowerPC 601", 1993, "cpu-ppc601", "ppc601", "ppc601", 3.3, 8, null, false, 0, "1993: the first PowerPC, 50 to 80 MHz, 2.8 million transistors."),
  cpu("c-am5x86", "Alder 5x86-133", 1995, "cpu-am5x86", "486", "486", 3.3, 8, null, false, 0, "1995: a 486 at 133 MHz, rated against a 75 MHz 586, for old 486 boards."),
  cpu("c-ppc750", "Rotorola PowerPC 750", 1997, "cpu-ppc750", "ppc750", "ppc750", 5, 32, null, false, 0, "1997: the G3, 233 to 300 MHz at launch, with a fast back-side cache."),
  cpu("c-p3-1000", "Chipwright P-III 1000", 2000, "cpu-p3-1000", ["slot1", "s370"], "p3", 6.1, 128, null, false, 0, "2000: 1 GHz with 256 KB of full-speed cache on the chip, as a Slot 1 cartridge or a Socket 370 chip; the first Chipwright chip at 1 GHz."),
  // LGA1200 (RAM and chipset pass, Dec 8, 2026).
  cpu("c-10900k", "Chipwright i9-10900K", 2020, "cpu-10900k", "lga1200", "cml", 27, 32768, { ddr4: 2933 }, true, 3, "2020: ten cores and twenty threads, up to 5.3 GHz, on the new LGA1200 socket."),
  cpu("c-11900k", "Chipwright i9-11900K", 2021, "cpu-11900k", "lga1200", "rkl", 28, 32768, { ddr4: 3200 }, true, 4, "2021: eight newer, wider cores up to 5.3 GHz, and PCI Express 4.0."),
];

export const BENCH_STICKS = [
  stick("m-4116", "16 KB of 4116 chips", 1977, "mem-4116", "dip", 0.016, 0, "1977: eight 16 Kbit chips make one 16 KB bank."),
  stick("m-4164", "64 KB of 4164 chips", 1980, "mem-4164", "dip", 0.064, 0, "1980: 64 Kbit chips on a single 5 V supply, one 64 KB bank; volume shipments began in 1980."),
  stick("m-41256", "256 KB of 41256 chips", 1984, "mem-41256", "dip", 0.256, 0, "1984: 256 Kbit chips, one 256 KB bank."),
  stick("m-simm1", "1 MB 30-pin SIMM", 1988, "mem-simm", "simm30", 1, 0, "1988: memory chips on a small card, 8 bits wide."),
  stick("m-simm4", "4 MB 30-pin SIMM", 1991, "mem-simm4", "simm30", 4, 0, "1991: the same card with denser chips."),
  stick("m-simm72", "8 MB 72-pin SIMM", 1993, "mem-simm72", "simm72", 8, 0, "1993: 32 bits wide, so a 586 needs them in pairs."),
  stick("m-edo", "16 MB EDO SIMM", 1995, "mem-edo", "simm72", 16, 0, "1995: extended data out, a little faster on each read."),
  stick("m-pc66", "32 MB PC66 DIMM", 1997, "mem-pc66", "sdram", 32, 66, "1997: synchronous memory on a 168-pin DIMM."),
  stick("m-pc100", "64 MB PC100 DIMM", 1998, "mem-pc100", "sdram", 64, 100, "1998: SDRAM for the 100 MHz bus."),
  stick("m-pc133", "128 MB PC133 DIMM", 1999, "mem-pc133", "sdram", 128, 133, "1999: SDRAM at 133 MHz."),
  stick("m-ddr266", "256 MB DDR-266", 2000, "mem-ddr", "ddr", 256, 266, "2000: data on both edges of the clock."),
  stick("m-ddr400", "512 MB DDR-400", 2003, "mem-ddr400", "ddr", 512, 400, "2003: PC3200, DDR's fastest standard speed."),
  stick("m-ddr2-667", "512 MB DDR2-667", 2005, "mem-ddr2-667", "ddr2", 512, 667, "2005: PC2-5300."),
  stick("m-ddr2", "1 GB DDR2-800", 2006, "mem-ddr2-800", "ddr2", 1024, 800, "2006: PC2-6400."),
  stick("m-ddr2-1066", "2 GB DDR2-1066", 2007, "mem-ddr2-1066", "ddr2", 2048, 1066, "2007: PC2-8500."),
  stick("m-ddr3a", "2 GB DDR3-1333", 2007, "mem-ddr3-1333", "ddr3", 2048, 1333, "2007: PC3-10600."),
  stick("m-ddr3b", "8 GB DDR3-1600", 2012, "mem-ddr3-1600", "ddr3", 8192, 1600, "2012: PC3-12800."),
  stick("m-ddr3c", "8 GB DDR3-2133", 2013, "mem-ddr3-2133", "ddr3", 8192, 2133, "2013: a fast kit for overclocking boards."),
  stick("m-ddr4a", "8 GB DDR4-2133", 2014, "mem-ddr4", "ddr4", 8192, 2133, "2014: PC4-17000, the first DDR4 speed."),
  stick("m-ddr4-2666", "8 GB DDR4-2666", 2016, "mem-ddr4-2666", "ddr4", 8192, 2666, "2016: PC4-21300."),
  stick("m-ddr4b", "16 GB DDR4-3200", 2017, "mem-ddr4-3200", "ddr4", 16384, 3200, "2017: PC4-25600."),
  stick("m-ddr4c", "Vendetta 16 GB DDR4-3600", 2019, "mem-ddr4-3600", "ddr4", 16384, 3600, "2019: a fast kit that AM4 chips liked: one 16 GB stick at CL18 and 1.35 V, under a black low-profile heatspreader."),
  stick("m-ddr5a", "16 GB DDR5-4800", 2021, "mem-ddr5", "ddr5", 16384, 4800, "2021: two 32-bit channels on each stick; DDR5 reached the shops with the 12000-series chips."),
  stick("m-ddr5b", "32 GB DDR5-6000", 2022, "mem-ddr5-6000", "ddr5", 32768, 6000, "2022: PC5-48000."),
  stick("m-ddr5c", "32 GB DDR5-7200", 2023, "mem-ddr5-7200", "ddr5", 32768, 7200, "2023: a fast kit for boards that can run it."),
  stick("m-2102", "1 KB of 2102 chips", 1972, "mem-2102", "dip", 0.001, 0, "1972: eight 1 Kbit static chips, no refresh needed; the Altair's first memory cards used them."),
  stick("m-2107", "4 KB of 2107 chips", 1972, "mem-2107", "dip", 0.004, 0, "1972: Chipwright's 4 Kbit dynamic RAM in a 22-pin package; eight make a 4 KB bank."),
  stick("m-tms4030", "4 KB of TMS4030 chips", 1973, "mem-tms4030", "dip", 0.004, 0, "1973: Taxes Instruments' 22-pin 4 Kbit dynamic RAM, the chip on the Altair 4K card."),
  stick("m-4096", "4 KB of 4096 chips", 1973, "mem-4096", "dip", 0.004, 0, "1973: the first 16-pin 4 Kbit chip, its address sent in two halves; the Orchard II's 4 KB bank."),
  stick("m-4027", "4 KB of 4027 chips", 1976, "mem-4027", "dip", 0.004, 0, "1976: the silicon-gate successor to the 4096, same 16 pins, faster and cooler."),
  Object.assign(stick("m-4mcd", "Mighty Systems 88-4MCD 4K board", 1975, "mem-4mcd", "dip", 0.004, 0, "1975: an S-100 card of 4 KB dynamic RAM on TMS4030 chips, with its own refresh logic."), { bus: "s100" }),
  Object.assign(stick("m-16mcs", "Mighty Systems 88-16MCS 16K board", 1976, "mem-16mcs", "dip", 0.016, 0, "1976: an S-100 card of 16 KB static RAM; four of them fill the 8080's 64 KB."), { bus: "s100" }),
  // Memory that only one board took, at the sizes that board really had
  // (`only`; `maxOwn` is how many of one a board holds). The Deskpro 386,
  // the A310 and the A1200 each need more memory for their CPUs than the
  // generic banks give; these are their real upgrade parts (sources in
  // docs/hardware/board-memory-2026-12-03.md).
  Object.assign(stick("m-cpq1", "Compass 1 MB 32-bit memory board", 1986, "mem-cpq1", "dip", 1, 0, "1986: the Deskpro 386's own 32-bit board of 1 Mbit chips, 1 MB; the system board carried 1 to 2 MB."), { only: ["b-deskpro"], maxOwn: 1, icon: icon("m-cpq1") }),
  Object.assign(stick("m-cpq2", "Compass 2 MB 32-bit memory board", 1986, "mem-cpq2", "dip", 2, 0, "1986: the same board full, 2 MB, the Deskpro 386's standard top for its system memory."), { only: ["b-deskpro"], maxOwn: 1, icon: icon("m-cpq2") }),
  Object.assign(stick("m-cpq4", "Compass 4 MB 32-bit memory board", 1986, "mem-cpq4", "dip", 4, 0, "1986: the 32-bit expansion board half full; it came in 4 and 8 MB."), { only: ["b-deskpro"], maxOwn: 1, icon: icon("m-cpq4") }),
  Object.assign(stick("m-cpq8", "Compass 8 MB 32-bit memory board", 1986, "mem-cpq8", "dip", 8, 0, "1986: the 32-bit expansion board full, 8 MB; with 2 MB on the system board the Deskpro 386 tops out at 10 MB."), { only: ["b-deskpro"], maxOwn: 1, icon: icon("m-cpq8") }),
  Object.assign(stick("m-a310-1", "Archimedes 1 MB of DRAM", 1987, "mem-a310-1", "dip", 1, 0, "1987: the A310's own 1 MB (the A305 had 512 KB)."), { only: ["b-a310"], maxOwn: 1, icon: icon("m-a310-1") }),
  Object.assign(stick("m-a310-4", "Archimedes 4 MB RAM upgrade", 1990, "mem-a310-4", "dip", 4, 0, "1990: third-party boards (Simtec, CJE, AVIE) took an A310 to 4 MB, its limit; they replace the stock 1 MB."), { only: ["b-a310"], maxOwn: 1, icon: icon("m-a310-4") }),
  Object.assign(stick("m-a1200-chip", "Amiga 1200 2 MB Chip RAM", 1992, "mem-a1200-chip", "dip", 2, 0, "1992: the A1200's own 2 MB, shared with the graphics chips."), { only: ["b-a1200"], maxOwn: 1, icon: icon("m-a1200-chip") }),
  Object.assign(stick("m-a1200-fast4", "4 MB trapdoor Fast RAM card", 1993, "mem-a1200-fast4", "dip", 4, 0, "1993: Fast RAM on a card in the A1200's trapdoor, 4 MB."), { only: ["b-a1200"], maxOwn: 1, icon: icon("m-a1200-fast4") }),
  Object.assign(stick("m-a1200-fast8", "8 MB trapdoor Fast RAM card", 1993, "mem-a1200-fast8", "dip", 8, 0, "1993: 8 MB, the most a plain 68EC020 card could address (24-bit addressing); accelerator cards for the 68030 and 68040 went higher."), { only: ["b-a1200"], maxOwn: 1, icon: icon("m-a1200-fast8") }),
  stick("m-simm256", "256 KB 30-pin SIMM", 1986, "mem-simm256", "simm30", 0.256, 0, "1986: nine chips on a small card, with a parity bit."),
  stick("m-rimm800", "128 MB PC800 RIMM", 1999, "mem-rimm800", "rdram", 128, 800, "1999: RDRAM at 800 MT/s on a narrow 16-bit channel, for the 820 board."),
  // RAM and chipset pass (Dec 8, 2026): a stick for each board and CPU
  // rating that had none.
  stick("m-simm72-4", "4 MB 72-pin SIMM", 1992, "mem-simm72-4", "simm72", 4, 0, "1992: a 32-bit 72-pin card of fast page mode memory, 4 MB."),
  stick("m-ddr333", "512 MB DDR-333", 2002, "mem-ddr333", "ddr", 512, 333, "2002: PC2700, the DDR speed added in 2002."),
  stick("m-ddr2-533", "512 MB DDR2-533", 2004, "mem-ddr2-533", "ddr2", 512, 533, "2004: PC2-4200, DDR2's launch speed."),
  stick("m-ddr3-1066", "1 GB DDR3-1066", 2007, "mem-ddr3-1066", "ddr3", 1024, 1066, "2007: PC3-8500, DDR3's launch speed."),
  stick("m-ddr3-1866", "4 GB DDR3-1866", 2011, "mem-ddr3-1866", "ddr3", 4096, 1866, "2011: PC3-14900."),
  stick("m-ddr3-2400", "8 GB DDR3-2400", 2013, "mem-ddr3-2400", "ddr3", 8192, 2400, "2013: an overclocking kit for the fastest DDR3 boards."),
  stick("m-ddr4-2400", "8 GB DDR4-2400", 2016, "mem-ddr4-2400", "ddr4", 8192, 2400, "2016: PC4-19200."),
  stick("m-ddr4-3000", "16 GB DDR4-3000", 2016, "mem-ddr4-3000", "ddr4", 16384, 3000, "2016: an overclocking kit for the 100- and 200-series boards."),
  stick("m-ddr5-5200", "16 GB DDR5-5200", 2022, "mem-ddr5-5200", "ddr5", 16384, 5200, "2022: PC5-41600."),
  stick("m-ddr5-5600", "16 GB DDR5-5600", 2022, "mem-ddr5-5600", "ddr5", 16384, 5600, "2022: PC5-44800."),
  stick("m-ddr5-6400", "32 GB DDR5-6400", 2022, "mem-ddr5-6400", "ddr5", 32768, 6400, "2022: PC5-51200."),
];

// --- Stage 2: power draw, form factors, card buses -------------------------

// CPU power (TDP, or the boost limit for the newest chips), in watts.
const CPU_WATTS = {
  "c-6800": 1, "c-tms9900": 1, "c-8086": 2, "c-68000": 2, "c-6510": 1, "c-v20": 1, "c-386sx": 2, "c-486sx": 4, "c-p54c": 10,
  "c-6809": 1, "c-68020": 2, "c-65c816": 1, "c-8502": 1, "c-arm2": 1, "c-68030": 3, "c-68040": 5, "c-486dx2": 5, "c-ppc601": 9, "c-am5x86": 4, "c-ppc750": 6, "c-p3-1000": 29,
  "c-8080": 1, "c-6502": 1, "c-z80": 1, "c-8088": 2, "c-286": 3, "c-386": 3, "c-486": 5, "c-am386": 3, "c-cx486dlc": 3,
  "c-am486": 5, "c-586": 15, "c-nx586": 12, "c-cx5x86": 6, "c-586pro": 35, "c-k5": 15, "c-6x86": 20, "c-586mmx": 17,
  "c-k6": 20, "c-6x86mx": 20, "c-c6": 12, "c-p2": 43, "c-300a": 20, "c-k62": 17, "c-mii": 20, "c-mp6": 20, "c-k7": 50,
  "c-p3": 28, "c-tbird": 54, "c-p4a": 75, "c-xp": 66, "c-p4": 82, "c-p4560": 115, "c-a64": 89, "c-x2": 110, "c-dual": 95, "c-e6600": 65,
  "c-q6600": 105, "c-phenom": 95, "c-q9650": 95, "c-i7920": 130, "c-ph2": 125, "c-i7860": 95, "c-ph2-955": 125, "c-1100t": 125,
  "c-2600k": 95, "c-fx8150": 125, "c-3770k": 77, "c-4770k": 84, "c-4790k": 88, "c-6700k": 91, "c-7700k": 91,
  "c-1800x": 95, "c-1950x": 180, "c-8700k": 95, "c-2700x": 105, "c-2990wx": 250, "c-9900k": 95, "c-3950x": 105,
  "c-5950x": 105, "c-12900k": 241, "c-7950x": 170, "c-13900k": 253, "c-14900k": 253, "c-9950x": 170, "c-285k": 250,
  "c-10900k": 125, "c-11900k": 125,
};
// Cores (the real count; 1 for every chip before 2005).
const CORES = {
  "c-x2": 2, "c-dual": 2, "c-e6600": 2, "c-q6600": 4, "c-phenom": 4, "c-q9650": 4, "c-i7920": 4, "c-ph2": 4, "c-i7860": 4, "c-ph2-955": 4,
  "c-1100t": 6, "c-2600k": 4, "c-fx8150": 8, "c-3770k": 4, "c-4770k": 4, "c-4790k": 4, "c-6700k": 4, "c-7700k": 4,
  "c-1800x": 8, "c-1950x": 16, "c-8700k": 6, "c-2700x": 8, "c-2990wx": 32, "c-9900k": 8, "c-3950x": 16, "c-5950x": 16,
  "c-10900k": 10, "c-11900k": 8, "c-12900k": 16, "c-7950x": 16, "c-13900k": 24, "c-14900k": 24, "c-9950x": 16, "c-285k": 24,
};
// Chipwright chips with graphics on the chip (a weak stand-in for a card).
const ON_CHIP_GRAPHICS = ["c-2600k", "c-3770k", "c-4770k", "c-4790k", "c-6700k", "c-7700k", "c-8700k", "c-9900k", "c-10900k", "c-11900k", "c-12900k", "c-13900k", "c-14900k", "c-285k", "c-7950x", "c-9950x"];
for (const c of BENCH_CPUS) {
  c.watts = CPU_WATTS[c.id] || 10;
  c.cores = CORES[c.id] || 1;
  c.igpu = ON_CHIP_GRAPHICS.includes(c.id);
  if (["c-8088", "c-286", "c-386", "c-am386", "c-8086", "c-v20"].includes(c.id)) c.noFpu = true;
}

// Board form factor, the slots for add-in cards, and the math-coprocessor
// socket. The 1970s boards and the Inland PC came as whole computers: their
// own case and supply (builtin, with the supply's real watts). What else they
// had is set out below: the slots they really had, and whether they had video
// of their own. Cards, screens and drives they could really take fit them.
const BUILTIN = {
  "b-altair": 0, "b-orchard2": 38, "b-trs80": 0, "b-5150": 64, "b-altair680": 0, "b-orchard1": 0, "b-pet": 0, "b-ti994": 0, "b-atari800": 0,
  "b-trs80m3": 0, "b-vic20": 0, "b-c64": 0, "b-orchard2e": 0, "b-deskpro86": 0, "b-mac128": 0, "b-amiga1000": 0, "b-520st": 0, "b-ps2m30": 70,
  "b-imsai": 0, "b-orchard2p": 38, "b-coco": 0, "b-zx80": 0, "b-zx81": 0, "b-ti994a": 0, "b-bbcb": 0, "b-osborne": 0, "b-pc9801": 0, "b-zxspectrum": 0,
  "b-800xl": 0, "b-lisa": 150, "b-portable": 0, "b-tandy1000": 54, "b-pcjr": 0, "b-cpc464": 0, "b-c128": 0, "b-turbopc": 135, "b-iigs": 60, "b-macplus": 60,
  "b-1040st": 0, "b-pc1512": 0, "b-a500": 0, "b-mac2": 230, "b-ps2m50": 94, "b-a310": 0, "b-a1200": 0, "b-pm6100": 0, "b-imac": 0,
  "b-a2000": 0, "b-a4000": 0, "b-nextcube": 0,
  // The S-100 8086 CPU card sat in an S-100 card cage with its own supply, like the Altair.
  "b-scp200b": 0,
};
// Whole computers with the screen in the case: no display to add.
const OWN_SCREEN = ["b-pet", "b-trs80m3", "b-mac128", "b-osborne", "b-lisa", "b-portable", "b-cpc464", "b-macplus", "b-pc1512", "b-imac", "b-nextcube"];
// Cassette ports, for the tape decks: Commodious machines took only their own
// Datasette, the Atomari its own SIO recorder; the rest took a plain recorder.
const TAPE = {
  "b-orchard1": "audio", "b-orchard2": "audio", "b-trs80": "trs", "b-pet": "cbm", "b-ti994": "audio", "b-atari800": "atari", "b-trs80m3": "trs",
  "b-vic20": "cbm", "b-c64": "cbm", "b-orchard2e": "audio", "b-5150": "audio",
  "b-orchard2p": "audio", "b-coco": "trs", "b-zx80": "audio", "b-zx81": "audio", "b-ti994a": "audio", "b-bbcb": "audio", "b-zxspectrum": "audio",
  "b-800xl": "atari", "b-pcjr": "audio", "b-c128": "cbm",
};
// Video on the board (a picture out to a TV or monitor), and the ports it has.
// The Inland PC had none: it needed an MDA or CGA card.
const OWN_VIDEO = {
  "b-altair": ["serial"], "b-orchard2": ["composite"], "b-trs80": ["composite"], "b-altair680": ["serial"], "b-orchard1": ["composite"],
  "b-pet": [], "b-ti994": ["composite"], "b-atari800": ["composite"], "b-trs80m3": [], "b-vic20": ["composite"], "b-c64": ["composite"],
  "b-orchard2e": ["composite"], "b-deskpro86": ["ttl"], "b-mac128": [], "b-amiga1000": ["composite"], "b-520st": ["composite"], "b-ps2m30": ["vga"],
  "b-imsai": ["serial"], "b-orchard2p": ["composite"], "b-coco": ["composite"], "b-zx80": ["composite"], "b-zx81": ["composite"], "b-ti994a": ["composite"],
  "b-bbcb": ["composite"], "b-osborne": ["composite"], "b-pc9801": ["ttl"], "b-zxspectrum": ["composite"], "b-800xl": ["composite"], "b-lisa": [],
  "b-portable": ["composite"], "b-tandy1000": ["ttl", "composite"], "b-pcjr": ["ttl", "composite"], "b-cpc464": [], "b-c128": ["composite", "ttl"],
  "b-iigs": ["composite"], "b-macplus": [], "b-1040st": ["composite"], "b-pc1512": [], "b-a500": ["composite"], "b-mac2": ["vga"], "b-ps2m50": ["vga"],
  "b-a310": ["composite"], "b-a1200": ["composite"], "b-pm6100": ["vga"], "b-imac": [],
  "b-a2000": ["composite"], "b-a4000": ["composite"], "b-nextcube": [],
  "b-scp200b": ["serial"],
};
// Expansion slots of the whole computers: the Altair's S-100 card cage, the
// Orchard II's eight slots, the Model I's expansion edge, the PC's five ISA.
const OWN_BUS = {
  "b-altair": ["s100"], "b-orchard2": ["apple"], "b-trs80": ["trs80"], "b-5150": ["isa8"], "b-altair680": [], "b-orchard1": [], "b-pet": [],
  "b-ti994": [], "b-atari800": [], "b-trs80m3": [], "b-vic20": [], "b-c64": [], "b-orchard2e": ["apple"], "b-deskpro86": ["isa8"],
  "b-mac128": ["mac"], "b-amiga1000": [], "b-520st": [], "b-ps2m30": ["isa8"],
  "b-imsai": ["s100"], "b-orchard2p": ["apple"], "b-coco": [], "b-zx80": [], "b-zx81": [], "b-ti994a": [], "b-bbcb": [], "b-osborne": [], "b-pc9801": [],
  "b-zxspectrum": [], "b-800xl": [], "b-lisa": [], "b-portable": ["isa8"], "b-tandy1000": ["isa8"], "b-pcjr": [], "b-cpc464": [], "b-c128": [],
  "b-turbopc": ["isa8"], "b-iigs": ["apple"], "b-macplus": ["mac"], "b-1040st": [], "b-pc1512": ["isa8"], "b-a500": [], "b-mac2": ["mac", "nubus"], "b-ps2m50": ["mca"],
  "b-a310": [], "b-a1200": [], "b-pm6100": ["mac"], "b-imac": [],
  // The Amigas' Zorro slots and the Cube's own card slots have no cards in the game yet.
  "b-a2000": [], "b-a4000": [], "b-nextcube": [],
  "b-scp200b": ["s100"],
};
// What came in the box, shown greyed as "Included with this board" on its tab.
export const BOARD_INCLUDED = {
  "b-scp200b": {
    case: "An S-100 card cage with its own supply, like the Altair's",
    psu: "Supply inside the card cage; each card regulates its own power",
    video: "No picture of its own: a terminal on a serial card",
  },
  "b-altair": {
    case: "Blue-and-grey Altair cabinet with a front panel of switches and lights",
    psu: "Mighty Systems linear supply inside the cabinet: +8 V at 8 A and ±16 V, unregulated, about 85 W; each card regulates its own",
    video: "No picture of its own: the front-panel lights, or a terminal on a serial card",
  },
  "b-orchard2": {
    case: "Beige moulded-plastic case with the keyboard built in",
    psu: "Rod Holt's fanless switching supply: +5 V at 2.5 A, +12 V at 1.5 A, -5 V and -12 V, 38 W in use",
    video: "Color video out, 280 by 192, to a TV or composite monitor",
    sound: "A one-bit speaker that clicks out tunes",
  },
  "b-trs80": {
    case: "Keyboard unit with the board inside",
    psu: "External supply brick: 14 V AC at 1 A and 19.8 V DC at 350 mA, regulated inside the keyboard",
    video: "64 by 16 text out to the Video Display (or a TV)",
  },
  "b-5150": {
    case: "Inland PC steel desktop case",
    psu: "63.5 W supply inside the case",
    sound: "The PC speaker: beeps and simple tunes",
  },
  "b-altair680": { case: "A smaller Altair cabinet with a front panel", psu: "Supply inside the cabinet", video: "No picture of its own: a terminal on its serial port" },
  "b-orchard1": { case: "No case: a bare board, often in a wooden box its owner built", psu: "Its owner's own transformers", video: "Text out, 40 by 24, to a TV or monitor" },
  "b-pet": { case: "One-piece steel case with the keyboard", psu: "Supply inside the case", screen: "9-inch black-and-white screen, 40 by 25", drive: "Cassette deck built into the case" },
  "b-ti994": { case: "Silver and black case with a calculator-style keyboard", psu: "Supply inside the case", video: "Color video out to the 13-inch monitor it came with", sound: "Three-voice sound chip" },
  "b-atari800": { case: "Beige case with cartridge slots under a lid", psu: "External supply brick", video: "ANTIC and CTIA color graphics, out to a TV or monitor", sound: "POKEY: four voices" },
  "b-trs80m3": { case: "One-piece case with the keyboard", psu: "Supply inside the case", screen: "12-inch black-and-white screen, 64 by 16" },
  "b-vic20": { case: "Breadbox case with the keyboard", psu: "External supply brick", video: "VIC color video out to a TV or monitor", sound: "VIC chip: three voices and noise" },
  "b-c64": { case: "Breadbox case with the keyboard", psu: "External supply brick", video: "VIC-II color graphics and sprites, out to a TV or monitor", sound: "SID 6581: three voices with filters" },
  "b-orchard2e": { case: "Beige case with the keyboard", psu: "Switching supply inside the case", video: "Color video out to a TV or composite monitor", sound: "A one-bit speaker" },
  "b-deskpro86": { case: "Compass desktop case", psu: "Supply inside the case", video: "Compass' dual-mode card: sharp text and CGA graphics" },
  "b-mac128": { case: "Beige all-in-one case with a handle", psu: "Supply inside the case", screen: "9-inch black-and-white screen, 512 by 342", sound: "Four-voice sampled sound" },
  "b-amiga1000": { case: "Desktop case with a keyboard garage", psu: "Supply inside the case", video: "Agnus and Denise: 4,096 colors", sound: "Paula: four sampled voices in stereo" },
  "b-520st": { case: "Wedge case with the keyboard", psu: "External supply brick", video: "Color or sharp mono picture out", sound: "Three-voice chip, and MIDI ports on the back" },
  "b-ps2m30": { case: "Inland PS/2 desktop case", psu: "70 W supply inside the case", video: "MCGA on the board, out of an analog VGA port", sound: "The PC speaker" },
  "b-imsai": { case: "Blue IMSAI cabinet with a row of red and blue paddle switches", psu: "Supply inside the cabinet", video: "No picture of its own: a terminal on a serial card" },
  "b-orchard2p": { case: "Beige moulded-plastic case with the keyboard built in", psu: "38 W switching supply inside the case", video: "Color video out, 280 by 192, to a TV or composite monitor", sound: "A one-bit speaker" },
  "b-coco": { case: "Silver-grey case with the keyboard and a cartridge slot", psu: "Supply inside the case", video: "MC6847 color video out to a TV" },
  "b-zx80": { case: "Small white plastic case with a touch keyboard", psu: "External 9 V adaptor", video: "Black-and-white picture out to a TV; it blanks while the computer works" },
  "b-zx81": { case: "Small black wedge with a touch keyboard", psu: "External 9 V adaptor", video: "Black-and-white picture out to a TV" },
  "b-ti994a": { case: "Silver and black case with a full keyboard and cartridge port", psu: "Supply inside the case", video: "TMS9918A color video out to a TV or monitor", sound: "Three-voice sound chip" },
  "b-bbcb": { case: "Beige case with the keyboard and red function keys", psu: "Supply inside the case", video: "Eight colors out to a TV or monitor, and Teletext text", sound: "Three voices and noise" },
  "b-osborne": { case: "A 24-pound case that clips shut, the keyboard as its lid", psu: "Supply inside the case", screen: "5-inch black-and-white screen, 52 by 24 text", drive: "Two 5.25-inch floppy drives beside the screen" },
  "b-pc9801": { case: "Nexec desktop case", psu: "Supply inside the case", video: "Graphics for Japanese characters, 640 by 400" },
  "b-zxspectrum": { case: "Small black case with rubber keys", psu: "External 9 V adaptor", video: "Eight colors at 256 by 192, out to a TV", sound: "A one-bit beeper" },
  "b-800xl": { case: "Slim brown-and-silver case with a cartridge slot on top", psu: "External supply brick", video: "ANTIC and GTIA color graphics, out to a TV or monitor", sound: "POKEY: four voices" },
  "b-lisa": { case: "A tall beige case with the screen and two floppy drives", psu: "150 W supply inside the case", screen: "12-inch black-and-white screen, 720 by 364" },
  "b-portable": { case: "A 28-pound case with a handle, the keyboard as its lid", psu: "Supply inside the case", screen: "9-inch green screen, driven by a card that does both sharp text and CGA graphics", drive: "One or two 5.25-inch floppy drives" },
  "b-tandy1000": { case: "Radio Shed desktop case", psu: "54 W supply inside the case", video: "Sixteen-color graphics on the board", sound: "Three voices on the board" },
  "b-pcjr": { case: "Small cream case with two cartridge slots and an infrared keyboard", psu: "External supply brick", video: "Sixteen colors on the board", sound: "Three voices on the board" },
  "b-cpc464": { case: "Black case with the keyboard and a cassette deck", psu: "In the monitor it came with", screen: "The green or color monitor it was sold with", drive: "Cassette deck built into the case" },
  "b-c128": { case: "Wide beige case with the keyboard and a number pad", psu: "External supply brick", video: "VIC-II for 64 mode and an 80-column chip, out to a TV or monitor", sound: "SID: three voices with filters" },
  "b-turbopc": { case: "A plain clone desktop case", psu: "135 W supply inside the case", sound: "The PC speaker" },
  "b-iigs": { case: "Platinum-grey desktop case with a separate keyboard and mouse", psu: "60 W supply inside the case", video: "4,096 colors, out to a TV or RGB monitor", sound: "Unsoniq 5503: 32 voices" },
  "b-macplus": { case: "Beige all-in-one case with a handle", psu: "60 W supply inside the case", screen: "9-inch black-and-white screen, 512 by 342", sound: "Four-voice sampled sound", drive: "800 KB floppy drive" },
  "b-1040st": { case: "Wedge case with the keyboard, floppy drive and supply inside", psu: "Supply inside the case", video: "Color or sharp mono picture out", sound: "Three-voice chip, and MIDI ports on the back", drive: "720 KB floppy drive" },
  "b-pc1512": { case: "Hamstrad desktop case with a mouse", psu: "In the monitor it came with", screen: "The mono or color monitor it was sold with" },
  "b-a500": { case: "Wedge case with the keyboard and floppy drive", psu: "External supply brick", video: "OCS graphics, 4,096 colors, out to a TV or monitor", sound: "Paula: four sampled voices in stereo", drive: "880 KB floppy drive" },
  "b-mac2": { case: "A wide beige desktop case", psu: "230 W supply inside the case", video: "Orchard's own NuBus video card, 256 colors at 640 by 480", sound: "Four-voice stereo sound" },
  "b-ps2m50": { case: "Inland PS/2 desktop case", psu: "94 W supply inside the case", video: "VGA on the board", sound: "The PC speaker" },
  "b-a310": { case: "Grey desktop case with a separate keyboard", psu: "Supply inside the case", video: "VIDC: 256 colors out to a monitor", sound: "Eight sampled voices in stereo" },
  "b-a1200": { case: "Wedge case with the keyboard and floppy drive", psu: "External supply brick", video: "AGA graphics: 256 colors from 16.8 million", sound: "Paula: four sampled voices in stereo", drive: "880 KB floppy drive" },
  "b-pm6100": { case: "A flat pizza-box desktop case", psu: "Supply inside the case", video: "Video on the board, out to a Mac monitor", sound: "16-bit stereo sound" },
  "b-imac": { case: "A translucent Bondi Blue all-in-one case", psu: "Supply inside the case", screen: "15-inch color screen, up to 1024 by 768", sound: "Stereo speakers in the front", drive: "CD-ROM drive, and no floppy" },
  "b-a2000": { case: "Big desktop case with a separate keyboard and room for cards", psu: "Supply inside the case", video: "OCS graphics, 4,096 colors, out to a monitor", sound: "Paula: four sampled voices in stereo", drive: "880 KB floppy drive" },
  "b-a4000": { case: "Desktop case with a separate keyboard", psu: "Supply inside the case", video: "AGA graphics: 256 colors from 16.8 million", sound: "Paula: four sampled voices in stereo", drive: "1.76 MB high-density floppy drive" },
  "b-nextcube": { case: "A one-foot black magnesium cube", psu: "Supply inside the cube", screen: "17-inch grayscale display, 1120 by 832 in four grays", sound: "A DSP56001 signal processor and CD-quality stereo out" },
};
const MICRO = ["b-a320", "b-h610", "b-b150", "b-h67", "b-h87", "b-a620"];
const ITX = ["b-z170i", "b-b550i", "b-z790i"];
const EATX = ["b-x58c", "b-zenith"];
const AT_FORM = ["b-neat", "b-4dx2", "b-420tx", "b-deskpro386s", "b-deskpro486", "b-430nx", "b-at", "b-deskpro", "b-vlb", "b-430lx", "b-nxvl", "b-430fx", "b-440fx", "b-430tx", "b-mvp3"];
const FPU = { "b-5150": "8087", "b-5160": "8087", "b-deskpro86": "8087", "b-ps2m30": "8087", "b-at": "287", "b-deskpro": "387" };
for (const b of BENCH_BOARDS) {
  b.builtin = b.id in BUILTIN;
  b.builtinWatts = BUILTIN[b.id] || 0;
  b.form = b.builtin ? "own" : b.id === "b-5160" ? "xt" : AT_FORM.includes(b.id) ? "at" : MICRO.includes(b.id) ? "matx" : ITX.includes(b.id) ? "itx" : EATX.includes(b.id) ? "eatx" : b.id === "b-915btx" ? "btx" : "atx";
  b.fpu = FPU[b.id] || null;
  b.ownVideo = !!OWN_VIDEO[b.id];
  b.videoPorts = OWN_VIDEO[b.id] || [];
  b.included = BOARD_INCLUDED[b.id] || null;
  b.ownScreen = OWN_SCREEN.includes(b.id);
  b.tape = TAPE[b.id] || null;
  b.auxSlot = b.id === "b-orchard2e";
  // The Commodious serial bus and user port (1541 disk drive, VICModem).
  b.iec = ["b-vic20", "b-c64", "b-c128"].includes(b.id);
  // USB, on ATX boards from 1998 and on the iMac.
  b.usb = b.id === "b-imac" || (!b.builtin && b.year >= 1998);
  if (OWN_BUS[b.id]) {
    // The PC's ISA slots take 8-bit cards; the others take their own cards.
    b.buses = [...OWN_BUS[b.id]];
    b.onboardSound = 0;
    continue;
  }
  const buses = [];
  if (b.gpuSlot === "isa8") buses.push("isa8");
  if (["isa16", "vlb"].includes(b.gpuSlot) || (b.year <= 1999 && ["pci", "agp-3.3"].includes(b.gpuSlot))) buses.push("isa8", "isa16");
  if (b.gpuSlot === "vlb") buses.push("vlb");
  if (["pci", "agp-3.3", "agp-1.5"].includes(b.gpuSlot) || (b.gpuSlot === "pcie" && b.year <= 2013)) buses.push("pci");
  if (b.gpuSlot.startsWith("agp")) buses.push(b.gpuSlot);
  if (b.gpuSlot === "pcie") buses.push("pcie");
  b.buses = buses;
  // Sound on the board: AC'97 from 1999, HD Audio from 2004.
  b.onboardSound = b.builtin ? 0 : b.year >= 2004 ? 0.02 : b.year >= 1999 ? 0.01 : 0;
}

// Board power plugs, as on the real boards: AT boards take the AT supply's
// pair of 6-pin plugs; ATX boards a 20-pin plug, then (from 2004) a 24-pin
// one; Pentium 4-era boards add a 4-pin 12 V CPU plug, later boards an 8-pin
// EPS plug. A 24-pin supply plug (20+4) still fits a 20-pin board, and an
// 8-pin (4+4) one a 4-pin socket, but nothing new fits an AT board.
const CPU4 = ["b-915btx", "b-845", "b-8rda", "b-875p", "b-ic7", "b-nf3", "b-nf4", "b-lanparty", "b-945p", "b-p965", "b-p35", "b-790fx", "b-h67", "b-h87", "b-b150", "b-a320", "b-b360", "b-h610", "b-a620"];
for (const b of BENCH_BOARDS) {
  if (b.builtin) continue;
  b.mainPlug = b.form === "at" || b.form === "xt" ? "at" : b.year >= 2004 ? "atx24" : "atx20";
  b.cpuPlug = b.form === "at" || b.form === "xt" || b.year < 2001 ? null : CPU4.includes(b.id) ? "p4" : b.year >= 2008 ? "eps8" : "p4";
}

const icon2 = icon;
// Graphics card: bus (isa8, isa16, vlb, pci, agp, pcie), AGP keying (3.3,
// 1.5 or universal), PCIe generation, gfx (game number on the CPU's perf
// scale), board power in watts, the power plug it needs, and length in mm.
function card(id, name, year, research, bus, key, pcie, gfx, watts, plug, length, spec) {
  return { ...base, id, kind: "video", name, year, research, bus, agpKey: key, pcie, gfx, watts, plug, length, icon: icon2(id), cost: price(year, 0.35), spec };
}
export const BENCH_CARDS = [
  card("v-mda", "Inland Monochrome Display Adapter", 1981, "vid-mda", "isa8", null, 0, 0.55, 5, "none", 330, "1981: sharp 80-column text for the 5151 display, with a printer port; no graphics."),
  card("v-cga", "Inland CGA card", 1981, "vid-cga", "isa8", null, 0, 0.6, 5, "none", 300, "1981: four colors at 320 by 200, sixteen in text."),
  card("v-herc", "Herculean Graphics Card", 1982, "vid-herc", "isa8", null, 0, 0.65, 5, "none", 300, "1982: sharp 720 by 348 monochrome, from a maker long gone."),
  card("v-ega", "Inland EGA card", 1984, "vid-ega", "isa8", null, 0, 0.9, 8, "none", 300, "1984: sixteen colors at 640 by 350."),
  card("v-vga", "Inland VGA card", 1987, "vid-vga", "isa16", null, 0, 1.2, 8, "none", 250, "1987: 256 colors at 320 by 200, sixteen at 640 by 480."),
  card("v-et4000", "Zeng Labs ET4000", 1989, "vid-et4000", "isa16", null, 0, 1.8, 8, "none", 200, "1989: one of the fastest ISA cards, from a maker that left the market in 1997."),
  card("v-r4000", "Zeng Labs ET4000AX", 1990, "gpu-2d", "isa16", null, 0, 2, 8, "none", 200, "1990: 2D SVGA, up to 1024 by 768."),
  card("v-928", "S-Squared 928", 1992, "vid-928", "vlb", null, 0, 2.6, 10, "none", 200, "1992: a fast 2D card for the VESA local bus."),
  card("v-virge", "S-Squared ViRGE", 1995, "vid-virge", "pci", null, 0, 3, 8, "none", 180, "1995: one of the first cards with 3D, slower at it than doing it in software."),
  card("v-verite", "Rendezvous V1000", 1996, "vid-verite", "pci", null, 0, 3.2, 15, "none", 200, "1996: a programmable 3D chip, from a maker bought out in 1998."),
  card("v-riva128", "Raster 128", 1997, "vid-riva128", "agp", "3.3", 0, 4, 15, "none", 190, "1997: 2D and fast 3D on one chip, on AGP."),
  card("v-ragepro", "Artix Rage Pro", 1997, "vid-ragepro", "agp", "3.3", 0, 3.8, 12, "none", 190, "1997: a card found in many PCs of its day."),
  card("v-tnt", "Raster TNT", 1998, "vid-tnt", "agp", "3.3", 0, 4.6, 15, "none", 200, "1998: two pixels per clock, 16 MB."),
  card("v-voodoo3", "Threefold 3000", 1999, "vid-voodoo3", "agp", "3.3", 0, 5.6, 20, "none", 200, "1999: Threefold's own 2D and 3D card."),
  card("v-gf256", "Raster 256", 1999, "gpu-256", "agp", "universal", 0, 6, 25, "none", 210, "1999: transform and lighting on the card, sold as the first GPU."),
  card("v-radeon", "Artix Rayon DDR", 2000, "vid-radeon", "agp", "universal", 0, 6.4, 25, "none", 210, "2000: 32 MB of DDR."),
  card("v-voodoo5", "Threefold 5500", 2000, "vid-voodoo5", "agp", "universal", 0, 6.2, 60, "molex", 240, "2000: two chips and its own power plug; Threefold's last card."),
  card("v-gf3", "Raster 3", 2001, "gpu-3", "agp", "1.5", 0, 7.5, 35, "none", 210, "2001: programmable shaders."),
  card("v-9700", "Artix 9700 Pro", 2002, "vid-9700", "agp", "1.5", 0, 9, 50, "molex", 220, "2002: DirectX 9 a few months early, with a power plug on the card."),
  card("v-6800", "Raster 6800 Ultra", 2004, "vid-6800", "pcie", null, 1, 10.5, 110, "6pin", 220, "2004: one of the first PCI Express cards."),
  card("v-x1800", "Artix X1800 XT", 2005, "vid-x1800", "pcie", null, 1, 11.5, 115, "6pin", 230, "2005: 512 MB and a 6-pin plug."),
  card("v-8800", "Raster 8800", 2006, "gpu-8800", "pcie", null, 1, 14, 155, "6pin", 270, "2006: unified shaders, two 6-pin plugs."),
  card("v-gtx280", "Raster GTX 280", 2008, "vid-gtx280", "pcie", null, 2, 16, 236, "8pin", 267, "2008: PCI Express 2.0, a 6-pin and an 8-pin plug."),
  card("v-5870", "Artix 5870", 2009, "vid-5870", "pcie", null, 2, 18, 188, "6pin", 280, "2009: the first DirectX 11 card."),
  card("v-gtx480", "Raster GTX 480", 2010, "vid-gtx480", "pcie", null, 2, 19, 250, "8pin", 267, "2010: fast, hot and loud."),
  card("v-7970", "Alder 7970", 2012, "vid-7970", "pcie", null, 3, 21, 250, "8pin", 275, "2012: the first PCI Express 3.0 card."),
  card("v-gtx680", "Raster GTX 680", 2012, "vid-gtx680", "pcie", null, 3, 21, 195, "6pin", 254, "2012: two 6-pin plugs, PCI Express 3.0."),
  card("v-290x", "Alder 290X", 2013, "vid-290x", "pcie", null, 3, 23, 290, "8pin", 275, "2013: 4 GB and a fan you could hear."),
  card("v-gtx980", "Raster GTX 980", 2014, "vid-gtx980", "pcie", null, 3, 24, 165, "6pin", 267, "2014: far more done per watt."),
  card("v-1080", "Raster 1080", 2016, "card-1080", "pcie", null, 3, 27, 180, "8pin", 267, "2016: 8 GB GDDR5X, one 8-pin plug."),
  card("v-vega64", "Alder Vega 64", 2017, "vid-vega64", "pcie", null, 3, 26, 295, "8pin", 280, "2017: stacked HBM2 memory, two 8-pin plugs."),
  card("v-2080", "Raster 2080", 2018, "gpu-2080", "pcie", null, 3, 29, 215, "8pin", 267, "2018: ray-tracing cores."),
  card("v-5700xt", "Alder 5700 XT", 2019, "vid-5700xt", "pcie", null, 4, 28, 225, "8pin", 272, "2019: the first PCI Express 4.0 card."),
  card("v-3080", "Raster 3080", 2020, "vid-3080", "pcie", null, 4, 33, 320, "8pin", 285, "2020: 10 GB GDDR6X, 320 W."),
  card("v-6800xt", "Alder 6800 XT", 2020, "vid-6800xt", "pcie", null, 4, 33, 300, "8pin", 267, "2020: 16 GB and a big on-chip cache."),
  card("v-a770", "Chipwright A770", 2022, "vid-a770", "pcie", null, 4, 28, 225, "8pin", 270, "2022: Chipwright's first desktop card in 24 years."),
  card("v-4090", "Raster 4090", 2022, "card-4090", "pcie", null, 4, 40, 450, "12vhpwr", 304, "2022: 450 W through the new 16-pin plug, 304 mm long."),
  card("v-7900xtx", "Alder 7900 XTX", 2022, "vid-7900xtx", "pcie", null, 4, 37, 355, "8pin", 287, "2022: a chiplet graphics card."),
  card("v-b580", "Chipwright B580", 2024, "vid-b580", "pcie", null, 4, 30, 190, "8pin", 272, "2024: 12 GB on eight PCI Express 4.0 lanes."),
  card("v-vdm1", "Processed Technology VDM-1", 1975, "vid-vdm1", "s100", null, 0, 0.6, 5, "none", 250, "1975: the first S-100 video card, 64 by 16 text on a TV or monitor."),
  card("v-dazzler", "Chromeco Dazzler", 1976, "vid-dazzler", "s100", null, 0, 0.7, 8, "none", 250, "1976: the first color graphics for a microcomputer, on two S-100 cards."),
  card("v-videoterm", "Vidiot Videoterm", 1980, "vid-videoterm", "apple", null, 0, 0.75, 3, "none", 200, "1980: 80-column text for the Orchard II, $345."),
  // NuBus and Micro Channel cards (approved Dec 17, 2026): the Mac II and the
  // PS/2 Model 50 had no cards for their slots before these.
  card("v-mac2video", "Orchard Macintosh II Video Card", 1987, "vid-mac2video", "nubus", null, 0, 1.1, 8, "none", 300, "1987: the Mac II's own NuBus video card, 640 by 480 in 16 colors, or 256 colors with a memory upgrade."),
  card("v-8514a", "Inland 8514/A", 1987, "vid-8514a", "mca", null, 0, 1.3, 10, "none", 300, "1987: a Micro Channel card that drew lines and filled areas itself, at 1024 by 768 in 256 colors."),
  card("v-colorplus", "Planetronics ColorPlus", 1982, "vid-colorplus", "isa8", null, 0, 0.68, 6, "none", 330, "1982: a CGA card that also does sixteen colors at 320 by 200."),
  card("v-millennium", "Matrocks Millennium", 1995, "vid-millennium", "pci", null, 0, 3.1, 8, "none", 200, "1995: 2 to 8 MB of fast WRAM and the best 2D picture of its day."),
  card("v-ti4600", "Raster 4 Ti 4600", 2002, "vid-ti4600", "agp", "1.5", 0, 8.4, 35, "none", 215, "2002: DirectX 8.1, 128 MB, the fastest card of early 2002."),
  // Zaffre GPUs (Dec 10, 2026): Zaffre = Sapphire, Noxic = Sapphire's Toxic
  // edition (Andrew approved both, Nov 30, 2026; Andrew picked "Zaffre 280X
  // Noxic" over "Zaffre 280X Venom" and the older "Toxic"
  // mockup name on Dec 10, 2026). Real specs in
  // docs/hardware/zaffre-gpus-2026-12-10.md. Their art is the Graphics v5
  // SotN pair (Dec 11, 2026).
  card("v-zaffre280x", "Zaffre 280X Noxic", 2013, "vid-zaffre280x", "pcie", null, 3, 22, 250, "8pin", 308, "2013: a factory-overclocked Tahiti card with 3 GB of GDDR5 on a 384-bit bus, a triple-fan cooler and two 8-pin plugs."),
  card("v-zaffre6900xt", "Zaffre 6900 XT Noxic", 2021, "vid-zaffre6900xt", "pcie", null, 4, 34, 360, "8pin", 270, "2021: a factory-overclocked Navi 21 card with 16 GB of GDDR6 and a 360 mm all-in-one liquid cooler."),
  card("v-4870", "Artix HD 4870", 2008, "vid-4870", "pcie", null, 2, 17.5, 160, "6pin", 245, "2008: the first card with GDDR5, 800 shaders, two 6-pin plugs."),
];

// 3D-only add-in cards: they sit in a PCI slot beside a 2D card and pass its
// picture through, so they need a graphics card too.
function accel(id, name, year, research, gfx, spec) {
  return { ...base, id, kind: "accel", name, year, research, bus: "pci", gfx, watts: 15, icon: icon2(id), cost: price(year, 0.3), spec };
}
// 3D-only add-ins were made from 1996 until combined 2D/3D cards took over
// in 1999; once those are researched (retiredBy), makers stop selling them,
// though one already on the bench keeps working.
export const BENCH_ACCELS = [
  accel("a-righteous", "Orchestra Righteous 3D", 1996, "gpu-3d", 2.2, "1996: the first Threefold 3D chip on a card, with a relay that clicked as games started."),
  accel("a-monster", "Rhinestone Monster 3D", 1996, "gpu-3d", 2.2, "1996: the same Threefold chip on a popular board."),
  accel("a-apoc3d", "VideoMagic Apocalypse 3D", 1996, "vid-pcx1", 1.8, "1996: a 3D-only card that sent finished frames to the 2D card over PCI."),
  accel("a-apocalypse", "VideoMagic Apocalypse 3Dx", 1997, "vid-apocalypse", 2.6, "1997: the second, faster chip of the same kind."),
  accel("a-m3d", "Matrocks m3D", 1997, "vid-apocalypse", 2.6, "1997: the same 3D-only chip on another maker's board."),
  accel("a-voodoo2", "Rhinestone Monster 3D II", 1998, "vid-voodoo2", 3.2, "1998: 3D only; two could split the work over a ribbon cable."),
  accel("a-blaster2", "Creativox 3D Blare V2", 1998, "vid-voodoo2", 3.2, "1998: the same chip set, 12 MB; two could also be linked."),
  accel("a-obsidian", "Spectral 3D Obsidian2 X-24", 1998, "vid-obsidian", 5.4, "1998: two linked 3D chip sets on one card, from a maker long gone."),
];
const RETIRED_BY = {
  "a-righteous": "vid-voodoo3", "a-monster": "vid-voodoo3", "a-voodoo2": "vid-voodoo3", "a-blaster2": "vid-voodoo3", "a-obsidian": "vid-voodoo3",
  "a-apoc3d": "gpu-256", "a-apocalypse": "gpu-256", "a-m3d": "gpu-256",
};
for (const a of BENCH_ACCELS) a.retiredBy = RETIRED_BY[a.id] || null;

function sound(id, name, year, research, bus, bonus, spec) {
  return { ...base, id, kind: "sound", name, year, research, bus, bonus, watts: 5, icon: icon2(id), cost: price(year, 0.08), spec };
}
export const BENCH_SOUND = [
  sound("s-covox", "Covoice Speech Thing", 1987, "snd-covox", "lpt", 0.015, "1987: a resistor ladder on the printer port that played digital sound."),
  sound("s-adlib", "Ad Libitum Music Card", 1987, "snd-adlib", "isa8", 0.02, "1987: FM music on an 8-bit card, from a maker gone by 1992."),
  sound("s-lapc", "Rolando LAPC-I", 1989, "snd-lapc", "isa8", 0.03, "1989: a studio synthesizer's sound on a card, for games that supported it."),
  sound("s-sb", "Creativox Blare 1.0", 1989, "snd-sb", "isa8", 0.03, "1989: FM music plus digital sound effects."),
  sound("s-dss", "Castle Sound Source", 1990, "snd-dss", "lpt", 0.02, "1990: a little speaker box on the printer port."),
  // Follow-up NuBus and Micro Channel sound cards left out of #268.
  // Digidesign has no approved parody yet, so the Audiomedia card uses its real model name.
  sound("s-audiomedia", "Audiomedia NuBus audio card", 1990, "snd-audiomedia", "nubus", 0.035, "1990: NuBus 16-bit 44.1 kHz stereo digital audio card with a 56001 DSP chip for direct-to-disk recording on the Macintosh II."),
  sound("s-sbmcv", "Creativox Blare MCV", 1990, "snd-sbmcv", "mca", 0.03, "1990: Micro Channel edition of the Blare 1.5 with OPL2 FM synthesis and 8-bit digital audio for PS/2 Models 50 through 80."),
  sound("s-pas", "Media Mirage Pro Audio Spectrum", 1991, "snd-pas", "isa16", 0.035, "1991: from a maker that collapsed in 1994."),
  sound("s-sbpro", "Creativox Blare Pro", 1991, "snd-sbpro", "isa8", 0.035, "1991: stereo, two FM chips; an 8-bit card whose longer edge only adds IRQ 10, so it fits an XT slot too."),
  sound("s-sb16", "Creativox Blare 16", 1992, "snd-sb16", "isa16", 0.04, "1992: 16-bit CD-quality sound."),
  sound("s-gus", "Gravy UltraSound", 1992, "snd-gus", "isa16", 0.045, "1992: real instrument samples on the card; the company is long gone."),
  sound("s-awe32", "Creativox AWE32", 1994, "snd-awe32", "isa16", 0.05, "1994: 32 voices of sampled instruments."),
  sound("s-soundscape", "Unsoniq Soundscape", 1994, "snd-soundscape", "isa16", 0.05, "1994: sampled instruments from a synthesizer maker."),
  sound("s-tropez", "Tortoise Beach Tropez", 1995, "snd-tropez", "isa16", 0.05, "1995: wavetable sound with room for more samples."),
  sound("s-awe64", "Creativox AWE64", 1996, "snd-awe64", "isa16", 0.052, "1996: 64 voices, one of the last ISA sound cards."),
  sound("s-vortex", "Aurora Vortex", 1997, "snd-vortex", "pci", 0.052, "1997: 3D sound on PCI."),
  sound("s-audiopci", "Unsoniq AudioPCI", 1997, "snd-audiopci", "pci", 0.05, "1997: a cheap PCI card that sold in huge numbers."),
  sound("s-mx300", "Rhinestone Monster Sound MX300", 1998, "snd-mx300", "pci", 0.058, "1998: Aurora's second chip on a popular board."),
  sound("s-vortex2", "Aurora Vortex2", 1998, "snd-vortex2", "pci", 0.06, "1998: 3D sound from two speakers; the maker went bankrupt in 2000."),
  sound("s-live", "Creativox Live", 1998, "snd-live", "pci", 0.055, "1998: effects worked out on the card's own chip."),
  sound("s-audigy", "Creativox Audigy", 2001, "snd-audigy", "pci", 0.06, "2001: 24-bit sound and a FireWire port."),
  sound("s-audigy2", "Creativox Audigy 2", 2002, "snd-audigy2", "pci", 0.062, "2002: 24-bit, 96 kHz, 6.1 surround."),
  sound("s-xfi", "Creativox X-Fi", 2005, "snd-xfi", "pci", 0.065, "2005: a sound chip with more transistors than a 586."),
  sound("s-xmeridian", "Aussietech X-Meridian", 2007, "snd-xmeridian", "pci", 0.066, "2007: a card for listeners, from a maker gone by 2011."),
  sound("s-stx", "Abacus Xonar Essence STX", 2008, "snd-stx", "pcie", 0.068, "2008: a shielded card with a headphone amplifier."),
  sound("s-z", "Creativox Z", 2012, "snd-z", "pcie", 0.065, "2012: PCI Express, with a red glow."),
  sound("s-zxr", "Creativox ZxR", 2013, "snd-zxr", "pcie", 0.07, "2013: two cards in one, with a daughterboard."),
  sound("s-ae5", "Creativox AE-5", 2018, "snd-ae5", "pcie", 0.07, "2018: a headphone amplifier and lights on the card."),
  sound("s-ae7", "Creativox AE-7", 2019, "snd-ae7", "pcie", 0.07, "2019: a high-end card with an outboard control box."),
  sound("s-typetalk", "Vocalbox Type 'N Talk", 1981, "snd-typetalk", "serial", 0.01, "1981: a speech box on the serial port that read typed text aloud, $375."),
  sound("s-echo2", "Avenue Electronics Echo II", 1982, "snd-echo2", "apple", 0.012, "1982: a speech card for the Orchard II on a TMS5200 chip."),
  sound("s-mockingboard", "Sugar Micro Mockingboard", 1983, "snd-mockingboard", "apple", 0.015, "1983: two AY-3-8910 chips, six voices of music for Orchard II games."),
  sound("s-cms", "Creativox Music System", 1987, "snd-cms", "isa8", 0.018, "1987: two Phillips SAA1099 chips, twelve square-wave voices."),
  sound("s-mt32", "Rolando MT-32", 1987, "snd-mt32", "midi", 0.028, "1987: a MIDI synthesizer box that games wrote music for; it needs a MIDI card."),
  sound("s-sc55", "Rolando SC-55", 1991, "snd-sc55", "midi", 0.035, "1991: the first General MIDI module, 24 voices, behind much 1990s game music; it needs a MIDI card."),
];

// Power supplies: form (at or atx), watts, and the plugs graphics cards need.
function psu(id, name, year, research, form, watts, plugs, spec) {
  // Board plugs by era: AT; ATX 20-pin; ATX12V adds a 4-pin CPU plug (2000);
  // 24-pin main plug (2004); 8-pin EPS CPU plug (2008).
  const mainPlug = form === "at" || form === "xt" ? "at" : year >= 2004 ? "atx24" : "atx20";
  const cpuPlugs = form === "at" || form === "xt" || year < 2000 ? [] : year >= 2008 ? ["p4", "eps8"] : ["p4"];
  return { ...base, id, kind: "psu", name, year, research, form, supply: watts, plugs, mainPlug, cpuPlugs, icon: icon2(id), cost: price(year, 0.1), spec };
}
export const BENCH_PSUS = [
  psu("p-at150", "192 W AT supply", 1984, "pwr-at", "at", 192, ["none", "molex"], "1984: the PC/AT's own 192 W supply, two 6-pin plugs to the board and a big mains switch."),
  psu("p-ps2-80", "Inland PS/2 225 W supply", 1987, "pwr-ps2-80", "at", 225, ["none", "molex"], "1987: 225 W switching power supply built for the Micro Channel PS/2 Model 80 floor tower and its 386 board."),
  psu("p-at230", "230 W AT supply", 1990, "pwr-at230", "at", 230, ["none", "molex"], "1990: enough for a 486 with a few drives."),
  psu("p-atx250", "250 W ATX supply", 1995, "pwr-atx", "atx", 250, ["none", "molex"], "1995: one 20-pin plug, and the PC can switch itself off."),
  psu("p-atx235", "235 W ATX 2.0 supply", 1997, "pwr-atx235", "atx", 235, ["none", "molex"], "1997: 235 W ATX 2.01 supply with a dedicated 3.3 V rail and soft power control for late-1990s mid-towers."),
  psu("p-atx12v", "300 W ATX12V supply", 2000, "pwr-atx12v", "atx", 300, ["none", "molex"], "2000: the ATX12V standard adds a 4-pin 12 V plug, first needed by Pentium 4 boards."),
  psu("p-atx400", "400 W ATX supply", 2002, "pwr-atx400", "atx", 400, ["none", "molex"], "2002: adds the 4-pin 12 V plug Pentium 4-era boards need."),
  psu("p-500", "500 W 80 Plus supply", 2004, "pwr-80", "atx", 500, ["none", "molex", "6pin"], "2004: 80% efficient, with a 6-pin plug for PCI Express cards."),
  psu("p-750", "750 W 80 Plus Gold", 2008, "pwr-gold", "atx", 750, ["none", "molex", "6pin", "8pin"], "2008: 87-90% efficient, a 24-pin and an 8-pin CPU plug, 6- and 8-pin card plugs."),
  psu("p-1000", "1000 W 80 Plus Platinum", 2009, "pwr-plat", "atx", 1000, ["none", "molex", "6pin", "8pin"], "2009: 90-94% efficient."),
  psu("p-sfx450", "SilverRock 450 W SFX supply", 2013, "pwr-sfx", "sfx", 450, ["none", "molex", "6pin", "8pin"], "2013: a supply a third smaller than ATX, for mini-ITX cases."),
  psu("p-sf750", "Coresail SF750", 2019, "pwr-sf750", "sfx", 750, ["none", "molex", "6pin", "8pin"], "2019: 750 W in the small SFX size, 80 Plus Platinum."),
  psu("p-sf1000", "Coresail SF1000", 2023, "pwr-sf1000", "sfx", 1000, ["none", "molex", "6pin", "8pin", "12vhpwr"], "2023: 1000 W SFX with the 16-pin card plug."),
  psu("p-1200", "1200 W 80 Plus Titanium", 2015, "pwr-titan", "atx", 1200, ["none", "molex", "6pin", "8pin"], "2015: up to 96% efficient."),
  psu("p-atx3", "1000 W ATX 3.0 supply", 2022, "pwr-atx3", "atx", 1000, ["none", "molex", "6pin", "8pin", "12vhpwr"], "2022: the 16-pin plug for 450 W cards, built for their power spikes."),
  psu("p-1600", "1600 W ATX 3.1 supply", 2024, "pwr-atx31", "atx", 1600, ["none", "molex", "6pin", "8pin", "12vhpwr"], "2024: the revised 16-pin plug."),
  psu("p-xt130", "130 W XT supply", 1983, "pwr-xt130", "xt", 130, ["none", "molex"], "1983: twice the Inland PC's 63.5 W, enough for a hard disk."),
];

// Cases: which board sizes fit, which supply, the longest graphics card, and
// (for the cooling stage) the radiator sizes it can mount, in mm.
function pcCase(id, name, year, research, boards, form, maxGpu, radiators, spec) {
  return { ...base, id, kind: "case", name, year, research, boards, form, maxGpu, radiators, maxCooler: CASE_COOLER[id] || 160, icon: icon2(id), cost: price(year, 0.05), spec };
}
// The tallest air cooler each case takes, in mm.
const CASE_COOLER = {
  "k-atdesk": 70, "k-xt": 70, "k-attower": 110, "k-babyat": 100, "k-atxmid": 160, "k-matx": 130, "k-pc60": 160, "k-xaser": 165, "k-atxfull": 170,
  "k-stacker": 175, "k-sonata": 160, "k-btx": 150, "k-p180": 165, "k-cosmos": 175, "k-haf932": 190, "k-800d": 180, "k-phantom": 180,
  "k-torture": 999, "k-airflow": 165, "k-r4": 170, "k-900d": 200, "k-itx": 70, "k-h440": 180, "k-m1": 130, "k-defines": 180,
  "k-570x": 170, "k-meshifyc": 172, "k-mesh": 185, "k-o11": 155, "k-o11xl": 167, "k-nr200": 155, "k-lancool": 176, "k-north": 170,
  "k-y60": 160, "k-o11v": 167, "k-northxl": 185,
};
export const BENCH_CASES = [
  pcCase("k-atdesk", "AT desktop case", 1984, "case-atdesk", ["at", "xt"], "at", 340, [], "1984: a flat steel box the monitor sat on."),
  pcCase("k-attower", "AT tower case", 1988, "case-attower", ["at", "xt"], "at", 340, [], "1988: stood on the floor, with room for more drives."),
  pcCase("k-babyat", "Baby AT mini-tower", 1993, "case-babyat", ["at"], "at", 300, [], "1993: a small beige tower for the smaller Baby AT boards."),
  pcCase("k-atxmid", "ATX mid-tower", 1996, "case-atxmid", ["atx", "matx"], "atx", 280, [], "1996: ports on the board's back panel; drive cages limit card length."),
  pcCase("k-matx", "Micro-ATX case", 1997, "case-matx", ["matx", "itx"], "atx", 250, [], "1997: a small case for small boards."),
  pcCase("k-pc60", "Lion Li PC-60", 2000, "case-pc60", ["atx", "matx"], "atx", 300, [], "2000: brushed aluminium, light enough to carry to a LAN party."),
  pcCase("k-xaser", "Thermalbake Xaser III", 2002, "case-xaser", ["atx", "matx"], "atx", 300, [], "2002: a side window, blue lights and a fan controller on the front."),
  pcCase("k-atxfull", "ATX full tower", 2003, "case-atxfull", ["atx", "matx", "eatx"], "atx", 330, [120], "2003: tall, with a 120 mm fan mount at the back."),
  pcCase("k-stacker", "Cooler Mister Stacker", 2004, "case-stacker", ["atx", "matx", "eatx"], "atx", 330, [120], "2004: a full front of 5.25-inch bays to fill with drives and fans."),
  pcCase("k-sonata", "Anteater Sonata", 2004, "case-sonata", ["atx", "matx"], "atx", 280, [120], "2004: a quiet glossy-black mid-tower."),
  pcCase("k-btx", "Chipwright BTX tower", 2004, "case-btx", ["btx"], "atx", 300, [], "2004: the layout meant to replace ATX, airflow straight through; almost no one used it."),
  pcCase("k-p180", "Anteater P180", 2005, "case-p180", ["atx", "matx"], "atx", 320, [120], "2005: the supply in its own cooled chamber at the bottom."),
  pcCase("k-cosmos", "Cooler Mister Cosmos 1000", 2007, "case-cosmos", ["atx", "matx", "eatx"], "atx", 330, [120], "2007: aluminium rails like handles along the top."),
  pcCase("k-haf932", "Cooler Mister HAF 932", 2008, "case-haf932", ["atx", "matx", "eatx"], "atx", 340, [120, 240, 360], "2008: huge 230 mm fans moving air at low speed."),
  pcCase("k-800d", "Coresail Obsidian 800D", 2009, "case-800d", ["atx", "matx", "eatx"], "atx", 340, [120, 240, 360], "2009: a black brushed tower with hot-swap drive bays."),
  pcCase("k-phantom", "Nexzy Phantom", 2010, "case-phantom", ["atx", "matx", "eatx"], "atx", 340, [120, 240, 280, 360], "2010: a curvy full tower with a fan controller."),
  pcCase("k-torture", "Danger Lair Torture Rack", 2010, "case-torture", ["atx", "matx", "eatx", "itx"], "atx", 500, [120, 240, 280, 360, 420], "2010: an open test bench, no case at all, from a maker gone by 2012."),
  pcCase("k-airflow", "Airflow mid-tower", 2012, "case-airflow", ["atx", "matx", "itx"], "atx", 330, [120, 240, 280, 360], "2012: a mesh front and mounts for 360 mm radiators."),
  pcCase("k-r4", "Fracture Design Define R4", 2012, "case-r4", ["atx", "matx", "itx"], "atx", 295, [120, 240, 280], "2012: sound-damped panels for a quiet room."),
  pcCase("k-900d", "Coresail 900D", 2013, "case-900d", ["atx", "matx", "eatx"], "atx", 450, [120, 240, 280, 360, 420], "2013: a super tower with room for several radiators."),
  pcCase("k-itx", "Mini-ITX case", 2014, "case-itx", ["itx"], "sfx", 300, [120, 240], "2014: a shoebox that still takes a full-length card."),
  pcCase("k-h440", "Nexzy H440", 2014, "case-h440", ["atx", "matx", "itx"], "atx", 406, [120, 240, 280, 360], "2014: no drive bays at all, and a cover over the cables."),
  pcCase("k-m1", "NKase M1", 2014, "case-m1", ["itx"], "sfx", 317, [120, 240], "2014: a 12.6-litre box made by a few enthusiasts with crowd funding."),
  pcCase("k-defines", "Fracture Design Define S", 2015, "case-defines", ["atx", "matx", "itx"], "atx", 425, [120, 240, 280, 360, 420], "2015: no drive cages, built around a water loop."),
  pcCase("k-570x", "Coresail Crystal 570X", 2016, "case-570x", ["atx", "matx", "itx"], "atx", 370, [120, 240, 280, 360], "2016: tempered glass on all four sides."),
  pcCase("k-meshifyc", "Fracture Design Meshify C", 2017, "case-meshifyc", ["atx", "matx", "itx"], "atx", 315, [120, 240, 280, 360], "2017: a faceted mesh front for airflow."),
  pcCase("k-mesh", "Mesh full tower", 2018, "case-mesh", ["atx", "matx", "eatx", "itx"], "atx", 400, [120, 240, 280, 360, 420], "2018: room for 420 mm radiators and the longest cards."),
  pcCase("k-o11", "Lion Li O11 Dynamic", 2018, "case-o11", ["atx", "matx", "eatx", "itx"], "atx", 420, [120, 240, 280, 360], "2018: two glass sides and the supply hidden in a second chamber."),
  pcCase("k-o11xl", "Lion Li O11 Dynamic XL", 2019, "case-o11xl", ["atx", "matx", "eatx", "itx"], "atx", 446, [120, 240, 280, 360, 420], "2019: the same idea, bigger, for E-ATX boards."),
  pcCase("k-nr200", "Cooler Mister NR200", 2020, "case-nr200", ["itx"], "sfx", 330, [120, 240, 280], "2020: a cheap small case that still fits big coolers."),
  pcCase("k-lancool", "Lion Li Lancool II Mesh", 2020, "case-lancool", ["atx", "matx", "eatx", "itx"], "atx", 384, [120, 240, 280, 360], "2020: a mesh front and fans included."),
  pcCase("k-north", "Fracture Design North", 2022, "case-north", ["atx", "matx", "itx"], "atx", 355, [120, 240, 280, 360], "2022: a wooden front panel, like furniture."),
  pcCase("k-y60", "Hype Y60", 2022, "case-y60", ["atx", "matx", "itx"], "atx", 375, [120, 240, 280, 360], "2022: a glass corner showing the card standing upright."),
  pcCase("k-o11v", "Lion Li O11 Vision", 2023, "case-o11v", ["atx", "matx", "itx"], "atx", 455, [120, 240, 280, 360], "2023: glass on three sides with no corner posts."),
  pcCase("k-northxl", "Fracture Design North XL", 2024, "case-northxl", ["atx", "matx", "eatx", "itx"], "atx", 413, [120, 240, 280, 360, 420], "2024: the wooden-front case, bigger."),
  pcCase("k-xt", "Inland XT case", 1983, "case-xt", ["xt"], "xt", 330, [], "1983: the PC's steel box with eight slots and a bay for a hard disk."),
];
// How well each case moves air: it scales what the cooler can handle.
const CASE_AIRFLOW = {
  "k-atdesk": 0.85, "k-attower": 0.9, "k-babyat": 0.85, "k-atxmid": 0.9, "k-matx": 0.85, "k-pc60": 0.95, "k-xaser": 0.95,
  "k-atxfull": 1, "k-stacker": 1.05, "k-sonata": 0.95, "k-btx": 1.1, "k-p180": 1, "k-cosmos": 1, "k-haf932": 1.15, "k-800d": 1.05,
  "k-phantom": 1.05, "k-torture": 1.2, "k-airflow": 1.1, "k-r4": 0.95, "k-900d": 1.1, "k-itx": 0.85, "k-h440": 1, "k-m1": 0.95,
  "k-defines": 1.05, "k-570x": 0.95, "k-meshifyc": 1.12, "k-mesh": 1.15, "k-o11": 1.05, "k-o11xl": 1.08, "k-nr200": 1,
  "k-lancool": 1.12, "k-north": 1.08, "k-y60": 1.0, "k-o11v": 1.05, "k-northxl": 1.1,
};
for (const k of BENCH_CASES) {
  k.airflow = CASE_AIRFLOW[k.id] || 1;
  k.open = k.id === "k-torture";
}

// Math coprocessors for boards with their socket; they speed up a CPU that
// has no floating point of its own.
function fpu(id, name, year, research, socket, spec) {
  return { ...base, id, kind: "fpu", name, year, research, fpu: socket, watts: 2, icon: icon2(id), cost: price(year, 0.2), spec };
}
export const BENCH_FPUS = [
  fpu("f-8087", "Chipwright 8087", 1980, "fpu-8087", "8087", "1980: floating-point math for the 8088 and 8086, about 50 kFLOPS."),
  fpu("f-287", "Chipwright 287", 1982, "fpu-287", "287", "1982: the math partner for the 286."),
  fpu("f-387", "Chipwright 387", 1987, "fpu-387", "387", "1987: the math partner for the 386."),
  fpu("f-fasmath", "Cyclix FasMath 83D87", 1989, "fpu-fasmath", "387", "1989: a faster 387 from Cyclix's first product line."),
];

// --- Stage 3: drives, removable media, network, modems --------------------

// Drives: interface (mfm, ide, sata, nvme), the link it speaks (IDE mode in
// MB/s, SATA generation 1-3, NVMe PCIe generation), its own top speed (MB/s)
// and size (GB). A drive runs at the slowest of itself and the board's port.
function drive(id, name, year, research, iface, link, mbs, gb, spec) {
  return { ...base, id, kind: "drive", name, year, research, iface, link, mbs, gb, bus: iface === "pcie" ? "pcie" : null, watts: 8, icon: icon2(id), cost: price(year, 0.12), spec };
}
export const BENCH_DRIVES = [
  drive("d-st506", "Seabird ST-506", 1980, "drv-st506", "mfm", 0, 0.6, 0.005, "1980: the first 5.25-inch hard disk, 5 MB."),
  drive("d-st225", "Seabird ST-225", 1984, "drv-st225", "mfm", 0, 0.6, 0.02, "1984: 20 MB, the common PC drive of the 1980s."),
  drive("d-ro352", "Rodeo Drives RO352", 1983, "drv-ro352", "mfm", 0, 0.6, 0.01, "1983: the first 3.5-inch hard disk, 10 MB, from a maker gone by 1991."),
  drive("d-cp3044", "Corner CP-3044", 1989, "drv-cp3044", "ide", 16, 1.5, 0.04, "1989: a 40 MB 3.5-inch IDE drive from a maker that merged away in 1996."),
  drive("d-lps540", "Quantumble ProDrive LPS 540", 1994, "drv-lps540", "ide", 16, 5, 0.54, "1994: 540 MB, from a drive maker sold off in 2001."),
  drive("d-caviar", "Wayward Digital Caviar 21600", 1996, "drv-caviar", "ide", 16, 8, 1.6, "1996: 1.6 GB on IDE."),
  drive("d-16gp", "Inland Deskstar 16GP", 1997, "drv-16gp", "ide", 33, 12, 16.8, "1997: 16.8 GB on ATA-33."),
  drive("d-fireball", "Quantumble Fireball Plus KA", 1999, "drv-fireball", "ide", 66, 22, 13.6, "1999: 13.6 GB on ATA-66."),
  drive("d-75gxp", "Inland Deskstar 75GXP", 2000, "drv-75gxp", "ide", 100, 37, 75, "2000: 75 GB on ATA-100, remembered for failing."),
  drive("d-mpg", "Fujisan MPG3409AT", 2000, "drv-mpg", "ide", 100, 30, 40.9, "2000: 40 GB on ATA-100, from a maker that left hard disks in 2009."),
  drive("d-dm9", "Maxtorque DiamondMax Plus 9", 2002, "drv-dm9", "ide", 133, 55, 200, "2002: 200 GB on ATA-133, from a maker bought in 2006."),
  drive("d-raptor", "Wayward Digital Raptor", 2003, "drv-raptor", "sata", 1, 72, 36, "2003: 10,000 rpm on the first SATA, 1.5 Gbit/s."),
  drive("d-7k1000", "Hikari Deskstar 7K1000", 2007, "drv-7k1000", "sata", 2, 85, 1000, "2007: the first 1 TB drive, SATA at 3 Gbit/s."),
  drive("d-spinpoint", "Samsprung SpinPoint F1", 2008, "drv-spinpoint", "sata", 2, 110, 1000, "2008: 1 TB on three platters; the maker sold its disk business in 2011."),
  drive("d-vraptor", "Wayward Digital VelociRaptor", 2008, "drv-vraptor", "sata", 2, 120, 300, "2008: a 2.5-inch 10,000 rpm drive in a heatsink frame."),
  drive("d-3tb", "Seabird Barracuda XT 3TB", 2010, "drv-3tb", "sata", 3, 150, 3000, "2010: 3 TB on SATA at 6 Gbit/s."),
  drive("d-10tb", "Seabird 10TB", 2016, "drv-10tb", "sata", 3, 250, 10000, "2016: helium-filled, 10 TB."),
  drive("d-18tb", "Seabird Exos 18TB", 2020, "drv-18tb", "sata", 3, 270, 18000, "2020: 18 TB."),
  drive("d-24tb", "Seabird 24TB", 2023, "drv-24tb", "sata", 3, 285, 24000, "2023: 24 TB of spinning disk."),
  drive("d-x25m", "Chipwright X25-M", 2008, "ssd-x25m", "sata", 2, 250, 80, "2008: an 80 GB SSD that made spinning disks feel slow."),
  drive("d-vertex", "OCD Storage Vertex", 2009, "ssd-vertex", "sata", 2, 230, 120, "2009: an early SSD from a maker that went bankrupt in 2013."),
  drive("d-840pro", "Samsprung 840 Pro", 2012, "ssd-840pro", "sata", 3, 540, 256, "2012: as fast as 6 Gbit/s SATA allows."),
  drive("d-850evo", "Samsprung 850 Evo", 2014, "ssd-850evo", "sata", 3, 540, 500, "2014: stacked 3D flash on SATA."),
  drive("d-950pro", "Samsprung 950 Pro", 2015, "ssd-950pro", "nvme", 3, 2500, 512, "2015: an M.2 NVMe drive on four PCIe 3.0 lanes."),
  drive("d-900p", "Chipwright Optane 900P", 2017, "ssd-900p", "pcie", 3, 2500, 280, "2017: not flash but a new memory, on a PCIe card; the line ended in 2022."),
  drive("d-mx500", "Critical MX500", 2018, "ssd-mx500", "sata", 3, 560, 1000, "2018: a cheap, popular SATA SSD."),
  drive("d-mp600", "Coresail MP600", 2019, "ssd-mp600", "nvme", 4, 4950, 1000, "2019: one of the first PCIe 4.0 drives, out with the X570 boards."),
  drive("d-970evo", "Samsprung 970 Evo Plus", 2019, "ssd-970evo", "nvme", 3, 3500, 1000, "2019: 3.5 GB/s, the PCIe 3.0 limit."),
  drive("d-980pro", "Samsprung 980 Pro", 2020, "ssd-980pro", "nvme", 4, 7000, 1000, "2020: PCIe 4.0, 7 GB/s."),
  drive("d-sn850", "Wayward Digital Black SN850", 2020, "ssd-sn850", "nvme", 4, 7000, 1000, "2020: PCIe 4.0, 7 GB/s."),
  drive("d-990pro", "Samsprung 990 Pro", 2022, "ssd-990pro", "nvme", 4, 7450, 2000, "2022: 7.45 GB/s."),
  drive("d-t700", "Critical T700", 2023, "ssd-t700", "nvme", 5, 12400, 2000, "2023: PCIe 5.0, 12.4 GB/s, with a big heatsink."),
  drive("d-st412", "Seabird ST-412", 1981, "drv-st412", "mfm", 0, 0.6, 0.01, "1981: 10 MB on 5.25-inch platters, the disk in the Inland PC/XT."),
  drive("d-hardcard", "Plus Developmint Hardcard", 1985, "drv-hardcard", "mfm", 0, 0.5, 0.01, "1985: a 10 MB disk on an ISA card, so a PC needs no drive bay for it."),
  drive("d-7200-10", "Seabird Barracuda 7200.10", 2006, "drv-7200-10", "sata", 2, 78, 750, "2006: 750 GB, the first desktop drive with perpendicular recording."),
];

// Floppy, optical and cartridge drives: how they connect, and a small bonus.
function media(id, name, year, research, iface, bonus, spec) {
  return { ...base, id, kind: "media", name, year, research, iface, bonus, watts: 5, icon: icon2(id), cost: price(year, 0.05), spec };
}
export const BENCH_MEDIA = [
  media("r-8inch", "Inland 8-inch floppy drive", 1971, "store-floppy", "floppy", 0.015, "1971: about 80 KB on a floppy disk eight inches across."),
  media("r-sa800", "Shoegart SA-800", 1973, "med-sa800", "floppy", 0.016, "1973: 8-inch single-sided floppy drive storing 250 KB on soft-sectored disks; the SA-400 later shrank its interface to 5.25 inches."),
  media("r-88dcdd", "Mighty Systems 88-DCDD", 1975, "med-88dcdd", "floppy", 0.017, "1975: 8-inch 310 KB floppy disk drive and S-100 controller built for the Altair 8800."),
  media("r-sa400", "Shoegart SA-400", 1976, "med-sa400", "floppy", 0.018, "1976: the first 5.25-inch floppy drive, from a maker long gone; the Model I ran it from its Expansion Interface."),
  media("r-disk2", "Orchard Disk II", 1978, "med-disk2", "floppy", 0.02, "1978: a 5.25-inch floppy drive, 140 KB a disk."),
  media("r-360k", "5.25-inch 360 KB drive", 1982, "med-360k", "floppy", 0.02, "1982: double-sided disks for the Inland PC."),
  media("r-144", "3.5-inch 1.44 MB drive", 1987, "med-144", "floppy", 0.025, "1987: a disk in a hard shell with a metal shutter."),
  media("r-cd2x", "Creativox CD-ROM 2x", 1993, "med-cd2x", "isa", 0.03, "1993: 650 MB discs, wired to a sound card."),
  media("r-zip", "Ioalpha Zip 100", 1995, "med-zip", "ide", 0.03, "1995: 100 MB cartridges, from a maker long gone."),
  media("r-ez135", "SyQuery EZ135", 1995, "med-ez135", "lpt", 0.028, "1995: 135 MB cartridges on the printer port, from a maker bankrupt in 1998."),
  media("r-jaz", "Ioalpha Jaz", 1996, "med-jaz", "ide", 0.035, "1996: 1 GB removable hard-disk cartridges."),
  media("r-ls120", "Imitation LS-120", 1997, "med-ls120", "ide", 0.03, "1997: 120 MB disks that also read 1.44 MB floppies."),
  media("r-dvd", "DVD-ROM drive", 1997, "med-dvd", "ide", 0.035, "1997: 4.7 GB discs."),
  media("r-cdrw", "CD-RW drive", 1998, "med-cdrw", "ide", 0.035, "1998: discs you could write, wipe and write again."),
  media("r-cd52", "52x CD-ROM drive", 2000, "med-cd52", "ide", 0.035, "2000: about as fast as a spinning disc can go."),
  media("r-dvdrw", "DVD-RW drive", 2003, "med-dvdrw", "ide", 0.038, "2003: writes 4.7 GB discs in both rival formats."),
  media("r-hddvd", "HD DVD drive", 2006, "med-hddvd", "sata", 0.038, "2006: the high-definition disc that lost to Blu-ray in 2008."),
  media("r-bd", "Blu-ray drive", 2006, "med-bd", "sata", 0.04, "2006: 25 GB a layer, read by a blue-violet laser."),
  media("r-datasette", "Commodious Datasette", 1977, "med-datasette", "tape-cbm", 0.008, "1977: programs on ordinary audio cassettes, for Commodious computers only."),
  media("r-ctr41", "Radio Shed CTR-41", 1977, "med-ctr41", "tape", 0.008, "1977: the cassette recorder sold with the Model I; a plain recorder fits others too."),
  media("r-atari410", "Atomari 410 Program Recorder", 1979, "med-atari410", "tape-atari", 0.008, "1979: a cassette drive on the Atomari's SIO port."),
  media("r-810", "Atomari 810", 1979, "med-810", "sio", 0.02, "1979: 88 KB on a 5.25-inch disk, chained on the Atomari's SIO port."),
  media("r-1541", "Commodious 1541", 1982, "med-1541", "iec", 0.02, "1982: 170 KB a disk on the serial bus, with its own 6502 inside; slow, and everywhere."),
  media("r-12mb", "Inland 1.2 MB drive", 1984, "med-12mb", "floppy", 0.022, "1984: high-density 5.25-inch disks for the PC/AT."),
  media("r-usbkey", "Inland 8 MB USB key", 2000, "med-usbkey", "usb", 0.025, "2000: 8 MB of flash on a USB plug, one of the first USB keys."),
];

// Network cards plug into a bus; modems sit on the serial port.
function net(id, name, year, research, bus, bonus, spec) {
  return { ...base, id, kind: "net", name, year, research, bus, bonus, watts: 5, icon: icon2(id), cost: price(year, 0.06), spec };
}
function modem(id, name, year, research, bonus, spec) {
  return { ...base, id, kind: "modem", name, year, research, bonus, watts: 3, icon: icon2(id), cost: price(year, 0.04), spec };
}
export const BENCH_NET = [
  net("n-3c501", "Tricycle Networks EtherLink", 1982, "net-3c501", "isa8", 0.02, "1982: Ethernet on an 8-bit card, from a maker gone since 2010."),
  net("n-3c503", "Tricycle Networks EtherLink II", 1988, "net-3c503", "isa8", 0.025, "1988: 8-bit ISA 10 Mbit/s coaxial Ethernet card (3C503) that replaced the 3C501 as the staple office LAN card."),
  net("n-tokenring", "Inland Token Ring card", 1985, "net-tokenring", "isa8", 0.02, "1985: a network that passed a token from machine to machine; Ethernet won."),
  net("n-3c509", "Tricycle Networks EtherLink III", 1994, "net-3c509", "isa16", 0.03, "1994: the ISA network card nearly every office had."),
  net("n-3c595", "Tricycle Networks Fast EtherLink", 1995, "net-100", "pci", 0.04, "1995: 100 Mbit/s on PCI."),
  net("n-pro1000", "Chipwright PRO/1000", 1998, "net-pro1000", "pci", 0.045, "1998: gigabit Ethernet on PCI, over fiber; copper PRO/1000 cards came in 2000."),
  net("n-orinoco", "Lucid Orinoco", 1999, "net-orinoco", "pci", 0.04, "1999: 11 Mbit/s Wi-Fi, from a maker gone by 2006."),
  net("n-wmp54g", "Blinksys WMP54G", 2003, "net-wmp54g", "pci", 0.045, "2003: 54 Mbit/s Wi-Fi in a PCI slot."),
  net("n-killer", "Sasquatch Networks Killer NIC", 2006, "net-killer", "pci", 0.045, "2006: a network card with its own processor, for gamers."),
  net("n-7260", "Chipwright 7260 Wi-Fi", 2013, "net-ac", "pcie", 0.05, "2013: Wi-Fi 5, 867 Mbit/s."),
  net("n-aqc107", "Aquarium AQC107", 2017, "net-aqc107", "pcie", 0.06, "2017: 10 Gbit/s Ethernet, from a chip maker bought in 2019."),
  net("n-ax200", "Chipwright AX200", 2019, "net-ax", "pcie", 0.06, "2019: Wi-Fi 6."),
  net("n-be200", "Chipwright BE200", 2024, "net-be", "pcie", 0.065, "2024: Wi-Fi 7."),
  net("n-80103a", "Hayseed 80-103A", 1977, "net-80103a", "s100", 0.006, "1977: a 300 bit/s modem on an S-100 card, from a maker gone by 1999."),
  net("n-ethertalknb", "Orchard EtherTalk NB Card", 1987, "net-ethertalknb", "nubus", 0.02, "1987: Ethernet for the Mac II on a NuBus card, with thin coax and a 15-pin transceiver port."),
  net("n-tradapter", "Inland Token-Ring Network Adapter/A", 1987, "net-tradapter", "mca", 0.02, "1987: a 4 Mbit/s token ring card for the PS/2's Micro Channel, with 16 KB of its own memory."),
  net("n-micromodem", "Hayseed Micromodem II", 1979, "net-micromodem", "apple", 0.008, "1979: a 300 bit/s modem card for the Orchard II that plugged straight into the phone line."),
  net("n-localtalk", "Orchard LocalTalk", 1985, "net-localtalk", "mac", 0.012, "1985: a 230 kbit/s network for Macintoshes and printers, on the serial port."),
  net("n-ne2000", "Novella NE2000", 1987, "net-ne2000", "isa16", 0.025, "1987: a cheap 16-bit Ethernet card that nearly every clone copied."),
];
export const BENCH_MODEMS = [
  modem("o-300", "Hayseed Smartmodem 300", 1981, "mod-300", 0.01, "1981: 300 bit/s; programs could dial it, from a maker gone by 1999."),
  modem("o-1200", "Hayseed Smartmodem 1200", 1982, "mod-1200", 0.012, "1982: 1,200 bit/s."),
  modem("o-2400", "Hayseed Smartmodem 2400", 1985, "mod-2400", 0.015, "1985: 2,400 bit/s."),
  modem("o-14k", "Uncle Sam Robotics Sportster 14,400", 1991, "mod-14k", 0.02, "1991: V.32bis, 14,400 bit/s."),
  modem("o-28k", "Uncle Sam Robotics Sportster 28,800", 1994, "mod-28k", 0.025, "1994: V.34, 28,800 bit/s."),
  modem("o-56k", "Uncle Sam Robotics 56K", 1998, "mod-56k", 0.03, "1998: V.90, the fastest a phone line carries."),
  modem("o-cat", "Novacat CAT", 1977, "mod-cat", 0.006, "1977: a 300 baud acoustic coupler: the phone handset sat in two rubber cups."),
  Object.assign(modem("o-vicmodem", "Commodious VICModem", 1982, "mod-vicmodem", 0.008, "1982: a 300 bit/s modem on the user port, under $100; it needs a Commodious."), { port: "cbm" }),
  modem("o-hst", "Uncle Sam Robotics Courier HST", 1986, "mod-hst", 0.018, "1986: 9,600 bit/s in one direction on its own HST scheme; the bulletin-board favorite."),
];

// --- Stage 4: coolers -------------------------------------------------------

// Air coolers and AIOs: the sockets their mounting kits fit, how much heat
// they move (cap, watts), and their height or radiator size, which the case
// has to take. CPUs up to the 386 needed no cooler.
function cooler(id, name, year, research, sockets, cap, height, spec) {
  return { ...base, id, kind: "cooler", name, year, research, sockets, cap, height, watts: 3, icon: icon2(id), cost: price(year, 0.06), spec };
}
function aio(id, name, year, research, sockets, cap, radiator, spec) {
  return { ...base, id, kind: "cooler", aio: true, name, year, research, sockets, cap, radiator, height: 30, watts: 8, icon: icon2(id), cost: price(year, 0.1), spec };
}
const LGA_OLD = ["lga775", "lga1366", "lga1156", "lga1155", "lga1150"];
const LGA_NEW = ["lga1151", "lga1151v2", "lga1700", "lga1851"];
export const BENCH_COOLERS = [
  cooler("h-clip", "Clip-on heatsink", 1989, "cool-sink", ["386", "486"], 10, 20, "1989: an aluminium block clipped to the chip, no fan."),
  cooler("h-486fan", "486DX2 heatsink and fan", 1992, "cool-486fan", ["486"], 18, 28, "1992: clip-on aluminum finned heatsink topped with a 40 mm fan to keep clock-doubled 486DX2 chips cool."),
  cooler("h-586fan", "586 heatsink and fan", 1993, "cool-586fan", ["486", "socket4", "nx586", "socket7", "socket8"], 35, 40, "1993: a small fan on a heatsink, which the 586 needed."),
  cooler("h-slot", "Slot cartridge cooler", 1997, "cool-slot", ["slot1", "slota"], 60, 40, "1997: a heatsink and fans bolted to the CPU cartridge."),
  cooler("h-orb", "Thermalbake Golden Orb", 1999, "cool-orb", ["socket7", "s370", "socketa"], 70, 45, "1999: a round gold heatsink with a fan sunk in the middle."),
  cooler("h-pal8045", "Beta Nova PAL8045", 2000, "cool-pal8045", ["socketa", "s478"], 95, 60, "2000: a tall copper-based heatsink for Socket A, from a maker long gone."),
  cooler("h-cnps7000", "Zillman CNPS7000", 2003, "cool-cnps7000", ["socketa", "s478", "s754", "s939", "lga775"], 115, 105, "2003: a copper flower of fins, from a maker that went bankrupt in 2014."),
  cooler("h-cnps9500", "Zillman CNPS9500", 2006, "cool-cnps9500", ["s754", "s939", "am2", "lga775"], 150, 125, "2006: figure-eight copper heatpipes feeding a radial flower of fins around a quiet 92 mm fan."),
  cooler("h-ninja", "Sickle Ninja", 2005, "cool-ninja", ["s754", "s939", "lga775", "am2"], 130, 155, "2005: a heatpipe tower quiet enough to run with no fan."),
  cooler("h-212", "Cooler Mister Hyper 212", 2008, "cool-212", ["lga775", "lga1366", "lga1156", "am2", "am3"], 150, 160, "2008: a cheap heatpipe tower that sold for over a decade."),
  cooler("h-d14", "Nocturne NH-D14", 2009, "cool-d14", [...LGA_OLD, "am2", "am3", "lga1151", "lga1151v2", "lga1200", "am4"], 190, 160, "2009: two towers and two fans; new mounting kits kept it going."),
  cooler("h-d15", "Nocturne NH-D15", 2014, "cool-d15", ["lga1155", "lga1150", "lga1366", ...LGA_NEW, "am3", "am4", "am5"], 220, 165, "2014: the big twin tower many water coolers couldn't beat."),
  cooler("h-tr4", "Nocturne NH-U14S TR4-SP3", 2017, "cool-tr4", ["tr4"], 250, 165, "2017: a cold plate as big as the Threadripper chip."),
  cooler("h-wraith", "Alder Wraith Prism", 2018, "cool-wraith", ["am4", "am5"], 105, 90, "2018: the boxed cooler that came with the 2700X, with a lit ring."),
  cooler("h-drp4", "Be Calm Dark Rock Pro 4", 2018, "cool-drp4", ["lga1150", "lga1151", "lga1151v2", "lga1200", "lga1700", "am4", "am5"], 240, 163, "2018: a black twin tower built to be quiet."),
  cooler("h-pa120", "Thermalwrite Peerless Assassin 120", 2021, "cool-pa120", ["lga1151v2", "lga1200", "lga1700", "lga1851", "am4", "am5"], 245, 155, "2021: a cheap twin tower that cooled like the dear ones."),
  cooler("h-d15g2", "Nocturne NH-D15 G2", 2024, "cool-d15g2", ["lga1700", "lga1851", "am4", "am5"], 260, 168, "2024: the twin tower redone for hotter chips."),
  aio("a-h50", "Coresail H50", 2009, "cool-h50", ["lga775", "lga1366", "lga1156", "lga1155", "am2", "am3"], 150, 120, "2009: a sealed water loop with a 120 mm radiator, nothing to fill."),
  aio("a-h100", "Coresail H100", 2011, "cool-h100", ["lga775", "lga1366", "lga1156", "lga1155", "lga1150", "am3"], 220, 240, "2011: a 240 mm radiator."),
  aio("a-x61", "Nexzy Kraken X61", 2014, "cool-x61", ["lga1150", "lga1155", "lga1151", "lga1366", "am3"], 250, 280, "2014: a 280 mm radiator."),
  aio("a-h150", "Coresail H150i Pro", 2018, "cool-h150", ["lga1150", "lga1151", "lga1151v2", "lga1200", "am4", "tr4"], 300, 360, "2018: a 360 mm radiator."),
  aio("a-lf420", "Antarctic Liquid Freezer II 420", 2019, "cool-lf420", ["lga1151", "lga1151v2", "lga1200", "lga1700", "am4", "am5", "tr4"], 350, 420, "2019: a 420 mm radiator with a fan on the pump for the board."),
  aio("a-x73", "Nexzy Kraken X73", 2019, "cool-x73", ["lga1151v2", "lga1200", "lga1700", "am4", "am5", "tr4"], 300, 360, "2019: a 360 mm radiator."),
  aio("a-lf3", "Antarctic Liquid Freezer III 360", 2024, "cool-lf3", ["lga1700", "lga1851", "am4", "am5"], 330, 360, "2024: a 360 mm radiator with a contact frame for LGA1700."),
  cooler("h-systemsaver", "Kenwick System Saver", 1981, "cool-systemsaver", ["6502"], 4, 0, "1981: a fan and surge protector that clipped to the side of an Orchard II."),
  cooler("h-vapochill", "Aseptic VapoChill", 2001, "cool-vapochill", ["socketa", "s478", "slot1"], 200, 60, "2001: a case with a compressor that chills the CPU below freezing, the first phase-change cooler sold for PCs."),
];

// --- Stage 5: cache modules --------------------------------------------------
// Some Pentium boards left the second-level cache to a module in a COAST
// slot ("cache on a stick"). Once the cache moved onto the CPU, the slot went.
function cache(id, name, year, research, kb, bonus, spec) {
  return { ...base, id, kind: "cache", name, year, research, kb, bonus, icon: icon2(id), cost: price(year, 0.04), retiredBy: "board-440bx", spec };
}
export const BENCH_CACHES = [
  cache("q-coast256", "256 KB COAST module", 1995, "cache-coast256", 256, 0.04, "1995: pipeline-burst cache on a little card that stands in the board."),
  cache("q-coast512", "512 KB COAST module", 1996, "cache-coast512", 512, 0.06, "1996: twice the cache, for boards that took the bigger module."),
  cache("q-ext80", "Orchard Extended 80-Column Card", 1983, "cache-ext80", 64, 0.02, "1983: 64 KB more and 80-column text, in the Orchard IIe's auxiliary slot."),
];
const COAST = ["b-430fx", "b-430tx"];
for (const b of BENCH_BOARDS) b.coast = COAST.includes(b.id);
// The IIe's card goes in its auxiliary slot, not a COAST slot, and stayed on sale.
for (const k of BENCH_COOLERS) {
  if (k.sockets.includes("socket7") && !k.sockets.includes("socket5")) k.sockets.push("socket5");
  if (k.sockets.includes("386") && !k.sockets.includes("386sx")) k.sockets.push("386sx");
  // The System Saver kept the Orchard II cool and its power clean: a little steadier.
  if (k.id === "h-systemsaver") k.bonus = 0.01;
}
for (const q of BENCH_CACHES) if (q.id === "q-ext80") Object.assign(q, { slot: "aux", retiredBy: null });

// --- Stage 5: odd expansion cards --------------------------------------------
// Cards for one job each: a TV tuner, a RAID controller, a physics chip, a
// game capture card. Two fit in the spare slots; each adds a little.
function addin(id, name, year, research, bus, bonus, job, spec) {
  return { ...base, id, kind: "addin", name, year, research, bus, bonus, job, watts: 10, icon: icon2(id), cost: price(year, 0.06), spec };
}
export const BENCH_ADDINS = [
  addin("x-wintv", "Hoppage WinTV", 1993, "add-wintv", "isa16", 0.005, "tv", "1993: TV in a window on the desktop, from an analog tuner."),
  addin("x-wintvpci", "Hoppage WinTV PCI", 1997, "add-wintvpci", "pci", 0.006, "tv", "1997: the TV card moved to PCI and could record to disk."),
  addin("x-fasttrak", "Pinky Promise FastTrak66", 1999, "add-fasttrak", "pci", 0.01, "raid", "1999: two IDE disks as one, striped for speed or mirrored for safety."),
  addin("x-physx", "Ageless PhysX P1", 2006, "add-physx", "pci", 0.015, "physics", "2006: a chip just for game physics; Raster bought the maker in 2008 and moved it onto graphics cards."),
  addin("x-raid5805", "Adaptoid RAID 5805", 2008, "add-raid5805", "pcie", 0.012, "raid", "2008: eight SATA disks on one card, with its own cache memory."),
  addin("x-wintvhd", "Hoppage WinTV-HVR-2250", 2009, "add-wintvhd", "pcie", 0.006, "tv", "2009: two digital TV tuners after the analog shutoff."),
  addin("x-hd60", "El Perro HD60 Pro", 2015, "add-hd60", "pcie", 0.008, "capture", "2015: records and streams a console's 1080p picture."),
  addin("x-4k60", "El Perro 4K60 Pro", 2018, "add-4k60", "pcie", 0.01, "capture", "2018: captures 4K at 60 frames a second."),
  addin("x-88sio", "Mighty Systems 88-SIO", 1975, "add-88sio", "s100", 0.006, "serial", "1975: an S-100 serial port, so the Altair could talk to a terminal."),
  addin("x-trsei", "Radio Shed Expansion Interface", 1978, "add-trsei", "trs80", 0.012, "expand", "1978: up to 32 KB more, a floppy controller and a printer port for the Model I, which needs it before it takes a floppy drive."),
  Object.assign(addin("x-langcard", "Orchard Language Card", 1979, "add-langcard", "apple", 0.01, "mem", "1979: 16 KB in slot 0, taking the Orchard II to 64 KB, sold with Pascal."), { researchTab: "memory" }),
  addin("x-softcard", "Microsquish Z-80 SoftCard", 1980, "add-softcard", "apple", 0.012, "cpu", "1980: a Z80 on a card so the Orchard II ran CP/M; Microsquish's best seller that year."),
  addin("x-sixpak", "Aster Research SixPakPlus", 1983, "add-sixpak", "isa8", 0.012, "multi", "1983: memory to 384 KB, a clock, serial, printer and game ports on one card."),
  // A MIDI interface belongs with the sound cards, not the other add-in cards on BOARDS.
  Object.assign(addin("x-mpu401", "Rolando MPU-401", 1984, "add-mpu401", "isa8", 0.005, "midi", "1984: a MIDI interface: a box and an 8-bit card, the standard for years."), { researchTab: "sound" }),
  addin("x-aboveboard", "Chipwright Above Board", 1985, "add-aboveboard", "isa8", 0.01, "ems", "1985: expanded memory past 640 KB, paged in a window at a time."),
  addin("x-aha1540", "Adaptoid AHA-1540", 1987, "add-aha1540", "isa16", 0.012, "scsi", "1987: a 16-bit SCSI card that moved data without the CPU."),
  // Follow-up NuBus and Micro Channel storage/SCSI cards left out of #268.
  // PLI has no approved parody yet, so QuickSCSI uses its real model name.
  Object.assign(addin("x-mcascsi", "Inland Micro Channel SCSI Adapter", 1990, "add-mcascsi", "mca", 0.012, "scsi", "1990: bus-mastering 16-bit Micro Channel SCSI adapter at 5 MB/s for up to seven drives on PS/2 systems."), { researchTab: "storage" }),
  Object.assign(addin("x-quickscsi", "QuickSCSI NuBus SCSI card", 1990, "add-quickscsi", "nubus", 0.012, "scsi", "1990: NuBus SCSI accelerator card with DMA and caching up to 4.4 MB/s for Macintosh II drives."), { researchTab: "storage" }),
];
// The PhysX chip went out of production when its maker's buyer put it on
// graphics cards.
BENCH_ADDINS.find((x) => x.id === "x-physx").retiredBy = "vid-gtx280";

// --- Two graphics cards: Duet and CrossFlame ---------------------------------
// From 2004 two matching cards could share the work: Raster's Duet, then
// Raster Link on the 2018 cards, and Artix's CrossFlame, which from 2013 ran over
// PCI Express with no bridge (XDMA). The board had to support it, and the
// gain shrank as games and drivers stopped caring; the 2020 cards dropped it.
const MULTI = {
  "v-6800": "sli", "v-8800": "sli", "v-gtx280": "sli", "v-gtx480": "sli", "v-gtx680": "sli", "v-gtx980": "sli", "v-1080": "sli", "v-2080": "nvlink",
  "v-x1800": "cf", "v-4870": "cf", "v-5870": "cf", "v-7970": "cf", "v-zaffre280x": "cf", "v-290x": "xdma", "v-vega64": "xdma",
};
for (const card of BENCH_CARDS) card.multi = MULTI[card.id] || null;
const BOTH = ["b-x58", "b-x58c", "b-p55", "b-p67", "b-z68", "b-z77", "b-z87", "b-z97", "b-z170", "b-z270", "b-z370", "b-z390", "b-990fx",
  "b-x370", "b-x470", "b-x570", "b-x399", "b-zenith", "b-z690", "b-z690d4", "b-z790", "b-x670e", "b-z890", "b-z490", "b-z590"];
const CF_ONLY = ["b-p35", "b-790fx", "b-x48", "b-890fx", "b-b350", "b-b450", "b-b550", "b-p45", "b-790fx-am3"];
for (const b of BENCH_BOARDS) b.multi = BOTH.includes(b.id) ? ["sli", "cf"] : CF_ONLY.includes(b.id) ? ["cf"] : b.id === "b-lanparty" ? ["sli"] : [];
// Which board support a card's link needs.
export const MULTI_FAMILY = { sli: "sli", nvlink: "sli", cf: "cf", xdma: "cf" };
function bridge(id, name, year, research, links, retiredBy, spec) {
  return { ...base, id, kind: "bridge", name, year, research, links, retiredBy, icon: icon2(id), cost: price(year, 0.01), spec };
}
export const BENCH_BRIDGES = [
  bridge("br-sli", "Raster Duet bridge", 2004, "bridge-sli", ["sli"], "bridge-nvlink", "2004: a little board across the tops of two cards so they can split each frame."),
  bridge("br-cf", "Artix CrossFlame bridge", 2006, "bridge-cf", ["cf"], "vid-290x", "2006: the ribbon bridge that came with the X1950 Pro; the 2005 cards needed a master card and an outside cable, and from 2013 the cards talked over PCI Express instead."),
  bridge("br-hbsli", "Raster Duet HB bridge", 2016, "bridge-hbsli", ["sli"], "bridge-nvlink", "2016: a stiffer, faster Duet bridge for the 1080; the old one held it back at high resolutions."),
  bridge("br-nvlink", "Raster Link bridge", 2018, "bridge-nvlink", ["nvlink"], "vid-4090", "2018: a much faster link for the 2080; the 2022 cards dropped two-card play altogether."),
];

// --- Stage 5: monitors ----------------------------------------------------
// A monitor shows only so much: past its resolution and refresh rate, a
// faster card is wasted (cap, on the graphics scale). It needs a port in
// common with the card: digital TTL (MDA, CGA, EGA), analog VGA, DVI, HDMI
// or DisplayPort.
function monitor(id, name, year, research, ports, cap, spec) {
  return { ...base, id, kind: "monitor", name, year, research, ports, cap, icon: icon2(id), cost: price(year, 0.12), spec };
}
export const BENCH_MONITORS = [
  monitor("y-5151", "Inland 5151 display", 1981, "mon-5151", ["ttl"], 0.7, "1981: green text on black, 80 columns, for the Monochrome Display Adapter."),
  monitor("y-5153", "Inland 5153 color display", 1983, "mon-5153", ["ttl"], 0.8, "1983: sixteen colors for CGA."),
  monitor("y-5154", "Inland 5154 enhanced display", 1984, "mon-5154", ["ttl"], 1.1, "1984: 640 by 350 for EGA."),
  monitor("y-8513", "Inland 8513 color display", 1987, "mon-8513", ["vga"], 1.6, "1987: the first VGA monitor, analog, 640 by 480."),
  monitor("y-ms3d", "Nexec MultiSync 3D", 1989, "mon-ms3d", ["vga"], 2.8, "1989: locks onto any refresh rate, up to 1024 by 768."),
  monitor("y-17sf", "Sonya Multiscan 17sf", 1995, "mon-17sf", ["vga"], 4.4, "1995: a 17-inch Trinitron tube, flat from top to bottom."),
  monitor("y-fw900", "Sonya GDM-FW900", 2000, "mon-fw900", ["vga"], 8, "2000: a 24-inch widescreen tube weighing 42 kg, still sought after."),
  monitor("y-2001fp", "Dellwood 2001FP", 2003, "mon-2001fp", ["vga", "dvi"], 10, "2003: a 20-inch flat panel at 1600 by 1200."),
  monitor("y-3007", "Dellwood 3007WFP", 2006, "mon-3007", ["dvi"], 17, "2006: 30 inches at 2560 by 1600, over a dual-link DVI cable only."),
  monitor("y-vg236h", "Abacus VG236H", 2010, "mon-vg236h", ["dvi", "hdmi"], 20, "2010: 120 Hz, sold with 3D glasses."),
  monitor("y-pg278q", "Abacus ROC Swift PG278Q", 2014, "mon-pg278q", ["dp"], 26, "2014: 1440p at 144 Hz with G-Sync, DisplayPort only."),
  monitor("y-p2715q", "Dellwood P2715Q", 2015, "mon-p2715q", ["hdmi", "dp"], 28, "2015: a cheap 27-inch 4K screen at 60 Hz."),
  monitor("y-pg27uq", "Abacus ROC Swift PG27UQ", 2018, "mon-pg27uq", ["hdmi", "dp"], 34, "2018: 4K at 144 Hz with HDR, and a fan inside."),
  monitor("y-aw3423", "Martianware AW3423DW", 2022, "mon-aw3423", ["hdmi", "dp"], 42, "2022: a curved quantum-dot OLED at 175 Hz."),
  monitor("y-pg32", "Abacus ROC Swift PG32UCDM", 2024, "mon-pg32", ["hdmi", "dp"], 48, "2024: 4K OLED at 240 Hz."),
  monitor("y-adm3a", "Leer Seagull ADM-3A", 1976, "mon-adm3a", ["serial"], 0.6, "1976: a 12-inch video terminal, 80 by 24, $995 built; how an Altair got a screen."),
  monitor("y-trsvd", "Radio Shed Video Display", 1977, "mon-trsvd", ["composite"], 0.6, "1977: a monitor rebuilt from a 12-inch black-and-white CRT television."),
  monitor("y-supermod", "Mod Squad Sup'R'Mod II", 1978, "mon-supermod", ["composite"], 0.5, "1978: turns composite video into TV channel 33, $29.95; most homes' first screen."),
  monitor("y-mon3", "Orchard Monitor III", 1980, "mon-mon3", ["composite"], 0.7, "1980: a 12-inch green-phosphor monitor for crisp text."),
  monitor("y-1701", "Commodious 1701", 1983, "mon-1701", ["composite"], 0.75, "1983: a 13-inch color monitor with composite and luma/chroma inputs."),
  monitor("y-multisync", "Nexec MultiSync", 1985, "mon-multisync", ["ttl"], 1.25, "1985: the first multiscan monitor: CGA, EGA and PGC on one screen."),
  monitor("y-1084s", "Commodious 1084S", 1987, "mon-1084s", ["composite", "ttl"], 1.3, "1987: a 14-inch stereo color monitor, the usual screen for an Amiga."),
];
// A display of its own on a computer that otherwise used the family TV: a
// little clearer, so a little more done.
const SCREEN_BONUS = { "y-adm3a": 0.03, "y-trsvd": 0.02, "y-supermod": 0.01, "y-mon3": 0.03, "y-1701": 0.04, "y-8513": 0.04, "y-1084s": 0.04 };
for (const m of BENCH_MONITORS) if (SCREEN_BONUS[m.id]) m.bonus = SCREEN_BONUS[m.id];
// The ports on each card, as on the real ones: TTL until VGA (1987); VGA
// until the 2016 cards dropped it; DVI from 2000 to 2016; HDMI from 2009;
// DisplayPort from the 2009 Radeon (most cards from 2012).
for (const card of BENCH_CARDS) {
  const y = card.year;
  const ports = [];
  if (["s100", "apple"].includes(card.bus)) ports.push("composite");
  else if (y < 1987) ports.push("ttl");
  if (y >= 1987 && y <= 2015) ports.push("vga");
  if (y >= 2000 && y <= 2016) ports.push("dvi");
  if (y >= 2009) ports.push("hdmi");
  if (y >= 2012 || card.id === "v-5870") ports.push("dp");
  card.ports = ports;
}
// Boards with graphics on the CPU: VGA, DVI and HDMI to 2016, then HDMI and
// DisplayPort.
for (const b of BENCH_BOARDS) b.ports = b.year >= 2017 ? ["hdmi", "dp"] : b.year >= 2011 ? ["vga", "dvi", "hdmi"] : [];

// Formats and networks that lost: out of production once the winner is
// researched. BTX boards and cases stopped around 2008.
const LOST_TO = { "r-hddvd": "med-bd", "n-tokenring": "net-100", "b-915btx": "case-haf932", "k-btx": "case-haf932" };

export const BENCH_PARTS = [...BENCH_BOARDS, ...BENCH_CPUS, ...BENCH_STICKS, ...BENCH_CACHES, ...BENCH_CARDS, ...BENCH_MONITORS, ...BENCH_BRIDGES, ...BENCH_ACCELS, ...BENCH_ADDINS, ...BENCH_SOUND, ...BENCH_PSUS, ...BENCH_CASES, ...BENCH_FPUS, ...BENCH_DRIVES, ...BENCH_MEDIA, ...BENCH_NET, ...BENCH_MODEMS, ...BENCH_COOLERS];
// The most memory these boards really took, in MB, however it is split.
const MEM_CAP = { "b-deskpro": 10, "b-a310": 4, "b-a1200": 10, "b-a2000": 9, "b-a4000": 16, "b-nextcube": 64 };
for (const b of BENCH_BOARDS) if (MEM_CAP[b.id]) b.memCap = MEM_CAP[b.id];
for (const part of BENCH_PARTS) if (LOST_TO[part.id]) part.retiredBy = LOST_TO[part.id];
// Borrowed placeholder icons for the follow-up NuBus/MCA cards and Home PC R&D
// gap parts (public/icons/ is untouched by this pass; replace in a future v5 art pass).
const PLACEHOLDER_ICONS = {
  "s-audiomedia": "/icons/bench/s-lapc.png",
  "s-sbmcv": "/icons/bench/s-sb.png",
  "x-mcascsi": "/icons/bench/x-aha1540.png",
  "x-quickscsi": "/icons/bench/x-aha1540.png",
  "p-ps2-80": "/icons/bench/p-at150.png",
  "p-atx235": "/icons/bench/p-atx250.png",
  "r-sa800": "/icons/bench/r-8inch.png",
  "r-88dcdd": "/icons/bench/r-8inch.png",
  "n-3c503": "/icons/bench/n-3c501.png",
  "h-486fan": "/icons/bench/h-clip.png",
  "h-cnps9500": "/icons/bench/h-cnps7000.png",
};
for (const part of BENCH_PARTS) if (PLACEHOLDER_ICONS[part.id]) part.icon = PLACEHOLDER_ICONS[part.id];
// Parts added from the 2026 hardware audit. Their icons are first drafts
// (placeholders until a reference-photo detail pass).
export const AUDIT_PARTS = new Set([
  "v-mda", "b-altair680", "b-orchard1", "b-pet", "b-ti994", "b-atari800", "b-trs80m3", "b-vic20", "b-c64", "b-orchard2e", "b-5160", "b-deskpro86", "b-mac128", "b-amiga1000", "b-520st", "b-ps2m30", "b-deskpro386s", "b-deskpro486", "b-430nx", "b-820", "c-6800", "c-tms9900", "c-8086", "c-68000", "c-6510", "c-v20", "c-386sx", "c-486sx", "c-p54c", "m-2102", "m-4096", "m-simm256", "m-rimm800", "p-xt130", "k-xt", "v-vdm1", "v-dazzler", "v-videoterm", "v-colorplus", "y-adm3a", "y-trsvd", "y-supermod", "y-mon3", "y-1701", "y-multisync", "s-typetalk", "s-echo2", "s-mockingboard", "s-cms", "s-mt32", "x-88sio", "x-trsei", "x-langcard", "x-softcard", "x-sixpak", "x-mpu401", "x-aboveboard", "x-aha1540", "r-datasette", "r-ctr41", "r-atari410", "n-80103a", "n-micromodem", "n-localtalk", "n-ne2000", "o-cat", "q-ext80", "h-systemsaver",
  // Second audit, P1.
  "p-atx12v", "m-2107", "m-tms4030", "m-4027", "m-4mcd", "m-16mcs", "b-1040st", "b-420tx", "b-4dx2", "b-800xl", "b-850", "b-a1200", "b-a310", "b-a500", "b-bbcb", "b-bp6", "b-c128", "b-coco", "b-cpc464", "b-iigs", "b-imac", "b-imsai", "b-lisa", "b-mac2", "b-macplus", "b-neat", "b-orchard2p", "b-osborne", "b-pc1512", "b-pc9801", "b-pcjr", "b-pm6100", "b-portable", "b-ps2m50", "b-tandy1000", "b-ti994a", "b-turbopc", "b-zx80", "b-zx81", "b-zxspectrum", "c-486dx2", "c-65c816", "c-68020", "c-68030", "c-68040", "c-6809", "c-8502", "c-am5x86", "c-arm2", "c-p3-1000", "c-ppc601", "c-ppc750", "d-7200-10", "d-hardcard", "d-st412", "h-vapochill", "o-hst", "o-vicmodem", "r-12mb", "r-1541", "r-810", "r-usbkey", "s-sc55", "v-4870", "v-millennium", "v-ti4600", "y-1084s",
]);

// R&D a second for each point of CPU perf at full memory. Tuned in the
// simulation so the bench adds about a tenth of what the research servers make.
export const BENCH_RD = 0.03;
