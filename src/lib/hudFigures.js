// The figures the shared top bar, stats bar and bottom status line show
// (UI redesign R1, Andrew Dec 22, 2026). Components only display what these
// return: no sums in .jsx (CLAUDE.md section 3).
import { BUSINESSES, OFFLINE_RATE, eraDecadeLabel, isManaged } from "./gameConfig.js";
import { businessIncomePerSecond, incomePerSecond } from "./empire.js";
import { FACILITIES, facilityUnlocked, plantShort } from "./facilities.js";
import { HUB_ROUTE } from "./hub.js";
import { readyDots } from "./ready.js";
import { earthBiz, spaceOnScreen } from "./world.js";

// Earth's era for the stats bar: the decade and the name of the furthest
// business Earth owns, as the game names them (never a made-up era title).
export function eraHud(state) {
  let at = 0;
  earthBiz(state).forEach((st, i) => {
    if ((st?.owned || 0) > 0) at = i;
  });
  return { index: at, decade: eraDecadeLabel(at), name: BUSINESSES[at]?.name || "" };
}

// What the world on screen earns per hour while the app is closed: only
// managed rows keep running away, at OFFLINE_RATE (half speed). Earth adds
// its plants' share, as the away replay does; Space has no plants.
export function offlinePerHour(state, now = 0) {
  if (!state || !Array.isArray(state.biz)) return 0;
  const managed = { ...state, biz: state.biz.map((st) => (st && isManaged(st) ? st : { ...(st || {}), owned: 0, running: false })) };
  const perSecond = spaceOnScreen(state) ? businessIncomePerSecond(managed, now) : incomePerSecond(managed, now);
  const out = perSecond * OFFLINE_RATE * 3600;
  return Number.isFinite(out) && out > 0 ? out : 0;
}

// The alert badge (top right): the ready red-dot items, then rooms that are
// short of something. Each item says where tapping the badge goes; the first
// one is the badge's target.
export function alertItems(state, now = Date.now()) {
  if (!state) return [];
  const dots = readyDots(state, now);
  const out = [];
  for (const id of dots.tech || []) out.push({ id: `tech:${id}`, kind: "research-done", to: "/research" });
  for (const id of dots.boost || []) out.push({ id: `boost:${id}`, kind: "upgrade-ready", to: "/boost" });
  for (const id of dots.research || []) out.push({ id: `research:${id}`, kind: "research-ready", to: "/research" });
  for (const id of dots.hq || []) out.push({ id: `hq:${id}`, kind: "part-ready", to: HUB_ROUTE });
  for (const fac of FACILITIES) {
    if (!facilityUnlocked(state, fac.id)) continue;
    let short = null;
    try {
      short = plantShort(state, fac.id);
    } catch {
      short = null;
    }
    if (short) out.push({ id: `short:${fac.id}`, kind: "shortage", to: `/facilities/${fac.id}` });
  }
  return out;
}

// The badge's number: 1-9, then "9+".
export function alertCountLabel(count) {
  const n = Math.max(0, Math.floor(Number(count) || 0));
  if (n === 0) return "";
  return n > 9 ? "9+" : String(n);
}
