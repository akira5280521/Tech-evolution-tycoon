// What every "?" button says. One place to edit all item descriptions.
//
// Each entry is one or two plain sentences: what the thing is (a real
// hardware fact where it fits; company names are parody, model numbers are
// real) and what it does in the game, with the player's current numbers.
// Sheets that cover a strip of small things (materials, the money panel)
// list one short line per thing in `rows`.
//
// itemInfo(kind, id, state) returns { title, text, rows? } or null.
// Locked "???" items never name what is coming.

import {
  BUSINESSES,
  ERA_GATE,
  FOREMAN_COST,
  PRESTIGE_UNIT,
  RESEARCH_MS,
  SUPPLY_KEYS,
  UPGRADE_MS,
  count,
  formatFlow,
  investorsFor,
  isManaged,
  managerNeed,
  milestoneMult,
  money,
  nextMilestone,
  pluralName,
  prestigeMult,
  eraEarnNeed,
  ERA_RESEARCH,
  ERA_MATERIAL,
  materialList,
  eraPaid,
} from "./gameConfig.js";
import {
  CHALLENGES,
  INVESTOR_MILESTONES,
  PROJECTS,
  activeChallengeGoal,
  projectRevealed,
  scaledChallengeGoal,
  LAB_PROJECTS,
  SHOP,
  SPECIALTIES,
  specialtyCost,
  businessIncomePerSecond,
  effectiveCycleMs,
  empireFactors,
  forkCost,
  incomePerSecond,
  investorPeak,
  makesOf,
  managerPrice,
  masteryNeed,
  overclockOn,
  pettyCost,
  singularityMult,
  supplyFactor,
  upgradeOffer,
  upgradesOf,
} from "./empire.js";
import { GENERATIONS, GENERATION_BONUS, generationAt, generationIndex, generationPayMult } from "./generations.js";
import { RESEARCH, RESEARCH_TABS, awayBankCap, awayBankHours, playerYear, researchItem, researchPrice, researchLock, researchOpenYear, researchPrereqs, researchSpeed, researchUnlocks, serverOutput } from "./research.js";
import { FACILITIES, MEM_NAMES, PARTS, SHARE_CAP, SOCKET_NAMES, diskSize, facilityReport, facilityUnlocked, isRoomSupply, partPlantOpen, FORM_NAMES, memSize, partCost, partLock, partMax, partMaxed, PORT_NAMES, withArticle } from "./facilities.js";
import { stickPriceMult } from "./benchParts.js";
import { HUB_LABEL } from "./hub.js";
import { earthBiz, earthLifetime, spaceOnScreen } from "./world.js";
import { SPACE_BUSINESSES, spaceIndexOf } from "./worldSpace.js";
import { moonOf, nextMoonRockAt } from "./moonRocks.js";

export const LOCKED_TEXT = "Unlocks later in the timeline.";
export const SOON_TEXT = "Coming soon: it isn't in the game yet.";

// ---------------------------------------------------------------------------
// Hand-written facts. Edit these freely; numbers in the game sentence are
// filled in from the live game.

// What each era is. CPU and GPU use the current chip's line instead.
export const ERA_FACTS = {
  timber: "Wood pulp became the main source of paper in the late 1800s, so every card and ledger starts as a log.",
  paper: "A paper mill grinds logs to pulp and presses it into sheets; the stiff card stock is what punch cards were cut from.",
  loom: "The Jacquard loom of 1804 read a chain of punched cards to pick which threads to lift: the first machine run by stored instructions.",
  punchcards: "Punched cards and electric tabulators counted the 1890 US census in a fraction of the time the 1880 count took.",
  radios: "Home radios of the 1920s used bright-emitter triodes such as the UX-201A; Arcea's Radiola and Stillwater Kett's Model 20 put a parlour set in reach of ordinary families.",
  relay: "Relay computers of the early 1940s did arithmetic by clicking thousands of telephone relays, a few operations a second.",
  sand: "Silica sand is mostly silicon dioxide: the raw stuff of glass, and much later of silicon chips.",
  copper: "Copper carries current better than any common metal, so it became the wire inside almost every machine.",
  glass: "Glass is melted sand; blown into a bulb, it held the vacuum that made a tube work.",
  filament: "Tungsten wire glows white-hot without melting, which made it the heater inside every vacuum tube.",
  tubes: "A vacuum tube switches current with no moving parts; the first electronic computers of the mid-1940s used about 17,000 of them.",
  mainframes: "The first computers sold to businesses arrived in 1951; Irwell Electrics' Mark 1 kept its memory as dots on cathode-ray tubes.",
  germanium: "Germanium is a semiconductor; the first transistor, built in 1947, was a sliver of it.",
  transistors: "A transistor does a tube's switching job in a crystal the size of a grain of rice: cooler, smaller and far more reliable.",
  silicon: "Silicon copes with heat better than germanium and comes from ordinary sand, so it took over by the 1960s.",
  wafers: "One big silicon crystal is pulled from the melt and sliced into thin wafers; each wafer holds many chips.",
  ics: "An integrated circuit puts transistors and their wiring on one chip; the first ones, in 1958 and 1959, held only a handful.",
  minis: "Minicomputers like Maynard Equipment's 8 (1965) were 12-bit machines small and cheap enough for one lab.",
  homepc: "In 1977 ready-built home computers went on sale with a keyboard, a few KB of memory and a TV or monitor.",
  consoles: "Paddle Arts' 2600 (1977) played games from swappable cartridges on the family TV.",
  dialup: "A dial-up modem sends data over a phone call, 300 bit/s at first and 56 kbit/s by 1998; the first web page went up at CERN in 1991.",
  cloud: "Cloud datacenters rent storage and servers by the hour; Canopy's bucket storage and rentable instances launched in 2006.",
  phones: "The Orchard Handset (2007) was a touchscreen phone: a 3.5-inch display, a 412 MHz chip and 128 MB of memory.",
  rgb: "RGB battlestations are gaming PCs with lit fans, glass sides and fast graphics cards, everywhere from the mid-2010s.",
  ai: "Tensor Foundry's T1 (2016) is a chip built for neural networks: a 256 by 256 grid of 8-bit multiply-accumulators.",
  quantum: "Quantum computers keep qubits near absolute zero under a gold-plated 'chandelier'; in 2019 a 53-qubit chip ran a test in minutes.",
  supercomputers: "Supercomputers like the Chippewa X-MP (1982, with four processors from 1984) worked through long rows of numbers at once; a four-processor one cost about $15 million.",
  workstations: "Workstations like the 1985 Sunrise-3 put a fast chip, a large bitmapped screen and a network port on an engineer's desk.",
  laptops: "The 1988 Compass SLT/286 was a whole PC that folded shut, with a battery, at about 14 pounds.",
  multimedia: "Multimedia PCs of the early 1990s added a CD-ROM drive, a sound card and speakers, often sold together as an upgrade kit.",
  accel3d: "3D accelerators like the 1996 Threefold Add-in drew only 3D, beside the 2D card that still made the picture.",
  tablets: "Orchard's Slate (2010) was a 9.7-inch touchscreen with about ten hours on a charge, run by a phone-style chip.",
  vr: "Visor's Q2 (2020) is a headset that needs no PC or cable: 1832 by 1920 pixels for each eye, with cameras that track the room.",
  chatbots: "Parlance (2022) put a chat window on a large language model, and a million people signed up in five days.",
  supercluster: "AI superclusters (2024) wire tens of thousands of Raster cards into one network to train a single model.",
};

// What each material is.
export const MATERIAL_FACTS = {
  wood: "Logs, ground into pulp for paper.",
  paper: "Stiff card stock that takes a punch.",
  sand: "Silica sand, melted into glass and refined into silicon.",
  copper: "Copper, drawn into wire.",
  glass: "Clear glass, blown into tube bulbs.",
  filament: "Tungsten and nickel wire, the glowing heater in a tube.",
  germanium: "Germanium, the metal of the first transistors.",
  silicon: "Ultra-pure silicon, grown into crystals.",
  wafers: "Thin slices of silicon crystal that chips are made on.",
};

// What each plant is (the Facilities page).
export const FACILITY_FACTS = {
  servers: "From a 1951 machine room to racks of servers, crunching numbers for your engineers.",
  bench: "A workbench where the lab builds one PC at a time from real parts, for the engineers to work on.",
  mine: "A plant of graphics cards, starting in milk crates, that mints Bitbark, a game coin that can't be traded or taken out of the game.",
  cluster: "A rack of graphics cards that trains a model and bills the studio for it.",
};

// ---------------------------------------------------------------------------

const indexOf = (id) => BUSINESSES.findIndex((cfg) => cfg.id === id);
const ownedOf = (state, id) => earthBiz(state)[indexOf(id)]?.owned || 0;

function secs(ms) {
  const s = ms / 1000;
  if (s >= 120) return `${Math.round(s / 60)} min`;
  return `${s >= 10 ? Math.round(s) : Number(s.toFixed(s < 1 ? 2 : 1))}s`;
}

function duration(ms) {
  const total = Math.max(0, Math.ceil(ms / 1000));
  const m = Math.floor(total / 60);
  const s = total % 60;
  if (m <= 0) return `${s} seconds`;
  return s ? `${m} min ${s} s` : `${m} min`;
}

function rd(n) {
  return Math.round(n).toLocaleString("en-US");
}

function rate(n) {
  return n >= 10 ? n.toFixed(1) : n.toFixed(2);
}

function pctOf(mult) {
  return `${Math.round((mult - 1) * 100)}%`;
}

// Pay of one unit of this row for one cycle, with everything applied.
function payOne(state, cfg, owned) {
  const n = Math.max(1, owned);
  const rev = upgradesOf(state, cfg.id).rev ? 3 : 1;
  return cfg.revenue * generationPayMult(cfg.id, n, state?.techDone) * rev * milestoneMult(n)
    * empireFactors(state, Date.now()).total;
}

// "Punch Cards'" rather than "Punch Cards's".
function possessive(name) {
  return /s$/i.test(name) ? `${name}'` : `${name}'s`;
}

// First sentence of a blurb (the flavour line), for short sheets.
function firstSentence(text) {
  const m = String(text || "").match(/^.*?[.!?](\s|$)/);
  return (m ? m[0] : String(text || "")).trim();
}

function chipInfo(cfg, state, owned) {
  const gen = generationAt(cfg.id, Math.max(1, owned), state?.techDone);
  return gen ? `${gen.name} (${gen.year}): ${gen.tagline}` : null;
}

function nextChip(cfg, state, owned) {
  const list = GENERATIONS[cfg.id];
  if (!list) return null;
  const at = generationIndex(cfg.id, Math.max(1, owned), state?.techDone);
  const next = list[at + 1];
  if (!next) return { label: "CHIPS", text: `All ${list.length} chips reached: +${Math.round((list.length - 1) * GENERATION_BONUS * 100)}% pay.` };
  const researched = (state?.techDone || []).includes(next.id);
  // A chip's research opens in its real year: say so, or "own 25 and research
  // it" reads as doable while TECH says "Requires 1974" (audit Dec 4, 2026).
  const year = researchItem(next.id)?.year || 0;
  const later = !researched && playerYear(state) < year ? ` once your newest era reaches ${year}` : "";
  const need = researched ? `own ${next.need}` : `own ${next.need} and research it in R&D LAB > TECH${later}`;
  return { label: "NEXT CHIP", text: `${next.name}: ${need}. Each chip adds +${Math.round(GENERATION_BONUS * 100)}% pay.` };
}

function eraInfo(state, id) {
  const index = indexOf(id);
  const cfg = BUSINESSES[index];
  if (!cfg) return null;
  const row = earthBiz(state)[index] || {};
  const owned = row.owned || 0;
  const what = chipInfo(cfg, state, owned) || ERA_FACTS[id] || cfg.tagline;
  const cycle = effectiveCycleMs(cfg, state);
  const flow = [];
  if (cfg.uses) flow.push(`uses ${formatFlow(cfg.uses)}`);
  if (cfg.makes) flow.push(`makes ${formatFlow(makesOf(state, cfg))}`);
  let does = `Each one pays ${money(payOne(state, cfg, owned))}${flow.length ? ` and ${flow.join(" and ")}` : ""} every ${secs(cycle)}`;
  if (owned > 0) {
    const perSec = (payOne(state, cfg, owned) * owned * 1000) / cycle;
    does += isManaged(row) || row.running
      ? `; your ${count(owned)} make ${money(perSec)} a second.`
      : row.manager
        ? `; its manager is switched off, so tap the picture to run your ${count(owned)}.`
        : `; tap the picture to run your ${count(owned)}, or hire its manager.`;
  } else {
    does += ".";
  }
  const rows = [];
  const fed = supplyFactor(state, cfg);
  if (owned > 0 && cfg.uses && fed < 1) rows.push({ label: "SHORT", text: fed <= 0 ? "Out of materials: it pays nothing until more is made." : `Short of materials: running at ${Math.round(fed * 100)}%.` });
  const next = nextMilestone(owned);
  if (next) rows.push({ label: "NEXT MILESTONE", text: `${next.speed ? `${next.speed}× speed` : `${next.mult}× pay`} at ${next.owned} owned.` });
  const chip = nextChip(cfg, state, owned);
  if (chip) rows.push(chip);
  if (index + 1 < BUSINESSES.length && owned < ERA_GATE) rows.push({ label: "NEXT ERA", text: `Opens at ${ERA_GATE} owned. You have ${count(owned)}.` });
  return { title: (generationAt(cfg.id, Math.max(1, owned), state?.techDone)?.name || cfg.name).toUpperCase(), text: `${what} ${does}`, rows };
}

function lockedEraInfo(state, id) {
  const index = indexOf(id);
  const prev = BUSINESSES[index - 1];
  const have = prev ? ownedOf(state, prev.id) : 0;
  const earn = eraEarnNeed(state, index);
  const project = ERA_RESEARCH[BUSINESSES[index]?.id];
  const material = ERA_MATERIAL[BUSINESSES[index]?.id];
  return {
    title: "??? NEXT ERA",
    text: `${LOCKED_TEXT} Own ${ERA_GATE} ${prev ? pluralName(prev.name) : "of the last era"} to open it (you have ${count(Math.min(have, ERA_GATE))})${earn > 0 ? `, and earn ${money(earn)} this run (you have ${money(Math.min(earthLifetime(state), earn))})` : ""}${project ? `, and finish ${project.name} on TECH${(state?.techDone || []).includes(project.id) ? " (done)" : ""}` : ""}${material && !eraPaid(state, index) ? `; the first time, OPEN ERA uses ${materialList(material)}` : ""}.`,
  };
}

function managerInfo(state, id) {
  const index = indexOf(id);
  const cfg = BUSINESSES[index];
  if (!cfg) return null;
  const row = earthBiz(state)[index] || {};
  const owned = row.owned || 0;
  const need = managerNeed(index);
  const what = `The ${cfg.managerName} runs ${cfg.name} for you, every cycle, without a tap.`;
  let does;
  if (row.manager && row.managerOff) does = "Hired but switched off: the row runs only when you tap it and earns nothing while you're away, until you switch it back on.";
  else if (row.manager) does = "Hired: it keeps running while you're away, at half speed, until its ON/OFF switch pauses it or a prestige lets it go.";
  else if (state?.challenge?.id === "noboss") does = "This challenge run allows no managers.";
  else if (owned < need) does = `Hire one once you own ${need}; you have ${count(owned)}.`;
  else {
    const price = managerPrice(state, index);
    does = price > 0 ? `Hiring costs ${money(price)} of cash; it keeps running while you're away, at half speed.` : "Your Master Key makes this hire free.";
  }
  return { title: cfg.managerName.toUpperCase(), text: `${what} ${does}` };
}

function upgradeInfo(state, id, kind) {
  const index = indexOf(id);
  const cfg = BUSINESSES[index];
  if (!cfg) return null;
  const piece = upgradeOffer(index)[kind];
  const owned = ownedOf(state, id);
  const bought = !!upgradesOf(state, id)[kind];
  if (!bought && owned < piece.need) {
    return { title: "??? UPGRADE", text: `${LOCKED_TEXT} It shows once you own ${piece.need} ${pluralName(cfg.name)}; you have ${count(owned)}.` };
  }
  const effect = kind === "rev"
    ? `It triples what each ${cfg.name} pays${cfg.makes ? ", and the material it makes" : ""}`
    : `It halves ${possessive(cfg.name)} cycle, so it pays twice as often`;
  const status = bought
    ? "; owned for this run, and a prestige removes it."
    : `; it costs ${money(piece.cost)} and installs in ${Math.round(UPGRADE_MS / 1000)} seconds.`;
  return {
    title: piece.name.toUpperCase(),
    text: `${firstSentence(piece.blurb)} ${effect}${status}`,
    rows: [{ label: "MASTERY", text: `Both upgrades plus ${masteryNeed(index)} owned masters the era: +5% to all income this run.` }],
  };
}

function materialRows(state, shown) {
  return SUPPLY_KEYS.filter((key) => shown.includes(key)).map((key) => {
    const maker = BUSINESSES.find((cfg) => cfg.makes && cfg.makes[key]);
    const users = BUSINESSES.filter((cfg) => cfg.uses && cfg.uses[key]).map((cfg) => cfg.name);
    return {
      label: key.toUpperCase(),
      text: `${MATERIAL_FACTS[key] || ""} ${maker ? `${maker.name} makes it` : "Made earlier in the chain"}${users.length ? `; ${users.join(" and ")} ${users.length === 1 ? "uses" : "use"} it` : ""}.`,
    };
  });
}

function materialsInfo(state, shown = SUPPLY_KEYS) {
  return {
    title: "MATERIALS",
    text: "Some businesses use what an earlier one makes, one per cycle each. If a material runs short, the business that needs it still runs its full cycle but pays only for the share it got, and nothing when empty; if its bins are FULL, new output is lost.",
    rows: materialRows(state, shown),
  };
}

function moneyInfo(state) {
  const now = Date.now();
  const cps = incomePerSecond(state, now);
  const claim = investorsFor(earthLifetime(state));
  const nextAt = Math.pow(claim + 1, 2) * PRESTIGE_UNIT;
  const rows = [
    { label: "CASH", text: `Money on hand: ${money(state?.cash || 0)}. BUY, Hire and upgrades spend it.` },
    { label: "INCOME", text: `What your businesses${incomePerSecond(state, now) > businessIncomePerSecond(state, now) ? " and plants" : ""} make each second right now: ${money(cps)}. Only rows that are running count.` },
    { label: "EARNED THIS RUN", text: `Not shown in this box: ${money(earthLifetime(state))} since your last prestige, on the locked next era and in MORE > STATS. It opens eras and decides how many investors a prestige brings; the next comes at ${money(nextAt)}.` },
  ];
  if (overclockOn(state, now)) rows.push({ label: "OVERCLOCKED", text: "A lab project: all income ×1.5 until the timer runs out." });
  return { title: "MONEY PANEL", text: "Your cash and your income each second.", rows };
}

function topBarInfo(state, { rigs }) {
  return {
    title: "BUY AMOUNT AND SHORTCUTS",
    text: "Tap the buy-amount button to change how many one BUY gets: X1, X10, X25, X50, X75, X100, then MAX.",
    rows: [
      { label: "R&D", text: "The tech timeline now lives in the R&D menu (bar below): QUEUE, TECH, SPECIALTY and LAB PROJECTS." },
      { label: HUB_LABEL, text: rigs ? "Your hardware menu. It lists every facility: RESEARCH SERVERS is open from the start (a punch-card machine, then servers from Mainframes). The PC build bench unlocks with Home Computers. The Bitbark mine unlocks in 2010 once you research the Artix 5870 and then the GPU miner. The training cluster stays locked until AI Accelerators." : LOCKED_TEXT },
    ],
  };
}

function foremanInfo(state) {
  return {
    title: "FOREMAN",
    text: state?.foreman
      ? "Hired: RUN ALL starts every business that has no manager yet, in one tap."
      : `A one-time hire for ${money(FOREMAN_COST)} that adds a RUN ALL button: one tap starts every business without a manager.`,
  };
}

// Research timeline projects.
// Research that opens no part of its own (from the 2026 hardware audit): say
// why, so the card never reads as a dead end.
const ARM_NOTE = "ARM chips have no bench board yet (coming soon); the line leads to the Calcedonia and Ohmpere servers.";
export const RESEARCH_NOTES = {
  "mem-sdram": "The SDRAM standard itself: its parts come with the projects after it, DDR sticks and the server RDIMM.",
  "mem-ddr2": "The DDR2 standard itself: its server part is the FB-DIMM.",
  "mem-ddr3": "The DDR3 standard itself: its parts come with the projects after it, DDR3 sticks and the server DDR3 RDIMM.",
  "store-scsi": "The SCSI interface itself: the drives and arrays that use it are their own projects.",
  "store-sata": "The SATA interface itself: the drives that use it are their own projects.",
  "store-ssd": "Flash storage itself: the SSDs and flash arrays are their own projects.",
  "store-nvme": "NVMe drives are coming soon.",
  "pwr-switch": "Switch-mode supplies came built into the 1970s whole computers (their Included with this board rows); the first one to buy is the AT supply.",
  "net-imp": "The ARPANET itself: its parts are thicknet Ethernet and the 3705 front-end.",
  "net-wifi": "Wi-Fi cards for the bench are coming soon.",
  "net-n": "Wi-Fi cards for the bench are coming soon.",
  "arm-arm1": ARM_NOTE,
  "arm-7tdmi": ARM_NOTE,
  "arm-a9": ARM_NOTE,
  "arm-a15": ARM_NOTE,
  "arm-n1": ARM_NOTE,
  "case-s100": "The Altair's own cabinet: it comes with the board, shown as Included with this board.",
  "case-plastic": "The Orchard II's moulded case: it comes with the board, shown as Included with this board.",
};

function researchInfo(state, id) {
  const entry = researchItem(id);
  if (!entry) return null;
  const title = entry.name.toUpperCase();
  const what = `${entry.year}: ${entry.spec}.`;
  if (entry.soon) return { title, text: `${what} ${SOON_TEXT}` };
  const following = RESEARCH.find((other) => researchPrereqs(other).includes(id) && !other.soon);
  let gen = null;
  let row = null;
  for (const [rowId, list] of Object.entries(GENERATIONS)) {
    const i = list.findIndex((g) => g.id === id);
    if (i >= 0) {
      gen = { ...list[i], index: i };
      row = BUSINESSES[indexOf(rowId)];
    }
  }
  const opens = researchUnlocks(id);
  let effect;
  const opensText = opens.length ? `It opens the ${opens.map((p) => p.name).join(" and the ")} in HQ.` : "";
  if (gen && gen.index > 0) {
    effect = `Finishing it switches ${row.name} to this chip once you own ${gen.need}: pay +${Math.round(gen.index * GENERATION_BONUS * 100)}% over the first chip.`;
  } else if (opens.length) {
    effect = opensText;
  } else if (following) {
    effect = `Finishing it opens the next ${tabName(entry.tab)} project, ${following.name}.`;
  } else {
    effect = `It completes the ${tabName(entry.tab)} line so far.`;
  }
  if (!opens.length && !(gen && gen.index > 0) && RESEARCH_NOTES[id]) effect = RESEARCH_NOTES[id];
  const done = (state?.techDone || []).includes(id);
  const lock = researchLock(state, entry);
  let status;
  if (done) status = "Done.";
  else if (state?.techJob?.id === id || state?.techJob2?.id === id) status = "In progress; it keeps going while the app is closed.";
  else if (lock) status = playerYear(state) < researchOpenYear(entry) ? `Opens when your newest era reaches ${researchOpenYear(entry)}.` : `${lock}.`;
  else status = `Costs ${rd(researchPrice(state, entry))} R&D points and takes ${duration(entry.durationMs / researchSpeed(state))}.`;
  const rows = [{ label: "NOW", text: status }];
  if (opensText && gen && gen.index > 0) rows.push({ label: "RIGS", text: opensText });
  return { title, text: `${what} ${effect}`, rows };
}


function tabName(tab) {
  return (RESEARCH_TABS.find((t) => t.id === tab)?.label || tab).toUpperCase();
}

function facilityInfo(state, id) {
  const facility = FACILITIES.find((f) => f.id === id);
  if (!facility) return null;
  const open = facilityUnlocked(state, id);
  const what = FACILITY_FACTS[id] || facility.blurb;
  let does;
  if (!open) does = id === "servers" ? "It opens with your first Mainframe." : id === "bench" ? "It opens with your first Home Computer." : LOCKED_TEXT;
  else if (id === "bench") {
    const b = facilityReport(state, 0).bench;
    does = `It makes R&D points: ${rate(b.perSecond)} a second now, from the CPU on the bench and the memory it has.`;
  }
  else if (id === "servers") {
    const out = serverOutput(state);
    does = `It makes R&D points: ${rate(out.perSecond)} a second now (half while you're away), and it speeds up timed research ×${researchSpeed(state).toFixed(2)}.`;
  } else {
    const business = businessIncomePerSecond(state, Date.now());
    const row = facilityReport(state, business)[id];
    does = `It pays cash, ${money(row.perSecond)} a second now, and both plants together are capped at ${Math.round(SHARE_CAP * 100)}% of what your businesses make.`;
  }
  const rows = [];
  if (open && id === "servers" && serverOutput(state).perSecond > 0) rows.push({ label: "AWAY", text: awayLine(state) });
  return { title: facility.name, text: `${what} ${does}`, rows };
}

// How much the servers bank while you're away.
function awayLine(state, who = "they") {
  const hours = awayBankHours(state);
  const h = Number(hours.toFixed(1));
  return `While you're away ${who} bank at most ${h} ${h === 1 ? "hour" : "hours"} of full output (${rd(awayBankCap(state))} R&D points); each set of disk your newest machine needs holds another hour.`;
}

function partInfo(state, facilityId, partId) {
  const part = PARTS.find((p) => p.id === partId);
  if (!part) return null;
  const title = part.name.toUpperCase();
  if (part.soon) return { title, text: `${firstSentence(part.spec)} ${SOON_TEXT}` };
  const owned = state?.facilities?.[facilityId]?.[partId] || 0;
  const plantOpen = partPlantOpen(state, facilityId, part);
  const servers = facilityId === "servers";
  const who = servers ? "racks" : "cards";
  const room = part.group === "room";
  let effect;
  if (part.kind === "board") effect = `${part.chipset ? `${part.chipset} chipset, ` : ""}${SOCKET_NAMES[part.socket]} socket, ${part.slots} ${MEM_NAMES[part.mem]} ${part.slots === 1 ? "slot" : "slots"}${part.memMax ? ` up to ${part.memMax} MT/s` : ""}${part.oc ? ", overclocking" : part.memLock ? ", memory held to the CPU's rating" : ""}; a new board sells back what doesn't fit at half price.`;
  else if (part.kind === "cpu") effect = `It needs ${withArticle(SOCKET_NAMES[part.socket])} board whose chipset supports it, and ${memSize(part.ramMb)} of memory to run at full speed${part.unlocked ? "; unlocked, so an overclocking board adds 10%" : ""}.`;
  else if (part.kind === "video") effect = `A ${part.bus === "agp" ? `${part.agpKey === "universal" ? "universal" : `${part.agpKey} V`} AGP` : part.bus === "pcie" ? `PCI Express ${part.pcie}.0` : part.bus.toUpperCase()} card, ${part.length} mm, ${part.watts} W${part.plug !== "none" ? ", with its own power plug" : ""}; the PC goes no faster than its CPU can feed it${part.multi ? `; two of them pair up on a board with ${MULTI_NAME[part.multi]}` : ""}.`;
  else if (part.kind === "cache") effect = `It fits a board with a COAST slot and adds ${Math.round(part.bonus * 100)}% to the PC.`;
  else if (part.kind === "addin") effect = `A ${part.bus === "pcie" ? "PCI Express" : part.bus.toUpperCase()} card${part.job === "raid" ? " that needs a disk" : ""}; it adds ${Math.round(part.bonus * 1000) / 10}% to the PC, and two fit in the spare slots.`;
  else if (part.kind === "bridge") effect = `It links two matching ${part.links.includes("cf") ? "Artix" : "Raster"} cards so they share the work.`;
  else if (part.kind === "monitor") effect = `It plugs in by ${part.ports.map((x) => PORT_NAMES[x]).join(" or ")}; graphics faster than it can show are wasted, and without a monitor of its own the PC shows 90%.`;
  else if (part.kind === "accel") effect = "It adds 3D on a PCI slot, but only beside a graphics card.";
  else if (part.kind === "sound") effect = `${part.bus === "lpt" ? "It plugs into the printer port" : `A ${part.bus.toUpperCase()} card`}; it adds ${Math.round(part.bonus * 1000) / 10}% to the PC, more than sound on the board.`;
  else if (part.kind === "psu") effect = `${part.supply} W with ${part.mainPlug === "at" ? "AT board plugs" : part.mainPlug === "atx24" ? "a 24-pin board plug" : "a 20-pin board plug"}${part.cpuPlugs.includes("eps8") ? " and an 8-pin CPU plug" : part.cpuPlugs.includes("p4") ? " and a 4-pin CPU plug" : ""}; the PC slows down when it draws more than that.`;
  else if (part.kind === "case") effect = `It takes ${part.boards.map((f) => FORM_NAMES[f]).join(" or ")} boards and cards up to ${part.maxGpu} mm${part.radiators.length ? `, radiators up to ${Math.max(...part.radiators)} mm` : ""}; it takes ${part.form === "sfx" ? "only a small SFX supply" : part.form === "at" ? "an AT supply" : "an ATX or SFX supply"}; its airflow lets the cooler handle ${part.airflow >= 1 ? `${Math.round((part.airflow - 1) * 100)}% more` : `${Math.round((1 - part.airflow) * 100)}% less`} heat.`;
  else if (part.kind === "drive") effect = `${part.gb >= 1 ? `${Number(part.gb.toFixed(1))} GB` : `${Math.round(part.gb * 1000)} MB`} on ${part.iface === "nvme" ? `NVMe (PCIe ${part.link}.0)` : part.iface === "pcie" ? `a PCIe ${part.link}.0 card` : part.iface === "sata" ? `SATA at ${[0, 1.5, 3, 6][part.link]} Gbit/s` : part.iface.toUpperCase()}, up to ${part.mbs} MB/s; it runs at the slower of itself and the board's port.`;
  else if (part.kind === "media") effect = `It adds ${Math.round(part.bonus * 1000) / 10}% to the PC.`;
  else if (part.kind === "net") effect = `A ${part.bus.toUpperCase()} card; it adds ${Math.round(part.bonus * 1000) / 10}% to the PC.`;
  else if (part.kind === "modem") effect = `It plugs into the serial port and adds ${Math.round(part.bonus * 1000) / 10}% to the PC.`;
  else if (part.kind === "link") effect = `${part.mbps >= 1000 ? `${part.mbps / 1000} Gbit/s` : `${part.mbps} Mbit/s`}; it carries ${part.cap.toLocaleString("en-US")} work, and a plant with more than that is network-limited.`;
  else if (part.kind === "cooler") effect = `${part.aio ? `A sealed water loop with a ${part.radiator} mm radiator` : `An air cooler, ${part.height} mm tall`}; it moves ${part.cap} W of heat and mounts on ${part.sockets.map((x) => SOCKET_NAMES[x]).join(", ")}.`;
  else if (part.kind === "fpu") effect = `It fits a board with a ${part.fpu} socket and speeds up a CPU with no math unit of its own by 15%.`;
  else if (part.kind === "stick") effect = `Each adds ${memSize(part.mb)}${part.speed ? ` at up to ${part.speed} MT/s` : ""}; it fits only a board with ${MEM_NAMES[part.mem]} slots${stickPriceMult(part.mem, part.mb, part.speed, !!part.only) > 1.005 ? ", and it costs a little more than its year alone for being faster or bigger than the first of its kind" : ""}.`;
  else if (part.kind === "tabulator") effect = `Each makes ${part.rd} R&D points a second with no generator, air conditioner or disk (up to ${part.max}), far less than the servers from Mainframes.`;
  else if (part.kind === "server" && room) effect = `Each adds ${part.work} work and needs ${unitsText(part.watts)} of power and ${unitsText(part.watts)} of ${COOLANT_WORD[part.coolant || "air"]} cooling, and ${diskSize(part.diskGb)} of disk for full speed.`;
  else if (part.kind === "server") effect = `Each adds ${part.work} work and draws ${part.watts} W from the rack supplies and fans, and needs ${diskSize(part.diskGb)} of disk for full speed.`;
  else if (part.kind === "power" && room) effect = roomSupplyText("power", part.power, null);
  else if (part.kind === "cool" && room) effect = roomSupplyText("cool", part.cool, part.coolant);
  else if (part.kind === "gpu") effect = `Each adds ${part.work} work and ${part.vram} GB of card memory, and draws ${part.watts} W.`;
  else if (part.kind === "power") effect = `Each supplies ${part.power} W; ${who} slow down when they draw more than the supplies give.`;
  else if (part.kind === "cool") effect = `Each removes ${part.cool} W of heat; ${who} slow down when they make more than the fans remove.`;
  else if (part.kind === "disk") effect = `Each adds ${diskSize(part.gb)}; your newest machine needs its day's disk for full speed, and each set banks another hour of R&D while you're away.`;
  else if (part.kind === "ram") effect = `Each adds ${part.gb} GB of RAM; ${facilityId === "mine" ? "the mine needs 16 GB" : "the cluster needs enough memory for its model"}.`;
  else effect = "";
  const lock = plantOpen ? partLock(state, part, researchItem(part.research)?.name) : null;
  // At its cap the row reads MAXED with no price, so this box must not offer
  // "the next" one either (audit Dec 4, 2026).
  const counts = state?.facilities?.[facilityId] || {};
  const maxed = facilityId !== "bench" && partMaxed(part, owned, facilityId, counts);
  const status = !plantOpen
    ? servers ? "Opens with your first Mainframe." : facilityId === "bench" ? "Opens with your first Home Computer." : LOCKED_TEXT
    : lock
      ? `${lock}.`
      : maxed
        ? `MAXED: you have ${owned} of ${partMax(part, facilityId, counts)}, the most you can own${isRoomSupply(part) ? " right now; the limit grows with the machines that need it" : ""}.`
        : `You have ${owned}; the next costs ${money(partCost(part, owned))}.`;
  const rows = [{ label: "NOW", text: status }];
  if (part.kind === "ram") rows.push({ label: "BOARD", text: boardText(facilityId, part) });
  return { title, text: `${firstSentence(part.spec)} ${effect}`, rows };
}

// Machine-room power and cooling come in units: a computer needs as many
// units of each as its card says (1 to 5), a motor-generator or room air
// conditioner gives 1, a UPS 3, a standby generator 6, a CRAC 3, a CDU 5
// (audit Dec 4, 2026: the box said "one computer" for all of them).
const COOLANT_WORD = { air: "room-air", freon: "Freon", fluorinert: "Fluorinert", water: "chilled-water" };
function unitsText(n) {
  return `${n} ${n === 1 ? "unit" : "units"}`;
}
function roomSupplyText(kind, units, coolant) {
  const n = Math.max(1, Number(units) || 1);
  if (kind === "power") return `Each gives ${unitsText(n)} of power; each machine-room computer needs 1 to 5 units, as its card says.`;
  return `Each gives ${unitsText(n)} of ${COOLANT_WORD[coolant || "air"]} cooling, for ${coolant ? `${COOLANT_WORD[coolant]}-cooled` : "air-cooled"} machines only; each computer needs 1 to 5 units, as its card says.`;
}

// The memory board's rules, as on the real hardware: a 2017 mining board took
// two desktop DDR4 sticks; A100-era servers had 32 DDR4 slots, H100-era
// servers 32 DDR5 slots, and the two kinds don't fit the same slots.

function boardText(facilityId, part) {
  if (facilityId === "mine") return "The mining board has 2 DDR4 slots and takes 32 GB at most.";
  if (part.gen === "DDR5") return "32 slots. The first DDR5 stick swaps in a DDR5 board and sells the DDR4 sticks back at half price; when the slots are full, a bigger stick replaces the smallest.";
  return "The DDR4 server board has 32 slots, so DDR4 tops out at 1 TB; the 2 TB Foundation model needs DDR5.";
}

function prestigeInfo(state) {
  const investors = state?.investors || 0;
  const claim = investorsFor(earthLifetime(state));
  const nextAt = Math.pow(claim + 1, 2) * PRESTIGE_UNIT;
  const now = claim > 0
    ? `Prestige now for ${count(claim)} more; the next comes at ${money(nextAt)} earned this run.`
    : `The first comes at ${money(PRESTIGE_UNIT)} earned in one run.`;
  return {
    title: "PRESTIGE",
    text: "Trade in this run for investors: cash, businesses, managers and upgrades reset, and each investor raises all income forever.",
    rows: [
      { label: "YOU HAVE", text: `${count(investors)} investors: +${pctOf(prestigeMult(investors))} income.` },
      { label: "NEXT", text: now },
    ],
  };
}

function forkInfo(state) {
  const points = state?.singularities || 0;
  const bill = forkCost(points);
  const next = singularityMult(points + 1);
  const maxed = next <= singularityMult(points);
  return {
    title: "FORK THE TIMELINE",
    text: maxed
      ? "A bigger reset that spends investors. You've reached the ×4 cap, so forking adds no more income."
      : `A bigger reset: spend ${count(bill)} investors to restart the run for income ×${next.toFixed(1)} forever, a higher income limit and another specialty slot. You have ${count(state?.investors || 0)} investors.`,
  };
}

function shopInfo(state, id) {
  const item = SHOP.find((s) => s.id === id);
  if (!item) return null;
  const cost = id === "petty" ? pettyCost(state) : item.cost;
  const tokens = Math.floor(state?.tokens || 0);
  const rest = item.blurb.slice(firstSentence(item.blurb).length).trim();
  return {
    title: item.name.toUpperCase(),
    text: `${firstSentence(item.blurb)} ${cost > 0 ? `It costs ${cost} era tokens; you have ${tokens}.` : `It's free; you have ${tokens} tokens.`}`,
    rows: rest ? [{ label: "RULES", text: rest }] : [],
  };
}

function labInfo(state, id) {
  const item = LAB_PROJECTS.find((l) => l.id === id);
  if (!item) return null;
  return {
    title: item.name,
    text: item.blurb,
    rows: [
      { label: "COST", text: `${item.cost} R&D points; you have ${rd(state?.data || 0)}.` },
      ...Object.entries(item.materials || {}).map(([key, n]) => ({ label: "MATERIAL", text: `${n} ${key}; you have ${Math.floor(state?.supply?.[key] || 0)}.` })),
    ],
  };
}

function specialtyInfo(state, id) {
  const spec = SPECIALTIES.find((s) => s.id === id);
  if (!spec) return null;
  const mine = (state?.specialties || []).includes(id);
  return {
    title: spec.name,
    text: `A company focus you keep through every prestige: ${spec.blurb.replace(/\.$/, "")}. ${mine ? "It's yours." : `Costs ${specialtyCost(state).toLocaleString("en-US")} R&D points (it doubles every 15 years of the game) and ${Math.round(RESEARCH_MS / 1000)} seconds of research.`}`,
  };
}

function milestoneInfo(state, id) {
  const peak = investorPeak(state);
  const i = INVESTOR_MILESTONES.findIndex((m) => m.id === id);
  const m = INVESTOR_MILESTONES[i];
  if (!m) return null;
  const nextIndex = INVESTOR_MILESTONES.findIndex((x) => peak < x.at);
  const hidden = peak < m.at && i !== nextIndex;
  if (hidden) return { title: "???", text: `${LOCKED_TEXT} It shows once you reach the milestone before it.` };
  return {
    title: m.title,
    text: m.text,
    rows: [{ label: "NOW", text: peak >= m.at ? "Unlocked for good." : `Reach ${count(m.at)} investors at once; your best is ${count(peak)}.` }],
  };
}

function rdInfo(state) {
  return {
    title: "R&D POINTS",
    text: `The one research currency, made only by research machines in ${HUB_LABEL} > RESEARCH SERVERS: ${rate(serverOutput(state).perSecond)} a second now, at half rate while away. Spend them on research, the TECH timeline and lab projects; they're never lost.`,
    rows: serverOutput(state).perSecond > 0 ? [{ label: "AWAY", text: awayLine(state, "the servers") }] : [],
  };
}

function challengeInfo(state, id) {
  const c = CHALLENGES.find((x) => x.id === id);
  if (!c) return null;
  const active = state?.challenge?.id === id;
  const goal = active ? activeChallengeGoal(state) : scaledChallengeGoal(c, state);
  const won = (state?.challengesDone || []).includes(id);
  return {
    title: c.name,
    text: `${c.blurb} Reach ${money(goal)} in that run to win +${Math.round(c.reward * 100)}% all income forever; starting one resets cash and businesses like a prestige, but investors stay.`,
    rows: [{ label: "NOW", text: won ? "Won." : active ? "Running now." : state?.prestiged ? "Ready to start." : "Opens after your first prestige." }],
  };
}

function projectInfo(state, id) {
  const p = PROJECTS.find((x) => x.id === id);
  if (!p) return null;
  if (!projectRevealed(state, p)) return { title: "???", text: `${LOCKED_TEXT} Reach more eras to reveal this project.` };
  const done = (state?.projectsDone || []).includes(id);
  return {
    title: p.name,
    text: `A big goal that finishes on its own: ${p.blurb.replace(/\.$/, "").replace(/^./, (c) => c.toLowerCase())}. It pays +${Math.round(p.reward * 100)}% all income forever and ${p.tokens} era tokens.`,
    rows: [{ label: "NOW", text: done ? "Finished." : "Not reached yet." }],
  };
}

// Space rows (Space Age C2, Andrew Dec 20, 2026): the "?" on a Space row, its
// manager and the next masked row. Space has no materials, TECH generations or
// opening timers; a row opens once you own one of the row before it.
function spaceRow(state, id) {
  const index = spaceIndexOf(id);
  const rows = spaceOnScreen(state) ? state.biz : state?.worlds?.space?.biz;
  return { index, cfg: SPACE_BUSINESSES[index], row: (Array.isArray(rows) ? rows[index] : null) || {} };
}

function spaceInfo(state, id) {
  const { index, cfg, row } = spaceRow(state, id);
  if (!cfg) return null;
  const owned = row.owned || 0;
  const cycle = effectiveCycleMs(cfg, state);
  let does = `Each one pays ${money(payOne(state, cfg, owned))} every ${secs(cycle)}`;
  if (owned > 0) {
    const perSec = (payOne(state, cfg, owned) * owned * 1000) / cycle;
    does += isManaged(row) || row.running ? `; your ${count(owned)} make ${money(perSec)} a second.` : `; tap the picture to run your ${count(owned)}, or hire its manager.`;
  } else {
    does += ".";
  }
  const rows = [{ label: "SPACE", text: "Space has its own cash, earnings and upgrades. Investors, forks, tokens, badges and R&D are shared with Earth. A prestige or fork starts both worlds over." }];
  const next = nextMilestone(owned);
  if (next) rows.push({ label: "NEXT MILESTONE", text: `${next.speed ? `${next.speed}× speed` : `${next.mult}× pay`} at ${next.owned} owned.` });
  const after = SPACE_BUSINESSES[index + 1];
  if (after && owned < 1) rows.push({ label: "NEXT ROW", text: "The next Space row opens when you own 1 of these." });
  return { title: cfg.name.toUpperCase(), text: `${cfg.era}. ${cfg.tagline} ${does}`, rows };
}

function spaceManagerInfo(state, id) {
  const { index, cfg, row } = spaceRow(state, id);
  if (!cfg) return null;
  const need = managerNeed(index);
  const owned = row.owned || 0;
  const what = `The ${cfg.managerName} runs ${cfg.name} for you, every cycle, without a tap.`;
  const does = row.manager
    ? "Hired: it keeps running while you're on Earth or away, paid at half speed when you come back, up to your away cap."
    : owned < need
      ? `Hire one once you own ${need}; you have ${count(owned)}.`
      : `Hire for ${money(cfg.managerCost)}.`;
  return { title: cfg.managerName.toUpperCase(), text: `${what} ${does}` };
}

function spaceLockedInfo(state, index) {
  const cfg = SPACE_BUSINESSES[Number(index)];
  const prev = SPACE_BUSINESSES[Number(index) - 1];
  if (!cfg || !prev) return null;
  return { title: "??? — NEXT SPACE ROW", text: `${LOCKED_TEXT} ${cfg.era}. Own 1 of the ${prev.name} to open it.` };
}

// Moon Rocks (Space Age Stage 4): the "?" on the Space chip and the BONUSES panel.
function moonRocksInfo(state) {
  const m = moonOf(state);
  const rows = [
    { label: "EARNING", text: `Space's earnings this run pay them as they grow: the first at ${money(nextMoonRockAt(0))}, the second at ${money(nextMoonRockAt(1))}, and so on (the same curve as investors). Each is yours the moment it comes, through prestige and forks.` },
    { label: "SPENDING", text: "UPGRADES > BONUSES: Earth income +2% a level (up to 50), Earth cycles 1% faster a level (up to 25), TECH research 2% cheaper a level (up to 20). Level n costs n rocks. Space itself gets none of these." },
    { label: "YOURS", text: `${m.have.toLocaleString("en-US")} to spend, ${m.earned.toLocaleString("en-US")} earned so far.` },
  ];
  return { title: "MOON ROCKS", text: "Moon Rocks come only from Space; money can't buy them.", rows };
}

const KINDS = {
  moonrocks: moonRocksInfo,
  space: spaceInfo,
  "space-manager": spaceManagerInfo,
  "space-locked": spaceLockedInfo,
  challenge: challengeInfo,
  project: projectInfo,
  era: eraInfo,
  "locked-era": lockedEraInfo,
  manager: managerInfo,
  "upgrade-rev": (state, id) => upgradeInfo(state, id, "rev"),
  "upgrade-spd": (state, id) => upgradeInfo(state, id, "spd"),
  materials: (state, shown) => materialsInfo(state, shown),
  money: moneyInfo,
  topbar: (state, opts) => topBarInfo(state, opts || {}),
  foreman: foremanInfo,
  research: researchInfo,
  facility: facilityInfo,
  part: (state, id) => {
    const [facilityId, partId] = String(id).split(":");
    return partInfo(state, facilityId, partId);
  },
  prestige: prestigeInfo,
  fork: forkInfo,
  shop: shopInfo,
  lab: labInfo,
  specialty: specialtyInfo,
  milestone: milestoneInfo,
  rd: rdInfo,
};

const MULTI_NAME = { sli: "Duet and a bridge", nvlink: "Duet and a Raster Link bridge", cf: "CrossFlame and a bridge", xdma: "CrossFlame, no bridge needed" };
export function itemInfo(kind, id, state) {
  const fn = KINDS[kind];
  if (!fn) return null;
  try {
    return fn(state || {}, id) || null;
  } catch {
    return null;
  }
}
