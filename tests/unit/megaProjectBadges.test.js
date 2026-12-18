// Mega-project badges (owner, Dec 17, 2026): pr-cable, pr-mainframe and
// pr-orbital are earned by finishing the mega-project of the same name,
// granted on load to saves that already finished it, and never taken away.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { PROJECTS, badgeList, collectBadges, legacyBadgeIds } from "../../src/lib/empire.js";

const IDS = ["cable", "mainframe", "orbital"];
const badge = (s, id) => badgeList(s).find((b) => b.id === "pr-" + id);

test("each mega-project badge names finishing its project", () => {
  for (const id of IDS) {
    const name = PROJECTS.find((p) => p.id === id).name;
    assert.equal(badge({}, id).desc, "Finish the " + name + " mega-project");
  }
  assert.equal(badge({}, "cable").desc, "Finish the TRANSCONTINENTAL CABLE mega-project");
  assert.equal(badge({}, "mainframe").desc, "Finish the NATIONAL MAINFRAME mega-project");
  assert.equal(badge({}, "orbital").desc, "Finish the ORBITAL ARRAY mega-project");
});

test("finishing the mega-project earns its badge; the old money and count bars no longer do", () => {
  for (const id of IDS) {
    const s = { projectsDone: [id], badgesEarned: [] };
    collectBadges(s);
    assert.ok(s.badgesEarned.includes("pr-" + id), id);
  }
  const rich = { careerEarnings: 1e18, projectsDone: ["arpanet"], badgesEarned: [], biz: Array.from({ length: 40 }, () => ({ owned: 500 })) };
  collectBadges(rich);
  for (const id of IDS) assert.ok(!rich.badgesEarned.includes("pr-" + id), id + " needs its project");
});

test("a save that already finished a project gets its badge on load, with no new save field", () => {
  // useGame reads projectsDone from the save and then calls collectBadges on load.
  const src = readFileSync(new URL("../../src/hooks/useGame.js", import.meta.url), "utf8");
  assert.match(src, /state\.projectsDone = known\(m\.projectsDone/);
  assert.match(src.slice(src.indexOf("noteCompanyYear(state);")), /noteCompanyYear\(state\);\s*collectBadges\(state\);/);
  const s = { projectsDone: ["cable", "mainframe"], badgesEarned: [] };
  collectBadges(s);
  assert.ok(s.badgesEarned.includes("pr-cable"));
  assert.ok(s.badgesEarned.includes("pr-mainframe"));
  assert.ok(!s.badgesEarned.includes("pr-orbital"));
});

test("nobody loses a badge earned under the old bars", () => {
  const s = { careerEarnings: 2e13, projectsDone: [], badgesEarned: ["pr-cable", "pr-mainframe", "pr-orbital"] };
  collectBadges(s);
  for (const id of IDS) {
    assert.ok(s.badgesEarned.includes("pr-" + id), id);
    assert.equal(badge(s, id).earned, true, id);
  }
  // Saves from before save version 3 keep their legacy grants too.
  assert.ok(legacyBadgeIds({ careerEarnings: 2e10 }).includes("pr-cable"));
});
