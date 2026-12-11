// Maker names are parodies: no real company names on parts or machine spec
// lines, and none of the old near-copy spellings left anywhere players read.
// Model numbers may stay (Amiga 500, PowerEdge 2950); trademarked product
// lines get parody names too (owner, Dec 8, 2026: Blare, Rayon, Raster Link,
// ROC Swift, WiseMouse).
import { test } from "node:test";
import assert from "node:assert/strict";

const MODULES = ["benchParts", "facilities", "research", "museum", "machineSpecs", "generations", "howto", "glossary", "itemInfo"];

const REAL_COMPANIES = [
  "IBM", "Cray", "DEC", "Intel", "AMD", "NVIDIA", "Nvidia", "Compaq", "Dell", "SGI", "Silicon Graphics", "Fujitsu", "NEC", "Google",
  "Motorola", "Samsung", "Corsair", "Cisco", "Microsoft", "Atari", "Sony", "Apple", "Commodore", "Seagate", "Western Digital",
  "Logitech", "Razer", "Creative Labs", "Calxeda", "Hewlett", "HPE", "Sun Microsystems", "Tandem", "NetApp", "Cerebras",
  "RCA", "Mellanox", "Rosewill", "Alphacool", "Super Micro", "Supermicro", "CoolIT", "Vertiv", "Motivair", "Texas Instruments", "Zilog", "Cyrix", "Ampere", "Thinking Machines", "Control Data", "CDC", "Ferranti",
  // Dec 8, 2026 (RAM and chipset pass): the Sequel Cube's real maker, and the
  // real company once named Sequel.
  "NeXT", "Sequent",
  // Dec 10, 2026 (Zaffre GPUs): the real maker and real chip brands behind
  // the Zaffre 280X Noxic and the Zaffre 6900 XT Noxic.
  "Sapphire", "ATI", "Radeon",
];
// Real product lines behind parts of the RAM and chipset pass: none may
// show anywhere players read (the kit is "Vendetta"; the Cube's screen is a
// plain grayscale display).
const REAL_LINES = ["Vengeance", "NeXTcube", "NeXTstation", "NeXTbus", "MegaPixel",
  // Dec 10, 2026: Sapphire's Toxic edition is "Noxic" in the game.
  "Toxic"];
// Earlier parody spellings, too close to the real names (renamed Nov 2026).
const OLD_NEAR_COPIES = ["Creatix", "Corsar", "Motorala", "Samsong", "NEZ", "Mitts", "Cyrus", "Atarri", "Macrohard", "Lyan Lee", "Hays", "Fujitsa", "Fractel", "Western Data", "Tsang", "Rowland", "Noctuo", "NZXZ", "Logitek", "Arem", "Akorn", "Abyte", "TriCom", "Texan Instruments", "Sinclare", "Moss", "Melanox", "Happaug", "Diamant", "Ensonix", "Amstrid", "VideoLogique", "Viatek", "Thermaltech", "Sonee", "Razor", "Quantim", "Purely", "NextGen", "Matrix", "Ioma", "Ess Three", "Elgatto", "EMZ", "Backblayz", "Arktik", "Antek", "Adapto", "Zalmon", "Xerux", "Wootin", "Votrix", "Vidix", "Teletipe", "SynOptix", "SyQuist", "Sugart", "Stanfield", "Silverstoner", "Scythie", "Rodima", "Promys", "Plantronix", "Osbourne", "Orchis", "OXZ", "Novel", "Novacion", "M&Arr", "Maxtel", "Linksis", "Leer Siegel", "Imsy", "Imagin", "Hite", "Herakles", "Gravitas", "Gatewey", "EVGO", "DFX", "Cromecco", "Covax", "Connor", "Centaurus", "Bigfeet", "Auzentek", "Asetech", "Aquanta", "Alienwhere", "Agea", "AdLab", "ASD", "Calxedon", "Amperion", "Sysco", "Kalpanna", "Cerebrus", "Tandum", "Fusionio", "NetApt", "ClearSpead", "RLZ", "APZ", "StorageTec", "Caterpiller", "Open Compute", "US Robots", "Chips & Technix", "Rendix", "Processor Techne", "Media Visia", "Danger Din", "Alpha Novatek",
  // Swapped after a name check found real companies with these names.
  "4Com", "R&M", "Videon", "Eastern Digital", "Adaptix", "SynapTix", "Viaduct", "Quantro", "S-Cubed", "Vast Research", "Voxtra", "APX Power", "Relax Technologies",
  // Dec 5, 2026: one letter off Alpicool (a registered trademark), and close to Rosewill.
  "Alpincool", "Reedwill",
  // Dec 8, 2026: real product lines replaced by parody ones (icon batch 3).
  "ROG Swift", "Blaster", "Radeon", "NVLink", "IntelliMouse",
  // Dec 8, 2026: the second product-line pass (Model M stays: a generic model name).
  "BlackWidow", "DeathAdder", "Magic Keyboard", "MouseMan", "Superlight", "SLI", "CrossFire",
  // Dec 8, 2026: board product lines (batch 3b boards).
  "Crosshair", "Dark Hero", "Zenith Extreme", "Classified", "LanParty", "nForce", "nForce2", "nForce3", "nForce4"];

const words = (list) => new RegExp(`(?<![A-Za-z0-9])(${list.map((w) => w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("|")})(?![A-Za-z0-9])`);
const REAL = words(REAL_COMPANIES);
const OLD = words(OLD_NEAR_COPIES);

async function strings() {
  const out = [];
  const seen = new Set();
  const walk = (v, path, key) => {
    if (v == null) return;
    if (typeof v === "string") return out.push({ path, key, text: v });
    if (typeof v !== "object" || seen.has(v)) return;
    seen.add(v);
    for (const [k, x] of Object.entries(v)) if (typeof x !== "function") walk(x, `${path}.${k}`, k);
  };
  for (const m of MODULES) walk(await import(`../../src/lib/${m}.js`), m, "");
  return out;
}

test("part names and machine spec lines name no real company", async () => {
  const bad = (await strings()).filter((s) => (s.key === "name" || s.key === "real") && REAL.test(s.text));
  assert.deepEqual(bad.map((s) => `${s.path}: ${s.text}`), []);
});

test("none of the old near-copy maker names is left", async () => {
  // D-12 (Andrew, Dec 10, 2026): the board `chipset` field holds the REAL chipset code,
  // so it may say nForce / SLI; display names and spec text keep the parody.
  const bad = (await strings()).filter((s) => OLD.test(s.text) && s.key !== "chipset");
  assert.deepEqual(bad.map((s) => `${s.path}: ${s.text}`), []);
});

test("the RAM and chipset pass names no real product line", async () => {
  const LINES = words(REAL_LINES);
  const bad = (await strings()).filter((s) => LINES.test(s.text));
  assert.deepEqual(bad.map((s) => `${s.path}: ${s.text}`), []);
});

test("D-12: the chipset field uses real codes; display names keep the parody", async () => {
  const { BENCH_BOARDS } = await import("../../src/lib/benchParts.js");
  const by = Object.fromEntries(BENCH_BOARDS.map((b) => [b.id, b]));
  assert.equal(by["b-nf3gb"].chipset, "nForce3 250Gb");
  assert.equal(by["b-nf3gb"].name, "Raster nFuse3 250Gb board");
  assert.equal(by["b-nf3"].chipset, "nForce3 Ultra");
  assert.equal(by["b-nf3"].name, "Raster nFuse3 Ultra board");
  const names = (await strings()).filter((s) => s.key === "name" && /nForce/.test(s.text));
  assert.deepEqual(names, []);
});
