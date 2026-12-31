// New HQ room motion (Andrew, Dec 31, 2026): the B1 cat blinks and flicks
// its tail, B1's lit decade lamps dip now and then, the 2F terminal types
// while research runs, 1F embers rise while a batch refines and B2 has a
// turning wall beacon. Every one of them moves with ROOM ANIMATIONS on and
// holds its still (frame 0) with ROOM ANIMATIONS off or the phone's reduce
// motion setting.
import { test, expect } from "@playwright/test";
import { expectClean, open, tipsOff, PREFS_KEY } from "./helpers.js";
import { HISTORY_CARDS } from "../../src/lib/history.js";
import { generationCards } from "../../src/lib/generations.js";
import { archiveSummary } from "../../src/lib/archiveRoom.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { RESEARCH } from "../../src/lib/research.js";

const far = Date.now() + 9e9;
const TECH = RESEARCH.filter((r) => !r.soon).map((r) => r.id);
const save = () => ({
  version: 19, cash: 1e12, lifetime: 1e12, investors: 0, sawPit: true, starterGranted: true, hubSeen: true,
  tutorial: { seen: [], tips: [], tipsOff: true, done: true, skipped: false, replay: false },
  data: 1e6, techDone: TECH,
  biz: BUSINESSES.map((b) => ({ id: b.id, owned: 8, manager: false, running: false, progress: 0 })),
  facilities: { servers: {}, bench: {}, mine: {}, cluster: {} },
  museum: [...HISTORY_CARDS, ...generationCards()].map((c) => c.id),
  supply: { copper: 5000 },
  refineJob: { id: "ofcopper", amount: 100, startedAt: Date.now(), readyAt: far },
  techJob: { id: TECH[0], progressMs: 0, durationMs: 9e9 },
  lastSeen: Date.now(), nextWindfallAt: far, nextDilemmaAt: far, nextBubbleAt: far, nextShortageAt: far,
});
// Everything in the archive seen, so B1 shows all ten lamps and no reader.
const prefs = (s, extra = {}) => {
  const a = archiveSummary(s);
  return { extra: { [PREFS_KEY]: JSON.stringify({ museumViewed: a.foundExhibits, archiveSeen: a.cardCount, ...extra }) } };
};

// Every frame a set of strips shows over `ms`, caught as it changes (a
// MutationObserver in the page, so one-tick flickers aren't missed).
async function framesSeen(page, selector, ms) {
  return page.evaluate(async ([sel, wait]) => {
    const els = [...document.querySelectorAll(sel)];
    const seen = new Set(els.map((e) => e.getAttribute("data-strip-frame")));
    const mo = new MutationObserver((list) => list.forEach((m) => seen.add(m.target.getAttribute("data-strip-frame"))));
    els.forEach((e) => mo.observe(e, { attributes: true, attributeFilter: ["data-strip-frame"] }));
    await new Promise((r) => setTimeout(r, wait));
    mo.disconnect();
    return { count: els.length, frames: [...seen].sort() };
  }, [selector, ms]);
}

const ROOMS = [
  // floor card, room, layers, how long one loop takes at least
  ["progress", "b1", ["cat-motion"], 7200],
  ["progress", "b1", ["lamp-0-flicker", "lamp-1-flicker", "lamp-2-flicker", "lamp-3-flicker", "lamp-4-flicker", "lamp-5-flicker", "lamp-6-flicker", "lamp-7-flicker", "lamp-8-flicker", "lamp-9-flicker"], 7200],
  ["rd", "2f", ["crt"], 6200],
  ["game", "1f", ["embers"], 2000],
  ["storage", "b2", ["wall-beacon"], 1500],
];

const MODES = [
  ["ROOM ANIMATIONS on", {}, null, true],
  ["ROOM ANIMATIONS off", { roomAnim: false }, null, false],
  ["reduce motion", {}, (p) => p.emulateMedia({ reducedMotion: "reduce" }), false],
];

for (const [floor, room, layers, ms] of ROOMS) {
  for (const [mode, extra, prep, moves] of MODES) {
    test(`${room} ${layers.length > 1 ? "lamp flickers" : layers[0]}: ${moves ? "moves" : "holds frame 0"} with ${mode}`, async ({ page }) => {
      test.setTimeout(60_000);
      if (prep) await prep(page);
      const s = save();
      const seen = await open(page, "/rigs", s, prefs(s, extra));
      await tipsOff(page);
      const card = page.locator(`[data-hq-floor='${floor}'] [data-room-layers='${room}']`);
      await card.scrollIntoViewIfNeeded();
      const sel = layers.map((l) => `[data-hq-floor='${floor}'] [data-room-layers='${room}'] [data-room-layer='${l}']`).join(", ");
      await expect(page.locator(sel)).toHaveCount(layers.length);
      const got = await framesSeen(page, sel, ms);
      if (moves) expect(got.frames.length, `${layers[0]}: ${got.frames}`).toBeGreaterThan(1);
      else expect(got.frames).toEqual(["0"]);
      expectClean(seen);
    });
  }
}
