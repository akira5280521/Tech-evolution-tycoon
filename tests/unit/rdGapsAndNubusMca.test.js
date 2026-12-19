// Server R&D gap fills, Home PC R&D gap fills, and follow-up NuBus/MCA sound & storage cards.
import { test } from "node:test";
import assert from "node:assert/strict";
import { existsSync } from "node:fs";
import { BENCH_PARTS } from "../../src/lib/benchParts.js";
import { PARTS, fitPart } from "../../src/lib/facilities.js";
import { ERA_RESEARCH } from "../../src/lib/gameConfig.js";
import { RESEARCH, researchPrereqs, researchSection } from "../../src/lib/research.js";
import { RELEASE_MONTH } from "../../src/lib/releaseMonths.js";

const part = (id) => PARTS.find((p) => p.id === id);
const fit = (counts, id) => fitPart(counts, "bench", id);
const key = (e) => e.year * 12 + (e.month || 1) - 1;

const NUBUS_MCA_NEW = ["x-mcascsi", "s-sbmcv", "x-quickscsi", "s-audiomedia"];
const HOME_GAPS = ["r-sa800", "r-88dcdd", "p-ps2-80", "p-atx235", "h-486fan", "h-cnps9500", "n-3c503"];
const SERVER_GAPS = [
  "sm-cray1mem", "sm-cray2mem", "sm-ddrrdimm", "sm-ddr2rdimm", "sm-ddr3lrdimm", "sm-ddr4rdimm", "sm-optanepmem",
  "disk1301", "disk2314", "disk3340", "disk3350", "ra81", "lto3",
  "tcm3081", "aisle92", "psu550", "l-10gbe",
];
const ALL_NEW = [...NUBUS_MCA_NEW, ...HOME_GAPS, ...SERVER_GAPS];

test("follow-up NuBus sound/storage cards fit Mac II only, and MCA sound/storage cards fit PS/2 Model 50 only", () => {
  const mac2 = { "b-mac2": 1, "c-68020": 1 };
  const ps2 = { "b-ps2m50": 1, "c-286": 1 };
  const macplus = { "b-macplus": 1, "c-68000": 1 };
  const altair = { "b-altair": 1, "c-8080": 1 };

  for (const id of ["x-quickscsi", "s-audiomedia"]) {
    assert.equal(part(id).bus, "nubus", id);
    assert.equal(fit(mac2, id).reason, undefined, id + " fits Mac II");
    for (const [name, c] of [["PS/2", ps2], ["Mac Plus", macplus], ["Altair", altair]]) {
      assert.match(fit(c, id).reason, /NuBus/, id + " rejected in " + name);
    }
  }
  for (const id of ["x-mcascsi", "s-sbmcv"]) {
    assert.equal(part(id).bus, "mca", id);
    assert.equal(fit(ps2, id).reason, undefined, id + " fits PS/2 Model 50");
    for (const [name, c] of [["Mac II", mac2], ["Mac Plus", macplus], ["Altair", altair]]) {
      assert.match(fit(c, id).reason, /Micro Channel/, id + " rejected in " + name);
    }
  }
});

test("every new Server/Home R&D gap part and NuBus/MCA card has valid R&D, month, prereq order, icon on disk, and parody naming", () => {
  const realMakers = /\b(IBM|Apple|Creative|Digidesign|3Com|Shugart|MITS|Zalman|Cisco|Intel|Cray|DEC|Seagate|PLI)\b/;
  for (const id of ALL_NEW) {
    const p = part(id);
    assert.ok(p, id + " exists in PARTS");
    const e = RESEARCH.find((x) => x.id === p.research);
    assert.ok(e, id + " has RESEARCH row " + p.research);
    assert.equal(e.year, p.year, id + ": research year matches part year");
    assert.ok(Number.isInteger(RELEASE_MONTH[p.research]) && RELEASE_MONTH[p.research] >= 1 && RELEASE_MONTH[p.research] <= 12, id + ": valid release month");
    assert.equal(e.month, RELEASE_MONTH[p.research], id + ": research month matches RELEASE_MONTH");
    assert.ok(existsSync(new URL("../../public" + p.icon, import.meta.url)), id + ": icon file exists on disk (" + p.icon + ")");
    assert.doesNotMatch(p.name + " " + p.spec, realMakers, id + ": no real company name");
    for (const pid of researchPrereqs(e)) {
      const pre = RESEARCH.find((x) => x.id === pid);
      assert.ok(pre && key(pre) <= key(e), e.id + " prereq " + pid + " is not earlier");
    }
  }
  for (const id of SERVER_GAPS) {
    const e = RESEARCH.find((x) => x.id === part(id).research);
    assert.equal(researchSection(e, "servers"), true, id + " is in servers R&D section");
  }
  for (const id of [...HOME_GAPS, ...NUBUS_MCA_NEW]) {
    const e = RESEARCH.find((x) => x.id === part(id).research);
    assert.equal(researchSection(e, "home"), true, id + " is in home R&D section");
  }
  // Confirm NuBus/MCA SCSI add-in cards live on the storage R&D tab
  assert.equal(RESEARCH.find((x) => x.id === "add-mcascsi").tab, "storage");
  assert.equal(RESEARCH.find((x) => x.id === "add-quickscsi").tab, "storage");
  // Confirm bench add-ins stay present in BENCH_PARTS
  for (const id of NUBUS_MCA_NEW) assert.ok(BENCH_PARTS.some((x) => x.id === id), id + " in BENCH_PARTS");
});

test("new R&D gap rows do not alter any era-gate critical-path prerequisite chain (keeps pace sim balanced)", () => {
  const byId = Object.fromEntries(RESEARCH.map((r) => [r.id, r]));
  const newIds = new Set(ALL_NEW.map((id) => part(id).research));
  const chain = (id, seen = new Set()) => {
    if (!id || seen.has(id) || !byId[id]) return seen;
    seen.add(id);
    for (const p of researchPrereqs(byId[id])) chain(p, seen);
    return seen;
  };
  for (const [era, proj] of Object.entries(ERA_RESEARCH)) {
    const c = chain(proj.id);
    for (const nid of newIds) {
      assert.ok(!c.has(nid), "new R&D row " + nid + " must not enter era-gate chain for " + era);
    }
  }
});
