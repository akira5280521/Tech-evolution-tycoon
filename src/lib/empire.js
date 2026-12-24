// Meta progression that sits on top of the era ladder: named upgrades, mastery,
// challenges, mega-projects, research, the token shop, boardroom events, and
// singularity. Every Empire Bonuses source multiplies, then a soft ceiling
// that rises with singularity points keeps the product finite.

import { blankFacilities, facilityReport, noteFacilityNews, plantsHaveParts, readFacilities, recentNews, settleStages } from "./facilities.js";
import { advanceResearch, awayBankCap, awayBankHours, serverOutput } from "./research.js";
import { playerYear } from "./eraYear.js";
import { generationPayMult } from "./generations.js";
import { anniversaryMult } from "./anniversaries.js";
import { blankTutorial } from "./tutorial.js";
import { ROOMS, exhibitStatus, roomComplete } from "./museum.js";
import { badgeIcon } from "./badgeIcons.js";
import { readRigs } from "./rigs.js";
import { settleLadder } from "./ladder.js";
import { addEarthCash, cloneWorlds, earthBiz, earthView, ladderOf, provideEconomy, spendEarthCash } from "./world.js";
import { spaceRowOpen } from "./worldSpace.js";
import { moonIncomeMult, moonSpeedMult, readMoonRocks, settleMoonRocks } from "./moonRocks.js";
import { noteContractProgress } from "./contracts.js";
import { COMPUTE_RECORDS, computePower, flopsLabel, moorePoints } from "./compute.js";
import {
  BUSINESSES,
  ERA_GATE,
  MILESTONES,
  OFFLINE_CAP_MS,
  PROJECT_MS,
  RESEARCH_MS,
  SUPPLY_KEYS,
  ERA_MATERIAL,
  REFINED,
  REFINE_BATCH,
  REFINE_MS,
  REFINE_RATIO,
  UPGRADE_MS,
  blankSupply,
  blockedByGlass,
  activeGateHold,
  eraEarnNeed,
  eraOpen,
  eraStarted,
  gateEarnings,
  indexOfBusiness,
  isManaged,
  managerNeed,
  milestoneMult,
  milestoneSpeed,
  money,
  normalizeBuyMode,
  prestigeMult,
} from "./gameConfig.js";

export const SINGULARITY_MAX = 4;
// Every R&D price and grant below (specialties, lab projects, samples,
// dilemmas) is on the scale of the old era rate (0.001 a second per era),
// which the starter punch-card machine now stands in for (0.0.29).
// Eras made 0.001 R&D a second each until 0.0.29; now research machines do.
export const DATA_PER_ERA = 0;
// The base (and the floor) of a permanent perk's price in R&D points, and what
// a job started before the year-based price existed still costs.
export const SPECIALTY_COST = 10;
// Speed gate, mastery bar and badge count live on each era in BUSINESSES, so
// the order of the rows can change without shifting these numbers.
export function speedNeed(index, state = null) {
  return ladderOf(state)[index]?.speedNeed ?? 150;
}

export function masteryNeed(index, state = null) {
  return ladderOf(state)[index]?.masteryNeed ?? 200;
}

// Fork 1, 2, 3… costs this many investors. The curve is meant to put the first
// fork around day 5-7 of active play and the x4 cap months out.
export function forkCost(points) {
  const n = Math.max(0, Math.floor(Number(points)) || 0) + 1;
  return Math.round(8500 * Math.pow(n, 1.85));
}


export function upgradeOffer(index, state = null) {
  const cfg = ladderOf(state)[index];
  const names = cfg.upgrades || ["Revenue Upgrade", "Triple revenue.", "Speed Upgrade", "Twice the speed."];
  return {
    id: cfg.id,
    index,
    rev: {
      kind: "rev",
      name: names[0],
      blurb: names[1],
      badge: "X3 REV",
      cost: cfg.revCost ?? cfg.managerCost * 10,
      need: 0,
    },
    spd: {
      kind: "spd",
      name: names[2],
      blurb: names[3],
      badge: "2X SPD",
      cost: cfg.spdCost ?? cfg.managerCost * 200,
      need: speedNeed(index, state),
    },
  };
}

// Boardroom dilemmas. Each offers two shapes of the same moment. Effects:
//   tokens: era tokens   data: research data   cash: seconds of current income
//   boost: minutes of the x1.15 revenue boost
// Which dilemma appears is random, and the same one does not appear twice in a
// row. Each choice's reward is fixed.
// from / to: the first and last era (row id) the event fits; the player's
// furthest era must be inside that span. No `from` means any era.
// once: a real one-time event in history (the Millennium Bug). It happens at
// most once a game, even across prestige and forks.
export const DILEMMAS = [
  {
    id: "grant",
    from: "tubes", // governments fund computing from ENIAC on
    title: "GOVERNMENT GRANT",
    text: "The Ministry of Computing offers a research grant - in two shapes.",
    choices: [
      { key: "a", label: "FILE THE PAPERWORK", effects: { tokens: 2 } },
      { key: "b", label: "SELL THE AUTOMATION", effects: { boost: 5 } },
    ],
  },
  {
    id: "patent",
    title: "PATENT TROLL",
    text: "A shell company claims it invented the on/off switch and wants a cut.",
    choices: [
      { key: "a", label: "FIGHT IT IN COURT", effects: { data: 3 } },
      { key: "b", label: "SETTLE AND CROSS-LICENSE", effects: { cash: 20 } },
    ],
  },
  {
    id: "expo",
    from: "homepc", // computer fairs start in the late 1970s
    title: "COMPUTER EXPO",
    text: "You have a booth at the biggest trade show of the year.",
    choices: [
      { key: "a", label: "WORK THE CROWD", effects: { boost: 5 } },
      { key: "b", label: "SELL THE DEMO UNITS", effects: { cash: 25 } },
    ],
  },
  {
    id: "intern",
    title: "THE SUMMER INTERN",
    text: "A brilliant intern rewired the break-room toaster. Where do they go next?",
    choices: [
      { key: "a", label: "SEND THEM TO R&D", effects: { data: 3 } },
      { key: "b", label: "LEND THEM TO SALES", effects: { tokens: 3 } },
    ],
  },
  {
    id: "cover",
    from: "cpu", // computing magazines start in the mid 1970s
    title: "MAGAZINE COVER",
    text: "A computing magazine wants your flagship machine on the front page.",
    choices: [
      { key: "a", label: "DO THE PHOTO SHOOT", effects: { tokens: 3 } },
      { key: "b", label: "OPEN PRE-ORDERS", effects: { cash: 30 } },
    ],
  },
  {
    id: "overclock",
    from: "cpu",
    title: "OVERCLOCK THE LINE",
    text: "The engineers swear the machines can run hotter. The fire marshal is less sure.",
    choices: [
      { key: "a", label: "PUSH IT", effects: { boost: 5 } },
      { key: "b", label: "LOG THE THERMALS", effects: { data: 2 } },
    ],
  },
  {
    id: "hackathon",
    from: "gpu", // hackathons start in 1999
    title: "WEEKEND HACKATHON",
    text: "Local hackers want to use your servers for a 48-hour coding marathon.",
    choices: [
      { key: "a", label: "SPONSOR IT", effects: { tokens: 1, data: 2 } },
      { key: "b", label: "RENT THEM THE RACKS", effects: { cash: 20 } },
    ],
  },
  {
    id: "y2k",
    // The Millennium Bug: the late home-computer years, and only once a game.
    from: "homepc",
    to: "gpu",
    once: true,
    title: "MILLENNIUM BUG",
    text: "Clients panic that every clock will roll back to 1900 at midnight.",
    choices: [
      { key: "a", label: "PATCH EVERYTHING", effects: { data: 3 } },
      { key: "b", label: "SELL CONSULTING HOURS", effects: { cash: 30 } },
    ],
  },
];

// Historical shortages: real supply crunches, once a game each, in the era
// they happened. Paying keeps the line running; waiting halves what that
// material's rows make for a while, with a little R&D from working around it.
// Left to expire, the shortage just hits.
export const SHORTAGES = [
  {
    id: "short-dram",
    from: "laptops",
    to: "multimedia",
    key: "wafers",
    title: "1988 MEMORY CHIP SHORTAGE",
    text: "Memory chips are scarce worldwide and prices have tripled. Your wafer suppliers want more money.",
  },
  {
    id: "short-taiwan",
    from: "gpu",
    to: "phones",
    key: "wafers",
    title: "1999 TAIWAN EARTHQUAKE",
    text: "A 7.7 earthquake has knocked out power to the chip plants of Hsinchu. Wafers are late.",
  },
  {
    id: "short-thailand",
    from: "tablets",
    to: "rgb",
    key: "glass",
    title: "2011 THAILAND FLOODS",
    text: "Floods have closed the factories that make disk drive parts, glass platters included.",
  },
  {
    id: "short-crypto",
    from: "ai",
    to: "quantum",
    key: "silicon",
    title: "2017 CRYPTO MINING RUSH",
    text: "Miners are buying every graphics card they can find, and the chips to make more.",
  },
  {
    id: "short-chips",
    from: "vr",
    to: "supercluster",
    key: "wafers",
    title: "2020 CHIP SHORTAGE",
    text: "Lockdowns, demand for home computers and a fab fire have left the world short of chips.",
  },
].map((x) => ({
  ...x,
  once: true,
  shortage: true,
  choices: [
    { key: "a", label: "PAY THE SPOT PRICE", effects: { pay: 60 } },
    { key: "b", label: "WAIT IT OUT", effects: { shortage: { key: x.key, minutes: 10 }, data: 2 } },
  ],
}));
// Famous hardware flaws, once each in their years. Recall and replace, or
// ride it out while that row earns half. Company names are parody.
export const RECALLS = [
  {
    id: "recall-fdiv",
    from: "multimedia",
    to: "accel3d",
    era: "cpu",
    title: "1994 DIVISION BUG",
    text: "A maths professor has found that your 586 chip gets some divisions wrong, in rare cases. Buyers want new chips. In 1994 the real maker swapped them for anyone who asked, at a cost of $475 million.",
  },
  {
    id: "recall-caps",
    from: "gpu",
    to: "cloud",
    era: "homepc",
    title: "2002 BAD CAPACITORS",
    text: "Capacitors on your motherboards are bulging and leaking, and PCs are dying a year or two in. From about 1999 to 2007 a bad electrolyte batch spread through the industry.",
  },
  {
    id: "recall-rrod",
    from: "phones",
    to: "tablets",
    era: "consoles",
    title: "2007 THREE RED LIGHTS",
    text: "Your newest console overheats, flashes three red lights and dies. In 2007 the real maker extended the warranty to three years and set aside more than $1 billion.",
  },
  {
    id: "recall-chipset",
    from: "tablets",
    to: "rgb",
    era: "cpu",
    title: "2011 CHIPSET RECALL",
    text: "A flaw in your new chipset can slowly wear out its disk ports. In 2011 the real maker stopped shipping, fixed the chip and replaced the boards, at about $700 million.",
  },
  {
    id: "recall-battery",
    from: "ai",
    to: "quantum",
    era: "phones",
    title: "2016 PHONE BATTERY FIRES",
    text: "Your big-screen phone's battery can swell and catch fire. Airlines are banning it. In 2016 the real maker recalled every one and stopped making it.",
  },
].map((x) => ({
  ...x,
  once: true,
  recall: true,
  choices: [
    { key: "a", label: "RECALL AND REPLACE", effects: { pay: 60 } },
    { key: "b", label: "RIDE IT OUT", effects: { recall: { era: x.era, minutes: 10 } } },
  ],
}));
export const RECALL_MS = 10 * 60 * 1000;
export const SHORTAGE_MS = 10 * 60 * 1000;

// A shortage or recall under way, guarded against a clock moved back (same
// rule as jobDone below). They store only until, and every one lasts ten
// minutes, so it started at until - 10 min. If the clock now reads more than
// 5 s before that start, the event counts as over instead of running on.
const eventOn = (ev, now, length) =>
  !!ev && now > 0 && now < (ev.until || 0) && !(now < (ev.until || 0) - length - 5000);

// The share a row earns right now: half while it rides out a recall.
export function recallMult(state, id, now = 0) {
  const r = state?.recall;
  return r && r.era === id && eventOn(r, now, RECALL_MS) ? 0.5 : 1;
}

const ALL_DILEMMAS = () => [...DILEMMAS, ...SHORTAGES, ...RECALLS];

// The material in a shortage right now (its rows make half), or null.
export function shortageOn(state, now = 0) {
  const sh = state?.shortage;
  return eventOn(sh, now, SHORTAGE_MS) ? sh.key : null;
}

// Any event id a save might hold: dilemmas, shortages and recalls.
export function isDilemmaId(id) {
  return ALL_DILEMMAS().some((d) => d.id === id);
}

export function dilemmaSpec(id) {
  return ALL_DILEMMAS().find((d) => d.id === id) || DILEMMAS[0];
}

// True when the player's furthest era is between `from` and `to` (row ids).
export function inEraSpan(state, from, to) {
  const reached = currentEraIndex(state);
  const start = from ? BUSINESSES.findIndex((cfg) => cfg.id === from) : 0;
  const end = to ? BUSINESSES.findIndex((cfg) => cfg.id === to) : BUSINESSES.length - 1;
  return reached >= 0 && reached >= start && reached <= end;
}

// One-time world events that already happened this game.
export function eventDone(state, id) {
  return (state?.eventsDone || []).includes(id);
}

export function markEventDone(state, id) {
  if (eventDone(state, id)) return;
  state.eventsDone = [...(state.eventsDone || []), id];
}

// Events that fit the player's era and haven't used up their one time.
// The last one shown sits out a turn unless it's the only choice.
function pickDilemma(state) {
  // A shortage in its years comes first: it only happens once.
  const crunch = SHORTAGES.find((d) => inEraSpan(state, d.from, d.to) && !eventDone(state, d.id));
  if (crunch) return crunch;
  const flaw = RECALLS.find((d) => inEraSpan(state, d.from, d.to) && !eventDone(state, d.id));
  if (flaw) return flaw;
  const fits = DILEMMAS.filter((d) => inEraSpan(state, d.from, d.to) && !(d.once && eventDone(state, d.id)));
  const pool = fits.length > 1 ? fits.filter((d) => d.id !== state.lastDilemma) : fits;
  return pool.length ? pool[Math.floor(Math.random() * pool.length)] : null;
}

export const SPECIALTIES = [
  { id: "scale", name: "SCALE", cost: SPECIALTY_COST, blurb: "+25% all income, forever." },
  { id: "velocity", name: "VELOCITY", cost: SPECIALTY_COST, blurb: "Every production cycle 8% faster, forever." },
  { id: "signal", name: "SIGNAL", cost: SPECIALTY_COST, blurb: "+10% all income, forever." },
];

// A permanent perk (SCALE, VELOCITY, SIGNAL) costs 500 x 2^((year - 1970) / 15)
// R&D points, doubling every 15 years, at the game year it is bought (Andrew,
// Dec 3, 2026): 500 in 1970, 690 in 1977, 1,600 in 1995, 6,100 in 2024. The
// price rounds to two significant figures and never drops under the old 10.
export function specialtyCost(state) {
  const year = playerYear(state);
  const raw = 500 * Math.pow(2, (year - 1970) / 15);
  if (!Number.isFinite(raw) || raw <= SPECIALTY_COST) return SPECIALTY_COST;
  const step = Math.pow(10, Math.floor(Math.log10(raw)) - 1);
  return Math.max(SPECIALTY_COST, Math.round(raw / step) * step);
}

export const CHALLENGES = [
  {
    id: "glass",
    name: "GLASS CEILING",
    blurb: "Vacuum Tubes only - no other era unlocks for the whole run.",
    goal: 450000000,
    reward: 0.1,
    limitMs: 0,
  },
  {
    id: "noboss",
    name: "NO BOSSES",
    blurb: "No managers - you fire every batch yourself, in any era.",
    goal: 850000000,
    reward: 0.1,
    limitMs: 0,
  },
  {
    id: "speed",
    name: "SPEEDRUN",
    blurb: "Earn this run's goal before the clock hits 90 minutes.",
    goal: 3200000000,
    reward: 0.1,
    limitMs: 90 * 60 * 1000,
  },
];

// Career earnings goals for the two early mega-projects. Dollar amounts are
// a design call so the 1860s cable is first and cheapest, not a $10B gate
// sitting behind later owned-count work.
export const CABLE_NEED = 5e6;
export const MAINFRAME_NEED = 1e8;

export const PROJECTS = [
  { id: "cable", name: "TRANSCONTINENTAL CABLE", blurb: "Career earnings reach $5.00M.", reward: 0.1, tokens: 20,
    check: (s) => (s.careerEarnings || 0) >= CABLE_NEED },
  { id: "mainframe", name: "NATIONAL MAINFRAME", blurb: "Career earnings reach $100.00M.", reward: 0.1, tokens: 20,
    check: (s) => (s.careerEarnings || 0) >= MAINFRAME_NEED },
  // Later projects pay a smaller bonus each so the set stays inside the soft ceiling.
  { id: "arpanet", name: "ARPANET NODE", blurb: "Own 100 Punch Cards and 100 Transistors at once.", reward: 0.05, tokens: 15, eras: ["punchcards", "transistors"],
    check: (s) => owns(s, "punchcards", 100) && owns(s, "transistors", 100) },
  { id: "apollo", name: "APOLLO GUIDANCE COMPUTER", blurb: "Own 150 Integrated Circuits at once.", reward: 0.05, tokens: 15, eras: ["ics"],
    check: (s) => owns(s, "ics", 150) },
  { id: "homebrew", name: "HOMEBREW COMPUTER CLUB", blurb: "Own 100 each of Punch Cards, Transistors, Integrated Circuits, Microprocessors and Home Computers at once.", reward: 0.05, tokens: 15, eras: ["punchcards", "transistors", "ics", "cpu", "homepc"],
    check: (s) => ["punchcards", "transistors", "ics", "cpu", "homepc"].every((id) => owns(s, id, 100)) },
  { id: "y2k", name: "Y2K PATCH", blurb: "Career earnings reach $1.00Qa.", reward: 0.05, tokens: 15,
    check: (s) => (s.careerEarnings || 0) >= 1e15 },
  { id: "lan", name: "WORLD'S BIGGEST LAN PARTY", blurb: "Own 150 Graphics Cards and 150 RGB Battlestations at once.", reward: 0.05, tokens: 15, eras: ["gpu", "rgb"],
    check: (s) => owns(s, "gpu", 150) && owns(s, "rgb", 150) },
  { id: "orbital", name: "ORBITAL ARRAY", blurb: "Own 25 Quantum Servers at once.", reward: 0.1, tokens: 20, eras: ["quantum"] },
  { id: "timeline", name: "PARALLEL TIMELINE", blurb: "Fork the timeline once.", reward: 0.05, tokens: 15,
    check: (s) => (s.singularities || 0) >= 1 },
];

function owns(state, id, n) {
  return (earthBiz(state)[indexOfBusiness(id)]?.owned || 0) >= n;
}

// The furthest era the player has discovered: on screen now, or proven by a
// badge, mastery or Museum card from an earlier run. Everything up to it is
// discovered. Locked items for eras past it stay hidden ("???").
export function furthestRevealedEra(state) {
  const earned = new Set(state?.badgesEarned || []);
  const museum = state?.museum || [];
  let furthest = 0;
  BUSINESSES.forEach((cfg, i) => {
    const onScreen = eraOpen(state, i);
    const proven = earned.has(`era-${cfg.id}`) || earned.has(`master-${cfg.id}`) || museum.some((id) => id.startsWith(`${cfg.id}-`));
    if (onScreen || proven) furthest = i;
  });
  return furthest;
}

export function eraRevealed(state, index) {
  return index <= furthestRevealedEra(state);
}

export function projectRevealed(state, project) {
  if ((state?.projectsDone || []).includes(project.id)) return true;
  return (project.eras || []).every((id) => eraRevealed(state, indexOfBusiness(id)));
}

export const SHOP = [
  { id: "crate", name: "Daily Crate", cost: 0, blurb: "+6 era tokens, once each local day." },
  { id: "petty", name: "Petty Cash", cost: 18, blurb: "30 seconds of your current income. Costs 6 more tokens each time. Needs 40 tokens earned from play." },
  { id: "sample", name: "Research Sample", cost: 36, blurb: "+5 R&D points. Up to 20 samples. Needs 70 tokens earned from play." },
  { id: "key", name: "Master Key", cost: 55, blurb: "The next manager you hire is free. Once. Needs 110 tokens earned from play." },
];

// Lab projects: ways to spend spare research data at any time, each at a
// fixed price shown up front. No chance rolls.
export const LAB_OVERCLOCK = { cost: 4, ms: 10 * 60 * 1000, coolMs: 20 * 60 * 1000, mult: 1.5 };
export const LAB_PATENT = { cost: 3, tokens: 1, perDay: 5 };
export const LAB_CREW = { cost: 8 };
// Lab projects that also use materials.
export const LAB_FAB = { cost: 4, materials: { wafers: 400 }, tokens: 1, perDay: 3 };
export const LAB_CLEAN = { cost: 5, materials: { polysilicon: 100 }, ms: 15 * 60 * 1000, speed: 1.25 };
export const LAB_PROJECTS = [
  { id: "overclock", name: "OVERCLOCK", cost: LAB_OVERCLOCK.cost, blurb: "All income x1.5 for 10 minutes. Then the lab needs 20 minutes to cool down." },
  { id: "patent", name: "PATENT FILING", cost: LAB_PATENT.cost, blurb: "Trade R&D points for 1 era token. Up to 5 filings a day." },
  { id: "crew", name: "INSTALL CREW", cost: LAB_CREW.cost, blurb: "Upgrades install instantly instead of taking 12 seconds. Buy once, keep forever." },
  { id: "fab", name: "FAB TEST RUN", cost: LAB_FAB.cost, materials: LAB_FAB.materials, blurb: "Run 400 wafers through a test line for 1 era token. Up to 3 runs a day." },
  { id: "cleanroom", name: "CLEAN ROOM", cost: LAB_CLEAN.cost, materials: LAB_CLEAN.materials, blurb: "Line a clean room with 100 polysilicon: TECH research runs 25% faster for 15 minutes." },
];

// Away shifts (T4 item 42): Lab Projects, bought with R&D points in their
// era, that each add hours to how long time away pays for. Earned, never paid.
export const AWAY_SHIFTS = [
  { id: "pager", name: "ON-CALL PAGER", year: 1959, cost: 20, hours: 4, blurb: "Someone can be reached overnight: time away pays for 4 more hours." },
  { id: "operator", name: "NIGHT OPERATOR", year: 1968, cost: 90, hours: 4, blurb: "A night-shift operator keeps the machines fed: 4 more hours away." },
  { id: "remote", name: "REMOTE MONITORING", year: 1992, cost: 450, hours: 4, blurb: "Dial in and check the plant from home: 4 more hours away." },
];

export function awayShifts(state) {
  const n = Math.floor(Number(state?.lab?.awayShifts) || 0);
  return Math.max(0, Math.min(AWAY_SHIFTS.length, n));
}

export function blankLab() {
  return { overclockUntil: 0, coolUntil: 0, patentDay: null, patents: 0, crew: false, fabDay: null, fabs: 0, cleanUntil: 0, queueSlots: 0, awayShifts: 0, fieldEngineers: false, stagesSeen: [] };
}

export function cleanLab(raw, now = Date.now()) {
  const l = raw && typeof raw === "object" ? raw : {};
  const n = (v) => (typeof v === "number" && Number.isFinite(v) && v >= 0 ? v : 0);
  // A timer can't run longer than a real one (bad clock or edited code).
  const overclockUntil = Math.min(n(l.overclockUntil), now + LAB_OVERCLOCK.ms);
  const coolUntil = Math.min(n(l.coolUntil), now + LAB_OVERCLOCK.ms + LAB_OVERCLOCK.coolMs);
  const patentDay = typeof l.patentDay === "string" && /^\d{4}-\d{2}-\d{2}$/.test(l.patentDay) ? l.patentDay : null;
  const fabDay = typeof l.fabDay === "string" && /^\d{4}-\d{2}-\d{2}$/.test(l.fabDay) ? l.fabDay : null;
  return {
    overclockUntil,
    coolUntil,
    patentDay,
    patents: Math.min(LAB_PATENT.perDay, Math.floor(n(l.patents))),
    crew: !!l.crew,
    fabDay,
    fabs: Math.min(LAB_FAB.perDay, Math.floor(n(l.fabs))),
    cleanUntil: Math.min(n(l.cleanUntil), now + LAB_CLEAN.ms),
    // Research queue slots earned (0-4), kept for good like the crew.
    queueSlots: Math.min(4, Math.floor(n(l.queueSlots))),
    // Away shifts earned (0-3), kept for good. Older saves have none.
    awayShifts: Math.min(AWAY_SHIFTS.length, Math.floor(n(l.awayShifts))),
    // Field engineers (T5 item 61), kept for good. Older saves have none.
    fieldEngineers: !!l.fieldEngineers,
    // Staged jobs done before (career): a repeat takes half as long.
    stagesSeen: Array.isArray(l.stagesSeen) ? l.stagesSeen.filter((k) => typeof k === "string").slice(-400) : [],
  };
}

export function overclockOn(state, now) {
  return now > 0 && now < (state?.lab?.overclockUntil || 0);
}

function fabsToday(state, now) {
  const lab = state.lab || blankLab();
  return lab.fabDay === dayHelpers(now).localDayKey ? lab.fabs || 0 : 0;
}

// TECH research speed from the clean room (1 when it isn't running).
function patentsToday(state, now) {
  const lab = state.lab || blankLab();
  return lab.patentDay === dayHelpers(now).localDayKey ? lab.patents || 0 : 0;
}

export function labQuote(state, id, now = Date.now()) {
  const item = LAB_PROJECTS.find((entry) => entry.id === id);
  if (!item) return { ok: false, reason: "Unknown project." };
  const lab = state.lab || blankLab();
  const data = state.data || 0;
  if (id === "overclock") {
    if (now < (lab.overclockUntil || 0)) return { ok: false, reason: "Overclock is running.", cost: item.cost };
    if (now < (lab.coolUntil || 0)) return { ok: false, reason: "The lab is cooling down.", cost: item.cost };
  }
  if (id === "patent" && patentsToday(state, now) >= LAB_PATENT.perDay) {
    return { ok: false, reason: "No filings left today. More tomorrow.", cost: item.cost };
  }
  if (id === "crew" && lab.crew) return { ok: false, reason: "Your install crew is hired.", cost: item.cost };
  if (id === "fab" && fabsToday(state, now) >= LAB_FAB.perDay) return { ok: false, reason: "No test runs left today. More tomorrow.", cost: item.cost };
  if (id === "cleanroom" && now < (lab.cleanUntil || 0)) return { ok: false, reason: "The clean room is running.", cost: item.cost };
  if (data < item.cost) return { ok: false, reason: `Needs ${item.cost} R&D points.`, cost: item.cost };
  for (const [key, n] of Object.entries(item.materials || {})) {
    if ((state.supply?.[key] || 0) < n) return { ok: false, reason: `Needs ${n} ${REFINED[key]?.short || key}.`, cost: item.cost };
  }
  return { ok: true, cost: item.cost };
}

export function buyLabProject(state, id, now = Date.now()) {
  const quote = labQuote(state, id, now);
  if (!quote.ok) return quote;
  state.data -= quote.cost;
  const item = LAB_PROJECTS.find((entry) => entry.id === id);
  if (item?.materials) {
    const supply = { ...(state.supply || {}) };
    for (const [key, n] of Object.entries(item.materials)) supply[key] = Math.max(0, (supply[key] || 0) - n);
    state.supply = supply;
  }
  const lab = { ...(state.lab || blankLab()) };
  let detail = "";
  if (id === "overclock") {
    lab.overclockUntil = now + LAB_OVERCLOCK.ms;
    lab.coolUntil = now + LAB_OVERCLOCK.ms + LAB_OVERCLOCK.coolMs;
    detail = "Overclocked: all income x1.5 for 10 minutes.";
  } else if (id === "patent") {
    const day = dayHelpers(now).localDayKey;
    lab.patents = (lab.patentDay === day ? lab.patents || 0 : 0) + 1;
    lab.patentDay = day;
    // Not a grant: filings don't count as tokens earned from play.
    state.tokens = (state.tokens || 0) + LAB_PATENT.tokens;
    detail = `Patent filed: +${LAB_PATENT.tokens} era token.`;
  } else if (id === "fab") {
    const day = dayHelpers(now).localDayKey;
    lab.fabs = (lab.fabDay === day ? lab.fabs || 0 : 0) + 1;
    lab.fabDay = day;
    state.tokens = (state.tokens || 0) + LAB_FAB.tokens;
    detail = `Test run done: +${LAB_FAB.tokens} era token.`;
  } else if (id === "cleanroom") {
    lab.cleanUntil = now + LAB_CLEAN.ms;
    detail = "Clean room running: TECH research 25% faster for 15 minutes.";
  } else {
    lab.crew = true;
    const job = timedJob(state.upgradeJob);
    if (job && job.readyAt > now) state.upgradeJob = { ...job, readyAt: now };
    detail = "Install crew hired: upgrades now install instantly.";
  }
  state.lab = lab;
  state.modStamp = (state.modStamp || 0) + 1;
  return { ok: true, cost: quote.cost, detail };
}

export function blankMeta() {
  return {
    careerEarnings: 0,
    singularities: 0,
    tokens: 0,
    grants: [],
    data: 0,
    specialties: [],
    upgrades: {},
    challengesDone: [],
    challenge: null,
    projectsDone: [],
    badgesEarned: [],
    shop: { freeManager: false, cashBuys: 0, samples: 0, crateDay: null },
    boostUntil: 0,
    lab: blankLab(),
    dilemma: null,
    lastDilemma: null,
    museum: [],
    rigs: [],
    eventsDone: [],
    contractsDone: [],
    contract: null,
    contractDeferUntil: 0,
    storyEvent: null,
    storyDeferUntil: 0,
    bubble: null,
    nextBubbleAt: 0,
    dilemmaDeferUntil: 0,
    nextDilemmaAt: 0,
    nextWindfallAt: 0,
    prestiged: false,
    supply: blankSupply(),
    storage: {},
    foreman: false,
    sawPit: false,
    facilities: blankFacilities(),
    news: [],
    techDone: [],
    techJob: null,
    techJob2: null,
    techQueue: [],
    goalsDone: [],
    boughtX10: false,
    hubSeen: false,
    // A new game buys its own starter machine; old saves get one once (0.0.29).
    starterGranted: true,
    readySeen: { seeded: true, boost: [], research: [], tech: [], hq: [] },
    tutorial: blankTutorial(),
    orientation: "auto",
    businessesBought: 0,
    managersHired: 0,
    prestigeCount: 0,
    playMs: 0,
    runStartedAt: 0,
    bestEra: 0,
    runs: [],
    researchJob: null,
    upgradeJob: null,
    projectJob: null,
  };
}

const SUPPLY_CAP = 1e9;

export function ensureSupply(state) {
  const next = blankSupply();
  const raw = state.supply && typeof state.supply === "object" ? state.supply : {};
  for (const key of SUPPLY_KEYS) {
    const n = raw[key];
    next[key] = typeof n === "number" && Number.isFinite(n) && n > 0 ? Math.min(SUPPLY_CAP, n) : 0;
  }
  state.supply = next;
  return next;
}

// How many copies of a row the player owns (at least 1, for previews).
function ownedOf(state, cfg) {
  const i = BUSINESSES.findIndex((c) => c.id === cfg?.id);
  const n = state?.biz?.[i]?.owned;
  return Number.isFinite(n) && n > 1 ? n : 1;
}

// A machine only pays for what its materials cover: half the sand it needs
// pays half, and an empty bin pays nothing. The bar keeps cycling either way.
// Every copy of a row needs its own share, so 50 Glass Works need 50 sand a
// cycle, not 1. `cycles` covers a batch of cycles paid at once (offline).
export function supplyFactor(state, cfg, cycles = 1) {
  if (!cfg?.uses) return 1;
  if (state?.challenge?.id === "glass" && cfg.id === "tubes") return 1;
  const supply = ensureSupply(state);
  const batch = ownedOf(state, cfg) * (Number.isFinite(cycles) && cycles > 1 ? cycles : 1);
  let cover = 1;
  for (const [key, need] of Object.entries(cfg.uses)) {
    const want = (Number(need) || 0) * batch;
    if (want <= 0) continue;
    cover = Math.min(cover, (supply[key] || 0) / want);
  }
  if (!Number.isFinite(cover) || cover < 0) cover = 0;
  return Math.min(1, cover);
}

// Storage: each material's bins hold so much. Above the cap, new output is
// lost (FULL); what is already stored is never thrown away. Bigger bins are
// bought with cash and kept through prestige and forks. The cap never drops
// below 100 cycles of what the rows make or use, so a full bin can't stall
// a row mid-cycle: that much is added on top of the bins you bought.
export const STORAGE_BASE = 1000;
export const STORAGE_STEP = 4;
export const STORAGE_MAX = 12;
export function storageLevel(state, key) {
  const n = state?.storage?.[key];
  return Number.isFinite(n) && n > 0 ? Math.min(STORAGE_MAX, Math.floor(n)) : 0;
}
function flowOf(state, key) {
  let make = 0;
  let use = 0;
  BUSINESSES.forEach((cfg, i) => {
    const owned = state?.biz?.[i]?.owned || 0;
    if (!owned) return;
    if (cfg.makes?.[key]) make += (makesOf(state, cfg)[key] || 0) * owned;
    if (cfg.uses?.[key]) use += (Number(cfg.uses[key]) || 0) * owned;
  });
  return Math.max(make, use);
}
export function boughtCap(state, key, level = storageLevel(state, key)) {
  return STORAGE_BASE * STORAGE_STEP ** level;
}
// The bins always hold enough for the next era that opens with this
// material, so a small bin can never block OPEN ERA.
function nextEraStock(state, key) {
  const paid = state?.erasPaid || [];
  const next = BUSINESSES.find((cfg) => !paid.includes(cfg.id) && (ERA_MATERIAL[cfg.id] || []).some((m) => m.key === key));
  return next ? ERA_MATERIAL[next.id].find((m) => m.key === key).amount : 0;
}
export function supplyCap(state, key, level = storageLevel(state, key)) {
  return Math.min(SUPPLY_CAP, Math.max(boughtCap(state, key, level) + 100 * flowOf(state, key), nextEraStock(state, key)));
}
export function supplyFull(state, key) {
  return (state?.supply?.[key] || 0) >= supplyCap(state, key);
}
// What the screen shows as FULL. Supply that sits at the cap ticks a hair
// under it and back as rows draw and refill, so a plain "at the cap" test
// blinks FULL on and off and the layout jumps. The display turns FULL on at
// 99% of the cap and off again only below 98%. Display only: the real cap,
// what is lost past it, and the pace sim all keep using supplyFull.
export const FULL_SHOWN_ON = 0.99;
export const FULL_SHOWN_OFF = 0.98;
const fullShown = new Map();
export function supplyFullShown(state, key) {
  const have = state?.supply?.[key] || 0;
  const cap = supplyCap(state, key);
  const ratio = cap > 0 ? have / cap : have >= cap ? 1 : 0;
  const now = fullShown.get(key) ? ratio >= FULL_SHOWN_OFF : ratio >= FULL_SHOWN_ON;
  fullShown.set(key, now);
  return now;
}
// Tests (and a fresh game) start with nothing shown FULL.
export function resetFullShown() {
  fullShown.clear();
}
// The next bigger bins cost ten times the row that makes the material, and
// six times more each step.
export function storageCost(state, key) {
  const level = storageLevel(state, key);
  if (level >= STORAGE_MAX) return null;
  const made = REFINED[key]?.from || key;
  const maker = BUSINESSES.find((cfg) => cfg.makes?.[made]);
  return (maker?.baseCost || 1000) * 10 * 6 ** level;
}

// The refinery opens once you have reached Integrated Circuits, and stays open.
export function refiningOpen(state) {
  const ics = BUSINESSES.findIndex((cfg) => cfg.id === "ics");
  return Math.max(state?.bestEra || 0, currentEraIndex(state)) >= ics;
}
// How much one tap of REFINE makes now: up to a batch, as much as the raw
// material and the bins allow. 0 when it can't run.
export function refineAmount(state, key) {
  const spec = REFINED[key];
  if (!spec || !refiningOpen(state) || timedJob(state?.refineJob)) return 0;
  const raw = Math.floor((state?.supply?.[spec.from] || 0) / REFINE_RATIO);
  const room = Math.floor(supplyCap(state, key) - (state?.supply?.[key] || 0));
  return Math.max(0, Math.min(REFINE_BATCH, raw, room));
}
// Why REFINE can't run, in the words the button shows, or null when it can.
// The button used to say "NEED 10 COPPER PER UNIT" whenever it was off, even
// with plenty of copper and the OF copper bins full (audit Dec 4, 2026).
export function refineBlock(state, key) {
  const spec = REFINED[key];
  if (!spec) return "NOTHING TO REFINE";
  if (!refiningOpen(state)) return "OPENS WITH INTEGRATED CIRCUITS";
  if (timedJob(state?.refineJob)) return "THE REFINERY IS BUSY";
  if (Math.floor(supplyCap(state, key) - (state?.supply?.[key] || 0)) <= 0) return `${(REFINED[key].short || key).toUpperCase()} BINS FULL`;
  if (Math.floor((state?.supply?.[spec.from] || 0) / REFINE_RATIO) <= 0) return `NEED ${REFINE_RATIO} ${spec.from.toUpperCase()} PER UNIT`;
  return null;
}
export function startRefine(state, key, now) {
  const amount = refineAmount(state, key);
  if (!(amount > 0)) return false;
  const from = REFINED[key].from;
  state.supply = { ...ensureSupply(state), [from]: Math.max(0, (state.supply[from] || 0) - amount * REFINE_RATIO) };
  state.refineJob = { id: key, amount, startedAt: now, readyAt: now + REFINE_MS };
  return true;
}

export function buyStorage(state, key) {
  if (!SUPPLY_KEYS.includes(key)) return false;
  const cost = storageCost(state, key);
  if (cost == null || !spendEarthCash(state, cost)) return false;
  state.storage = { ...(state.storage || {}), [key]: storageLevel(state, key) + 1 };
  return true;
}

// Lifetime totals for the material badges: made (by rows or the refinery)
// and sold. Kept for good.
function countMade(state, key, n) {
  if (!(n > 0) || !Number.isFinite(n)) return;
  state.materialsMade = { ...(state.materialsMade || {}), [key]: (state.materialsMade?.[key] || 0) + n };
}

// The material market: sell spare stock for a little cash, or swap one
// material for another. Prices are tiny and set by the era that makes the
// material (a twentieth of one cycle of that row's pay), and drift slowly,
// ±15% over a six-hour swing that's the same for everyone. Swaps lose 10%.
// Every material drifts in step (one phase for the whole market). Until
// Dec 5, 2026 each had its own phase, so the ratio between two materials
// swung and a swap there and back could gain: filament -> copper -> filament
// returned up to +47% every six hours after both fees. In step, the ratio is
// fixed and a round trip always returns (1 - SWAP_FEE)^2 = 81%.
export const MARKET_LOT = 100;
export const SWAP_FEE = 0.1;
const DRIFT_MS = 6 * 60 * 60 * 1000;
const DRIFT_PHASE = 1.7;
export function materialPrice(key, now = Date.now()) {
  const made = REFINED[key]?.from || key;
  const maker = BUSINESSES.find((cfg) => cfg.makes?.[made]);
  if (!maker) return 0;
  const base = (maker.revenue || 1) * 0.05 * (REFINED[key] ? REFINE_RATIO * 1.2 : 1);
  return base * (1 + 0.15 * Math.sin((2 * Math.PI * now) / DRIFT_MS + DRIFT_PHASE));
}
export function sellMaterial(state, key, amount, now = Date.now()) {
  const have = Math.floor(state?.supply?.[key] || 0);
  const n = Math.min(have, Math.floor(amount));
  if (!(n > 0) || !SUPPLY_KEYS.includes(key)) return 0;
  const cash = n * materialPrice(key, now);
  state.supply = { ...ensureSupply(state), [key]: have - n };
  addEarthCash(state, cash);
  state.materialsSold = (state.materialsSold || 0) + n;
  return cash;
}
// How much of `to` a swap of `amount` of `from` gives, after the fee and
// within the bins' room.
export function swapQuote(state, from, to, amount, now = Date.now()) {
  if (from === to || !SUPPLY_KEYS.includes(from) || !SUPPLY_KEYS.includes(to)) return { give: 0, get: 0 };
  const give = Math.min(Math.floor(state?.supply?.[from] || 0), Math.floor(amount));
  const rate = (materialPrice(from, now) / Math.max(1e-12, materialPrice(to, now))) * (1 - SWAP_FEE);
  const room = Math.max(0, Math.floor(supplyCap(state, to) - (state?.supply?.[to] || 0)));
  const get = Math.min(room, Math.floor(give * rate));
  return { give: get > 0 ? Math.min(give, Math.ceil(get / rate)) : 0, get };
}
// What the SWAP button shows, from one place so the label and enabled state
// can't disagree (tester video, Dec 3, 2026: the button flickered between
// "SWAP 9 FOR 206 WOOD" and "NOT ENOUGH TO SWAP" every half second while
// the wood bins sat at the cap and rows took wood out and put it back).
// Target bins that are full use the same 99% on / 98% off hold as the FULL
// badge, so the state only changes when the bins really fill or empty.
// { status: "ok" | "none" | "small" | "full", give, get }
export function swapOffer(state, from, to, amount, now = Date.now()) {
  if (from === to || !SUPPLY_KEYS.includes(from) || !SUPPLY_KEYS.includes(to)) return { status: "none", give: 0, get: 0 };
  const give = Math.min(Math.floor(state?.supply?.[from] || 0), Math.floor(amount));
  if (!(give > 0)) return { status: "none", give: 0, get: 0 };
  const rate = (materialPrice(from, now) / Math.max(1e-12, materialPrice(to, now))) * (1 - SWAP_FEE);
  if (Math.floor(give * rate) < 1) return { status: "small", give: 0, get: 0 };
  if (supplyFullShown(state, to)) return { status: "full", give: 0, get: 0 };
  const q = swapQuote(state, from, to, amount, now);
  // Under the 98-99% hold there is room unless the bins are tiny; show the
  // whole lot's worth then, and swapMaterial takes only what fits.
  if (!(q.get > 0)) return { status: "ok", give, get: Math.floor(give * rate) };
  return { status: "ok", give: q.give, get: q.get };
}
export function swapMaterial(state, from, to, amount, now = Date.now()) {
  const q = swapQuote(state, from, to, amount, now);
  if (!(q.get > 0)) return false;
  const supply = ensureSupply(state);
  supply[from] = Math.max(0, (supply[from] || 0) - q.give);
  supply[to] = (supply[to] || 0) + q.get;
  return true;
}

// What one unit of a material row makes per cycle. The row's x3 upgrade
// triples the material as well as the pay, so early on each unit makes 1.
export const MATERIAL_UPGRADE_MULT = 3;
export function makesOf(state, cfg) {
  if (!cfg?.makes) return null;
  const mult = upgradesOf(state, cfg.id).rev ? MATERIAL_UPGRADE_MULT : 1;
  return Object.fromEntries(Object.entries(cfg.makes).map(([key, n]) => [key, (Number(n) || 0) * mult]));
}

// How much one completed cycle of this row adds to the bins, when it has
// the materials it needs and no shortage is cutting the output. Copies
// stack. The x3 revenue upgrade triples the material too. Milestones and
// research raise cash, not the material count.
export function runYield(state, cfg, owned) {
  const per = makesOf(state, cfg);
  if (!per) return null;
  let count = owned;
  if (!Number.isFinite(count)) {
    const i = BUSINESSES.findIndex((row) => row.id === cfg?.id);
    count = state?.biz?.[i]?.owned || 0;
  }
  const n = count > 0 ? count : 0;
  return Object.fromEntries(Object.entries(per).map(([key, make]) => [key, (Number(make) || 0) * n]));
}

function moveSupply(state, cfg, cycles, owned, now = 0) {
  if (!cfg?.uses && !cfg?.makes) return;
  const supply = ensureSupply(state);
  const n = Number.isFinite(cycles) && cycles > 0 ? cycles : 0;
  const count = Number.isFinite(owned) && owned > 0 ? owned : 0;
  const skipDraw = state?.challenge?.id === "glass" && cfg.id === "tubes";
  // Share of the batch the bins can cover. A row that turns one material
  // into another (sand into glass) only makes as much as it had inputs for.
  let cover = 1;
  if (cfg.uses && !skipDraw) {
    for (const [key, need] of Object.entries(cfg.uses)) {
      const want = (Number(need) || 0) * n * count;
      if (want > 0) cover = Math.min(cover, (supply[key] || 0) / want);
    }
    if (!Number.isFinite(cover) || cover < 0) cover = 0;
    for (const [key, need] of Object.entries(cfg.uses)) {
      // Each copy draws its own share, just as each copy of a maker adds one.
      const want = (Number(need) || 0) * n * count * cover;
      const have = supply[key] || 0;
      supply[key] = Math.max(0, have - Math.min(have, want));
    }
  }
  if (cfg.makes && count > 0) {
    for (const [key, make] of Object.entries(makesOf(state, cfg))) {
      const add = (Number(make) || 0) * count * n * cover * (shortageOn(state, now) === key ? 0.5 : 1);
      const have = supply[key] || 0;
      const next = have + add;
      // A batch of cycles may overfill for a moment so the rows after it
      // can draw; the bins settle at the cap once the batch is done.
      const room = Math.max(have, supplyCap(state, key) * Math.max(1, n));
      supply[key] = Number.isFinite(next) ? Math.min(SUPPLY_CAP, room, Math.max(0, next)) : have;
      countMade(state, key, supply[key] - have);
    }
  }
}

export function singularityMult(points) {
  const n = Math.max(0, Math.floor(Number(points)) || 0);
  if (!Number.isFinite(n)) return 1;
  return Math.min(SINGULARITY_MAX, 1 + n * 0.2);
}

export function specialtySlots(state) {
  return Math.min(SPECIALTIES.length, 1 + (state.singularities || 0));
}

export function upgradesOf(state, id) {
  return (state.upgrades && state.upgrades[id]) || { rev: false, spd: false };
}

export function isMastered(state, index) {
  const st = state.biz?.[index];
  if (!st || st.owned < masteryNeed(index, state)) return false;
  const up = upgradesOf(state, ladderOf(state)[index].id);
  return !!(up.rev && up.spd);
}

export function masteredCount(state) {
  return ladderOf(state).reduce((n, _, i) => n + (isMastered(state, i) ? 1 : 0), 0);
}

// Eras no longer make R&D points (0.0.29): research machines in HQ > RESEARCH SERVERS
// do, starting with the starter machine. Kept so old math reads 0. Time away
// is banked by replayAway -> advanceResearch, which returns what it added
// (replayAway's `data`); never use this for the Welcome Back R&D line.
// eslint-disable-next-line no-unused-vars
export function dataPerSecond(state) {
  return 0;
}

// Ceiling starts at 42 and rises by 5 for each singularity point (max 15
// points → 117). It was 50 + 6 per point; lowered so strong runs don't race
// through the eras. Income approaches the ceiling and never passes it.
export const CEILING_BASE = 42;
export const CEILING_PER_FORK = 5;
export function incomeCeiling(points) {
  const n = Math.max(0, Math.min(15, Math.floor(Number(points)) || 0));
  return CEILING_BASE + n * CEILING_PER_FORK;
}

// Soft cap: the first bonuses count almost 1:1, then returns diminish, and
// the result stays strictly below the ceiling. Non-finite input becomes 1.
export function softenMultiplier(raw, points) {
  if (!Number.isFinite(raw) || raw <= 1) return 1;
  const ceiling = incomeCeiling(points);
  const span = ceiling - 1;
  const applied = 1 + span * (1 - Math.exp(-(raw - 1) / span));
  if (!Number.isFinite(applied)) return ceiling;
  return Math.min(ceiling, Math.max(1, applied));
}

// Permanent income bonus a challenge run actually keeps. Machines reset, so
// mastery from the empire you just left does not inflate the target. A live
// boost is left out too: it expires, and the goal must not.
export function challengeIncomeBonus(state) {
  const virtual = {
    investors: state?.investors || 0,
    singularities: state?.singularities || 0,
    challengesDone: state?.challengesDone || [],
    projectsDone: state?.projectsDone || [],
    specialties: state?.specialties || [],
    upgrades: state?.upgrades || {},
    biz: BUSINESSES.map(() => ({ owned: 0 })),
  };
  const total = empireFactors(virtual, 0).total;
  return Number.isFinite(total) && total >= 1 ? total : 1;
}

export function scaledChallengeGoal(spec, state) {
  const base = spec?.goal;
  if (!Number.isFinite(base) || base <= 0) return 0;
  const goal = base * challengeIncomeBonus(state);
  return Number.isFinite(goal) && goal > 0 ? goal : base;
}

// The goal locked in when the run started. An older save has no stored goal
// and keeps the original base number, so a run already underway does not move.
export function activeChallengeGoal(state) {
  const spec = CHALLENGES.find((entry) => entry.id === state?.challenge?.id);
  const stored = state?.challenge?.goal;
  if (typeof stored === "number" && Number.isFinite(stored) && stored > 0) return stored;
  return spec?.goal || 0;
}

// Investors, singularity, mastery, challenges, mega-projects, and research
// revenue specialties multiply together, then pass through the soft ceiling.
// `space: true` (a parked Space world's pay) leaves out Earth's Moon Rocks boost.
export function empireFactors(state, now = 0, { space = false } = {}) {
  const investors = prestigeMult(state?.investors || 0);
  const singularity = singularityMult(state?.singularities || 0);
  const mastery = 1 + 0.05 * masteredCount(state);
  const challenges = 1 + 0.1 * ((state?.challengesDone || []).length);
  const projects = 1 + (state?.projectsDone || []).reduce((sum, id) => sum + (PROJECTS.find((p) => p.id === id)?.reward || 0), 0);
  let specialty = 1;
  const specs = state?.specialties || [];
  if (specs.includes("scale")) specialty *= 1.25;
  if (specs.includes("signal")) specialty *= 1.1;
  const raw = investors * singularity * mastery * challenges * projects * specialty;
  const safeRaw = Number.isFinite(raw) && raw > 0 ? raw : 1;
  const temp = (now > 0 && now < (state?.boostUntil || 0) ? 1.15 : 1) * (overclockOn(state, now) ? LAB_OVERCLOCK.mult : 1);
  // Moon Rocks' EARTH INCOME track (moonRocks.js): Earth only, applied after
  // the soft ceiling so "+2% a level" is exactly that (at most x2).
  const moon = space ? 1 : moonIncomeMult(state);
  const total = softenMultiplier(safeRaw * temp, state?.singularities || 0) * moon;
  return { investors, singularity, mastery, challenges, projects, specialty, moon, raw: safeRaw, temp, total, ceiling: incomeCeiling(state?.singularities || 0) };
}

export function effectiveCycleMs(cfg, state) {
  const index = ladderOf(state).findIndex((entry) => entry.id === cfg?.id);
  const owned = index >= 0 ? state?.biz?.[index]?.owned || 0 : 0;
  const up = upgradesOf(state, cfg.id);
  let speed = up.spd ? 2 : 1;
  if ((state?.specialties || []).includes("velocity")) speed *= 1.08;
  speed *= milestoneSpeed(owned);
  // Moon Rocks' EARTH CYCLES track: Earth rows only (1 with Space on screen).
  speed *= moonSpeedMult(state);
  return cfg.cycleMs / speed;
}

export function businessIncomePerSecond(state, now = 0) {
  const mult = empireFactors(state, now).total;
  let sum = 0;
  (state.biz || []).forEach((st, i) => {
    if (!st || st.owned <= 0) return;
    if (!isManaged(st) && !st.running) return;
    const cfg = ladderOf(state)[i];
    const up = upgradesOf(state, cfg.id);
    const rev = (up.rev ? 3 : 1) * generationPayMult(cfg.id, st.owned, state?.techDone) * anniversaryMult(cfg.id, now) * recallMult(state, cfg.id, now);
    sum += (cfg.revenue * rev * st.owned * milestoneMult(st.owned) * mult * supplyFactor(state, cfg) * 1000) / effectiveCycleMs(cfg, state);
  });
  return sum;
}

// Business rows plus the facility plants. The plants are a capped share of
// the businesses, so this total stays mostly the businesses.
export function incomePerSecond(state, now = 0) {
  const business = businessIncomePerSecond(state, now);
  return business + facilityReport(state, business).perSecond;
}

// rate: share of the normal pay (OFFLINE_RATE for time away).
export function creditCycles(state, index, cycles, now = 0, rate = 1) {
  if (cycles <= 0) return 0;
  const cfg = ladderOf(state)[index];
  const st = state.biz?.[index];
  if (!st || st.owned <= 0) return 0;
  const rev = (upgradesOf(state, cfg.id).rev ? 3 : 1) * generationPayMult(cfg.id, st.owned, state?.techDone) * anniversaryMult(cfg.id, now) * recallMult(state, cfg.id, now);
  const factor = supplyFactor(state, cfg, cycles);
  moveSupply(state, cfg, cycles, st.owned, now);
  const amount = cycles * cfg.revenue * rev * st.owned * milestoneMult(st.owned) * empireFactors(state, now).total * factor * rate;
  noteContractProgress(state, index, cycles, st.owned);
  return creditAmount(state, amount, now);
}

// Pay several rows' cycles at once (an offline slice) the way they'd be paid
// one lap at a time. Rows run in order, so a material is made before the rows
// that use it; rows that use the same material split what's in the bin in
// proportion to what each needs, instead of the first row taking it all.
// Returns each row's earnings.
// `stats`, if given, collects what held the slice back: stats.short[key]
// when the users of a material wanted more than the bin had, stats.full[key]
// when new output was lost to a FULL bin.
export function creditBatch(state, due, now, rate = 1, stats = null) {
  const gains = new Array(due.length).fill(0);
  // Note: ensureSupply replaces state.supply, so always read it fresh.
  const bin = () => ensureSupply(state);
  const demand = {};
  BUSINESSES.forEach((cfg, i) => {
    if (!(due[i] > 0) || !cfg.uses) return;
    const owned = state.biz?.[i]?.owned || 0;
    for (const [key, need] of Object.entries(cfg.uses)) demand[key] = (demand[key] || 0) + (Number(need) || 0) * due[i] * owned;
  });
  const left = {};
  const before = { ...bin() };
  BUSINESSES.forEach((cfg, i) => {
    const cycles = due[i];
    if (!(cycles > 0)) return;
    if (!cfg.uses) {
      gains[i] = creditCycles(state, i, cycles, now, rate);
      return;
    }
    // Every maker of a material comes before the rows that use it, so the bin
    // holds this slice's output by the time the first user is paid. Each user
    // gets the bin times its part of what the users still to be paid need.
    const owned = state.biz?.[i]?.owned || 0;
    const held = {};
    const supply = bin();
    for (const [key, need] of Object.entries(cfg.uses)) {
      if (!(key in left)) {
        left[key] = demand[key] || 0;
        if (stats && (supply[key] || 0) < left[key] - 1e-9) stats.short[key] = true;
      }
      const want = (Number(need) || 0) * cycles * owned;
      const have = supply[key] || 0;
      const share = left[key] > 0 ? Math.min(have, (have * want) / left[key]) : 0;
      held[key] = have - share;
      supply[key] = share;
      left[key] -= want;
    }
    gains[i] = creditCycles(state, i, cycles, now, rate);
    // Put back what this row wasn't given, plus anything it didn't use.
    const after = bin();
    for (const key of Object.keys(held)) after[key] = held[key] + (after[key] || 0);
  });
  // Settle the bins: anything over the cap made in this batch is lost.
  const end = bin();
  for (const key of SUPPLY_KEYS) {
    const cap = Math.max(before[key] || 0, supplyCap(state, key));
    if ((end[key] || 0) > cap) end[key] = cap;
  }
  // A bin at its cap after a slice its makers ran in: their output was lost.
  if (stats) {
    BUSINESSES.forEach((cfg, i) => {
      if (!(due[i] > 0) || !cfg.makes) return;
      for (const key of Object.keys(cfg.makes)) if ((end[key] || 0) >= supplyCap(state, key) - 1e-9) stats.full[key] = true;
    });
  }
  return gains;
}

// Pay for time away (app closed or in the background): managed rows run
// through it in slices so materials drain as they're used, a boost only
// covers the slices it overlapped, and timed work finishes at the right
// moment. Pays `rate` of the normal amount. Returns the total and per-row
// earnings for the welcome-back report.
const AWAY_SLICES = 720;
// The era whose earn gate a shift away may clear (Design B, gameConfig.js):
// the era already holding earnings, if not yet opened; otherwise the first
// unopened era with an earn gate not yet met. Null when there is none.
export function gateHoldTarget(state) {
  const hold = activeGateHold(state);
  if (hold) {
    const i = BUSINESSES.findIndex((cfg) => cfg.id === hold.era);
    return { id: hold.era, index: i, need: eraEarnNeed(state, i) };
  }
  const have = gateEarnings(state);
  for (let i = 1; i < BUSINESSES.length; i++) {
    const id = BUSINESSES[i].id;
    if (eraStarted(state, id)) continue;
    const need = eraEarnNeed(state, i);
    if (!(need > 0) || have >= need) continue;
    return { id, index: i, need };
  }
  return null;
}

export function replayAway(state, elapsed, end, rate = 1, options = {}) {
  const ladder = ladderOf(state);
  const gains = new Array(ladder.length).fill(0);
  let facilityGain = 0;
  if (!(elapsed > 0)) return { gain: 0, rows: [], data: 0 };
  const start = end - elapsed;
  const slices = Math.max(1, Math.min(AWAY_SLICES, Math.floor(Number(options.slices)) || AWAY_SLICES));
  const step = elapsed / slices;
  // alsoManual: an active player keeps tapping unmanaged rows. Away
  // catch-up leaves this off, so only hired managers run while you're gone.
  const alsoManual = options.alsoManual === true;
  const prevAway = !!state.awayReplay;
  // Real away catch-up pauses contracts. An active sim session uses
  // alsoManual and should still count contract progress.
  state.awayReplay = options.pauseContracts ?? !alsoManual;
  // How long each material ran short (rows using it paid less) or sat FULL
  // (new output lost), for the Welcome Back report.
  const shortMs = {};
  const fullMs = {};
  const shortRows = {};
  // Design B: real away time only (the pace sim's active sessions play).
  const target = alsoManual ? null : gateHoldTarget(state);
  const gateBefore = gateEarnings(state);
  for (let k = 0; k < slices; k++) {
    const mid = start + step * (k + 0.5);
    finishTimedWork(state, mid);
    const due = state.biz.map((st, i) => {
      const tapping = alsoManual && st.owned > 0 && !st.managerOff;
      if ((!isManaged(st) && !tapping) || st.owned <= 0) return 0;
      const cycle = effectiveCycleMs(ladder[i], state);
      if (!(cycle > 0)) return 0;
      st.activeMs = (st.activeMs || 0) + step;
      st.progress = (st.progress || 0) + step;
      const cycles = Math.floor(st.progress / cycle);
      if (cycles <= 0) return 0;
      st.progress = Math.max(0, st.progress - cycles * cycle);
      return cycles;
    });
    const stats = { short: {}, full: {} };
    creditBatch(state, due, mid, rate, stats).forEach((amount, i) => {
      gains[i] += amount;
    });
    for (const key of Object.keys(stats.short)) {
      shortMs[key] = (shortMs[key] || 0) + step;
      const users = shortRows[key] || (shortRows[key] = new Set());
      due.forEach((n, i) => {
        if (n > 0 && ladder[i].uses?.[key]) users.add(ladder[i].name);
      });
    }
    for (const key of Object.keys(stats.full)) fullMs[key] = (fullMs[key] || 0) + step;
    // Plants earn at the same away rate as the business rows.
    const plant = facilityReport(state, businessIncomePerSecond(state, mid)).perSecond * (step / 1000) * rate;
    if (plant > 0) {
      creditAmount(state, plant, mid);
      facilityGain += plant;
    }
  }
  noteFacilityNews(state, businessIncomePerSecond(state, end));
  // The servers bank at most what their disks hold while you're away. What
  // they banked is the Welcome Back report's R&D line (`data`).
  const banked = {};
  const rdHours = awayBankHours(state);
  advanceResearch(state, elapsed, rate, awayBankCap(state), banked);
  const rows = [];
  let gain = 0;
  gains.forEach((amount, i) => {
    if (amount > 0) {
      gain += amount;
      rows.push({ name: ladder[i].name, amount });
    }
  });
  if (facilityGain > 0) {
    gain += facilityGain;
    rows.push({ name: "Facilities", amount: facilityGain });
  }
  // Only what lasted at least a minute is worth a line.
  const short = Object.entries(shortMs)
    .filter(([, ms]) => ms >= 60_000)
    .sort((a, b) => b[1] - a[1])
    .map(([key, ms]) => ({ key, ms, rows: [...(shortRows[key] || [])] }));
  const full = Object.entries(fullMs)
    .filter(([, ms]) => ms >= 60_000)
    .sort((a, b) => b[1] - a[1])
    .map(([key, ms]) => ({ key, ms }));
  state.awayReplay = prevAway;
  // Earnings past the target's gate wait until that era is opened. Pay is
  // untouched: only what the earn gates count.
  let held = null;
  if (target) {
    const extra = gateEarnings(state) - Math.max(gateBefore, target.need);
    if (extra > 0) {
      const prior = activeGateHold(state);
      // A hair under, so rounding can never leave the target's own gate unmet.
      const amount = Math.max(0, (prior && prior.era === target.id ? prior.amount : 0) + extra - target.need * 1e-9);
      state.gateHold = amount > 0 ? { era: target.id, amount } : null;
      held = { era: target.id, amount: extra };
    }
  }
  // rdCap: the disks held some R&D back (the Welcome Back cap line). Only
  // the starter's punched cards running: their own all-day stack, not a disk
  // cap, so no line.
  const servers = serverOutput(state);
  const rdCap = banked.capped && servers.perSecond - servers.starter > 0 ? { hours: rdHours } : null;
  return { gain, rows, short, full, held, data: banked.banked || 0, rdCap };
}

export function creditAmount(state, amount, now = 0) {
  if (!Number.isFinite(amount) || amount <= 0) return 0;
  if (!Number.isFinite(state.cash) || !Number.isFinite(state.lifetime)) return 0;
  state.cash += amount;
  state.lifetime += amount;
  // Space's earnings are its own: not career earnings, not an Earth challenge
  // (Space Age, Andrew Dec 19-20, 2026).
  const earth = state.activeWorld !== "space";
  if (earth) state.careerEarnings = (state.careerEarnings || 0) + amount;
  // Space earnings pay Moon Rocks as they go (moonRocks.js).
  else settleMoonRocks(state);
  if (earth && state.challenge) {
    state.challenge.earnings += amount;
    const spec = CHALLENGES.find((c) => c.id === state.challenge.id);
    if (spec && state.challenge.earnings >= activeChallengeGoal(state)) {
      const elapsed = now - state.challenge.startedAt;
      if (!spec.limitMs || (now > 0 && elapsed <= spec.limitMs)) completeChallenge(state);
    }
  }
    // Honor the payout's own clock. Offline slices pass a past moment; a
    // missing clock means "right now" so a shop or windfall still finishes work.
    completeProjects(state, now > 1e11 ? now : Date.now());
    return amount;
}

export function grantTokens(state, id, amount) {
  if (!Array.isArray(state.grants)) state.grants = [];
  if (state.grants.includes(id)) return false;
  state.grants.push(id);
  state.tokens = (state.tokens || 0) + amount;
  return true;
}

export function notePurchase(state, index, before, after) {
  const id = ladderOf(state)[index].id;
  if (before <= 0 && after > 0) grantTokens(state, `era:${id}`, 5);
  for (const ms of MILESTONES) {
    if (before < ms.owned && after >= ms.owned) grantTokens(state, `ms:${id}:${ms.owned}`, 2);
  }
}

function completeChallenge(state) {
  const id = state.challenge?.id;
  if (!id) return;
  if (!(state.challengesDone || []).includes(id)) {
    state.challengesDone = [...(state.challengesDone || []), id];
    grantTokens(state, `challenge:${id}`, 12);
  }
  // Keep playing this run as a normal run, same as abandoning. Logging it as a
  // finished run used to snapshot lifetime without resetting it, so the same
  // earnings showed up both in BEST RUNS and in "this run."
  state.challenge = null;
  state.modStamp = (state.modStamp || 0) + 1;
}

export function failChallenge(state) {
  if (!state.challenge) return false;
  state.challenge = null;
  return true;
}

function projectReady(state, id) {
  if ((state.projectsDone || []).includes(id)) return false;
  if (id === "orbital") return (state.biz?.[indexOfBusiness("quantum")]?.owned || 0) >= 25;
  const spec = PROJECTS.find((p) => p.id === id);
  return !!spec?.check?.(state);
}

// Research, upgrades and projects take 12-20 seconds. A job that claims to
// take longer came from an edited save; cap it so it can't block that slot.
const MAX_JOB_MS = 60 * 1000;

function timedJob(job) {
  if (!job || typeof job !== "object") return null;
  if (!Number.isFinite(job.readyAt) || !Number.isFinite(job.startedAt)) return null;
  if (job.readyAt < job.startedAt) return null;
  if (job.readyAt - job.startedAt > MAX_JOB_MS) return { ...job, readyAt: job.startedAt + MAX_JOB_MS };
  return job;
}

// Done, or the device clock was moved back past the start (a job would
// otherwise wait until the clock caught up again, possibly days).
const jobDone = (job, now) => now >= job.readyAt || now < job.startedAt - 5000;

function copyTimedJob(job) {
  const clean = timedJob(job);
  return clean ? { ...clean } : null;
}

// The perk's R&D points leave when the research STARTS (Andrew, Dec 3, 2026),
// at the year's price, which the job keeps (cost) and marks paid.
export function beginResearch(state, id, now) {
  if (specialtyBlock(state, id)) return false;
  const cost = specialtyCost(state);
  state.data -= cost;
  state.researchJob = { id, startedAt: now, readyAt: now + RESEARCH_MS, cost, paid: true };
  state.modStamp = (state.modStamp || 0) + 1;
  return true;
}

function applyUpgradeFlag(state, index, kind) {
  const cfg = ladderOf(state)[index];
  if (!cfg || (kind !== "rev" && kind !== "spd")) return false;
  const up = { ...upgradesOf(state, cfg.id) };
  if (up[kind]) return false;
  up[kind] = true;
  state.upgrades = { ...(state.upgrades || {}), [cfg.id]: up };
  state.modStamp = (state.modStamp || 0) + 1;
  return true;
}

// Whole seconds until a running upgrade install is done (0 when it is finished).
// BOOST shows it on the other BUY buttons while one installs.
export function installSecondsLeft(job, now = Date.now()) {
  if (!job || !(job.readyAt > now)) return 0;
  return Math.ceil((job.readyAt - now) / 1000);
}

// Spend now, install over a visible timer. The tick applies the flag.
export function buyUpgrade(state, index, kind, now = Date.now()) {
  if (timedJob(state.upgradeJob)) return false;
  const offer = upgradeOffer(index, state);
  const piece = offer?.[kind];
  if (!piece) return false;
  const up = upgradesOf(state, offer.id);
  if (up[kind]) return false;
  const owned = state.biz?.[index]?.owned || 0;
  if (owned < piece.need) return false;
  if (!(state.cash >= piece.cost) || !Number.isFinite(piece.cost)) return false;
  state.cash -= piece.cost;
  // id as well as index, so a save still finds the row if the rows are reordered.
  state.upgradeJob = { index, id: ladderOf(state)[index].id, kind, startedAt: now, readyAt: now + (state.lab?.crew ? 0 : UPGRADE_MS) };
  state.modStamp = (state.modStamp || 0) + 1;
  return true;
}

// The lab's overclock, cool-down and clean-room timers never run longer than
// one real timer, even when the clock moves back while the game is open
// (cleanLab does the same on load). A no-op while the clock runs forward.
export function settleLabClock(state, now) {
  const lab = state?.lab;
  if (!lab || !Number.isFinite(now)) return;
  if (lab.overclockUntil > now + LAB_OVERCLOCK.ms) lab.overclockUntil = now + LAB_OVERCLOCK.ms;
  if (lab.coolUntil > now + LAB_OVERCLOCK.ms + LAB_OVERCLOCK.coolMs) lab.coolUntil = now + LAB_OVERCLOCK.ms + LAB_OVERCLOCK.coolMs;
  if (lab.cleanUntil > now + LAB_CLEAN.ms) lab.cleanUntil = now + LAB_CLEAN.ms;
}

// The clock moved back by `ms` (the tick saw an earlier time than before, or
// a save is opened on a phone set behind it). Timed boosts stack, so there is
// no fixed longest length to clamp to: their end moves back by the same
// amount, which keeps exactly the time that was left.
export function rewindBoostClock(state, ms) {
  if (!state || !(ms > 0)) return;
  if (state.boostUntil > 0) state.boostUntil = Math.max(0, state.boostUntil - ms);
}

export function finishTimedWork(state, now) {
  const notes = [];
  if (!Number.isFinite(now) || now < 1e11) return notes;
  settleLabClock(state, now);
  // Servers coming online, rooms being built, the bench PC being set up.
  notes.push(...settleStages(state, now));
  // Mid-game ladder rungs (T5 item 43).
  for (const rung of settleLadder(state)) notes.push({ type: "ladder", id: rung.id, title: rung.title, tokens: rung.tokens });
  const research = timedJob(state.researchJob);
  state.researchJob = research;
  if (research && jobDone(research, now)) {
    state.researchJob = null;
    // Already paid at the start. A job saved before that rule (no `paid`)
    // was started at the old price and is never charged again.
    if (grantSpecialty(state, research.id)) notes.push({ type: "research", id: research.id });
    else if (research.paid && Number.isFinite(research.cost) && research.cost > 0) state.data = (state.data || 0) + research.cost;
  }
  const refine = timedJob(state.refineJob);
  state.refineJob = refine;
  if (refine && jobDone(refine, now)) {
    state.refineJob = null;
    if (REFINED[refine.id]) {
      // The batch fills the bins up to their cap, as a row's output does in
      // moveSupply; what doesn't fit is lost (FULL). Room was checked when
      // the batch started, but rows can fill the bins while it runs; before
      // Dec 5, 2026 the whole batch went in and the bins sat over the cap.
      const supply = ensureSupply(state);
      const have = supply[refine.id] || 0;
      const room = Math.max(have, supplyCap(state, refine.id));
      const next = Math.min(SUPPLY_CAP, room, have + (Number(refine.amount) || 0));
      supply[refine.id] = next;
      countMade(state, refine.id, next - have);
      notes.push({ type: "refined", id: refine.id, amount: Math.max(0, Math.round(next - have)) });
    }
  }
  const upgrade = timedJob(state.upgradeJob);
  state.upgradeJob = upgrade;
  if (upgrade && jobDone(upgrade, now)) {
    state.upgradeJob = null;
    if (applyUpgradeFlag(state, upgrade.index, upgrade.kind)) notes.push({ type: "upgrade" });
  }
  const project = timedJob(state.projectJob);
  state.projectJob = project;
  if (project && jobDone(project, now)) {
    state.projectJob = null;
    if (PROJECTS.some((entry) => entry.id === project.id) && !(state.projectsDone || []).includes(project.id)) {
      const spec = PROJECTS.find((entry) => entry.id === project.id);
      state.projectsDone = [...(state.projectsDone || []), project.id];
      if (spec) grantTokens(state, `project:${project.id}`, spec.tokens);
      state.modStamp = (state.modStamp || 0) + 1;
      notes.push({ type: "project", id: project.id });
    }
  }
  if (!state.projectJob) {
    for (const entry of PROJECTS) {
      if (!projectReady(state, entry.id)) continue;
      state.projectJob = { id: entry.id, startedAt: now, readyAt: now + PROJECT_MS };
      notes.push({ type: "projectstart", id: entry.id });
      break;
    }
  }
  return notes;
}

export function completeProjects(state, now = Date.now()) {
  finishTimedWork(state, now);
}

export function pettyCost(state) {
  return 18 + (state.shop?.cashBuys || 0) * 6;
}

// Tokens that came from play, not from opening the daily crate.
export function gameplayTokens(state) {
  let n = 0;
  for (const id of state.grants || []) {
    if (id.startsWith("era:")) n += 5;
    else if (id.startsWith("ms:")) n += 2;
    else if (id.startsWith("challenge:")) n += 12;
    else if (id.startsWith("project:")) n += 20;
  }
  return n;
}

const SHOP_EARNED = { petty: 40, sample: 70, key: 110 };

export function shopQuote(state, id, now = Date.now()) {
  const item = SHOP.find((entry) => entry.id === id);
  if (!item || !state.shop) return { ok: false, reason: "Unknown item." };
  if (id === "crate") {
    const { localDayKey } = dayHelpers(now);
    if (state.shop.crateDay === localDayKey) return { ok: false, reason: "The crate was already opened today.", cost: 0 };
    return { ok: true, cost: 0 };
  }
  const earnedNeed = SHOP_EARNED[id] || 0;
  const earned = gameplayTokens(state);
  const cost = id === "petty" ? pettyCost(state) : item.cost;
  if (earned < earnedNeed) {
    return { ok: false, reason: `Earn ${earnedNeed} tokens from play first (${earned} so far). The daily crate does not count.`, cost };
  }
  if (id === "key" && state.shop.freeManager) return { ok: false, reason: "You already hold a Master Key.", cost };
  if (id === "sample" && (state.shop.samples || 0) >= 20) return { ok: false, reason: "No samples left.", cost };
  if ((state.tokens || 0) < cost) return { ok: false, reason: "Not enough era tokens.", cost };
  return { ok: true, cost };
}

function dayHelpers(now) {
  const d = new Date(now);
  const localDayKey = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  return { localDayKey };
}

export function buyShopItem(state, id, now = Date.now()) {
  const quote = shopQuote(state, id, now);
  if (!quote.ok) return quote;
  state.tokens -= quote.cost;
  if (id === "crate") {
    state.shop.crateDay = dayHelpers(now).localDayKey;
    state.tokens += 6;
    return { ok: true, cost: 0, detail: "The daily crate held 6 era tokens." };
  }
  if (id === "petty") {
    const gain = Math.max(100, incomePerSecond(state, now) * 30);
    creditAmount(state, gain, now);
    state.shop.cashBuys = (state.shop.cashBuys || 0) + 1;
    return { ok: true, cost: quote.cost, detail: `Petty cash pays ${money(gain)}.` };
  }
  if (id === "sample") {
    state.data = (state.data || 0) + 5;
    state.shop.samples = (state.shop.samples || 0) + 1;
    return { ok: true, cost: quote.cost, detail: "Research sample: +5 R&D points." };
  }
  state.shop.freeManager = true;
  return { ok: true, cost: quote.cost, detail: "The next manager is free." };
}

// Why a perk can't start right now, in the player's words; null when it can.
export function specialtyBlock(state, id) {
  const spec = SPECIALTIES.find((entry) => entry.id === id);
  if (!spec) return "That perk doesn't exist.";
  if (timedJob(state.researchJob)) return "The lab is busy with another perk.";
  if ((state.specialties || []).includes(id)) return `${spec.name} is already yours.`;
  const slots = specialtySlots(state);
  if ((state.specialties || []).length >= slots) return `All ${slots} perk ${slots === 1 ? "slot is" : "slots are"} taken.`;
  const cost = specialtyCost(state);
  const have = Math.floor(state.data || 0);
  if (have < cost) return `Needs ${cost.toLocaleString("en-US")} R&D points; you have ${have.toLocaleString("en-US")}.`;
  return null;
}

export function canCommit(state, id) {
  return !specialtyBlock(state, id);
}

function grantSpecialty(state, id) {
  if (!SPECIALTIES.some((entry) => entry.id === id)) return false;
  if ((state.specialties || []).includes(id)) return false;
  if ((state.specialties || []).length >= specialtySlots(state)) return false;
  state.specialties = [...(state.specialties || []), id];
  state.modStamp = (state.modStamp || 0) + 1;
  return true;
}

// Takes a perk at once for `cost` (the year's price by default). The lab's
// research doesn't use it: beginResearch pays when it starts.
export function commitSpecialty(state, id, cost = specialtyCost(state)) {
  if ((state.data || 0) < cost) return false;
  if (!grantSpecialty(state, id)) return false;
  state.data -= cost;
  return true;
}

export function managerPrice(state, index) {
  if (state.shop?.freeManager) return 0;
  return ladderOf(state)[index].managerCost;
}

export function canHireIndex(state, index) {
  const st = state.biz?.[index];
  if (!st || st.manager || st.owned < managerNeed(index)) return false;
  if (state.challenge?.id === "noboss") return false;
  return state.cash >= managerPrice(state, index);
}

export function canBuyIndex(state, index) {
  // Space rows open in their own sequence: own one of the row before.
  if (state?.activeWorld === "space") return !!state.biz?.[index] && spaceRowOpen(state.biz, index);
  if (blockedByGlass(state, index)) return false;
  return eraOpen(state, index);
}

// Owned counts for the tech-era badges. Early eras clear in minutes; the
// later counts sit well past the first purchase, into hours and days.
const badgeOwned = (index) => BUSINESSES[index]?.badgeOwned ?? 25;
const LIFE_BADGES = [
  { id: "life-1", legacy: 1e3, need: 1e6, label: "$1.00M" },
  { id: "life-2", legacy: 1e6, need: 1e9, label: "$1.00B" },
  { id: "life-3", legacy: 1e9, need: 1e12, label: "$1.00T" },
  { id: "life-4", legacy: 1e12, need: 1e15, label: "$1.00Qa" },
  { id: "life-5", legacy: 1e15, need: 1e18, label: "$1.00Qi" },
];
// Mega-project badges (owner, Dec 17, 2026): earned by finishing the
// mega-project of the same name. The older career-earnings and owned-count
// bars stay only in legacyBadgeIds, for saves from before save version 3.
const PROJECT_BADGES = [
  { id: "cable", legacy: 1e10 },
  { id: "mainframe", legacy: 1e12 },
  { id: "orbital", legacyOwned: 25 },
];

const MATERIAL_BADGE = 100000;
const REFINED_BADGE = 1000;
const MADE_NAMES = { wood: "Lumber yard", paper: "Paper trail", sand: "Sandbox", copper: "Copper wire", glass: "Glassblower", filament: "Filament spool", germanium: "Germanium crystal", silicon: "Silicon ingot", wafers: "Wafer fab" };
const BADGE_DEFS = [
  ...BUSINESSES.map((cfg, index) => ({
    id: `era-${cfg.id}`,
    group: "TECH ERAS",
    name: cfg.name,
    desc: `Own ${badgeOwned(index)} ${cfg.name}`,
    icon: cfg.icon,
    era: index,
    earned: (s) => (earthBiz(s)[index]?.owned || 0) >= badgeOwned(index),
  })),
  ...BUSINESSES.map((cfg, index) => ({
    id: `master-${cfg.id}`,
    group: "MASTERY",
    name: `${cfg.name} Mastery`,
    desc: "Reach this era's mastery count and buy both upgrades",
    icon: cfg.icon,
    era: index,
    earned: (s) => isMastered(s, index),
  })),
  ...SUPPLY_KEYS.filter((key) => !REFINED[key]).map((key) => {
    const maker = BUSINESSES.find((cfg) => cfg.makes?.[key]);
    const at = BUSINESSES.indexOf(maker);
    return {
      id: `made-${key}`,
      group: "MATERIALS",
      name: `${MADE_NAMES[key] || key}`,
      desc: `Make ${MATERIAL_BADGE.toLocaleString("en-US")} ${key}, all time`,
      icon: maker?.icon,
      era: at,
      earned: (s) => (s.materialsMade?.[key] || 0) >= MATERIAL_BADGE,
    };
  }),
  ...Object.keys(REFINED).map((key) => ({
    id: `made-${key}`,
    group: "MATERIALS",
    name: `${REFINED[key].short} refiner`,
    desc: `Refine ${REFINED_BADGE.toLocaleString("en-US")} ${REFINED[key].name}, all time`,
    era: BUSINESSES.findIndex((cfg) => cfg.id === "ics"),
    earned: (s) => (s.materialsMade?.[key] || 0) >= REFINED_BADGE,
  })),
  {
    id: "materials-sold",
    group: "MATERIALS",
    name: "Commodities desk",
    desc: "Sell 10,000 units of material, all time",
    earned: (s) => (s.materialsSold || 0) >= 10000,
  },
  {
    id: "recalls-all",
    group: "HISTORY",
    name: "Quality control",
    desc: "Get through all five historical recalls",
    era: BUSINESSES.findIndex((cfg) => cfg.id === "ai"),
    earned: (s) => RECALLS.every((x) => (s.eventsDone || []).includes(x.id)),
  },
  {
    id: "shortages-all",
    group: "MATERIALS",
    name: "Supply chain veteran",
    desc: "Get through all five historical shortages",
    era: BUSINESSES.findIndex((cfg) => cfg.id === "vr"),
    earned: (s) => SHORTAGES.every((x) => (s.eventsDone || []).includes(x.id)),
  },
  ...ROOMS.map((room) => ({
    id: `room-${room.id}`,
    group: "MUSEUM",
    name: `${room.name.charAt(0)}${room.name.slice(1).toLowerCase()} room`,
    desc: `Find every exhibit in the museum's ${room.name} room`,
    earned: (s) => roomComplete(s, room.id),
  })),
  ...COMPUTE_RECORDS.map((r) => ({
    id: `compute-${r.id}`,
    group: "COMPUTE",
    name: r.name,
    desc: `Pass the ${r.year} record: ${flopsLabel(r.flops)} of compute power`,
    earned: (s) => (s.computeRecords || []).includes(r.id) || computePower(s) >= r.flops,
  })),
  {
    id: "moore-all",
    group: "MUSEUM",
    name: "Moore's Law",
    desc: "Find every chip on the Moore's Law chart",
    earned: (s) => moorePoints(s, exhibitStatus).every((p) => p.found),
  },
  ...LIFE_BADGES.map((row) => ({
    id: row.id,
    group: "LIFETIME",
    name: row.label,
    desc: `Career earnings reach ${row.label}`,
    earned: (s) => (s.careerEarnings || 0) >= row.need,
  })),
  ...CHALLENGES.map((c) => ({
    id: `ch-${c.id}`,
    group: "CHALLENGES",
    name: c.name,
    desc: "Win this challenge run",
    earned: (s) => (s.challengesDone || []).includes(c.id),
  })),
  ...PROJECT_BADGES.map((row) => {
    const project = PROJECTS.find((p) => p.id === row.id);
    return {
      id: `pr-${row.id}`,
      group: "MEGA-PROJECTS",
      name: project.name,
      desc: `Finish the ${project.name} mega-project`,
      era: row.id === "orbital" ? indexOfBusiness("quantum") : undefined,
      // Finishing puts the project in projectsDone, so a save that already
      // finished it gets the badge on its next load (collectBadges). Earned
      // badges are stored and never taken away.
      earned: (s) => (s.projectsDone || []).includes(row.id),
    };
  }),
  {
    id: "time-prestige",
    group: "TIMELINE",
    name: "First Investor",
    desc: "Prestige at least once",
    earned: (s) => !!s.prestiged,
  },
  {
    id: "time-board",
    group: "TIMELINE",
    name: "Full Board",
    desc: "Bank enough investors to fork the timeline",
    earned: (s) => (s.investors || 0) >= forkCost(0),
  },
  {
    id: "time-fork",
    group: "TIMELINE",
    name: "Collapse",
    desc: "Fork the timeline once",
    earned: (s) => (s.singularities || 0) >= 1,
  },
  {
    id: "time-lab",
    group: "TIMELINE",
    name: "Specialty",
    desc: "Pick two research bonuses",
    earned: (s) => (s.specialties || []).length >= 2,
  },
  {
    id: "time-streak",
    group: "TIMELINE",
    name: "Fortnight on the Floor",
    desc: "Keep a 14 day briefing streak",
    earned: (s) => (s.streak || 0) >= 14,
  },
];

// Badges a save already showed before the thresholds moved. Evaluated once,
// then stored, so a raised bar never takes a collected badge away.
export function legacyBadgeIds(state) {
  // Earth's run only: Space rows never count for Earth badges (Space Age E1).
  state = earthView(state);
  const ids = [];
  BUSINESSES.forEach((cfg, index) => {
    if ((earthBiz(state)[index]?.owned || 0) > 0) ids.push(`era-${cfg.id}`);
    if (isMastered(state, index)) ids.push(`master-${cfg.id}`);
  });
  for (const row of LIFE_BADGES) {
    if ((state.careerEarnings || 0) >= row.legacy) ids.push(row.id);
  }
  for (const c of CHALLENGES) {
    if ((state.challengesDone || []).includes(c.id)) ids.push(`ch-${c.id}`);
  }
  for (const row of PROJECT_BADGES) {
    const byProject = (state.projectsDone || []).includes(row.id);
    const byLegacy = row.legacyOwned
      ? (earthBiz(state)[indexOfBusiness("quantum")]?.owned || 0) >= row.legacyOwned
      : (state.careerEarnings || 0) >= row.legacy;
    if (byProject || byLegacy) ids.push(`pr-${row.id}`);
  }
  if (state.prestiged) ids.push("time-prestige");
  if ((state.investors || 0) >= forkCost(0)) ids.push("time-board");
  if ((state.singularities || 0) >= 1) ids.push("time-fork");
  if ((state.specialties || []).length >= 1) ids.push("time-lab");
  if ((state.streak || 0) >= 14) ids.push("time-streak");
  return ids;
}

export function collectBadges(state) {
  const held = new Set(Array.isArray(state.badgesEarned) ? state.badgesEarned : []);
  let changed = false;
  // Badges are read Earth-side up, so Space's rows, mastery and cash never
  // earn an Earth badge while Space is on screen (Space Age E1, Dec 20, 2026).
  const view = earthView(state);
  for (const badge of BADGE_DEFS) {
    if (!held.has(badge.id) && badge.earned(view)) {
      held.add(badge.id);
      changed = true;
    }
  }
  if (changed || !Array.isArray(state.badgesEarned)) state.badgesEarned = [...held];
  return changed;
}

export function badgeList(state) {
  const held = new Set(state.badgesEarned || []);
  const furthest = furthestRevealedEra(state);
  return BADGE_DEFS.map((badge) => {
    const earned = held.has(badge.id) || !!badge.earned(state);
    return {
      id: badge.id,
      group: badge.group,
      name: badge.name,
      desc: badge.desc,
      icon: badgeIcon(badge.id, badge.icon),
      earned,
      // Badges for eras the player hasn't discovered yet don't give them away.
      hidden: !earned && badge.era !== undefined && badge.era > furthest,
    };
  });
}

// blocked: another popup is up (Welcome Back, What's New, the fresh-start
// offer), so no new dilemma starts on top of it.
export function tickDilemma(state, now, { blocked = false } = {}) {
  const notes = [];
  if (!state.nextDilemmaAt) state.nextDilemmaAt = now + 60 * 1000;
  if (!state.nextWindfallAt) state.nextWindfallAt = now + 45 * 1000;
  if (state.dilemma && now >= state.dilemma.expiresAt) {
    // A shortage nobody answered still happens.
    const spec = dilemmaSpec(state.dilemma.id);
    if (spec.shortage) state.shortage = { key: spec.key, until: now + 10 * 60 * 1000 };
    // So does a recall: the flaw is out there either way.
    if (spec.recall) state.recall = { era: spec.era, until: now + RECALL_MS };
    state.dilemma = null;
    state.nextDilemmaAt = now + 6 * 60 * 1000;
    notes.push({ type: "expire" });
  }
  // The guided start runs one thing at a time: dilemmas wait until it ends.
  const tutorialRunning = !!state.tutorial && !state.tutorial.done && !state.tutorial.skipped;
  if (tutorialRunning && !state.dilemma) {
    state.nextDilemmaAt = Math.max(state.nextDilemmaAt || 0, now + 60 * 1000);
  }
  if (!tutorialRunning && !blocked && !state.dilemma && now >= (state.dilemmaDeferUntil || 0) && now >= (state.nextDilemmaAt || 0)) {
    const pick = pickDilemma(state);
    if (pick) {
      state.lastDilemma = pick.id;
      if (pick.once) markEventDone(state, pick.id);
      state.dilemma = { id: pick.id, expiresAt: now + 45 * 1000 };
      notes.push({ type: "dilemma" });
    } else {
      // Nothing fits this era right now: look again in a few minutes.
      state.nextDilemmaAt = now + 6 * 60 * 1000;
    }
  }
  if (now >= (state.nextWindfallAt || 0) && incomePerSecond(state, now) > 0) {
    const amount = Math.max(100, incomePerSecond(state, now) * 30);
    creditAmount(state, amount, now);
    state.nextWindfallAt = now + 4 * 60 * 1000;
    notes.push({ type: "windfall", amount });
  }
  if (state.challenge?.id === "speed") {
    const spec = CHALLENGES.find((c) => c.id === "speed");
    // A run that reached the goal in time was already completed by creditAmount.
    // Anything still open past the limit has failed, even if earnings crossed
    // the goal late; otherwise the run could never close.
    if (now - state.challenge.startedAt > spec.limitMs) {
      notes.push({ type: "speedfail", goal: activeChallengeGoal(state) });
      failChallenge(state);
    }
  }
  return notes;
}

// Plain-language summary of a choice, for the modal and the toast.
export function describeEffects(effects) {
  const parts = [];
  if (effects.tokens) parts.push(`+${effects.tokens} era token${effects.tokens === 1 ? "" : "s"}`);
  if (effects.data) parts.push(`+${effects.data} R&D points`);
  if (effects.cash) parts.push(`${effects.cash} seconds of income`);
  if (effects.boost) parts.push(`Income x1.15 for ${effects.boost} minutes`);
  if (effects.pay) parts.push(`Costs ${effects.pay} seconds of income`);
  if (effects.shortage) parts.push(`${effects.shortage.key} made at half rate for ${effects.shortage.minutes} minutes`);
  if (effects.moore) parts.push("Newer eras (1965 on) cost 15% less");
  if (effects.recall) parts.push(`${BUSINESSES.find((cfg) => cfg.id === effects.recall.era)?.name || effects.recall.era} earn half for ${effects.recall.minutes} minutes`);
  return parts.join(", ");
}

export function resolveDilemma(state, choice, now) {
  if (!state.dilemma) return null;
  const spec = dilemmaSpec(state.dilemma.id);
  // Old saves sent "tokens"/"boost"; map them to the grant's two choices.
  const key = choice === "tokens" ? "a" : choice === "boost" ? "b" : choice;
  const picked = spec.choices.find((c) => c.key === key);
  if (picked) {
    state.dilemma = null;
    state.nextDilemmaAt = now + 6 * 60 * 1000;
    const fx = picked.effects;
    const summary = describeEffects(fx);
    if (fx.tokens) state.tokens = (state.tokens || 0) + fx.tokens;
    if (fx.data) state.data = (state.data || 0) + fx.data;
    if (fx.cash) creditAmount(state, Math.max(100, incomePerSecond(state, now) * fx.cash), now);
    if (fx.boost) state.boostUntil = Math.max(state.boostUntil || 0, now) + fx.boost * 60 * 1000;
    // Paying never takes more than the cash on hand.
    if (fx.pay) state.cash = Math.max(0, (state.cash || 0) - Math.min(state.cash || 0, Math.max(100, incomePerSecond(state, now) * fx.pay)));
    if (fx.shortage) state.shortage = { key: fx.shortage.key, until: now + fx.shortage.minutes * 60 * 1000 };
    if (fx.recall) state.recall = { era: fx.recall.era, until: now + fx.recall.minutes * 60 * 1000 };
    state.modStamp = (state.modStamp || 0) + 1;
    return { type: "choice", title: picked.label, summary };
  }
  state.dilemma = null;
  state.dilemmaDeferUntil = now + 5 * 60 * 1000;
  state.nextDilemmaAt = state.dilemmaDeferUntil;
  return { type: "defer" };
}

// ---- Investor milestones -------------------------------------------------
// Fixed unlocks for the most investors you've ever had (a fork spending them
// doesn't take an unlock away). Earned, never bought, so investors keep their
// one job: income.
export const INVESTOR_MILESTONES = [
  { at: 10, id: "start-timber", title: "HEAD START", text: "Every run starts with 25 Timber Camps, so the Paper Mill is open from the first minute." },
  { at: 50, id: "keep-crews", title: "LOYAL CREWS", text: "Managers of material businesses (Timber Camp, Paper Mill, Sand Quarry and the rest) stay hired when you prestige or fork." },
  { at: 250, id: "away-36", title: "NIGHT SHIFT", text: "Time away pays for up to 36 hours instead of 24." },
  { at: 1000, id: "auto-upgrades", title: "PURCHASING DEPARTMENT", text: "Upgrades can buy themselves when you can afford them. Turn it on in the UPGRADES tab." },
  { at: 5000, id: "away-48", title: "WEEKEND SHIFT", text: "Time away pays for up to 48 hours." },
  // The id stays "start-ics" so players who have it keep it; since the era
  // gates it covers only the first ten businesses.
  { at: 10000, id: "start-ics", title: "INDUSTRIAL BASE", text: "Every run starts with 10 of each business from Timber Camp through Vacuum Tubes." },
];

// The most investors this company has ever had. Saves from before 0.0.22
// count the investors spent on forks too.
export function investorPeak(state) {
  return Math.max(Math.floor(state?.investorPeak || 0), Math.floor(state?.investors || 0));
}

export function peakFromSave(investors, singularities) {
  let spent = 0;
  for (let k = 0; k < Math.max(0, Math.floor(singularities || 0)); k++) spent += forkCost(k);
  return Math.floor(investors || 0) + spent;
}

export function hasPerk(state, id) {
  const ms = INVESTOR_MILESTONES.find((m) => m.id === id);
  return !!ms && investorPeak(state) >= ms.at;
}

export function nextInvestorMilestone(state) {
  return INVESTOR_MILESTONES.find((m) => investorPeak(state) < m.at) || null;
}

// How long time away can pay for.
export function offlineCapMs(state) {
  const base = hasPerk(state, "away-48") ? 48 * 3600e3 : hasPerk(state, "away-36") ? 36 * 3600e3 : OFFLINE_CAP_MS;
  const extra = AWAY_SHIFTS.slice(0, awayShifts(state)).reduce((sum, s) => sum + s.hours * 3600e3, 0);
  return base + extra;
}

// Lifetime "Managers hired" must be at least how many are hired right now.
// Older saves only counted managers present when the stat was added, and
// managers granted later (a new era row, or crews kept by a perk) were missed.
// Earth's managers only: Space's never count for Earth's stat or badge, with
// either world on screen (Space Age E2).
export function countManagers(state) {
  return earthBiz(state).reduce((n, row) => n + (row?.manager ? 1 : 0), 0);
}

export function ensureManagersHired(state) {
  if (!state) return false;
  const have = countManagers(state);
  const logged = Number.isFinite(state.managersHired) && state.managersHired >= 0 ? Math.floor(state.managersHired) : 0;
  if (logged >= have) {
    if (state.managersHired !== logged) {
      state.managersHired = logged;
      return true;
    }
    return false;
  }
  state.managersHired = have;
  return true;
}

// The businesses a new run (prestige or fork, not a challenge) starts with.
// `prev` is the run being left, for managers that stay hired.
export function startingBiz(state, biz, prev = null) {
  const tubesAt = BUSINESSES.findIndex((cfg) => cfg.id === "tubes");
  return biz.map((row, i) => {
    let owned = row.owned;
    if (hasPerk(state, "start-ics") && i <= tubesAt) owned = Math.max(owned, ERA_GATE);
    if (hasPerk(state, "start-timber") && BUSINESSES[i].id === "timber") owned = Math.max(owned, 25);
    const keep = hasPerk(state, "keep-crews") && !!BUSINESSES[i].makes && !!prev?.[i]?.manager;
    // A kept crew keeps its on/off switch too.
    if (owned === row.owned && !keep) return row;
    return { ...row, owned, manager: row.manager || keep, managerOff: keep ? !!prev[i].managerOff : !!row.managerOff };
  });
}

// With the purchasing department on: start the cheapest upgrade you can
// afford, one at a time. Returns true if it started one.
export function autoBuyUpgrade(state, now = Date.now()) {
  if (!state.autoUpgrades || !hasPerk(state, "auto-upgrades") || timedJob(state.upgradeJob)) return false;
  let best = null;
  ladderOf(state).forEach((cfg, i) => {
    const owned = state.biz?.[i]?.owned || 0;
    if (owned <= 0) return;
    const offer = upgradeOffer(i, state);
    const up = upgradesOf(state, cfg.id);
    for (const kind of ["rev", "spd"]) {
      const piece = offer[kind];
      if (up[kind] || owned < piece.need || !Number.isFinite(piece.cost) || piece.cost > state.cash) continue;
      if (!best || piece.cost < best.cost) best = { i, kind, cost: piece.cost };
    }
  });
  return best ? buyUpgrade(state, best.i, best.kind, now) : false;
}

export function snapshotMeta(state, options = {}) {
  collectBadges(state);
  // Cash upgrades belong to the run. Prestige, fork and a challenge clear them
  // so they are bought again. An in-flight upgrade job is the same kind of
  // purchase: carrying it would install that upgrade on the fresh run for free.
  const resetRunUpgrades = !!options.resetRunUpgrades;
  return {
    investors: state.investors || 0,
    investorPeak: investorPeak(state),
    autoUpgrades: !!state.autoUpgrades,
    careerEarnings: state.careerEarnings || 0,
    singularities: state.singularities || 0,
    tokens: state.tokens || 0,
    grants: [...(state.grants || [])],
    data: state.data || 0,
    // The research timeline and the ticker's own news are kept for good.
    techDone: [...(state.techDone || [])],
    techJob: state.techJob ? { ...state.techJob } : null,
    techJob2: state.techJob2 ? { ...state.techJob2 } : null,
    techQueue: [...(state.techQueue || [])],
    news: Array.isArray(state.news) ? state.news.slice(-40) : [],
    specialties: [...(state.specialties || [])],
    upgrades: resetRunUpgrades ? {} : JSON.parse(JSON.stringify(state.upgrades || {})),
    // The parked worlds (Space Age Stage 2) carry over as they are; a prestige
    // or fork then starts them over (playState resetWorlds). The new run is
    // always on Earth.
    worlds: cloneWorlds(earthView(state).worlds),
    // Moon Rocks are kept forever (a prestige or fork resets only the run count).
    moonRocks: readMoonRocks(state.moonRocks),
    activeWorld: "earth",
    challengesDone: [...(state.challengesDone || [])],
    projectsDone: [...(state.projectsDone || [])],
    shop: { ...(state.shop || blankMeta().shop) },
    boostUntil: state.boostUntil || 0,
    lab: { ...(state.lab || blankLab()) },
    dilemmaDeferUntil: state.dilemmaDeferUntil || 0,
    lastDilemma: state.lastDilemma || null,
    nextDilemmaAt: state.nextDilemmaAt || 0,
    nextWindfallAt: state.nextWindfallAt || 0,
    prestiged: !!state.prestiged,
    streak: state.streak || 1,
    briefingDay: state.briefingDay || null,
    badgesEarned: [...(state.badgesEarned || [])],
    museum: [...(state.museum || [])],
    // Cosmetic bench snapshots, kept through prestige like the museum.
    rigs: readRigs(state.rigs),
    eventsDone: [...(state.eventsDone || [])],
    // Completed early-era contracts stay done across prestige, like events.
    // A live offer or deadline is cleared; it can come back later in the new run.
    contractsDone: [...(state.contractsDone || [])],
    nextBubbleAt: state.nextBubbleAt || 0,
    supply: { ...ensureSupply(state) },
    // Bigger bins are buildings: kept through prestige and forks.
    storage: { ...(state.storage || {}) },
    // Lifetime material totals, for the MATERIALS badges.
    materialsMade: { ...(state.materialsMade || {}) },
    materialsSold: state.materialsSold || 0,
    shortage: state.shortage ? { ...state.shortage } : null,
    recall: state.recall ? { ...state.recall } : null,
    // Era materials are paid once, ever.
    erasPaid: [...(state.erasPaid || [])],
    foreman: !!state.foreman,
    sawPit: !!state.sawPit,
    goalsDone: Array.isArray(state.goalsDone) ? [...state.goalsDone] : [],
    boughtX10: !!state.boughtX10,
    hubSeen: !!state.hubSeen,
    starterGranted: !!state.starterGranted,
    readySeen: { ...(state.readySeen || { seeded: true, boost: [], research: [], tech: [], hq: [] }) },
    tutorial: { ...(state.tutorial || blankTutorial()), seen: [...(state.tutorial?.seen || [])], tips: [...(state.tutorial?.tips || [])] },
    orientation: state.orientation === "portrait" || state.orientation === "landscape" ? state.orientation : "auto",
    buyMode: normalizeBuyMode(state.buyMode),
    businessesBought: Math.floor(state.businessesBought || 0),
    managersHired: Math.floor(state.managersHired || 0),
    prestigeCount: Math.floor(state.prestigeCount || 0),
    playMs: state.playMs || 0,
    runStartedAt: state.runStartedAt || 0,
    bestEra: Math.max(0, Math.floor(state.bestEra || 0)),
    runs: Array.isArray(state.runs) ? state.runs.slice(-40) : [],
    milestones: { ...(state.milestones || {}) },
    // The company's name, and whether the player was asked for one.
    companyName: state.companyName || null,
    companyAsked: !!state.companyAsked,
    psuRule: true,
    // Compute records passed (kept forever).
    computeRecords: [...(state.computeRecords || [])],
    // Best "ahead of history" per era; the run calendar itself starts over.
    historyBest: { ...(state.historyBest || {}) },
    // The plants start empty again; remember this run's layout for REBUILD.
    lastPlants: plantsHaveParts(state.facilities) ? readFacilities(state.facilities) : readFacilities(state.lastPlants),
    trackedSince: state.trackedSince || 0,
    trackedFromStart: !!state.trackedFromStart,
    // Research and projects are permanent, so a job already paid for keeps its
    // clock. A cash-upgrade job does not: the fresh run would install it free.
    // A copy, not the live object, so the old state cannot clear the new job.
    researchJob: copyTimedJob(state.researchJob),
    upgradeJob: resetRunUpgrades ? null : copyTimedJob(state.upgradeJob),
    projectJob: copyTimedJob(state.projectJob),
    refineJob: copyTimedJob(state.refineJob),
    modStamp: (state.modStamp || 0) + 1,
  };
}

// Ticker headlines, each tied to the era it belongs to, so the news never
// runs ahead of history. "always" lines fit any time; "prestige" lines need
// at least one prestige.
export const HEADLINES = [
  { era: "always", text: "MINISTRY OF COMPUTING ANNOUNCES A GRANT" },
  { era: "timber", text: "SPRING LOG DRIVE REACHES THE PAPER MILL" },
  { era: "paper", text: "PAPER MILL SWITCHES FROM RAGS TO WOOD PULP" },
  { era: "loom", text: "LYON WEAVERS PROTEST THE CARD-READING LOOM" },
  { era: "loom", text: "THE DRAW BOY'S JOB GOES TO A CHAIN OF CARDS" },
  { era: "punchcards", text: "CENSUS COUNTED IN WEEKS, NOT YEARS" },
  { era: "punchcards", text: "PUNCH CARDS JAM, PROFITS DO NOT" },
  { era: "sand", text: "SILICA SAND LEAVES THE PIT BY THE TONNE" },
  { era: "copper", text: "COPPER PRICES TICK UP, MINERS TICK DOWN" },
  { era: "glass", text: "GLASSBLOWERS RACE THE NEW RIBBON MACHINE" },
  { era: "filament", text: "TUNGSTEN WIRE FINALLY BENDS WITHOUT SNAPPING" },
  { era: "tubes", text: "VACUUM TUBES STILL WARM IN THE BACK ROOM" },
  { era: "tubes", text: "NEW COMPUTER FILLS AN ENTIRE ROOM, STILL WANTS MORE" },
  { era: "tubes", text: "MOTH FOUND IN A RELAY, ENGINEERS LOG THE FIRST BUG" },
  { era: "germanium", text: "GERMANIUM CRYSTALS GROWN FOR THE NEW TRANSISTOR" },
  { era: "transistors", text: "POCKET RADIO GOES ON SALE IN TIME FOR CHRISTMAS" },
  { era: "silicon", text: "SILICON TAKES THE HEAT GERMANIUM COULDN'T" },
  { era: "wafers", text: "WAFER BENCH WORKERS DEMAND BETTER STOOLS" },
  { era: "ics", text: "MOON LANDING CREDITS YOUR GUIDANCE CHIPS" },
  { era: "ics", text: "FAB LINE SUPERVISOR DENIES ANY LEAK" },
  { era: "cpu", text: "CALCULATOR MAKER ORDERS A CHIP THAT CAN DO ANYTHING" },
  { era: "cpu", text: "MICROPROCESSORS PRINT OVERTIME" },
  { era: "homepc", text: "THREE HOME COMPUTERS LAUNCH IN ONE YEAR" },
  { era: "homepc", text: "EXPERTS: 640K SHOULD BE ENOUGH FOR ANYBODY" },
  { era: "homepc", text: "INTERN REWIRES TOASTER, PATENTS PENDING" },
  { era: "homepc", text: "DIAL-UP SCREECH NAMED CITY'S NEW ANTHEM" },
  { era: "gpu", text: "PRICES SOAR AS GAMERS CHASE THE NEXT FRAME" },
  { era: "gpu", text: "MILLENNIUM BUG FAILS TO BITE" },
  { era: "gpu", text: "LAN PARTY ENTERS DAY THREE, PIZZA SUPPLY HOLDS" },
  { era: "rgb", text: "RGB FANS AUDIBLE FROM ORBIT" },
  { era: "rgb", text: "GPU SHORTAGE: GAMERS QUEUE AROUND THE BLOCK" },
  { era: "relay", text: "RELAY HALL CLICKS THROUGH ANOTHER PAYROLL" },
  { era: "mainframes", text: "IRWELL MARK 1 ACCEPTED IN MANCHESTER" },
  { era: "minis", text: "MAYNARD 8 FITS BESIDE THE DESK" },
  { era: "consoles", text: "PADDLE ARTS 2600 PLUGS INTO THE TELEVISION" },
  { era: "dialup", text: "MODEM HANDSHAKE HEARD ACROSS THE OFFICE" },
  { era: "cloud", text: "CANOPY BUCKET OPENS THE STORAGE COUNTER" },
  { era: "phones", text: "ORCHARD HANDSET SELLING FROM A GLASS SLAB" },
  { era: "ai", text: "TENSOR FOUNDRY T1 TAKES THE INFERENCE SHIFT" },
  { era: "quantum", text: "QUANTUM CHANDELIER OBSERVED PAYING DIVIDENDS" },
  { era: "quantum", text: "QUANTUM SERVER BOTH ON AND OFF, ANALYSTS SAY" },
  { era: "supercomputers", text: "CHIPPEWA X-MP DELIVERED WITH A PADDED BENCH" },
  { era: "workstations", text: "SUNRISE-3 BOOTS OVER THE OFFICE NETWORK" },
  { era: "laptops", text: "FOURTEEN-POUND PC CALLED PORTABLE WITH A STRAIGHT FACE" },
  { era: "multimedia", text: "CD-ROM KITS SELL OUT BEFORE THE HOLIDAYS" },
  { era: "accel3d", text: "3D CARD CLICKS ON; GAMERS CHEER" },
  { era: "tablets", text: "ORCHARD SLATE: A PHONE, ONLY BIGGER, ANALYSTS SAY" },
  { era: "vr", text: "VISOR Q2 SHIPS WITHOUT A CABLE" },
  { era: "chatbots", text: "PARLANCE HITS A MILLION SIGN-UPS IN FIVE DAYS" },
  { era: "supercluster", text: "SUPERCLUSTER BOOKS THE WHOLE POWER STATION" },
  // Dec 9, 2026: era-tagged lines with the approved parody makers only
  // (Abacus, Artix, Alder, Raster, Blare, Rayon, Lazer, Logiclick, WiseMouse,
  // Zaffre, Vendetta, Chipwright, Coresail, Seabird, Sequel); real dates.
  { era: "cpu", text: "CHIPWRIGHT 4004 SHIPS IN A SIXTEEN-PIN PACKAGE" },
  { era: "homepc", text: "SEABIRD PUTS FIVE MEGABYTES IN A FLOPPY-SIZED BAY" },
  { era: "workstations", text: "SEQUEL CUBE ARRIVES IN A ONE-FOOT MAGNESIUM BOX" },
  { era: "multimedia", text: "BLARE 16 BRINGS CD-QUALITY SOUND TO THE DESK" },
  { era: "accel3d", text: "WISEMOUSE ADDS A WHEEL BETWEEN THE BUTTONS" },
  { era: "gpu", text: "RASTER CALLS ITS NEW CHIP A GRAPHICS PROCESSING UNIT" },
  { era: "gpu", text: "ALDER CROSSES ONE GIGAHERTZ FIRST" },
  { era: "gpu", text: "ARTIX RAYON ARRIVES WITH 32 MB OF DDR" },
  { era: "gpu", text: "LAZER MOUSE BUILT FOR THE LAN PARTY CROWD" },
  { era: "rgb", text: "CORESAIL KEYBOARD LIGHTS EVERY KEY" },
  { era: "rgb", text: "VENDETTA KITS GO LOW-PROFILE FOR BIG COOLERS" },
  { era: "rgb", text: "ZAFFRE CARD SHIPS WITH THREE FANS AND A BACKPLATE" },
  { era: "ai", text: "RASTER CARDS SOLD TO THE TRAINING LABS BY THE RACK" },
  { era: "vr", text: "LOGICLICK MOUSE SLIMS DOWN TO SIXTY-THREE GRAMS" },
  { era: "vr", text: "ABACUS BOARD WALKS OUT WITH A CHIPSET FAN" },
  { era: "prestige", text: "INVESTORS ASK IF THE TIMELINE CAN BE FORKED" },
];

// How many headlines run at once: the newest eras first, so the ticker talks
// about what's happening now rather than the 1890 census forever.
const HEADLINE_COUNT = 8;

// The furthest era owned in this run (-1 if none).
// Earth's furthest era (the news ticker, dilemma picks, the refinery), wherever
// Earth's rows sit: Space on screen never moves it (Space Age E1).
export function currentEraIndex(state) {
  const biz = earthBiz(state);
  for (let i = biz.length - 1; i >= 0; i--) if ((biz[i]?.owned || 0) > 0) return i;
  return -1;
}

// Headlines for where the player is in history right now.
export function headlinesFor(state) {
  const reached = currentEraIndex(state);
  const indexOf = (id) => BUSINESSES.findIndex((cfg) => cfg.id === id);
  const dated = HEADLINES
    .map((h) => ({ ...h, at: indexOf(h.era) }))
    .filter((h) => h.at >= 0 && h.at <= reached)
    .sort((a, b) => b.at - a.at)
    .slice(0, HEADLINE_COUNT)
    .map((h) => h.text);
  const extra = HEADLINES.filter((h) => h.era === "always" || (h.era === "prestige" && (state?.prestiged || (state?.investors || 0) > 0))).map((h) => h.text);
  const lines = [...recentNews(state), ...dated, ...extra];
  return lines.length ? lines : [HEADLINES[0].text];
}

// world.js pays parked worlds with these (it can't import this file: cycle).
provideEconomy({ empireFactors, offlineCapMs, replayAway });
