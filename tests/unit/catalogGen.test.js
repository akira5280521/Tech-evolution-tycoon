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
  const rows = (file) => readFileSync(`scripts/catalog/${file}`, "utf8").split("\n")
    .filter((l) => l && !l.startsWith("#") && !l.startsWith("id\t")).map((l) => l.split("\t"));
  const batch = [...rows("ram-chipset-counterparts-2026-12-08.tsv"), ...rows("chipset-counterparts-2026-12-08.tsv"), ...rows("zaffre-counterparts-2026-12-10.tsv")];
  assert.equal(batch.length, 30);
  for (const [id, text] of batch) {
    const row = md.split("\n").find((l) => l.startsWith(`| ${id} |`));
    assert.ok(row, id);
    assert.equal(row.split(" | ")[2], text.replace(/\|/g, "/"), id);
  }
  assert.match(md, /Real-world counterpart "unknown" \(0\)/, "every item has a counterpart");
  assert.doesNotMatch(md, /^\| [^|]+ \| [^|]+ \| unknown \|/m);
  assert.match(md, /Duplicate display names \(0\)/);
  assert.match(md, /\| sc-epic7601 \| Alder Epic 7601 \|/);
  assert.match(md, /\| sc-epyc7742 \| Alder Epic 7742 \|/);
});
