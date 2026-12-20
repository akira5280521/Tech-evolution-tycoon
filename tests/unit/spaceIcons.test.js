// Space Age Stage 3 C2 (Dec 20, 2026): the 9 Space row icons, approved as-is by
// Andrew on Dec 17, 2026, copied byte-for-byte from art/staging/space-v5-grok/
// and locked against art scripts (scripts/art/v5_locked_icons.txt).
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, existsSync } from "node:fs";
import { createHash } from "node:crypto";
import { SPACE_BUSINESSES } from "../../src/lib/worldSpace.js";

const root = (p) => new URL(`../../${p}`, import.meta.url);
const sha = (p) => createHash("sha256").update(readFileSync(root(p))).digest("hex");
const size = (p) => {
  const b = readFileSync(root(p));
  return [b.readUInt32BE(16), b.readUInt32BE(20)];
};
const IDS = ["rockets", "satellites", "landers", "shuttles", "stations", "boosters", "orbitaldc", "asteroids", "dyson"];

test("every Space row points at its own icon in public/icons/space/", () => {
  assert.deepEqual(SPACE_BUSINESSES.map((b) => b.id), IDS);
  for (const b of SPACE_BUSINESSES) {
    assert.equal(b.icon, `/icons/space/${b.id}.png`);
    assert.ok(existsSync(root(`public${b.icon}`)), b.id);
  }
});

test("each icon is the approved staged file, byte for byte, at its native 128 x 128", () => {
  const seen = new Set();
  for (const id of IDS) {
    const live = `public/icons/space/${id}.png`;
    assert.equal(sha(live), sha(`art/staging/space-v5-grok/icons_v5/${id}.png`), id);
    assert.deepEqual(size(live), [128, 128], id);
    assert.ok(!seen.has(sha(live)), `${id} is not a copy of another icon`);
    seen.add(sha(live));
  }
});

test("all 9 are on the locked icon list", () => {
  const locked = new Set(readFileSync(root("scripts/art/v5_locked_icons.txt"), "utf8").split("\n").map((l) => l.trim()));
  for (const id of IDS) assert.ok(locked.has(`public/icons/space/${id}.png`), id);
});
