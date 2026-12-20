// Historical contracts. One at a time, fixed order, offered when that era is
// reached. The deadline only runs while the app is open.
//
// From the 1960s on (HQ slice 2, owner, Dec 7, 2026: the evolving supply
// chain) a contract also asks for materials from the warehouse, so the early
// eras' copper, glass and wood stay useful. They are taken from stock only
// when the contract is handed in, never on accept: failing or skipping costs
// nothing, and the contract waits for the materials if they run short.

import { indexOfBusiness } from "./gameConfig.js";
import { earthBiz, spaceOnScreen } from "./world.js";

export const CONTRACTS = [
  {
    id: "census",
    era: "punchcards",
    title: "CENSUS OFFICE",
    text: "The census office needs 200 punch cards in 10 minutes to finish the count.",
    need: 200,
    minutes: 10,
    reward: { tokens: 2, cash: 120 },
  },
  {
    id: "codebreak",
    era: "relay",
    title: "WARTIME CODE-BREAKING",
    text: "The ministry needs 80 relay-computer runs in 10 minutes for a code-breaking hut.",
    need: 80,
    minutes: 10,
    reward: { tokens: 2, cash: 120 },
  },
  {
    id: "ballistics",
    era: "tubes",
    title: "WARTIME BALLISTICS",
    text: "The army needs 100 vacuum-tube firing tables in 10 minutes.",
    need: 100,
    minutes: 10,
    reward: { tokens: 2, cash: 150 },
  },
  // SABRE, the first big airline booking system, went live in 1964 on a pair
  // of mainframes with terminals wired in over phone lines.
  {
    id: "airline",
    era: "mainframes",
    title: "AIRLINE RESERVATIONS",
    text: "An airline wants its seats booked by computer: 150 mainframe runs in 10 minutes, plus copper for the terminal lines and glass for the screens.",
    need: 150,
    minutes: 10,
    materials: [{ key: "copper", amount: 400 }, { key: "glass", amount: 200 }],
    reward: { tokens: 3, cash: 180 },
  },
  // Banks put PCs on every desk through the 1980s.
  {
    id: "bankpcs",
    era: "homepc",
    title: "OFFICE PCS FOR A BANK",
    text: "A bank is putting a computer on every desk: 60 home computer runs in 15 minutes, plus glass for the screens, copper for the wiring and wood for the desks.",
    need: 60,
    minutes: 15,
    materials: [{ key: "glass", amount: 300 }, { key: "copper", amount: 200 }, { key: "wood", amount: 200 }],
    reward: { tokens: 3, cash: 240 },
  },
  // The year 2000 date fix: offices checked and patched every PC through 1999,
  // with backup power ready for New Year's Eve.
  {
    id: "y2k",
    era: "multimedia",
    title: "Y2K PATCHING",
    text: "Every PC in the head office needs its date fixed before New Year's Eve 1999: 40 multimedia PC runs in 15 minutes, plus copper to wire the backup generators.",
    need: 40,
    minutes: 15,
    materials: [{ key: "copper", amount: 600 }],
    reward: { tokens: 4, cash: 300 },
  },
  // Film studios rendered on racks of graphics workstations from the late
  // 1990s on.
  {
    id: "renderfarm",
    era: "gpu",
    title: "A RENDER FARM",
    text: "A film studio needs a render farm for its next feature: 30 graphics card runs in 15 minutes, plus copper for power and glass for the review screens.",
    need: 30,
    minutes: 15,
    materials: [{ key: "copper", amount: 1000 }, { key: "glass", amount: 500 }],
    reward: { tokens: 4, cash: 300 },
  },
];

// The materials a contract asks for, each with what the warehouse holds now.
export function contractMaterials(state, spec) {
  return (spec?.materials || []).map((m) => ({ ...m, have: Math.floor(state?.supply?.[m.key] || 0) }));
}

// True when the warehouse holds everything the contract asks for.
export function materialsReady(state, spec) {
  return contractMaterials(state, spec).every((m) => m.have >= m.amount);
}

function eraReached(state, eraId) {
  const i = indexOfBusiness(eraId);
  return i >= 0 && (earthBiz(state)[i]?.owned || 0) > 0;
}

function nextSpec(state) {
  const done = new Set(state?.contractsDone || []);
  return CONTRACTS.find((spec) => !done.has(spec.id) && eraReached(state, spec.era)) || null;
}

export function contractSpec(id) {
  return CONTRACTS.find((row) => row.id === id) || null;
}

export function readContract(raw) {
  if (!raw || typeof raw !== "object") return null;
  const spec = contractSpec(raw.id);
  if (!spec) return null;
  const status = raw.status === "active" || raw.status === "offered" ? raw.status : "offered";
  return {
    id: spec.id,
    status,
    progress: Number.isFinite(raw.progress) && raw.progress > 0 ? raw.progress : 0,
    acceptedAt: Number.isFinite(raw.acceptedAt) ? raw.acceptedAt : 0,
    deadlineAt: Number.isFinite(raw.deadlineAt) ? raw.deadlineAt : 0,
    remainMs: Number.isFinite(raw.remainMs) ? raw.remainMs : spec.minutes * 60 * 1000,
  };
}

export function offerNextContract(state, now = Date.now()) {
  if (state.contract) return false;
  if ((state.contractDeferUntil || 0) > now) return false;
  const spec = nextSpec(state);
  if (!spec) return false;
  state.contract = {
    id: spec.id,
    status: "offered",
    progress: 0,
    acceptedAt: 0,
    deadlineAt: 0,
    remainMs: spec.minutes * 60 * 1000,
  };
  return true;
}

export function acceptContract(state, now = Date.now()) {
  const live = readContract(state.contract);
  const spec = live && contractSpec(live.id);
  if (!live || !spec || live.status !== "offered") return false;
  state.contract = {
    ...live,
    status: "active",
    acceptedAt: now,
    deadlineAt: now + spec.minutes * 60 * 1000,
    remainMs: spec.minutes * 60 * 1000,
    progress: 0,
  };
  return true;
}

export function skipContract(state, now = Date.now()) {
  if (!state.contract) return false;
  state.contract = null;
  state.contractDeferUntil = now + 10 * 60 * 1000;
  return true;
}

export function failContract(state, now = Date.now()) {
  if (!state.contract) return false;
  state.contract = null;
  state.contractDeferUntil = now + 5 * 60 * 1000;
  return true;
}

export function finishContract(state) {
  const live = readContract(state.contract);
  const spec = live && contractSpec(live.id);
  if (!live || !spec) return null;
  if (!materialsReady(state, spec)) return null;
  if (spec.materials?.length) {
    const supply = { ...(state.supply || {}) };
    for (const m of spec.materials) supply[m.key] = Math.max(0, (supply[m.key] || 0) - m.amount);
    state.supply = supply;
  }
  state.contractsDone = [...new Set([...(state.contractsDone || []), spec.id])];
  state.contract = null;
  if (spec.reward.tokens) state.tokens = (state.tokens || 0) + spec.reward.tokens;
  state.modStamp = (state.modStamp || 0) + 1;
  return spec;
}

export function noteContractProgress(state, index, cycles, owned) {
  const live = readContract(state.contract);
  if (!live || live.status !== "active") return;
  if (state.awayReplay) return;
  // Contracts are Earth's: Space rows never count (Space Age Stage 3).
  if (spaceOnScreen(state)) return;
  const spec = contractSpec(live.id);
  if (!spec) return;
  if (indexOfBusiness(spec.era) !== index || !(cycles > 0)) return;
  const units = cycles * (Number(owned) || 0);
  if (!(units > 0)) return;
  state.contract = { ...live, progress: (live.progress || 0) + units };
}

export function tickContracts(state, now, { hidden = false } = {}) {
  const notes = [];
  if (hidden) return notes;
  offerNextContract(state, now);
  const live = readContract(state.contract);
  if (!live) return notes;
  const spec = contractSpec(live.id);
  if (!spec) {
    state.contract = null;
    return notes;
  }
  if (live.status === "active") {
    // Runs done: hand it in once the warehouse holds the materials.
    if (live.progress >= spec.need && materialsReady(state, spec)) {
      notes.push({ type: "contract-done", id: spec.id, spec });
      return notes;
    }
    // Runs done and waiting only for materials: the clock stops, so a short
    // shelf never fails a finished job.
    if (live.progress < spec.need && live.deadlineAt && now >= live.deadlineAt) {
      failContract(state, now);
      notes.push({ type: "contract-fail", id: spec.id, spec });
    }
  }
  return notes;
}
