// P2 batch (approved by Andrew Dec 14, 2026): 3 refined material icons and 31
// badge emblems copied byte-for-byte from the approved scratch, v5-locked, and
// wired; 22 Museum badges reuse an exhibit or tech icon as-is.
import { test } from "node:test";
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { existsSync, readFileSync } from "node:fs";
import { badgeList } from "../../src/lib/empire.js";
import { BADGE_ART_IDS, BADGE_ICONS, MUSEUM_BADGE_ICONS } from "../../src/lib/badgeIcons.js";
import { BUSINESSES, REFINED } from "../../src/lib/gameConfig.js";
import { materialIcon } from "../../src/lib/warehouse.js";

const ROOT = new URL("../../", import.meta.url);
const file = (p) => new URL(p, ROOT);
const pub = (icon) => file("public" + icon);
const SHA = readFileSync(file("art/staging/p2-refined-badges-v5/sha256.txt"), "utf8").trim().split("\n").map((l) => l.split(/\s+/));
const LOCK = readFileSync(file("scripts/art/v5_locked_icons.txt"), "utf8").split("\n").filter((l) => l && !l.startsWith("#"));
const size = (p) => { const b = readFileSync(p); return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) }; };

test("all 34 P2 icons are byte-identical to the approved files", () => {
  assert.equal(SHA.length, 34);
  for (const [hash, path] of SHA) {
    assert.ok(existsSync(file(path)), path);
    assert.equal(createHash("sha256").update(readFileSync(file(path))).digest("hex"), hash, path);
    assert.deepEqual(size(file(path)), { w: 128, h: 128 }, path);
  }
});

// 923 since Dec 20, 2026: + the 9 Space row icons (Space Age C2), the Moon Rocks icon (Stage 4)
// and the 9 #268/#271 v5 icons (b-scp200b, NuBus/MCA cards).
// 930 since Dec 21, 2026: + the 7 Home PC R&D gap-part icons (PR #286).
// 947 since Dec 23, 2026: + the 17 Server R&D icons (PR #309).
test("the v5 lock list holds 947 icons, no repeats, all on disk, the 34 P2 icons included", () => {
  assert.equal(LOCK.length, 947);
  assert.equal(new Set(LOCK).size, LOCK.length);
  for (const p of LOCK) assert.ok(existsSync(file(p)), p);
  for (const [, path] of SHA) assert.ok(LOCK.includes(path), path + " locked");
});

test("every badge has a picture that exists", () => {
  const list = badgeList({});
  assert.equal(list.length, 136);
  for (const b of list) {
    assert.ok(b.icon, b.id + " has no picture");
    assert.ok(existsSync(pub(b.icon)), b.id + " " + b.icon);
  }
});

test("31 badges use their own P2 emblem; 22 Museum badges reuse a locked icon as-is", () => {
  const ids = new Set(badgeList({}).map((b) => b.id));
  assert.equal(BADGE_ART_IDS.length, 31);
  assert.equal(Object.keys(MUSEUM_BADGE_ICONS).length, 22);
  for (const id of BADGE_ART_IDS) {
    assert.ok(ids.has(id), id);
    assert.equal(BADGE_ICONS[id], "/icons/badges/" + id + ".png");
  }
  for (const [id, icon] of Object.entries(MUSEUM_BADGE_ICONS)) {
    assert.ok(ids.has(id), id);
    assert.ok(LOCK.includes("public" + icon), icon + " locked");
  }
  const byId = Object.fromEntries(badgeList({}).map((b) => [b.id, b.icon]));
  for (const id of ids) {
    if (id.startsWith("room-") || id === "moore-all") assert.ok(byId[id] === MUSEUM_BADGE_ICONS[id] || byId[id] === BADGE_ICONS[id], id);
  }
  // era and mastery badges keep their era icon
  for (const cfg of BUSINESSES) {
    assert.equal(byId["era-" + cfg.id], cfg.icon);
    assert.equal(byId["master-" + cfg.id], cfg.icon);
  }
});

test("the refined grades have their own icons; raw materials keep their maker's icon", () => {
  for (const key of Object.keys(REFINED)) {
    assert.equal(REFINED[key].icon, "/icons/" + key + ".png");
    assert.ok(existsSync(pub(REFINED[key].icon)), key);
    assert.equal(materialIcon(key), REFINED[key].icon);
  }
  const maker = BUSINESSES.find((cfg) => cfg.makes?.silicon);
  assert.equal(materialIcon("silicon"), maker.icon);
});

test("the badge and warehouse pictures fall back to placeholder-era.png", () => {
  for (const p of ["src/components/game/BadgesPage.jsx", "src/components/game/WarehousePage.jsx"]) {
    const src = readFileSync(file(p), "utf8");
    assert.match(src, /import \{ onIconError \} from "@\/lib\/iconFallback"/, p);
    assert.match(src, /onError=\{onIconError\}/, p);
  }
});
