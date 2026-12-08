// Dec 8, 2026 (owner): seven display names existed twice, once as a PC build
// bench part and once as a facility (mine / cluster / research servers) part.
// The bench names stay; the facility twins carry a short role tag. Also:
// the real AMD chip line is spelled EPYC in the audit data, and the
// Microsquish WiseMouse Optical is a 2000 mouse.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { PARTS } from "../../src/lib/facilities.js";
import { PERIPHERALS } from "../../src/lib/museum.js";

const all = [...PARTS, ...PERIPHERALS];
const byId = (id) => all.find((p) => p.id === id);

test("no two parts (bench, facility, museum) share a display name", () => {
  const seen = new Map();
  for (const p of all) {
    const key = String(p.name).trim().toLowerCase();
    (seen.get(key) || seen.set(key, []).get(key)).push(p.id);
  }
  const dups = [...seen.values()].filter((ids) => ids.length > 1);
  assert.deepEqual(dups, [], `shared display names: ${dups.map((ids) => ids.join(" + ")).join("; ")}`);
});

test("the seven facility twins carry a role tag; the bench twins keep their names", () => {
  const pairs = [
    ["v-5870", "Artix 5870", "artix5870", "Artix 5870 mining card"],
    ["v-7970", "Alder 7970", "alder7970", "Alder 7970 mining card"],
    ["v-1080", "Raster 1080", "raster1080", "Raster 1080 compute card"],
    ["v-4090", "Raster 4090", "raster4090", "Raster 4090 compute card"],
    ["m-ddr3a", "2 GB DDR3-1333", "ddr3_2", "2 GB DDR3-1333 mining stick"],
    ["p-at150", "192 W AT supply", "psuAT", "192 W AT plant supply"],
    ["br-nvlink", "Raster Link bridge", "l-nvlink", "Raster Link cluster bridge"],
  ];
  for (const [benchId, benchName, facId, facName] of pairs) {
    assert.equal(byId(benchId)?.name, benchName, benchId);
    assert.equal(byId(facId)?.name, facName, facId);
  }
  // Ids never change, so saves keep working.
  for (const id of ["artix5870", "alder7970", "raster1080", "raster4090", "ddr3_2", "psuAT", "l-nvlink"]) assert.ok(byId(id), id);
});

test("the real AMD chip line is not misspelled Epic anywhere players or docs read", () => {
  for (const f of ["src/lib/facilities.js", "src/lib/research.js", "src/lib/howto.js", "docs/closed-testing-names.md", "docs/roadmap.md"]) {
    const text = readFileSync(new URL(`../../${f}`, import.meta.url), "utf8");
    assert.doesNotMatch(text, /AMD Epic\b/, f);
  }
});

test("Microsquish WiseMouse Optical is a 2000 mouse", () => {
  const m = byId("ms-optical");
  assert.equal(m.year, 2000);
  assert.match(m.spec, /^2000:/);
});
