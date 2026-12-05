// Dec 4, 2026 (GD-51): the coolant unit and the board-only memory parts have their own icons,
// and the BladeCenter keeps its real 14-bay count.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, existsSync } from "node:fs";
import { createHash } from "node:crypto";
import { BENCH_STICKS } from "../../src/lib/benchParts.js";
import { PARTS } from "../../src/lib/facilities.js";
import { RESEARCH } from "../../src/lib/research.js";

const pub = (p) => new URL(`../../public${p}`, import.meta.url);
const size = (p) => { const b = readFileSync(pub(p)); return [b.readUInt32BE(16), b.readUInt32BE(20)]; };
const sum = (p) => createHash("sha1").update(readFileSync(pub(p))).digest("hex");

test("board-only memory parts each have their own 128 px icon", () => {
  const own = BENCH_STICKS.filter((s) => s.only);
  assert.equal(own.length, 9, "four Deskpro 386, two A310 and three A1200 memory parts");
  const seen = new Map();
  for (const s of own) {
    assert.equal(s.icon, `/icons/bench/${s.id}.png`, `${s.id} uses its own icon`);
    assert.ok(existsSync(pub(s.icon)), `${s.id} icon file exists`);
    assert.deepEqual(size(s.icon), [128, 128], `${s.id} is native 128`);
    const h = sum(s.icon);
    assert.ok(!seen.has(h), `${s.id} is not a copy of ${seen.get(h)}`);
    seen.set(h, s.id);
  }
  assert.notEqual([...seen.keys()][0], sum("/icons/bench/m-41256.png"), "none is the old 41256 chip bank");
});

test("the coolant distribution unit has its own icon, not the chilled-water loop's", () => {
  const cdu = PARTS.find((p) => p.id === "cdu");
  const loop = PARTS.find((p) => p.id === "chiller");
  assert.equal(cdu.icon, "/icons/parts/cdu.png");
  assert.ok(existsSync(pub(cdu.icon)));
  assert.deepEqual(size(cdu.icon), [128, 128]);
  assert.notEqual(sum(cdu.icon), sum(loop.icon));
});

test("the 2002 BladeCenter chassis holds fourteen blades, as the real 8677 does", () => {
  const bc = PARTS.find((p) => p.id === "bladecenter");
  assert.equal(bc.year, 2002);
  assert.match(bc.spec, /fourteen blades/);
  assert.match(RESEARCH.find((r) => r.id === "srv-bladecenter").spec, /Fourteen blades/);
  assert.ok(existsSync(pub(bc.icon)));
});
