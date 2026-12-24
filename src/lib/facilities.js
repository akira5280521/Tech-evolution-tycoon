// Two late-game plants. Pay is a share of current business income,
// capped at 5% for both together, so the plants never outgrow the businesses.
// While the game is minimized or closed they earn at the away rate
// (OFFLINE_RATE), like everything else.
// Bitbark is a game coin: nothing here is real currency, a wallet, or a link.
//
// speed = min(1, min(power watts, cooling watts) / GPU watts).
// A plant's power is its cards' work x speed x memory factor, in Raster 3060s.
// Its share of business income is STARTER_SHARE x sqrt(power): one full 3060
// is STARTER_SHARE, and each better card still adds, a little less each time,
// until both plants together reach SHARE_CAP.

import { BUSINESSES } from "./gameConfig.js";
import { ERA_YEAR, playerYear } from "./eraYear.js";
import { BENCH_PARTS, BENCH_RD, MULTI_FAMILY, price } from "./benchParts.js";
import { FIELD_ENGINEERS, benchBuildMs, installMs, installSet, readStages, roomBuildMs } from "./stages.js";
import { addEarthCash, canSpendEarthCash, earthBiz, spendEarthCash } from "./world.js";

export const SHARE_CAP = 0.05;
export const STARTER_SHARE = 0.0009;
export const MAX_PART = 24;
const TWIN_ADDINS = ["a-voodoo2", "a-blaster2"];
const ROOM_UNITS = 60;
const REFERENCE_WORK = 13;
export const MINE_RAM_GB = 16;
// A DDR3 mining board (2010-2013) runs full on two 2 GB sticks; once a DDR4
// stick is in, the board is a DDR4 one and wants MINE_RAM_GB.
export const MINE_DDR3_RAM_GB = 4;
// The milk crates that come with the mine hold this many cards. Frames
// (kind "frame", researched and bought like a supply) add their slots.
export const MINE_CRATE_SLOTS = 4;
// The research that opens the mine (with Tablets owned this run).
export const MINE_RESEARCH = "mine-opencl";

// The cluster trains the biggest model its memory allows. Frontier needs
// 512 GB of RAM (16 DDR4 sticks, or 8 DDR5); Foundation needs 2 TB, a full
// DDR5 board like an H100 server (32 x 64 GB), and about 1.4 TB on the cards,
// like an eight-card B200 server.
export const TIERS = [
  { id: "foundation", name: "Foundation", vram: 1400, ram: 2048, mult: 3.5 },
  { id: "frontier", name: "Frontier", vram: 400, ram: 512, mult: 3 },
  { id: "mural", name: "Mural", vram: 80, ram: 128, mult: 2.2 },
  { id: "portrait", name: "Portrait", vram: 24, ram: 64, mult: 1.6 },
  { id: "sketch", name: "Sketch", vram: 12, ram: 32, mult: 1 },
];

// Memory boards. The mine runs on a mining motherboard: 2 slots of desktop
// memory, 32 GB at most: DDR3 until the first DDR4 stick (the 2011 crate
// rigs), then DDR4 (the 2017 B250 mining boards). The cluster runs on a
// dual-socket server board with 32 slots: DDR4 (EPYC "Rome" class, as in the
// 2020 A100 servers) until the first DDR5 stick, then a DDR5 board (as in the
// 2022 H100 servers). DDR4 and DDR5 sticks don't fit the same board, so the
// first DDR5 stick takes the DDR4 sticks out (sold back at half what they
// cost). When every slot is full, a bigger stick replaces the smallest one
// (also sold back at half); a stick no bigger than that can't be added.
export const BOARDS = {
  mine: { slots: 2, maxGb: 32, name: "mining board (32 GB at most)" },
  cluster: { slots: 32, maxGb: Infinity, name: "server board" },
};
const SELL_BACK = 0.5;

export const FACILITIES = [
  {
    id: "servers",
    // One short line for the HQ card (T4 item 20); the page keeps the blurb.
    short: "Makes R&D points for research.",
    name: "RESEARCH SERVERS",
    icon: "/icons/facilities/servers.png",
    blurb: "Research machines make R&D points: a punch-card multiplier from the start, servers from Mainframes. Spend them on the R&D LAB tab and the TECH timeline.",
  },
  {
    id: "bench",
    // One short line for the HQ card (T4 item 20); the page keeps the blurb.
    short: "Builds one PC that makes R&D points.",
    name: "PC BUILD BENCH",
    icon: "/icons/facilities/bench.png",
    blurb: "One PC at a time, built from parts that fit: a board, a CPU for its socket, and memory for its slots. It makes R&D points.",
  },
  {
    id: "mine",
    // One short line for the HQ card (T4 item 20); the page keeps the blurb.
    short: "Mints Bitbark for a little extra income.",
    name: "BITBARK MINE",
    icon: "/icons/facilities/mine.png",
    blurb: "Graphics cards mint Bitbark, a game coin. It cannot be traded or taken out of the game.",
  },
  {
    id: "cluster",
    // One short line for the HQ card (T4 item 20); the page keeps the blurb.
    short: "Trains AI models for extra income.",
    name: "TRAINING CLUSTER",
    icon: "/icons/facilities/cluster.png",
    blurb: "The cluster trains a model and bills the studio. A bigger model needs more memory.",
  },
];

// Every part opens in its real year (the company's newest era must have
// reached it) and, past the first machine-room kit, once it's researched on
// the Tech page (part.research). Prices and output are game numbers; names
// are parodies with real model numbers, specs are the real hardware's.
//
// The research servers have two kinds of room. Machine-room computers
// (1951-1977) each need a motor-generator set and an air conditioner of their
// own (group "room", counted per machine). Rack servers (1989 on) draw watts
// from rack supplies and fans (group "rack"). Disks serve both: each machine
// needs the disk of its day (diskGb) for full speed.
export const PARTS = [
  // --- Mine and cluster ----------------------------------------------------
  // The 2009-2012 mine cards (the first GPU miners ran on them). The 5870 and
  // 7970 open with the bench cards' research, so neither is charged twice.
  { id: "artix5870", kind: "gpu", name: "Artix 5870 mining card", icon: "/icons/parts/artix5870.png", fits: ["mine"], year: 2009, research: "vid-5870", cost: 600_000_000, coef: 1.55, watts: 188, vram: 1, work: 3, spec: "1 GB GDDR5, 188 W, 2.72 TFLOPS FP32. A 5870-class card." },
  { id: "artix5970", kind: "gpu", name: "Artix 5970", icon: "/icons/parts/artix5970.png", fits: ["mine"], year: 2009, research: "vid-5970", cost: 800_000_000, coef: 1.55, watts: 294, vram: 2, work: 5, spec: "2 GB GDDR5 (two Cypress chips), 294 W, 4.64 TFLOPS FP32. A 5970-class card." },
  { id: "alder6990", kind: "gpu", name: "Alder 6990", icon: "/icons/parts/alder6990.png", fits: ["mine"], year: 2011, research: "vid-6990", cost: 800_000_000, coef: 1.55, watts: 375, vram: 4, work: 5, spec: "4 GB GDDR5 (two Cayman chips), 375 W, 5.10 TFLOPS FP32. A 6990-class card." },
  { id: "alder7970", kind: "gpu", name: "Alder 7970 mining card", icon: "/icons/parts/alder7970.png", fits: ["mine"], year: 2012, research: "vid-7970", cost: 700_000_000, coef: 1.55, watts: 250, vram: 3, work: 4, spec: "3 GB GDDR5, 250 W, 3.79 TFLOPS FP32. A 7970-class card." },
  // Mining frames: each adds card slots to the mine (the crates that come
  // with it hold MINE_CRATE_SLOTS). Researched, then bought with cash.
  { id: "rack-4u8", kind: "frame", name: "Gridbay SYS-4027GR-TR", icon: "/icons/parts/rack-4u8.png", fits: ["mine"], year: 2013, research: "rack-4u8", cost: 1_200_000_000, coef: 1.35, slots: 8, maker: "GRIDBAY", spec: "A 4U server for eight double-width cards, up to four 1,600 W supplies. Built for GPU computing, and it holds a mine's cards as well." },
  { id: "rack-t6", kind: "frame", name: "6-card T-slot frame", icon: "/icons/parts/rack-t6.png", fits: ["mine"], year: 2014, research: "rack-t6", cost: 400_000_000, coef: 1.35, slots: 6, maker: "T-SLOT", spec: "An open frame of aluminium extrusion for six cards on risers. Miners bolted these together themselves; ready-made T-slot trays for six cards were advertised from January 2014." },
  { id: "rack-t8", kind: "frame", name: "Rosewon't R2030002-0118", icon: "/icons/parts/rack-t8.png", fits: ["mine"], year: 2018, research: "rack-t8", cost: 800_000_000, coef: 1.35, slots: 8, maker: "ROSEWON'T", spec: "An open-air steel frame for eight cards, two ATX supplies and five 120 mm fans. It stacks." },
  { id: "rack-t12", kind: "frame", name: "Alphawarm Mining Rig 12", icon: "/icons/parts/rack-t12.png", fits: ["mine"], year: 2018, research: "rack-t12", cost: 1_500_000_000, coef: 1.35, slots: 12, maker: "ALPHAWARM", spec: "An open steel frame for twelve cards on two trays, two boards and four supplies. It takes 360 mm radiators too." },
  { id: "raster1080", kind: "gpu", name: "Raster 1080 compute card", icon: "/icons/parts/raster1080.png", fits: ["mine", "cluster"], year: 2016, research: "card-1080", cost: 2_000_000_000, coef: 1.55, watts: 180, vram: 8, work: 9, spec: "8 GB GDDR5X, 180 W, 8.9 TFLOPS FP32. A 1080-class card." },
  { id: "tensorP100", kind: "gpu", name: "Raster P100", icon: "/icons/parts/tensorP100.png", fits: ["cluster"], year: 2016, research: "card-p100", cost: 12_000_000_000, coef: 1.55, watts: 300, vram: 16, work: 21, spec: "16 GB HBM2, 300 W, 21 TFLOPS FP16. A P100 SXM2." },
  { id: "tensorV100", kind: "gpu", name: "Raster V100", icon: "/icons/parts/tensorV100.png", fits: ["cluster"], year: 2017, research: "card-v100", cost: 80_000_000_000, coef: 1.55, watts: 300, vram: 16, work: 60, spec: "16 GB HBM2, 300 W, 125 TFLOPS on its tensor cores. A V100 SXM2." },
  { id: "raster3060", kind: "gpu", name: "Raster 3060", icon: "/icons/parts/raster3060.png", fits: ["mine", "cluster"], year: 2021, research: "card-3060", cost: 3_200_000_000, coef: 1.55, watts: 170, vram: 12, work: 13, spec: "12 GB GDDR6, 170 W, 12.7 TFLOPS FP32. A 3060-class card." },
  { id: "raster3090", kind: "gpu", name: "Raster 3090", icon: "/icons/parts/raster3090.png", fits: ["mine", "cluster"], year: 2020, research: "card-3090", cost: 28_000_000_000, coef: 1.55, watts: 350, vram: 24, work: 36, spec: "24 GB GDDR6X, 350 W, 35.6 TFLOPS FP32. A 3090-class card." },
  { id: "raster4090", kind: "gpu", name: "Raster 4090 compute card", icon: "/icons/parts/raster4090.png", fits: ["mine", "cluster"], year: 2022, research: "card-4090", cost: 90_000_000_000, coef: 1.55, watts: 450, vram: 24, work: 83, spec: "24 GB GDDR6X, 450 W, 82.6 TFLOPS FP32. A 4090-class card." },
  { id: "tensorA100", kind: "gpu", name: "Raster A100", icon: "/icons/parts/tensorA100.png", fits: ["cluster"], year: 2020, research: "card-a100", cost: 220_000_000_000, coef: 1.55, watts: 400, vram: 80, work: 78, spec: "80 GB HBM2e, 400 W, 19.5 TFLOPS FP32 and 156 TFLOPS TF32. An A100 80 GB." },
  { id: "tensorH100", kind: "gpu", name: "Raster H100", icon: "/icons/parts/tensorH100.png", fits: ["cluster"], year: 2022, research: "card-h100", cost: 700_000_000_000, coef: 1.55, watts: 700, vram: 80, work: 160, spec: "80 GB HBM3, 700 W, 67 TFLOPS FP32 and about 990 TFLOPS TF32. An H100 SXM." },
  { id: "tensorB200", kind: "gpu", name: "Raster B200", icon: "/icons/parts/tensorB200.png", fits: ["cluster"], year: 2024, research: "card-b200", cost: 2_200_000_000_000, coef: 1.55, watts: 1000, vram: 192, work: 400, spec: "192 GB HBM3e, about 1,000 W, two dies on one package. A B200-class board." },
  { id: "ddr3_2", kind: "ram", gen: "DDR3", name: "2 GB DDR3-1333 mining stick", icon: "/icons/parts/ddr3_2.png", fits: ["mine"], year: 2007, research: "mem-ddr3-1333", cost: 50_000_000, coef: 1.4, gb: 2, spec: "2 GB DDR3-1333 desktop stick (unbuffered), PC3-10600. Two fill a 2011 mining board." },
  { id: "ddr4_16", kind: "ram", gen: "DDR4", name: "16 GB DDR4-2400", icon: "/icons/parts/ddr4_16.png", fits: ["mine"], year: 2014, research: "mem-ddr4", cost: 150_000_000, coef: 1.4, gb: 16, spec: "16 GB DDR4-2400 desktop stick (unbuffered), PC4-19200." },
  { id: "ddr4_32", kind: "ram", gen: "DDR4", name: "32 GB DDR4-2400", icon: "/icons/parts/ddr4_32.png", fits: ["cluster"], year: 2014, research: "mem-ddr4", cost: 600_000_000, coef: 1.4, gb: 32, spec: "32 GB DDR4-2400 registered server stick (RDIMM), PC4-19200." },
  { id: "ddr5_64", kind: "ram", gen: "DDR5", name: "64 GB DDR5-4800", icon: "/icons/parts/ddr5_64.png", fits: ["cluster"], year: 2022, research: "mem-ddr5-64", cost: 4_000_000_000, coef: 1.4, gb: 64, spec: "64 GB DDR5-4800 registered server stick (RDIMM), PC5-38400." },
  { id: "ddr5_128", kind: "ram", gen: "DDR5", name: "128 GB DDR5-6400", icon: "/icons/parts/ddr5_128.png", fits: ["cluster"], year: 2024, research: "mem-ddr5-128", cost: 20_000_000_000, coef: 1.4, gb: 128, spec: "128 GB DDR5-6400 registered server stick (RDIMM), PC5-51200." },
  { id: "fans", group: "rack", kind: "cool", name: "Case fans", icon: "/icons/parts/fans.png", fits: ["mine", "cluster", "servers"], year: 1994, research: "cool-fan", cost: 200_000_000, coef: 1.35, cool: 250, spec: "1994: moves 250 W of heat." },
  { id: "tower", group: "rack", kind: "cool", name: "Tower cooler", icon: "/icons/parts/tower.png", fits: ["mine", "cluster", "servers"], year: 2001, research: "cool-pipe", cost: 1_500_000_000, coef: 1.35, cool: 350, spec: "2001: a dual-tower air cooler, 350 W." },
  { id: "liquid", group: "rack", kind: "cool", name: "360 mm liquid", icon: "/icons/parts/liquid.png", fits: ["mine", "cluster", "servers"], year: 2008, research: "cool-liquid", cost: 6_000_000_000, coef: 1.35, cool: 700, spec: "2008: a 360 mm liquid loop, 700 W." },
  { id: "immersion", group: "rack", kind: "cool", name: "Immersion tank", icon: "/icons/parts/immersion.png", fits: ["mine", "cluster", "servers"], year: 2022, research: "cool-immersion", cost: 40_000_000_000, coef: 1.35, cool: 2000, spec: "2022: the whole rack sits in a dielectric bath. 2,000 W." },
  { id: "psu750", group: "rack", kind: "power", name: "750 W supply", icon: "/icons/parts/psu750.png", fits: ["mine", "cluster", "servers"], year: 2008, research: "pwr-gold", cost: 800_000_000, coef: 1.35, power: 750, spec: "2008: 750 W ATX supply, 80 Plus Gold." },
  { id: "psu1200", group: "rack", kind: "power", name: "1200 W supply", icon: "/icons/parts/psu1200.png", fits: ["mine", "cluster", "servers"], year: 2009, research: "pwr-plat", cost: 3_500_000_000, coef: 1.35, power: 1200, spec: "2009: 1,200 W ATX supply, 80 Plus Platinum." },
  { id: "psu1600", group: "rack", kind: "power", name: "1600 W supply", icon: "/icons/parts/psu1600.png", fits: ["mine", "cluster", "servers"], year: 2015, research: "pwr-titan", cost: 12_000_000_000, coef: 1.35, power: 1600, spec: "2015: 1,600 W, 80 Plus Titanium, for a rack of data-center cards." },

  // --- Research servers: the starter machine. Open from the first era (the
  // only server part that is), cheap, plugs into the wall (no generator or
  // air conditioner), and makes a small flat R&D rate.
  { id: "tab601", kind: "tabulator", group: "room", starter: true, name: "Inland 601 Multiplying Punch", icon: "/icons/parts/tab601.png", fits: ["servers"], year: 1931, research: null, cost: 5, coef: 2.5, max: 6, watts: 0, rd: 0.005, spec: "1931: reads two 8-digit numbers from a punched card, multiplies them with relays and punches the product onto the same card. Plugs into the wall: no generator or air conditioner." },

  // --- Research servers: machine room (one generator and one air conditioner each)
  { id: "mark1", kind: "server", group: "room", name: "Irwell Mark 1", icon: "/icons/parts/mark1.png", fits: ["servers"], year: 1951, research: "srv-mark1", cost: 10_000, coef: 5, watts: 1, work: 2, diskGb: 0.001, spec: "1951: about 4,000 valves, the first commercial computer to be installed." },
  { id: "ibm7090", kind: "server", group: "room", name: "Inland 7090", icon: "/icons/parts/ibm7090.png", fits: ["servers"], year: 1959, research: "srv-7090", cost: 300_000, coef: 5, watts: 1, work: 4, diskGb: 0.005, spec: "1959: more than 50,000 transistors, about six times the valve machine it replaced." },
  { id: "s360", kind: "server", group: "room", name: "Inland 360/50", icon: "/icons/parts/s360.png", fits: ["servers"], year: 1965, research: "srv-360", cost: 3_000_000, coef: 5, watts: 1, work: 6, diskGb: 0.00725, spec: "1965: one of a family of machines that all ran the same programs." },
  { id: "pdp1120", kind: "server", group: "room", name: "Maynard 11/20", icon: "/icons/parts/pdp1120.png", fits: ["servers"], year: 1970, research: "srv-1120", cost: 10_000_000, coef: 5, watts: 1, work: 8, diskGb: 0.1, spec: "1970: a 16-bit minicomputer in one cabinet." },
  { id: "vax780", kind: "server", group: "room", name: "Maynard 11/780", icon: "/icons/parts/vax780.png", fits: ["servers"], year: 1977, research: "srv-780", cost: 400_000_000, coef: 5, watts: 1, work: 24, diskGb: 0.1, spec: "1977: 32-bit; its speed became the yardstick called 1 MIPS." },
  // Supercomputers: machine-room computers with their own coolant. Each needs
  // two or more generators (watts here count generators) and coolers of its
  // kind: Freon, Fluorinert, or a chilled-water loop.
  { id: "cray1", kind: "server", group: "room", coolant: "freon", name: "Chippewa 1", icon: "/icons/parts/cray1.png", fits: ["servers"], year: 1976, research: "srv-cray1", cost: 1_000_000_000, coef: 5, watts: 2, work: 30, diskGb: 0.1, spec: "1976: 80 MHz, 160 MFLOPS, Freon-cooled, about 115 kW; the benches round it hide the power supplies." },
  { id: "xmp", kind: "server", group: "room", coolant: "freon", name: "Chippewa X-MP/48", icon: "/icons/parts/xmp.png", fits: ["servers"], year: 1984, research: "srv-xmp", cost: 5_000_000_000, coef: 5, watts: 3, work: 60, diskGb: 1, spec: "1984: up to four processors at 105 MHz, 200 MFLOPS each; about $15 million." },
  { id: "cray2", kind: "server", group: "room", coolant: "fluorinert", name: "Chippewa 2", icon: "/icons/parts/cray2.png", fits: ["servers"], year: 1985, research: "srv-cray2", cost: 20_000_000_000, coef: 5, watts: 2, work: 120, diskGb: 1, spec: "1985: four processors, 1.9 GFLOPS, its boards bathed in Fluorinert." },
  { id: "ymp", kind: "server", group: "room", coolant: "water", name: "Chippewa Y-MP", icon: "/icons/parts/ymp.png", fits: ["servers"], year: 1988, research: "srv-ymp", cost: 60_000_000_000, coef: 5, watts: 2, work: 200, diskGb: 2.52, spec: "1988: eight processors, 333 MFLOPS each, liquid-cooled." },
  { id: "c90", kind: "server", group: "room", coolant: "water", name: "Chippewa C90", icon: "/icons/parts/c90.png", fits: ["servers"], year: 1991, research: "srv-c90", cost: 200_000_000_000, coef: 5, watts: 3, work: 400, diskGb: 2.52, spec: "1991: sixteen processors, 16 GFLOPS at peak." },
  { id: "t3d", kind: "server", group: "room", coolant: "water", name: "Chippewa T3D", icon: "/icons/parts/t3d.png", fits: ["servers"], year: 1993, research: "srv-t3d", cost: 500_000_000_000, coef: 5, watts: 3, work: 600, diskGb: 2.52, spec: "1993: up to 2,048 small processors working together." },
  { id: "t90", kind: "server", group: "room", coolant: "water", name: "Chippewa T90", icon: "/icons/parts/t90.png", fits: ["servers"], year: 1995, research: "srv-t90", cost: 1_200_000_000_000, coef: 5, watts: 3, work: 900, diskGb: 2.52, spec: "1995: 32 vector processors, 58 GFLOPS at peak." },
  { id: "t3e", kind: "server", group: "room", coolant: "water", name: "Chippewa T3E", icon: "/icons/parts/t3e.png", fits: ["servers"], year: 1996, research: "srv-t3e", cost: 3_000_000_000_000, coef: 5, watts: 3, work: 1400, diskGb: 9, spec: "1996: up to 2,048 processors and 1.2 TFLOPS at peak." },
  { id: "xt3", kind: "server", group: "room", coolant: "water", name: "Chippewa XT3", icon: "/icons/parts/xt3.png", fits: ["servers"], year: 2004, research: "srv-xt3", cost: 15_000_000_000_000, coef: 5, watts: 4, work: 2500, diskGb: 9, spec: "2004: cabinets of Alder 64 chips on a custom network." },
  { id: "xt5", kind: "server", group: "room", coolant: "water", name: "Chippewa XT5", icon: "/icons/parts/xt5.png", fits: ["servers"], year: 2008, research: "srv-xt5", cost: 60_000_000_000_000, coef: 5, watts: 4, work: 5000, diskGb: 1000, spec: "2008: the line behind the first petaflop systems." },
  { id: "xc30", kind: "server", group: "room", coolant: "water", name: "Chippewa XC30", icon: "/icons/parts/xc30.png", fits: ["servers"], year: 2012, research: "srv-xc30", cost: 200_000_000_000_000, coef: 5, watts: 4, work: 9000, diskGb: 1000, spec: "2012: water-cooled cabinets on a new network." },
  { id: "crayex", kind: "server", group: "room", coolant: "water", name: "Chippewa EX", icon: "/icons/parts/crayex.png", fits: ["servers"], year: 2021, research: "srv-crayex", cost: 10_000_000_000_000_000, coef: 5, watts: 5, work: 20000, diskGb: 2000, spec: "2021: the line that ran the first exascale machine." },
  { id: "freon", kind: "cool", group: "room", coolant: "freon", name: "Freon cooling unit", icon: "/icons/parts/freon.png", fits: ["servers"], year: 1976, research: "cool-freon", cost: 50_000_000, coef: 1.35, cool: 1, spec: "1976: liquid Freon through steel pipes in the frame, chilled below the machine." },
  { id: "fluorinert", kind: "cool", group: "room", coolant: "fluorinert", name: "Fluorinert exchanger", icon: "/icons/parts/fluorinert.png", fits: ["servers"], year: 1985, research: "cool-fluorinert", cost: 500_000_000, coef: 1.35, cool: 1, spec: "1985: pumps the inert liquid through the boards and chills it outside the box." },
  { id: "chiller", kind: "cool", group: "room", coolant: "water", name: "Chilled-water loop", icon: "/icons/parts/chiller.png", fits: ["servers"], year: 1988, research: "cool-chiller", cost: 2_000_000_000, coef: 1.35, cool: 1, spec: "1988: chilled water from the building plant, piped to the cabinets." },
  // Defunct makers' big machines, all air-cooled machine-room computers.
  { id: "cm5", kind: "server", group: "room", name: "Thinking Engines CM-5", icon: "/icons/parts/cm5.png", fits: ["servers"], year: 1991, research: "srv-cm5", cost: 150_000_000_000, coef: 5, watts: 2, work: 300, diskGb: 2.52, spec: "1991: black cabinets with walls of red lights, up to 1,024 processors." },
  { id: "alpha8400", kind: "server", group: "room", name: "Maynard AlphaServer 8400", icon: "/icons/parts/alpha8400.png", fits: ["servers"], year: 1995, research: "srv-alpha", cost: 800_000_000_000, coef: 5, watts: 2, work: 700, diskGb: 2.52, spec: "1995: up to twelve 64-bit Alpha chips, the fastest chips of their day." },
  { id: "origin2000", kind: "server", group: "room", name: "Silicon Pictures Origin 2000", icon: "/icons/parts/origin2000.png", fits: ["servers"], year: 1996, research: "srv-origin", cost: 2_000_000_000_000, coef: 5, watts: 2, work: 1100, diskGb: 9, spec: "1996: modules joined into one big shared-memory machine." },
  { id: "e10k", kind: "server", group: "room", name: "Sunrise Enterprise 10000", icon: "/icons/parts/e10k.png", fits: ["servers"], year: 1997, research: "srv-e10k", cost: 4_000_000_000_000, coef: 5, watts: 2, work: 1600, diskGb: 9, spec: "1997: up to 64 processors in one cabinet, the 'Starfire'." },
  { id: "mgset", kind: "power", group: "room", name: "Motor-generator set", icon: "/icons/parts/mgset.png", fits: ["servers"], year: 1951, research: "pwr-mgset", cost: 10_000, coef: 1.35, power: 1, spec: "1951: a motor turning a generator: steady power for one machine-room computer." },
  { id: "cdu", kind: "cool", group: "room", coolant: "water", name: "Glacier Works CHx650 coolant unit", icon: "/icons/parts/cdu.png", fits: ["servers"], year: 2015, research: "cool-cdu", cost: 50_000_000_000, coef: 1.35, cool: 5, spec: "2015: a liquid-to-liquid coolant distribution unit, rated for 650 kW of warm-water cooling. Worth five chilled-water loops." },
  { id: "roomac", kind: "cool", group: "room", name: "Room air conditioner", icon: "/icons/parts/roomac.png", fits: ["servers"], year: 1951, research: "cool-roomac", cost: 10_000, coef: 1.35, cool: 1, spec: "1951: chilled air under the raised floor, enough for one machine-room computer." },
  { id: "ups", kind: "power", group: "room", name: "Battery UPS", icon: "/icons/parts/ups.png", fits: ["servers"], year: 1967, research: "pwr-ups", cost: 2_000_000, coef: 1.35, power: 3, spec: "1967: batteries and an inverter. Clean power for three machine-room computers, even through a power cut." },
  { id: "crac", kind: "cool", group: "room", name: "Computer-room air unit", icon: "/icons/parts/crac.png", fits: ["servers"], year: 1970, research: "cool-crac", cost: 5_000_000, coef: 1.35, cool: 3, spec: "1970: a floor-standing air unit made for machine rooms. Cools three machine-room computers." },

  // --- Research servers: racks (watts)
  { id: "towerT4", kind: "server", group: "rack", name: "Rackhaus Tower T4", icon: "/icons/parts/towerT4.png", fits: ["servers"], year: 1989, research: "srv-tower", cost: 4_000_000_000, coef: 5, watts: 300, work: 40, diskGb: 2.52, spec: "1989: a tower server with a 486 chip, 300 W." },
  { id: "rack2u", kind: "server", group: "rack", name: "Rackhaus 2U", icon: "/icons/parts/rack2u.png", fits: ["servers"], year: 1999, research: "srv-2u", cost: 30_000_000_000, coef: 5, watts: 300, work: 64, diskGb: 9, spec: "1999: two 500 MHz chips in a 2U box, 300 W." },
  { id: "bladeB2", kind: "server", group: "rack", name: "Rackhaus Blade B2", icon: "/icons/parts/bladeB2.png", fits: ["servers"], year: 2006, research: "srv-blade", cost: 200_000_000_000, coef: 5, watts: 250, work: 100, diskGb: 9, spec: "2006: two dual-core chips on a blade, 250 W." },
  { id: "rack1", kind: "server", group: "rack", name: "Rackhaus Rack R1", icon: "/icons/parts/rack1.png", fits: ["servers"], year: 2012, research: "srv-r1", cost: 1_000_000_000_000, coef: 5, watts: 350, work: 160, diskGb: 1000, spec: "2012: 1U, two 8-core chips, 350 W." },
  { id: "rack4", kind: "server", group: "rack", name: "Rackhaus Rack R4", icon: "/icons/parts/rack4.png", fits: ["servers"], year: 2012, research: "srv-r4", cost: 5_000_000_000_000, coef: 5, watts: 1000, work: 300, diskGb: 1000, spec: "2012: 4U, four 8-core chips, 1,000 W." },
  // Low-power ARM servers: more work for each watt, less for each dollar.
  { id: "calx", kind: "server", group: "rack", name: "Calcedonia EnergyCore box", icon: "/icons/parts/calx.png", fits: ["servers"], year: 2012, research: "srv-calx", cost: 2_000_000_000_000, coef: 5, watts: 100, work: 120, diskGb: 1000, spec: "2012: dozens of tiny ARM servers sharing one box, 100 W; the maker shut down in 2013." },
  { id: "altra", kind: "server", group: "rack", name: "Ohmpere Altra 1U", icon: "/icons/parts/altra.png", fits: ["servers"], year: 2020, research: "srv-altra", cost: 1_400_000_000_000_000, coef: 5, watts: 250, work: 600, diskGb: 2000, spec: "2020: 80 ARM cores in one socket, 250 W." },
  { id: "psuAT", kind: "power", group: "rack", name: "192 W AT plant supply", icon: "/icons/parts/psuAT.png", fits: ["servers"], year: 1984, research: "pwr-at", cost: 400_000_000, coef: 2, power: 192, spec: "1984: the PC/AT's 192 W supply with a big mains switch." },
  { id: "psu400", kind: "power", group: "rack", name: "400 W supply", icon: "/icons/parts/psu400.png", fits: ["servers"], year: 1995, research: "pwr-atx", cost: 2_000_000_000, coef: 2, power: 400, spec: "1995: 400 W ATX supply for a single rack." },
  { id: "labfan", kind: "cool", group: "rack", name: "Rack fan", icon: "/icons/parts/labfan.png", fits: ["servers"], year: 1989, research: "cool-labfan", cost: 300_000_000, coef: 2, cool: 300, spec: "1989: a 120 mm fan. Moves about 300 W of heat out of a rack." },

  // --- Networks: racks of research servers, and the training cluster's cards,
  // share work over a network. A slow one limits them (cap: work units).
  { id: "l-synoptix", kind: "link", group: "rack", name: "Myoptics 10BASE-T hub", icon: "/icons/parts/l-synoptix.png", fits: ["servers"], year: 1990, research: "net-10baset", cost: price(1990, 0.1), coef: 1, cap: 60, mbps: 10, spec: "1990: 10 Mbit/s Ethernet over phone-style cable, from a maker that merged away in 1994." },
  { id: "l-cat5000", kind: "link", group: "rack", name: "Frisco Systems Catalyst 5000", icon: "/icons/parts/l-cat5000.png", fits: ["servers"], year: 1995, research: "net-100", cost: price(1995, 0.1), coef: 1, cap: 200, mbps: 100, spec: "1995: a switch for 100 Mbit/s Ethernet." },
  { id: "l-cat6500", kind: "link", group: "rack", name: "Frisco Systems Catalyst 6500", icon: "/icons/parts/l-cat6500.png", fits: ["servers"], year: 1999, research: "net-gige", cost: price(1999, 0.1), coef: 1, cap: 800, mbps: 1000, spec: "1999: a gigabit chassis switch that ran for twenty years." },
  { id: "l-10gbe", kind: "link", group: "rack", name: "Frisco Systems Catalyst 6500 10GbE", icon: "/icons/parts/l-10gbe.png", fits: ["servers"], year: 2003, research: "net-10gbe-early", cost: price(2003, 0.1), coef: 1, cap: 2000, mbps: 10000, spec: "2003: an early 10-gigabit optical uplink module (802.3ae) for core switches. It linked datacenter racks at ten times gigabit speed before 10GbE reached every port." },
  { id: "l-nexus5000", kind: "link", group: "rack", name: "Frisco Systems Nexus 5000", icon: "/icons/parts/l-nexus5000.png", fits: ["servers"], year: 2008, research: "net-10g", cost: price(2008, 0.1), coef: 1, cap: 3000, mbps: 10000, spec: "2008: 10 Gbit/s Ethernet at every port." },
  { id: "l-is4", kind: "link", group: "rack", name: "Melonox InfiniScale IV", icon: "/icons/parts/l-is4.png", fits: ["servers"], year: 2008, research: "net-ibqdr", cost: price(2008, 0.14), coef: 1, cap: 5000, mbps: 40000, spec: "2008: 40 Gbit/s InfiniBand with very low delay, from a maker bought in 2020." },
  { id: "l-edr", kind: "link", name: "Melonox Switch-IB", icon: "/icons/parts/l-edr.png", fits: ["servers", "cluster"], year: 2014, research: "net-ibedr", cost: price(2014, 0.1), coef: 1, cap: 12000, mbps: 100000, spec: "2014: 100 Gbit/s InfiniBand." },
  { id: "l-nvlink", kind: "link", name: "Raster Link cluster bridge", icon: "/icons/parts/l-nvlink.png", fits: ["cluster"], year: 2016, research: "net-nvlink", cost: price(2016, 0.05), coef: 1, cap: 4000, mbps: 160000, spec: "2016: cards talk to each other directly at 160 GB/s." },
  { id: "l-quantum", kind: "link", name: "Melonox Quantum", icon: "/icons/parts/l-quantum.png", fits: ["servers", "cluster"], year: 2018, research: "net-ibhdr", cost: price(2018, 0.1), coef: 1, cap: 40000, mbps: 200000, spec: "2018: 200 Gbit/s InfiniBand." },
  { id: "l-nvswitch", kind: "link", name: "Raster NVSwitch", icon: "/icons/parts/l-nvswitch.png", fits: ["cluster"], year: 2018, research: "net-nvswitch", cost: price(2018, 0.15), coef: 1, cap: 100000, mbps: 2400000, spec: "2018: every card in the box linked to every other." },

  // --- Research servers: storage
  { id: "tape", kind: "disk", name: "Tape drive", icon: "/icons/parts/tape.png", fits: ["servers"], year: 1951, research: "store-tape", cost: 5_000, coef: 2, gb: 0.001, spec: "1951: half-inch metal tape on a reel, about a megabyte a reel." },
  { id: "ramac", kind: "disk", name: "Inland 350 disk", icon: "/icons/parts/ramac.png", fits: ["servers"], year: 1956, research: "store-hdd", cost: 50_000, coef: 2, gb: 0.005, spec: "1956: fifty 24-inch platters, 5 million characters." },
  { id: "pack2311", kind: "disk", name: "Inland 2311 pack", icon: "/icons/parts/pack2311.png", fits: ["servers"], year: 1964, research: "store-pack", cost: 500_000, coef: 2, gb: 0.00725, spec: "1964: six platters you lift out by the handle, 7.25 MB." },
  { id: "pack3330", kind: "disk", name: "Inland 3330 pack", icon: "/icons/parts/pack3330.png", fits: ["servers"], year: 1970, research: "store-3330", cost: 3_000_000, coef: 2, gb: 0.1, spec: "1970: eleven platters, 100 MB a pack." },
  { id: "disk3380", kind: "disk", name: "Inland 3380 disk", icon: "/icons/parts/disk3380.png", fits: ["servers"], year: 1980, research: "store-3380", cost: 100_000_000, coef: 2, gb: 2.52, spec: "1980: the first gigabyte-class disk, 2.52 GB, the size of a fridge." },
  { id: "disk10k", kind: "disk", name: "9 GB SCSI disk", icon: "/icons/parts/disk10k.png", fits: ["servers"], year: 1996, research: "store-10k", cost: 1_000_000_000, coef: 2, gb: 9, spec: "1996: 9 GB at 10,000 rpm, the first drive to spin that fast." },
  { id: "hdd1t", kind: "disk", name: "1 TB disk", icon: "/icons/parts/hdd1t.png", fits: ["servers"], year: 2007, research: "store-1tb", cost: 10_000_000_000, coef: 2, gb: 1000, spec: "2007: 1 TB on five platters, 7200 rpm." },
  // Storage arrays: many disks behind one controller.
  { id: "symm", kind: "disk", name: "Emcee Storage Symmetrix 4200", icon: "/icons/parts/symm.png", fits: ["servers"], year: 1990, research: "store-symm", cost: 300_000_000, coef: 2, gb: 24, spec: "1990: 24 GB from a cabinet of small PC disks with a big cache, in place of one huge disk." },
  { id: "thumper", kind: "disk", name: "Sunrise Fire X4500", icon: "/icons/parts/thumper.png", fits: ["servers"], year: 2006, research: "store-thumper", cost: 30_000_000_000, coef: 2, gb: 24000, spec: "2006: 48 disks in a 4U box, 24 TB, nicknamed Thumper." },
  { id: "pod", kind: "disk", name: "Backfire Storage Pod", icon: "/icons/parts/pod.png", fits: ["servers"], year: 2009, research: "store-pod", cost: 50_000_000_000, coef: 2, gb: 67000, spec: "2009: 45 cheap disks in a red 4U box, 67 TB, its design given away free." },
  { id: "flasharray", kind: "disk", name: "Pristine Storage FlashArray//m", icon: "/icons/parts/flasharray.png", fits: ["servers"], year: 2015, research: "store-flasharray", cost: 500_000_000_000, coef: 2, gb: 120000, spec: "2015: all flash in 3U, orange front." },
  { id: "ssd2t", kind: "disk", name: "2 TB SSD", icon: "/icons/parts/ssd2t.png", fits: ["servers"], year: 2015, research: "store-ssd2t", cost: 100_000_000_000, coef: 2, gb: 2000, spec: "2015: 2 TB of NAND flash on SATA." },

  // --- Added from the 2026 hardware audit -------------------------------------
  // Machine room: the 1950s mainframes, the first minis, the Command Data
  // supercomputers (Cray's designs before the Chippewa line) and the later
  // Inland mainframes. One generator per watt unit and an air conditioner each.
  { id: "ibm701", kind: "server", group: "room", name: "Inland 701", icon: "/icons/parts/ibm701.png", fits: ["servers"], year: 1952, research: "srv-701", cost: 25_000, coef: 5, watts: 1, work: 2.5, diskGb: 0.001, spec: "1952: Inland's first scientific computer, with Williams-tube memory; 19 were built." },
  { id: "ibm650", kind: "server", group: "room", name: "Inland 650", icon: "/icons/parts/ibm650.png", fits: ["servers"], year: 1954, research: "srv-650", cost: 18_000, coef: 5, watts: 1, work: 2.2, diskGb: 0.001, spec: "1954: a magnetic drum computer, the first one made by the thousand (about 2,000)." },
  { id: "ibm704", kind: "server", group: "room", name: "Inland 704", icon: "/icons/parts/ibm704.png", fits: ["servers"], year: 1954, research: "srv-704", cost: 60_000, coef: 5, watts: 1, work: 3, diskGb: 0.001, spec: "1954: core memory and floating point in the hardware; FORTRAN was written for it." },
  { id: "ibm1401", kind: "server", group: "room", name: "Inland 1401", icon: "/icons/parts/ibm1401.png", fits: ["servers"], year: 1959, research: "srv-1401", cost: 150_000, coef: 5, watts: 1, work: 3, diskGb: 0.005, spec: "1959: a transistor business computer; more than 12,000 were built." },
  { id: "pdp1", kind: "server", group: "room", name: "Maynard PDP-1", icon: "/icons/parts/pdp1.png", fits: ["servers"], year: 1959, research: "srv-pdp1", cost: 120_000, coef: 5, watts: 1, work: 3, diskGb: 0.001, spec: "1959: 18-bit, first shown in December; Spacewar! was written on one." },
  { id: "cdc6600", kind: "server", group: "room", name: "Command Data 6600", icon: "/icons/parts/cdc6600.png", fits: ["servers"], year: 1964, research: "srv-6600", cost: 6_000_000, coef: 5, watts: 2, work: 9, diskGb: 0.00725, spec: "1964: the first successful supercomputer, about 3 MFLOPS, designed by Seymour Cray." },
  { id: "pdp8", kind: "server", group: "room", name: "Maynard PDP-8", icon: "/icons/parts/pdp8.png", fits: ["servers"], year: 1965, research: "srv-pdp8", cost: 1_200_000, coef: 5, watts: 1, work: 5, diskGb: 0.00725, spec: "1965: a 12-bit minicomputer for $18,500, the first under $20,000." },
  { id: "cdc7600", kind: "server", group: "room", name: "Command Data 7600", icon: "/icons/parts/cdc7600.png", fits: ["servers"], year: 1969, research: "srv-7600", cost: 12_000_000, coef: 5, watts: 2, work: 14, diskGb: 0.1, spec: "1969: 36.4 MHz and pipelined, the fastest machine until the Chippewa 1." },
  { id: "ibm3081", kind: "server", group: "room", name: "Inland 3081", icon: "/icons/parts/ibm3081.png", fits: ["servers"], year: 1980, research: "srv-3081", cost: 1_500_000_000, coef: 5, watts: 2, work: 40, diskGb: 2.52, spec: "1980: chips packed in water-cooled Thermal Conduction Modules." },
  { id: "ibm3090", kind: "server", group: "room", name: "Inland 3090", icon: "/icons/parts/ibm3090.png", fits: ["servers"], year: 1985, research: "srv-3090", cost: 12_000_000_000, coef: 5, watts: 2, work: 90, diskGb: 2.52, spec: "1985: the high-end mainframe after the 3081, with optional vector units." },
  { id: "z16", kind: "server", group: "room", name: "Inland z16", icon: "/icons/parts/z16.png", fits: ["servers"], year: 2022, research: "srv-z16", cost: 6_000_000_000_000_000, coef: 5, watts: 2, work: 10000, diskGb: 2000, spec: "2022: a mainframe whose Telum chips each carry an AI accelerator." },
  // Racks.
  { id: "systempro", kind: "server", group: "rack", name: "Compass SystemPro", icon: "/icons/parts/systempro.png", fits: ["servers"], year: 1989, research: "srv-systempro", cost: 5_000_000_000, coef: 5, watts: 350, work: 45, diskGb: 2.52, spec: "1989: the first true PC server: two 486 chips and a disk array." },
  { id: "bladecenter", kind: "server", group: "rack", name: "Inland BladeCenter", icon: "/icons/parts/bladecenter.png", fits: ["servers"], year: 2002, research: "srv-bladecenter", cost: 90_000_000_000, coef: 5, watts: 200, work: 80, diskGb: 9, spec: "2002: fourteen blades share one chassis' power and fans; one blade, 200 W." },
  { id: "ocp1", kind: "server", group: "rack", name: "Open Hardware Commons 1.0 server", icon: "/icons/parts/ocp1.png", fits: ["servers"], year: 2011, research: "srv-ocp", cost: 700_000_000_000, coef: 5, watts: 300, work: 150, diskGb: 1000, spec: "2011: a bare, open server design given away free: no paint, no extras, 300 W." },
  // Server upgrades (one of each kind for each room): memory, CPUs and
  // accelerators. Each speeds up its room's machines; a better one replaces
  // the old, sold back at half.
  { id: "sm-core", kind: "smem", group: "room", boost: 0.05, name: "Core memory plane", icon: "/icons/parts/sm-core.png", fits: ["servers"], year: 1953, research: "mem-core", cost: 30_000, coef: 1, spec: "1953: ferrite rings strung on wires; faster and surer than tubes and drums." },
  { id: "sm-2361", kind: "smem", group: "room", boost: 0.08, name: "Inland 2361 core storage", icon: "/icons/parts/sm-2361.png", fits: ["servers"], year: 1965, research: "mem-2361", cost: 6_000_000, coef: 1, spec: "1965: a cabinet of 1 or 2 MB of core for the bigger 360s." },
  { id: "sm-mos145", kind: "smem", group: "room", boost: 0.1, name: "Inland 370/145 MOS memory", icon: "/icons/parts/sm-mos145.png", fits: ["servers"], year: 1970, research: "mem-dram", cost: 25_000_000, coef: 1, spec: "1970: Inland's first main memory on chips instead of cores, for the 370/145." },
  { id: "sm-rdimm", kind: "smem", group: "rack", boost: 0.1, name: "128 MB PC100 RDIMM", icon: "/icons/parts/sm-rdimm.png", fits: ["servers"], year: 1998, research: "mem-rdimm", cost: 40_000_000_000, coef: 1, spec: "1998: registered SDRAM with error correction, so a server's memory can't silently go wrong." },
  { id: "sm-fbdimm", kind: "smem", group: "rack", boost: 0.15, name: "1 GB DDR2 FB-DIMM", icon: "/icons/parts/sm-fbdimm.png", fits: ["servers"], year: 2006, research: "mem-fbdimm", cost: 400_000_000_000, coef: 1, spec: "2006: fully buffered DIMMs, so a server could hold far more sticks." },
  { id: "sc-ppro", kind: "scpu", group: "rack", boost: 0.08, name: "Chipwright 586 Pro 200 (server)", icon: "/icons/parts/sc-ppro.png", fits: ["servers"], year: 1995, research: "cpu-586pro", cost: 12_000_000_000, coef: 1, spec: "1995: up to four in one server, cache in the same package." },
  { id: "sc-zeon400", kind: "scpu", group: "rack", boost: 0.12, name: "Chipwright Zeon 400", icon: "/icons/parts/sc-zeon400.png", fits: ["servers"], year: 1998, research: "cpu-zeon400", cost: 50_000_000_000, coef: 1, spec: "1998: the first Zeon, in Slot 2, with full-speed cache." },
  { id: "sc-optimon", kind: "scpu", group: "rack", boost: 0.16, name: "Alder Optimon 244", icon: "/icons/parts/sc-optimon.png", fits: ["servers"], year: 2003, research: "cpu-alder64", cost: 150_000_000_000, coef: 1, spec: "2003: the first 64-bit x86 chip, with its memory controller on the chip." },
  { id: "sc-x5570", kind: "scpu", group: "rack", boost: 0.2, name: "Chipwright Zeon X5570", icon: "/icons/parts/sc-x5570.png", fits: ["servers"], year: 2009, research: "cpu-zeon5570", cost: 1_500_000_000_000, coef: 1, spec: "2009: four cores, memory on the chip and QuickPath links between sockets." },
  { id: "sc-epic7601", kind: "scpu", group: "rack", boost: 0.25, name: "Alder Epic 7601", icon: "/icons/parts/sc-epic7601.png", fits: ["servers"], year: 2017, research: "cpu-alder32", cost: 200_000_000_000_000, coef: 1, spec: "2017: 32 cores and eight memory channels in one socket." },
  { id: "sa-ap120b", kind: "saccel", group: "room", boost: 0.06, name: "Driftpoint AP-120B", icon: "/icons/parts/sa-ap120b.png", fits: ["servers"], year: 1976, research: "acc-ap120b", cost: 2_000_000_000, coef: 1, spec: "1976: an array processor beside a host computer, 12 MFLOPS for the price of a mini." },
  { id: "sa-fps164", kind: "saccel", group: "room", boost: 0.1, name: "Driftpoint FPS-164", icon: "/icons/parts/sa-fps164.png", fits: ["servers"], year: 1981, research: "acc-fps164", cost: 8_000_000_000, coef: 1, spec: "1981: 64-bit attached processor, a small supercomputer for the machine room." },
  { id: "sa-csx600", kind: "saccel", group: "rack", boost: 0.12, name: "SheerSpeed X620", icon: "/icons/parts/sa-csx600.png", fits: ["servers"], year: 2005, research: "acc-csx600", cost: 300_000_000_000, coef: 1, spec: "2005: 96 small processors on a chip, 25 GFLOPS from about 10 W." },
  { id: "sa-c870", kind: "saccel", group: "rack", boost: 0.18, name: "Raster C870", icon: "/icons/parts/sa-c870.png", fits: ["servers"], year: 2007, research: "card-c870", cost: 900_000_000_000, coef: 1, spec: "2007: the first Raster card for computing: 128 cores, 1.5 GB, 518 GFLOPS, 170 W." },
  { id: "sa-m2050", kind: "saccel", group: "rack", boost: 0.24, name: "Raster M2050", icon: "/icons/parts/sa-m2050.png", fits: ["servers"], year: 2010, research: "card-m2050", cost: 4_000_000_000_000, coef: 1, spec: "2010: a data-center card with error-corrected 3 GB memory." },
  { id: "sa-k20x", kind: "saccel", group: "rack", boost: 0.3, name: "Raster K20X", icon: "/icons/parts/sa-k20x.png", fits: ["servers"], year: 2012, research: "card-k20x", cost: 12_000_000_000_000, coef: 1, spec: "2012: the card in the Titan supercomputer, 1.3 TFLOPS double precision." },
  // Storage, networks and rack cooling.
  { id: "tape3480", kind: "disk", name: "Inland 3480 cartridge", icon: "/icons/parts/tape3480.png", fits: ["servers"], year: 1984, research: "store-3480", cost: 30_000_000, coef: 2, gb: 0.2, spec: "1984: 200 MB on a small square cartridge in place of the open reel." },
  { id: "disk3390", kind: "disk", name: "Inland 3390 disk", icon: "/icons/parts/disk3390.png", fits: ["servers"], year: 1989, research: "store-3390", cost: 800_000_000, coef: 2, gb: 22.7, spec: "1989: up to 22.7 GB in a string of cabinets." },
  { id: "lto1", kind: "disk", name: "Ultria LTO-1", icon: "/icons/parts/lto1.png", fits: ["servers"], year: 2000, research: "store-lto1", cost: 4_000_000_000, coef: 2, gb: 100, spec: "2000: 100 GB on one open-standard tape cartridge." },
  { id: "disk1301", kind: "disk", name: "Inland 1301 disk storage", icon: "/icons/parts/disk1301.png", fits: ["servers"], year: 1961, research: "store-1301", cost: 200_000, coef: 2, gb: 0.028, spec: "1961: 28 MB per module on air-bearing heads that floated above each platter. It brought fast random-access storage to the 7000-series mainframes." },
  { id: "disk2314", kind: "disk", name: "Inland 2314 disk facility", icon: "/icons/parts/disk2314.png", fits: ["servers"], year: 1965, research: "store-2314", cost: 1_200_000, coef: 2, gb: 0.233, spec: "1965: eight removable 29 MB disk packs in one cabinet, 233 MB online at once. It became the standard storage string for System/360 machine rooms." },
  { id: "disk3340", kind: "disk", name: "Inland 3340 Winchester", icon: "/icons/parts/disk3340.png", fits: ["servers"], year: 1973, research: "store-3340", cost: 12_000_000, coef: 2, gb: 0.07, spec: "1973: sealed head-disk data module with 30 MB fixed and 30 MB removable platters. Its 30-30 codename gave every modern hard drive the Winchester nickname." },
  { id: "disk3350", kind: "disk", name: "Inland 3350 disk", icon: "/icons/parts/disk3350.png", fits: ["servers"], year: 1975, research: "store-3350", cost: 35_000_000, coef: 2, gb: 0.3175, spec: "1975: fixed-media 317.5 MB mainframe disk module, code-named Madrid. It packed more than three times a 3330 pack into one sealed spindle." },
  { id: "ra81", kind: "disk", name: "Maynard RA81", icon: "/icons/parts/ra81.png", fits: ["servers"], year: 1982, research: "store-ra81", cost: 200_000_000, coef: 2, gb: 0.456, spec: "1982: 456 MB rack-mount SDI disk drive built for VAX machine rooms. Three fit side by side in a standard cabinet for more than a gigabyte." },
  { id: "lto3", kind: "disk", name: "Ultria LTO-3", icon: "/icons/parts/lto3.png", fits: ["servers"], year: 2005, research: "store-lto3", cost: 15_000_000_000, coef: 2, gb: 400, spec: "2005: 400 GB native on one tape cartridge at 80 MB/s with hardware WORM support. It quadrupled LTO-1 capacity for mid-2000s archive libraries." },
  { id: "l-3705", kind: "link", group: "room", boost: 0.04, name: "Inland 3705", icon: "/icons/parts/l-3705.png", fits: ["servers"], year: 1972, research: "net-3705", cost: 40_000_000, coef: 1, cap: 0, mbps: 0.056, spec: "1972: a front-end that links terminals and phone lines to the machine room; a little more done." },
  { id: "l-thicknet", kind: "link", group: "rack", name: "Thicknet transceiver", icon: "/icons/parts/l-thicknet.png", fits: ["servers"], year: 1980, research: "net-eth", cost: price(1980, 0.1), coef: 1, cap: 30, mbps: 10, spec: "1980: 10 Mbit/s Ethernet over thick yellow coax, up to 500 m." },
  { id: "l-tokenring", kind: "link", group: "rack", name: "Inland Token Ring MAU", icon: "/icons/parts/l-tokenring.png", fits: ["servers"], year: 1985, research: "net-tokenring", cost: price(1985, 0.1), coef: 1, cap: 40, mbps: 4, spec: "1985: 4 Mbit/s, a token passed from machine to machine." },
  { id: "rdhx", kind: "cool", group: "rack", name: "Inland Rear Door Heat eXchanger", icon: "/icons/parts/rdhx.png", fits: ["servers"], year: 2005, research: "cool-rdhx", cost: 8_000_000_000, coef: 1.35, cool: 1200, spec: "2005: a chilled-water rack door that takes away up to 55% of the rack's heat." },
  // --- Added from the second hardware audit (P1) ---------------------------
  // Machine room: more mainframes and minis, and the TOP500 leaders.
  { id: "pdp10", kind: "server", group: "room", name: "Maynard PDP-10", icon: "/icons/parts/pdp10.png", fits: ["servers"], year: 1967, research: "srv-pdp10", cost: 3_000_000, coef: 5, watts: 1, work: 7, diskGb: 0.00725, spec: "1967: a 36-bit timesharing machine, the computer on many early ARPANET sites." },
  { id: "tandem", kind: "server", group: "room", name: "Tandemonium NonStop", icon: "/icons/parts/tandem.png", fits: ["servers"], year: 1976, research: "srv-nonstop", cost: 600_000_000, coef: 5, watts: 1, work: 20, diskGb: 0.1, spec: "1976: paired processors that keep running when one fails; banks ran their ATMs on it." },
  { id: "microvax", kind: "server", group: "room", name: "Maynard MicroVAX II", icon: "/icons/parts/microvax.png", fits: ["servers"], year: 1985, research: "srv-microvax", cost: 2_000_000_000, coef: 5, watts: 1, work: 40, diskGb: 1, spec: "1985: the VAX on one chip, in a cabinet that fits under a desk." },
  { id: "cm2", kind: "server", group: "room", name: "Thinking Engines CM-2", icon: "/icons/parts/cm2.png", fits: ["servers"], year: 1987, research: "srv-cm2", cost: 30_000_000_000, coef: 5, watts: 2, work: 150, diskGb: 2.52, spec: "1987: 65,536 one-bit processors in a black cube of blinking red lights." },
  { id: "as400", kind: "server", group: "room", name: "Inland AS/400", icon: "/icons/parts/as400.png", fits: ["servers"], year: 1988, research: "srv-as400", cost: 40_000_000_000, coef: 5, watts: 1, work: 160, diskGb: 2.52, spec: "1988: a midrange business computer with its database built in." },
  { id: "asciRed", kind: "server", group: "room", name: "Chipwright ASCI Red", icon: "/icons/parts/asciRed.png", fits: ["servers"], year: 1996, research: "srv-ascired", cost: 3_200_000_000_000, coef: 5, watts: 4, work: 1500, diskGb: 9, spec: "1996: 9,152 586 Pro chips, the first computer past a teraflop." },
  { id: "deepblue", kind: "server", group: "room", name: "Inland Deep Blue", icon: "/icons/parts/deepblue.png", fits: ["servers"], year: 1997, research: "srv-deepblue", cost: 3_500_000_000_000, coef: 5, watts: 2, work: 1500, diskGb: 9, spec: "1997: a 30-node RS/6000 SP with 480 chess chips; it beat the world champion on 11 May 1997." },
  { id: "z900", kind: "server", group: "room", name: "Inland z900", icon: "/icons/parts/z900.png", fits: ["servers"], year: 2000, research: "srv-z900", cost: 8_000_000_000_000, coef: 5, watts: 2, work: 2000, diskGb: 9, spec: "2000: the first 64-bit z/Architecture mainframe, up to 16 processors." },
  { id: "earthsim", kind: "server", group: "room", name: "Nexec Earth Simulator", icon: "/icons/parts/earthsim.png", fits: ["servers"], year: 2002, research: "srv-earthsim", cost: 12_000_000_000_000, coef: 5, watts: 5, work: 2400, diskGb: 1000, spec: "2002: 5,120 vector processors and 35.9 TFLOPS, the fastest computer for two and a half years." },
  { id: "bgl", kind: "server", group: "room", name: "Inland Blue Gene/L", icon: "/icons/parts/bgl.png", fits: ["servers"], year: 2004, research: "srv-bgl", cost: 18_000_000_000_000, coef: 5, watts: 3, work: 2900, diskGb: 1000, spec: "2004: 65,536 small, cool PowerPC nodes; the fastest computer from 2004 to 2008." },
  { id: "roadrunner", kind: "server", group: "room", name: "Inland Roadrunner", icon: "/icons/parts/roadrunner.png", fits: ["servers"], year: 2008, research: "srv-roadrunner", cost: 70_000_000_000_000, coef: 5, watts: 4, work: 5500, diskGb: 1000, spec: "2008: Alder 64 and Cell chips side by side, the first computer to hold a petaflop." },
  { id: "kcomputer", kind: "server", group: "room", name: "Fujisan K", icon: "/icons/parts/kcomputer.png", fits: ["servers"], year: 2011, research: "srv-k", cost: 180_000_000_000_000, coef: 5, watts: 5, work: 8500, diskGb: 1000, spec: "2011: 88,000 SPARC64 VIIIfx chips and 10.5 PFLOPS." },
  { id: "xk7", kind: "server", group: "room", coolant: "water", name: "Chippewa XK7", icon: "/icons/parts/xk7.png", fits: ["servers"], year: 2012, research: "srv-xk7", cost: 220_000_000_000_000, coef: 5, watts: 5, work: 9500, diskGb: 1000, spec: "2012: an Alder 64 chip and a Raster K20X on every node; Titan, 17.6 PFLOPS." },
  { id: "fugaku", kind: "server", group: "room", name: "Fujisan Fugaku", icon: "/icons/parts/fugaku.png", fits: ["servers"], year: 2020, research: "srv-fugaku", cost: 6_000_000_000_000_000, coef: 5, watts: 5, work: 18000, diskGb: 2000, spec: "2020: 158,976 A64FX ARM chips and 442 PFLOPS, the fastest computer for two years." },
  // Racks: PC servers, the first blades and the cheap-commodity clusters.
  { id: "beowulf", kind: "server", group: "rack", name: "Beowulf cluster", icon: "/icons/parts/beowulf.png", fits: ["servers"], year: 1994, research: "srv-beowulf", cost: 15_000_000_000, coef: 5, watts: 1600, work: 70, diskGb: 2.52, spec: "1994: sixteen ordinary 486 PCs on 10 Mbit Ethernet working as one machine." },
  { id: "dl380", kind: "server", group: "rack", name: "Compass ProLiant DL380", icon: "/icons/parts/dl380.png", fits: ["servers"], year: 2000, research: "srv-dl380", cost: 25_000_000_000, coef: 5, watts: 300, work: 60, diskGb: 9, spec: "2000: two P-III chips in 2U; the best-selling server line there is." },
  { id: "corkboard", kind: "server", group: "rack", name: "Tensor Foundry corkboard tray", icon: "/icons/parts/corkboard.png", fits: ["servers"], year: 1999, research: "srv-corkboard", cost: 20_000_000_000, coef: 5, watts: 400, work: 62, diskGb: 9, spec: "1999: four bare P-II boards on one cork-lined tray, with no case at all; cheap, and racked by the dozen." },
  { id: "rlx", kind: "server", group: "rack", name: "Chillax Technologies ServerBlade 324", icon: "/icons/parts/rlx.png", fits: ["servers"], year: 2001, research: "srv-rlx", cost: 60_000_000_000, coef: 5, watts: 200, work: 75, diskGb: 9, spec: "2001: 24 low-power blades in 3U, the first blade server." },
  { id: "t2000", kind: "server", group: "rack", name: "Sunrise Fire T2000", icon: "/icons/parts/t2000.png", fits: ["servers"], year: 2005, research: "srv-t2000", cost: 150_000_000_000, coef: 5, watts: 200, work: 95, diskGb: 9, spec: "2005: one UltraSPARC T1 running 32 threads at 72 W." },
  { id: "pe2950", kind: "server", group: "rack", name: "Dellwood PowerEdge 2950", icon: "/icons/parts/pe2950.png", fits: ["servers"], year: 2006, research: "srv-pe2950", cost: 180_000_000_000, coef: 5, watts: 350, work: 100, diskGb: 9, spec: "2006: two Zeon 5100 chips and FB-DIMMs in 2U." },
  { id: "r710", kind: "server", group: "rack", name: "Dellwood PowerEdge R710", icon: "/icons/parts/r710.png", fits: ["servers"], year: 2009, research: "srv-r710", cost: 500_000_000_000, coef: 5, watts: 300, work: 135, diskGb: 1000, spec: "2009: two Zeon 5500 chips and 18 DIMM slots in 2U." },
  // Server upgrades.
  { id: "sc-power4", kind: "scpu", group: "room", boost: 0.12, name: "Inland POWER4", icon: "/icons/parts/sc-power4.png", fits: ["servers"], year: 2001, research: "cpu-power4", cost: 15_000_000_000_000, coef: 1, spec: "2001: the first chip with two cores, 1.3 GHz, for Inland's big machines." },
  { id: "sc-5160", kind: "scpu", group: "rack", boost: 0.18, name: "Chipwright Zeon 5160", icon: "/icons/parts/sc-5160.png", fits: ["servers"], year: 2006, research: "cpu-zeon5160", cost: 600_000_000_000, coef: 1, spec: "2006: two cores at 3 GHz, far more done per clock than the NetBurst Zeons." },
  { id: "sc-e52670", kind: "scpu", group: "rack", boost: 0.22, name: "Chipwright Zeon E5-2670", icon: "/icons/parts/sc-e52670.png", fits: ["servers"], year: 2012, research: "cpu-zeone5", cost: 4_000_000_000_000, coef: 1, spec: "2012: eight cores, PCI Express 3.0 and AVX." },
  { id: "sc-epyc7742", kind: "scpu", group: "rack", boost: 0.28, name: "Alder Epic 7742", icon: "/icons/parts/sc-epyc7742.png", fits: ["servers"], year: 2019, research: "cpu-epic7742", cost: 600_000_000_000_000, coef: 1, spec: "2019: 64 cores from small chiplets, PCI Express 4.0." },
  { id: "sm-ddr3r", kind: "smem", group: "rack", boost: 0.2, name: "16 GB DDR3 RDIMM", icon: "/icons/parts/sm-ddr3r.png", fits: ["servers"], year: 2010, research: "mem-ddr3r", cost: 1_500_000_000_000, coef: 1, spec: "2010: registered DDR3-1333 (PC3-10600R), 16 GB a stick." },
  { id: "sm-cray1mem", kind: "smem", group: "room", boost: 0.12, name: "Chippewa 1 SECDED memory", icon: "/icons/parts/sm-cray1mem.png", fits: ["servers"], year: 1976, research: "mem-cray1", cost: 250_000_000, coef: 1, spec: "1976: 1 Mword (8 MB) of 64-bit bipolar ECL RAM with single-error correction and double-error detection. Sixteen interleaved banks fed the vector pipes every 50 nanoseconds." },
  { id: "sm-cray2mem", kind: "smem", group: "room", boost: 0.14, name: "Chippewa 2 DRAM memory", icon: "/icons/parts/sm-cray2mem.png", fits: ["servers"], year: 1985, research: "mem-cray2", cost: 4_000_000_000, coef: 1, spec: "1985: 256 Mwords (2 GB) of four-way interleaved DRAM, the first multi-gigabyte main memory. Whole simulations stayed in RAM instead of paging to disk." },
  { id: "sm-ddrrdimm", kind: "smem", group: "rack", boost: 0.12, name: "512 MB DDR-266 RDIMM", icon: "/icons/parts/sm-ddrrdimm.png", fits: ["servers"], year: 2001, research: "mem-ddrrdimm", cost: 100_000_000_000, coef: 1, spec: "2001: registered ECC DDR-266 SDRAM for early dual-processor servers. Double-data-rate transfers doubled bandwidth over PC133 without losing error correction." },
  { id: "sm-ddr2rdimm", kind: "smem", group: "rack", boost: 0.14, name: "2 GB DDR2-400 RDIMM", icon: "/icons/parts/sm-ddr2rdimm.png", fits: ["servers"], year: 2004, research: "mem-ddr2rdimm", cost: 220_000_000_000, coef: 1, spec: "2004: registered ECC DDR2-400 SDRAM running at 1.8 V for mid-2000s Zeon and Optimon racks. Lower voltage cut memory heat across dense 1U and 2U servers." },
  { id: "sm-ddr3lrdimm", kind: "smem", group: "rack", boost: 0.22, name: "32 GB DDR3 LRDIMM", icon: "/icons/parts/sm-ddr3lrdimm.png", fits: ["servers"], year: 2012, research: "mem-ddr3lrdimm", cost: 5_000_000_000_000, coef: 1, spec: "2012: load-reduced DDR3-1333 DIMM with an isolation buffer chip for high-density Zeon E5 racks. Buffering data lines let servers populate three DIMMs per channel at full speed." },
  { id: "sm-ddr4rdimm", kind: "smem", group: "rack", boost: 0.25, name: "64 GB DDR4-2666 RDIMM", icon: "/icons/parts/sm-ddr4rdimm.png", fits: ["servers"], year: 2017, research: "mem-ddr4rdimm", cost: 25_000_000_000_000, coef: 1, spec: "2017: 64 GB registered ECC DDR4-2666 module for six-channel multi-socket server nodes. It scaled rack memory past a terabyte per dual-socket box." },
  { id: "sm-optanepmem", kind: "smem", group: "rack", boost: 0.28, name: "Chipwright Optane DC PMem", icon: "/icons/parts/sm-optanepmem.png", fits: ["servers"], year: 2019, research: "mem-optanepmem", cost: 80_000_000_000_000, coef: 1, spec: "2019: 128 to 512 GB non-volatile 3D XPoint modules sitting directly in DDR4 DIMM slots. Databases kept terabytes byte-addressable even across power cycles." },
  { id: "sa-cs1", kind: "saccel", group: "rack", boost: 0.34, name: "Cerebral CS-1", icon: "/icons/parts/sa-cs1.png", fits: ["servers"], year: 2019, research: "acc-cs1", cost: 800_000_000_000_000, coef: 1, spec: "2019: one chip the size of a whole wafer, 400,000 cores and 1.2 trillion transistors." },
  { id: "sa-mi250x", kind: "saccel", group: "rack", boost: 0.38, name: "Alder Instinct MI250X", icon: "/icons/parts/sa-mi250x.png", fits: ["servers"], year: 2021, research: "card-mi250x", cost: 2_500_000_000_000_000, coef: 1, spec: "2021: two dies and 128 GB of HBM2e; the card in the first exascale computer." },
  { id: "sa-mi300x", kind: "saccel", group: "rack", boost: 0.42, name: "Alder Instinct MI300X", icon: "/icons/parts/sa-mi300x.png", fits: ["servers"], year: 2023, research: "card-mi300x", cost: 8_000_000_000_000_000, coef: 1, spec: "2023: 192 GB of HBM3 on one card." },
  { id: "sa-gb200", kind: "saccel", group: "rack", boost: 0.5, name: "Raster GB200 NVL72 rack", icon: "/icons/parts/sa-gb200.png", fits: ["servers"], year: 2024, research: "card-gb200", cost: 20_000_000_000_000_000, coef: 1, spec: "2024: 72 Blackwell chips and 36 Grace CPUs in one liquid-cooled rack, about 120 kW." },
  // Storage, networks, power and cooling.
  { id: "nearline", kind: "disk", name: "StorageTrek Nearline silo", icon: "/icons/parts/nearline.png", fits: ["servers"], year: 1987, research: "store-nearline", cost: 10_000_000_000, coef: 2, gb: 1200, spec: "1987: a robot arm in a round silo of 6,000 tape cartridges." },
  { id: "barracuda2", kind: "disk", name: "Seabird Barracuda ST12550N", icon: "/icons/parts/barracuda2.png", fits: ["servers"], year: 1992, research: "store-7200", cost: 150_000_000, coef: 2, gb: 2.1, spec: "1992: 2.1 GB on SCSI, the first 7,200 rpm drive." },
  { id: "faserver", kind: "disk", name: "NetNap FAServer", icon: "/icons/parts/faserver.png", fits: ["servers"], year: 1993, research: "store-nas", cost: 1_500_000_000, coef: 2, gb: 7, spec: "1993: a box that does nothing but serve files over the network." },
  { id: "cheetah15", kind: "disk", name: "Seabird Cheetah X15", icon: "/icons/parts/cheetah15.png", fits: ["servers"], year: 2000, research: "store-15k", cost: 3_000_000_000, coef: 2, gb: 18.4, spec: "2000: 18.4 GB, the first 15,000 rpm drive." },
  { id: "iodrive", kind: "disk", name: "Confusion-io ioDrive", icon: "/icons/parts/iodrive.png", fits: ["servers"], year: 2007, research: "store-iodrive", cost: 15_000_000_000, coef: 2, gb: 160, spec: "2007: 160 GB of flash on a PCI Express card." },
  { id: "he6", kind: "disk", name: "Hikari Ultrastar He6", icon: "/icons/parts/he6.png", fits: ["servers"], year: 2013, research: "store-he6", cost: 60_000_000_000, coef: 2, gb: 6000, spec: "2013: 6 TB, the first drive filled with helium." },
  { id: "l-ags", kind: "link", group: "rack", name: "Frisco Systems AGS router", icon: "/icons/parts/l-ags.png", fits: ["servers"], year: 1986, research: "net-ags", cost: price(1986, 0.1), coef: 1, cap: 45, mbps: 10, spec: "1986: Frisco Systems's first router, joining networks of many kinds." },
  { id: "l-etherswitch", kind: "link", group: "rack", name: "Karmana EtherSwitch", icon: "/icons/parts/l-etherswitch.png", fits: ["servers"], year: 1990, research: "net-switch", cost: price(1990, 0.12), coef: 1, cap: 70, mbps: 10, spec: "1990: the first Ethernet switch: every port gets the whole 10 Mbit/s." },
  { id: "generator", kind: "power", group: "room", name: "Caterwaul standby generator", icon: "/icons/parts/generator.png", fits: ["servers"], year: 1985, research: "pwr-genset", cost: 300_000_000, coef: 1.35, power: 6, spec: "1985: a 2 MW diesel that starts when the mains fail." },
  { id: "smartups", kind: "power", group: "rack", name: "Upsy Daisy Smart-UPS 1400", icon: "/icons/parts/smartups.png", fits: ["servers"], year: 1990, research: "pwr-smartups", cost: 6_000_000_000, coef: 2, power: 950, spec: "1990: 1,400 VA (950 W) of battery backup in a rack shelf." },
  { id: "hotaisle", kind: "cool", group: "rack", name: "Hot-aisle containment", icon: "/icons/parts/hotaisle.png", fits: ["servers"], year: 2004, research: "cool-hotaisle", cost: 4_000_000_000, coef: 2, cool: 900, spec: "2004: doors and a roof over the hot aisle, so hot and cold air never mix." },
  { id: "tcm3081", kind: "cool", group: "room", name: "Inland 3081 TCM cooling", icon: "/icons/parts/tcm3081.png", fits: ["servers"], year: 1980, research: "cool-tcm3081", cost: 180_000_000, coef: 1.35, cool: 3, spec: "1980: helium-filled Thermal Conduction Module with spring-loaded pistons and a water-cooled cold plate. It pulled 300 W out of a hundred-chip ceramic carrier." },
  { id: "aisle92", kind: "cool", group: "rack", name: "Hot/cold aisle rack layout", icon: "/icons/parts/aisle92.png", fits: ["servers"], year: 1992, research: "cool-aisle92", cost: 350_000_000, coef: 1.35, cool: 180, spec: "1992: server cabinets arranged face-to-face and back-to-back in alternating rows. Separating intake air from exhaust ended the worst rack-to-rack hot spots." },
  { id: "psu550", kind: "power", group: "rack", name: "550 W EPS12V server supply", icon: "/icons/parts/psu550.png", fits: ["mine", "cluster", "servers"], year: 2001, research: "pwr-eps550", cost: 1_200_000_000, coef: 1.35, power: 550, spec: "2001: 550 W EPS12V rack supply with a 24-pin main harness and dedicated 8-pin 12 V CPU rails. It powered dual-socket Zeon and Optimon servers cleanly." },
  { id: "freeair", kind: "cool", group: "rack", name: "Free-air evaporative cooling", icon: "/icons/parts/freeair.png", fits: ["servers"], year: 2011, research: "cool-freeair", cost: 15_000_000_000, coef: 2, cool: 1500, spec: "2011: outside air and a fine mist instead of chillers." },
  { id: "dlc", kind: "cool", group: "rack", name: "Direct liquid cooling", icon: "/icons/parts/dlc.png", fits: ["servers"], year: 2018, research: "cool-dlc", cost: 30_000_000_000, coef: 2, cool: 1800, spec: "2018: cold plates on every chip, fed by a coolant unit at the end of the row." },
  ...BENCH_PARTS,
];

const STARTER = {
  bench: [],
  // A hint order only: nothing here is given free (the crates come with the
  // mine; the first card is bought).
  mine: ["artix5870", "psu750", "fans", "ddr3_2"],
  cluster: ["raster1080", "psu750", "fans", "ddr4_32"],
  servers: ["mark1", "mgset", "roomac", "tape"],
};

// Research server parts are priced so each extra rack costs 5x the last: a
// player adds a rack or two per era instead of filling the plant at once, so
// R&D grows with the company.
const PART_NEWS = {
  artix5870: "ARTIX 5870 STANDS IN A MILK CRATE",
  artix5970: "ARTIX 5970 DOUBLES UP IN THE CRATE",
  alder6990: "ALDER 6990 HOWLS IN THE BASEMENT",
  alder7970: "ALDER 7970 JOINS THE CRATE ROW",
  ddr3_2: "DDR3 STICK SLOTTED INTO THE MINING BOARD",
  "rack-4u8": "GRIDBAY 4U SERVER RACKED FOR THE MINE",
  "rack-t6": "SIX-CARD FRAME BOLTED TOGETHER IN THE MINE",
  "rack-t8": "ROSEWON'T EIGHT-CARD FRAME UNBOXED",
  "rack-t12": "ALPHAWARM TWELVE-CARD RIG FILLS THE CORNER",
  raster3060: "RASTER 3060 BOLTED INTO A SIDE RACK",
  raster3090: "RASTER 3090 RUMORED ON THE PLANT FLOOR",
  raster4090: "RASTER 4090 DRAWS MORE POWER THAN THE BREAK ROOM",
  tensorA100: "TENSOR A100 TAKES THE OVERNIGHT TRAINING SHIFT",
  tensorH100: "TENSOR H100 ARRIVES UNDER ARMED ESCORT",
  ddr4_16: "DESKTOP DDR4 STICK SLOTTED INTO THE MINING BOARD",
  ddr4_32: "DDR4 SERVER STICKS REACH THE RACK",
  ddr5_64: "DDR5 STICKS CLEAR THE LOADING DOCK",
  raster1080: "RASTER 1080 BOLTED INTO A SIDE RACK",
  tensorP100: "TENSOR P100 STACKS ITS MEMORY ON THE CHIP",
  tensorV100: "TENSOR V100 BRINGS THE FIRST TENSOR CORES",
  mark1: "IRWELL MARK 1 WARMS ITS VALVES FOR THE LAB",
  ibm7090: "INLAND 7090 SWAPS VALVES FOR TRANSISTORS",
  s360: "INLAND 360 JOINS THE MACHINE ROOM",
  pdp1120: "MAYNARD 11/20 WHEELED INTO THE LAB",
  vax780: "MAYNARD 11/780 SETS THE MIPS YARDSTICK",
  towerT4: "FOUNDRY TOWER T4 STANDS UNDER A DESK",
  rack2u: "FOUNDRY 2U SLIDES INTO THE RACK",
  bladeB2: "FOUNDRY BLADES FILL A CHASSIS",
  tape: "TAPE REELS SPIN IN THE MACHINE ROOM",
  ramac: "A DISK THE SIZE OF TWO FRIDGES ARRIVES",
  disk3380: "A GIGABYTE DISK NEEDS A FORKLIFT",
  fans: "CASE FANS AUDIBLE FROM THE CAR PARK",
  labfan: "A LAB FAN STARTS UNDER THE RESEARCH RACK",
  tower: "TOWER COOLER ENDS THE THERMAL THROTTLE RUMOR",
  liquid: "360 MM LOOP PLUMBED BESIDE THE CARDS",
  psu750: "750 W SUPPLY LANDED FOR THE SIDE PLANT",
  psu1200: "1200 W SUPPLY QUIETS THE BREAKER TRIPS",
  rack1: "FOUNDRY RACK R1 TAKES THE RESEARCH SHIFT",
  rack4: "FOUNDRY RACK R4 DOUBLES THE LAB FLOOR",
  psu400: "400 W SUPPLY LANDS UNDER THE RESEARCH RACK",
  hdd1t: "A 1 TB DISK IS RACKED FOR THE LAB",
  ssd2t: "A 2 TB SSD REPLACES THE LAB'S SPINNING DISK",
};

const byId = Object.fromEntries(PARTS.map((part) => [part.id, part]));

export function blankFacilities() {
  return { mine: {}, cluster: {}, servers: {}, bench: {} };
}

// (Saves are read with up to 32 of a stick anywhere, so migrateFacilities can
// refund what's over a board's slots.)
// The most of one part a plant can hold: a memory stick is limited by the
// board's slots (32 on a server board), anything else by MAX_PART.
// At the cap: the same rule fitPart uses (memory in a server or card plant
// goes by the board, so it never reads MAXED there; bench sticks stop at 8).
export function partMaxed(part, owned, facilityId, counts = null) {
  if (!part) return false;
  if (part.kind === "ram" && facilityId !== "bench") return false;
  return (owned || 0) >= partMax(part, facilityId, counts);
}

// What the machine-room computers ask of one supply, in the same units a
// cooling or power part provides. Cooling is per coolant; power is shared
// across every machine in the room.
export function roomCoolNeed(counts, coolant) {
  return roomMachineNeed(counts, (part) => (part.coolant || "air") === coolant);
}

export function roomPowerNeed(counts) {
  return roomMachineNeed(counts, () => true);
}

function roomMachineNeed(counts, ok) {
  let need = 0;
  for (const part of PARTS) {
    if (part.group !== "room" || (part.kind !== "server" && part.kind !== "gpu")) continue;
    if (!ok(part)) continue;
    need += (part.watts || 0) * (counts?.[part.id] || 0);
  }
  return need;
}

// Floor of ROOM_UNITS, then enough of any one part to carry every machine
// that uses it (that coolant, or all of them for power).
export function roomCoolCap(part, counts) {
  return roomSupplyCap(part, counts);
}

export function roomPowerCap(part, counts) {
  return roomSupplyCap(part, counts);
}

export function roomSupplyCap(part, counts) {
  const unit = part.kind === "cool" ? (part.cool || 1) : (part.power || 1);
  const need = part.kind === "cool" ? roomCoolNeed(counts, part.coolant || "air") : roomPowerNeed(counts);
  return Math.max(ROOM_UNITS, Math.ceil(need / Math.max(1, unit)));
}

export function isRoomCool(part) {
  return part?.group === "room" && part.kind === "cool";
}

export function isRoomPower(part) {
  return part?.group === "room" && part.kind === "power";
}

export function isRoomSupply(part) {
  return isRoomCool(part) || isRoomPower(part);
}

// Pass the plant's part counts to get the live cap for room cooling or
// power; without them it is the floor.
export function partMax(part, facilityId, counts = null) {
  if (part?.starter) return part.max || 1;
  if (part?.kind === "ram") return facilityId === "mine" ? 2 : 32;
  // One generator and one air conditioner per machine-room computer, and
  // there can be more machines than 24: the cap grows with them.
  if (isRoomSupply(part)) return counts ? roomSupplyCap(part, counts) : ROOM_UNITS;
  // One board and one CPU on the bench; sticks are limited by the board.
  if (TWIN_ADDINS.includes(part?.id)) return 2;
  if (part?.kind === "video" && part.multi) return 2;
  if (part?.kind === "link") return 1;
  if (SERVER_UPGRADE_KINDS.includes(part?.kind)) return 1;
  if (part?.kind === "board" || part?.kind === "cpu") return 1;
  if (part?.kind === "stick") return part.maxOwn || 8;
  return MAX_PART;
}

// What a save may hold of a part, whatever the room's machines ask for: the
// room's cooling and power caps grow, so loading must not clamp them to the floor.
const ROOM_SUPPLY_LOAD_MAX = 100_000;
function loadMax(part, facilityId) {
  return isRoomSupply(part) ? ROOM_SUPPLY_LOAD_MAX : partMax(part, facilityId);
}

export function readFacilities(raw) {
  const out = blankFacilities();
  if (!raw || typeof raw !== "object") return out;
  for (const facilityId of Object.keys(out)) {
    const src = raw[facilityId];
    if (!src || typeof src !== "object") continue;
    for (const part of PARTS) {
      if (!part.fits.includes(facilityId)) continue;
      const n = Math.floor(Number(src[part.id]));
      if (Number.isFinite(n) && n > 0) out[facilityId][part.id] = Math.min(loadMax(part, "cluster"), n);
    }
  }
  return out;
}

// Parts a save holds in a plant they no longer fit (the 64 and 128 GB sticks
// left the mine in 0.0.28, where they never added anything). Refund what
// they cost so nobody loses money to the change.
export function unfitRefund(raw) {
  let refund = 0;
  if (!raw || typeof raw !== "object") return 0;
  for (const facilityId of Object.keys(blankFacilities())) {
    const src = raw[facilityId];
    if (!src || typeof src !== "object") continue;
    for (const part of PARTS) {
      if (part.fits.includes(facilityId)) continue;
      const n = Math.min(loadMax(part, "cluster"), Math.floor(Number(src[part.id])) || 0);
      for (let i = 0; i < n; i++) refund += partCost(part, i);
    }
  }
  return Number.isFinite(refund) ? refund : 0;
}

export function readNews(raw) {
  if (!Array.isArray(raw)) return [];
  const out = [];
  for (const row of raw) {
    if (!row || typeof row.id !== "string" || typeof row.text !== "string") continue;
    const id = row.id.slice(0, 80);
    const text = row.text.slice(0, 140);
    if (!id || !text || out.some((entry) => entry.id === id)) continue;
    out.push({ id, text });
  }
  return out.slice(-40);
}

export function recentNews(state, count = 3) {
  return readNews(state?.news).slice(-count).reverse().map((entry) => entry.text);
}

// One line per id. Repeats are dropped, and only the latest few stay on the ticker.
export function pushHeadline(state, id, text) {
  if (!state || typeof id !== "string" || typeof text !== "string") return false;
  const news = readNews(state.news);
  if (news.some((entry) => entry.id === id)) return false;
  news.push({ id: id.slice(0, 80), text: text.slice(0, 140) });
  state.news = news.slice(-40);
  return true;
}

function ownedId(state, id) {
  const index = BUSINESSES.findIndex((cfg) => cfg.id === id);
  return index >= 0 ? (earthBiz(state)[index]?.owned || 0) : 0;
}

// The business each plant needs owned this run. The mine also needs the GPU
// miner researched (MINE_RESEARCH, after the Artix 5870): it opens in 2010.
export const FACILITY_UNLOCK = { servers: "mainframes", bench: "homepc", mine: "tablets", cluster: "ai" };

function researchDone(state, id) {
  return Array.isArray(state?.techDone) && state.techDone.includes(id);
}

export function facilityUnlocked(state, facilityId) {
  if (ownedId(state, FACILITY_UNLOCK[facilityId] || "ai") < 1) return false;
  if (facilityId === "mine") return researchDone(state, MINE_RESEARCH);
  return true;
}

// True if this run has the era, or a past run reached it, so How to Play
// stays readable after a prestige. (The mine's research is kept across runs.)
export function facilityEverUnlocked(state, facilityId) {
  if (facilityUnlocked(state, facilityId)) return true;
  if (facilityId === "mine" && !researchDone(state, MINE_RESEARCH)) return false;
  const bizId = FACILITY_UNLOCK[facilityId];
  const idx = BUSINESSES.findIndex((cfg) => cfg.id === bizId);
  const best = Number(state?.bestEra);
  return idx >= 0 && Number.isFinite(best) && best >= idx;
}

// The starter research machine: the one server part open before Mainframes.
export const STARTER_PART_ID = "tab601";

// Can this part be bought in this plant now? The plant must be open, except
// the starter machine, which the server room takes from the first era.
export function partPlantOpen(state, facilityId, part) {
  if (part?.starter && facilityId === "servers") return true;
  return facilityUnlocked(state, facilityId);
}

// One-time gift for saves from before 0.0.29 (when eras still made R&D
// points): before Mainframes, with no research machine, one free starter
// machine. Sets state.starterGranted either way. True when it gave one.
export function grantStarter(state) {
  if (!state || state.starterGranted) return false;
  state.starterGranted = true;
  if (facilityUnlocked(state, "servers")) return false;
  // Brand-new games buy the machine themselves. Old saves with real
  // progress (more than the starting camp, or leftover R&D) still get one.
  const played = earthBiz(state).some((row, i) => (row?.owned || 0) > (i === 0 ? 1 : 0));
  if (!played && !(Number(state.data) > 0)) return false;
  const facilities = readFacilities(state.facilities);
  const servers = facilities.servers || {};
  if (Object.values(servers).some((n) => Number(n) > 0)) return false;
  facilities.servers = { ...servers, [STARTER_PART_ID]: 1 };
  state.facilities = facilities;
  // Same first-machine R&D grant as buying it, but only if they don't already have points.
  if (!(Number(state.data) > 0)) state.data = 1;
  return true;
}

// R&D a second from the starter machines (flat: no power, cooling or disk).
export function starterRate(counts) {
  let rate = 0;
  for (const part of PARTS) {
    if (!part.starter) continue;
    rate += (counts?.[part.id] || 0) * (part.rd || 0);
  }
  return rate;
}

// The Facilities screen opens with its first plant (the research servers).
export function anyFacilityOpen(state) {
  return facilityUnlocked(state, "servers") || facilityUnlocked(state, "bench") || facilityUnlocked(state, "mine");
}

// What a plant still needs this run, for its greyed-out card on RIGS. The
// mine names the research it is waiting on once Tablets is owned.
export function facilityNeed(facilityId, state = null) {
  const id = FACILITY_UNLOCK[facilityId] || "ai";
  const name = BUSINESSES.find((cfg) => cfg.id === id)?.name || id;
  if (facilityId === "mine" && state && ownedId(state, id) >= 1) {
    if (!researchDone(state, "vid-5870")) return "Research the Artix 5870 first";
    if (!researchDone(state, MINE_RESEARCH)) return "Research the GPU miner";
  }
  return `Needs ${name} this run`;
}

// Either side plant open (the mine from 2010 with its research, the
// cluster from 2016).
export function facilitiesOpen(state) {
  return facilityUnlocked(state, "mine") || facilityUnlocked(state, "cluster");
}

export function partCost(part, owned) {
  const n = Math.max(0, Math.floor(Number(owned) || 0));
  const cost = part.cost * Math.pow(part.coef, n);
  return Number.isFinite(cost) ? Math.round(cost) : Infinity;
}

function countsOf(state, facilityId) {
  return state?.facilities?.[facilityId] || {};
}

// --- Staged timers (T5 items 61 and 62) ---
// The run's jobs: servers being installed, HQ rooms being built and the
// bench PC being set up. See stages.js.
export function stageJobs(state) {
  return Array.isArray(state?.stages) ? state.stages : [];
}

export function installingCount(state, facilityId, partId) {
  return stageJobs(state).filter((j) => j.kind === "install" && j.facilityId === facilityId && j.partId === partId).length;
}

// What is running: the plant's parts less the machines still being installed.
export function liveCounts(state, facilityId) {
  const counts = countsOf(state, facilityId);
  const jobs = stageJobs(state).filter((j) => j.kind === "install" && j.facilityId === facilityId);
  if (!jobs.length) return counts;
  const live = { ...counts };
  for (const j of jobs) live[j.partId] = Math.max(0, (live[j.partId] || 0) - 1);
  return live;
}

export function roomJob(state, facilityId) {
  return stageJobs(state).find((j) => j.kind === "room" && j.facilityId === facilityId) || null;
}

export function benchJob(state) {
  return stageJobs(state).find((j) => j.kind === "bench") || null;
}

function stageSeen(state, key) {
  return (state?.lab?.stagesSeen || []).includes(key);
}

function markSeen(state, key) {
  if (stageSeen(state, key)) return;
  state.lab = { ...(state.lab || {}), stagesSeen: [...(state.lab?.stagesSeen || []), key].slice(-400) };
}

function addJob(state, job) {
  state.stages = [...stageJobs(state), job];
}

export function hasFieldEngineers(state) {
  return !!state?.lab?.fieldEngineers;
}

// Field engineers: a BOOST perk bought with R&D points once the server room
// is open. Kept for good.
export function fieldEngineersQuote(state) {
  if (hasFieldEngineers(state)) return { ok: false, owned: true, cost: FIELD_ENGINEERS.cost };
  if (!facilityEverUnlocked(state, "servers")) return { ok: false, reason: "Needs Mainframes", cost: FIELD_ENGINEERS.cost };
  if ((Number(state?.data) || 0) < FIELD_ENGINEERS.cost) return { ok: false, reason: `Needs ${FIELD_ENGINEERS.cost} R&D points`, cost: FIELD_ENGINEERS.cost };
  return { ok: true, cost: FIELD_ENGINEERS.cost };
}

export function buyFieldEngineers(state) {
  const q = fieldEngineersQuote(state);
  if (!q.ok) return q;
  state.data = (Number(state.data) || 0) - q.cost;
  state.lab = { ...(state.lab || {}), fieldEngineers: true };
  return { ok: true, cost: q.cost };
}

// Called with the game clock: start building rooms whose plant just opened,
// and finish jobs whose time is up. Returns notes for the news.
// A stage that "started" after `now` means the device clock moved back (or a
// save came from a phone set ahead). Left alone, readyAt sits in the future
// and the room or install waits until the clock catches up. Restart it from
// now with its own length, the same rule as the era set-up bar
// (settleEraBuildClock in gameConfig.js), so it never waits longer than one
// real stage.
export function settleStageClock(job, now) {
  if (!job || !Number.isFinite(now) || !(job.startedAt > now)) return job;
  const ms = Math.max(0, (Number(job.readyAt) || 0) - job.startedAt);
  return { ...job, startedAt: now, readyAt: now + ms };
}

export function settleStages(state, now) {
  const notes = [];
  if (!state || !Number.isFinite(now)) return notes;
  state.stages = readStages(state.stages);
  // Saves from before room building: every open room is already built.
  if (!Array.isArray(state.roomsBuilt)) state.roomsBuilt = FACILITY_IDS.filter((id) => facilityUnlocked(state, id));
  for (const id of FACILITY_IDS) {
    if (state.roomsBuilt.includes(id) || roomJob(state, id) || !facilityUnlocked(state, id)) continue;
    const ms = roomBuildMs(id, stageSeen(state, `room:${id}`));
    addJob(state, { id: `room-${id}-${now}`, kind: "room", facilityId: id, partId: null, set: "room", startedAt: now, readyAt: now + ms });
  }
  const left = [];
  for (const raw of state.stages) {
    const j = settleStageClock(raw, now);
    if (now < j.readyAt) {
      left.push(j);
      continue;
    }
    if (j.kind === "room") {
      state.roomsBuilt = [...state.roomsBuilt.filter((id) => id !== j.facilityId), j.facilityId];
      markSeen(state, `room:${j.facilityId}`);
    } else if (j.kind === "install") markSeen(state, `install:${j.partId}`);
    else if (j.kind === "bench") markSeen(state, "bench");
    notes.push({ type: "stage", kind: j.kind, facilityId: j.facilityId, partId: j.partId });
  }
  state.stages = left;
  return notes;
}

const FACILITY_IDS = ["servers", "bench", "mine", "cluster"];

function stock(counts, facilityId) {
  let watts = 0;
  let power = 0;
  let cool = 0;
  let vram = 0;
  let ram = 0;
  let work = 0;
  let gpus = 0;
  let tabulators = 0;
  let storage = 0;
  let need = 0;
  let linkCap = 0;
  let ramGen = -1;
  let slots = 0;
  const groups = { room: { watts: 0, power: 0, cool: 0, work: 0, by: {} }, rack: { watts: 0, power: 0, cool: 0, work: 0, by: {} } };
  for (const part of PARTS) {
    if (!part.fits.includes(facilityId)) continue;
    const n = counts?.[part.id] || 0;
    if (n <= 0) continue;
    const g = groups[part.group] || null;
    const coolant = part.coolant || "air";
    if (part.kind === "gpu" || part.kind === "server") {
      watts += part.watts * n;
      vram += (part.vram || 0) * n;
      work += part.work * n;
      gpus += n;
      if (g) {
        g.watts += part.watts * n;
        g.work += part.work * n;
        g.by[coolant] = g.by[coolant] || { watts: 0, cool: 0, work: 0 };
        g.by[coolant].watts += part.watts * n;
        g.by[coolant].work += part.work * n;
      }
      if (part.diskGb) need = Math.max(need, part.diskGb);
    } else if (part.kind === "power") {
      power += part.power * n;
      if (g) g.power += part.power * n;
    } else if (part.kind === "cool") {
      cool += part.cool * n;
      if (g) {
        g.cool += part.cool * n;
        g.by[coolant] = g.by[coolant] || { watts: 0, cool: 0, work: 0 };
        g.by[coolant].cool += part.cool * n;
      }
    } else if (part.kind === "ram") {
      ram += part.gb * n;
      ramGen = Math.max(ramGen, RAM_GENS.indexOf(part.gen));
    } else if (part.kind === "frame") slots += (part.slots || 0) * n;
    else if (part.kind === "disk") storage += part.gb * n;
    else if (part.kind === "tabulator" || part.starter) tabulators += n;
    else if (part.kind === "link") linkCap = Math.max(linkCap, part.cap);
    // Server upgrades (memory, CPU, accelerator, and the 3705 front-end)
    // speed up their own room's machines.
    if (part.boost && g) g.boost = (g.boost || 0) + part.boost;
  }
  let speed = watts <= 0 ? 0 : Math.min(1, Math.min(power, cool) / watts);
  let netFactor = 1;
  let rawSpeed = speed;
  if (facilityId === "servers") {
    // Each kind of room runs on its own power and cooling.
    let running = 0;
    // Power is shared within a room; each coolant cools only its own machines.
    for (const g of Object.values(groups)) {
      const powered = g.watts <= 0 ? 0 : Math.min(1, g.power / g.watts);
      let groupRunning = 0;
      for (const c of Object.values(g.by)) {
        if (c.watts <= 0) continue;
        groupRunning += c.work * Math.min(powered, Math.min(1, c.cool / c.watts));
      }
      g.speed = g.work > 0 ? groupRunning / g.work : 0;
      running += groupRunning;
    }
    rawSpeed = work > 0 ? running / work : 0;
    // Racks share work over the network; without one each runs alone.
    const rack = groups.rack;
    if (rack.work > 0) {
      netFactor = 0.5 + 0.5 * Math.min(1, linkCap / rack.work);
      running -= rack.work * rack.speed * (1 - netFactor);
    }
    speed = work > 0 ? running / work : 0;
  } else if (facilityId === "cluster" && gpus > 1) {
    rawSpeed = speed;
    // Training across cards needs them linked.
    netFactor = 0.85 + 0.15 * Math.min(1, linkCap / work);
    speed *= netFactor;
  }
  // The upgrades' lift on the whole room's output, weighted by the work each
  // room is doing (1 with none).
  let liftOn = 0;
  let liftOff = 0;
  for (const g of Object.values(groups)) {
    const running = g.work * (g.speed ?? 0);
    liftOff += running;
    liftOn += running * (1 + (g.boost || 0));
  }
  const boost = liftOff > 0 ? liftOn / liftOff : 1;
  return { watts, power, cool, vram, ram, ramGen, slots, work, gpus, tabulators, speed, rawSpeed, storage, need, groups, linkCap, netFactor, boost };
}

// Server upgrades: one of each kind in each room; a better one replaces it.
export const SERVER_UPGRADE_KINDS = ["smem", "scpu", "saccel"];

// What the plant is short of first: power or cooling (for the servers, per
// kind of room), then memory, then disk. { kind, group } or null.
function shortOf(facilityId, stocked) {
  if (facilityId === "bench") return null;
  if (facilityId === "servers") {
    for (const [group, g] of Object.entries(stocked.groups)) {
      if (g.watts <= 0) continue;
      if (g.power < g.watts) return { kind: "power", group };
      for (const [coolant, c] of Object.entries(g.by)) {
        if (c.watts > 0 && c.cool < c.watts) return { kind: "cool", group, coolant };
      }
    }
    if (stocked.netFactor < 0.999) return { kind: "link", group: null, need: stocked.groups.rack.work };
    if (stocked.need > 0 && stocked.storage < stocked.need) return { kind: "disk", group: null };
    return null;
  }
  if (stocked.power < stocked.watts) return { kind: "power", group: null };
  if (stocked.cool < stocked.watts) return { kind: "cool", group: null };
  if (memoryFactor(facilityId, stocked).limit === "Needs more RAM") return { kind: "ram", group: null };
  if (stocked.netFactor < 0.999) return { kind: "link", group: null, need: stocked.work };
  return null;
}

// What a plant needs next to run at full speed, and the cheapest open part
// that fills it (for the simulation and hints).
export function plantShort(state, facilityId) {
  const counts = countsOf(state, facilityId);
  const short = shortOf(facilityId, stock(counts, facilityId));
  if (!short) return null;
  const pick = cheapest(facilityId, short.kind, counts, openParts(state), short.group, short.coolant);
  return { ...short, part: pick?.part || null, cost: pick?.cost ?? null };
}

// The research servers' stock, for research.js.
export function serverStock(counts) {
  return stock(counts || {}, "servers");
}

// Any plant's stock, for the room status panels (T5 item 53).
export function plantStock(counts, facilityId) {
  return stock(counts || {}, facilityId);
}

// RAM the mine needs for full speed: 4 GB on a DDR3 board, 16 GB once a
// DDR4 (or newer) stick is in.
export function mineRamNeed(counts) {
  return mineRamNeedOf(stock(counts || {}, "mine"));
}

function mineRamNeedOf(stocked) {
  return stocked.ramGen >= RAM_GENS.indexOf("DDR4") ? MINE_RAM_GB : MINE_DDR3_RAM_GB;
}

// --- Mine frames ---------------------------------------------------------
// Card slots: the crates plus every frame owned. Cards past it can't be
// bought (owned ones from older saves still run).
export function mineCapacity(counts) {
  let slots = MINE_CRATE_SLOTS;
  for (const [id, n] of Object.entries(counts || {})) {
    const part = byId[id];
    if (part?.kind === "frame" && n > 0) slots += (part.slots || 0) * n;
  }
  return slots;
}

export function mineCards(counts) {
  let cards = 0;
  for (const [id, n] of Object.entries(counts || {})) {
    const part = byId[id];
    if (part?.kind === "gpu" && part.fits.includes("mine") && n > 0) cards += n;
  }
  return cards;
}

export const MINE_FULL_REASON = "Every frame slot is full. Research or buy a bigger frame.";

function memoryFactor(facilityId, stocked) {
  if (facilityId === "servers") return { factor: 1, limit: null };
  if (facilityId === "mine") {
    if (stocked.ram >= mineRamNeedOf(stocked)) return { factor: 1, limit: null };
    return { factor: 0.25, limit: "Needs more RAM" };
  }
  const fit = TIERS.find((tier) => stocked.vram >= tier.vram && stocked.ram >= tier.ram);
  if (fit) return { factor: fit.mult, limit: null, tier: fit.name };
  return { factor: 0.2, limit: stocked.ram < 32 ? "Needs more RAM" : "Needs more VRAM", tier: null };
}

// RAM for the next model up that the cards' memory already allows, or null.
function nextTierRam(stocked) {
  const fit = TIERS.find((tier) => stocked.vram >= tier.vram && stocked.ram >= tier.ram);
  const higher = TIERS.filter((tier) => (!fit || tier.mult > fit.mult) && stocked.vram >= tier.vram && stocked.ram < tier.ram);
  if (!higher.length) return null;
  return Math.min(...higher.map((tier) => tier.ram));
}

function hardwareLimit(stocked, mem, facilityId) {
  const powerFactor = stocked.gpus <= 0 ? 0 : stocked.rawSpeed ?? stocked.speed;
  const memFactor = mem.factor >= 1 ? 1 : mem.factor;
  if (stocked.gpus <= 0) {
    if (facilityId === "servers") {
      return (stocked.tabulators || 0) > 0 ? "Punch-card machine running" : "Add a research machine";
    }
    return "Add a GPU";
  }
  if (powerFactor < 0.999 && powerFactor <= memFactor) {
    if (stocked.groups && stocked.need !== undefined && Object.values(stocked.groups).some((g) => g.watts > 0 && g.speed < 0.999)) {
      const g = Object.values(stocked.groups).find((x) => x.watts > 0 && x.speed < 0.999);
      return g.power <= g.cool ? "Power limited" : "Cooling limited";
    }
    return stocked.power <= stocked.cool ? "Power limited" : "Cooling limited";
  }
  if (mem.limit && memFactor < 0.999) return mem.limit;
  if (stocked.netFactor < 0.999) return "Network-limited";
  return "Running full";
}

// How fast the mine's cards really run (power, cooling and memory) and
// what holds them back, for the rack sheet.
export function mineRun(counts) {
  const stocked = stock(counts || {}, "mine");
  const mem = memoryFactor("mine", stocked);
  return { speed: stocked.gpus > 0 ? stocked.speed * mem.factor : 0, limit: hardwareLimit(stocked, mem, "mine"), stocked };
}

function rowOf(facilityId, counts) {
  const stocked = stock(counts, facilityId);
  const mem = memoryFactor(facilityId, stocked);
  const running = stocked.gpus > 0 && stocked.work > 0 && stocked.speed > 0;
  const power = running ? (stocked.work * stocked.speed * mem.factor) / REFERENCE_WORK : 0;
  const share = running ? STARTER_SHARE * Math.sqrt(power) : 0;
  return {
    share,
    limit: hardwareLimit(stocked, mem, facilityId),
    tier: mem.tier || null,
    speed: stocked.speed,
    watts: stocked.watts,
    power: stocked.power,
    cool: stocked.cool,
    vram: stocked.vram,
    ram: stocked.ram,
    gpus: stocked.gpus,
    board: boardOf(facilityId, counts),
    groups: stocked.groups,
    linkCap: stocked.linkCap,
    netFactor: stocked.netFactor,
    storage: stocked.storage,
    need: stocked.need,
  };
}

export function facilityReport(state, businessPerSecond) {
  const biz = Number.isFinite(businessPerSecond) && businessPerSecond > 0 ? businessPerSecond : 0;
  const mine = rowOf("mine", liveCounts(state, "mine"));
  const cluster = rowOf("cluster", liveCounts(state, "cluster"));
  const servers = rowOf("servers", liveCounts(state, "servers"));
  const uncapped = mine.share + cluster.share;
  const share = Math.min(SHARE_CAP, uncapped);
  const scale = uncapped > 0 ? share / uncapped : 0;
  const capped = uncapped > share + 0.0001;
  const dress = (row) => ({
    ...row,
    share: row.share * scale,
    perSecond: row.share * scale * biz,
    limit: capped && row.limit === "Running full" ? "At the income share cap" : row.limit,
  });
  return {
    perSecond: share * biz,
    share,
    capped,
    mine: dress(mine),
    cluster: dress(cluster),
    servers: { ...servers, share: 0, perSecond: 0 },
    bench: benchRow(state),
  };
}

function benchRow(state) {
  const counts = countsOf(state, "bench");
  const row = { ...benchStock(counts, { oc: state?.benchOc !== false }), limit: benchLimit(counts, { oc: state?.benchOc !== false }), share: 0 };
  // Still being assembled: no R&D yet.
  if (benchJob(state)) return { ...row, perf: 0, perSecond: 0, building: true };
  return row;
}

function cheapest(facilityId, kind, counts, open = null, group = null, coolant = null) {
  if (kind === "disk") return diskFor(facilityId, counts, open);
  if (kind === "link") return linkFor(facilityId, counts, open);
  let best = null;
  for (const part of PARTS) {
    if (part.soon || part.kind !== kind || !part.fits.includes(facilityId)) continue;
    if (open && !open.has(part.id)) continue;
    if (group && part.group !== group) continue;
    if (coolant && (part.coolant || "air") !== coolant) continue;
    const owned = counts[part.id] || 0;
    if (owned >= partMax(part, facilityId, counts)) continue;
    if (fitPart(counts, facilityId, part.id).reason) continue;
    const cost = partCost(part, owned);
    if (!best || cost < best.cost) best = { part, cost };
  }
  return best;
}

// The cheapest disk that covers what the newest machine still lacks, or the
// biggest one when none covers it alone.
function diskFor(facilityId, counts, open) {
  const stocked = stock(counts, facilityId);
  const gap = Math.max(0, stocked.need - stocked.storage);
  let best = null;
  let biggest = null;
  for (const part of PARTS) {
    if (part.soon || part.kind !== "disk" || !part.fits.includes(facilityId)) continue;
    if (open && !open.has(part.id)) continue;
    const owned = counts[part.id] || 0;
    if (owned >= partMax(part, facilityId, counts)) continue;
    const cost = partCost(part, owned);
    if (part.gb >= gap && (!best || cost < best.cost)) best = { part, cost };
    if (!biggest || part.gb > biggest.part.gb) biggest = { part, cost };
  }
  return best || biggest;
}

// The disk to add when a plant is short of storage, whatever else is short
// too. plantShort() only reports the first shortage (power, then cooling, then
// network, then disk), so a room short of both power and storage used to say a
// bare "add a disk" (audit follow-up, Dec 4, 2026). { part, cost } or null.
export function diskToAdd(state, facilityId = "servers", counts = countsOf(state, facilityId)) {
  const stocked = stock(counts, facilityId);
  if (!(stocked.need > 0 && stocked.storage < stocked.need)) return null;
  return diskFor(facilityId, counts, openParts(state));
}

// The cheapest network that carries all of the plant's work, or the biggest.
function linkFor(facilityId, counts, open) {
  const stocked = stock(counts, facilityId);
  const need = facilityId === "servers" ? stocked.groups.rack.work : stocked.work;
  let best = null;
  let biggest = null;
  for (const part of PARTS) {
    if (part.kind !== "link" || !part.fits.includes(facilityId) || (open && !open.has(part.id))) continue;
    if ((counts[part.id] || 0) > 0 || part.cap <= stocked.linkCap) continue;
    const cost = partCost(part, 0);
    if (part.cap >= need && (!best || cost < best.cost)) best = { part, cost };
    if (!biggest || part.cap > biggest.part.cap) biggest = { part, cost };
  }
  return best || biggest;
}

function hintFor(facilityId, counts, limit, open) {
  const short = shortOf(facilityId, stock(counts, facilityId));
  if (short && (limit === "Power limited" || limit === "Cooling limited" || limit === "Needs more RAM" || short.kind === "disk")) {
    return cheapest(facilityId, short.kind, counts, open, short.group, short.coolant);
  }
  const kind = limit === "Needs more VRAM" || limit === "Add a GPU" || limit === "Running full" ? (facilityId === "servers" ? "server" : "gpu") : null;
  if (!kind) return null;
  if (facilityId === "mine" && mineCards(counts) >= mineCapacity(counts)) return cheapest(facilityId, "frame", counts, open);
  return cheapest(facilityId, kind, counts, open);
}

function starterNext(facilityId, counts, open) {
  for (const id of STARTER[facilityId]) {
    if ((counts[id] || 0) > 0) continue;
    const part = byId[id];
    if (open && !open.has(id)) return null;
    return { facilityId, partId: id, name: part.name, cost: partCost(part, 0), limit: "starter" };
  }
  return null;
}

// --- Which parts are open --------------------------------------------------

// A part opens once the company has reached its year and, for most parts, once
// it's researched in TECH. Research stays done across prestiges; the
// year has to be reached again each run.
export function diskSize(gb) {
  if (!(gb > 0)) return "0 MB";
  if (gb >= 1000) return `${Number((gb / 1000).toFixed(2))} TB`;
  if (gb >= 1) return `${Number(gb.toFixed(2))} GB`;
  return `${Number((gb * 1000).toFixed(2))} MB`;
}

// A part out of production: its successor has been researched. One already
// owned keeps working; it just can't be bought any more.
export function partRetired(state, part) {
  return !!part?.retiredBy && (state?.techDone || []).includes(part.retiredBy);
}

export function partOpen(state, part) {
  if (!part || part.soon) return false;
  // The starter machine is there from the first era.
  if (part.starter) return true;
  if (playerYear(state) < (part.year || 0)) return false;
  return !part.research || (state?.techDone || []).includes(part.research);
}

// Why a part is still closed, or null when it's open.
export function partLock(state, part, researchName) {
  if (!part) return "Locked";
  if (part.starter) return null;
  if (playerYear(state) < (part.year || 0)) return `Requires ${part.year}`;
  if (part.research && !(state?.techDone || []).includes(part.research)) return `Research ${researchName || part.name} in TECH`;
  if (partRetired(state, part)) return part.kind === "accel" ? "Out of production: combined 2D and 3D cards replaced it" : ["b-915btx", "k-btx"].includes(part.id) ? "Out of production: makers went back to ATX" : part.kind === "cache" ? "Out of production: the cache moved onto the CPU" : part.id === "x-physx" ? "Out of production: graphics cards took over physics" : "Out of production: it lost to its rival";
  return null;
}

let openCache = { key: null, set: null };
export function openParts(state) {
  const done = state?.techDone || [];
  const key = `${playerYear(state)}|${done.length}|${done[done.length - 1] || ""}`;
  if (openCache.key === key) return openCache.set;
  const set = new Set(PARTS.filter((part) => partOpen(state, part) && !partRetired(state, part)).map((part) => part.id));
  openCache = { key, set };
  return set;
}

// --- Memory boards ---------------------------------------------------------

const RAM_PARTS = PARTS.filter((p) => p.kind === "ram");
// Memory generations, oldest first. A board takes one at a time: a newer
// stick swaps the board and sells the older sticks back.
const RAM_GENS = ["DDR3", "DDR4", "DDR5"];

// What a plant's board holds now: slots used, total GB, DDR generation.
export function boardOf(facilityId, counts) {
  const board = BOARDS[facilityId];
  if (!board) return null;
  let used = 0;
  let gb = 0;
  let newest = -1;
  for (const part of RAM_PARTS) {
    const n = counts?.[part.id] || 0;
    if (!n || !part.fits.includes(facilityId)) continue;
    used += n;
    gb += n * part.gb;
    newest = Math.max(newest, RAM_GENS.indexOf(part.gen));
  }
  // An empty board is the oldest kind its plant takes (DDR3 for the mine,
  // DDR4 for the cluster).
  const first = facilityId === "mine" ? "DDR3" : "DDR4";
  const gen = newest >= 0 ? RAM_GENS[newest] : first;
  const name = `${gen} ${board.name}`;
  return { slots: board.slots, used, gb, gen, maxGb: board.maxGb, name };
}

// Half of what the last sticks bought (from count `from` down to `to`) cost.
function soldBack(part, from, to) {
  let total = 0;
  for (let i = to; i < from; i++) total += partCost(part, i);
  return total * SELL_BACK;
}

// Add one part under the board rules. Returns { counts, refund, note } or
// { reason } when it can't go in.
export function fitPart(counts, facilityId, partId) {
  const part = byId[partId];
  const owned = counts?.[partId] || 0;
  if (!part) return { reason: "Unknown part." };
  if (facilityId === "bench") return fitBench(counts || {}, part);
  if (part.kind !== "ram" && owned >= partMax(part, facilityId, counts)) {
    if (isRoomSupply(part)) {
      const what = part.kind === "cool" ? "cooling" : "power";
      return { reason: `At the most you can own right now (${partMax(part, facilityId, counts)}). The limit grows with the machines that need this ${what}.` };
    }
    return { reason: "At the most you can own." };
  }
  if (SERVER_UPGRADE_KINDS.includes(part.kind)) {
    const next = { ...counts };
    let refund = 0;
    const notes = [];
    for (const other of PARTS.filter((p) => p.kind === part.kind && p.group === part.group && p.id !== part.id && (counts?.[p.id] || 0) > 0)) {
      if (other.boost >= part.boost) return { reason: `The ${other.name} already does as much.` };
      refund += soldBack(other, counts[other.id], 0);
      delete next[other.id];
      notes.push(`replaces the ${other.name}`);
    }
    next[part.id] = 1;
    return { counts: next, refund, note: notes.join("; ") || null };
  }
  if (facilityId === "mine" && part.kind === "gpu" && mineCards(counts) >= mineCapacity(counts)) return { reason: MINE_FULL_REASON };
  const next = { ...counts, [partId]: owned + 1 };
  const board = BOARDS[facilityId];
  if (part.kind !== "ram" || !board) return { counts: next, refund: 0, note: null };
  let refund = 0;
  const notes = [];
  const genOf = (p) => RAM_GENS.indexOf(p.gen);
  const otherGen = RAM_PARTS.filter((p) => p.gen !== part.gen && (counts?.[p.id] || 0) > 0);
  if (otherGen.length) {
    const newest = otherGen.reduce((g, p) => Math.max(g, genOf(p)), -1);
    if (newest > genOf(part)) return { reason: `This board takes ${RAM_GENS[newest]} now.` };
    let sticks = 0;
    const olds = new Set();
    for (const other of otherGen) {
      refund += soldBack(other, counts[other.id], 0);
      sticks += counts[other.id];
      olds.add(other.gen);
      delete next[other.id];
    }
    notes.push(`switches to a ${part.gen} board (${sticks} ${[...olds].join("/")} stick${sticks === 1 ? "" : "s"} sold back)`);
  }
  const used = RAM_PARTS.reduce((sum, p) => sum + (next[p.id] || 0), 0);
  if (used > board.slots) {
    const smallest = RAM_PARTS.filter((p) => (next[p.id] || 0) > (p.id === partId ? 1 : 0)).sort((a, b) => a.gb - b.gb)[0];
    if (!smallest || smallest.gb >= part.gb) return { reason: `All ${board.slots} memory slots are full.` };
    refund += soldBack(smallest, next[smallest.id], next[smallest.id] - 1);
    next[smallest.id] -= 1;
    if (!next[smallest.id]) delete next[smallest.id];
    notes.push(`replaces a ${smallest.gb} GB stick`);
  }
  const gb = RAM_PARTS.reduce((sum, p) => sum + (next[p.id] || 0) * p.gb, 0);
  if (gb > board.maxGb) return { reason: `The board takes ${board.maxGb} GB at most.` };
  return { counts: next, refund, note: notes.join("; ") || null };
}

// --- The PC build bench ----------------------------------------------------

// "a" or "an" before a socket name, by how it is said: "an AM4", "an LGA1700",
// "an 8080", "an Nx586", but "a Socket 7", "a 6502", "a PowerPC 750".
const VOWEL_LETTERS = new Set(["A", "E", "F", "H", "I", "L", "M", "N", "O", "R", "S", "X"]);
export function withArticle(name) {
  const s = String(name ?? "").trim();
  if (!s) return s;
  let an;
  if (/^\d/.test(s)) an = /^(8|11\d?\b|18)/.test(s);
  else if (/^[A-Z][a-z]{2,}/.test(s)) an = /^[AEIOU]/.test(s); // a word: Amiga, Socket, Slot
  else an = VOWEL_LETTERS.has(s[0].toUpperCase()); // letters said one by one: LGA, AM4, TR4
  return `${an ? "an" : "a"} ${s}`;
}

export const SOCKET_NAMES = {
  8080: "8080", 6800: "6800", 6502: "6502", 6510: "6510", z80: "Z80", tms9900: "TMS9900", 8086: "8086", 8088: "8088", 68000: "68000",
  6809: "6809", 8502: "8502", "65c816": "65C816", 68020: "68020", "68ec020": "Amiga 1200 CPU", arm2: "ARM2", ppc601: "PowerPC 601", ppc750: "PowerPC 750", s370: "Socket 370",
  286: "286", 386: "386", "386sx": "386SX", 486: "486", socket5: "Socket 5",
  socket4: "Socket 4", nx586: "Nx586", socket7: "Socket 7", socket8: "Socket 8", slot1: "Slot 1", slota: "Slot A",
  socketa: "Socket A", s478: "Socket 478", s754: "Socket 754", s939: "Socket 939", lga775: "LGA775", am2: "AM2+",
  lga1366: "LGA1366", lga1155: "LGA1155", am3: "AM3+", lga1150: "LGA1150", lga1151: "LGA1151",
  am4: "AM4", tr4: "TR4", lga1156: "LGA1156", lga1151v2: "LGA1151 (300-series)", lga1700: "LGA1700", am5: "AM5", lga1851: "LGA1851",
  lga1200: "LGA1200", 68040: "68040",
};
const PSU_FORM_NAMES = { xt: "an XT", at: "an AT", atx: "an ATX", matx: "an ATX", eatx: "an ATX", itx: "an ATX or SFX", sfx: "an SFX" };
export const MEM_NAMES = {
  dip: "memory-chip", simm30: "30-pin SIMM", simm72: "72-pin SIMM", sdram: "SDRAM DIMM",
  rdram: "RDRAM RIMM", ddr: "DDR", ddr2: "DDR2", ddr3: "DDR3", ddr4: "DDR4", ddr5: "DDR5",
};

// Whether a CPU works in a board: the socket, the chipset's CPU list, and,
// for a CPU with its own memory controller, the board's memory type.
export function cpuFitsBoard(chip, board) {
  if (!chip || !board) return "none";
  if (!(chip.sockets || [chip.socket]).includes(board.socket)) return "socket";
  if (!(board.supports || []).includes(chip.gen)) return "chipset";
  if (chip.memSpeed && chip.memSpeed[board.mem] == null) return "memory";
  return null;
}

function cpuMisfit(chip, board) {
  const why = cpuFitsBoard(chip, board);
  if (!why) return null;
  if (why === "socket") return `Needs a board with ${withArticle(SOCKET_NAMES[chip.socket])} socket; this board has ${SOCKET_NAMES[board.socket]}.`;
  if (why === "chipset") return `The ${board.name}'s chipset doesn't support this CPU.`;
  return `This CPU can't use the ${MEM_NAMES[board.mem]} memory on this board.`;
}

function benchHas(counts, kind) {
  return PARTS.filter((p) => p.kind === kind && p.fits.includes("bench") && (counts[p.id] || 0) > 0);
}

// After a board swap: what on the bench no longer has a place on `board`.
// `next` is the bench as it stands after the CPU, memory, cards and supply
// were sorted out. `takeOut(part, why)` sells a part back; `unpair(card)`
// sells back the second of two matching cards.
function takeOrphans(next, board, takeOut, unpair) {
  // Disks, removable drives, network cards and modems need their port.
  for (const kind of ["drive", "media", "net", "modem"]) {
    for (const x of benchHas(next, kind)) {
      const misfit = portMisfit(x, board);
      // The Model I's floppy controller lives in the Expansion Interface.
      const noEi = board.id === "b-trs80" && x.kind === "media" && x.iface === "floppy" && !(next["x-trsei"] > 0);
      if (misfit || noEi) takeOut(x, `takes out the ${x.name} (no port for it)`);
    }
  }
  // Add-in cards need their slot, and a RAID card a disk to run.
  for (const x of benchHas(next, "addin")) {
    if (busMisfit(x, board)) takeOut(x, `takes out the ${x.name} (no slot for it)`);
    else if (x.job === "raid" && !benchHas(next, "drive").length) takeOut(x, `takes out the ${x.name} (no disk left to run)`);
  }
  // A MIDI synthesizer plugs into a MIDI card.
  for (const x of benchHas(next, "sound")) {
    if (x.bus === "midi" && !benchHas(next, "addin").some((a) => a.job === "midi")) takeOut(x, `takes out the ${x.name} (no MIDI card for it)`);
  }
  // A cache card needs a COAST slot, or the Orchard IIe's auxiliary slot.
  for (const x of benchHas(next, "cache")) {
    if (x.slot === "aux" ? !board.auxSlot : !board.coast) takeOut(x, `takes out the ${x.name} (no slot for it)`);
  }
  // Two matching cards only on a board that runs them together.
  const [card] = benchHas(next, "video");
  if (card && (next[card.id] || 0) >= 2 && !board.multi?.includes(MULTI_FAMILY[card.multi])) unpair(card);
  // A bridge only joins a pair it fits.
  const pair = card && (next[card.id] || 0) >= 2 ? card : null;
  for (const x of benchHas(next, "bridge")) {
    if (!pair || pair.multi === "xdma" || !x.links.includes(pair.multi)) takeOut(x, `takes out the ${x.name} (no pair of cards to join)`);
  }
  // A monitor needs a port on the card, the CPU's graphics or the
  // computer's own video, and none at all on a computer with its own screen.
  const [chip] = benchHas(next, "cpu");
  const source = card ? card.ports : chip?.igpu ? board.ports : board.ownVideo ? board.videoPorts : null;
  for (const x of benchHas(next, "monitor")) {
    const fits = !(board.ownScreen && !card) && !!source && x.ports.some((p) => source.includes(p));
    if (!fits) takeOut(x, `takes out the ${x.name} (no port for it)`);
  }
}

// The bench's rules, as on real PCs: a CPU goes only in a board with its
// socket, memory only in a board with its kind of slot. A new board takes out
// the CPU and memory that don't fit it, and a new CPU replaces the old one;
// whatever comes out is sold back at half what it cost. When every memory
// slot is full, a bigger stick replaces the smallest.
function fitBench(counts, part) {
  const next = { ...counts };
  let refund = 0;
  const notes = [];
  const takeOut = (p, why) => {
    const n = next[p.id] || 0;
    if (!n) return;
    refund += soldBack(p, n, 0);
    delete next[p.id];
    if (why) notes.push(why);
  };
  const [boardNow] = benchHas(counts, "board");
  if (part.kind === "board") {
    if ((counts[part.id] || 0) > 0) return { reason: "Already on the bench." };
    if (boardNow) takeOut(boardNow, `replaces the ${boardNow.name}`);
    for (const c of benchHas(counts, "cpu")) if (cpuFitsBoard(c, part)) takeOut(c, `takes out the ${c.name} (it doesn't fit)`);
    let sticks = 0;
    for (const m of benchHas(counts, "stick")) {
      // S-100 memory cards go only in an S-100 computer's slots.
      const s100Ok = m.bus !== "s100" || (part.buses || []).includes("s100");
      if (m.mem === part.mem && (!m.only || m.only.includes(part.id)) && s100Ok) continue;
      sticks += counts[m.id];
      takeOut(m, null);
    }
    if (sticks) notes.push(`takes out ${sticks} memory ${sticks === 1 ? "stick" : "sticks"} that don't fit`);
    // What is left must fit the new board: no more sticks than its slots and
    // no more than its memory cap. The smallest go first, sold back at half,
    // as when a new stick fills the last slot. Before this a smaller board
    // kept every stick of its kind, and benchStock counted them all
    // (audit Dec 5, 2026: 8 SIMMs stayed on a 4-slot Macintosh Plus).
    let over = 0;
    const kept = () => benchHas(next, "stick");
    const keptCount = () => kept().reduce((n, m) => n + next[m.id], 0);
    const keptMb = () => kept().reduce((n, m) => n + m.mb * next[m.id], 0);
    const sellSmallest = () => {
      const smallest = kept().sort((a, b) => a.mb - b.mb)[0];
      refund += soldBack(smallest, next[smallest.id], next[smallest.id] - 1);
      next[smallest.id] -= 1;
      if (!next[smallest.id]) delete next[smallest.id];
      over += 1;
    };
    while (keptCount() > part.slots) sellSmallest();
    if (part.memCap) while (keptCount() > 0 && keptMb() > part.memCap + 1e-9) sellSmallest();
    if (over) notes.push(`sells back ${over} memory ${over === 1 ? "stick" : "sticks"} the board has no room for`);
    for (const k of ["video", "accel", "sound"]) {
      for (const x of benchHas(counts, k)) if (busMisfit(x, part)) takeOut(x, `takes out the ${x.name} (no slot for it)`);
    }
    for (const f of benchHas(counts, "fpu")) if (part.fpu !== f.fpu) takeOut(f, `takes out the ${f.name}`);
    for (const k of benchHas(counts, "cooler")) if (!k.sockets.includes(part.socket)) takeOut(k, `takes out the ${k.name} (no mount for this socket)`);
    for (const k of benchHas(counts, "case")) if (part.builtin || !k.boards.includes(part.form)) takeOut(k, `takes out the ${k.name} (the board doesn't fit it)`);
    for (const ps of benchHas(counts, "psu")) if (psuMisfit(ps, part)) takeOut(ps, `takes out the ${ps.name} (it doesn't have the board's plugs)`);
    // Everything else that plugs into the board comes out too when the new
    // board has nothing for it, sold back the same way. Before Dec 5, 2026
    // these stayed on the bench doing nothing (benchStock already ignored
    // them), with no refund: an M.2 drive on a board with no M.2 slot.
    takeOrphans(next, part, takeOut, (card) => {
      refund += soldBack(card, next[card.id], 1);
      next[card.id] = 1;
      notes.push(`sells back the second ${card.name} (the board can't run two cards)`);
    });
    next[part.id] = 1;
    return { counts: next, refund, note: notes.join("; ") || null };
  }
  if (part.kind === "cpu") {
    if ((counts[part.id] || 0) > 0) return { reason: "Already on the bench." };
    if (!boardNow) return { reason: `Needs a board with ${withArticle(SOCKET_NAMES[part.socket])} socket.` };
    const misfit = cpuMisfit(part, boardNow);
    if (misfit) return { reason: misfit };
    for (const c of benchHas(counts, "cpu")) takeOut(c, `replaces the ${c.name}`);
    next[part.id] = 1;
    return { counts: next, refund, note: notes.join("; ") || null };
  }
  if (part.kind === "stick") {
    if (!boardNow) return { reason: `Needs a board with ${MEM_NAMES[part.mem]} slots.` };
    if (boardNow.mem !== part.mem) return { reason: `Needs a board with ${MEM_NAMES[part.mem]} slots; this board takes ${MEM_NAMES[boardNow.mem]}.` };
    // S-100 memory cards go only in an S-100 computer's slots.
    if (part.bus === "s100" && !(boardNow.buses || []).includes("s100")) return { reason: "Needs an S-100 slot, as in the Altair or the IMSANE 8080." };
    if (part.only && !part.only.includes(boardNow.id)) return { reason: `Made for the ${PARTS.find((x) => x.id === part.only[0])?.name || "other board"} only.` };
    if (part.maxOwn && (counts[part.id] || 0) >= part.maxOwn) return { reason: `The ${boardNow.name} takes one of these.` };
    next[part.id] = (next[part.id] || 0) + 1;
    const used = benchHas(next, "stick").reduce((n, m) => n + next[m.id], 0);
    if (used > boardNow.slots) {
      const smallest = benchHas(next, "stick").filter((m) => next[m.id] > (m.id === part.id ? 1 : 0)).sort((a, b) => a.mb - b.mb)[0];
      if (!smallest || smallest.mb >= part.mb) return { reason: `All ${boardNow.slots} memory slots are full.` };
      refund += soldBack(smallest, next[smallest.id], next[smallest.id] - 1);
      next[smallest.id] -= 1;
      if (!next[smallest.id]) delete next[smallest.id];
      notes.push(`replaces a ${smallest.name}`);
    }
    if (boardNow.memCap && benchHas(next, "stick").reduce((n, m) => n + m.mb * next[m.id], 0) > boardNow.memCap + 1e-9) return { reason: `The ${boardNow.name} takes ${memSize(boardNow.memCap)} at most.` };
    return { counts: next, refund, note: notes.join("; ") || null };
  }
  // Two of the same 1998 add-in could split the work over a ribbon cable.
  if (TWIN_ADDINS.includes(part.id) && (counts[part.id] || 0) === 1) {
    if (!boardNow || busMisfit(part, boardNow)) return { reason: "Needs a PCI slot." };
    return { counts: { ...counts, [part.id]: 2 }, refund: 0, note: "joins the first over a ribbon cable to split the work (Duet)" };
  }
  // A second matching card, on a board that can run two (Duet or CrossFlame).
  if (part.kind === "video" && (counts[part.id] || 0) === 1) {
    if (!part.multi) return { reason: "Already on the bench; this card can't pair with another." };
    const family = MULTI_FAMILY[part.multi];
    if (!boardNow?.multi?.includes(family)) return { reason: `The ${boardNow?.name || "board"} can't run two cards together (${family === "sli" ? "Duet" : "CrossFlame"}).` };
    const [psuPair] = benchHas(counts, "psu");
    const note = part.multi === "xdma" ? "pairs with the first over PCI Express (CrossFlame)" : `pairs with the first; it needs a ${part.multi === "nvlink" ? "Raster Link" : family === "sli" ? "Duet" : "CrossFlame"} bridge`;
    return { counts: { ...counts, [part.id]: 2 }, refund: 0, note: psuPair && benchStock({ ...counts, [part.id]: 2 }).draw > psuPair.supply ? `${note}; the supply is too small for both` : note };
  }
  if ((counts[part.id] || 0) > 0 && part.kind !== "stick") return { reason: "Already on the bench." };
  const [caseNow] = benchHas(counts, "case");
  const [psuNow] = benchHas(counts, "psu");
  const [cardNow] = benchHas(counts, "video");
  if (part.kind === "bridge") {
    const pair = cardNow && (counts[cardNow.id] || 0) >= 2 ? cardNow : null;
    if (!pair) return { reason: "Needs two matching cards on the bench." };
    if (pair.multi === "xdma") return { reason: `The ${pair.name} pair links over PCI Express; no bridge needed.` };
    if (!part.links.includes(pair.multi)) return { reason: `Doesn't fit the ${pair.name}.` };
    for (const x of benchHas(counts, "bridge")) takeOut(x, `replaces the ${x.name}`);
    next[part.id] = 1;
    return { counts: next, refund, note: notes.join("; ") || null };
  }
  if (part.kind === "cache") {
    if (part.slot === "aux" ? !boardNow?.auxSlot : !boardNow?.coast) return { reason: part.slot === "aux" ? "Needs the Orchard IIe's auxiliary slot." : "Needs a board with a COAST cache slot." };
    for (const x of benchHas(counts, "cache")) takeOut(x, `replaces the ${x.name}`);
    next[part.id] = 1;
    return { counts: next, refund, note: notes.join("; ") || null };
  }
  if (part.kind === "addin") {
    if (!boardNow) return { reason: "Needs a board to plug into." };
    const misfit = busMisfit(part, boardNow);
    if (misfit) return { reason: misfit };
    if (part.job === "raid" && !benchHas(counts, "drive").length) return { reason: "Needs a disk to run." };
    const others = benchHas(counts, "addin");
    if (others.length >= 2) takeOut(others[0], `replaces the ${others[0].name}`);
    next[part.id] = 1;
    return { counts: next, refund, note: notes.join("; ") || null };
  }
  if (part.kind === "monitor") {
    if (!boardNow) return { reason: "Needs a PC to plug into." };
    if (boardNow.ownScreen && !cardNow) return { reason: "This computer has its screen built in." };
    const [chipNow] = benchHas(counts, "cpu");
    const source = cardNow ? cardNow.ports : chipNow?.igpu ? boardNow.ports : boardNow.ownVideo ? boardNow.videoPorts : null;
    if (!source) return { reason: boardNow.builtin ? `The ${boardNow.name} has no video of its own; it needs a display card first.` : "Needs graphics to plug into." };
    if (!part.ports.some((p) => source.includes(p))) return { reason: `No ${part.ports.map((p) => PORT_NAMES[p]).join(" or ")} port on the ${cardNow ? cardNow.name : boardNow.ownVideo ? `${boardNow.name}'s video` : "board"}.` };
    for (const x of benchHas(counts, "monitor")) takeOut(x, `replaces the ${x.name}`);
    next[part.id] = 1;
    return { counts: next, refund, note: notes.join("; ") || null };
  }
  if (["video", "accel", "sound"].includes(part.kind)) {
    if (!boardNow) return { reason: "Needs a board to plug into." };
    const misfit = busMisfit(part, boardNow);
    if (misfit) return { reason: misfit };
    if (part.kind === "video" && caseNow && part.length > caseNow.maxGpu) return { reason: `At ${part.length} mm it's too long for the ${caseNow.name} (${caseNow.maxGpu} mm).` };
    if (part.kind === "video" && psuNow && !psuNow.plugs.includes(part.plug)) return { reason: `Needs a supply with ${PLUG_NAMES[part.plug]}.` };
    if (part.bus === "midi" && !benchHas(counts, "addin").some((x) => x.job === "midi")) return { reason: "Needs a MIDI card on the bench first (CARDS)." };
    for (const x of benchHas(counts, part.kind)) takeOut(x, `replaces the ${x.name}`);
    next[part.id] = 1;
    return { counts: next, refund, note: notes.join("; ") || null };
  }
  if (part.kind === "cooler") {
    if (!boardNow) return { reason: "Needs a board to mount on." };
    if (!part.sockets.includes(boardNow.socket)) return { reason: `It has no mounting kit for ${SOCKET_NAMES[boardNow.socket]}.` };
    if (caseNow && part.aio && !caseNow.radiators.includes(part.radiator)) return { reason: `The ${caseNow.name} has no ${part.radiator} mm radiator mount.` };
    if (caseNow && !part.aio && part.height > caseNow.maxCooler) return { reason: `At ${part.height} mm it's too tall for the ${caseNow.name} (${caseNow.maxCooler} mm).` };
    for (const x of benchHas(counts, "cooler")) takeOut(x, `replaces the ${x.name}`);
    next[part.id] = 1;
    return { counts: next, refund, note: notes.join("; ") || null };
  }
  if (["drive", "media", "net", "modem"].includes(part.kind)) {
    if (!boardNow) return { reason: "Needs a board to connect to." };
    // The Model I had no disk controller of its own: a floppy drive hung off
    // the Expansion Interface (1978), which held the controller.
    if (boardNow.id === "b-trs80" && part.kind === "media" && part.iface === "floppy" && !(counts["x-trsei"] > 0)) {
      return { reason: "Needs the Radio Shed Expansion Interface: the Model I's floppy controller lives in it." };
    }
    const misfit = portMisfit(part, boardNow);
    if (misfit) return { reason: misfit };
    for (const x of benchHas(counts, part.kind)) takeOut(x, `replaces the ${x.name}`);
    next[part.id] = 1;
    return { counts: next, refund, note: notes.join("; ") || null };
  }
  if (part.kind === "fpu") {
    if (!boardNow || boardNow.fpu !== part.fpu) return { reason: `Needs a board with ${withArticle(part.fpu)} socket.` };
    for (const x of benchHas(counts, "fpu")) takeOut(x, `replaces the ${x.name}`);
    next[part.id] = 1;
    return { counts: next, refund, note: notes.join("; ") || null };
  }
  if (part.kind === "psu") {
    if (boardNow?.builtin) return { reason: "This computer has its own supply." };
    const plugMisfit = boardNow ? psuMisfit(part, boardNow) : null;
    if (plugMisfit) return { reason: plugMisfit };
    if (caseNow && !supplyFits(caseNow.form, part.form)) return { reason: `The ${caseNow.name} takes ${caseNow.form === "sfx" ? "only a small SFX" : `an ${caseNow.form.toUpperCase()}`} supply.` };
    if (cardNow && !part.plugs.includes(cardNow.plug)) return { reason: `The ${cardNow.name} needs ${PLUG_NAMES[cardNow.plug]}.` };
    for (const x of benchHas(counts, "psu")) takeOut(x, `replaces the ${x.name}`);
    next[part.id] = 1;
    return { counts: next, refund, note: notes.join("; ") || null };
  }
  if (part.kind === "case") {
    if (boardNow?.builtin) return { reason: "This computer came in its own case." };
    if (boardNow && !part.boards.includes(boardNow.form)) return { reason: `The ${boardNow.name} is ${FORM_NAMES[boardNow.form]}; this case doesn't take it.` };
    if (psuNow && !supplyFits(part.form, psuNow.form)) return { reason: `This case takes ${part.form === "sfx" ? "only a small SFX" : `an ${part.form.toUpperCase()}`} supply.` };
    if (cardNow && cardNow.length > part.maxGpu) return { reason: `The ${cardNow.name} is too long for it (${part.maxGpu} mm).` };
    const [coolNow] = benchHas(counts, "cooler");
    if (coolNow?.aio && !part.radiators.includes(coolNow.radiator)) return { reason: `It has no ${coolNow.radiator} mm radiator mount for the ${coolNow.name}.` };
    if (coolNow && !coolNow.aio && coolNow.height > part.maxCooler) return { reason: `The ${coolNow.name} is too tall for it (${part.maxCooler} mm).` };
    for (const x of benchHas(counts, "case")) takeOut(x, `replaces the ${x.name}`);
    next[part.id] = 1;
    return { counts: next, refund, note: notes.join("; ") || null };
  }
  return { counts: { ...counts, [part.id]: (counts[part.id] || 0) + 1 }, refund: 0, note: null };
}

export const PORT_NAMES = { composite: "composite video", serial: "serial terminal", ttl: "TTL", vga: "VGA", dvi: "DVI", hdmi: "HDMI", dp: "DisplayPort" };
const PLUG_NAMES = { none: "no plug", molex: "a drive power plug", "6pin": "a 6-pin PCIe plug", "8pin": "an 8-pin PCIe plug", "12vhpwr": "the 16-pin 12VHPWR plug" };
export const FORM_NAMES = { xt: "XT", at: "AT", atx: "ATX", matx: "micro-ATX", itx: "mini-ITX", eatx: "E-ATX", btx: "BTX", own: "built in" };
// An ATX case takes an ATX or (with a bracket) an SFX supply; a small case
// only SFX; an AT case only AT.
const SUPPLY_FITS = { xt: ["xt"], at: ["at"], atx: ["atx", "sfx"], sfx: ["sfx"] };
function supplyFits(caseForm, psuForm) {
  return (SUPPLY_FITS[caseForm] || [caseForm]).includes(psuForm);
}
const BUS_NAMES = { lpt: "printer port", serial: "serial port", midi: "MIDI", mac: "Macintosh serial port", s100: "S-100", nubus: "NuBus", mca: "Micro Channel", apple: "Orchard II", trs80: "Model I expansion", isa8: "8-bit ISA", isa16: "16-bit ISA", vlb: "VL-Bus", pci: "PCI", agp: "AGP", pcie: "PCI Express" };

const MAIN_NAMES = { at: "AT power plugs", atx20: "a 20-pin ATX plug", atx24: "a 24-pin ATX plug" };
const CPU_PLUG_NAMES = { p4: "a 4-pin 12 V CPU plug", eps8: "an 8-pin EPS CPU plug" };

// Whether a supply has the plugs a board needs.
function psuMisfit(psu, board) {
  if (!board) return null;
  if (board.builtin) return "This computer has its own supply.";
  const mainOk = board.mainPlug === psu.mainPlug || (board.mainPlug === "atx20" && psu.mainPlug === "atx24");
  if (!mainOk) return `The board needs ${MAIN_NAMES[board.mainPlug]}; this supply has ${MAIN_NAMES[psu.mainPlug]}.`;
  if (board.cpuPlug && !(psu.cpuPlugs || []).includes(board.cpuPlug)) return `The board needs ${CPU_PLUG_NAMES[board.cpuPlug]}, which this supply doesn't have.`;
  return null;
}

// Whether a drive, removable drive, network card or modem can connect.
// Before IDE ports were on boards, an IDE drive used a paddle card in a
// 16-bit ISA slot; MFM drives always used a controller card.
function portMisfit(part, board) {
  const buses = board.buses || [];
  // The VICModem plugs into a Commodious user port; other modems sit on any serial port.
  if (part.kind === "modem") return part.port === "cbm" && !board.iec ? "Needs a Commodious user port." : null;
  if (part.kind === "net") return busMisfit(part, board);
  const iface = part.iface;
  if (iface === "floppy" || iface === "lpt") return null;
  // Tape decks: Commodious and Atomari computers took only their own; a plain
  // cassette recorder fits any computer with an audio cassette port.
  if (iface === "tape-cbm") return board.tape === "cbm" ? null : "Needs a Commodious cassette port.";
  if (iface === "tape-atari") return board.tape === "atari" ? null : "Needs an Atomari SIO port.";
  if (iface === "tape") return board.tape === "audio" || board.tape === "trs" ? null : board.tape ? "This computer takes only its own maker's tape deck." : "This computer has no cassette port.";
  // Disk drives on the Commodious serial bus or the Atomari SIO port, and USB keys.
  if (iface === "iec") return board.iec ? null : "Needs a Commodious serial bus (VIC-20, 64 or 128).";
  if (iface === "sio") return board.tape === "atari" ? null : "Needs an Atomari SIO port.";
  if (iface === "usb") return board.usb ? null : "Needs a USB port.";
  if (iface === "pcie") return busMisfit(part, board);
  if (iface === "mfm") return buses.includes("isa8") || buses.includes("isa16") ? null : "Needs an ISA slot for its controller card.";
  if (iface === "isa") return buses.includes("isa16") ? null : "Needs a 16-bit ISA slot.";
  if (iface === "ide") return board.ide > 0 || buses.includes("isa16") ? null : "This board has no IDE port.";
  if (iface === "sata") return board.sata > 0 ? null : "This board has no SATA port.";
  if (iface === "nvme") return board.m2 > 0 ? null : "This board has no M.2 slot.";
  return null;
}

const SATA_MBS = [0, 150, 300, 600];
const NVME_MBS = { 2: 800, 3: 3500, 4: 7500, 5: 14000 };
// What a drive actually gives on this board, in MB/s, and how it's linked.
export function driveLink(d, board) {
  if (!d || !board) return { mbs: 0, text: "" };
  if (d.iface === "mfm") return { mbs: d.mbs, text: "MFM" };
  if (d.iface === "ide") {
    const port = board.ide > 0 ? board.ide : 3;
    return { mbs: Math.min(d.mbs, port, d.link || port), text: board.ide > 0 ? `IDE at ${Math.min(port, d.link)} MB/s` : "IDE on a paddle card" };
  }
  if (d.iface === "sata") {
    const gen = Math.min(d.link, board.sata);
    return { mbs: Math.min(d.mbs, SATA_MBS[gen] || 0), text: `SATA ${[0, 1.5, 3, 6][gen]} Gbit/s` };
  }
  if (d.iface === "pcie") {
    const g = Math.min(d.link, board.pcie || 0);
    return { mbs: Math.min(d.mbs, NVME_MBS[g] || 0), text: `on a PCIe ${g}.0 card` };
  }
  const gen = Math.min(d.link, board.m2);
  return { mbs: Math.min(d.mbs, NVME_MBS[gen] || 0), text: `NVMe on PCIe ${gen}.0` };
}

// A drive of its day, in MB/s, by year: what the PC's CPU expects.
function driveExpected(year) {
  const pts = [[1977, 0.05], [1980, 0.3], [1984, 0.6], [1990, 2], [1995, 8], [2000, 35], [2005, 70], [2010, 150], [2015, 500], [2020, 3500], [2024, 7000]];
  if (year <= pts[0][0]) return pts[0][1];
  for (let i = 0; i < pts.length - 1; i++) {
    const [y0, v0] = pts[i];
    const [y1, v1] = pts[i + 1];
    if (year <= y1) return Math.exp(Math.log(v0) + ((year - y0) / (y1 - y0)) * (Math.log(v1) - Math.log(v0)));
  }
  return pts[pts.length - 1][1];
}

// Whether a card fits a board's slots. AGP is keyed: old 3.3 V cards don't
// fit a 1.5 V-only slot and 1.5 V cards don't fit a 3.3 V one; universal
// cards fit both.
function busMisfit(part, board) {
  if (!board) return "Needs a board.";
  if (part.bus === "lpt") return board.builtin && !(board.buses || []).some((b) => b.startsWith("isa")) ? "This computer has no printer port." : null;
  // A serial box (a speech synthesizer) fits any computer, as modems do.
  if (part.bus === "serial") return null;
  // A MIDI synthesizer box plugs into a MIDI card in an ISA slot.
  if (part.bus === "midi") return (board.buses || []).some((b) => b.startsWith("isa")) ? null : "Needs an ISA slot for a MIDI card.";
  if (!(board.buses || []).length) return "This computer has no slot for it.";
  if (part.bus === "agp") {
    const slot = (board.buses || []).find((b) => b.startsWith("agp"));
    if (!slot) return "Needs a board with an AGP slot.";
    if (part.agpKey !== "universal" && slot !== `agp-${part.agpKey}`) return `This ${part.agpKey} V AGP card is keyed for the other AGP slot.`;
    return null;
  }
  if (part.bus === "isa8" && (board.buses || []).includes("isa16")) return null;
  if (!(board.buses || []).includes(part.bus)) return `Needs ${/^[8AEIOU]/i.test(BUS_NAMES[part.bus] || "") ? "an" : "a"} ${BUS_NAMES[part.bus]} slot.`;
  return null;
}

// The bench's PC: CPU speed, held back when memory is short or slow, and a
// little faster with fast memory, or with an unlocked CPU on a board that
// overclocks.
export function benchStock(counts, opts = {}) {
  const c = counts || {};
  const wantOc = opts.oc !== false;
  const [board] = benchHas(c, "board");
  const [chip] = benchHas(c, "cpu");
  const sticks = benchHas(c, "stick");
  const ramMb = sticks.reduce((n, m) => n + m.mb * c[m.id], 0);
  const stickCount = sticks.reduce((n, m) => n + c[m.id], 0);
  const need = chip?.ramMb || 0;
  const memory = !chip ? 0 : ramMb <= 0 ? 0 : Math.min(1, ramMb / need);
  const fits = chip && board && !cpuFitsBoard(chip, board);
  // Memory runs at the slowest of the sticks, the board's limit and, on a
  // board that holds memory to rated speed, the CPU's rating.
  const rated = chip?.memSpeed?.[board?.mem] || board?.memMax || 0;
  const stickSpeed = sticks.length ? Math.min(...sticks.map((m) => m.speed || 0)) : 0;
  let memSpeed = 0;
  let speedFactor = 1;
  if (rated > 0 && stickSpeed > 0) {
    memSpeed = Math.min(stickSpeed, board?.memMax || stickSpeed, board?.memLock ? rated : Infinity);
    speedFactor = 0.85 + 0.15 * Math.min(1.25, memSpeed / rated);
  }
  // Heat: chips past the 386 need a cooler. Overclocking adds a third more
  // heat; if the cooler can't take it the CPU stays at stock speed, and if it
  // can't take even stock heat the CPU slows down.
  const [coolerNow] = benchHas(c, "cooler");
  const mounted = coolerNow && board && coolerNow.sockets.includes(board.socket) ? coolerNow : null;
  const heatStock = chip?.watts || 0;
  // A case moves more or less air than open air; that scales the cooler.
  const [caseHere] = benchHas(c, "case");
  // A whole computer (Power Macintosh 6100, iMac) came with its own heat sink
  // and fan, and no CPU cooler on sale fits its board: it cools its own CPU.
  // Without this the 9 W PowerPC 601 and 6 W G3 ran at half speed forever
  // under "add a CPU cooler that fits" (audit Dec 4, 2026).
  const ownCooling = !!board?.builtin && fits;
  const coolCap = mounted ? Math.max(Math.round(mounted.cap * (caseHere?.airflow || 1)), ownCooling ? heatStock : 0) : heatStock <= 5 || ownCooling ? heatStock : 0;
  const canOc = fits && board.oc && chip.unlocked;
  const ocOn = canOc && wantOc && coolCap >= heatStock * 1.35;
  const thermal = !fits || heatStock <= 0 ? 1 : coolCap >= heatStock ? 1 : coolCap <= 0 ? 0.5 : Math.max(0.5, coolCap / heatStock);
  const overclock = ocOn ? 1.1 : 1;
  const [fpuChip] = benchHas(c, "fpu");
  const math = fits && fpuChip && chip.noFpu && board.fpu === fpuChip.fpu ? 1.15 : 1;
  const cpuPerf = fits ? chip.perf * memory * speedFactor * overclock * math * thermal : 0;
  // Graphics: the card (plus a 3D add-in beside it), at the slowest PCI
  // Express generation of card, slot and CPU (3% for each step down), or the
  // computer's own video, or a CPU's on-chip graphics.
  const [card] = benchHas(c, "video");
  const [addIn] = benchHas(c, "accel");
  const [psuNow] = benchHas(c, "psu");
  const [caseNow] = benchHas(c, "case");
  const [snd] = benchHas(c, "sound");
  let gfx = 0;
  let link = 0;
  let unplugged = false;
  const twoCards = !!card && (c[card.id] || 0) >= 2 && !!board?.multi?.includes(MULTI_FAMILY[card.multi]);
  let linked = false;
  if (card && board && !busMisfit(card, board)) {
    if (psuNow && !psuNow.plugs.includes(card.plug)) unplugged = true;
    else {
      gfx = card.gfx;
      if (card.bus === "pcie") {
        link = Math.min(card.pcie, board.pcie || card.pcie, chip?.pcie || board.pcie || card.pcie);
        gfx *= 1 - 0.03 * Math.max(0, card.pcie - link);
      }
      // Two matching cards share the work once linked: about 70% more in the
      // early years, falling to 50% as support faded.
      if (twoCards) {
        const [br] = benchHas(c, "bridge");
        linked = card.multi === "xdma" || (!!br && br.links.includes(card.multi));
        if (linked) gfx *= 1 + (card.year < 2010 ? 0.7 : card.year < 2016 ? 0.6 : 0.5) * (card.id === "v-1080" && br?.id === "br-sli" ? 0.7 : 1);
      }
      if (addIn && !busMisfit(addIn, board)) gfx += addIn.gfx * ((c[addIn.id] || 0) >= 2 ? 1.8 : 1);
    }
  } else if (board?.ownVideo) gfx = cpuPerf;
  else if (chip?.igpu) gfx = cpuPerf * 0.15;
  // The PC is as fast as its CPU, held back by weak graphics: a card faster
  // than the CPU can feed is partly idle.
  // A monitor shows only so much; with none of its own the PC uses an old
  // borrowed screen (90%). A computer with its own video plugs into the
  // family TV at no loss; a display of its own adds a little (its bonus).
  const [screen] = benchHas(c, "monitor");
  const useCard = !!card && gfx > 0 && !!board && !busMisfit(card, board);
  const source = useCard ? card.ports : chip?.igpu ? board?.ports || [] : board?.ownVideo ? board.videoPorts : [];
  const screenOn = !!screen && screen.ports.some((p) => source.includes(p));
  const ownScreen = !!board?.ownScreen || (!!board?.ownVideo && !useCard);
  const shownGfx = ownScreen || gfx <= 0 ? gfx : screenOn ? Math.min(gfx, screen.cap) : gfx * 0.9;
  const screenCapped = screenOn && gfx > screen.cap;
  gfx = shownGfx;
  const pcPerf = cpuPerf * 0.6 + Math.min(gfx, cpuPerf) * 0.4;
  let bottleneck = null;
  if (cpuPerf > 0 && gfx < cpuPerf * 0.9) bottleneck = "graphics";
  else if (cpuPerf > 0 && gfx > cpuPerf * 1.3) bottleneck = "cpu";
  // Power: the supply has to cover the CPU, card and the rest (20 W).
  const draw = 20 + (chip?.watts || 0) + (unplugged ? 0 : (card?.watts || 0) * (card && (c[card.id] || 0) >= 2 ? 2 : 1)) + (addIn?.watts || 0) + (snd?.watts || 0) + (fpuChip?.watts || 0)
    + benchHas(c, "drive").reduce((n, x) => n + x.watts, 0) + benchHas(c, "media").reduce((n, x) => n + x.watts, 0) + benchHas(c, "addin").reduce((n, x) => n + x.watts, 0)
    + (coolerNow?.watts || 0) + (chip && board?.oc && chip.unlocked && wantOc ? chip.watts * 0.35 : 0);
  // A whole computer's own supply: the real watts where known (the Inland PC's
  // 63.5 W famously ran short with a hard disk), otherwise enough.
  const supply = board?.builtin ? (board.builtinWatts > 0 ? board.builtinWatts : Math.max(draw, 1)) : psuNow && !psuMisfit(psuNow, board) ? psuNow.supply : 0;
  const power = !board ? 0 : supply <= 0 ? 0 : Math.min(1, supply / draw);
  const sndOk = snd && board && !busMisfit(snd, board) && (snd.bus !== "midi" || benchHas(c, "addin").some((x) => x.job === "midi"));
  const soundBonus = 1 + Math.max(sndOk ? snd.bonus : 0, board?.onboardSound || 0);
  // Storage: a slow disk, or none, holds the PC back a little; removable
  // drives, a network card and a modem each add a little.
  const [disk] = benchHas(c, "drive");
  const [removable] = benchHas(c, "media");
  const [nic] = benchHas(c, "net");
  const [mdm] = benchHas(c, "modem");
  const diskLink = disk && board && !portMisfit(disk, board) ? driveLink(disk, board) : { mbs: 0, text: "" };
  const expected = driveExpected(chip?.year || 1977);
  const diskFactor = diskLink.mbs > 0 ? 0.9 + 0.1 * Math.min(1.2, diskLink.mbs / expected) : board?.builtin && (chip?.year || 0) < 1980 ? 1 : 0.9;
  const extras = (removable && board && !portMisfit(removable, board) ? 1 + removable.bonus : 1)
    * (nic && board && !portMisfit(nic, board) ? 1 + nic.bonus : 1)
    * (mdm ? 1 + mdm.bonus : 1)
    * (ownScreen && screenOn ? 1 + (screen.bonus || 0) : 1)
    * benchHas(c, "cache").reduce((n, x) => n * ((x.slot === "aux" ? board?.auxSlot : board?.coast) ? 1 + x.bonus : 1), 1)
    * (mounted?.bonus ? 1 + mounted.bonus : 1)
    * benchHas(c, "addin").reduce((n, x) => n * (board && !busMisfit(x, board) ? 1 + x.bonus : 1), 1);
  const caseBonus = caseNow && board && caseNow.boards.includes(board.form) ? 1.05 : 1;
  const perf = pcPerf * power * soundBonus * caseBonus * diskFactor * extras;
  return {
    board: board || null, cpu: chip || null, ramMb, needMb: need, sticks: stickCount, memory, memSpeed, rated, speedFactor, overclock, math,
    cpuPerf, gfx, link, unplugged, bottleneck, monitor: screen || null, screenOn, screenCapped, ownScreen, twoCards, linked, cardPair: !!card && (c[card.id] || 0) >= 2, draw, supply, power, sound: snd || null, case: caseNow || null, card: card || null,
    cooler: mounted, heat: heatStock * (ocOn ? 1.35 : 1), coolCap, canOc, ocOn, ocBlocked: canOc && wantOc && !ocOn, thermal,
    drive: disk || null, driveMbs: diskLink.mbs, driveText: diskLink.text, diskExpected: expected, media: removable || null, net: nic || null, modem: mdm || null,
    perf, perSecond: perf * BENCH_RD,
  };
}

// The ways to put a faster CPU on the bench right now: the CPU, a board for
// its socket if the bench doesn't have one, and the memory it wants. Each plan
// lists the parts in buying order, with the total cost after sell-backs.
export function benchPlans(state) {
  const open = openParts(state);
  const counts = { ...countsOf(state, "bench") };
  const now = benchStock(counts);
  const benchParts = (kind) => PARTS.filter((p) => p.kind === kind && p.fits.includes("bench") && open.has(p.id));
  const plans = [];
  // Build on c: add each part, then a supply (and case) that fit and cover
  // the draw. Returns the finished plan or null.
  const finish = (c0, first, label) => {
    let c = { ...c0 };
    let cost = 0;
    const steps = [];
    const add = (part) => {
      const fit = fitBench(c, part);
      if (fit.reason) return false;
      cost += partCost(part, c[part.id] || 0) - fit.refund;
      c = fit.counts;
      steps.push(part.id);
      return true;
    };
    for (const part of first) if (!(c[part.id] > 0) && !add(part)) return null;
    const [board] = benchHas(c, "board");
    if (!board) return null;
    const sticks = benchParts("stick").filter((m) => stickOnBoard(m, board)).sort((a, b) => (b.speed || 0) - (a.speed || 0) || b.mb - a.mb);
    for (let i = 0; i < 8 && benchStock(c).memory < 0.999 && sticks.length; i++) {
      const fits = sticks.find((m) => !fitBench(c, m).reason);
      if (!fits || !add(fits)) break;
    }
    {
      const st = benchStock(c);
      if (st.cpu && (st.thermal < 0.999 || (st.canOc && !st.ocOn))) {
        const k = benchParts("cooler").filter((x) => !fitBench(c, x).reason && x.cap >= st.cpu.watts * (st.canOc ? 1.35 : 1)).sort((a, b) => a.cost - b.cost)[0]
          || benchParts("cooler").filter((x) => !fitBench(c, x).reason && x.cap >= st.cpu.watts).sort((a, b) => a.cost - b.cost)[0];
        if (k) add(k);
      }
    }
    if (!board.builtin) {
      const st = benchStock(c);
      if (st.power < 0.999 || st.unplugged || !st.supply) {
        const [card] = benchHas(c, "video");
        const psu = benchParts("psu").filter((p) => !psuMisfit(p, board) && p.supply >= st.draw + (st.unplugged ? card.watts : 0) && (!card || p.plugs.includes(card.plug)))
          .sort((a, b) => a.cost - b.cost)[0];
        if (psu) add(psu);
      }
      if (!benchHas(c, "case").length) {
        const [card] = benchHas(c, "video");
        const box = benchParts("case").filter((k) => !fitBench(c, k).reason && (!card || card.length <= k.maxGpu)).sort((a, b) => a.cost - b.cost)[0];
        if (box) add(box);
      }
    }
    {
      const st = benchStock(c);
      if (st.gfx > 0 && !st.ownScreen && (!st.screenOn || st.screenCapped)) {
        const fits = benchParts("monitor").filter((m) => !fitBench(c, m).reason && m.cap > (st.screenOn ? st.monitor.cap : 0));
        const want = st.screenCapped || !st.screenOn ? (st.card?.gfx || st.gfx / 0.9) : 0;
        const pick = fits.filter((m) => m.cap >= want).sort((a, b) => a.cost - b.cost)[0] || fits.sort((a, b) => b.cap - a.cap)[0];
        if (pick) add(pick);
      }
    }
    const after = benchStock(c);
    if (after.perf <= now.perf) return null;
    return { label, steps, cost, perf: after.perf, perSecond: after.perSecond };
  };
  for (const chip of benchParts("cpu")) {
    if (chip.perf <= (now.cpu?.perf || 0)) continue;
    const boards = now.board && !cpuFitsBoard(chip, now.board) ? [now.board] : benchParts("board").filter((p) => !cpuFitsBoard(chip, p));
    for (const board of boards) {
      const plan = finish(counts, [board, chip], chip.name);
      if (plan) plans.push({ ...plan, cpu: chip, board });
    }
  }
  if (now.board && now.cpu) {
    for (const card of benchParts("video")) {
      if (card.gfx <= (now.card?.gfx || 0) || busMisfit(card, now.board)) continue;
      const box = benchHas(counts, "case")[0];
      let c = counts;
      if (box && card.length > box.maxGpu) {
        const bigger = benchParts("case").filter((k) => k.maxGpu >= card.length && k.boards.includes(now.board.form)).sort((a, b) => a.cost - b.cost)[0];
        if (!bigger) continue;
        const fit = fitBench(c, bigger);
        if (fit.reason) continue;
        c = fit.counts;
      }
      // A new card may need a supply with its plug first.
      const [psuNow] = benchHas(c, "psu");
      const first = [];
      if (psuNow && !psuNow.plugs.includes(card.plug)) {
        const psu = benchParts("psu").filter((p) => !psuMisfit(p, now.board) && p.plugs.includes(card.plug)).sort((a, b) => a.cost - b.cost)[0];
        if (!psu) continue;
        first.push(psu);
      }
      first.push(card);
      const plan = finish(c, first, card.name);
      if (plan) plans.push({ ...plan, card });
    }
    // Duet or CrossFlame: a second matching card and the bridge it needs, on
    // a board that runs two.
    const card = now.card;
    if (card?.multi && (counts[card.id] || 0) === 1 && now.board.multi?.includes(MULTI_FAMILY[card.multi])) {
      const pair = fitBench(counts, card);
      if (!pair.reason) {
        let c = pair.counts;
        let extra = partCost(card, 1);
        if (card.multi !== "xdma" && !benchStock(c).linked) {
          const bridges = benchParts("bridge").filter((b) => b.links.includes(card.multi) && !fitBench(c, b).reason);
          // The best link: the HB bridge for a 1080, otherwise the cheapest.
          const pick = bridges.sort((a, b) => benchStock({ ...c, [b.id]: 1 }).gfx - benchStock({ ...c, [a.id]: 1 }).gfx || a.cost - b.cost)[0];
          if (pick) {
            const fit = fitBench(c, pick);
            extra += partCost(pick, 0) - fit.refund;
            c = fit.counts;
          }
        }
        if (benchStock(c).linked) {
          const plan = finish(c, [], `${card.name} pair`);
          if (plan) plans.push({ ...plan, cost: plan.cost + extra, steps: [card.id, ...benchHas(c, "bridge").map((b) => b.id), ...plan.steps], pair: true });
        }
      }
    }
    for (const kind of ["sound", "fpu", "accel", "drive", "media", "net", "modem", "cooler", "monitor", "addin", "cache"]) {
      for (const part of benchParts(kind)) {
        if (benchHas(counts, kind).some((x) => x.id === part.id)) continue;
        const plan = finish(counts, [part], part.name);
        if (plan) plans.push(plan);
      }
    }
  }
  return plans.sort((a, b) => b.perf - a.perf || a.cost - b.cost);
}

export function benchLimit(counts, opts) {
  const b = benchStock(counts, opts);
  if (!b.board) return "Add a board";
  if (!b.cpu) return "Add a CPU";
  if (!b.board.builtin && !b.supply) return "Add a power supply";
  if (b.power < 0.999) return "Power limited";
  if (b.thermal < 0.999) return "Overheating";
  if (b.memory < 0.999) return "Needs more memory";
  if (b.unplugged) return "Card not plugged in";
  if (b.screenCapped) return "Monitor limited";
  if (b.bottleneck === "graphics") return "Bottleneck: graphics";
  if (b.bottleneck === "cpu") return "Bottleneck: CPU";
  return "Running full";
}


// What to do about "the CPU wants more memory than the bench has", said the
// way its era said it and never asking for what can't be done. The board's
// slots are counted, so a full board is told to swap a bigger bank in (or,
// when no bigger one is open yet, which one comes next and why it's locked),
// and a board that can't hold what the CPU wants is told so and pointed at a
// board that can. Returns null when memory is enough. { alert, hint, hard }:
// alert is the ROOM STATUS line, hint the "Next:" line, hard is true when no
// memory purchase on this board will ever be enough.
// 4 banks of 256 KB chips are 1,024 KB; the part table counts 0.256 MB each,
// so a total near a quarter-megabyte step reads as that step (1 MB, not 1.02).
const memTotal = (mb) => {
  const near = Math.round(mb * 4) / 4;
  return mb >= 1 && Math.abs(mb - near) / near < 0.03 ? memSize(near) : memSize(mb);
};
const aPart = (name) => (/^\d/.test(name) ? name : `${/^[AEIOU]/i.test(name) ? "an" : "a"} ${name}`);
// Memory made for one board only (the Deskpro 386's 32-bit boards, the A310's
// 4 MB upgrade, the A1200's Fast RAM card) is in that board's pool alone.
const stickOnBoard = (m, board) => m.mem === board.mem && (!m.only || m.only.includes(board.id));
// The most memory a board can ever hold: its slots filled with its biggest
// stick, and never more than the real limit it was sold with (memCap).
const boardMemCap = (board, sticks) => Math.min(board.memCap || Infinity, board.slots * sticks.filter((m) => stickOnBoard(m, board)).reduce((n, m) => Math.max(n, m.mb), 0));
export function benchMemoryFix(state, counts, b) {
  const board = b?.board;
  const chip = b?.cpu;
  if (!board || !chip || !(b.ramMb < b.needMb - 1e-9)) return null;
  const benchOf = (kind) => PARTS.filter((p) => p.kind === kind && p.fits.includes("bench"));
  const c = counts || {};
  const sticks = benchOf("stick");
  const all = sticks.filter((m) => stickOnBoard(m, board));
  const open = all.filter((m) => partOpen(state, m) && !partRetired(state, m));
  const installed = benchHas(c, "stick").flatMap((m) => Array(c[m.id]).fill(m)).sort((x, y) => x.mb - y.mb);
  const slots = board.slots;
  const free = slots - installed.length;
  const need = b.needMb;
  const ramOf = (cs) => benchHas(cs, "stick").reduce((n, m) => n + m.mb * cs[m.id], 0);
  // Buy what each step offers, biggest gain first, as far as the board lets
  // the sticks go (slots, one-of-a-kind boards, the real memory limit).
  // `first` is the step to tell the player: the smallest single part that is
  // enough, or else the biggest that fits.
  const plan = (list) => {
    let cur = c;
    let first = null;
    for (let i = 0; i < slots + 3; i++) {
      const have = ramOf(cur);
      if (have >= need - 1e-9) return { ok: true, first };
      const steps = list.map((m) => ({ m, fit: fitBench(cur, m) })).filter((x) => !x.fit.reason).map((x) => ({ ...x, ram: ramOf(x.fit.counts) })).filter((x) => x.ram > have + 1e-9);
      if (!steps.length) return { ok: false, first };
      const enough = steps.filter((x) => x.ram >= need - 1e-9).sort((x, y) => x.m.mb - y.m.mb || x.m.cost - y.m.cost)[0];
      const step = enough || steps.sort((x, y) => y.ram - x.ram || x.m.cost - y.m.cost)[0];
      if (!first) first = { part: step.m, counts: cur, next: step.fit.counts };
      cur = step.fit.counts;
    }
    return { ok: ramOf(cur) >= need - 1e-9, first };
  };
  const wants = `the ${chip.name} wants ${memTotal(need)}`;
  const mine = plan(open);
  let fix;
  if (mine.ok && mine.first) {
    const { part: pick, counts: before, next } = mine.first;
    const gone = benchHas(before, "stick").find((m) => (next[m.id] || 0) < before[m.id]);
    if (free > 0 || !gone) {
      fix = { text: `add ${aPart(pick.name)}`, hint: `add ${aPart(pick.name)}; ${wants}` };
    } else {
      fix = { text: `all ${slots} slots are full; swap the ${gone.name} for ${aPart(pick.name)}`, hint: `swap the ${gone.name} for ${aPart(pick.name)}; every slot is full and ${wants}` };
    }
  } else if (plan(all).ok) {
    const later = all.filter((m) => !open.includes(m)).sort((x, y) => x.year - y.year || x.mb - y.mb);
    const pick = later.find((m) => plan([...open, m]).ok) || later[0];
    const when = playerYear(state) < pick.year ? `arrives in ${pick.year}` : "needs research in TECH";
    const best1 = open.slice().sort((x, y) => y.mb - x.mb || x.cost - y.cost)[0];
    const now = best1 ? `${best1.name} is the most you can buy yet` : (installed.length ? "nothing bigger is open yet" : "no memory for these slots is open yet");
    fix = { text: `${now}; the ${pick.name} ${when}`, hint: `${now}; the ${pick.name} ${when}, and ${wants}` };
  } else {
    const fits = (x) => x.fits.includes("bench") && !cpuFitsBoard(chip, x) && boardMemCap(x, sticks) >= need - 1e-9;
    const better = benchOf("board").filter(fits).sort((x, y) => Number(partOpen(state, y)) - Number(partOpen(state, x)) || x.year - y.year || x.cost - y.cost)[0];
    const limit = `the ${board.name} holds ${memTotal(boardMemCap(board, sticks))} at most and ${wants}`;
    if (better) {
      const lock = partOpen(state, better) ? "" : ` (${playerYear(state) < better.year ? `arrives in ${better.year}` : "needs research in TECH"})`;
      return { hard: true, alert: `Memory limited: ${limit}; a ${better.name}${lock} holds enough`, hint: `${limit}; move to the ${better.name}${lock}` };
    }
    return { hard: true, alert: `Memory limited: ${limit}; no board for this CPU holds more`, hint: `${limit}; no board for this CPU holds more, so this is as fast as it gets` };
  }
  return { hard: false, alert: `Memory short: ${fix.text}`, hint: fix.hint };
}

export function benchHint(state) {
  const b = benchStock(countsOf(state, "bench"), { oc: state?.benchOc !== false });
  if (!b.board) return "Next: a motherboard, then a CPU for its socket, memory for its slots and a power supply.";
  if (!b.cpu) return `Next: a CPU for the ${SOCKET_NAMES[b.board.socket]} socket.`;
  if (!b.board.builtin && !b.supply) return `Next: ${PSU_FORM_NAMES[b.board.form] || "a"} power supply; the PC draws about ${Math.round(b.draw)} W.`;
  if (b.power < 0.999) {
    return b.board.builtin
      ? `The ${b.board.name}'s own ${b.supply} W supply can't run ${Math.round(b.draw)} W of parts; take a card or disk out, or move to a board with a supply of its own.`
      : `Next: a bigger supply; the PC draws ${Math.round(b.draw)} W from a ${b.supply} W supply.`;
  }
  if (b.memory < 0.999) {
    const fix = benchMemoryFix(state, countsOf(state, "bench"), b);
    return fix ? `Next: ${fix.hint}.` : `Next: more ${MEM_NAMES[b.board.mem]} memory; the ${b.cpu.name} wants ${memSize(b.needMb)}.`;
  }
  if (b.unplugged) return `Next: a supply with the plug the ${b.card.name} needs.`;
  if (b.thermal < 0.999) return `Next: a cooler for ${SOCKET_NAMES[b.board.socket]} that moves ${Math.round(b.cpu.watts)} W; the CPU is slowing down from heat.`;
  if (b.ocBlocked) return `Overclock is off: the cooler moves ${b.coolCap} W and an overclocked ${b.cpu.name} makes ${Math.round(b.cpu.watts * 1.35)} W.`;
  if (b.cardPair && !b.twoCards) return `Next: a board that runs two cards; the ${b.board.name} uses only one ${b.card.name}.`;
  if (b.twoCards && !b.linked) return `Next: a ${b.card.multi === "nvlink" ? "Raster Link" : MULTI_FAMILY[b.card.multi] === "sli" ? "Duet" : "CrossFlame"} bridge to link the two ${b.card.name} cards.`;
  if (b.monitor && !b.screenOn && !b.ownScreen) return `Next: a monitor with a port the graphics has; the ${b.monitor.name} doesn't plug in.`;
  if (b.screenCapped) return `Next: a better monitor; the ${b.monitor.name} can't show all the ${b.card?.name || "graphics"} draws.`;
  if (!b.monitor && !b.ownScreen && b.gfx > 0) return "Next: a monitor of your own; a borrowed old screen shows 90% of the graphics.";
  if (!b.card && !b.board.ownVideo && !b.cpu.igpu) return `Next: a display card; the ${b.board.name} has no video of its own.`;
  if (b.bottleneck === "graphics") return "Bottleneck: the graphics. A faster card lets the CPU do more.";
  if (b.bottleneck === "cpu") return "Bottleneck: the CPU. The card waits on it; a faster CPU uses more of it.";
  return "Next: newer parts as you reach their years and research them.";
}

// What came with a whole computer, for the bench tab that would otherwise
// sell it: "Included with this board" rows, greyed (the Orchard II's own
// supply on POWER, its video on GRAPHICS). null when the board has none.
const INCLUDED_TAB = { video: "video", monitor: "screen", sound: "sound", psu: "psu", case: "case" };
export function benchIncluded(board, tabId) {
  const key = INCLUDED_TAB[tabId];
  return (key && board?.included?.[key]) || null;
}

// A bench tab with nothing in it yet for the company's year (or nothing at
// all) says COMING SOON, greyed, with how many parts later eras bring.
export function benchTabSoon(reached, later) {
  if (reached > 0) return null;
  return later > 0 ? `COMING SOON: ${later} ${later === 1 ? "part comes" : "parts come"} with later eras.` : "COMING SOON";
}

// The order of a bench tab: every part the company's year has reached,
// listed strictly oldest to newest, then cheapest first (docs/game-rules.md,
// timeline integrity; Andrew, Dec 6, 2026: hardware lists were out of year
// order, so the player had to go past 1980s and 1990s hardware to reach
// 1970s hardware). The old "newest 6, SHOW N OLDER" collapse hid exactly
// those older parts, so it is gone. Parts that fit the PC carry a FITS
// CURRENT BUILD badge instead of jumping the queue (same Dec 6 rule).
export function benchListOrder(reached) {
  const parts = reached.slice().sort((a, b) => a.year - b.year || a.cost - b.cost || a.name.localeCompare(b.name));
  return { parts, hiddenOld: 0 };
}

// What buying a bench part takes off the bench: every part whose count drops
// (replaced, or no longer fitting), with the half-price money back. Nothing
// is kept as a spare: what comes out is sold back (SELL_BACK) at once. Used
// for the swap line on each part and the install toast, so the player sees
// where a replaced drive or board goes (tester, Dec 9, 2026).
export function benchSwapOut(counts, partId) {
  const fit = fitPart(counts || {}, "bench", partId);
  if (fit.reason) return { out: [], refund: 0 };
  const out = [];
  for (const p of PARTS) {
    const before = counts?.[p.id] || 0;
    const after = fit.counts[p.id] || 0;
    if (p.id !== partId && after < before) out.push({ part: p, n: before - after });
  }
  return { out, refund: fit.refund };
}

// "Drive:" in the bench's build summary. Before 1980 the only drives are
// removable (a floppy drive is a "media" part, not a "drive"), so a 1977 PC
// with its Shoegart SA-400 on the bench read "Drive: none" (tester, Dec 9,
// 2026). The hard disk comes first when there is one; the removable drive
// is named either way.
export function benchDriveText(row) {
  if (!row?.board) return "";
  const disk = row.drive ? `${row.drive.name}, ${row.driveText}, ${Number((row.driveMbs || 0).toFixed(1))} MB/s` : "";
  const removable = row.media ? `${row.media.name} (removable)` : "";
  return [disk, removable].filter(Boolean).join(" + ") || "none";
}

// The buy button of a part that won't go in this build says so instead of a
// price, so a fit problem never looks like a money problem.
export function misfitLabel(part, reason) {
  if (!reason) return null;
  if (part.kind === "cpu" && /^Needs a board with/.test(reason)) {
    const name = SOCKET_NAMES[(part.sockets || [part.socket])[0]];
    if (name) return `NEEDS ${name.toUpperCase()} SOCKET`;
  }
  return "DOESN'T FIT";
}

// Which boards a bench CPU goes in, so its card names them (GD-15 15d: the
// Z80 and 8080 cards say "Fits the Altair 8800"). Only boards the company's
// year has reached are named, the board already on the bench first, at most
// three of them. null for anything that isn't a CPU or has no board yet.
export function cpuBoardNote(state, part, counts) {
  if (part?.kind !== "cpu") return null;
  const year = playerYear(state);
  const boards = PARTS.filter((p) => p.kind === "board" && p.fits.includes("bench") && p.year <= year && !cpuFitsBoard(part, p));
  if (!boards.length) return null;
  const [onBench] = benchHas(counts || {}, "board");
  const mine = onBench && boards.some((b) => b.id === onBench.id) ? onBench : null;
  if (mine) return `Fits your ${mine.name}`;
  const names = boards.sort((a, b) => a.year - b.year || a.name.localeCompare(b.name)).map((b) => b.name);
  const shown = names.slice(0, 3);
  const more = names.length - shown.length;
  const list = shown.length > 1 ? `${shown.slice(0, -1).join(", ")}${more ? "," : " or"} ${shown[shown.length - 1]}` : shown[0];
  return `Fits the ${list}${more ? ` and ${more} more` : ""}`;
}

export function memSize(mb) {
  if (!(mb > 0)) return "0 KB";
  if (mb >= 1024) return `${Number((mb / 1024).toFixed(2))} GB`;
  if (mb >= 1) return `${Number(mb.toFixed(2))} MB`;
  return `${Math.round(mb * 1000)} KB`;
}

// Old saves: drop parts that no longer fit their plant, DDR4 sticks sharing a
// board with DDR5, and sticks beyond a board's slots or size, refunding what
// they cost in full (the rules changed, not the player).
export function migrateFacilities(raw) {
  const facilities = readFacilities(raw);
  let refund = unfitRefund(raw);
  for (const facilityId of Object.keys(BOARDS)) {
    const counts = facilities[facilityId];
    const board = BOARDS[facilityId];
    const full = (part, n) => {
      let total = 0;
      for (let i = 0; i < n; i++) total += partCost(part, i);
      return total;
    };
    // One memory generation per board: the newest stays, older sticks are refunded.
    const newest = RAM_PARTS.filter((p) => counts[p.id]).reduce((g, p) => Math.max(g, RAM_GENS.indexOf(p.gen)), -1);
    for (const p of RAM_PARTS.filter((x) => counts[x.id] && RAM_GENS.indexOf(x.gen) < newest)) {
      refund += full(p, counts[p.id]);
      delete counts[p.id];
    }
    const order = RAM_PARTS.filter((p) => counts[p.id]).sort((a, b) => a.gb - b.gb);
    for (const p of order) {
      while (counts[p.id] && (boardOf(facilityId, counts).used > board.slots || boardOf(facilityId, counts).gb > board.maxGb)) {
        refund += partCost(p, counts[p.id] - 1);
        counts[p.id] -= 1;
        if (!counts[p.id]) delete counts[p.id];
      }
    }
  }
  return { facilities, refund: Number.isFinite(refund) ? refund : 0 };
}

// Saves from before the mine opened in 2010 (save version 20). A save that
// already had the mine (AI Accelerators reached, a Raster 1080 researched, or
// mine parts owned now or in last run's layout) is given the Artix 5870 and
// GPU miner research, so the plant stays open. If it owns more mine cards than
// the crates hold, it is also given the frame research its year allows and
// enough of the biggest of those frames, free, so every card keeps a slot (the
// same for last run's layout, so REBUILD can seat them). Changes state in
// place; returns true when it gave anything. Run fillResearchGaps after.
export function migrateMineRigs(state) {
  if (!state) return false;
  const facilities = readFacilities(state.facilities);
  const last = readFacilities(state.lastPlants);
  const aiIdx = BUSINESSES.findIndex((cfg) => cfg.id === "ai");
  const best = Number(state.bestEra);
  const done = new Set(Array.isArray(state.techDone) ? state.techDone : []);
  const hasParts = (counts) => Object.values(counts || {}).some((n) => n > 0);
  const hadMine = ownedId(state, "ai") >= 1 || (Number.isFinite(best) && best >= aiIdx) || done.has("card-1080") || hasParts(facilities.mine) || hasParts(last.mine);
  if (!hadMine) return false;
  done.add("vid-5870");
  done.add(MINE_RESEARCH);
  const bizYear = BUSINESSES.reduce((y, cfg, i) => (i <= best || ownedId(state, cfg.id) >= 1 ? Math.max(y, ERA_YEAR[cfg.id] || 0) : y), 0);
  const year = Math.max(playerYear(state), bizYear, 2016);
  const frames = PARTS.filter((p) => p.kind === "frame" && p.year <= year).sort((a, b) => b.slots - a.slots || b.year - a.year);
  const seat = (counts) => {
    const over = mineCards(counts) - mineCapacity(counts);
    if (over <= 0 || !frames.length) return false;
    const frame = frames[0];
    counts[frame.id] = (counts[frame.id] || 0) + Math.ceil(over / frame.slots);
    done.add(frame.research);
    return true;
  };
  const seated = seat(facilities.mine);
  if (seat(last.mine)) state.lastPlants = last;
  if (seated) state.facilities = facilities;
  state.techDone = [...done];
  return true;
}

// Every build needs a power supply. A save from before that rule whose bench
// has a board with no supply of its own, and a CPU, gets a matching supply
// free (the same form, nearest the board's year, cheapest), so its output
// doesn't drop. Runs once per save; changes facilities in place.
export function grantMissingPsu(facilities) {
  const bench = facilities?.bench;
  if (!bench) return null;
  const board = benchHas(bench, "board")[0];
  if (!board || board.builtin || !benchHas(bench, "cpu").length || benchHas(bench, "psu").length) return null;
  const psu = PARTS.filter((p) => p.kind === "psu" && p.fits.includes("bench") && !fitPart(bench, "bench", p.id).reason)
    .sort((x, y) => Number(x.form !== board.form) - Number(y.form !== board.form) || Math.max(0, x.year - board.year) - Math.max(0, y.year - board.year) || x.year - y.year || x.cost - y.cost)[0];
  if (!psu) return null;
  bench[psu.id] = 1;
  return psu.id;
}

// Saves from before parts opened by year and research: a part the company
// owns but hasn't opened is kept, with its research marked done, when the
// company has reached its year (it was bought fairly under the old rules);
// otherwise it's removed and its full cost refunded. Changes state in place;
// returns the refund.
export function settleClosedParts(state) {
  if (!state) return 0;
  const facilities = readFacilities(state.facilities);
  const year = playerYear(state);
  const done = new Set(state.techDone || []);
  let refund = 0;
  for (const facilityId of Object.keys(facilities)) {
    const counts = facilities[facilityId];
    for (const [partId, n] of Object.entries(counts)) {
      const part = byId[partId];
      if (!part || !(n > 0) || partOpen({ ...state, techDone: [...done] }, part)) continue;
      if (year >= (part.year || 0) && part.research) {
        done.add(part.research);
        continue;
      }
      for (let i = 0; i < n; i++) refund += partCost(part, i);
      delete counts[partId];
    }
  }
  // Networks arrived later than the racks they serve: a save with racks (or
  // linked cluster cards) and no network gets the first one of its day,
  // already researched, so nothing slows down on loading.
  for (const facilityId of ["servers", "cluster"]) {
    const st = stock(facilities[facilityId], facilityId);
    const needsLink = facilityId === "servers" ? st.groups.rack.work > 0 : st.gpus > 1;
    if (!needsLink || st.linkCap > 0) continue;
    const first = PARTS.filter((p) => p.kind === "link" && p.fits.includes(facilityId) && (p.year || 0) <= year).sort((x, y) => x.year - y.year)[0];
    if (!first) continue;
    facilities[facilityId][first.id] = 1;
    if (first.research) done.add(first.research);
  }
  // The Inland PC once made a picture with no card. A save with one on the
  // bench and no display card gets the MDA card the real PC shipped with,
  // already researched, so the bench doesn't go dark on loading.
  {
    const bench = facilities.bench || {};
    const mda = byId["v-mda"];
    if (mda && bench["b-5150"] > 0 && !PARTS.some((p) => p.kind === "video" && bench[p.id] > 0)) {
      bench["v-mda"] = 1;
      if (mda.research) done.add(mda.research);
    }
  }
  state.facilities = facilities;
  state.techDone = [...done];
  return Number.isFinite(refund) ? refund : 0;
}

function applyPart(state, facilityId, partId) {
  const facilities = readFacilities(state?.facilities);
  const fit = fitPart(facilities[facilityId], facilityId, partId);
  if (fit.reason) return null;
  facilities[facilityId] = fit.counts;
  return { state: { ...state, facilities }, refund: fit.refund, note: fit.note };
}

function withPart(state, facilityId, partId) {
  return applyPart(state, facilityId, partId)?.state || null;
}

export function nextPurchase(state, businessPerSecond) {
  if (!facilitiesOpen(state)) return null;
  const open = openParts(state);
  const mineStarter = starterNext("mine", countsOf(state, "mine"), open);
  if (mineStarter) return mineStarter;
  const clusterStarter = starterNext("cluster", countsOf(state, "cluster"), open);
  if (clusterStarter) {
    const added = marginal(state, clusterStarter, businessPerSecond);
    if (added > 0 && clusterStarter.cost / added <= 15 * 60) return clusterStarter;
  }
  let best = null;
  for (const facilityId of ["mine", "cluster"]) {
    const counts = countsOf(state, facilityId);
    for (const part of PARTS) {
      if (part.soon || !part.fits.includes(facilityId) || !open.has(part.id)) continue;
      const owned = counts[part.id] || 0;
      if (owned >= partMax(part, facilityId)) continue;
      const offer = { facilityId, partId: part.id, name: part.name, cost: partCost(part, owned) };
      // A part is worth what it adds once the plant has the power, cooling
      // and memory to run it; a card alone may only be throttled, and a power
      // supply alone does nothing while cooling is short. Judge each part with
      // the cheapest extras it needs, so the suggestion never stalls.
      const plan = withSupport(state, facilityId, part.id, open);
      if (!plan) continue;
      const before = facilityReport(state, businessPerSecond).perSecond;
      const added = facilityReport(plan.state, businessPerSecond).perSecond - before;
      if (!(added > 0)) continue;
      const payback = plan.cost / added;
      if (payback > 15 * 60) continue;
      if (!best || payback < best.payback) best = { ...offer, payback, bundleCost: plan.cost, extras: plan.extras, frameId: plan.frameId };
    }
  }
  // A card for a full mine needs its frame first: suggest the frame.
  if (best?.frameId) {
    const frame = byId[best.frameId];
    const { frameId, ...rest } = best;
    return { ...rest, partId: frameId, name: frame.name, cost: partCost(frame, countsOf(state, "mine")[frameId] || 0), forCard: best.partId };
  }
  if (best) delete best.frameId;
  return best;
}

// Add one part, then the cheapest power, cooling and memory until the plant
// runs at full speed (at most a few parts). Returns the new state, the total cost and
// the names of the extra parts, or null if it can't be supported.
export function supportPlan(state, facilityId, partId) {
  return withSupport(state, facilityId, partId);
}

// One unit of a part on its own, with nothing else bought: the new state and
// what it costs, or null when it can't go in. supportPlan gives up after 16
// extra buys, so a room that is still dozens of loops short of cooling has no
// plan at all; the shop then values the single unit instead of calling it
// useless (tester clip, Dec 5, 2026).
export function unitPlan(state, facilityId, partId) {
  const first = applyPart(state, facilityId, partId);
  if (!first) return null;
  const cost = partCost(byId[partId], countsOf(state, facilityId)[partId] || 0) - first.refund;
  return { state: first.state, cost, extras: [], notes: first.note ? [first.note] : [], frameId: null };
}

// How many more of a room power or cooling part its own pool still lacks:
// each coolant cools only its own machines, power is shared inside a room.
// 0 for any other part, or when the pool is covered.
export function roomSupplyShortfall(counts, part) {
  if (!isRoomSupply(part)) return 0;
  const g = stock(counts || {}, "servers").groups[part.group];
  if (!g) return 0;
  const gap = part.kind === "cool" ? (g.by[part.coolant || "air"]?.watts || 0) - (g.by[part.coolant || "air"]?.cool || 0) : g.watts - g.power;
  const unit = part.kind === "cool" ? (part.cool || 1) : (part.power || 1);
  return gap > 0 ? Math.ceil(gap / unit) : 0;
}

// The cheapest cooling part you can buy now for one room pool (null when none
// is open or every one is at its cap).
export function coolPick(state, group, coolant) {
  return cheapest("servers", "cool", countsOf(state, "servers"), openParts(state), group, coolant);
}

// A part of the same pool that is the better buy but not researched yet: it
// opens in a year the company has reached, still needs its TECH project, and
// its first unit costs less than the cheapest part you can buy now (`pick`,
// null when nothing can be bought). Room cooling only: the chilled-water loop
// gets dearer with every loop owned (x1.35 each), while the Glacier Works
// CHx650 starts at $50B and is worth five. `researched` is the part's TECH
// project check (`canResearch(part)`), done by the caller because research.js
// imports this file.
export function lockedBetterCool(state, short, pick, canResearch = () => true) {
  if (short?.kind !== "cool") return null;
  const counts = countsOf(state, "servers");
  const done = state?.techDone || [];
  const year = playerYear(state);
  const price = pick ? pick.cost : Infinity;
  let best = null;
  for (const part of PARTS) {
    if (part.soon || part.kind !== "cool" || !part.fits.includes("servers") || !part.research) continue;
    if (part.group !== short.group || (part.coolant || "air") !== (short.coolant || "air")) continue;
    if (done.includes(part.research) || year < (part.year || 0) || partRetired(state, part)) continue;
    if (!canResearch(part)) continue;
    if (counts[part.id] >= partMax(part, "servers", counts)) continue;
    const cost = partCost(part, counts[part.id] || 0);
    if (cost < price && (!best || cost < best.cost)) best = { part, cost };
  }
  return best;
}

function withSupport(state, facilityId, partId, open = openParts(state)) {
  // A card for a full mine is judged with the cheapest frame it needs.
  let frame = null;
  if (facilityId === "mine" && byId[partId]?.kind === "gpu") {
    const counts = countsOf(state, facilityId);
    if (mineCards(counts) >= mineCapacity(counts)) {
      const pick = cheapest(facilityId, "frame", counts, open);
      if (!pick) return null;
      const framed = applyPart(state, facilityId, pick.part.id);
      if (!framed) return null;
      frame = { state: framed.state, cost: pick.cost, name: pick.part.name, id: pick.part.id };
    }
  }
  const base = frame ? frame.state : state;
  const first = applyPart(base, facilityId, partId);
  if (!first) return null;
  let next = first.state;
  let cost = partCost(byId[partId], countsOf(base, facilityId)[partId] || 0) - first.refund + (frame ? frame.cost : 0);
  const extras = frame ? [frame.name] : [];
  const notes = first.note ? [first.note] : [];
  const add = (id) => {
    const owned = countsOf(next, facilityId)[id] || 0;
    const step = applyPart(next, facilityId, id);
    if (!step) return false;
    next = step.state;
    cost += partCost(byId[id], owned) - step.refund;
    extras.push(byId[id].name);
    if (step.note && !notes.includes(step.note)) notes.push(step.note);
    return true;
  };
  // A memory stick for the cluster is judged as the sticks it takes to reach
  // the next model the cards' memory allows; one stick on its own often adds
  // nothing until the set is complete.
  if (facilityId === "cluster" && byId[partId]?.kind === "ram") {
    const goal = nextTierRam(stock(countsOf(state, facilityId), facilityId));
    for (let i = 0; goal && i < BOARDS.cluster.slots; i++) {
      if (stock(countsOf(next, facilityId), facilityId).ram >= goal) break;
      if (!add(partId)) return null;
    }
  }
  for (let i = 0; i < 16; i++) {
    const counts = countsOf(next, facilityId);
    const stocked = stock(counts, facilityId);
    const short = shortOf(facilityId, stocked);
    if (!short) return { state: next, cost, extras, notes, frameId: frame?.id || null };
    const pick = cheapest(facilityId, short.kind, counts, open, short.group, short.coolant);
    if (!pick || !add(pick.part.id)) return null;
  }
  return null;
}

function marginal(state, offer, businessPerSecond) {
  const before = facilityReport(state, businessPerSecond).perSecond;
  const next = withPart(state, offer.facilityId, offer.partId);
  if (!next) return 0;
  const after = facilityReport(next, businessPerSecond).perSecond;
  return Math.max(0, after - before);
}

export function facilityHint(state, facilityId, businessPerSecond) {
  if (!facilityUnlocked(state, facilityId)) {
    if (facilityId === "mine") return `${facilityNeed("mine", state)}.`;
    return facilityId === "servers" ? "Requires 1951" : facilityId === "bench" ? "Requires 1977" : "Own an AI Accelerator to open the plant.";
  }
  if (facilityId === "bench") return benchHint(state);
  const counts = countsOf(state, facilityId);
  const row = facilityReport(state, businessPerSecond)[facilityId];
  const open = openParts(state);
  const firstMissing = STARTER[facilityId].find((id) => !(counts[id] > 0));
  if (firstMissing && !open.has(firstMissing)) return `Next: ${byId[firstMissing].name}. ${partLock(state, byId[firstMissing])}.`;
  const starter = starterNext(facilityId, counts, open);
  if (starter) return `Next: ${starter.name}`;
  const hinted = hintFor(facilityId, counts, row.limit, open);
  if (!hinted || row.limit === "Running full" || row.limit === "At the income share cap") {
    return row.limit === "At the income share cap"
      ? "The businesses set the ceiling. A richer company lets this plant pay more."
      : facilityId === "servers"
        ? "Next: another machine when you can power and cool it, or research a newer one."
        : "Next: add another graphics card when you can power and cool it.";
  }
  return `Next: ${hinted.part.name}`;
}

const PLANT_NAME = { mine: "BITBARK MINE", cluster: "TRAINING CLUSTER", servers: "RESEARCH SERVERS" };

// Headlines fire once each. Part copies after the first do not make news.
export function noteFacilityNews(state, businessPerSecond) {
  if (!state) return false;
  let added = false;
  const push = (id, text) => {
    if (pushHeadline(state, id, text)) added = true;
  };
  if (facilityUnlocked(state, "mine")) push("plant-open", "BITBARK MINE OPENS: MILK CRATES IN THE BASEMENT");
  if (facilityUnlocked(state, "cluster")) push("cluster-open", "TRAINING CLUSTER CLEARED BESIDE THE AI ACCELERATORS");
  if (facilityUnlocked(state, "servers")) push("servers-open", "RESEARCH MACHINE ROOM CLEARED BESIDE THE MAINFRAMES");
  const report = facilityReport(state, businessPerSecond);
  for (const facilityId of ["mine", "cluster", "servers"]) {
    const counts = countsOf(state, facilityId);
    if (facilityId === "servers" ? stock(counts, "servers").work > 0 : report[facilityId].perSecond > 0) {
      const live = facilityId === "mine"
        ? "BITBARK MINE POURS ITS FIRST COIN"
        : facilityId === "cluster"
          ? "TRAINING CLUSTER BOOKS AN OVERNIGHT RUN"
          : "RESEARCH SERVERS START MAKING R&D POINTS";
      push(`${facilityId}-live`, live);
    }
    for (const [partId, count] of Object.entries(counts)) {
      if (!(count > 0) || !PART_NEWS[partId]) continue;
      push(`part-${facilityId}-${partId}`, `${PART_NEWS[partId]} · ${PLANT_NAME[facilityId]}`);
    }
  }
  if (report.share >= SHARE_CAP - 0.0001) push("share-full", "SIDE PLANT HITS ITS FULL SHARE OF THE TAKE");
  return added;
}

// --- Rebuild ---------------------------------------------------------------
// Plants start empty after a prestige or fork. The last run's layout is kept
// (state.lastPlants) so one button can buy it back as far as cash allows.

export function plantsHaveParts(facilities) {
  const f = readFacilities(facilities);
  return Object.values(f).some((counts) => Object.values(counts).some((n) => n > 0));
}

// The parts still missing from the last layout, in the mine and cluster.
// The research servers aren't rebuilt: the sim showed last run's racks cost
// more early in a run than the extra R&D is worth (Quantum came 0.4 h later).
export const REBUILD_PLANTS = ["mine", "cluster"];

export function rebuildList(state) {
  const target = readFacilities(state?.lastPlants);
  const now = readFacilities(state?.facilities);
  const list = [];
  for (const facilityId of REBUILD_PLANTS) {
    if (!facilityUnlocked(state, facilityId)) continue;
    for (const [partId, want] of Object.entries(target[facilityId])) {
      const part = byId[partId];
      if (!part || part.soon || !part.fits.includes(facilityId)) continue;
      const have = now[facilityId]?.[partId] || 0;
      const goal = Math.min(partMax(part, facilityId), want);
      if (goal <= have) continue;
      if (!partOpen(state, part)) continue;
      if (fitPart(now[facilityId], facilityId, partId).reason) continue;
      list.push({ facilityId, partId, have, want: goal });
    }
  }
  return list;
}

// What the rest of the rebuild would cost, and how many parts it is.
export function rebuildCost(state) {
  let cost = 0;
  let parts = 0;
  for (const row of rebuildList(state)) {
    for (let n = row.have; n < row.want; n++) cost += partCost(byId[row.partId], n);
    parts += row.want - row.have;
  }
  return { cost, parts };
}

// Rebuild only buys what's worth it at this point of the run: a part waits
// until it pays for itself within PAYBACK_SECONDS, the rule the
// best-next-part suggestion uses. (REBUILD_SECONDS is the cost limit for a
// server part, kept for if servers join the rebuild.) Early in a run, last run's
// dearest parts would otherwise drain the cash the businesses need (the sim
// showed a slower run when it bought them anyway).
export const REBUILD_SECONDS = 300;
export const PAYBACK_SECONDS = 15 * 60;

function rebuildOk(state, row, cost, limits) {
  if (!limits) return true;
  if (row.facilityId === "servers") return cost <= limits.maxCost;
  // A frame adds nothing by itself: it is worth buying back while last
  // run's cards need the slots.
  if (byId[row.partId]?.kind === "frame") {
    const now = countsOf(state, "mine");
    return mineCards(readFacilities(state?.lastPlants).mine) > mineCapacity(now) && cost <= (limits.businessPerSecond || 0) * PAYBACK_SECONDS;
  }
  const plan = withSupport(state, row.facilityId, row.partId);
  if (!plan) return false;
  const biz = limits.businessPerSecond || 0;
  const added = facilityReport(plan.state, biz).perSecond - facilityReport(state, biz).perSecond;
  return added > 0 && plan.cost / added <= PAYBACK_SECONDS;
}

// How many missing parts are worth buying right now.
export function rebuildReady(state, limits) {
  let parts = 0;
  let cheapestCost = null;
  for (const row of rebuildList(state)) {
    const cost = partCost(byId[row.partId], row.have);
    if (!rebuildOk(state, row, cost, limits)) continue;
    parts += 1;
    if (cheapestCost == null || cost < cheapestCost) cheapestCost = cost;
  }
  return { parts, cheapestCost };
}

// Buy the missing parts that are worth it, cheapest first (so power and
// cooling arrive with the cards), until cash runs out or nothing else is worth
// it yet. Returns how many parts and how much was spent.
export function rebuildPlants(state, limits = null) {
  let bought = 0;
  let spent = 0;
  for (let guard = 0; guard < 500; guard++) {
    let best = null;
    for (const row of rebuildList(state)) {
      const cost = partCost(byId[row.partId], row.have);
      if (best && cost >= best.cost) continue;
      if (!rebuildOk(state, row, cost, limits)) continue;
      best = { ...row, cost };
    }
    if (!best || !canSpendEarthCash(state, best.cost)) break;
    const done = purchasePart(state, best.facilityId, best.partId);
    if (!done.ok) break;
    bought++;
    spent += done.cost;
  }
  return { bought, spent };
}

// Building a part also takes materials, by part type: chips and boards take
// wafers, screens and disks glass, power, cooling, cases and cables copper.
// A little more for later parts. From 2018 the copper parts take oxygen-free
// copper instead, and from 2020 the chip parts polysilicon (a quarter as much).
export const PART_GROUPS = {
  chips: { key: "wafers", refined: "polysilicon", from: 2020, kinds: ["gpu", "ram", "server", "smem", "scpu", "saccel", "board", "cpu", "stick", "cache", "video", "accel", "addin", "sound", "fpu", "net", "modem"] },
  glass: { key: "glass", kinds: ["disk", "monitor", "drive", "media"] },
  metal: { key: "copper", refined: "ofcopper", from: 2018, kinds: ["cool", "power", "link", "bridge", "psu", "case", "cooler", "frame"] },
  // The starter punch-card machine: an oak-and-iron cabinet, a little wood.
  wood: { key: "wood", kinds: ["tabulator"] },
};
export function partMaterials(part) {
  const group = Object.values(PART_GROUPS).find((g) => g.kinds.includes(part?.kind));
  if (!group) return null;
  const amount = Math.ceil(4 * (1 + Math.max(0, (part.year || 1950) - 1950) / 15));
  if (group.refined && (part.year || 0) >= group.from) return { [group.refined]: Math.ceil(amount / 4) };
  return { [group.key]: amount };
}
// What's missing to build a part: [{ key, need, have }], empty when all is there.
export function partShort(state, part) {
  const need = partMaterials(part) || {};
  return Object.entries(need)
    .map(([key, n]) => ({ key, need: n, have: Math.floor(state?.supply?.[key] || 0) }))
    .filter((x) => x.have < x.need);
}

export function purchasePart(state, facilityId, partId, now = Date.now()) {
  const part = byId[partId];
  if (!state || !partPlantOpen(state, facilityId, part)) return { ok: false };
  // A room still being built takes no parts (the punch-card corner works from the start).
  if (!part?.starter && roomJob(state, facilityId)) return { ok: false, reason: "Under construction" };
  if (!part || part.soon || !part.fits.includes(facilityId)) return { ok: false };
  if (!partOpen(state, part) || partRetired(state, part)) return { ok: false, reason: partLock(state, part) };
  const facilities = readFacilities(state.facilities);
  const owned = facilities[facilityId][partId] || 0;
  const fit = fitPart(facilities[facilityId], facilityId, partId);
  if (fit.reason) return { ok: false, reason: fit.reason };
  const cost = partCost(part, owned);
  // Earth's cash, whichever world is on screen (Space Age E1).
  if (!canSpendEarthCash(state, cost)) return { ok: false };
  const short = partShort(state, part);
  if (short.length) return { ok: false, reason: `Needs ${short.map((x) => `${x.need} ${x.key}`).join(", ")}.` };
  spendEarthCash(state, cost);
  const need = partMaterials(part);
  if (need) {
    const supply = { ...(state.supply || {}) };
    for (const [key, n] of Object.entries(need)) supply[key] = Math.max(0, (supply[key] || 0) - n);
    state.supply = supply;
  }
  addEarthCash(state, fit.refund);
  const benchBefore = facilityId === "bench" ? benchStock(facilities.bench || {}) : null;
  facilities[facilityId] = fit.counts;
  state.facilities = facilities;
  // A new research machine takes a while to come online (T5 item 61).
  const ms = installMs(part, { repeat: stageSeen(state, `install:${part.id}`), engineers: hasFieldEngineers(state) });
  if (facilityId === "servers" && ms > 0) {
    addJob(state, { id: `install-${part.id}-${now}-${installingCount(state, facilityId, part.id)}`, kind: "install", facilityId, partId: part.id, set: installSet(part), startedAt: now, readyAt: now + ms });
  }
  // A bench PC with a new board or CPU is set up before it counts (T5 item 62).
  if (benchBefore) {
    const after = benchStock(fit.counts);
    if (after.perf > 0 && (after.cpu?.id !== benchBefore.cpu?.id || after.board?.id !== benchBefore.board?.id)) {
      state.stages = stageJobs(state).filter((j) => j.kind !== "bench");
      const bms = benchBuildMs(stageSeen(state, "bench"));
      addJob(state, { id: `bench-${now}`, kind: "bench", facilityId: "bench", partId: null, set: "bench", startedAt: now, readyAt: now + bms });
    }
  }
  // The first Inland 601 punches one result as it starts, enough to begin
  // the first TECH project without a long wait at 0.001 R&D/s.
  if (part.starter && owned === 0) state.data = (Number(state.data) || 0) + 1;
  return { ok: true, cost, refund: fit.refund, note: fit.note };
}
