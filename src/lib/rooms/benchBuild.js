// The bench room's build board (owner, Dec 17, 2026): which part silhouettes
// show, the test lamp's colour, and the brief "snap" when a part is fitted.
// Display only: it reads benchStock() and benchLimit() and never changes the
// game. Layout and sprites: BENCH_BUILD_BOARD in benchSlots.js.
import { PARTS, benchLimit, benchStock, partOpen, benchJob } from "../facilities.js";
import { BENCH_BUILD_BOARD } from "./benchSlots.js";

export const BUILD_KINDS = ["cpu", "cooler", "ram", "gpu", "storage", "psu"];
// Same holds as the HQ rooms (lib/hqFill.js): a look stays at least this
// long, so the board never flickers.
export const BOARD_STAY_MS = 2000;
// The snap cue: 3 frames, each held this long, then gone.
export const SNAP_FRAME_MS = 170;
export const SNAP_MS = SNAP_FRAME_MS * BENCH_BUILD_BOARD.snapFrames;
// A CPU over this many watts needs a cooler (benchStock: chips at 5 W or
// less run in open air).
const COOLER_WATTS = 5;

const PART_KIND = { cpu: "cpu", cooler: "cooler", ram: "stick", gpu: "video", storage: "drive", psu: "psu" };

function benchParts(kind) {
  return PARTS.filter((p) => p.kind === kind && p.fits?.includes("bench"));
}

// Some bench part of this kind is open in the player's year (and researched).
function kindOpen(state, kind) {
  return benchParts(kind).some((p) => partOpen(state, p));
}

function kindOwned(counts, kind) {
  return benchParts(kind).some((p) => (counts[p.id] || 0) > 0);
}

// The silhouettes to show, in BUILD_KINDS order. Rules (review, Dec 17):
//  cpu      no CPU fitted, and a CPU is open
//  cooler   a CPU over 5 W is fitted with no cooler mounted, on a board that
//           isn't a whole computer (those cool their own CPU)
//  ram      no memory, and the CPU needs memory; with no CPU yet, a board
//           that isn't a whole computer and memory is open
//  gpu      no video card, no video on the board or the CPU, and a card is open
//  storage  no drive, and a drive is open
//  psu      a board that isn't a whole computer, no supply, and a supply is open
export function buildGaps(state) {
  const counts = state?.facilities?.bench || {};
  const b = benchStock(counts, { oc: state?.benchOc !== false });
  const whole = !!b.board?.builtin;
  const out = [];
  if (!b.cpu && kindOpen(state, PART_KIND.cpu)) out.push("cpu");
  if (b.cpu && !b.cooler && (b.cpu.watts || 0) > COOLER_WATTS && !whole) out.push("cooler");
  if (!kindOwned(counts, PART_KIND.ram) && (b.cpu ? (b.needMb || 0) > 0 : !whole && kindOpen(state, PART_KIND.ram))) out.push("ram");
  if (!kindOwned(counts, PART_KIND.gpu) && !b.board?.ownVideo && !b.cpu?.igpu && kindOpen(state, PART_KIND.gpu)) out.push("gpu");
  if (!kindOwned(counts, PART_KIND.storage) && kindOpen(state, PART_KIND.storage)) out.push("storage");
  if (b.board && !whole && !kindOwned(counts, PART_KIND.psu) && kindOpen(state, PART_KIND.psu)) out.push("psu");
  return out;
}

// off: no board; red: it makes nothing; amber: it runs, held back by
// something (benchLimit); green: running full.
export function buildLamp(state) {
  const counts = state?.facilities?.bench || {};
  const opts = { oc: state?.benchOc !== false };
  const b = benchStock(counts, opts);
  if (!b.board) return "off";
  if (!((b.perf || 0) > 0)) return "red";
  return benchLimit(counts, opts) === "Running full" ? "green" : "amber";
}

const keyOf = (v) => `${v.gaps.join("+")}|${v.lamp}|${v.building ? 1 : 0}`;

// The board as shown: { gaps, lamp, building, at, snaps: { kind: startedAt } }.
// Pass the last view (or null) and now. A new look waits until the last one
// has stood BOARD_STAY_MS; a silhouette that goes away starts its snap.
// Returns the same object when nothing changed.
export function nextBuildBoard(state, prev, now) {
  const next = { gaps: buildGaps(state), lamp: buildLamp(state), building: !!benchJob(state) };
  let snaps = prev?.snaps || {};
  const live = Object.entries(snaps).filter(([, t]) => now - t < SNAP_MS);
  if (live.length !== Object.keys(snaps).length) snaps = Object.fromEntries(live);
  if (!prev) return { ...next, at: now, snaps: {} };
  if (keyOf(next) === keyOf(prev) || now - prev.at < BOARD_STAY_MS) {
    return snaps === prev.snaps ? prev : { ...prev, snaps };
  }
  const fitted = prev.gaps.filter((k) => !next.gaps.includes(k));
  if (fitted.length) snaps = { ...snaps, ...Object.fromEntries(fitted.map((k) => [k, now])) };
  return { ...next, at: now, snaps };
}

// Lamp strip frame at room-clock frame `clock` (0 is the lit still): a slow
// blink while the PC is being built, a short heartbeat tick on green, steady
// otherwise. The room clock loops 24 or 120 frames; both are whole turns of
// these 24-frame patterns.
const BLINK = [...Array(12).fill(0), ...Array(12).fill(1)];
const BEAT = [...Array(22).fill(0), 1, 1];
export function lampFrame(view, clock, reduce = false) {
  if (reduce || !view || view.lamp === "off") return 0;
  const seq = view.building ? BLINK : view.lamp === "green" ? BEAT : null;
  if (!seq) return 0;
  return seq[((Math.floor(clock) % seq.length) + seq.length) % seq.length];
}

// Snap frame for a kind at `now`, or -1 when it isn't snapping. Reduced
// motion shows no snap at all.
export function snapFrame(view, kind, now, reduce = false) {
  const t = view?.snaps?.[kind];
  if (reduce || t == null) return -1;
  const f = Math.floor((now - t) / SNAP_FRAME_MS);
  return f >= 0 && f < BENCH_BUILD_BOARD.snapFrames ? f : -1;
}

// Does anything on the board move right now? Only then does the board ask
// the room clock to run.
export function boardMoving(view, now) {
  if (!view) return false;
  if (view.building && view.lamp !== "off") return true;
  if (view.lamp === "green") return true;
  return Object.values(view.snaps || {}).some((t) => now - t < SNAP_MS);
}
