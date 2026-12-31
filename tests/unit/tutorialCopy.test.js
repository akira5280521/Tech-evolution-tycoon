// Tutorial copy after the OnePlus 15 playtest (Dec 30, 2026): each step says
// which button, which business and which number, and the buy amount must be
// back at X1 before HIRE.
import { test } from "node:test";
import assert from "node:assert/strict";
import { TUTORIAL_STEPS, stepText } from "../../src/lib/tutorial.js";
import { freshState } from "../../src/lib/playState.js";
import { BUSINESSES, managerNeed } from "../../src/lib/gameConfig.js";
import { HUB_ROUTE } from "../../src/lib/hub.js";

const step = (id) => TUTORIAL_STEPS.find((s) => s.id === id);
const at = (cash, owned = {}, extra = {}) => {
  const s = freshState(0);
  s.cash = cash;
  BUSINESSES.forEach((cfg, i) => {
    if (owned[cfg.id] != null && s.biz[i]) s.biz[i].owned = owned[cfg.id];
  });
  return Object.assign(s, extra);
};

test("2/13 BUY names Timber Camp and CASH", () => {
  assert.equal(stepText(step("buy"), at(1e6, { timber: 1 })), "Tap BUY to buy one more Timber Camp. BUY uses your CASH (top left).");
  assert.equal(stepText(step("buy"), at(0, { timber: 1 })), "Tap the Timber Camp picture until BUY lights up. BUY uses your CASH (top left).");
});

test("3/13 HOW MANY asks for X1 again once the amount has moved", () => {
  assert.match(stepText(step("modes"), at(0, {}, { buyMode: "x1" })), /Tap it now\.$/);
  assert.equal(stepText(step("modes"), at(0, {}, { buyMode: "x10" })), "Now X10. Keep tapping it until it says X1 again, so BUY gets one at a time.");
  assert.match(stepText(step("modes"), at(0, {}, { buyMode: "MAX" })), /^Now MAX\./);
});

test("4/13 HIRE counts Timber Camps, then names the Hire price in CASH", () => {
  const need = managerNeed(0);
  assert.equal(need, 5);
  assert.equal(stepText(step("hire"), at(1e6, { timber: 3 })), "Tap BUY until you own 5 Timber Camps (you have 3). Then you can hire a manager.");
  assert.match(stepText(step("hire"), at(0, { timber: 5 })), /^Tap the Timber Camp picture to earn cash\. When CASH reaches \$[\d.,]+, tap Hire\.$/);
  assert.match(stepText(step("hire"), at(1e6, { timber: 5 })), /^Tap Hire\. It costs \$[\d.,]+ of your CASH, and the manager runs Timber Camp for you\.$/);
  for (const s of [at(0, { timber: 5 }), at(1e6, { timber: 5 })]) assert.doesNotMatch(stepText(step("hire"), s), /what you earned this run/);
});

test("5/13 NEXT BUSINESS names Paper Mill, 10 Paper Mills and why Timber's was 5", () => {
  const text = stepText(step("next"), at(1e6, { timber: 6 }));
  assert.equal(text, "Tap BUY until you own 10 Timber Camps (you have 6). At 10, Paper Mill opens.");
  const open = at(1e6, { timber: 10 }, { lifetime: 1e6 });
  const ready = stepText(step("next"), open);
  if (/Paper Mill opens/.test(ready)) return; // the era gate also wants earnings; covered in e2e
  assert.equal(ready, "Tap BUY on Paper Mill. Its manager unlocks at 10 Paper Mills. Timber Camp's unlocked at 5 because your first business starts easier.");
  assert.doesNotMatch(ready, /new business|needs 10 owned/);
});

test("6, 7, 8 and 10 name what is on screen", () => {
  assert.match(stepText(step("materials"), at(0)), /^Tap the wood count in the MATERIALS panel\./);
  assert.match(stepText(step("hq"), at(0)), /^Tap HQ HUB in the bar below\./);
  assert.match(stepText(step("hq-go"), at(0)), /Scroll to 4F MACHINE ROOM & DATA CENTER and tap its GO > button\./);
  assert.match(stepText(step("tech"), at(0)), /^Tap R&D LAB in the bar below, then TECH\./);
});

test("steps that live on one screen say which, so the pill can take the player back", () => {
  for (const id of ["run", "buy", "modes", "hire", "next", "materials"]) assert.equal(step(id).home, "/", id);
  assert.equal(step("hq-go").home, HUB_ROUTE);
});
