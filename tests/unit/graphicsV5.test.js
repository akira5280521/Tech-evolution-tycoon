// Graphics v5 SotN icons (Grok, approved by Andrew Dec 10, 2026; wired in Dec 11):
// every staged icon in art/staging/graphics-v5-grok/icons is the game's icon
// for that part, byte for byte, and each id is a real bench part.
import test from "node:test";
import assert from "node:assert/strict";
import { readdirSync, readFileSync } from "node:fs";
import { PARTS } from "../../src/lib/facilities.js";

const STAGE = new URL("../../art/staging/graphics-v5-grok/icons/", import.meta.url);
const staged = readdirSync(STAGE).filter((f) => f.endsWith("_v5sotn.png"));

test("all 60 approved Graphics v5 icons are staged", () => {
  assert.equal(staged.length, 60);
});

test("each staged icon is the part's game icon, byte for byte", () => {
  for (const f of staged) {
    const id = f.replace("_v5sotn.png", "");
    const part = PARTS.find((p) => p.id === id);
    assert.ok(part, `${id} is a part`);
    assert.equal(part.icon, `/icons/bench/${id}.png`, id);
    assert.ok(!part.iconSoon, `${id} shows its art, not ICON SOON`);
    const game = readFileSync(new URL(`../../public${part.icon}`, import.meta.url));
    assert.ok(game.equals(readFileSync(new URL(f, STAGE))), `${id}: public icon differs from the approved staged file`);
  }
});
