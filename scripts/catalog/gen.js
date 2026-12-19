// Hardware catalog generator: every part in PARTS plus the museum-only keyboards
// and mice, with real-world counterparts (docs only; the game keeps parody names).
//
//   node scripts/catalog/gen.js            -> docs/catalog/hardware-catalog.md
//
// Grok's generator from the Dec 10, 2026 handoff (PR #237,
// docs/handoff/v5-sotn-2026-12-10/catalog-generator/gen.mjs), moved into scripts/.
// Claude's changes (data batch D-1/D-2): the repo root is two folders up; the 26
// finalized counterparts in docs/hardware/real-counterparts-2026-12-09.md are read
// and win over the Dec 3 CSV; the header date is the commit's date, not a fixed
// "Dec 8"; the rack notes cite the plan by name instead of a sandbox path; the
// output goes to docs/catalog/. Overrides: REPO, REAL_SPECS, OUT, HASH, DATE.
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { execSync } from "node:child_process";
import fs from "node:fs";
import crypto from "node:crypto";
const HERE = path.dirname(fileURLToPath(import.meta.url));
const R = path.resolve(process.env.REPO || path.join(HERE, "..", ".."));
const mod = (rel) => pathToFileURL(path.join(R, rel)).href;
const F = await import(mod("src/lib/facilities.js"));
const B = await import(mod("src/lib/benchParts.js"));
const M = await import(mod("src/lib/museum.js"));
const G = await import(mod("src/lib/gameConfig.js"));
const T = await import(mod("src/lib/techFog.js"));
const RM = await import(mod("src/lib/releaseMonths.js"));
let hash = process.env.HASH;
if (!hash) { try { hash = execSync("git rev-parse --short HEAD", { cwd: R, encoding: "utf8" }).trim(); } catch { hash = "unknown"; } }
let when = process.env.DATE;
if (!when) { try { when = execSync("git log -1 --format=%cd --date=format:'%b %-d, %Y'", { cwd: R, encoding: "utf8" }).trim(); } catch { when = "unknown date"; } }

// real-world counterparts from the Dec 3 real-specs audit CSV
const csv = fs.readFileSync(process.env.REAL_SPECS || path.join(HERE, "real-specs-2026-12-03.csv"), "utf8").trim().split("\n");
function parseCsv(line) { const out = []; let cur = "", q = false; for (let i = 0; i < line.length; i++) { const c = line[i]; if (c === '"') { if (q && line[i + 1] === '"') { cur += '"'; i++; } else q = !q; } else if (c === "," && !q) { out.push(cur); cur = ""; } else cur += c; } out.push(cur); return out; }
const hdr = parseCsv(csv[0]);
const real = {};
for (const l of csv.slice(1)) { const r = parseCsv(l); const o = {}; hdr.forEach((h, i) => o[h] = r[i]); real[o.id] = o.real_model; }
const extraReal = {
  // 8086 S-100 board and NuBus/MCA cards (approved Dec 17, 2026).
  "b-scp200b": "Seattle Computer Products SCP 200B 8086 CPU board (S-100), shipping November 1979",
  "v-mac2video": "Apple Macintosh II Video Card (NuBus), March 1987",
  "v-8514a": "IBM 8514/A Micro Channel display adapter, April 1987",
  "n-ethertalknb": "Apple EtherTalk Interface Card / EtherTalk NB Card (NuBus), August 1987",
  "n-tradapter": "IBM Token-Ring Network Adapter/A (Micro Channel), April 1987",
  // Follow-up NuBus/MCA sound & storage cards and R&D gap fills.
  "x-mcascsi": "IBM Personal System/2 Micro Channel SCSI Adapter (FRU 64F4376 / 85F0002), March 1990",
  "x-quickscsi": "PLI QuickSCSI NuBus SCSI accelerator card, June 1990",
  "s-audiomedia": "Digidesign Audiomedia NuBus digital audio card (Motorola DSP56001), March 1990",
  "s-sbmcv": "Creative Sound Blaster MCV (CT5320, Micro Channel), November 1990",
  "r-sa800": "Shugart SA-800 8-inch floppy disk drive, October 1973",
  "r-88dcdd": "MITS 88-DCDD 8-inch floppy disk drive (Pertec FD-400), August 1975",
  "p-ps2-80": "IBM PS/2 Model 80 225 W power supply, April 1987",
  "p-atx235": "ATX 2.01 235 W desktop power supply, May 1997",
  "h-486fan": "Intel 486DX2 retail aluminum heatsink and 40 mm fan, March 1992",
  "h-cnps9500": "Zalman CNPS9500 LED copper heatpipe cooler, January 2006",
  "n-3c503": "3Com EtherLink II (3C503) 8-bit ISA Ethernet card, March 1988",
  "sm-cray1mem": "Cray-1 1M-word (8 MB) 64-bit SECDED bipolar ECL memory, March 1976",
  "sm-cray2mem": "Cray-2 256M-word (2 GB) four-way interleaved DRAM memory, June 1985",
  "sm-ddrrdimm": "512 MB DDR-266 (PC2100R) registered ECC DIMM, May 2001",
  "sm-ddr2rdimm": "2 GB DDR2-400 (PC2-3200R) registered ECC DIMM, June 2004",
  "sm-ddr3lrdimm": "32 GB DDR3-1333 load-reduced DIMM (LRDIMM), March 2012",
  "sm-ddr4rdimm": "64 GB DDR4-2666 registered ECC DIMM, July 2017",
  "sm-optanepmem": "Intel Optane DC Persistent Memory (3D XPoint DIMM), April 2019",
  "disk1301": "IBM 1301 Disk Storage Unit (28 MB), June 1961",
  "disk2314": "IBM 2314 Direct Access Storage Facility (233 MB), April 1965",
  "disk3340": "IBM 3340 Direct Access Storage Facility (Winchester 30-30), March 1973",
  "disk3350": "IBM 3350 Direct Access Storage Facility (Madrid, 317.5 MB), July 1975",
  "ra81": "DEC RA81 456 MB SDI rack-mount disk drive, May 1982",
  "lto3": "LTO Ultrium 3 (400 GB native) tape cartridge, January 2005",
  "tcm3081": "IBM 3081 Thermal Conduction Module (water-cooled TCM), November 1980",
  "aisle92": "Hot aisle / cold aisle datacenter rack layout, June 1992",
  "psu550": "550 W EPS12V server rack power supply, April 2001",
  "l-10gbe": "Cisco Catalyst 6500 10GbE optical uplink module (802.3ae), June 2003",
  "m-cpq1": "Compaq Deskpro 386 32-bit system memory board (docs/hardware/board-memory-2026-12-03.md)",
  "m-cpq2": "Compaq Deskpro 386 32-bit system memory board (docs/hardware/board-memory-2026-12-03.md)",
  "m-cpq4": "Compaq Deskpro 386 4-8 MB piggyback memory board (docs/hardware/board-memory-2026-12-03.md)",
  "m-cpq8": "Compaq Deskpro 386 4-8 MB piggyback memory board (docs/hardware/board-memory-2026-12-03.md)",
  "m-a310-1": "Acorn Archimedes A310 stock 1 MB (docs/hardware/board-memory-2026-12-03.md)",
  "m-a310-4": "Acorn Archimedes A310 4 MB third-party upgrade (docs/hardware/board-memory-2026-12-03.md)",
  "m-a1200-chip": "Commodore Amiga 1200 2 MB Chip RAM (docs/hardware/board-memory-2026-12-03.md)",
  "m-a1200-fast4": "Amiga 1200 trapdoor Fast RAM card, 4 MB (docs/hardware/board-memory-2026-12-03.md)",
  "m-a1200-fast8": "Amiga 1200 trapdoor Fast RAM card, 8 MB (docs/hardware/board-memory-2026-12-03.md)",
  "cdu": "CoolIT Rack DCLC CHx650 coolant unit (docs/hardware/icons-gd51-2026-12-04.md)",
  "rack-4u8": "Super Micro SYS-4027GR-TR 4U 8-GPU server (mine rig room plan, Dec 3, 2026)",
  "rack-t8": "Rosewill R2030002-0118 8-GPU open-air frame (mine rig room plan, Dec 3, 2026)",
  "rack-t12": "Alphacool Mining Rig 12 (mine rig room plan, Dec 3, 2026)",
};
// D-1: the 26 finalized counterparts (Dec 9, 2026) win over the CSV.
// Rows look like: | id | game name | year | real counterpart |
const finalReal = {};
for (const line of fs.readFileSync(path.join(R, "docs/hardware/real-counterparts-2026-12-09.md"), "utf8").split("\n")) {
  const c = line.split("|").map((x) => x.trim());
  if (c.length >= 6 && /^[a-z0-9][\w.+-]*$/.test(c[1]) && /^\d{4}$/.test(c[3])) finalReal[c[1]] = c[4];
}
// Later parts: the RAM and chipset batch (20 from Grok's final approved list,
// 8 from docs/hardware/ram-chipset-2026-12-08.md, Dec 8, 2026) and the two
// Zaffre cards (docs/hardware/zaffre-gpus-2026-12-10.md, Dec 10, 2026).
const batchReal = {};
for (const file of ["ram-chipset-counterparts-2026-12-08.tsv", "chipset-counterparts-2026-12-08.tsv", "zaffre-counterparts-2026-12-10.tsv"]) {
  for (const line of fs.readFileSync(path.join(HERE, file), "utf8").split("\n")) {
    if (!line || line.startsWith("#") || line.startsWith("id\t")) continue;
    const [id, text] = line.split("\t");
    if (id && text) batchReal[id] = text;
  }
}
const counterpart = (id) => (finalReal[id] || real[id] || batchReal[id] || extraReal[id] || "unknown").replace(/\|/g, "/");

const UNITS = ["", "K", "M", "B", "T", "Qa", "Qi", "Sx", "Sp", "Oc", "No", "Dc"];
function money(n) { // same as gameConfig money()/fmt short
  if (n < 1000) return "$" + (Number.isInteger(n) ? n : n.toFixed(2));
  let tier = Math.max(1, Math.floor(Math.log10(n) / 3));
  let text = (n / 1000 ** tier).toFixed(2);
  if (Number(text) >= 1000) { tier += 1; text = (n / 1000 ** tier).toFixed(2); }
  return "$" + text + (UNITS[tier] ?? "");
}
const esc = (s) => String(s ?? "").replace(/\|/g, "\\|").replace(/\n/g, " ");

const BUS = { lpt: "printer port", serial: "serial port", midi: "MIDI", mac: "Macintosh serial port", s100: "S-100", apple: "Apple II slot", trs80: "Model I expansion", isa8: "8-bit ISA", isa16: "16-bit ISA", vlb: "VL-Bus", pci: "PCI", agp: "AGP", pcie: "PCI Express" };
const bn = (b) => (b == null ? null : BUS[b] || b);
const SOCK = F.SOCKET_NAMES || {};
const MEM = F.MEM_NAMES || {};
const FORM = F.FORM_NAMES || {};
const PORT = F.PORT_NAMES || {};
const FAC = Object.fromEntries(F.FACILITIES.map((f) => [f.id, f.name]));
const fitsName = (p) => (p.fits || []).map((f) => FAC[f] || f).join(", ");

function era(year) { const i = T.eraIndexForYear(year); return G.BUSINESSES[i].name; }
function eraYear(p) {
  const m = p.research && RM.RELEASE_MONTH[p.research];
  const mon = m ? RM.MONTH_NAMES[m - 1] + " " : "";
  return `${era(p.year)} / ${mon}${p.year}`;
}

function memSize(mb) { return mb >= 1024 ? `${mb / 1024} GB` : mb >= 1 ? `${mb} MB` : `${Math.round(mb * 1024)} KB`; }
function gbSize(gb) { return gb >= 1000 ? `${gb / 1000} TB` : gb >= 1 ? `${gb} GB` : `${Math.round(gb * 1000)} MB`; }

function keySpecs(p) {
  const s = [];
  const bench = (p.fits || []).includes("bench");
  s.push(`Fits: ${fitsName(p)}`);
  switch (p.kind) {
    case "board":
      s.push(`Socket: ${(SOCK[p.socket] || p.socket)}`);
      s.push(`Memory: ${MEM[p.mem] || p.mem}, ${p.slots} slots${p.memMax ? `, up to ${p.memMax} MT/s` : ""}`);
      if (p.gpuSlot && p.gpuSlot !== "none") s.push(`Graphics slot: ${/^agp-/.test(p.gpuSlot) ? "AGP " + p.gpuSlot.slice(4) + " V" : bn(p.gpuSlot)}${p.pcie ? ` (PCIe ${p.pcie}.0)` : ""}`);
      if (p.form) s.push(`Form: ${FORM[p.form] || p.form}`);
      break;
    case "cpu":
      s.push(`Socket: ${(p.sockets || [p.socket]).map((x) => SOCK[x] || x).join(", ")}`);
      if (p.cores) s.push(`Cores: ${p.cores}`);
      if (p.watts) s.push(`${p.watts} W`);
      if (p.unlocked) s.push("unlocked");
      break;
    case "fpu": s.push(`Math coprocessor: ${p.fpu}`); break;
    case "stick":
      s.push(`Type: ${MEM[p.mem] || p.mem}, ${memSize(p.mb)}${p.speed ? ` at ${p.speed} MT/s` : ""}`);
      if (p.only) s.push(`Only fits: ${p.only.join(", ")}`);
      break;
    case "cache": s.push(`${p.kb} KB cache`); if (p.slot) s.push(`Slot: ${p.slot}`); break;
    case "video":
      s.push(`Bus: ${bn(p.bus)}${p.pcie ? ` (PCIe ${p.pcie}.0)` : ""}`);
      if (p.plug && p.plug !== "none") s.push(`Power plug: ${p.plug}`);
      if (p.multi) s.push(`Multi-card: ${p.multi}`);
      break;
    case "accel": case "addin": case "sound": case "net":
      if (p.bus) s.push(`Bus: ${bn(p.bus)}`);
      break;
    case "modem": if (p.port) s.push(`Port: ${p.port}`); break;
    case "bridge": if (p.links) s.push(`Links: ${p.links.join(", ")}`); break;
    case "monitor": if (p.ports) s.push(`Inputs: ${p.ports.map((x) => PORT[x] || x).join(", ")}`); break;
    case "psu":
      if (p.supply) s.push(`${p.supply} W`);
      if (p.form) s.push(`Form: ${FORM[p.form] || p.form}`);
      break;
    case "case":
      if (p.form) s.push(`Form: ${FORM[p.form] || p.form}`);
      if (p.boards) s.push(`Boards: ${p.boards.map((x) => FORM[x] || x).join(", ")}`);
      break;
    case "cooler":
      if (p.sockets) s.push(`Sockets: ${p.sockets.map((x) => SOCK[x] || x).join(", ")}`);
      if (p.aio) s.push("AIO liquid");
      break;
    case "drive": case "media":
      if (p.iface) s.push(`Interface: ${p.iface}`);
      if (p.gb) s.push(gbSize(p.gb));
      break;
    case "server": case "tabulator":
      s.push(p.group === "rack" ? "Rack server" : "Machine-room computer");
      if (p.watts) s.push(p.group === "rack" ? `${p.watts} W` : `Generators needed: ${p.watts}`);
      if (p.coolant) s.push(`Coolant: ${p.coolant}`);
      if (p.diskGb) s.push(`Disk: ${gbSize(p.diskGb)}`);
      break;
    case "gpu":
      if (p.vram) s.push(`${p.vram} GB VRAM`);
      if (p.watts) s.push(`${p.watts} W`);
      break;
    case "frame": if (p.slots) s.push(`${p.slots} card slots`); break;
    case "ram": if (p.gb) s.push(`${p.gen || ""} ${p.gb} GB`.trim()); break;
    case "disk": if (p.gb) s.push(gbSize(p.gb)); break;
    case "link": if (p.mbps) s.push(`${p.mbps >= 1000 ? p.mbps / 1000 + " Gbit/s" : p.mbps + " Mbit/s"}`); break;
    case "cool": if (p.cool) s.push(`Cools ${p.cool} W`); if (p.coolant) s.push(`Coolant: ${p.coolant}`); break;
    case "power": if (p.power) s.push(`${p.power} W`); break;
    case "smem": case "scpu": case "saccel":
      s.push(`Server upgrade (${p.kind}), ${p.group === "rack" ? "rack" : "machine room"}`);
      if (p.boost) s.push(`+${Math.round(p.boost * 100)}%`);
      break;
  }
  // price
  let price = `Price: ${money(p.cost)} cash`;
  if (p.coef && p.coef !== 1 && !bench) price += ` (x${p.coef} per extra copy)`;
  s.push(price);
  if (p.spec) s.push(`Spec: ${p.spec}`);
  return s.map(esc).join("; ");
}

// icons
const used = new Map();
const allItems = [...F.PARTS, ...M.PERIPHERALS];
for (const p of allItems) { if (!used.has(p.icon)) used.set(p.icon, []); used.get(p.icon).push(p.id); }
const byHash = new Map();
for (const ic of used.keys()) {
  const f = `${R}/public${ic}`;
  if (!fs.existsSync(f)) continue;
  const h = crypto.createHash("md5").update(fs.readFileSync(f)).digest("hex");
  if (!byHash.has(h)) byHash.set(h, []);
  byHash.get(h).push(ic);
}
function iconCell(p) {
  const f = `${R}/public${p.icon}`;
  if (!p.icon || !fs.existsSync(f)) return "MISSING";
  const h = crypto.createHash("md5").update(fs.readFileSync(f)).digest("hex");
  const notes = [];
  const sameFile = used.get(p.icon).filter((x) => x !== p.id);
  if (sameFile.length) notes.push(`shared file with ${sameFile.join(", ")}`);
  const sameArt = (byHash.get(h) || []).filter((x) => x !== p.icon);
  if (sameArt.length) notes.push(`same art as ${sameArt.map((x) => x.replace("/icons/", "")).join(", ")}`);
  return `public${p.icon}` + (notes.length ? ` (${notes.join("; ")})` : "");
}

// museum rooms

const CATS = [
  ["CPUs", (p) => (p.fits || []).includes("bench") && ["cpu", "fpu"].includes(p.kind)],
  ["Boards", (p) => p.kind === "board"],
  ["Memory", (p) => ["stick", "cache"].includes(p.kind) || (p.kind === "ram" && !(p.fits || []).includes("bench"))],
  ["Graphics", (p) => (p.fits || []).includes("bench") && ["video", "accel", "bridge"].includes(p.kind)],
  ["Sound", (p) => p.kind === "sound"],
  ["Drives", (p) => p.kind === "drive" || p.kind === "disk"],
  ["Power", (p) => p.kind === "psu" || p.kind === "power"],
  ["Cases", (p) => p.kind === "case"],
  ["Cooling", (p) => p.kind === "cooler" || p.kind === "cool"],
  ["Monitors", (p) => p.kind === "monitor"],
  ["Network", (p) => ["net", "modem", "link"].includes(p.kind)],
  ["Server/Research Machines", (p) => ["server", "tabulator", "gpu", "frame", "smem", "scpu", "saccel"].includes(p.kind) && !(p.fits || []).includes("bench")],
  ["Other", (p) => ["addin", "media"].includes(p.kind)],
];
const assigned = new Set();
const sections = CATS.map(([name, fn]) => { const items = F.PARTS.filter((p) => !assigned.has(p.id) && fn(p)); items.forEach((p) => assigned.add(p.id)); return [name, items]; });
const leftover = F.PARTS.filter((p) => !assigned.has(p.id));

const HEAD = "| Part ID | Current Display Name | Real-World Counterpart | Era / Year | Key Specs, Slot/Socket & Price | Current Icon Filename |\n| --- | --- | --- | --- | --- | --- |";
const row = (p) => `| ${esc(p.id)} | ${esc(p.name)} | ${esc(counterpart(p.id))} | ${esc(eraYear(p))} | ${keySpecs(p)} | ${esc(iconCell(p))} |`;
const sortY = (a, b) => (a.year - b.year) || a.name.localeCompare(b.name);

let md = `# Current In-Game Hardware & Parts Catalog\n\n`;
md += `Source: ${hash}, generated ${when} by \`node scripts/catalog/gen.js\`\n\n`;
md += `Read-only inventory. Nothing in the game, repo or any branch was changed to make this file.\n\n`;
md += `## Totals\n\n| Category | Items |\n| --- | --- |\n`;
for (const [n, items] of sections) md += `| ${n} | ${items.length} |\n`;
md += `| Museum Items: keyboards and mice (museum-only) | ${M.PERIPHERALS.length} |\n`;
md += `| **Total unique items** | **${F.PARTS.length + M.PERIPHERALS.length}** |\n\n`;
md += `Every part in \`PARTS\` (facilities.js, which also spreads in all of BENCH_PARTS) is one of the ${F.PARTS.length} hardware parts above, and each is listed once. The Museum shows all ${F.PARTS.length} of them plus the ${M.PERIPHERALS.length} museum-only keyboards and mice (${F.PARTS.length + M.PERIPHERALS.length} exhibits).\n\n`;
md += `Category split: CPUs includes math coprocessors (fpu); Memory includes bench sticks, COAST cache modules, board-only memory upgrades and the mine/cluster memory sticks; Graphics is the bench video cards, 3D add-in accelerators and multi-card bridges; Drives is bench hard drives/SSDs plus server storage; Network includes modems and server/cluster network gear; Server/Research Machines is the machine-room and rack servers, the starter tabulator, mine/cluster compute cards, mining frames and server upgrades; Other is bench expansion cards and storage media (floppy, tape, optical).\n\n`;
md += `## Source files used\n\n- src/lib/facilities.js (\`PARTS\`, \`FACILITIES\`, \`SOCKET_NAMES\`, \`MEM_NAMES\`, \`FORM_NAMES\`)\n- src/lib/benchParts.js (all \`BENCH_*\` part lists)\n- src/lib/museum.js (\`PERIPHERALS\`, \`WINGS\`, \`ROOMS\`)\n- src/lib/itemInfo.js (item info text; no separate part list)\n- src/lib/eraYear.js, src/lib/techFog.js, src/lib/gameConfig.js (\`BUSINESSES\` era names and years)\n- src/lib/releaseMonths.js (release month)\n- public/icons/** (icon files on disk)\n- Real-world counterparts: docs/hardware/real-counterparts-2026-12-09.md (the 26 finalized rows, which win), scripts/catalog/real-specs-2026-12-03.csv (Dec 3 real-specs audit), docs/hardware/board-memory-2026-12-03.md, docs/hardware/icons-gd51-2026-12-04.md, the mine rig room plan (Dec 3, 2026)\n\n`;
md += `Column notes: Era = the earliest ladder era at which the company's year reaches the part's year (\`eraIndexForYear\`); month shown when releaseMonths.js has one for the part's research. Price = base cost of the first copy in cash ($), as \`part.cost\`; facility parts then scale by \`coef\` for each extra copy (bench parts are bought once). Icon = the \`icon\` field the game renders; "shared file" = another part points at the same file; "same art" = a different file with identical bytes.\n\n`;

for (const [n, items] of sections) {
  md += `## ${n} (${items.length})\n\n${HEAD}\n`;
  for (const p of [...items].sort(sortY)) md += row(p) + "\n";
  md += "\n";
}
if (leftover.length) { md += `## Unassigned (${leftover.length})\n\n${HEAD}\n`; for (const p of leftover.sort(sortY)) md += row(p) + "\n"; md += "\n"; }

// museum items
const MH = "| Part ID | Current Display Name | Real-World Counterpart | Era / Year | Key Specs, Slot/Socket & Price | Current Icon Filename |\n| --- | --- | --- | --- | --- | --- |";
md += `## Museum Items (${M.PERIPHERALS.length} museum-only; ${F.PARTS.length + M.PERIPHERALS.length} exhibits in total)\n\n`;
md += `The Museum has no separate art: each exhibit shows the item's own icon (\`item.icon\`), as a silhouette when locked. Below are the museum-only exhibits (keyboards and mice, \`PERIPHERALS\` in museum.js). They are view-only, so they have no price.\n\n${MH}\n`;
for (const p of [...M.PERIPHERALS].sort(sortY)) {
  md += `| ${esc(p.id)} | ${esc(p.name)} | ${esc(counterpart(p.id))} | ${esc(eraYear(p))} | ${esc(p.kind === "keyboard" ? "Keyboard" : "Mouse")}; Museum only (not buyable); Spec: ${esc(p.spec)} | ${esc(iconCell(p))} |\n`;
}
md += `\n### Museum rooms and exhibit counts\n\n| Wing | Room | Exhibits |\n| --- | --- | --- |\n`;
for (const r of M.ROOMS) { const w = M.WINGS.find((w) => w.id === r.wing); md += `| ${w.name} | ${r.name} | ${M.roomItems(r.id).length} |\n`; }
md += `| HISTORY CARDS | (history wing) | not a hardware list |\n| RECORDS | (records wing) | not a hardware list |\n\n`;
const dec = M.museumDecades();
md += `Decade chips: ${dec.map((d) => d + "s").join(", ")}.\n\n`;

// data notes
const notes = [];
const missing = allItems.filter((p) => !p.icon || !fs.existsSync(`${R}/public${p.icon}`));
notes.push(`Missing icon files: ${missing.length ? missing.map((p) => p.id).join(", ") : "none (every item's icon file exists on disk)"}.`);
const sharedFile = [...used.entries()].filter(([, v]) => v.length > 1);
notes.push(`Parts sharing one icon file: ${sharedFile.map(([k, v]) => `${v.join(" + ")} -> ${k.replace("/icons/", "")}`).join("; ") || "none"}.`);
const dupArt = [...byHash.values()].filter((v) => v.length > 1);
notes.push(`Different icon files with identical art (${dupArt.length} groups): ${dupArt.map((v) => v.map((x) => x.replace("/icons/", "")).join(" = ")).join("; ")}.`);
const names = {};
for (const p of allItems) (names[p.name.toLowerCase()] ||= []).push(p);
const dups = Object.values(names).filter((v) => v.length > 1);
notes.push(`Duplicate display names (${dups.length}): ${dups.map((v) => `"${v[0].name}" = ${v.map((p) => `${p.id} (${fitsName(p)})`).join(" + ")}`).join("; ")}.`);
const noy = allItems.filter((p) => !Number.isFinite(p.year));
notes.push(`Items with no year: ${noy.length ? noy.map((p) => p.id).join(", ") : "none"}.`);
const unk = allItems.filter((p) => counterpart(p.id) === "unknown");
notes.push(`Real-world counterpart "unknown" (${unk.length}): ${unk.map((p) => `${p.id} "${p.name}"`).join("; ") || "none"}.`);
const epic = allItems.filter((p) => /Epic/.test(p.name));
if (epic.length) notes.push(`In-game parody name ${epic.map((p) => `${p.id} "${p.name}"`).join(", ")} keeps "Epic"; the real chip line in the real-world counterpart column is spelled AMD EPYC (Dec 3 real-specs CSV fixed Dec 8, 2026).`);
const audit = B.AUDIT_PARTS ? [...B.AUDIT_PARTS] : [];
notes.push(`AUDIT_PARTS (benchParts.js): ${audit.length} parts added from the 2026 hardware audits; the code comment says their icons are first drafts (placeholders until a reference-photo detail pass).`);
notes.push("Era labels follow `eraIndexForYear` in techFog.js: the earliest ladder era whose company year covers the part's year. The ladder is not strictly chronological (material rows such as Integrated Circuits sit before computing rows, and some older rows come late), so some labels look off: e.g. the 1974 Chipwright 8080 shows Home Computers (Microprocessors is 1971, and the next row, Home Computers, is 1977), and the 1963 keyboard shows Integrated Circuits (1965; Minicomputers, also 1965, follows it).");
md += `## Data notes\n\n` + notes.map((n) => `- ${n}`).join("\n") + "\n";

const out = process.env.OUT || path.join(R, "docs", "catalog", "hardware-catalog.md");
fs.mkdirSync(path.dirname(out), { recursive: true });
fs.writeFileSync(out, md);
console.log(sections.map(([n, i]) => `${n}:${i.length}`).join(" | "), "| museum-only:", M.PERIPHERALS.length, "| leftover:", leftover.length, "| parts:", F.PARTS.length);
console.log(notes.join("\n"));
