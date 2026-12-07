// The Welcome Back card's text (T4 items 47, 36, 42): one summary, the bins
// that were FULL folded into a single line, and the away-time cap.
import { AWAY_SHIFTS, INVESTOR_MILESTONES, SOFT_ERA_RATE, awayShifts, hasPerk, offlineCapMs } from "./empire.js";
import { BUSINESSES } from "./gameConfig.js";
import { playerYear } from "./eraYear.js";

export function awayLabel(ms) {
  const totalMin = Math.floor((Number(ms) || 0) / 60000);
  const h = Math.floor(totalMin / 60);
  const m = totalMin % 60;
  if (h >= 1) return `${h}h ${m}m`;
  if (m >= 1) return `${m} min`;
  return "a moment";
}

// "Bins full for 8h 9m: wood, paper, sand (extra lost)". When the bins
// filled at different times it says "up to" the longest.
export function binsLine(full) {
  const list = (full || []).filter((f) => f && f.key);
  if (!list.length) return "";
  const longest = Math.max(...list.map((f) => Number(f.ms) || 0));
  const same = list.every((f) => Math.abs((Number(f.ms) || 0) - longest) < 60000);
  return `Bins full for ${same ? "" : "up to "}${awayLabel(longest)}: ${list.map((f) => f.key).join(", ")} (extra lost)`;
}

// The away cap now, whether this absence hit it, and the next earned way
// to raise it.
export function awayCap(state, rawAwayMs) {
  const capMs = offlineCapMs(state);
  const capped = Number(rawAwayMs) > capMs;
  const next = INVESTOR_MILESTONES.find((m) => (m.id === "away-36" || m.id === "away-48") && !hasPerk(state, m.id)) || null;
  const shift = AWAY_SHIFTS[awayShifts(state)] || null;
  return { capMs, capped, next, shift };
}

// The soft era cap's line (empire.js replayAway): how long away pay ran slowed
// because this run had earned enough for the next era. "" when it didn't.
export function softLine(soft) {
  if (!soft || !(Number(soft.ms) >= 60_000)) return "";
  const era = BUSINESSES.find((cfg) => cfg.id === soft.era)?.name;
  if (!era) return "";
  return `Away pay ran at ${Math.round(SOFT_ERA_RATE * 100)}% for ${awayLabel(soft.ms)} once you had earned enough for ${era}: open it to get full pay again.`;
}

// End-of-shift briefing (owner, Dec 7, 2026): one dry line from the office,
// by the company's decade and how long you were gone. Same tone as Night
// Shift and the renovation notes; no brands.
export const BRIEFING_BANDS = [
  { id: "overnight", fromMs: 60 * 60e3 },
  { id: "shift", fromMs: 8 * 3600e3 },
  { id: "long", fromMs: 16 * 3600e3 },
];
export const SHIFT_BRIEFINGS = {
  1930: {
    overnight: "The night watchman logged one owl and no fires.",
    shift: "The foreman signed off the card counts and went home in his hat.",
    long: "Two days of ledgers are stacked by the door. The clerk would like a lamp.",
  },
  1940: {
    overnight: "The blackout curtains stayed up all night. The relays clicked on regardless.",
    shift: "The duty officer's report: machine ran, tea ran out.",
    long: "The relief crew arrived, found nothing to relieve, and stayed for tea.",
  },
  1950: {
    overnight: "A tube blew at 2 a.m. The engineer swapped it and went back to his crossword.",
    shift: "Third shift kept the mainframe warm and the coffee warmer.",
    long: "The operators rotated twice and agree the vending machine is the real bottleneck.",
  },
  1960: {
    overnight: "The overnight batch finished. The printout is taller than the intern.",
    shift: "Night operator's log: three tape mounts, one cold sandwich.",
    long: "The weekend run finished early. Nobody told the weekend run.",
  },
  1970: {
    overnight: "The night operator left a note: tape 3 jammed twice, coffee machine once.",
    shift: "Shift handover was done in pencil on the back of a punch card.",
    long: "The terminal room smells of orange carpet and old coffee. Business as usual.",
  },
  1980: {
    overnight: "Someone left a note on the screen: do not turn off. Ever.",
    shift: "Night shift backed up the floppies, labelled them, and lost the labels.",
    long: "The fax machine ran out of paper at 3 a.m. and complained until morning.",
  },
  1990: {
    overnight: "The overnight dial-up job connected on the fourth try. A personal best.",
    shift: "The night admin rebooted the server, then rebooted himself with coffee.",
    long: "Two days of email are waiting. Most of it is chain letters.",
  },
  2000: {
    overnight: "The overnight build passed. Nobody knows why, and nobody is asking.",
    shift: "The pager went off at 3 a.m. Nobody admits to carrying the pager.",
    long: "The on-call rotation made it all the way around. Twice.",
  },
  2010: {
    overnight: "The dashboards stayed green. Someone checked them from bed anyway.",
    shift: "The overnight deploy went out. The rollback plan stayed in the drawer.",
    long: "The incident channel is quiet. Suspiciously quiet. Good, though.",
  },
  2020: {
    overnight: "The status page said all systems operational, and for once it was right.",
    shift: "The night shift's handover note was a single thumbs-up, described in words.",
    long: "The cluster ran all weekend. The only alert was about the snack budget.",
  },
};

export function briefingBand(awayMs) {
  const ms = Number(awayMs) || 0;
  let band = null;
  for (const b of BRIEFING_BANDS) if (ms >= b.fromMs) band = b.id;
  return band;
}

// The line for this absence, or "" under an hour away.
export function shiftBriefing(state, awayMs) {
  const band = briefingBand(awayMs);
  if (!band) return "";
  const year = playerYear(state) || 1930;
  const decade = Math.min(2020, Math.max(1930, Math.floor(year / 10) * 10));
  return SHIFT_BRIEFINGS[decade]?.[band] || "";
}
