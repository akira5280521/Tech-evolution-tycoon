// The HQ building directory (docs/game-rules.md, "Blueprint": the B2-to-5F
// target), mapped onto today's screens, and the building's progressive
// single-floor expansion. Display only: no new save fields, no new math.
//
// Expansion reuses the room builds that already exist: when a plant unlocks,
// settleStages() (facilities.js) starts its one-time room build
// (ROOM_BUILD_MS in stages.js) and records it in state.roomsBuilt when done.
// HQ shows that build as the floor's renovation. Old saves count every open
// room as built (settleStages), so nothing is renovated twice.
import { FACILITY_UNLOCK, facilityNeed, facilityUnlocked, roomJob } from "./facilities.js";
import { playerYear } from "./eraYear.js";
import { BUSINESSES } from "./gameConfig.js";

// Top floor first, as the building reads. `id` is the HQ card's
// data-hq-floor (existing ids kept so links and tests stay stable).
export const HQ_DIRECTORY = [
  { id: "boost", floor: "5F", title: "EXECUTIVE SUITE · BOOST" },
  { id: "plants", floor: "4F", title: "MACHINE ROOM & DATA CENTER" },
  { id: "bench", floor: "3F", title: "WORKBENCH & ASSEMBLY" },
  { id: "rd", floor: "2F", title: "R&D LAB" },
  { id: "game", floor: "1F", title: "MATERIALS & REFINING · GAME" },
  { id: "lobby", floor: "G", title: "LOBBY" },
  { id: "progress", floor: "B1", title: "ARCHIVES & MUSEUM" },
  { id: "storage", floor: "B2", title: "WAREHOUSE & SUPPLY VAULT" },
];

export function floorInfo(id) {
  return HQ_DIRECTORY.find((f) => f.id === id) || null;
}

// The parts of the building that open later, in the order they open in
// history: the workbench floor (Home Computers), then the machine room's
// Crypto wing (the mine) and AI wing (the cluster).
export const HQ_EXPANSIONS = [
  // The workbench is the building's first renovation and is teased from the
  // start (owner, Dec 6, 2026); the wings wait until they are one era away
  // (expansionInReach).
  { id: "bench", facilityId: "bench", floorId: "bench", label: "3F WORKBENCH & ASSEMBLY", teaseEarly: true },
  { id: "mine", facilityId: "mine", floorId: "plants", label: "4F CRYPTO WING" },
  { id: "cluster", facilityId: "cluster", floorId: "plants", label: "4F AI WING" },
];

// built: open for good; renovating: its room build is running (or about to
// start); locked: not unlocked this run.
export function expansionStatus(state, exp) {
  const built = Array.isArray(state?.roomsBuilt) ? state.roomsBuilt.includes(exp.facilityId) : facilityUnlocked(state, exp.facilityId);
  if (built) return "built";
  if (roomJob(state, exp.facilityId) || facilityUnlocked(state, exp.facilityId)) return "renovating";
  return "locked";
}

// A locked wing is only teased once the company is one era away from
// it: the business just before the one that opens it is owned this run
// (Tablets opens the Crypto wing, so it shows from Smartphones on). Before
// that a far-future wing ("4F CRYPTO WING, Needs Tablets" in 1977) would
// leak the timeline (tester, Dec 9, 2026; docs/game-rules.md, Timeline
// integrity).
export function expansionInReach(state, exp) {
  if (exp.teaseEarly) return true;
  const index = BUSINESSES.findIndex((b) => b.id === FACILITY_UNLOCK[exp.facilityId]);
  if (index <= 0) return true;
  const prev = BUSINESSES[index - 1].id;
  const at = BUSINESSES.findIndex((b) => b.id === prev);
  return (Number(state?.biz?.[at]?.owned) || 0) >= 1;
}

// What HQ shows of each expansion: built ones as normal rooms, and the
// FIRST one not built yet as the single next available expansion (with its
// renovation bar once it is being built), once it is within one era
// (expansionInReach). Locked ones after it stay hidden (two or more steps
// away). One that is already open out of order (the AI wing before the
// mine's research) still shows its renovation: open rooms are never hidden.
export function hqExpansions(state) {
  let nextShown = false;
  return HQ_EXPANSIONS.map((exp) => {
    const status = expansionStatus(state, exp);
    if (status === "built") return { ...exp, status, show: true, next: false };
    const next = !nextShown;
    nextShown = true;
    return { ...exp, status, show: (next && (status === "renovating" || expansionInReach(state, exp))) || status === "renovating", next };
  });
}

// The single NEXT AVAILABLE EXPANSION: the first expansion not built yet
// (renovating or locked), or null once the whole building is open.
export function nextExpansion(state) {
  return hqExpansions(state).find((e) => e.status !== "built") || null;
}

export function expansionNeed(state, exp) {
  return facilityNeed(exp.facilityId, state) || "Opens later in the timeline.";
}

// One line of construction news per decade, for the renovation card: the
// decade the company has reached, not the decade the floor belongs to.
export const RENOVATION_FLAVOR = {
  1930: "Carpenters frame the new floor by lamplight; the foreman wants it done before the next payroll run.",
  1940: "Steel is rationed, so the crew reuses the old girders and paints over the rust.",
  1950: "Electricians run heavy cable for the new machines and argue about where the coffee urn goes.",
  1960: "Raised floor goes in tile by tile. Somebody has already dropped a screwdriver under it.",
  1970: "Beige walls, orange carpet in the break room. The memo calls it modern.",
  1980: "Cubicle walls arrive flat-packed. The instructions assume three people and a hex key.",
  1990: "The network crew pulls cable through the ceiling and labels every run. Mostly.",
  2000: "Badge readers go in at every door. Facilities insists it is not about the vending machine.",
  2010: "Hot-aisle containment, LED lighting and a standing desk nobody asked for.",
  2020: "Liquid-cooling loops, sensor dashboards and a lobby plant that is also a sensor.",
};

export function renovationFlavor(year) {
  const decades = Object.keys(RENOVATION_FLAVOR).map(Number);
  const d = Math.floor((Number(year) || 0) / 10) * 10;
  const at = Math.min(decades[decades.length - 1], Math.max(decades[0], d));
  return RENOVATION_FLAVOR[at];
}

export function stateFlavor(state) {
  return renovationFlavor(playerYear(state));
}

// One line of everyday life on the machine-room (4F) and workbench (3F)
// floors, by the decade the company has reached (owner, Dec 7, 2026). Only
// that decade's kit or older is named, so nothing from the future leaks
// (docs/game-rules.md, Timeline integrity). The workbench opens with Home
// Computers, so its lines start in the 1970s.
export const FLOOR_FLAVOR = {
  plants: {
    1930: "Tabulators clatter through punched cards. The sorter jams on a bent one.",
    1940: "Relays click in long rows while a technician walks the racks with a spare valve.",
    1950: "Vacuum tubes glow behind glass doors and the room runs warm all year.",
    1960: "Tape reels spin in the raised floor's cold air; the operator logs every mount.",
    1970: "Disk packs are swapped by hand, and the console prints a page whenever anything sneezes.",
    1980: "Minicomputers hum in a row, each with its own logbook and its own grudge.",
    1990: "Rack servers share one keyboard through a switch box. The network closet keeps growing.",
    2000: "Blade chassis and hot aisles over a floor full of old cables nobody dares pull.",
    2010: "Hundreds of virtual machines on a handful of hosts. The dashboards are green, mostly.",
    2020: "Liquid-cooled racks and a power bill the accountants read standing up.",
  },
  bench: {
    1970: "Hobby kits, a soldering iron on its stand and a box of spare chips nobody labelled.",
    1980: "Beige cases lie open, expansion cards fanned out beside them like a hand of cards.",
    1990: "Wrist straps, a drawer of jumpers and a stack of driver floppies.",
    2000: "Tool-free cases at last. The screwdriver drawer is still full.",
    2010: "A thermal paste argument, a bag of cable ties and an LED strip someone insisted on.",
    2020: "Graphics cards longer than the bench ruler, each with its own support bracket.",
  },
};

export function floorFlavor(floorId, year) {
  const lines = FLOOR_FLAVOR[floorId];
  if (!lines) return null;
  const decades = Object.keys(lines).map(Number);
  const d = Math.floor((Number(year) || 0) / 10) * 10;
  const at = Math.min(decades[decades.length - 1], Math.max(decades[0], d));
  return lines[at];
}

export function stateFloorFlavor(state, floorId) {
  return floorFlavor(floorId, playerYear(state));
}

// The business whose era opens an expansion (for tests and copy).
export function expansionEra(exp) {
  return FACILITY_UNLOCK[exp.facilityId] || null;
}
