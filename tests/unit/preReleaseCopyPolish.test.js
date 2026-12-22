// Pre-0.0.40 copy polish (Andrew, Dec 21, 2026): the How to Play lobby line
// names the live 5F-B2 directory, the crash reporter and the Space waiting cue
// are covered in How to Play, and the crash screen's copy-fail toast matches
// its on-screen fallback. Node tests can't import .jsx, so the component is
// read as text.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { HOWTO_GUIDES } from "../../src/lib/howto.js";
import { HQ_DIRECTORY } from "../../src/lib/hqFloors.js";

const guide = (id) => HOWTO_GUIDES.find((g) => g.id === id).lines.join("\n");

test("How to Play names the live HQ directory, 5F to B2", () => {
  const nav = guide("howto-nav");
  for (const f of HQ_DIRECTORY.filter((f) => f.id !== "lobby")) {
    const short = f.title.split(" · ")[0].split(" & ")[0];
    assert.ok(nav.includes(f.floor + " " + short), "directory names " + f.floor + " " + short);
  }
  for (const stale of ["4F BOARDROOM", "2F HARDWARE", "G SHOP FLOOR"]) assert.ok(!nav.includes(stale), "no stale " + stale);
});

test("How to Play covers the crash reporter", () => {
  const nav = guide("howto-nav");
  assert.match(nav, /COPY CRASH REPORT/);
  assert.match(nav, /MORE > SETTINGS > ABOUT/);
  assert.match(nav, /CRASH REPORTS/);
  assert.match(nav, /on your device only/);
});

test("How to Play covers the Space waiting cue, switch toast and 60 s grace", () => {
  const space = guide("howto-space");
  assert.match(space, /\+\$X waiting/);
  assert.match(space, /~\+\$X waiting/);
  assert.match(space, /EARTH: \+\$X or SPACE: \+\$X/);
  assert.match(space, /60 seconds/);
});

test("the crash screen's copy-fail toast matches its on-screen fallback", () => {
  const src = readFileSync(new URL("../../src/components/DefaultCatchBoundary.jsx", import.meta.url), "utf8");
  const msg = "Couldn't copy. Long-press the message above instead.";
  assert.ok(src.includes("toast(\"" + msg + "\")"), "toast uses the fallback wording");
  assert.equal(src.split(msg).length - 1, 2, "toast and on-screen line say the same thing");
  assert.ok(!src.includes("select the report below"));
});
