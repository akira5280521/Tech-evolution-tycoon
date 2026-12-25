// Timed research, paid in R&D points: the one research currency (state.data),
// made only by research machines (the starter punch-card machine, the server
// plant and the PC bench); eras stopped making them in 0.0.29. Projects keep
// running while the app is closed; earnings while away are at the away rate. A project can start only after the
// company's newest era is at least as new as the project's real year, and
// after its prerequisite is done. Locked rows say "Requires 2020", never an
// era name.
//
// CPU and GPU pay bonuses still follow how many of that row you own, and
// also this list once researchDone is present. The first generation of a row
// stays free so a new microprocessor works before any project.

import { BUSINESSES } from "./gameConfig.js";
import { companyCaps } from "./company.js";
import { GENERATIONS } from "./generations.js";
import { PARTS, benchJob, benchStock, liveCounts, pushHeadline, readFacilities, serverStock, starterRate } from "./facilities.js";
import { playerYear } from "./eraYear.js";
import { AWAY_SHIFTS, awayShifts } from "./empire.js";
import { calendarYearAt } from "./calendar.js";
import { RELEASE_MONTH, monthName } from "./releaseMonths.js";
import { earthBiz } from "./world.js";
import { moonResearchMult } from "./moonRocks.js";

export { playerYear };

export const RESEARCH_TABS = [
  { id: "cpu", label: "CPU" },
  { id: "gpu", label: "GPU" },
  { id: "memory", label: "MEMORY" },
  { id: "storage", label: "STORAGE" },
  { id: "cooling", label: "COOLING" },
  { id: "power", label: "POWER" },
  { id: "network", label: "NETWORK" },
  { id: "servers", label: "SERVERS" },
  { id: "boards", label: "BOARDS" },
  { id: "sound", label: "SOUND" },
  { id: "cases", label: "CASES" },
];



// R&D points a second per unit of server work. The starter punch-card
// machine makes a flat 0.001 a second each (up to 6); one Irwell Mark 1
// (work 2) makes 0.01, so the servers soon outclass it.
const RD_PER_WORK = 0.005;
const RD_CAP = 1e9;
// Project price in R&D points: the table's rd x RD_COST_SCALE, doubling every
// RD_DOUBLING_YEARS of the project's year, so later chips cost more as the
// servers grow. 4004 = 67, 486 = 539, DDR = 768, the 2017-19 projects about
// 3,400-4,200; 53,433 for all 47.
export const RD_COST_SCALE = 8;
const RD_BASE_YEAR = 1970;
const RD_DOUBLING_YEARS = 15;

// What a TECH project costs this player: its cost less the Moon Rocks
// R&D COSTS track (moonRocks.js). Old refunds keep researchCost.
export function researchPrice(state, entry) {
  return Math.round(researchCost(entry) * moonResearchMult(state));
}

export function researchCost(entry) {
  if (!entry) return 0;
  // A few early teaching projects set a fixed cost so the first research
  // is reachable with the starter machine, instead of the later-year curve.
  if (Number.isFinite(entry.fixedCost) && entry.fixedCost > 0) return Math.round(entry.fixedCost);
  const year = Number(entry.year) || RD_BASE_YEAR;
  return Math.round((entry.rd || 0) * RD_COST_SCALE * Math.pow(2, (year - RD_BASE_YEAR) / RD_DOUBLING_YEARS));
}

function item(row) {
  return row;
}

// A project may name one prerequisite or a list (a Chippewa machine needs
// both the previous computer and its matching cooling).
export function researchPrereqs(entry) {
  const raw = entry?.prereq;
  if (!raw) return [];
  return (Array.isArray(raw) ? raw : [raw]).filter((id) => typeof id === "string" && id);
}

export const RESEARCH = [
  item({ id: "cpu-4bit", icon: "/icons/research/cpu-4bit.png", tab: "cpu", year: 1971, name: "Chipwright 4004", spec: "4-bit, 740 kHz, about 2,300 transistors", rd: 8, durationMs: 20_000, prereq: null }),
  item({ id: "cpu-8080", tab: "cpu", year: 1974, name: "Chipwright 8080", spec: "8-bit, 2 MHz, 40-pin package", rd: 12, durationMs: 30_000, prereq: "cpu-4bit" }),
  item({ id: "cpu-8086", tab: "cpu", year: 1978, name: "Chipwright 8086", spec: "16-bit, 5–10 MHz, about 29,000 transistors", rd: 16, durationMs: 40_000, prereq: "cpu-8080" }),
  item({ id: "cpu-286", tab: "cpu", year: 1982, name: "Chipwright 286", spec: "16-bit, 6–12 MHz, 24-bit addresses", rd: 20, durationMs: 50_000, prereq: "cpu-8086" }),
  item({ id: "cpu-386", tab: "cpu", year: 1985, name: "Chipwright 386", spec: "32-bit, 12 MHz at launch, about 275,000 transistors", rd: 24, durationMs: 60_000, prereq: "cpu-286" }),
  item({ id: "cpu-486", tab: "cpu", year: 1989, name: "Chipwright 486", spec: "25–50 MHz, cache and floating point on the chip", rd: 28, durationMs: 70_000, prereq: "cpu-386" }),
  item({ id: "cpu-pentium", tab: "cpu", year: 1993, name: "Chipwright 586", spec: "Superscalar, 60 MHz at launch, about 3.1 million transistors", rd: 32, durationMs: 80_000, prereq: "cpu-486" }),
  item({ id: "cpu-alder64", tab: "cpu", year: 2003, name: "Alder 64", spec: "64-bit PC chip, 130 nm", rd: 40, durationMs: 90_000, prereq: "cpu-pentium" }),
  item({ id: "cpu-dual", tab: "cpu", year: 2005, name: "Chipwright Dual", spec: "Two cores, first desktop parts at 2.8 GHz", rd: 48, durationMs: 100_000, prereq: "cpu-alder64" }),
  item({ id: "cpu-alder32", tab: "cpu", year: 2017, name: "Alder 32", spec: "Up to 32 cores, four chips on one package", rd: 60, durationMs: 120_000, prereq: "cpu-dual" }),

  item({ id: "gpu-2d", tab: "gpu", year: 1990, name: "Zeng Labs ET4000AX", spec: "2D SVGA, ISA, up to 1024×768", rd: 16, durationMs: 40_000, prereq: null }),
  item({ id: "gpu-3d", tab: "gpu", year: 1996, name: "Threefold Add-in", spec: "3D only, PCI, 4 MB, beside a 2D card", rd: 20, durationMs: 50_000, prereq: "gpu-2d" }),
  item({ id: "gpu-256", tab: "gpu", year: 1999, name: "Raster 256", spec: "Hardware transform and lighting", rd: 24, durationMs: 60_000, prereq: "gpu-3d" }),
  item({ id: "gpu-3", tab: "gpu", year: 2001, name: "Raster 3", spec: "Programmable vertex and pixel shaders", rd: 28, durationMs: 70_000, prereq: "gpu-256" }),
  item({ id: "gpu-8800", tab: "gpu", year: 2006, name: "Raster 8800", spec: "128 unified processors, 768 MB", rd: 36, durationMs: 80_000, prereq: "gpu-3" }),
  item({ id: "gpu-100", icon: "/icons/research/gpu-100.png", tab: "gpu", year: 2017, name: "Raster 100", spec: "Tensor cores, 16 GB stacked memory", rd: 48, durationMs: 90_000, prereq: "gpu-8800" }),
  item({ id: "gpu-2080", tab: "gpu", year: 2018, name: "Raster 2080", spec: "First consumer card with ray-tracing cores", rd: 56, durationMs: 100_000, prereq: "gpu-100" }),

  // Cards for the mine and cluster. Each opens its part on the Facilities page.
  // The Artix 5870 (vid-5870) and Alder 7970 (vid-7970) are the bench cards'
  // rows; they open the mine's cards too.
  item({ id: "mine-opencl", icon: "/icons/research/mine-opencl.png", tab: "gpu", year: 2010, name: "GPU miner", spec: "An OpenCL program that mints coins on a graphics card and opens the Bitbark mine", rd: 12, durationMs: 50_000, prereq: "vid-5870" }),
  item({ id: "vid-5970", tab: "gpu", year: 2009, name: "Artix 5970", spec: "Two Cypress chips on one card, 2 GB GDDR5, 294 W, 4.64 TFLOPS FP32", rd: 18, durationMs: 60_000, prereq: "vid-5870" }),
  item({ id: "vid-6990", tab: "gpu", year: 2011, name: "Alder 6990", spec: "Two Cayman chips on one card, 4 GB GDDR5, 375 W, 5.10 TFLOPS FP32", rd: 20, durationMs: 60_000, prereq: "vid-5970" }),
  item({ id: "card-1080", tab: "gpu", year: 2016, name: "Raster 1080", spec: "8 GB GDDR5X, 180 W, 8.9 TFLOPS FP32", rd: 16, durationMs: 60_000, prereq: null }),
  item({ id: "card-p100", tab: "gpu", year: 2016, name: "Raster P100", spec: "16 GB HBM2, the first data-center card with stacked memory", rd: 48, durationMs: 70_000, prereq: "card-1080" }),
  item({ id: "card-v100", tab: "gpu", year: 2017, name: "Raster V100", spec: "16 GB HBM2 and the first tensor cores", rd: 56, durationMs: 80_000, prereq: "card-p100" }),
  item({ id: "card-3090", tab: "gpu", year: 2020, name: "Raster 3090", spec: "24 GB GDDR6X, 350 W", rd: 56, durationMs: 80_000, prereq: "card-v100" }),
  item({ id: "card-a100", tab: "gpu", year: 2020, name: "Raster A100", spec: "80 GB HBM2e by 2020's end, 400 W", rd: 64, durationMs: 90_000, prereq: "card-3090" }),
  item({ id: "card-3060", tab: "gpu", year: 2021, name: "Raster 3060", spec: "12 GB GDDR6, 170 W, a mid-range card", rd: 48, durationMs: 70_000, prereq: "card-3090" }),
  item({ id: "card-4090", tab: "gpu", year: 2022, name: "Raster 4090", spec: "24 GB GDDR6X, 450 W, 82.6 TFLOPS FP32", rd: 64, durationMs: 90_000, prereq: "card-3090" }),
  item({ id: "card-h100", tab: "gpu", year: 2022, name: "Raster H100", spec: "80 GB HBM3, 700 W", rd: 72, durationMs: 100_000, prereq: "card-a100" }),
  item({ id: "card-b200", tab: "gpu", year: 2024, name: "Raster B200", spec: "192 GB HBM3e, two dies on one package", rd: 80, durationMs: 110_000, prereq: "card-h100" }),

  // Mining frames: each adds card slots to the Bitbark mine (the crates that
  // come with it hold 4). The 4U server is a side step, not a bigger frame.
  item({ id: "rack-4u8", tab: "cases", year: 2013, name: "Gridbay SYS-4027GR-TR", spec: "A 4U server for eight double-width cards: 8 mine slots", rd: 20, durationMs: 50_000, prereq: "mine-opencl" }),
  item({ id: "rack-t6", tab: "cases", year: 2014, name: "6-card T-slot frame", spec: "An open aluminium frame for six cards on risers: 6 mine slots", rd: 24, durationMs: 55_000, prereq: "mine-opencl" }),
  item({ id: "rack-t8", tab: "cases", year: 2018, name: "Rosewon't R2030002-0118", spec: "An open-air steel frame for eight cards and two supplies: 8 mine slots", rd: 32, durationMs: 65_000, prereq: "rack-t6" }),
  item({ id: "rack-t12", tab: "cases", year: 2018, name: "Alphawarm Mining Rig 12", spec: "An open steel frame for twelve cards on two trays: 12 mine slots", rd: 40, durationMs: 75_000, prereq: "rack-t8" }),

  item({ id: "mem-dram", tab: "memory", year: 1970, name: "1K DRAM", spec: "1 kilobit dynamic RAM, the chip that replaced cores", rd: 8, durationMs: 20_000, prereq: null }),
  item({ id: "mem-simm", tab: "memory", year: 1988, name: "30-pin SIMM", spec: "8-bit module, typically 1–4 MB", rd: 16, durationMs: 40_000, prereq: "mem-dram" }),
  item({ id: "mem-sdram", icon: "/icons/research/mem-sdram.png", tab: "memory", year: 1993, name: "SDRAM", spec: "Synchronous DRAM, 66–133 MHz", rd: 20, durationMs: 50_000, prereq: "mem-simm" }),
  item({ id: "mem-ddr", tab: "memory", year: 2000, name: "DDR-266", spec: "DDR SDRAM, PC2100, 2.1 GB/s", rd: 24, durationMs: 55_000, prereq: "mem-sdram" }),
  item({ id: "mem-ddr2", icon: "/icons/research/mem-ddr2.png", tab: "memory", year: 2003, name: "DDR2-533", spec: "DDR2, PC2-4200, the launch speed", rd: 28, durationMs: 60_000, prereq: "mem-ddr" }),
  item({ id: "mem-ddr3", icon: "/icons/research/mem-ddr3.png", tab: "memory", year: 2007, name: "DDR3-1066", spec: "DDR3, PC3-8500, the launch speed", rd: 32, durationMs: 70_000, prereq: "mem-ddr2" }),
  item({ id: "mem-ddr4", tab: "memory", year: 2014, name: "DDR4-2133", spec: "DDR4, PC4-17000, 17 GB/s at launch", rd: 40, durationMs: 80_000, prereq: "mem-ddr3" }),
  item({ id: "mem-ddr5", tab: "memory", year: 2021, name: "DDR5-4800", spec: "DDR5, PC5-38400, 38.4 GB/s", rd: 64, durationMs: 120_000, prereq: "mem-ddr4" }),
  item({ id: "mem-ddr5-64", tab: "memory", year: 2022, name: "64 GB DDR5 RDIMM", spec: "Registered DDR5 for the first DDR5 servers", rd: 64, durationMs: 120_000, prereq: "mem-ddr5" }),
  item({ id: "mem-ddr5-128", tab: "memory", year: 2024, name: "128 GB DDR5-6400", spec: "Registered DDR5 at 6400 MT/s", rd: 72, durationMs: 130_000, prereq: "mem-ddr5-64" }),
  item({ id: "mem-ddr6", icon: "/icons/research/mem-ddr6.png", tab: "memory", year: 2024, name: "DDR6", spec: "Next memory module", rd: 0, durationMs: 0, prereq: "mem-ddr5", soon: true }),

  // Shown as 1890 (its real year), but open from the first era (openYear 1):
  // it is the tutorial's first project, made with the starter punch-card
  // machine long before 1890. Was year: 1 until Dec 13, 2026.
  item({ id: "tab-hollerith", icon: "/icons/research/tab-hollerith.png", tab: "storage", year: 1890, openYear: 1, name: "Hollerith tabulator", spec: "Punched cards count a census in months, not years.", rd: 1, fixedCost: 1, durationMs: 20_000, prereq: null }),
  item({ id: "store-tape", tab: "storage", year: 1951, name: "Magnetic tape", spec: "Half-inch metal tape on a reel, about a megabyte a reel.", rd: 4, durationMs: 25_000, prereq: null }),
  item({ id: "store-hdd", tab: "storage", year: 1956, name: "5 MB disk", spec: "The first commercial disk drive: fifty platters, 5 million characters", rd: 8, durationMs: 25_000, prereq: "store-tape" }),
  item({ id: "store-pack", tab: "storage", year: 1964, name: "Disk pack", spec: "Inland 2311: a stack of six platters you lift out, 7.25 MB", rd: 5, durationMs: 25_000, prereq: "store-hdd" }),
  item({ id: "store-3330", tab: "storage", year: 1970, name: "100 MB disk pack", spec: "Inland 3330: eleven platters, 100 MB a pack", rd: 6, durationMs: 30_000, prereq: "store-pack" }),
  item({ id: "store-3380", tab: "storage", year: 1980, name: "2.5 GB disk", spec: "Inland 3380: the first disk to hold gigabytes, 2.52 GB a unit", rd: 14, durationMs: 35_000, prereq: "store-3330" }),
  item({ id: "store-floppy", tab: "storage", year: 1971, name: "8-inch floppy", spec: "About 80 KB on the first disks", rd: 12, durationMs: 30_000, prereq: "store-3330" }),
  item({ id: "store-scsi", icon: "/icons/research/store-scsi.png", tab: "storage", year: 1986, name: "SCSI", spec: "Parallel bus for disks, later 5–10 MB/s", rd: 16, durationMs: 40_000, prereq: "store-floppy" }),
  item({ id: "store-10k", tab: "storage", year: 1996, name: "10,000 rpm disk", spec: "9 GB SCSI, the first 10,000 rpm drive", rd: 20, durationMs: 45_000, prereq: "store-scsi" }),
  item({ id: "store-sata", icon: "/icons/research/store-sata.png", tab: "storage", year: 2003, name: "SATA", spec: "Serial ATA, 1.5 Gbit/s at launch", rd: 24, durationMs: 50_000, prereq: "store-scsi" }),
  item({ id: "store-ssd", icon: "/icons/research/store-ssd.png", tab: "storage", year: 2008, name: "SSD", spec: "NAND flash disk, no spinning platter", rd: 32, durationMs: 60_000, prereq: "store-sata" }),
  item({ id: "store-1tb", tab: "storage", year: 2007, name: "1 TB disk", spec: "The first terabyte drive: five platters, 7200 rpm", rd: 28, durationMs: 55_000, prereq: "store-sata" }),
  item({ id: "store-ssd2t", tab: "storage", year: 2015, name: "2 TB SSD", spec: "2 TB of NAND flash on SATA", rd: 36, durationMs: 65_000, prereq: "store-ssd" }),
  item({ id: "store-nvme", icon: "/icons/research/store-nvme.png", tab: "storage", year: 2013, name: "NVMe", spec: "Flash on PCI Express, not a SATA bridge", rd: 40, durationMs: 70_000, prereq: "store-ssd" }),

  item({ id: "cool-roomac", tab: "cooling", year: 1951, name: "Room air conditioner", spec: "A recirculating air system with an external cooling unit, enough for one machine-room computer", rd: 3, fixedCost: 2, durationMs: 25_000, prereq: null }),
  item({ id: "cool-crac", tab: "cooling", year: 1970, name: "Computer-room air unit", spec: "A floor-standing air conditioner built for machine rooms, cooling several computers", rd: 5, durationMs: 25_000, prereq: "cool-roomac" }),
  item({ id: "cool-freon", tab: "cooling", year: 1976, name: "Freon cooling unit", spec: "Liquid Freon through steel pipes in the frame, chilled below the machine", rd: 8, durationMs: 40_000, prereq: "cool-crac" }),
  item({ id: "cool-fluorinert", tab: "cooling", year: 1985, name: "Fluorinert exchanger", spec: "Pumps the inert liquid through the boards and chills it outside the box", rd: 12, durationMs: 45_000, prereq: "cool-freon" }),
  item({ id: "cool-chiller", tab: "cooling", year: 1988, name: "Chilled-water loop", spec: "Chilled water from the building plant, piped to the cabinets", rd: 14, durationMs: 50_000, prereq: "cool-fluorinert" }),
  item({ id: "cool-sink", tab: "cooling", year: 1989, name: "Clip-on heatsink", spec: "An aluminium block clipped to a 386 or 486 chip, no fan", rd: 8, durationMs: 20_000, prereq: null }),
  item({ id: "cool-labfan", tab: "cooling", year: 1989, name: "Rack fan", spec: "A 120 mm fan for a server rack, about 300 W of airflow.", rd: 10, durationMs: 25_000, prereq: "cool-sink" }),
  item({ id: "cool-fan", tab: "cooling", year: 1994, name: "Case fan", spec: "80 mm fan, a few watts of airflow", rd: 12, durationMs: 30_000, prereq: "cool-sink" }),
  item({ id: "cool-pipe", tab: "cooling", year: 2001, name: "Heatpipe tower", spec: "Heatpipes into a fin stack", rd: 20, durationMs: 45_000, prereq: "cool-fan" }),
  item({ id: "cool-liquid", tab: "cooling", year: 2008, name: "360 mm loop", spec: "External radiator, about 700 W of heat", rd: 28, durationMs: 60_000, prereq: "cool-pipe" }),
  item({ id: "cool-immersion", tab: "cooling", year: 2022, name: "Immersion bath", spec: "The rack sits in a dielectric bath", rd: 64, durationMs: 100_000, prereq: "cool-liquid" }),

  item({ id: "pwr-mgset", tab: "power", year: 1951, name: "Motor-generator set", spec: "A motor turning a generator: steady power for one machine-room computer", rd: 3, fixedCost: 2, durationMs: 25_000, prereq: null }),
  item({ id: "pwr-ups", tab: "power", year: 1967, name: "Battery UPS", spec: "Rectifier, batteries and inverter: the machine room rides through a power cut", rd: 4, durationMs: 25_000, prereq: "pwr-mgset" }),
  item({ id: "pwr-switch", icon: "/icons/research/pwr-switch.png", tab: "power", year: 1977, name: "Switch-mode supply", spec: "A small switching supply that runs cool, as in the first home computers", rd: 5, durationMs: 25_000, prereq: "pwr-ups" }),
  item({ id: "pwr-at", tab: "power", year: 1984, name: "AT supply", spec: "Hard-switched AT box, typically under 200 W", rd: 8, durationMs: 20_000, prereq: "pwr-switch" }),
  item({ id: "pwr-atx", tab: "power", year: 1995, name: "ATX supply", spec: "Soft power, 20-pin then 24-pin", rd: 14, durationMs: 35_000, prereq: "pwr-at" }),
  item({ id: "pwr-80", tab: "power", year: 2004, name: "80 Plus", spec: "80% efficient at 20, 50 and 100% load", rd: 20, durationMs: 45_000, prereq: "pwr-atx" }),
  item({ id: "pwr-gold", tab: "power", year: 2008, name: "80 Plus Gold", spec: "87–90% efficient", rd: 28, durationMs: 55_000, prereq: "pwr-80" }),
  item({ id: "pwr-plat", tab: "power", year: 2009, name: "80 Plus Platinum", spec: "90–94% efficient", rd: 36, durationMs: 65_000, prereq: "pwr-gold" }),
  item({ id: "pwr-titan", tab: "power", year: 2015, name: "80 Plus Titanium", spec: "Up to 96% efficient, a rating set in 2012", rd: 44, durationMs: 75_000, prereq: "pwr-plat" }),

  item({ id: "net-imp", icon: "/icons/research/net-imp.png", tab: "network", year: 1969, name: "ARPANET IMP", spec: "A packet switch the size of a refrigerator links the first computers on the network", rd: 4, durationMs: 25_000, prereq: null }),
  item({ id: "net-eth", tab: "network", year: 1980, name: "10BASE5", spec: "10 Mbit/s over thick coaxial", rd: 8, durationMs: 25_000, prereq: "net-imp" }),
  item({ id: "net-10baset", tab: "network", year: 1990, name: "10BASE-T", spec: "10 Mbit/s Ethernet over twisted pair", rd: 10, durationMs: 30_000, prereq: "net-eth" }),
  item({ id: "net-100", tab: "network", year: 1995, name: "100BASE-TX", spec: "100 Mbit/s over twisted pair", rd: 14, durationMs: 35_000, prereq: "net-eth" }),
  item({ id: "net-wifi", icon: "/icons/research/net-wifi.png", tab: "network", year: 1997, name: "802.11", spec: "First Wi-Fi, 1–2 Mbit/s", rd: 18, durationMs: 40_000, prereq: "net-100" }),
  item({ id: "net-gige", tab: "network", year: 1999, name: "1000BASE-T", spec: "Gigabit Ethernet over copper", rd: 22, durationMs: 50_000, prereq: "net-wifi" }),
  item({ id: "net-10g", tab: "network", year: 2008, name: "10 GbE switching", spec: "10 Gbit/s Ethernet at every port", rd: 28, durationMs: 60_000, prereq: "net-gige" }),
  item({ id: "net-ibqdr", tab: "network", year: 2008, name: "InfiniBand QDR", spec: "40 Gbit/s, microseconds of delay", rd: 30, durationMs: 60_000, prereq: "net-gige" }),
  item({ id: "net-n", icon: "/icons/research/net-n.png", tab: "network", year: 2009, name: "Wi-Fi 4", spec: "802.11n, up to 600 Mbit/s", rd: 30, durationMs: 60_000, prereq: "net-gige" }),
  item({ id: "net-ac", tab: "network", year: 2013, name: "Wi-Fi 5", spec: "802.11ac, gigabit wireless", rd: 36, durationMs: 70_000, prereq: "net-n" }),
  item({ id: "net-ibedr", tab: "network", year: 2014, name: "InfiniBand EDR", spec: "100 Gbit/s", rd: 38, durationMs: 75_000, prereq: "net-ibqdr" }),
  item({ id: "net-nvlink", tab: "network", year: 2016, name: "Raster Link", spec: "Cards linked directly, 160 GB/s", rd: 40, durationMs: 80_000, prereq: "net-ibedr" }),
  item({ id: "net-ibhdr", tab: "network", year: 2018, name: "InfiniBand HDR", spec: "200 Gbit/s", rd: 42, durationMs: 80_000, prereq: "net-ibedr" }),
  item({ id: "net-nvswitch", tab: "network", year: 2018, name: "NVSwitch", spec: "Every card linked to every other", rd: 44, durationMs: 85_000, prereq: "net-nvlink" }),
  item({ id: "net-ax", tab: "network", year: 2019, name: "Wi-Fi 6", spec: "802.11ax, OFDMA", rd: 44, durationMs: 80_000, prereq: "net-ac" }),
  item({ id: "net-be", tab: "network", year: 2024, name: "Wi-Fi 7", spec: "802.11be", rd: 48, durationMs: 90_000, prereq: "net-ax" }),

  // Research servers, from the machine room to the rack. The Irwell Mark 1
  // (1951) needs no research; each later machine does.
  item({ id: "srv-mark1", tab: "servers", year: 1951, name: "Irwell Mark 1", spec: "A stored-program machine, 1951: about 4,000 valves, a 17-foot-long cabinet, your first research server.", rd: 3, fixedCost: 2, durationMs: 25_000, prereq: null }),
  item({ id: "srv-7090", tab: "servers", year: 1959, name: "Inland 7090", spec: "Transistors instead of valves, about six times the speed", rd: 4, durationMs: 25_000, prereq: "srv-mark1" }),
  item({ id: "srv-360", tab: "servers", year: 1965, name: "Inland 360/50", spec: "One family of compatible machines, from small to large", rd: 5, durationMs: 30_000, prereq: "srv-7090" }),
  item({ id: "srv-1120", tab: "servers", year: 1970, name: "Maynard 11/20", spec: "A 16-bit minicomputer that fits in one cabinet", rd: 6, durationMs: 35_000, prereq: "srv-pdp8" }),
  item({ id: "srv-780", tab: "servers", year: 1977, name: "Maynard 11/780", spec: "32-bit, the yardstick for '1 MIPS'", rd: 8, durationMs: 40_000, prereq: "srv-1120" }),
  item({ id: "srv-cray1", tab: "servers", year: 1976, name: "Chippewa 1", spec: "A Freon-cooled supercomputer, 160 MFLOPS", rd: 10, durationMs: 45_000, prereq: ["srv-7600", "cool-freon"] }),
  item({ id: "srv-xmp", tab: "servers", year: 1984, name: "Chippewa X-MP/48", spec: "Up to four processors sharing one memory", rd: 12, durationMs: 50_000, prereq: "srv-cray1" }),
  item({ id: "srv-cray2", tab: "servers", year: 1985, name: "Chippewa 2", spec: "1.9 GFLOPS, boards bathed in Fluorinert", rd: 14, durationMs: 55_000, prereq: ["srv-xmp", "cool-fluorinert"] }),
  item({ id: "srv-ymp", tab: "servers", year: 1988, name: "Chippewa Y-MP", spec: "Eight processors, liquid-cooled", rd: 16, durationMs: 60_000, prereq: ["srv-cray2", "cool-chiller"] }),
  item({ id: "srv-c90", tab: "servers", year: 1991, name: "Chippewa C90", spec: "Sixteen processors, 16 GFLOPS", rd: 18, durationMs: 65_000, prereq: "srv-ymp" }),
  item({ id: "srv-t3d", tab: "servers", year: 1993, name: "Chippewa T3D", spec: "Thousands of small processors in one machine", rd: 20, durationMs: 70_000, prereq: "srv-c90" }),
  item({ id: "srv-t90", tab: "servers", year: 1995, name: "Chippewa T90", spec: "32 vector processors, 58 GFLOPS", rd: 22, durationMs: 75_000, prereq: "srv-t3d" }),
  item({ id: "srv-t3e", tab: "servers", year: 1996, name: "Chippewa T3E", spec: "Up to 2,048 processors, 1.2 TFLOPS", rd: 24, durationMs: 80_000, prereq: "srv-t90" }),
  item({ id: "srv-xt3", tab: "servers", year: 2004, name: "Chippewa XT3", spec: "Cabinets of 64-bit PC chips on a custom network", rd: 30, durationMs: 85_000, prereq: "srv-t3e" }),
  item({ id: "srv-xt5", tab: "servers", year: 2008, name: "Chippewa XT5", spec: "The line behind the first petaflop systems", rd: 36, durationMs: 90_000, prereq: "srv-xt3" }),
  item({ id: "srv-xc30", tab: "servers", year: 2012, name: "Chippewa XC30", spec: "Water-cooled cabinets on a new network", rd: 40, durationMs: 95_000, prereq: "srv-xt5" }),
  item({ id: "srv-crayex", tab: "servers", year: 2021, name: "Chippewa EX", spec: "The line behind the first exascale machine", rd: 48, durationMs: 100_000, prereq: "srv-xc30" }),
  item({ id: "srv-cm5", tab: "servers", year: 1991, name: "Thinking Engines CM-5", spec: "Up to 1,024 processors on a fat-tree network", rd: 18, durationMs: 65_000, prereq: "srv-780" }),
  item({ id: "srv-alpha", tab: "servers", year: 1995, name: "Maynard AlphaServer 8400", spec: "64-bit Alpha chips, up to twelve", rd: 22, durationMs: 75_000, prereq: "srv-780" }),
  item({ id: "srv-origin", tab: "servers", year: 1996, name: "Silicon Pictures Origin 2000", spec: "Modules joined into one shared memory", rd: 24, durationMs: 80_000, prereq: "srv-780" }),
  item({ id: "srv-e10k", tab: "servers", year: 1997, name: "Sunrise Enterprise 10000", spec: "64 processors in one cabinet", rd: 24, durationMs: 80_000, prereq: "srv-780" }),
  item({ id: "srv-tower", tab: "servers", year: 1989, name: "Rackhaus Tower T4", spec: "A tower server with a 486 chip", rd: 18, durationMs: 50_000, prereq: "srv-780" }),
  item({ id: "srv-2u", tab: "servers", year: 1999, name: "Rackhaus 2U", spec: "Two 500 MHz chips in a 2U rack box", rd: 24, durationMs: 60_000, prereq: "srv-tower" }),
  item({ id: "srv-blade", tab: "servers", year: 2006, name: "Rackhaus Blade B2", spec: "Two dual-core chips on a blade", rd: 30, durationMs: 70_000, prereq: "srv-2u" }),
  item({ id: "srv-r1", tab: "servers", year: 2012, name: "Rackhaus Rack R1", spec: "1U, two 8-core chips", rd: 36, durationMs: 80_000, prereq: "srv-blade" }),
  item({ id: "srv-r4", tab: "servers", year: 2012, name: "Rackhaus Rack R4", spec: "4U, four 8-core chips", rd: 44, durationMs: 90_000, prereq: "srv-r1" }),
  item({ id: "arm-arm1", icon: "/icons/research/arm-arm1.png", tab: "cpu", year: 1985, name: "Oaken ARM1", spec: "A 32-bit RISC chip with 25,000 transistors, built for a home computer", rd: 22, durationMs: 50_000, prereq: "cpu-286" }),
  item({ id: "arm-7tdmi", icon: "/icons/research/arm-7tdmi.png", tab: "cpu", year: 1994, name: "Limb ARM7TDMI", spec: "The low-power core inside phones and music players for a decade", rd: 26, durationMs: 60_000, prereq: "arm-arm1" }),
  item({ id: "arm-a9", icon: "/icons/research/arm-a9.png", tab: "cpu", year: 2010, name: "Limb Cortex-A9", spec: "Two cores at 1 GHz in the first big tablets", rd: 34, durationMs: 75_000, prereq: "arm-7tdmi" }),
  item({ id: "arm-a15", icon: "/icons/research/arm-a15.png", tab: "cpu", year: 2012, name: "Limb Cortex-A15", spec: "Out-of-order cores fast enough to think about servers", rd: 38, durationMs: 80_000, prereq: "arm-a9" }),
  item({ id: "arm-n1", icon: "/icons/research/arm-n1.png", tab: "cpu", year: 2019, name: "Limb Neoverse N1", spec: "An ARM core designed for data centres", rd: 46, durationMs: 95_000, prereq: "arm-a15" }),
  // Added from the 2026 hardware audit: server machines, upgrades, storage and cooling.
  item({ id: "srv-701", tab: "servers", year: 1952, name: "Inland 701", spec: "Inland's first scientific computer, Williams-tube memory", rd: 3, durationMs: 25_000, prereq: "srv-mark1" }),
  item({ id: "srv-650", tab: "servers", year: 1954, name: "Inland 650", spec: "A drum computer built by the thousand", rd: 3, durationMs: 25_000, prereq: "srv-701" }),
  item({ id: "srv-704", tab: "servers", year: 1954, name: "Inland 704", spec: "Core memory and floating point in hardware", rd: 3, durationMs: 25_000, prereq: "srv-701" }),
  item({ id: "srv-1401", tab: "servers", year: 1959, name: "Inland 1401", spec: "A transistor computer for business, more than 12,000 built", rd: 4, durationMs: 25_000, prereq: "srv-650" }),
  item({ id: "srv-pdp1", tab: "servers", year: 1959, name: "Maynard PDP-1", spec: "Maynard's first computer, 18-bit", rd: 4, durationMs: 25_000, prereq: "srv-704" }),
  item({ id: "srv-6600", tab: "servers", year: 1964, name: "Command Data 6600", spec: "The first successful supercomputer, about 3 MFLOPS", rd: 5, durationMs: 30_000, prereq: "srv-7090" }),
  item({ id: "srv-pdp8", tab: "servers", year: 1965, name: "Maynard PDP-8", spec: "A 12-bit minicomputer for $18,500", rd: 5, durationMs: 30_000, prereq: "srv-pdp1" }),
  item({ id: "srv-7600", tab: "servers", year: 1969, name: "Command Data 7600", spec: "Pipelined, 36.4 MHz, the fastest of its day", rd: 6, durationMs: 35_000, prereq: "srv-6600" }),
  item({ id: "srv-3081", tab: "servers", year: 1980, name: "Inland 3081", spec: "Water-cooled Thermal Conduction Modules", rd: 10, durationMs: 45_000, prereq: "srv-360" }),
  item({ id: "srv-3090", tab: "servers", year: 1985, name: "Inland 3090", spec: "The 3081's successor, with vector units", rd: 14, durationMs: 55_000, prereq: "srv-3081" }),
  item({ id: "srv-systempro", tab: "servers", year: 1989, name: "Compass SystemPro", spec: "Two 486 chips and a disk array: the first true PC server", rd: 18, durationMs: 50_000, prereq: "srv-tower" }),
  item({ id: "srv-bladecenter", tab: "servers", year: 2002, name: "Inland BladeCenter", spec: "Fourteen blades sharing one chassis", rd: 28, durationMs: 65_000, prereq: "srv-2u" }),
  item({ id: "srv-ocp", tab: "servers", year: 2011, name: "Open Hardware Commons 1.0 server", spec: "An open server design, given away free", rd: 36, durationMs: 80_000, prereq: "srv-blade" }),
  item({ id: "srv-z16", tab: "servers", year: 2022, name: "Inland z16", spec: "A mainframe with an AI accelerator on every chip", rd: 50, durationMs: 100_000, prereq: "srv-3090" }),
  item({ id: "mem-core", tab: "memory", year: 1953, name: "Core memory", spec: "Ferrite rings on wires: the machine room's memory for twenty years", rd: 3, durationMs: 25_000, prereq: "srv-mark1" }),
  item({ id: "mem-2361", tab: "memory", year: 1965, name: "Inland 2361 core storage", spec: "A cabinet of 1 or 2 MB of core for the bigger 360s", rd: 5, durationMs: 30_000, prereq: "mem-core" }),
  item({ id: "mem-rdimm", tab: "memory", year: 1998, name: "Registered ECC DIMM", spec: "A register and error correction on each server stick", rd: 26, durationMs: 60_000, prereq: "mem-sdram" }),
  item({ id: "mem-fbdimm", tab: "memory", year: 2006, name: "FB-DIMM", spec: "Fully buffered DDR2 sticks, many to a channel", rd: 32, durationMs: 70_000, prereq: "mem-ddr2" }),
  item({ id: "net-3705", tab: "network", year: 1972, name: "Inland 3705", spec: "A communications front-end for the machine room", rd: 7, durationMs: 35_000, prereq: "net-imp" }),
  item({ id: "cpu-zeon400", tab: "cpu", year: 1998, name: "Chipwright Zeon 400", spec: "The first Zeon server chip, Slot 2", rd: 26, durationMs: 60_000, prereq: "cpu-586pro" }),
  item({ id: "cpu-zeon5570", tab: "cpu", year: 2009, name: "Chipwright Zeon X5570", spec: "Four cores, memory controller and QuickPath on the chip", rd: 50, durationMs: 90_000, prereq: "cpu-zeon400" }),
  item({ id: "acc-ap120b", tab: "gpu", year: 1976, name: "Driftpoint AP-120B", spec: "An array processor that sits beside a host computer", rd: 8, durationMs: 40_000, prereq: "srv-1120" }),
  item({ id: "acc-fps164", tab: "gpu", year: 1981, name: "Driftpoint FPS-164", spec: "A 64-bit attached processor", rd: 10, durationMs: 45_000, prereq: "acc-ap120b" }),
  item({ id: "acc-csx600", tab: "gpu", year: 2005, name: "SheerSpeed X620", spec: "96 processors on one low-power chip", rd: 30, durationMs: 70_000, prereq: "acc-fps164" }),
  item({ id: "card-c870", tab: "gpu", year: 2007, name: "Raster C870", spec: "The first Raster card for computing, 518 GFLOPS", rd: 34, durationMs: 75_000, prereq: "acc-csx600" }),
  item({ id: "card-m2050", tab: "gpu", year: 2010, name: "Raster M2050", spec: "A data-center card with error-corrected memory", rd: 38, durationMs: 80_000, prereq: "card-c870" }),
  item({ id: "card-k20x", tab: "gpu", year: 2012, name: "Raster K20X", spec: "The card in the Titan supercomputer", rd: 42, durationMs: 85_000, prereq: "card-m2050" }),
  item({ id: "store-3480", tab: "storage", year: 1984, name: "Inland 3480 cartridge", spec: "200 MB on a small cartridge in place of the open reel", rd: 12, durationMs: 40_000, prereq: "store-tape" }),
  item({ id: "store-3390", tab: "storage", year: 1989, name: "Inland 3390 disk", spec: "Up to 22.7 GB in a string of cabinets", rd: 16, durationMs: 45_000, prereq: "store-3380" }),
  item({ id: "store-lto1", tab: "storage", year: 2000, name: "Ultria LTO-1", spec: "100 GB on an open-standard tape cartridge", rd: 24, durationMs: 55_000, prereq: "store-3480" }),
  item({ id: "cool-rdhx", tab: "cooling", year: 2005, name: "Rear Door Heat eXchanger", spec: "A chilled-water rack door, up to 55% of the rack's heat", rd: 26, durationMs: 55_000, prereq: "cool-pipe" }),
  item({ id: "srv-calx", tab: "servers", year: 2012, name: "Calcedonia EnergyCore box", spec: "Low-power ARM servers by the dozen in one box", rd: 38, durationMs: 80_000, prereq: "arm-a9" }),
  item({ id: "srv-altra", tab: "servers", year: 2020, name: "Ohmpere Altra 1U", spec: "80 ARM cores in one server socket", rd: 50, durationMs: 100_000, prereq: "arm-n1" }),
  item({ id: "case-s100", icon: "/icons/research/case-s100.png", tab: "cases", year: 1975, name: "S-100 cabinet", spec: "A blue steel box with a card cage and a front panel of switches", rd: 4, durationMs: 25_000, prereq: null }),
  item({ id: "case-plastic", icon: "/icons/research/case-plastic.png", tab: "cases", year: 1977, name: "Moulded plastic case", spec: "A home computer in one light plastic shell, keyboard built in", rd: 5, durationMs: 25_000, prereq: "case-s100" }),
  item({ id: "store-symm", tab: "storage", year: 1990, name: "Emcee Storage Symmetrix 4200", spec: "A cabinet of small disks working as one, with a big cache", rd: 18, durationMs: 45_000, prereq: "store-scsi" }),
  item({ id: "store-thumper", tab: "storage", year: 2006, name: "Sunrise Fire X4500", spec: "48 disks in one 4U server", rd: 28, durationMs: 55_000, prereq: "store-sata" }),
  item({ id: "store-pod", tab: "storage", year: 2009, name: "Backfire Storage Pod", spec: "45 cheap disks in a box anyone could build", rd: 30, durationMs: 60_000, prereq: "store-thumper" }),
  item({ id: "store-flasharray", tab: "storage", year: 2015, name: "Pristine Storage FlashArray//m", spec: "A whole array of flash in 3U", rd: 38, durationMs: 70_000, prereq: "store-pod" }),
  // Server R&D timeline gap fills (memory, storage, cooling, power, network).
  item({ id: "mem-cray1", tab: "memory", year: 1976, name: "Chippewa 1 SECDED memory", spec: "1 Mword (8 MB) of 64-bit bipolar ECL RAM with error correction", rd: 9, durationMs: 40_000, prereq: "mem-dram" }),
  item({ id: "mem-cray2", tab: "memory", year: 1985, name: "Chippewa 2 DRAM memory", spec: "256 Mwords (2 GB) of four-way interleaved DRAM", rd: 14, durationMs: 50_000, prereq: "mem-cray1" }),
  item({ id: "mem-ddrrdimm", tab: "memory", year: 2001, name: "512 MB DDR-266 RDIMM", spec: "Registered ECC DDR SDRAM for early dual-processor servers", rd: 28, durationMs: 65_000, prereq: "mem-rdimm" }),
  item({ id: "mem-ddr2rdimm", tab: "memory", year: 2004, name: "2 GB DDR2-400 RDIMM", spec: "Registered ECC DDR2 SDRAM at 1.8 V for mid-2000s server racks", rd: 30, durationMs: 65_000, prereq: "mem-ddrrdimm" }),
  item({ id: "mem-ddr3lrdimm", tab: "memory", year: 2012, name: "32 GB DDR3 LRDIMM", spec: "Load-reduced DDR3-1333 DIMM with an isolation buffer for dense racks", rd: 36, durationMs: 75_000, prereq: "mem-ddr3r" }),
  item({ id: "mem-ddr4rdimm", tab: "memory", year: 2017, name: "64 GB DDR4-2666 RDIMM", spec: "High-capacity registered ECC DDR4 for multi-socket server nodes", rd: 44, durationMs: 85_000, prereq: "mem-ddr4" }),
  item({ id: "mem-optanepmem", tab: "memory", year: 2019, name: "Chipwright Optane DC PMem", spec: "128–512 GB non-volatile 3D XPoint modules in DDR4 DIMM slots", rd: 46, durationMs: 90_000, prereq: "mem-ddr4rdimm" }),
  item({ id: "store-1301", tab: "storage", year: 1961, name: "Inland 1301 disk storage", spec: "28 MB per module with air-bearing read/write heads", rd: 4, durationMs: 30_000, prereq: "store-hdd" }),
  item({ id: "store-2314", tab: "storage", year: 1965, name: "Inland 2314 disk facility", spec: "Eight removable 29 MB disk packs in one cabinet, 233 MB online", rd: 5, durationMs: 30_000, prereq: "store-pack" }),
  item({ id: "store-3340", tab: "storage", year: 1973, name: "Inland 3340 Winchester", spec: "Sealed 30-30 head-disk assembly, the original Winchester drive", rd: 7, durationMs: 35_000, prereq: "store-3330" }),
  item({ id: "store-3350", tab: "storage", year: 1975, name: "Inland 3350 disk", spec: "Fixed-media 317.5 MB mainframe disk module, code-named Madrid", rd: 8, durationMs: 40_000, prereq: "store-3340" }),
  item({ id: "store-ra81", tab: "storage", year: 1982, name: "Maynard RA81", spec: "456 MB rack-mount SDI disk drive for VAX machine rooms", rd: 12, durationMs: 45_000, prereq: "store-3380" }),
  item({ id: "store-lto3", tab: "storage", year: 2005, name: "Ultria LTO-3", spec: "400 GB native tape cartridge at 80 MB/s with hardware WORM", rd: 26, durationMs: 55_000, prereq: "store-lto1" }),
  item({ id: "cool-tcm3081", tab: "cooling", year: 1980, name: "Inland 3081 TCM cooling", spec: "Helium-filled Thermal Conduction Module with water-cooled cold plate", rd: 10, durationMs: 45_000, prereq: "cool-crac" }),
  item({ id: "cool-aisle92", tab: "cooling", year: 1992, name: "Hot/cold aisle rack layout", spec: "Alternating cabinet rows separating cold intake from hot exhaust", rd: 18, durationMs: 50_000, prereq: "cool-labfan" }),
  item({ id: "pwr-eps550", tab: "power", year: 2001, name: "550 W EPS12V server supply", spec: "24-pin + 8-pin 12 V rack supply for dual-socket servers", rd: 24, durationMs: 55_000, prereq: "pwr-atx" }),
  item({ id: "net-10gbe-early", tab: "network", year: 2003, name: "Frisco Systems Catalyst 6500 10GbE", spec: "Early 10-gigabit optical uplink module (802.3ae) for core switches", rd: 28, durationMs: 65_000, prereq: "net-gige" }),
  // Added from the second hardware audit (P1): server machines, upgrades, storage, network, power and cooling.
  item({ id: "srv-pdp10", tab: "servers", year: 1967, name: "Maynard PDP-10", spec: "A 36-bit timesharing machine, on many early ARPANET sites", rd: 5, durationMs: 30_000, prereq: "srv-pdp8" }),
  item({ id: "srv-nonstop", tab: "servers", year: 1976, name: "Tandemonium NonStop", spec: "Paired processors that keep running when one fails", rd: 8, durationMs: 40_000, prereq: "srv-1120" }),
  item({ id: "srv-microvax", tab: "servers", year: 1985, name: "Maynard MicroVAX II", spec: "The VAX on one chip, in a cabinet under a desk", rd: 14, durationMs: 50_000, prereq: "srv-780" }),
  item({ id: "srv-cm2", tab: "servers", year: 1987, name: "Thinking Engines CM-2", spec: "65,536 one-bit processors in a cube of red lights", rd: 15, durationMs: 55_000, prereq: "srv-cray2" }),
  item({ id: "srv-as400", tab: "servers", year: 1988, name: "Inland AS/400", spec: "A midrange business computer with its database built in", rd: 16, durationMs: 55_000, prereq: "srv-3090" }),
  item({ id: "srv-beowulf", tab: "servers", year: 1994, name: "Beowulf cluster", spec: "Sixteen ordinary PCs on Ethernet working as one", rd: 20, durationMs: 55_000, prereq: "srv-tower" }),
  item({ id: "srv-ascired", tab: "servers", year: 1996, name: "Chipwright ASCI Red", spec: "9,152 586 Pro chips, the first teraflop", rd: 24, durationMs: 80_000, prereq: "srv-cm5" }),
  item({ id: "srv-deepblue", tab: "servers", year: 1997, name: "Inland Deep Blue", spec: "The chess machine that beat the world champion", rd: 24, durationMs: 80_000, prereq: "srv-as400" }),
  item({ id: "srv-dl380", tab: "servers", year: 2000, name: "Compass ProLiant DL380", spec: "Two P-III chips in 2U, the best-selling server line", rd: 24, durationMs: 60_000, prereq: "srv-systempro" }),
  item({ id: "srv-corkboard", tab: "servers", year: 1999, name: "Tensor Foundry corkboard tray", spec: "Bare PC boards on cork trays, cheap and many", rd: 24, durationMs: 60_000, prereq: "srv-beowulf" }),
  item({ id: "srv-z900", tab: "servers", year: 2000, name: "Inland z900", spec: "The first 64-bit z/Architecture mainframe", rd: 26, durationMs: 85_000, prereq: "srv-3090" }),
  item({ id: "srv-rlx", tab: "servers", year: 2001, name: "Chillax Technologies ServerBlade 324", spec: "24 low-power blades in 3U, the first blade server", rd: 26, durationMs: 65_000, prereq: "srv-2u" }),
  item({ id: "srv-earthsim", tab: "servers", year: 2002, name: "Nexec Earth Simulator", spec: "5,120 vector processors, 35.9 TFLOPS", rd: 28, durationMs: 85_000, prereq: "srv-t3e" }),
  item({ id: "srv-bgl", tab: "servers", year: 2004, name: "Inland Blue Gene/L", spec: "65,536 small, cool PowerPC nodes", rd: 30, durationMs: 85_000, prereq: "srv-deepblue" }),
  item({ id: "srv-t2000", tab: "servers", year: 2005, name: "Sunrise Fire T2000", spec: "32 threads on one chip at 72 W", rd: 30, durationMs: 70_000, prereq: "srv-rlx" }),
  item({ id: "srv-pe2950", tab: "servers", year: 2006, name: "Dellwood PowerEdge 2950", spec: "Two Zeon 5100 chips and FB-DIMMs in 2U", rd: 30, durationMs: 70_000, prereq: "srv-dl380" }),
  item({ id: "srv-roadrunner", tab: "servers", year: 2008, name: "Inland Roadrunner", spec: "The first computer to hold a petaflop", rd: 36, durationMs: 90_000, prereq: "srv-bgl" }),
  item({ id: "srv-r710", tab: "servers", year: 2009, name: "Dellwood PowerEdge R710", spec: "Two Zeon 5500 chips and 18 DIMM slots in 2U", rd: 34, durationMs: 75_000, prereq: "srv-pe2950" }),
  item({ id: "srv-k", tab: "servers", year: 2011, name: "Fujisan K", spec: "88,000 SPARC64 chips, 10.5 PFLOPS", rd: 40, durationMs: 95_000, prereq: "srv-earthsim" }),
  item({ id: "srv-xk7", tab: "servers", year: 2012, name: "Chippewa XK7", spec: "An Alder 64 and a Raster K20X on every node", rd: 40, durationMs: 95_000, prereq: "srv-xt5" }),
  item({ id: "srv-fugaku", tab: "servers", year: 2020, name: "Fujisan Fugaku", spec: "158,976 ARM chips, 442 PFLOPS", rd: 50, durationMs: 100_000, prereq: "srv-k" }),
  item({ id: "cpu-power4", tab: "cpu", year: 2001, name: "Inland POWER4", spec: "The first chip with two cores", rd: 36, durationMs: 80_000, prereq: "srv-deepblue" }),
  item({ id: "cpu-zeon5160", tab: "cpu", year: 2006, name: "Chipwright Zeon 5160", spec: "Two cores at 3 GHz, far more done per clock", rd: 44, durationMs: 85_000, prereq: "cpu-zeon400" }),
  item({ id: "cpu-zeone5", tab: "cpu", year: 2012, name: "Chipwright Zeon E5-2670", spec: "Eight cores, PCI Express 3.0 and AVX", rd: 52, durationMs: 95_000, prereq: "cpu-zeon5570" }),
  item({ id: "cpu-epic7742", tab: "cpu", year: 2019, name: "Alder Epic 7742", spec: "64 cores from small chiplets", rd: 62, durationMs: 120_000, prereq: "cpu-alder32" }),
  item({ id: "mem-ddr3r", tab: "memory", year: 2010, name: "DDR3 RDIMM", spec: "Registered DDR3 server sticks, 16 GB each", rd: 36, durationMs: 75_000, prereq: "mem-ddr3" }),
  item({ id: "acc-cs1", tab: "gpu", year: 2019, name: "Cerebral CS-1", spec: "One chip the size of a whole wafer", rd: 46, durationMs: 90_000, prereq: "card-k20x" }),
  item({ id: "card-mi250x", tab: "gpu", year: 2021, name: "Alder Instinct MI250X", spec: "Two dies and 128 GB of HBM2e", rd: 48, durationMs: 95_000, prereq: "acc-cs1" }),
  item({ id: "card-mi300x", tab: "gpu", year: 2023, name: "Alder Instinct MI300X", spec: "192 GB of HBM3 on one card", rd: 52, durationMs: 100_000, prereq: "card-mi250x" }),
  item({ id: "card-gb200", tab: "gpu", year: 2024, name: "Raster GB200 NVL72 rack", spec: "72 Blackwell chips in one liquid-cooled rack", rd: 56, durationMs: 110_000, prereq: "card-mi300x" }),
  item({ id: "store-nearline", tab: "storage", year: 1987, name: "StorageTrek Nearline silo", spec: "A robot arm in a silo of 6,000 tape cartridges", rd: 14, durationMs: 45_000, prereq: "store-3480" }),
  item({ id: "store-7200", tab: "storage", year: 1992, name: "Seabird Barracuda ST12550N", spec: "The first 7,200 rpm drive, 2.1 GB", rd: 18, durationMs: 45_000, prereq: "store-scsi" }),
  item({ id: "store-nas", tab: "storage", year: 1993, name: "NetNap FAServer", spec: "A box that does nothing but serve files", rd: 18, durationMs: 45_000, prereq: "store-symm" }),
  item({ id: "store-15k", tab: "storage", year: 2000, name: "Seabird Cheetah X15", spec: "The first 15,000 rpm drive", rd: 22, durationMs: 50_000, prereq: "store-10k" }),
  item({ id: "store-iodrive", tab: "storage", year: 2007, name: "Confusion-io ioDrive", spec: "Flash on a PCI Express card", rd: 28, durationMs: 55_000, prereq: "store-sata" }),
  item({ id: "store-he6", tab: "storage", year: 2013, name: "Hikari Ultrastar He6", spec: "6 TB, the first helium-filled drive", rd: 34, durationMs: 60_000, prereq: "store-1tb" }),
  item({ id: "net-ags", tab: "network", year: 1986, name: "Frisco Systems AGS router", spec: "Frisco Systems's first router", rd: 9, durationMs: 30_000, prereq: "net-eth" }),
  item({ id: "net-switch", tab: "network", year: 1990, name: "Karmana EtherSwitch", spec: "The first Ethernet switch", rd: 11, durationMs: 30_000, prereq: "net-10baset" }),
  item({ id: "pwr-genset", tab: "power", year: 1985, name: "Standby generator", spec: "A 2 MW diesel that starts when the mains fail", rd: 8, durationMs: 35_000, prereq: "pwr-ups" }),
  item({ id: "pwr-smartups", tab: "power", year: 1990, name: "Upsy Daisy Smart-UPS 1400", spec: "Battery backup on a rack shelf", rd: 10, durationMs: 35_000, prereq: "pwr-ups" }),
  item({ id: "cool-hotaisle", tab: "cooling", year: 2004, name: "Hot-aisle containment", spec: "Doors and a roof over the hot aisle", rd: 22, durationMs: 50_000, prereq: "cool-crac" }),
  item({ id: "cool-freeair", tab: "cooling", year: 2011, name: "Free-air evaporative cooling", spec: "Outside air and a fine mist instead of chillers", rd: 30, durationMs: 60_000, prereq: "cool-hotaisle" }),
  item({ id: "cool-cdu", tab: "cooling", year: 2015, name: "Coolant distribution unit", spec: "A liquid-to-liquid heat exchanger rated for 650 kW, five chilled-water loops in one cabinet", rd: 36, durationMs: 70_000, prereq: "cool-chiller" }),
  item({ id: "cool-dlc", tab: "cooling", year: 2018, name: "Direct liquid cooling", spec: "Cold plates on every chip, fed from the end of the row", rd: 40, durationMs: 75_000, prereq: "cool-liquid" }),
];

// Year and month as one number, for putting projects in date order.
function dateKey(id, year) {
  return (Number(year) || 0) * 12 + ((RELEASE_MONTH[id] || 6) - 1);
}
// The first part of a kind builds on a project from the main table.
const CHAIN_START = { "board-altair": "case-s100", "case-atdesk": "case-plastic", "mod-300": "net-imp", "net-3c501": "net-eth", "drv-st506": "store-3380", "mem-4116": "mem-dram", "vid-cga": "cpu-8088", "vid-mda": "cpu-8088", "mon-5151": "cpu-8088", "snd-covox": "cpu-286", "pwr-at230": "pwr-at",
  // The first stick of a memory type builds on that type's standard.
  "mem-simm72-4": "mem-simm", "mem-ddr2-533": "mem-ddr2", "mem-ddr3-1066": "mem-ddr3" };

// Kinds whose research chains by maker line (see below).
const MAKER_LINES = ["board", "stick", "video", "accel", "sound", "addin"];
// A maker's first part of a kind builds on the part it copied.
const CLONE_START = { "board-imsai": "board-altair", "board-portable": "board-5150", "board-deskpro86": "board-5150", "board-turbopc": "board-5150", "vid-herc": "vid-mda", "vid-colorplus": "vid-cga" };

// Bench parts that need a project of their own get one: CPUs on the CPU tab
// (each after the last chip of its maker), boards on BOARDS, sticks on MEMORY.
{
  const have = new Set(RESEARCH.map((entry) => entry.id));
  const tabOf = { cpu: "cpu", board: "boards", stick: "memory", cache: "memory", video: "gpu", monitor: "gpu", bridge: "gpu", accel: "gpu", addin: "boards", sound: "sound", psu: "power", case: "cases", fpu: "cpu", drive: "storage", media: "storage", net: "network", modem: "network", cooler: "cooling" };
  const brand = (name) => name.split(" ")[0];
  const added = PARTS.filter((part) => part.fits.includes("bench") && part.research && !have.has(part.research))
    .sort((a, b) => a.year - b.year);
  for (const part of added) {
    if (have.has(part.research)) continue;
    const tab = part.researchTab || tabOf[part.kind];
    let prereq = null;
    const at = dateKey(part.research, part.year);
    if (tab === "cpu") {
      const earlier = RESEARCH.filter((e) => e.tab === "cpu" && dateKey(e.id, e.year) <= at && brand(e.name) === brand(part.name));
      prereq = earlier.sort((a, b) => dateKey(b.id, b.year) - dateKey(a.id, a.year))[0]?.id || null;
    } else {
      // Boards, memory and cards follow the last earlier part of their OWN
      // maker line (an Inland board after the Inland board before it, never
      // after a rival's), so the Inland CGA card follows no other maker's card
      // and the Altair 680 isn't the step before the IMSANE 8080. A line's
      // first part follows the part it copied (CLONE_START: the IMSANE 8080 is
      // an Altair 8800 clone), or the project it builds on (CHAIN_START), and
      // memory otherwise follows the last earlier memory of its own kind of
      // slot. Technology lines (drives, supplies, cases...) still follow the
      // last earlier part of their kind, so a 5.25-inch drive comes after the
      // 8-inch one, never before it.
      // Same-month parts go in name order so the chain never loops.
      const order = (q) => [dateKey(q.research, q.year), q.research];
      const before = (a, b) => order(a)[0] - order(b)[0] || (order(a)[1] < order(b)[1] ? -1 : order(a)[1] > order(b)[1] ? 1 : 0);
      const maker = (q) => (/^[A-Za-z]/.test(q.name) ? brand(q.name) : null);
      const earlier = PARTS.filter((q) => q.kind === part.kind && q.fits.includes("bench") && q.research && q.research !== part.research && before(q, part) < 0)
        .sort((a, b) => before(b, a));
      if (MAKER_LINES.includes(part.kind)) {
        const sameMaker = maker(part) ? earlier.find((q) => maker(q) === maker(part)) : null;
        const sameSlot = part.kind === "stick" ? earlier.find((q) => q.mem === part.mem) : null;
        prereq = sameMaker?.research || CLONE_START[part.research] || CHAIN_START[part.research] || sameSlot?.research || null;
      } else {
        prereq = earlier[0]?.research || CHAIN_START[part.research] || null;
      }
    }
    RESEARCH.push(item({
      id: part.research,
      tab,
      year: part.year,
      name: part.name,
      spec: part.spec.replace(/^\d{4}: /, "").replace(/\.$/, ""),
      rd: 6,
      durationMs: 40_000,
      prereq,
    }));
    have.add(part.research);
  }
}

// Each project's real month.
for (const entry of RESEARCH) entry.month = RELEASE_MONTH[entry.id] || 6;

const byId = Object.fromEntries(RESEARCH.map((entry) => [entry.id, entry]));

// The Facilities parts a project opens.
export function researchUnlocks(id) {
  return PARTS.filter((part) => part.research === id);
}

export function researchItem(id) {
  return byId[id] || null;
}


// The tech timeline opens once the first project's year is reached.
export const FIRST_RESEARCH_ID = "tab-hollerith";

// The year a project can start from: its real year, unless the row sets an
// earlier openYear (the Hollerith tabulator, the first teaching project).
export function researchOpenYear(entry) {
  if (!entry) return 0;
  return Number.isFinite(entry.openYear) ? entry.openYear : Number(entry.year) || 0;
}

// The picture a research row shows: the part it opens, else its own v5
// research icon (Batch 12C, Dec 13, 2026), else null (the row draws its
// seeded PixelMark). Returns { src } or null.
export function researchIcon(entry) {
  if (!entry) return null;
  const part = researchUnlocks(entry.id)[0];
  if (part?.icon) return { src: part.icon };
  if (entry.icon) return { src: entry.icon };
  return null;
}

export const TECH_OPENS = Math.min(...RESEARCH.filter((entry) => !entry.soon).map(researchOpenYear));

// The TECH page is reachable from the first era so the parts tree is
// always browsable. Individual projects still lock with researchLock
// until their year (the earliest open at TECH_OPENS).
export function techOpen(state) {
  return !!state;
}

export function readTechDone(raw) {
  if (!Array.isArray(raw)) return [];
  const out = [];
  for (const id of raw) {
    if (typeof id === "string" && byId[id] && !out.includes(id)) out.push(id);
  }
  return out.slice(0, RESEARCH.length);
}

// Server-room cooling and power that used to unlock with a computer project
// (Mark 1, Chippewa 1, Chippewa 2, Y-MP). Used once when loading a save from
// before these rows had projects of their own, so those parts stay buyable.
const KIT_FROM_SERVER = {
  "srv-mark1": ["pwr-mgset", "cool-roomac"],
  "srv-cray1": ["cool-freon"],
  "srv-cray2": ["cool-fluorinert"],
  "srv-ymp": ["cool-chiller"],
};
export function inheritKitResearch(state) {
  const done = new Set(readTechDone(state?.techDone));
  let added = false;
  for (const [from, ids] of Object.entries(KIT_FROM_SERVER)) {
    if (!done.has(from)) continue;
    for (const id of ids) {
      if (byId[id] && !done.has(id)) {
        done.add(id);
        added = true;
      }
    }
  }
  if (added) state.techDone = [...done];
  return added;
}

// Saves from before the merge kept server output in its own field. It's
// added to R&D points once, on load.
export function readResearchData(raw) {
  const n = Number(raw);
  if (!Number.isFinite(n) || n < 0) return 0;
  return Math.min(RD_CAP, n);
}

export function readTechJob(raw) {
  if (!raw || typeof raw !== "object") return null;
  const entry = byId[raw.id];
  if (!entry || entry.soon) return null;
  const durationMs = entry.durationMs;
  let progress = Number(raw.progressMs);
  if (!Number.isFinite(progress) || progress < 0) progress = 0;
  if (progress > durationMs) progress = durationMs;
  return { id: entry.id, progressMs: progress, durationMs };
}

export function serverOutput(state) {
  // Machines still being installed don't run yet (T5 item 61).
  const counts = liveCounts({ ...state, facilities: readFacilities(state?.facilities) }, "servers");
  const { work, speed, storage, need, boost } = serverStock(counts);
  // Each machine needs the disk of its day (part.diskGb) for full speed.
  const disk = need <= 0 ? 1 : storage >= need ? 1 : storage > 0 ? 0.5 : 0.25;
  // The PC build bench adds its own R&D.
  const bench = benchJob(state) ? 0 : benchStock(readFacilities(state?.facilities).bench, { oc: state?.benchOc !== false }).perSecond;
  // The starter machine adds a flat rate: no power, cooling or disk needed.
  const starter = starterRate(counts);
  return { work, speed, storage, need, bench, starter, boost: boost || 1, perSecond: work * speed * (boost || 1) * disk * RD_PER_WORK + bench + starter };
}

// While you're away the servers can only bank what their disks can hold:
// AWAY_BANK.baseHours of full output, plus AWAY_BANK.hoursPerSet for each
// full set of disk the newest machine needs (1 TB for a 2012 rack, 5 MB for a
// 1959 mainframe), up to AWAY_BANK.maxHours. The starter machine's punched
// cards just stack up (it banks all day, like the project timer); live play
// isn't capped either.
export const AWAY_BANK = { baseHours: 1, hoursPerSet: 1, maxHours: 8 };

export function awayBankHours(state) {
  const out = serverOutput(state);
  const sets = out.need > 0 ? out.storage / out.need : 0;
  return Math.min(AWAY_BANK.maxHours, AWAY_BANK.baseHours + AWAY_BANK.hoursPerSet * sets);
}

// The Welcome Back line on the R&D disk cap (Andrew, Dec 24, 2026): the hours
// of full output the disks held, to one decimal ("2.4", "8"), and whether
// more disk would raise it (below AWAY_BANK.maxHours).
// R&D points sit at the global RD_CAP (1B): the Welcome Back sheet says so
// on its own line whenever it opens at the cap (Andrew, Dec 25, 2026).
export function rdFull(state) {
  return (Number(state?.data) || 0) >= RD_CAP;
}

export const RD_FULL_LINE = "R&D points are full.";

export function awayBankLine(hours) {
  const h = Math.max(0, Math.floor((Number(hours) || 0) * 10) / 10);
  const shown = Number.isInteger(h) ? String(h) : h.toFixed(1);
  const more = h < AWAY_BANK.maxHours ? " More disk raises it." : "";
  return `R&D banked up to ${shown}h of full output (disk storage cap).${more}`;
}

export function awayBankCap(state) {
  const out = serverOutput(state);
  return (out.perSecond - out.starter) * 3600 * awayBankHours(state) + out.starter * 24 * 3600;
}

export function researchSpeed(state, now = Date.now()) {
  const out = serverOutput(state);
  // The lab's clean room (a project that uses polysilicon) adds 25% for a while.
  const clean = now > 0 && now < (state?.lab?.cleanUntil || 0) ? 1.25 : 1;
  return Math.min(8, 1 + out.work * out.speed * 0.08) * clean;
}

export function researchRows(tab) {
  return RESEARCH.filter((entry) => entry.tab === tab).slice().sort((a, b) => a.year - b.year || a.name.localeCompare(b.name));
}

// The in-game month. The company year comes from the newest era owned; its
// months then pass at a minute each of play (or faster when the run
// calendar is already past them). A save with no record has the whole year.
export const MONTH_MS = 60_000;
export function noteCompanyYear(state, now = Date.now()) {
  if (!state) return;
  const year = playerYear(state);
  const rec = state.companyYear;
  if (!rec || typeof rec !== "object" || !Number.isFinite(rec.at)) state.companyYear = { year, at: 0 };
  else if (rec.year !== year) state.companyYear = { year, at: now };
}
export function inGameMonth(state, now = Date.now()) {
  const year = playerYear(state);
  const rec = state?.companyYear;
  const since = rec && rec.year === year && Number.isFinite(rec.at) ? Math.max(0, now - rec.at) : Infinity;
  let month = 1 + Math.floor(since / MONTH_MS);
  const cal = calendarYearAt(state, now);
  if (cal != null && Math.floor(cal) > year) month = 12;
  else if (cal != null && Math.floor(cal) === year) month = Math.max(month, 1 + Math.floor((cal - year) * 12));
  return { year, month: Math.min(12, Math.max(1, month)) };
}

export function researchLock(state, entry, now = Date.now()) {
  if (!entry || entry.soon) return entry?.soon ? "Coming soon" : "Locked";
  const year = playerYear(state);
  const opensAt = researchOpenYear(entry);
  if (year < opensAt) return `Requires ${opensAt}`;
  if (opensAt === entry.year && year === entry.year && (entry.month || 1) > 1 && inGameMonth(state, now).month < entry.month) return `Opens in ${monthName(entry.month)} ${entry.year}`;
  const missing = researchPrereqs(entry).find((id) => !(state?.techDone || []).includes(id));
  if (missing) {
    const prior = byId[missing];
    return prior ? `Research ${prior.name} first` : "Locked";
  }
  return null;
}

// A second project can run beside the first once the PC build bench has a
// CPU with four or more cores (and it's running).
// Since 0.0.31 only one project runs at a time (a save with two running
// lets both finish).
export function secondTechSlot() {
  return false;
}

export function techJobs(state) {
  return [state?.techJob, state?.techJob2].filter(Boolean);
}

// Late projects also need refined materials, taken when they start.
export const RESEARCH_MATERIALS = {
  "cpu-alder32": { polysilicon: 100 },
  "card-b200": { polysilicon: 400 },
  "mem-ddr5-128": { polysilicon: 200 },
  "net-ibhdr": { ofcopper: 100 },
  "net-nvswitch": { ofcopper: 150 },
  "srv-crayex": { ofcopper: 300 },
  "net-ac": { hpge: 40 },
  "net-be": { hpge: 100 },
};
export function researchMaterials(entry) {
  return RESEARCH_MATERIALS[entry?.id] || null;
}
export function hasResearchMaterials(state, entry) {
  const need = researchMaterials(entry);
  return !need || Object.entries(need).every(([key, n]) => (state?.supply?.[key] || 0) >= n);
}

export function canStartResearch(state, id) {
  const entry = byId[id];
  if (!entry || entry.soon) return false;
  if (techJobs(state).some((job) => job.id === id)) return false;
  if (state?.techJob && (state?.techJob2 || !secondTechSlot(state))) return false;
  if ((state?.techDone || []).includes(id)) return false;
  if (researchLock(state, entry)) return false;
  if (!hasResearchMaterials(state, entry)) return false;
  return (Number(state?.data) || 0) >= researchPrice(state, entry);
}

// ---- Research queue (T3 item 23/24) ----
// One project runs at a time. Queue slots let more projects wait their turn;
// the next one starts by itself (and pays its R&D then) when the running one
// finishes. Slots are earned as Lab Projects in their era, never paid for
// with money.
export const QUEUE_SLOTS = [
  { id: "notebook", name: "LAB NOTEBOOK", year: 1951, cost: 6, blurb: "Write the next experiment down before this one ends: 1 research queue slot." },
  { id: "planning", name: "PROJECT PLANNING OFFICE", year: 1962, cost: 40, blurb: "A planning office schedules the lab's work: a 2nd queue slot." },
  { id: "gantt", name: "GANTT SOFTWARE", year: 1984, cost: 250, blurb: "Project charts on a desktop computer: a 3rd queue slot." },
  { id: "tracker", name: "ISSUE TRACKER", year: 1998, cost: 700, blurb: "Every task in one shared database: a 4th queue slot." },
];

export function queueSlots(state) {
  const n = Math.floor(Number(state?.lab?.queueSlots) || 0);
  return Math.max(0, Math.min(QUEUE_SLOTS.length, n));
}

export function readTechQueue(raw) {
  if (!Array.isArray(raw)) return [];
  const out = [];
  for (const id of raw) {
    const entry = typeof id === "string" ? byId[id] : null;
    if (entry && !entry.soon && !out.includes(id)) out.push(id);
  }
  return out.slice(0, QUEUE_SLOTS.length);
}

export function techQueue(state) {
  return readTechQueue(state?.techQueue);
}

// The next slot to earn, with why it can't be bought yet (or ok).
export function queueSlotQuote(state) {
  const slot = QUEUE_SLOTS[queueSlots(state)];
  if (!slot) return { ok: false, slot: null, reason: "Every queue slot is open." };
  if (playerYear(state) < slot.year) return { ok: false, slot, reason: `Opens in ${slot.year}.` };
  if ((Number(state?.data) || 0) < slot.cost) return { ok: false, slot, reason: `Needs ${slot.cost} R&D points.` };
  return { ok: true, slot };
}

export function buyQueueSlot(state) {
  const quote = queueSlotQuote(state);
  if (!quote.ok) return quote;
  state.data = Math.max(0, (Number(state.data) || 0) - quote.slot.cost);
  state.lab = { ...(state.lab || {}), queueSlots: queueSlots(state) + 1 };
  pushHeadline(state, `rd-queue-${quote.slot.id}`, `${companyCaps(state)} R&D: ${quote.slot.name} OPENS A RESEARCH QUEUE SLOT`);
  return { ok: true, slot: quote.slot };
}

// The next away shift to earn (T4 item 42), with why it can't be bought yet.
export function awayShiftQuote(state) {
  const shift = AWAY_SHIFTS[awayShifts(state)];
  if (!shift) return { ok: false, shift: null, reason: "Every away shift is earned." };
  if (playerYear(state) < shift.year) return { ok: false, shift, reason: `Opens in ${shift.year}.` };
  if ((Number(state?.data) || 0) < shift.cost) return { ok: false, shift, reason: `Needs ${shift.cost} R&D points.` };
  return { ok: true, shift };
}

export function buyAwayShift(state) {
  const quote = awayShiftQuote(state);
  if (!quote.ok) return quote;
  state.data = Math.max(0, (Number(state.data) || 0) - quote.shift.cost);
  state.lab = { ...(state.lab || {}), awayShifts: awayShifts(state) + 1 };
  pushHeadline(state, `rd-away-${quote.shift.id}`, `${companyCaps(state)} R&D: ${quote.shift.name} KEEPS THE PLANT EARNING LONGER`);
  return { ok: true, shift: quote.shift };
}

// Why a project can't join the queue, or null. A project whose only lock is
// a prerequisite that is running or queued ahead of it may wait behind it.
export function queueBlock(state, id) {
  const entry = byId[id];
  if (!entry || entry.soon) return "Locked";
  if (!state?.techJob) return "Nothing is running: start it instead.";
  if ((state.techDone || []).includes(id)) return "Done";
  if (techJobs(state).some((job) => job.id === id)) return "Running";
  const queue = techQueue(state);
  if (queue.includes(id)) return "Queued";
  if (queue.length >= queueSlots(state)) return queueSlots(state) ? "Queue full" : "No queue slot yet";
  const ahead = new Set([...techJobs(state).map((job) => job.id), ...queue]);
  const lock = researchLock(state, entry);
  if (lock) {
    const missing = researchPrereqs(entry).filter((id) => !(state?.techDone || []).includes(id));
    const waitingOnQueue = missing.length > 0 && missing.every((id) => ahead.has(id)) && lock.startsWith("Research ");
    if (!waitingOnQueue) return lock;
  }
  return null;
}

export function canQueueResearch(state, id) {
  return queueBlock(state, id) === null;
}

export function queueResearch(state, id) {
  if (!canQueueResearch(state, id)) return { ok: false };
  state.techQueue = [...techQueue(state), id];
  return { ok: true };
}

export function unqueueResearch(state, id) {
  const queue = techQueue(state);
  if (!queue.includes(id)) return { ok: false };
  // Anything queued behind it that needed it goes too.
  const drop = new Set([id]);
  let changed = true;
  while (changed) {
    changed = false;
    for (const qid of queue) {
      if (drop.has(qid)) continue;
      if (researchPrereqs(byId[qid]).some((pid) => drop.has(pid))) {
        drop.add(qid);
        changed = true;
      }
    }
  }
  state.techQueue = queue.filter((qid) => !drop.has(qid));
  return { ok: true };
}

// With nothing running, start the first queued project that can start. A
// project that can never start (done, gone) leaves the queue; one waiting on
// points or materials keeps its place and the queue waits.
export function startQueued(state) {
  if (!state || state.techJob) return false;
  let queue = techQueue(state);
  while (queue.length) {
    const id = queue[0];
    const entry = byId[id];
    if (!entry || entry.soon || (state.techDone || []).includes(id)) {
      queue = queue.slice(1);
      continue;
    }
    if (canStartResearch(state, id)) {
      state.techQueue = queue.slice(1);
      return startResearch(state, id).ok;
    }
    break;
  }
  state.techQueue = queue;
  return false;
}

// Why the head of the queue is waiting, or null.
export function queueWait(state) {
  if (state?.techJob) return null;
  const id = techQueue(state)[0];
  const entry = id && byId[id];
  if (!entry) return null;
  const lock = researchLock(state, entry);
  if (lock) return lock;
  if (!hasResearchMaterials(state, entry)) return "Waiting for materials";
  const cost = researchPrice(state, entry);
  if ((Number(state.data) || 0) < cost) return `Waiting for ${cost.toLocaleString("en-US")} R&D`;
  return null;
}

// When each queued project should start, in ms from now, at today's research
// speed: the queue starts once every running project is done (startQueued only
// runs with the lab free), then each one waits for the ones ahead of it.
// { [id]: { startsInMs } }, or { [id]: { note } } while the lab is idle and the
// head of the queue is held up (points, materials, a prereq), since then no
// time can be promised.
export function queueStarts(state, speed = researchSpeed(state)) {
  const out = {};
  const queue = techQueue(state);
  if (!queue.length) return out;
  const rate = Math.max(1, Number(speed) || 1);
  const jobs = techJobs(state).map(readTechJob).filter(Boolean);
  if (!jobs.length) {
    const wait = queueWait(state);
    if (wait) {
      queue.forEach((id, i) => {
        out[id] = { note: i === 0 ? wait : `After ${byId[queue[0]]?.name || "the project ahead"}` };
      });
      return out;
    }
  }
  let t = jobs.reduce((m, job) => Math.max(m, (job.durationMs - job.progressMs) / rate), 0);
  for (const id of queue) {
    const entry = byId[id];
    if (!entry) continue;
    out[id] = { startsInMs: Math.max(0, t) };
    t += (Number(entry.durationMs) || 0) / rate;
  }
  return out;
}

// ---- Home PC vs server room (T3 item 57) ----
// Where a project's hardware is used: the PC Build Bench, the server room,
// or the mine and cluster plants. Projects that open nothing go by their tab.
const WHERE_LABEL = { bench: "Bench", servers: "Server room", mine: "Mine", cluster: "Training cluster" };
const ROOM_TABS = new Set(["servers"]);
const ROOM_IDS = new Set(["tab-hollerith", "pwr-switch", "net-imp"]);
export function researchWhere(entry) {
  if (!entry) return [];
  const fits = [...new Set(researchUnlocks(entry.id).flatMap((part) => part.fits || []))];
  if (fits.length) return ["bench", "servers", "mine", "cluster"].filter((id) => fits.includes(id));
  return ROOM_TABS.has(entry.tab) || ROOM_IDS.has(entry.id) ? ["servers"] : ["bench"];
}
export function researchWhereLabel(entry) {
  return researchWhere(entry).map((id) => WHERE_LABEL[id]).join(" + ");
}
// "home": the Home PC section; "room": the server room (and other plants).
export function researchSection(entry, section) {
  const where = researchWhere(entry);
  if (section === "home") return where.includes("bench");
  return where.some((id) => id !== "bench");
}

// Server tiers (T3 item 60): mainframes, then minicomputers and servers, and
// supercomputers as their own line.
export const SERVER_TIERS = [
  { id: "mainframe", label: "MAINFRAMES", note: "Valve and transistor machines that fill a room." },
  { id: "mini", label: "MINIS AND SERVERS", note: "Minicomputers, then rack and blade servers." },
  { id: "super", label: "SUPERCOMPUTERS", note: "Seymour Cray's line: the Command Data 6600 and 7600, then the Chippewa machines, and the fastest computers of each year after them." },
];
// The massively parallel machines and the TOP500 leaders of their day.
const SUPER_IDS = ["srv-cm2", "srv-cm5", "srv-ascired", "srv-deepblue", "srv-earthsim", "srv-bgl", "srv-roadrunner", "srv-k", "srv-fugaku"];
export function serverTier(entry) {
  if (!entry || entry.tab !== "servers") return null;
  if (["srv-mark1", "srv-701", "srv-650", "srv-704", "srv-1401", "srv-7090", "srv-360", "srv-3081", "srv-3090", "srv-z900", "srv-z16"].includes(entry.id)) return "mainframe";
  if (/^(Chippewa|Command Data)/.test(entry.name) || SUPER_IDS.includes(entry.id)) return "super";
  return "mini";
}

export function startResearch(state, id) {
  const entry = byId[id];
  if (!canStartResearch(state, id)) return { ok: false };
  state.data = Math.max(0, (Number(state.data) || 0) - researchPrice(state, entry));
  const need = researchMaterials(entry);
  if (need) {
    const supply = { ...(state.supply || {}) };
    for (const [key, n] of Object.entries(need)) supply[key] = Math.max(0, (supply[key] || 0) - n);
    state.supply = supply;
  }
  const job = { id: entry.id, progressMs: 0, durationMs: entry.durationMs };
  if (!state.techJob) state.techJob = job;
  else state.techJob2 = job;
  pushHeadline(state, `rd-start-${entry.id}`, `${companyCaps(state)} R&D: ${entry.name.toUpperCase()} RESEARCH STARTS`);
  return { ok: true };
}

function finishResearch(state, id) {
  const entry = byId[id];
  if (!entry) return;
  const done = readTechDone(state.techDone);
  if (!done.includes(id)) done.push(id);
  state.techDone = done;
  if (state.techJob?.id === id) state.techJob = null;
  if (state.techJob2?.id === id) state.techJob2 = null;
  pushHeadline(state, `rd-done-${id}`, `${companyCaps(state)} R&D: ${entry.name.toUpperCase()} RESEARCH COMPLETE`);
}

// ms of real time. Servers make the bar move faster than the wall clock.
// rate: share of the plant's R&D output (OFFLINE_RATE while away). The
// project timer itself runs on the real clock, like upgrade installs.
// cap: the most R&D this call may add (awayBankCap for a stretch away).
// `out`, when given, gets `banked`: the R&D points this call really added
// (after the away cap and RD_CAP), for the Welcome Back report, and
// `capped`: whether the away cap held some back (Dec 24, 2026).
export function advanceResearch(state, ms, rate = 1, cap = Infinity, out = null) {
  if (out) {
    out.banked = 0;
    out.capped = false;
  }
  if (!state || !(ms > 0) || !Number.isFinite(ms)) return false;
  noteCompanyYear(state);
  const made = serverOutput(state).perSecond * (ms / 1000) * (rate > 0 ? rate : 0);
  const gain = Math.min(made, cap >= 0 ? cap : 0);
  if (out) out.capped = made > gain;
  if (gain > 0) {
    const before = Number(state.data) || 0;
    state.data = Math.min(RD_CAP, before + gain);
    if (out) out.banked = Math.max(0, state.data - before);
  }
  let finished = false;
  for (const slot of ["techJob", "techJob2"]) {
    const job = readTechJob(state[slot]);
    state[slot] = job;
    if (!job) continue;
    job.progressMs = Math.min(job.durationMs, job.progressMs + ms * researchSpeed(state));
    if (job.progressMs >= job.durationMs - 0.001) {
      finishResearch(state, job.id);
      finished = true;
    }
  }
  // A second project only finishes into the first slot's place.
  if (!state.techJob && state.techJob2) {
    state.techJob = state.techJob2;
    state.techJob2 = null;
  }
  // The next queued project starts as soon as the lab is free.
  if (!state.techJob && startQueued(state)) finished = true;
  if (finished) return "done";
  return gain > 0 ? "gain" : false;
}

export function grantOwnedResearch(state) {
  const done = new Set(readTechDone(state?.techDone));
  const biz = earthBiz(state);
  for (const rowId of ["cpu", "gpu"]) {
    const index = BUSINESSES.findIndex((cfg) => cfg.id === rowId);
    const owned = index >= 0 ? (biz[index]?.owned || 0) : 0;
    for (const gen of GENERATIONS[rowId] || []) {
      if (owned >= gen.need && byId[gen.id]) done.add(gen.id);
    }
  }
  state.techDone = [...done];
}

// Prerequisites that are not themselves generation ids still block the chain.
// Owned-count grants only the generation ids, so a migrated 386 is done even
// if 286 was never a generation. Fill the gaps so the chain stays consistent.
export function fillResearchGaps(state) {
  const done = new Set(readTechDone(state?.techDone));
  let changed = true;
  while (changed) {
    changed = false;
    for (const entry of RESEARCH) {
      if (entry.soon || !done.has(entry.id)) continue;
      // Only back-fill a missing prerequisite when a later generation the
      // player already earned implies they passed that year.
      for (const pid of researchPrereqs(entry)) {
        if (done.has(pid)) continue;
        done.add(pid);
        changed = true;
      }
    }
  }
  state.techDone = [...done];
}

// A save well past 1951 that never built a research server is stuck on the
// punch-card machine. Give it the Irwell Mark 1 project and one Mark 1 with
// its generator and air conditioner, free.
export function rescuePunchCardSave(state) {
  if (!state || playerYear(state) < 1965) return false;
  const facilities = readFacilities(state.facilities);
  const servers = facilities.servers || {};
  const hasServer = PARTS.some((part) => part.kind === "server" && (Number(servers[part.id]) || 0) > 0);
  if (hasServer) return false;
  const done = new Set(readTechDone(state.techDone));
  done.add(FIRST_RESEARCH_ID);
  done.add("srv-mark1");
  done.add("pwr-mgset");
  done.add("cool-roomac");
  state.techDone = [...done];
  facilities.servers = { ...servers, mark1: 1, mgset: Math.max(1, Number(servers.mgset) || 0), roomac: Math.max(1, Number(servers.roomac) || 0) };
  state.facilities = facilities;
  pushHeadline(state, "rescue-mark1", "R&D: YOUR FIRST RESEARCH SERVER, AN IRWELL MARK 1, IS RUNNING");
  return true;
}

// The three 1970s supplies that came inside the first home computers left
// POWER research for the Museum (Andrew, Nov 29, 2026). Old saves that paid
// for them get that R&D back, once (Andrew, Dec 16, 2026, 1:25 PM CT). These
// are the rows as they were from 6fd29c4 (Nov 29, 2026) until they were
// removed: same rd and year in every build that had them, and the cost curve
// (RD_COST_SCALE 8, base 1970, doubling every 15 years) never changed, so
// researchCost() gives exactly what the player paid. The cost depends only on
// the row, never on the player's state.
export const MUSEUM_SUPPLY_RESEARCH = {
  "pwr-altair": { id: "pwr-altair", year: 1975, rd: 3 },
  "pwr-holt": { id: "pwr-holt", year: 1977, rd: 4 },
  "pwr-trs80": { id: "pwr-trs80", year: 1977, rd: 4 },
};

// Refund, from the raw saved lists (readTechDone / readTechJob drop these ids
// now that the rows are gone). Each id counts once: researched (techDone) or
// running when the save was written (techJob / techJob2, paid when it
// started). Queued projects are not paid until they start, so they get
// nothing. Once refunded the ids are gone from the save, so loading it again
// refunds nothing: no new save field is needed. Returns the R&D credited.
export function refundMuseumSupplyResearch(state, raw) {
  if (!state || !raw || typeof raw !== "object") return 0;
  const ids = new Set();
  if (Array.isArray(raw.techDone)) for (const id of raw.techDone) if (typeof id === "string" && MUSEUM_SUPPLY_RESEARCH[id]) ids.add(id);
  for (const job of [raw.techJob, raw.techJob2]) if (job && typeof job === "object" && MUSEUM_SUPPLY_RESEARCH[job.id]) ids.add(job.id);
  // A queued one was never paid (it pays when it starts); drop it quietly.
  if (Array.isArray(state.techQueue)) state.techQueue = state.techQueue.filter((id) => !(typeof id === "string" && MUSEUM_SUPPLY_RESEARCH[id]));
  if (!ids.size) return 0;
  let refund = 0;
  for (const id of ids) refund += researchCost(MUSEUM_SUPPLY_RESEARCH[id]);
  state.data = (Number(state.data) || 0) + refund;
  const drop = (id) => typeof id === "string" && !!MUSEUM_SUPPLY_RESEARCH[id];
  if (Array.isArray(state.techDone)) state.techDone = state.techDone.filter((id) => !drop(id));
  for (const slot of ["techJob", "techJob2"]) if (state[slot] && drop(state[slot].id)) state[slot] = null;
  pushHeadline(state, "museum-supply-refund", "1970S SUPPLIES MOVED TO THE MUSEUM: " + refund.toLocaleString("en-US") + " R&D REFUNDED");
  return refund;
}
