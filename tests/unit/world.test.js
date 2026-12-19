// Space Age Stage 1 (owner, Dec 18, 2026): run code reads the ladder through
// ladderOf(state). With one world it is the Earth ladder itself, so nothing a
// player sees changes.
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { ladderOf } from "../../src/lib/world.js";
import { effectiveCycleMs, managerPrice, masteryNeed, speedNeed, upgradeOffer } from "../../src/lib/empire.js";

test("ladderOf is the Earth ladder, the same array, unless Space is on screen", () => {
  for (const s of [undefined, null, {}, { activeWorld: "earth" }, { activeWorld: "mars" }, { biz: [] }]) assert.equal(ladderOf(s), BUSINESSES);
  // Stage 2 (Dec 19, 2026): the Space world reads its own ladder (worlds.test.js).
  assert.notEqual(ladderOf({ activeWorld: "space" }), BUSINESSES);
});

test("the index helpers read the same rows with or without a state", () => {
  const s = { biz: BUSINESSES.map(() => ({ owned: 0 })), upgrades: {} };
  BUSINESSES.forEach((cfg, i) => {
    assert.equal(speedNeed(i, s), speedNeed(i));
    assert.equal(masteryNeed(i, s), masteryNeed(i));
    assert.deepEqual(upgradeOffer(i, s), upgradeOffer(i));
    assert.equal(managerPrice(s, i), cfg.managerCost);
    assert.equal(effectiveCycleMs(ladderOf(s)[i], s), effectiveCycleMs(cfg, s));
  });
});

test("run code reads the ladder through ladderOf, not BUSINESSES", () => {
  const src = (p) => fs.readFileSync(new URL(`../../src/${p}`, import.meta.url), "utf8");
  const body = (text, name) => {
    const at = text.search(new RegExp(`(export )?function ${name}\\(`));
    assert.ok(at >= 0, name);
    const next = text.slice(at + 1).search(/\n(export )?function /);
    return text.slice(at, next < 0 ? undefined : at + 1 + next);
  };
  const empire = src("lib/empire.js");
  for (const fn of ["speedNeed", "masteryNeed", "upgradeOffer", "isMastered", "masteredCount", "effectiveCycleMs", "creditCycles", "replayAway", "notePurchase", "applyUpgradeFlag", "buyUpgrade", "managerPrice", "autoBuyUpgrade"]) {
    assert.doesNotMatch(body(empire, fn), /BUSINESSES/, `empire.js ${fn}`);
  }
  const play = src("lib/playState.js");
  for (const fn of ["buyBusiness", "hireManager", "runBusiness", "runAll"]) {
    if (play.search(new RegExp(`function ${fn}\\(`)) >= 0) assert.doesNotMatch(body(play, fn), /BUSINESSES/, `playState.js ${fn}`);
  }
  assert.doesNotMatch(src("components/game/GameScreen.jsx"), /BUSINESSES\.map\(/, "Game rows");
});
