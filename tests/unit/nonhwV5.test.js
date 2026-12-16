// Non-hardware v5 SotN icons (Grok Batches 12A/12B/12C, approved by Andrew Dec 13, 2026) and the
// two research fixes that shipped with them: the PixelMark stripe bug and the Hollerith year.
import test from "node:test";
import assert from "node:assert/strict";
import { readdirSync, readFileSync, existsSync } from "node:fs";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { FACILITIES } from "../../src/lib/facilities.js";
import { FIRST_RESEARCH_ID, RESEARCH, TECH_OPENS, readTechDone, researchCost, researchIcon, researchItem, researchLock, researchOpenYear, researchRows, researchUnlocks } from "../../src/lib/research.js";
import { techRevealed } from "../../src/lib/techFog.js";
import { MUSEUM_SUPPLIES } from "../../src/lib/museum.js";
import { ICON_FALLBACK } from "../../src/lib/iconFallback.js";
import { pixelMarkCells } from "../../src/lib/pixelMark.js";

const ROOT = new URL("../../", import.meta.url);
const STAGING = new URL("art/staging/", ROOT);
const pub = (p) => new URL("public" + p, ROOT);
const pngSize = (u) => { const b = readFileSync(u); return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) }; };
const map = (b) => Object.entries(JSON.parse(readFileSync(new URL(`nonhw-${b}-v5-grok/icon_id_map.json`, STAGING), "utf8"))).filter(([k]) => !k.startsWith("_"));
const staged = (b, v) => new URL(`nonhw-${b}-v5-grok/${v.file}`, STAGING);
const eraAt = (id) => ({ biz: BUSINESSES.map((b) => ({ owned: b.id === id ? 1 : 0 })) });

test("12A/12B/12C: 95 staged icons, each byte-identical to its public file", () => {
  const rows = [
    ...map("12a").map(([k, v]) => ["12a", k, v, v.target.split(" ")[0]]),
    ...map("12b").map(([k, v]) => ["12b", k, v, v.target]),
    ...map("12c").map(([k, v]) => ["12c", k, v, `public/icons/research/${k}.png`]),
  ];
  assert.deepEqual([rows.filter((r) => r[0] === "12a").length, rows.filter((r) => r[0] === "12b").length, rows.filter((r) => r[0] === "12c").length], [39, 30, 26]);
  for (const [b, k, v, target] of rows) {
    const game = new URL(target, ROOT);
    assert.ok(existsSync(game), `${b} ${k}: ${target}`);
    assert.ok(readFileSync(game).equals(readFileSync(staged(b, v))), `${b} ${k}: ${target} differs from the staged file`);
  }
});

test("12A keeps the five originals, museum-32 stays a 32x32 badge, the 16x16 museum.png is gone", () => {
  const ids = map("12a").map(([k]) => k);
  for (const id of ["timber", "paper", "filament", "tubes", "cpu"]) {
    assert.ok(!ids.includes(id), `${id} is an original Andrew kept`);
    assert.ok(existsSync(pub(`${BUSINESSES.find((b) => b.id === id).icon}`)), `${id} icon still there `);
  }
  assert.deepEqual(pngSize(pub("/icons/facilities/museum-32.png")), { w: 32, h: 32 });
  assert.ok(!existsSync(pub("/icons/facilities/museum.png")));
  for (const f of FACILITIES) if (f.icon) assert.deepEqual(pngSize(pub(f.icon)), { w: 128, h: 128 }, f.id);
});

test("the image placeholder is the v5 anti-static bag PNG", () => {
  assert.equal(ICON_FALLBACK, "/icons/placeholder-era.png");
  assert.deepEqual(pngSize(pub(ICON_FALLBACK)), { w: 128, h: 128 });
  assert.ok(!existsSync(pub("/icons/placeholder-era.svg")));
  assert.match(readFileSync(new URL("src/components/ui/image.jsx", ROOT), "utf8"), /FALLBACK_IMAGE_URL = "\/icons\/placeholder-era\.png"/);
});

test("tech icons: 30 v5 PNGs at their node paths, the SVG drafts are gone", () => {
  const rows = map("12b");
  assert.equal(rows.length, 30);
  for (const [k, v] of rows) {
    assert.equal(v.target, `public/icons/tech/${k}.png`);
    assert.deepEqual(pngSize(new URL(v.target, ROOT)), { w: 128, h: 128 }, k);
  }
  assert.deepEqual(readdirSync(new URL("public/icons/tech/", ROOT)).filter((f) => !f.endsWith(".png")), []);
});

test("no code or test still points at a removed placeholder", () => {
  const gone = ["placeholder-era.svg", "icons/tech/placeholder", "facilities/museum.png"];
  const walk = (dir) => readdirSync(dir, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? walk(new URL(e.name + "/", dir)) : /\.(jsx?|mjs|ts|css|html|json)$/.test(e.name) ? [new URL(e.name, dir)] : []));
  const hits = [];
  for (const top of ["src/", "tests/", "public/"]) for (const f of walk(new URL(top, ROOT))) {
    if (f.pathname.endsWith("nonhwV5.test.js")) continue;
    const text = readFileSync(f, "utf8");
    for (const g of gone) if (text.includes(g)) hits.push(`${f.pathname.split("/").slice(-2).join("/")}: ${g}`);
  }
  assert.deepEqual(hits, []);
});

test("research icons: the 26 rows with no part picture show their v5 icon", () => {
  const ids = map("12c").map(([k]) => k);
  assert.equal(ids.length, 26);
  // The three 1970s supplies are Museum-only exhibits now (Andrew, Nov 29,
  // 2026); they keep the same v5 picture.
  const museumOnly = ["pwr-altair", "pwr-holt", "pwr-trs80"];
  for (const id of ids) {
    if (museumOnly.includes(id)) {
      const ex = MUSEUM_SUPPLIES.find((p) => p.id === id);
      assert.ok(ex && ex.museumOnly, id);
      assert.equal(researchItem(id), null, `${id} is no longer a research row`);
      assert.equal(ex.icon, `/icons/research/${id}.png`);
      assert.deepEqual(pngSize(pub(ex.icon)), { w: 128, h: 128 }, id);
      continue;
    }
    const entry = researchItem(id);
    assert.ok(entry, id);
    assert.equal(researchUnlocks(id).filter((p) => p.icon).length, 0, `${id} opens no pictured part`);
    assert.equal(entry.icon, `/icons/research/${id}.png`);
    assert.deepEqual(researchIcon(entry), { src: entry.icon });
    assert.deepEqual(pngSize(pub(entry.icon)), { w: 128, h: 128 }, id);
  }
  // Every row now has a picture, and a row that opens a part still shows the part first.
  for (const entry of RESEARCH) assert.ok(researchIcon(entry), `${entry.id} has a picture`);
  const withPart = RESEARCH.find((e) => researchUnlocks(e.id)[0]?.icon);
  assert.equal(researchIcon({ ...withPart, icon: "/x.png" }).src, researchUnlocks(withPart.id)[0].icon);
  assert.equal(RESEARCH.filter((e) => e.icon).length, 23);
});

test("PixelMark is the fallback when a row has no picture", () => {
  assert.equal(researchIcon({ id: "zz-none", tab: "cpu", year: 2000 }), null);
  assert.equal(researchIcon(null), null);
  const page = readFileSync(new URL("src/components/game/ResearchPage.jsx", ROOT), "utf8");
  assert.match(page, /\{pic \? \(/);
  assert.match(page, /<PixelMark id=\{entry\.id\} \/>/);
});

test("PixelMark: the same id gives the same mark, with speckle and no stripes", () => {
  const ids = [...RESEARCH.map((e) => e.id), "a", "zz", "cpu-4bit"];
  const seen = new Set();
  for (const id of ids) {
    const a = pixelMarkCells(id);
    assert.deepEqual(a, pixelMarkCells(id), `${id} deterministic`);
    assert.ok(a.length >= 8 && a.length <= 48, `${id}: ${a.length} cells`);
    for (const c of a) assert.ok(c.x >= 1 && c.x <= 14 && c.y >= 1 && c.y <= 14, `${id} inside the frame`);
    const cols = new Map();
    for (const c of a) cols.set(c.x, (cols.get(c.x) || 0) + 1);
    assert.ok(cols.size >= 6, `${id}: only ${cols.size} lit columns (stripes)`);
    assert.ok(Math.max(...cols.values()) <= Math.ceil(a.length * 0.35), `${id}: one column holds too many cells`);
    assert.ok(new Set(a.map((c) => c.y)).size >= 6, `${id}: lit rows`);
    seen.add(JSON.stringify(a.map((c) => [c.x, c.y])));
  }
  assert.ok(seen.size >= ids.length - 2, "marks differ between ids");
});

test("Hollerith tabulator: shown as 1890, still the first project from era 1", () => {
  const h = researchItem("tab-hollerith");
  assert.equal(FIRST_RESEARCH_ID, "tab-hollerith");
  assert.equal(h.year, 1890);
  assert.equal(h.openYear, 1);
  assert.equal(researchOpenYear(h), 1);
  assert.ok(h.year >= 1000, "ResearchPage shows month and year");
  assert.ok(!/^\d{4}:/.test(h.spec), "the spec no longer repeats the year");
  assert.equal(researchCost(h), 1);
  assert.equal(TECH_OPENS, 1);
  const first = eraAt(BUSINESSES[0].id);
  assert.equal(researchLock(first, h), null);
  assert.equal(techRevealed(first, h), true);
  assert.equal(researchRows("storage")[0].id, "tab-hollerith");
  // Every other row opens in its own year.
  for (const e of RESEARCH) if (e.id !== "tab-hollerith") assert.equal(researchOpenYear(e), e.year, e.id);
  // Saves store research by id only, so an old save keeps it done.
  assert.deepEqual(readTechDone(["tab-hollerith", "srv-mark1"]), ["tab-hollerith", "srv-mark1"]);
});
