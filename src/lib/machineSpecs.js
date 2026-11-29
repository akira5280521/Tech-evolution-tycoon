// Real specs for the research servers (T5 items 53 and 54). Each in-game
// machine is modeled on a real one; these are that machine's published
// figures, rounded. `kw` is electrical draw, and since every watt in comes
// out as heat it is also the heat the room has to remove. `flops` is peak
// floating-point (or, before floating-point hardware, instructions) a
// second. `memBytes` is main memory in a typical configuration. Storage on
// the cards comes from the game's own disk needs (part.diskGb).
//
// Sources (also listed in the PR):
//  - Ferranti Mark 1: Manchester "Computer 50" sales literature (27 kW), Wikipedia.
//  - IBM 7090: IBM 7090/7094 Physical Planning manual GC22-6706 and General
//    Information Manual; typical system about 50 kW.
//  - IBM System/360 Model 50: IBM Installation Manual - Physical Planning
//    C22-6820-8 (2050 processing unit 6.5 kVA); 256 KB core, ~133 kIPS.
//  - PDP-11/20: DEC handbook via RetroTechCollection (basic computer 400 W).
//  - VAX-11/780: DEC Power System Technical Description EK-PS780-TD (6.45 kW), 1 MIPS.
//  - Cray-1: Wikipedia / Cray Research (115 kW, 160 MFLOPS, 8 MB).
//  - Cray X-MP/48: Wikipedia (345 kW, 800 MFLOPS, 128 MB).
//  - Cray-2: Practical Computing 1987 (195 kW), 1.9 GFLOPS, 2 GB.
//  - Cray Y-MP: Y-MP Power Distribution manual (150 kW motor-generator), 2.67 GFLOPS.
//  - Cray C90 and T90: Cray X1 site-planning slides, CUG 2003 (398 kW / 419 kW; 16 / 57.6 GFLOPS).
//  - Cray T3D: NCAR CISL history (41.4 kW for 128 PEs); T3E: Cray T3E air-cooled
//    installation guide HR-04118 (4.75 kW a cabinet).
//  - Cray XT3: Cray XT3 datasheet (14.5 kW a cabinet); XC30: Wikipedia (90 kW a cabinet);
//    HPE Cray EX: HPE datasheet and Frontier ASCAC update (about 390 kW a cabinet).
//  - XT5: Jaguar (ORNL), about 7 MW over 200 cabinets.
//  - CM-5: Thinking Machines CM-5 brochure, CHM (72.5 kW typical, CM-5/1024).
//  - AlphaServer 8400: DEC site preparation guide (4.6 kW cabinet).
//  - SGI Origin 2000: SGI installation guide HR-04122 (2.71 kW a rack).
//  - Sun Enterprise 10000: Sun documentation (13.5 kW maximum).
//  - Rack and tower servers: the watts already on each part (vendor TDP / PSU class).
export const MACHINE_SPECS = {
  mark1: { kw: 27, flops: 830, memBytes: 2560, real: "Ferranti Mark 1 (1951)" },
  ibm7090: { kw: 50, flops: 100e3, memBytes: 147e3, real: "IBM 7090 (1959)" },
  s360: { kw: 6.5, flops: 133e3, memBytes: 256e3, real: "IBM System/360 Model 50 (1965)" },
  pdp1120: { kw: 0.4, flops: 300e3, memBytes: 56e3, real: "DEC PDP-11/20 (1970)" },
  vax780: { kw: 6.45, flops: 1e6, memBytes: 8e6, real: "DEC VAX-11/780 (1977)" },
  cray1: { kw: 115, flops: 160e6, memBytes: 8e6, real: "Cray-1 (1976)" },
  xmp: { kw: 345, flops: 800e6, memBytes: 128e6, real: "Cray X-MP/48 (1982)" },
  cray2: { kw: 195, flops: 1.9e9, memBytes: 2e9, real: "Cray-2 (1985)" },
  ymp: { kw: 150, flops: 2.67e9, memBytes: 256e6, real: "Cray Y-MP (1988)" },
  c90: { kw: 398, flops: 16e9, memBytes: 2e9, real: "Cray C90, 16 CPUs (1991)" },
  t3d: { kw: 41.4, flops: 19.2e9, memBytes: 8e9, real: "Cray T3D, 128 PEs (1993)" },
  t90: { kw: 419, flops: 57.6e9, memBytes: 8e9, real: "Cray T90, 32 CPUs (1995)" },
  t3e: { kw: 4.75, flops: 38.4e9, memBytes: 8e9, real: "Cray T3E, one air-cooled cabinet (1996)" },
  xt3: { kw: 14.5, flops: 460e9, memBytes: 192e9, real: "Cray XT3, one cabinet (2004)" },
  xt5: { kw: 35, flops: 11.6e12, memBytes: 1.5e12, real: "Cray XT5, one cabinet (2008)" },
  xc30: { kw: 90, flops: 77e12, memBytes: 12e12, real: "Cray XC30, one cabinet (2012)" },
  crayex: { kw: 390, flops: 22.7e15, memBytes: 131e12, real: "HPE Cray EX, one cabinet (2021)" },
  cm5: { kw: 72.5, flops: 131e9, memBytes: 32e9, real: "Thinking Machines CM-5/1024 (1991)" },
  alpha8400: { kw: 4.6, flops: 7.2e9, memBytes: 14e9, real: "DEC AlphaServer 8400 (1995)" },
  origin2000: { kw: 2.71, flops: 3.1e9, memBytes: 16e9, real: "SGI Origin 2000, one rack (1996)" },
  e10k: { kw: 13.5, flops: 32e9, memBytes: 64e9, real: "Sun Enterprise 10000 (1997)" },
  towerT4: { kw: 0.3, flops: 1e6, memBytes: 16e6, real: "486 tower server (1989)" },
  rack2u: { kw: 0.3, flops: 1e9, memBytes: 1e9, real: "2U dual Pentium III (1999)" },
  bladeB2: { kw: 0.25, flops: 40e9, memBytes: 16e9, real: "Dual-socket dual-core blade (2006)" },
  rack1: { kw: 0.35, flops: 330e9, memBytes: 128e9, real: "1U dual 8-core Xeon E5 (2012)" },
  rack4: { kw: 1, flops: 660e9, memBytes: 512e9, real: "4U quad 8-core Xeon E5 (2012)" },
  calx: { kw: 0.1, flops: 22e9, memBytes: 16e9, real: "Calxeda EnergyCore box (2012)" },
  altra: { kw: 0.25, flops: 3.8e12, memBytes: 512e9, real: "Ampere Altra 80-core 1U (2020)" },
  // Added from the 2026 hardware audit. Room machines' kW are round figures
  // from period sources (approximate where only the machine's total is known).
  ibm701: { kw: 100, flops: 2.2e3, memBytes: 9.2e3, real: "IBM 701 (1952), 2,048 36-bit words" },
  ibm650: { kw: 17, flops: 200, memBytes: 10e3, real: "IBM 650 (1954), 2,000-word drum" },
  ibm704: { kw: 70, flops: 12e3, memBytes: 18e3, real: "IBM 704 (1954), 4,096 words of core" },
  ibm1401: { kw: 13, flops: 4e3, memBytes: 4e3, real: "IBM 1401 (1959), 4,000 characters" },
  pdp1: { kw: 1.5, flops: 100e3, memBytes: 9.2e3, real: "DEC PDP-1 (1959), 4,096 18-bit words" },
  cdc6600: { kw: 150, flops: 3e6, memBytes: 983e3, real: "CDC 6600 (1964)" },
  pdp8: { kw: 0.78, flops: 200e3, memBytes: 6.1e3, real: "DEC PDP-8 (1965), 4,096 12-bit words" },
  cdc7600: { kw: 95, flops: 36e6, memBytes: 491e3, real: "CDC 7600 (1969), small core memory" },
  ibm3081: { kw: 23, flops: 10e6, memBytes: 32e6, real: "IBM 3081 (1980)" },
  ibm3090: { kw: 60, flops: 30e6, memBytes: 64e6, real: "IBM 3090-200 (1985)" },
  z16: { kw: 30, flops: 192e12, memBytes: 40e12, real: "IBM z16, 32 Telum chips (2022)" },
  systempro: { kw: 0.35, flops: 2e6, memBytes: 8e6, real: "Compaq SystemPro, two 486/33 (1989)" },
  bladecenter: { kw: 0.2, flops: 11e9, memBytes: 4e9, real: "IBM BladeCenter HS20 blade (2002)" },
  ocp1: { kw: 0.3, flops: 150e9, memBytes: 72e9, real: "Open Compute v1 dual Xeon 5600 (2011)" },
  // Added from the second hardware audit (P1). Round figures from period
  // sources; whole-system kW for the big machines.
  pdp10: { kw: 8, flops: 350e3, memBytes: 1.2e6, real: "DEC PDP-10 KA10 (1967), 256K 36-bit words" },
  tandem: { kw: 3, flops: 700e3, memBytes: 2e6, real: "Tandem NonStop I (1976), two to sixteen processors" },
  microvax: { kw: 0.9, flops: 900e3, memBytes: 9e6, real: "DEC MicroVAX II (1985), 78032 chip, 0.9 VUPs" },
  cm2: { kw: 28, flops: 2.5e9, memBytes: 512e6, real: "Thinking Machines CM-2 (1987), 65,536 processors" },
  as400: { kw: 2.5, flops: 2e6, memBytes: 16e6, real: "IBM AS/400 B10 (1988)" },
  asciRed: { kw: 850, flops: 1.34e12, memBytes: 594e9, real: "Intel ASCI Red (1996), 9,152 Pentium Pro" },
  deepblue: { kw: 30, flops: 11.4e9, memBytes: 16e9, real: "IBM Deep Blue (1997), 30-node RS/6000 SP" },
  z900: { kw: 15, flops: 10e9, memBytes: 64e9, real: "IBM zSeries 900 2064 (2000)" },
  earthsim: { kw: 3200, flops: 40.96e12, memBytes: 10e12, real: "NEC Earth Simulator (2002), 640 SX-6 nodes" },
  bgl: { kw: 1500, flops: 367e12, memBytes: 32e12, real: "IBM Blue Gene/L at LLNL (2004-2007), 65,536 nodes" },
  roadrunner: { kw: 2350, flops: 1.38e15, memBytes: 104e12, real: "IBM Roadrunner (2008), Opteron and PowerXCell 8i" },
  kcomputer: { kw: 12660, flops: 11.28e15, memBytes: 1.4e15, real: "Fujitsu K computer (2011)" },
  xk7: { kw: 8200, flops: 27e15, memBytes: 710e12, real: "Cray XK7 Titan at ORNL (2012)" },
  fugaku: { kw: 29900, flops: 537e15, memBytes: 5e15, real: "Fujitsu Fugaku (2020), 158,976 A64FX" },
  beowulf: { kw: 1.6, flops: 1.6e9, memBytes: 256e6, real: "NASA Goddard Beowulf 'Wiglaf' (1994), 16 486DX4 PCs" },
  dl380: { kw: 0.3, flops: 1.1e9, memBytes: 1e9, real: "Compaq ProLiant DL380 G1 (1998), two Pentium III" },
  corkboard: { kw: 0.4, flops: 1.2e9, memBytes: 1e9, real: "Google 'corkboard' tray (1999), four Pentium II boards" },
  rlx: { kw: 0.2, flops: 15e9, memBytes: 12e9, real: "RLX ServerBlade 324 (2001), 24 Transmeta Crusoe blades" },
  t2000: { kw: 0.2, flops: 8e9, memBytes: 32e9, real: "Sun Fire T2000 (2005), UltraSPARC T1" },
  pe2950: { kw: 0.35, flops: 48e9, memBytes: 16e9, real: "Dell PowerEdge 2950 (2006), two Xeon 5160" },
  r710: { kw: 0.3, flops: 94e9, memBytes: 48e9, real: "Dell PowerEdge R710 (2009), two Xeon X5570" },
};

export function machineSpec(id) {
  return MACHINE_SPECS[id] || null;
}

const SI = [
  [1e15, "P"],
  [1e12, "T"],
  [1e9, "G"],
  [1e6, "M"],
  [1e3, "k"],
];

function si(n, unit, digits = 3) {
  const v = Number(n) || 0;
  for (const [f, p] of SI) if (v >= f) return `${Number((v / f).toPrecision(digits))} ${p}${unit}`;
  return `${Number(v.toPrecision(digits))} ${unit}`;
}

export const fmtFlops = (n) => si(n, "FLOPS");
export const fmtKw = (kw) => (kw >= 1000 ? `${Number((kw / 1000).toPrecision(3))} MW` : kw >= 1 ? `${Number(kw.toPrecision(3))} kW` : `${Math.round(kw * 1000)} W`);
export function fmtBytes(b) {
  const v = Number(b) || 0;
  if (v >= 1e12) return `${Number((v / 1e12).toPrecision(3))} TB`;
  if (v >= 1e9) return `${Number((v / 1e9).toPrecision(3))} GB`;
  if (v >= 1e6) return `${Number((v / 1e6).toPrecision(3))} MB`;
  if (v >= 1e3) return `${Number((v / 1e3).toPrecision(3))} KB`;
  return `${Math.round(v)} B`;
}

// Per-machine spec bars (T5 item 54), on a log scale so a 1951 Mark 1 and
// a 2021 Cray EX cabinet both fit: each bar spans the range below, from the
// smallest machine of the 1950s to the biggest of the 2020s. A longer bar is
// more of that quantity. Power and heat are the same number: every watt a
// computer draws ends up as heat.
export const SPEC_RANGES = {
  speed: [1e2, 1e17],
  memory: [1e3, 1e15],
  storage: [1e5, 1e13],
  power: [0.05, 500],
};

function logFrac(v, [lo, hi]) {
  if (!(v > 0)) return 0;
  const f = (Math.log10(v) - Math.log10(lo)) / (Math.log10(hi) - Math.log10(lo));
  return Math.max(0.04, Math.min(1, f));
}

function shortSi(n, unit) {
  return si(n, unit, 3).replace(" ", "");
}

// [{ id, label, frac, text }] for a research machine, or null.
export function specBars(part) {
  const spec = MACHINE_SPECS[part?.id];
  if (!spec) return null;
  const bytes = (part.diskGb || 0) * 1e9;
  return [
    { id: "speed", label: "SPEED", frac: logFrac(spec.flops, SPEC_RANGES.speed), text: shortSi(spec.flops, "FLOPS") },
    { id: "memory", label: "MEMORY", frac: logFrac(spec.memBytes, SPEC_RANGES.memory), text: fmtBytes(spec.memBytes).replace(" ", "") },
    { id: "storage", label: "STORAGE", frac: logFrac(bytes, SPEC_RANGES.storage), text: bytes > 0 ? fmtBytes(bytes).replace(" ", "") : "none" },
    { id: "power", label: "POWER", frac: logFrac(spec.kw, SPEC_RANGES.power), text: fmtKw(spec.kw).replace(" ", "") },
    { id: "heat", label: "HEAT", frac: logFrac(spec.kw, SPEC_RANGES.power), text: fmtKw(spec.kw).replace(" ", "") },
  ];
}
