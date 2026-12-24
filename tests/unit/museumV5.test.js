// Museum completion (Dec 13, 2026): the last 3 Museum boards get their v5 SotN art, kb-magic and
// kb-modelm are polished, and the old ICON SOON tile scaffolding is gone from src.
import test from "node:test";
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { existsSync, readFileSync, readdirSync } from "node:fs";
import { PARTS } from "../../src/lib/facilities.js";
import { MUSEUM_BOARDS, PERIPHERALS, allExhibits } from "../../src/lib/museum.js";
import * as benchParts from "../../src/lib/benchParts.js";

const ROOT = new URL("../../", import.meta.url);
const sha = (p) => createHash("sha256").update(readFileSync(new URL(p, ROOT))).digest("hex");

const FIVE = {
  "public/icons/bench/b-ss1.png": "29e0a7d0a1fa3c142dbaa98fd27bd0e4029509b9ec349d0e2aeac51728372530",
  "public/icons/bench/b-indigo2.png": "da065afe449acb2c584710e62b766133f1c54725c615abb85e7932dfdf998456",
  "public/icons/bench/b-indy.png": "3922b38ccdf6319e76e114551635afa54e3e9eadb2c4348487f00664fec8d404",
  "public/icons/museum/kb-magic.png": "09f1647d51fdbba77dc57eea774aedf2de4dfd71d62b163a5f7f516b03e70030",
  "public/icons/museum/kb-modelm.png": "7b2100a146ad0eb7046c17cba8692ff5fec2020c977addae507ac2b1c1aa5319",
};

test("the 5 Museum PNGs are the approved bytes (SHA-256)", () => {
  for (const [p, want] of Object.entries(FIVE)) assert.equal(sha(p), want, p);
});

test("the 3 Museum boards point at their v5 files and every exhibit has its picture", () => {
  assert.deepEqual(MUSEUM_BOARDS.map((p) => p.id), ["b-ss1", "b-indigo2", "b-indy"]);
  for (const p of MUSEUM_BOARDS) {
    assert.equal(p.icon, `/icons/bench/${p.id}.png`);
    assert.ok(!p.iconSoon, p.id);
    assert.equal(sha(`public${p.icon}`), FIVE[`public${p.icon}`], p.id);
  }
  assert.ok(PERIPHERALS.some((p) => p.id === "kb-magic" && p.icon === "/icons/museum/kb-magic.png"));
  assert.ok(PERIPHERALS.some((p) => p.id === "kb-modelm" && p.icon === "/icons/museum/kb-modelm.png"));
  for (const p of [...allExhibits(), ...PARTS]) {
    assert.ok(!p.iconSoon, `${p.id} is ICON SOON`);
    if (!p.soon) assert.ok(existsSync(new URL(`public${p.icon}`, ROOT)), `${p.id}: ${p.icon}`);
  }
  assert.equal(benchParts.ICON_QUEUE, undefined);
  assert.equal(benchParts.ZAFFRE_ICON_QUEUE, undefined);
});

test("the ICON SOON scaffolding is gone from src, and the orphan tile file with it", () => {
  assert.ok(!existsSync(new URL("public/icons/bench/icon-soon.png", ROOT)));
  const hits = [];
  const walk = (dir) => readdirSync(dir, { withFileTypes: true }).forEach((e) => {
    const u = new URL(e.name + (e.isDirectory() ? "/" : ""), dir);
    if (e.isDirectory()) return walk(u);
    if (!/\.jsx?$/.test(e.name)) return;
    readFileSync(u, "utf8").split("\n").forEach((line, i) => {
      if (/iconSoon|icon-soon|ICON SOON|ICON_QUEUE|data-icon-soon/.test(line)) hits.push(`${u.pathname.split("/src/")[1]}:${i + 1}`);
    });
  });
  walk(new URL("src/", ROOT));
  assert.deepEqual(hits, []);
});

test("the v5 lock list: 947 paths (870 + the 34 P2 icons, Dec 14, 2026, + the 9 Space row icons and the Moon Rocks icon, Dec 20, 2026, + the 7 Home PC R&D gap-part icons, Dec 21, 2026, + the 17 Server R&D icons, Dec 23, 2026), all on disk, the 5 Museum PNGs included", () => {
  const lines = readFileSync(new URL("scripts/art/v5_locked_icons.txt", ROOT), "utf8").split("\n").filter((l) => l && !l.startsWith("#"));
  assert.equal(lines.length, 947);
  assert.equal(new Set(lines).size, 947, "no duplicates");
  assert.deepEqual(lines.filter((p) => !existsSync(new URL(p, ROOT))), []);
  for (const p of Object.keys(FIVE)) assert.ok(lines.includes(p), p);
});

test("provenance records for the Museum completion are staged, lean", () => {
  const dir = new URL("art/staging/museum-complete-v5/", ROOT);
  assert.deepEqual(readdirSync(dir).sort(), ["README.md", "SOURCES.txt", "boards-flags.json", "polish-flags.json"]);
  const boards = JSON.parse(readFileSync(new URL("boards-flags.json", dir), "utf8"));
  for (const id of ["b-ss1", "b-indigo2", "b-indy"]) assert.equal(boards[id].qa.sha, FIVE[`public/icons/bench/${id}.png`], id);
});
