// The Bitbark mine room (Andrew, Dec 3-4, 2026). Cards stand edge-on in
// their frames with the tail end toward the camera, like a real open-air
// rig. The room draws at most two frames, largest first (the milk crates the
// mine starts with count as a 4-card frame); cards fill the oldest type
// first, left to right, bottom tray first, frame A then frame B. Cards past
// the two drawn frames show as a "+N" chip. Tapping a frame opens the rack
// sheet (RackSheet.jsx) built from rackInfo() below.
// Art: scripts/art/mine_rig.py (hand-drawn, no Retro Diffusion). The slot
// lists below must match its SLOT_PREVIEW.
import { PARTS, MINE_CRATE_SLOTS, liveCounts, mineRun, readFacilities } from "../facilities.js";
import { playerYear } from "../eraYear.js";

export const MINE_ROOM_W = 360;
export const MINE_ROOM_H = 200;
export const MINE_FLOOR_Y = 186;
export const MINE_FRAME_X = [14, 190];
export const TAIL_W = 12;
export const TAIL_H = 28;

const row = (n, x0, step, y) => Array.from({ length: n }, (_, i) => [x0 + i * step, y]);

// Frame art and its slots: [left x of the 12 px card, card bottom y], in fill order.
export const MINE_FRAMES = {
  crates: { id: "crates", name: "Milk crates", maker: "BITBARK", w: 96, h: 52, slots: [[8, 28], [26, 28], [48, 28], [66, 28]] },
  "rack-t6": { id: "rack-t6", w: 128, h: 72, slots: row(6, 10, 19, 37) },
  "rack-t8": { id: "rack-t8", w: 156, h: 76, slots: row(8, 8, 17, 43) },
  "rack-t12": { id: "rack-t12", w: 156, h: 112, slots: [...row(6, 11, 22, 89), ...row(6, 11, 22, 47)] },
  "rack-4u8": { id: "rack-4u8", w: 156, h: 64, slots: row(8, 10, 17, 40) },
};

const partIndex = new Map(PARTS.map((p, i) => [p.id, i]));
const byId = Object.fromEntries(PARTS.map((p) => [p.id, p]));
const MINE_CARDS = PARTS.filter((p) => p.kind === "gpu" && p.fits.includes("mine"));

export function mineBase(year) {
  if (year < 2015) return "/rooms/mine/base-2011.png";
  if (year < 2020) return "/rooms/mine/base-2017.png";
  return "/rooms/mine/base-2021.png";
}

function countsOf(state) {
  return liveCounts({ ...state, facilities: readFacilities(state?.facilities) }, "mine");
}

// Every mine card the player has running, one entry per card, oldest card
// type first (by year, then the order the parts list gives).
export function mineSequence(counts) {
  const types = MINE_CARDS.filter((p) => (counts?.[p.id] || 0) > 0)
    .sort((a, b) => a.year - b.year || partIndex.get(a.id) - partIndex.get(b.id));
  const out = [];
  for (const p of types) for (let i = 0; i < counts[p.id]; i++) out.push(p.id);
  return out;
}

// Every frame the mine has, largest first (ties: the newer frame), the
// crates last among equals. [{ id, slots, part }]
export function mineFrames(counts) {
  const frames = [{ id: "crates", slots: MINE_CRATE_SLOTS, year: 0, part: null }];
  for (const p of PARTS) {
    if (p.kind !== "frame" || !p.fits.includes("mine")) continue;
    for (let i = 0; i < (counts?.[p.id] || 0); i++) frames.push({ id: p.id, slots: p.slots, year: p.year, part: p });
  }
  return frames.sort((a, b) => b.slots - a.slots || b.year - a.year);
}

// Which cards sit in which frame. Cards past every slot (an older save) are
// left over and counted in the +N chip.
function assign(counts) {
  const cards = mineSequence(counts);
  const frames = mineFrames(counts);
  let k = 0;
  const filled = frames.map((f) => {
    const mine = cards.slice(k, k + f.slots);
    k += mine.length;
    return { ...f, cards: mine };
  });
  return { frames: filled, cards, leftover: cards.length - k };
}

// What the room draws: base, up to two frames with their cards, the +N count
// and a tap rectangle for each drawn frame (room pixels).
export function mineLayout(state) {
  const counts = countsOf(state);
  const year = playerYear(state);
  const { frames, cards, leftover } = assign(counts);
  const drawn = frames.slice(0, 2).map((f, index) => {
    const art = MINE_FRAMES[f.id];
    const x = MINE_FRAME_X[index];
    const y = MINE_FLOOR_Y - art.h;
    return {
      index,
      label: index === 0 ? "A" : "B",
      id: f.id,
      sprite: `/rooms/mine/frame-${f.id}.png`,
      x,
      y,
      w: art.w,
      h: art.h,
      capacity: f.slots,
      cards: f.cards.map((cardId, i) => ({
        cardId,
        sprite: `/rooms/mine/tail-${cardId}.png`,
        x: x + art.slots[i][0],
        y: y + art.slots[i][1] - TAIL_H,
        w: TAIL_W,
        h: TAIL_H,
      })),
    };
  });
  const shown = drawn.reduce((n, f) => n + f.cards.length, 0);
  return {
    width: MINE_ROOM_W,
    height: MINE_ROOM_H,
    year,
    base: mineBase(year),
    frames: drawn,
    total: cards.length,
    capacity: frames.reduce((n, f) => n + f.slots, 0),
    plusN: cards.length - shown,
    leftover,
  };
}

function frameName(f) {
  if (f.id === "crates") return { name: "Milk crates", maker: "BITBARK" };
  return { name: f.part.name, maker: f.part.maker || "" };
}

// The rack sheet's numbers for drawn frame `index` (0 = A, 1 = B).
// hash = the rack's cards' MH/s x the mine's run speed; efficiency is
// MH/s per kW of the rack's cards.
export function rackInfo(state, index) {
  const counts = countsOf(state);
  const { frames } = assign(counts);
  const f = frames[index];
  if (!f || index > 1) return null;
  const run = mineRun(counts);
  const types = new Map();
  let work = 0;
  let watts = 0;
  for (const id of f.cards) {
    const p = byId[id];
    work += p.work;
    watts += p.watts;
    types.set(id, (types.get(id) || 0) + 1);
  }
  const hash = work * run.speed;
  const pct = Math.round(run.speed * 100);
  const running = f.cards.length === 0 ? "EMPTY" : run.speed <= 0 ? "STOPPED" : run.speed >= 0.999 ? "RUNNING FULL" : `THROTTLED · ${pct}% SPEED`;
  const listOf = (kind) =>
    PARTS.filter((p) => p.kind === kind && p.fits.includes("mine") && (counts[p.id] || 0) > 0).map((p) => ({ id: p.id, name: p.name, n: counts[p.id] }));
  return {
    index,
    label: index === 0 ? "A" : "B",
    frameId: f.id,
    ...frameName(f),
    capacity: f.slots,
    cards: f.cards,
    byType: [...types].map(([id, n]) => ({ id, name: byId[id].name, n })),
    work,
    hash,
    watts,
    efficiency: watts > 0 ? hash / (watts / 1000) : 0,
    speed: run.speed,
    status: running,
    limit: run.limit,
    psus: listOf("power"),
    cooling: listOf("cool"),
  };
}
