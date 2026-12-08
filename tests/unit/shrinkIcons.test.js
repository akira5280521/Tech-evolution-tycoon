// Shrink-icons exactness and native pixel sizes.
// An opaque 128-native icon must not be saved at 16; a non-exact image
// must stay as it is. Filament Forge is the canary for the PR #160 bug.
import { test } from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const root = fileURLToPath(new URL("../..", import.meta.url));

const pngSize = (p) => {
  const buf = readFileSync(p);
  return { w: buf.readUInt32BE(16), h: buf.readUInt32BE(20) };
};

test("shrink_icons exactness: opaque 128-native stays 128; non-exact is left alone", () => {
  const r = spawnSync("python3", ["tests/unit/shrink_icons_test.py"], { cwd: root, encoding: "utf8" });
  assert.equal(r.status, 0, `${r.stdout}\n${r.stderr}`);
});

test("part icons stay at their native pixel size (Filament Forge is 128)", () => {
  assert.deepEqual(pngSize(join(root, "public/icons/filament.png")), { w: 128, h: 128 });
  // c-286 was the one 64 px bench icon until batch 3b redrew it at 128 (Dec 8, 2026).
  assert.deepEqual(pngSize(join(root, "public/icons/bench/c-286.png")), { w: 128, h: 128 });
  assert.deepEqual(pngSize(join(root, "public/icons/facilities/museum.png")), { w: 16, h: 16 });
  assert.deepEqual(pngSize(join(root, "public/icons/facilities/museum-32.png")), { w: 32, h: 32 });
  // Straight-on Cray-1 and X-MP part icons, approved Dec 4, 2026 and drawn at 128.
  assert.deepEqual(pngSize(join(root, "public/icons/parts/cray1.png")), { w: 128, h: 128 });
  assert.deepEqual(pngSize(join(root, "public/icons/parts/xmp.png")), { w: 128, h: 128 });
});

test("no exact nearest-neighbour enlargement is stored above its native size", () => {
  const r = spawnSync("python3", ["scripts/art/shrink_icons.py", "--check"], { cwd: root, encoding: "utf8" });
  assert.equal(r.status, 0, r.stderr);
  assert.match(r.stderr, /would shrink 0\b/, r.stdout + r.stderr);
  // Icons larger than 128 are allowed only when they are not an exact
  // enlargement (shrink_icons leaves those alone). Count them so a new
  // oversized exact copy still fails the --check above.
  const over = [];
  const walk = (dir) => {
    for (const e of readdirSync(dir, { withFileTypes: true })) {
      const p = join(dir, e.name);
      if (e.isDirectory()) walk(p);
      else if (e.name.endsWith(".png") && pngSize(p).w > 128) over.push(p.split("/public")[1]);
    }
  };
  walk(join(root, "public/icons"));
  assert.ok(over.length <= 16, `unexpected oversized icons: ${over.join(", ")}`);
});
