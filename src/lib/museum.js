// The Hardware Museum: every piece of hardware in the game, plus keyboards
// and mice that are only exhibits, sorted into wings and rooms. View-only:
// nothing here changes the game.
import { PARTS, partOpen, partRetired } from "./facilities.js";
import { playerYear } from "./eraYear.js";

// Keyboards and mice: how they changed over the years. They open when the
// player's year reaches theirs. Company names are parody; model names,
// years and details are real.
export const PERIPHERALS = [
  { id: "kb-asr33", kind: "keyboard", name: "Teletypo Model 33 ASR", year: 1963, spec: "1963: a printing terminal with a paper-tape punch; many early computers were run from one." },
  { id: "kb-modelf", kind: "keyboard", name: "Inland Model F", year: 1981, spec: "1981: the PC's first keyboard, buckling springs under every key, 83 keys." },
  { id: "kb-modelm", kind: "keyboard", name: "Inland Model M", year: 1985, spec: "1985: Inland's Model M family began; from 1986 the PC AT and XT shipped with the 101-key layout most keyboards still follow, built like a tank." },
  { id: "kb-extended", kind: "keyboard", name: "Orchard Extended Keyboard", year: 1987, spec: "1987: a heavy, loved keyboard on the Desktop Bus." },
  { id: "kb-natural", kind: "keyboard", name: "Microsquish Natural Keyboard", year: 1994, spec: "1994: split down the middle and tilted to ease the wrists." },
  { id: "kb-g15", kind: "keyboard", name: "Logiclick G15", year: 2005, spec: "2005: a gaming keyboard with a small screen above the keys." },
  { id: "kb-blackwidow", kind: "keyboard", name: "Lazer Redback", year: 2010, spec: "2010: brought clicky mechanical switches back to the shops." },
  { id: "kb-k70", kind: "keyboard", name: "Coresail K70", year: 2013, spec: "2013: an aluminium plate with a light under every key." },
  { id: "kb-magic", kind: "keyboard", name: "Orchard Wonder Keyboard", year: 2015, spec: "2015: thin, wireless and charged over its cable." },
  { id: "kb-60he", kind: "keyboard", name: "Hooting 60HE", year: 2022, spec: "2022: magnetic switches that sense how far each key is pressed." },
  { id: "ms-wooden", kind: "mouse", name: "Stanbridge wooden mouse", year: 1964, spec: "1964: a wooden box on two metal wheels, built by Engelbart's team; shown to the public on 9 December 1968." },
  { id: "ms-alto", kind: "mouse", name: "Copyrox Alto mouse", year: 1973, spec: "1973: three buttons, for the first computer with windows on its screen." },
  { id: "ms-lisa", kind: "mouse", name: "Orchard Lisa mouse", year: 1983, spec: "1983: one button and a ball, for an office computer that cost $9,995." },
  { id: "ms-green", kind: "mouse", name: "Microsquish Mouse", year: 1983, spec: "1983: two green buttons, sold on a card for the PC." },
  { id: "ms-mouseman", kind: "mouse", name: "Logiclick MouseMarshal", year: 1990, spec: "1990: shaped to the right hand, three buttons." },
  { id: "ms-intellimouse", kind: "mouse", name: "Microsquish WiseMouse", year: 1996, spec: "1996: put a scroll wheel between the buttons." },
  { id: "ms-optical", kind: "mouse", name: "Microsquish WiseMouse Optical", year: 2000, spec: "2000: a red light and a tiny camera instead of a ball to clean." },
  { id: "ms-mx518", kind: "mouse", name: "Logiclick MX518", year: 2005, spec: "2005: a gaming mouse with a button to change its speed." },
  { id: "ms-deathadder", kind: "mouse", name: "Lazer DoomAdder", year: 2006, spec: "2006: a shape so well liked it was sold for well over a decade." },
  { id: "ms-superlight", kind: "mouse", name: "Logiclick G Pro X Featherweight", year: 2020, spec: "2020: wireless and only 63 grams." },
].map((p) => ({ ...p, icon: `/icons/museum/${p.id}.png`, museumOnly: true }));

// Workstations that are only exhibits (RAM and chipset pass, Dec 8, 2026):
// their CPUs (SPARC, MIPS) have no bench board, so they hang in the
// MOTHERBOARDS room and open when the player's year reaches theirs. Each has
// its v5 SotN picture at /icons/bench/<id>.png (drawn Dec 13, 2026).
export const MUSEUM_BOARDS = [
  { id: "b-ss1", kind: "board", name: "Sunrise SPARCstation 1", year: 1989, spec: "1989: a 20 MHz SPARC chip and up to 64 MB on 30-pin SIMMs fitted in fours, in a flat pizza-box case; a Unix workstation on a desk." },
  { id: "b-indigo2", kind: "board", name: "Silicon Pictures Indigo2", year: 1992, spec: "1992: a MIPS R4000 and twelve 72-pin SIMM slots filled in fours, in a teal desktop case built for 3D graphics work." },
  { id: "b-indy", kind: "board", name: "Silicon Pictures Indy", year: 1993, spec: "1993: a 100 MHz MIPS R4000PC, 16 or 32 MB to start and up to 256 MB, and a video camera on top as standard; the low-cost graphics workstation." },
].map((p) => ({ ...p, icon: `/icons/bench/${p.id}.png`, museumOnly: true }));

// The supplies that came inside the first home computers (Andrew, Nov 29,
// 2026: museum entries only, no spare supply unlock). They used to be POWER
// research rows that cost R&D and opened nothing. Now they hang in the POWER
// SUPPLIES room and go on display when the player's year reaches theirs. Each
// keeps its existing v5 picture from /icons/research/.
export const MUSEUM_SUPPLIES = [
  { id: "pwr-altair", kind: "psu", name: "Mighty Systems Altair 8800 linear supply", year: 1975, spec: "1975: three transformers: +8 V at 8 A and ±16 V, unregulated, about 85 W; each card regulates its own. It came inside the Altair 8800 cabinet." },
  { id: "pwr-holt", kind: "psu", name: "Orchard II switching supply", year: 1977, spec: "1977: Rod Holt's fanless flyback design: +5 V at 2.5 A, +12 V at 1.5 A, -5 V and -12 V, 38 W in use. It came inside the Orchard II." },
  { id: "pwr-trs80", kind: "psu", name: "Radio Shed Model I supply", year: 1977, spec: "1977: an external brick: 14 V AC at 1 A and 19.8 V DC at 350 mA; the keyboard unit makes +5, +12 and -5 V. It came with the Model I." },
].map((p) => ({ ...p, icon: `/icons/research/${p.id}.png`, museumOnly: true }));

const benchKinds = (...kinds) => (p) => (p.fits || []).includes("bench") && kinds.includes(p.kind);

// Compact section-bar labels. PERIPHERALS is abbreviated so four tabs fit
// a 360px phone without clipping (COMPUTERS and PERIPHERALS both
// abbreviate); room names stay full and scroll.
export const WING_TAB = {
  computers: "COMP.",
  parts: "PARTS",
  peripherals: "PERIPH.",
  history: "HISTORY",
};


export const WINGS = [
  {
    id: "computers",
    name: "COMPUTERS & SERVERS",
    rooms: [
      { id: "rooms", name: "MACHINE ROOMS", match: (p) => (p.kind === "server" || p.kind === "tabulator") && p.group === "room" },
      { id: "racks", name: "RACK SERVERS", match: (p) => p.kind === "server" && p.group === "rack" },
      { id: "compute", name: "COMPUTE CARDS", match: (p) => p.kind === "gpu" },
      { id: "frames", name: "MINING FRAMES", match: (p) => p.kind === "frame" },
      { id: "upgrades", name: "SERVER UPGRADES", match: (p) => ["smem", "scpu", "saccel"].includes(p.kind) },
      { id: "store", name: "SERVER STORAGE", match: (p) => p.kind === "disk" },
      { id: "links", name: "NETWORKS", match: (p) => p.kind === "link" },
      { id: "plant", name: "POWER & COOLING", match: (p) => !!p.fits && !p.fits.includes("bench") && ["power", "cool", "ram"].includes(p.kind) },
    ],
  },
  {
    id: "parts",
    name: "PC PARTS",
    rooms: [
      { id: "boards", name: "MOTHERBOARDS", match: (p) => benchKinds("board")(p) || (p.museumOnly && p.kind === "board") },
      { id: "cpus", name: "CPUS", match: benchKinds("cpu", "fpu") },
      { id: "memory", name: "MEMORY", match: benchKinds("stick", "cache") },
      { id: "graphics", name: "GRAPHICS", match: benchKinds("video", "bridge", "accel") },
      { id: "displays", name: "DISPLAYS", match: benchKinds("monitor") },
      { id: "sound", name: "SOUND", match: benchKinds("sound") },
      { id: "cards", name: "EXPANSION CARDS", match: benchKinds("addin") },
      { id: "power", name: "POWER SUPPLIES", match: (p) => benchKinds("psu")(p) || (p.museumOnly && p.kind === "psu") },
      { id: "cases", name: "CASES", match: benchKinds("case") },
      { id: "drives", name: "DRIVES", match: benchKinds("drive") },
      { id: "media", name: "STORAGE MEDIA", match: benchKinds("media") },
      { id: "network", name: "NETWORK", match: benchKinds("net", "modem") },
      { id: "cooling", name: "COOLING", match: benchKinds("cooler") },
    ],
  },
  {
    id: "peripherals",
    name: "PERIPHERALS",
    rooms: [
      { id: "keyboards", name: "KEYBOARDS", match: (p) => p.kind === "keyboard" },
      { id: "mice", name: "MICE", match: (p) => p.kind === "mouse" },
    ],
  },
  { id: "history", name: "HISTORY CARDS", rooms: [] },
  { id: "records", name: "RECORDS", rooms: [] },
];

// The maker is the parody brand at the front of the name ("Coresail K70").
// Generic names ("ATX mid-tower", "Tape drive") have none.
const GENERIC = new Set(["AT", "ATX", "Airflow", "Baby", "Beowulf", "Blu-ray", "Case", "Chilled-water", "Clip-on", "Direct", "Fluorinert", "Free-air", "Freon", "HD", "Hot-aisle", "Immersion", "Mesh", "Micro-ATX", "Mini-ITX", "Motor-generator", "Rack", "Room", "Slot", "Standby", "Tape", "Tower"]);
const TWO_WORD = ["Avenue Electronics", "Chips & Dips", "Command Data", "Mesa Design", "Plus Developmint", "Tensor Foundry", "Leer Seagull", "Processed Technology", "Sugar Micro", "Taxes Instruments", "Beta Nova", "Be Calm", "Cooler Mister", "Danger Lair", "S-Squared", "Lion Li", "Media Mirage", "Spectral 3D", "Radio Shed", "Silicon Pictures", "Thinking Engines", "Tortoise Beach", "Uncle Sam Robotics", "Wayward Digital", "Fracture Design", "Mighty Systems", "Frisco Systems", "Moth Tech", "Zeng Labs", "Pristine Storage", "Emcee Storage", "Rodeo Drives", "Pinky Promise", "OCD Storage", "El Perro", "Sasquatch Networks", "Ad Libitum", "Aster Research", "Chillax Technologies", "Upsy Daisy", "Open Hardware Commons", "Comet Arcade", "Tricycle Networks", "Mod Squad", "Viable Chips"];
// Makers whose one word starts with a digit or holds "&" (none at the moment).
const ODD_ONE_WORD = [];
export function makerOf(item) {
  const name = String(item.name || "");
  const two = TWO_WORD.find((b) => name.startsWith(`${b} `));
  if (two) return two;
  const first = name.split(" ")[0];
  if (ODD_ONE_WORD.includes(first)) return first;
  if (GENERIC.has(first) || !name.includes(" ")) return null;
  return /^[A-Z][a-z]/.test(first) || /^[A-Z]{2,}[a-z]*$/.test(first) ? first : null;
}

// One exhibit: on the bench or in a plant now, researched (open to buy),
// out of production, or still locked.
export function exhibitStatus(state, item) {
  if (item.museumOnly) return playerYear(state) >= item.year ? "seen" : "locked";
  const facilities = state?.facilities || {};
  const owned = Object.values(facilities).some((counts) => (counts?.[item.id] || 0) > 0);
  if (owned) return "owned";
  if (partRetired(state, item)) return "retired";
  if (partOpen(state, item)) return "open";
  return "locked";
}

export const STATUS_LABEL = { owned: "IN USE", open: "RESEARCHED", retired: "OUT OF PRODUCTION", seen: "ON DISPLAY", locked: "LOCKED" };

export function roomItems(roomId) {
  for (const wing of WINGS) {
    const room = wing.rooms.find((r) => r.id === roomId);
    if (room) return [...PARTS, ...PERIPHERALS, ...MUSEUM_BOARDS, ...MUSEUM_SUPPLIES].filter((p) => !p.soon && room.match(p)).sort((a, b) => a.year - b.year);
  }
  return [];
}

// Exhibits for a room with their status, filtered by decade and maker.
// reached: only pieces from decades the player has reached (the counts on a
// fresh 1800s save don't tell how much later eras hold; Dec 30, 2026).
export function roomExhibits(state, roomId, { decade = null, maker = null, reached = false } = {}) {
  return roomItems(roomId)
    .map((item) => ({ item, status: exhibitStatus(state, item), decade: Math.floor(item.year / 10) * 10, maker: makerOf(item) }))
    .filter((e) => (decade == null || e.decade === decade) && (maker == null || e.maker === maker) && (!reached || decadeReached(state, e.decade)));
}

export function roomCounts(state, roomId, { decade = null, reached = false } = {}) {
  const all = roomExhibits(state, roomId, { decade, reached });
  return { found: all.filter((e) => e.status !== "locked").length, total: all.length };
}

export function wingCounts(state, wing, { decade = null, reached = false } = {}) {
  return wing.rooms.reduce(
    (sum, room) => {
      const c = roomCounts(state, room.id, { decade, reached });
      return { found: sum.found + c.found, total: sum.total + c.total };
    },
    { found: 0, total: 0 },
  );
}

// Every hardware exhibit (parts, peripherals and the Museum-only
// workstations, nothing still "coming soon").
export function allExhibits() {
  return [...PARTS.filter((p) => !p.soon), ...PERIPHERALS, ...MUSEUM_BOARDS, ...MUSEUM_SUPPLIES];
}

// Decade chips run from the earliest exhibit through the latest, inclusive,
// so empty decades in the middle (the 1940s today) stay visible as gaps.
export function museumDecades() {
  const years = allExhibits().map((p) => p.year).filter((y) => Number.isFinite(y));
  if (!years.length) return [];
  const min = Math.floor(Math.min(...years) / 10) * 10;
  const max = Math.floor(Math.max(...years) / 10) * 10;
  const out = [];
  for (let d = min; d <= max; d += 10) out.push(d);
  return out;
}

export function decadeOf(year) {
  return Math.floor(year / 10) * 10;
}

// A decade the player's calendar has reached (playerYear). Later decades show
// "LATER" with no count in the Museum, and their pieces stay silhouettes.
export function decadeReached(state, decade) {
  return decade <= decadeOf(playerYear(state));
}

export function exhibitsInDecade(decade) {
  return allExhibits().filter((p) => decadeOf(p.year) === decade);
}

export function decadeCounts(state, decade) {
  const items = exhibitsInDecade(decade);
  return { found: items.filter((p) => exhibitStatus(state, p) !== "locked").length, total: items.length };
}

// YEAR (oldest first, the default) or OWNED FIRST (found, then locked).
export function sortExhibits(exhibits, sort = "year") {
  const list = [...exhibits];
  if (sort === "owned") {
    list.sort((a, b) => Number(a.status === "locked") - Number(b.status === "locked") || a.item.year - b.item.year || a.item.name.localeCompare(b.item.name));
  } else {
    list.sort((a, b) => a.item.year - b.item.year || a.item.name.localeCompare(b.item.name));
  }
  return list;
}

export function roomHasNew(state, roomId, viewed, { decade = null } = {}) {
  const seen = new Set(viewed || []);
  return roomExhibits(state, roomId, { decade }).some((e) => e.status !== "locked" && !seen.has(e.item.id));
}

export function wingHasNew(state, wing, viewed, { decade = null } = {}) {
  return (wing.rooms || []).some((room) => roomHasNew(state, room.id, viewed, { decade }));
}

// Decades and makers in a room, for the filter chips. Makers come only from
// exhibits already found, so a filter never gives away a locked one.
export function roomFilters(state, roomId) {
  const all = roomExhibits(state, roomId);
  const decades = [...new Set(all.map((e) => e.decade))].sort((a, b) => a - b);
  const makers = [...new Set(all.filter((e) => e.status !== "locked" && e.maker).map((e) => e.maker))].sort();
  return { decades, makers };
}

// Room badges: a room is complete when every exhibit in it is found.
// Checked every tick for the badges, so cached until what it depends on
// (research, the player's year, parts held) changes.
const completeCache = new Map();
export function roomComplete(state, roomId) {
  const sig = `${(state?.techDone || []).join(",")}|${playerYear(state)}|${Object.values(state?.facilities || {})
    .map((c) => Object.keys(c || {}).filter((k) => c[k] > 0).join(","))
    .join(";")}`;
  const hit = completeCache.get(roomId);
  if (hit && hit.sig === sig) return hit.done;
  const c = roomCounts(state, roomId);
  const done = c.total > 0 && c.found === c.total;
  completeCache.set(roomId, { sig, done });
  return done;
}
export const ROOMS = WINGS.flatMap((w) => w.rooms.map((r) => ({ ...r, wing: w.id })));

// Today in history: real launch days of pieces in the museum.
export const LAUNCH_DAYS = [
  { id: "ms-wooden", date: "1968-12-09", text: "the wooden mouse was shown to the public for the first time" },
  { id: "ms-alto", date: "1973-03-01", text: "the first Copyrox Alto worked, with its three-button mouse" },
  { id: "b-orchard2", date: "1977-06-10", text: "the Orchard II began shipping" },
  { id: "b-5150", date: "1981-08-12", text: "the Inland PC was announced" },
  { id: "kb-modelf", date: "1981-08-12", text: "the Model F keyboard arrived with the Inland PC" },
  { id: "ms-lisa", date: "1983-01-19", text: "the Orchard Lisa and its mouse were announced" },
  { id: "c-586", date: "1993-03-22", text: "the Chipwright 586 launched" },
  { id: "v-gf256", date: "1999-10-11", text: "the Raster 256 went on sale" },
  { id: "c-a64", date: "2003-09-23", text: "the Alder 64 brought 64-bit to home PCs" },
  { id: "c-e6600", date: "2006-07-27", text: "the Chipwright E6600 and its dual-core family launched" },
  { id: "v-8800", date: "2006-11-08", text: "the Raster 8800 launched" },
  { id: "c-i7920", date: "2008-11-17", text: "the Chipwright i7-920 launched" },
  { id: "v-5870", date: "2009-09-23", text: "the Artix 5870 launched" },
  { id: "v-gtx680", date: "2012-03-22", text: "the Raster GTX 680 launched" },
  { id: "v-290x", date: "2013-10-24", text: "the Alder 290X launched" },
  { id: "v-gtx980", date: "2014-09-18", text: "the Raster GTX 980 launched" },
  { id: "c-6700k", date: "2015-08-05", text: "the Chipwright i7-6700K launched" },
  { id: "v-1080", date: "2016-05-27", text: "the Raster 1080 went on sale" },
  { id: "c-1800x", date: "2017-03-02", text: "the Alder 1800X went on sale" },
  { id: "v-vega64", date: "2017-08-14", text: "the Alder Vega 64 went on sale" },
  { id: "v-2080", date: "2018-09-20", text: "the Raster 2080 went on sale" },
  { id: "c-9900k", date: "2018-10-19", text: "the Chipwright i9-9900K went on sale" },
  { id: "raster3090", date: "2020-09-24", text: "the Raster 3090 went on sale" },
  { id: "c-5950x", date: "2020-11-05", text: "the Alder 5950X went on sale" },
  { id: "v-4090", date: "2022-10-12", text: "the Raster 4090 went on sale" },
  { id: "c-14900k", date: "2023-10-17", text: "the Chipwright i9-14900K went on sale" },
];

// The launch days that fall on today's date, or the next ones coming up.
// A piece the player hasn't found shows only its year.
export function todayInHistory(state, now = Date.now()) {
  const d = new Date(now);
  const md = (m, day) => m * 100 + day;
  const today = md(d.getMonth() + 1, d.getDate());
  const days = LAUNCH_DAYS.map((x) => {
    const [y, m, day] = x.date.split("-").map(Number);
    const item = [...PARTS, ...PERIPHERALS].find((p) => p.id === x.id);
    return { ...x, year: y, month: m, day, md: md(m, day), item };
  }).filter((x) => x.item);
  const hits = days.filter((x) => x.md === today);
  const pick = hits.length ? hits : (() => {
    const ahead = days.filter((x) => x.md > today).sort((a, b) => a.md - b.md);
    const next = ahead.length ? ahead[0].md : Math.min(...days.map((x) => x.md));
    return days.filter((x) => x.md === next);
  })();
  return {
    today: hits.length > 0,
    entries: pick.map((x) => ({ ...x, found: exhibitStatus(state, x.item) !== "locked" })),
  };
}

// Which room an exhibit is in.
export function roomOf(item) {
  return ROOMS.find((r) => r.match(item))?.id || null;
}
