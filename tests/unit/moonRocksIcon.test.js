// Moon Rocks icon (Space Age Stage 4, Dec 20, 2026): the approved Option A
// file (moonrocks_optionA_cluster.png), copied byte-for-byte and locked.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { MOON_ROCKS_ICON } from "../../src/lib/moonRocks.js";

const APPROVED_SHA256 = "7959ebc33da981b078a45e23d898080c9de844e4334d02b1b2b182b7a1ef1ae0";
const root = (p) => new URL(`../../${p}`, import.meta.url);

test("the Moon Rocks icon is the approved Option A file at its native 128 x 128", () => {
  assert.equal(MOON_ROCKS_ICON, "/icons/moonrocks.png");
  const b = readFileSync(root(`public${MOON_ROCKS_ICON}`));
  assert.equal(createHash("sha256").update(b).digest("hex"), APPROVED_SHA256);
  assert.deepEqual([b.readUInt32BE(16), b.readUInt32BE(20)], [128, 128]);
});

test("it is on the locked icon list", () => {
  const locked = readFileSync(root("scripts/art/v5_locked_icons.txt"), "utf8").split("\n").map((l) => l.trim());
  assert.ok(locked.includes("public/icons/moonrocks.png"));
});
