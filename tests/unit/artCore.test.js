// The shared icon art pipeline: scripts/art/art_core.py (locked 32-colour
// palette, 64x64 canvas, saved at the drawn size) and scripts/art/import_raw.py.
// The checks are Python (Pillow), as in shrinkIcons.test.js.
import { test } from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const root = fileURLToPath(new URL("../..", import.meta.url));

test("art_core palette, canvas and import_raw checks pass", () => {
  const r = spawnSync("python3", ["tests/unit/art_core_test.py"], {
    cwd: root,
    encoding: "utf8",
    env: { ...process.env, PYTHONDONTWRITEBYTECODE: "1" },
  });
  assert.equal(r.status, 0, `${r.stdout}\n${r.stderr}`);
});
