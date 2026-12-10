// The catalog generator (scripts/catalog/gen.js, data batch D-1/D-2, Dec 10, 2026):
// the 26 finalized counterparts all appear, names stay unique, Alder Epic stays.
import test from "node:test";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdtempSync, readFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

test("catalog: the 26 locked counterparts, no duplicate names, Alder Epic intact", () => {
  const out = join(mkdtempSync(join(tmpdir(), "cat-")), "catalog.md");
  execFileSync("node", ["scripts/catalog/gen.js"], { env: { ...process.env, OUT: out, HASH: "test", DATE: "test" } });
  const md = readFileSync(out, "utf8");
  const locked = readFileSync("docs/hardware/real-counterparts-2026-12-09.md", "utf8").split("\n")
    .map((l) => l.split("|").map((x) => x.trim())).filter((c) => c.length >= 6 && /^\d{4}$/.test(c[3]));
  assert.equal(locked.length, 26);
  for (const c of locked) {
    const row = md.split("\n").find((l) => l.startsWith(`| ${c[1]} |`));
    assert.ok(row, c[1]);
    assert.equal(row.split(" | ")[2], c[4].replace(/\|/g, "/"), c[1]);
  }
  const batch = readFileSync("scripts/catalog/ram-chipset-counterparts-2026-12-08.tsv", "utf8").split("\n")
    .filter((l) => l && !l.startsWith("#") && !l.startsWith("id\t")).map((l) => l.split("\t"));
  assert.equal(batch.length, 20);
  for (const [id, text] of batch) {
    const row = md.split("\n").find((l) => l.startsWith(`| ${id} |`));
    assert.ok(row, id);
    assert.equal(row.split(" | ")[2], text.replace(/\|/g, "/"), id);
  }
  const unknown = md.match(/Real-world counterpart "unknown" \((\d+)\)/);
  assert.ok(!unknown || Number(unknown[1]) <= 8, `unknown counterparts: ${unknown?.[1]}`);
  assert.match(md, /Duplicate display names \(0\)/);
  assert.match(md, /\| sc-epic7601 \| Alder Epic 7601 \|/);
  assert.match(md, /\| sc-epyc7742 \| Alder Epic 7742 \|/);
});
