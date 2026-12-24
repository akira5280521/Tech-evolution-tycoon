// Data tables: ids unique, links point at things that exist, every picture
// the game shows is in public/.
import { test } from "node:test";
import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { RESEARCH, researchCost, researchPrereqs } from "../../src/lib/research.js";
import { FACILITIES, PARTS } from "../../src/lib/facilities.js";
import { HUB_ITEMS } from "../../src/lib/hub.js";
import { GENERATIONS } from "../../src/lib/generations.js";
import { TIPS } from "../../src/lib/tips.js";
import { TUTORIAL_STEPS, tourSteps } from "../../src/lib/tutorial.js";
import { HOWTO_GUIDES } from "../../src/lib/howto.js";
import { STARTER_GOALS } from "../../src/lib/goals.js";

const publicFile = (p) => new URL(`../../public${p}`, import.meta.url);
const unique = (list) => new Set(list).size === list.length;

test("ids are unique", () => {
  assert.ok(unique(BUSINESSES.map((x) => x.id)), "businesses");
  assert.ok(unique(RESEARCH.map((x) => x.id)), "research");
  assert.ok(unique(PARTS.map((x) => x.id)), "parts");
  assert.ok(unique(TIPS.map((x) => x.id)), "tips");
  assert.ok(unique(TUTORIAL_STEPS.map((x) => x.id)), "tutorial steps");
  assert.ok(unique([...TUTORIAL_STEPS, ...tourSteps()].map((x) => x.id)), "tutorial and tour steps");
  assert.ok(unique(HOWTO_GUIDES.map((x) => x.id)), "howto guides");
  assert.ok(unique(STARTER_GOALS.map((x) => x.id)), "starter goals");
});

test("every research prerequisite exists and the chains have no loops", () => {
  const byId = Object.fromEntries(RESEARCH.map((r) => [r.id, r]));
  for (const r of RESEARCH) {
    for (const pid of researchPrereqs(r)) {
      assert.ok(byId[pid], `${r.id} needs missing ${pid}`);
    }
    const seen = new Set();
    const stack = [r];
    while (stack.length) {
      const at = stack.pop();
      if (!at || seen.has(at.id)) continue;
      seen.add(at.id);
      for (const pid of researchPrereqs(at)) {
        assert.ok(pid !== r.id, `loop at ${r.id}`);
        stack.push(byId[pid]);
      }
    }
  }
});

test("every chip generation has a research project, and unfinished research costs nothing", () => {
  const ids = new Set(RESEARCH.map((r) => r.id));
  for (const [row, list] of Object.entries(GENERATIONS)) for (const g of list) assert.ok(ids.has(g.id), `${row} chip ${g.id} has no project`);
  for (const r of RESEARCH) {
    if (r.soon) continue;
    const cost = researchCost(r);
    assert.ok(Number.isFinite(cost) && cost > 0, `${r.id} costs ${cost}`);
    assert.ok(r.durationMs > 0, `${r.id} has no duration`);
  }
});

test("every picture the game shows exists", () => {
  const paths = [
    ...BUSINESSES.map((b) => b.icon),
    ...FACILITIES.map((f) => f.icon),
    "/icons/facilities/museum-32.png",
    ...HUB_ITEMS.map((item) => item.icon),
    ...PARTS.map((p) => p.icon),
    "/icons/placeholder-era.png",
  ].filter(Boolean);
  const missing = paths.filter((p) => !existsSync(publicFile(p)));
  assert.deepEqual(missing, []);
});

test("the Museum title icon is the native 32px badge", () => {
  const size = (p) => {
    const buf = readFileSync(publicFile(p));
    return { w: buf.readUInt32BE(16), h: buf.readUInt32BE(20) };
  };
  assert.deepEqual(size("/icons/facilities/museum-32.png"), { w: 32, h: 32 });
});

test("unfinished parts are marked Coming soon and can't be bought", () => {
  for (const p of PARTS.filter((x) => x.soon)) assert.equal(p.cost, 0, `${p.id} has a price`);
});

test("every tip and tutorial step has words and a known page", () => {
  for (const tip of TIPS) {
    assert.ok(tip.title && tip.text, `tip ${tip.id}`);
    assert.ok(tip.text.length < 320, `tip ${tip.id} is long (${tip.text.length})`);
  }
  for (const step of TUTORIAL_STEPS) assert.ok(step.title && step.text, `step ${step.id}`);
  for (const step of tourSteps()) assert.ok(step.title && step.text, `tour ${step.id}`);
  assert.equal(TUTORIAL_STEPS.at(-1).manual, true, "the last step finishes with a button");
  for (const guide of HOWTO_GUIDES) assert.ok(guide.title && guide.lines?.length, `guide ${guide.id}`);
});

// The R&D queue countdown (#174) must stay named in the tip and How to Play.
test("the research queue tip and How to Play mention the start countdown", () => {
  const tip = TIPS.find((x) => x.id === "queue-slot");
  assert.match(tip.text, /counts down to when it starts/);
  const guide = HOWTO_GUIDES.find((g) => g.id === "howto-starter");
  assert.ok(guide.lines.some((line) => /counts down to when it will start/.test(line)), "howto-starter names the countdown");
});

test("release notes exist for the current version", () => {
  const code = readFileSync(new URL("../../src/lib/appVersion.js", import.meta.url), "utf8").match(/WEB_VERSION_NAME = "([\d.]+)"/)[1];
  assert.ok(existsSync(new URL(`../../docs/releases/v${code}.md`, import.meta.url)), `docs/releases/v${code}.md`);
  const notes = readFileSync(new URL("../../src/lib/releaseNotes.js", import.meta.url), "utf8");
  // releaseNotes.js imports virtual:current-release-notes, which the
  // current-release-notes Vite plugin resolves to docs/releases/v<WEB_VERSION_NAME>.md.
  assert.ok(notes.includes('"virtual:current-release-notes"'), "releaseNotes.js reads this version's notes");
  for (const config of ["vite.config.js", "vite.android.config.js"]) {
    const text = readFileSync(new URL(`../../${config}`, import.meta.url), "utf8");
    assert.ok(text.includes("currentReleaseNotes()"), `${config} installs the current-release-notes plugin`);
  }
  const plugin = readFileSync(new URL("../../vite.release-notes.js", import.meta.url), "utf8");
  assert.ok(plugin.includes('"virtual:current-release-notes"'), "plugin handles virtual:current-release-notes");
  assert.ok(plugin.includes("WEB_VERSION_NAME"), "plugin keys the notes file off WEB_VERSION_NAME");
  assert.ok(plugin.includes("docs/releases"), "plugin resolves docs/releases/v<WEB_VERSION_NAME>.md");
});

test("Android version matches the web version", () => {
  const pkg = JSON.parse(readFileSync(new URL("../../package.json", import.meta.url), "utf8")).version;
  const gradle = readFileSync(new URL("../../android/app/build.gradle", import.meta.url), "utf8");
  const app = readFileSync(new URL("../../src/lib/appVersion.js", import.meta.url), "utf8");
  assert.ok(gradle.includes(`versionName "${pkg}"`), "build.gradle versionName");
  assert.ok(app.includes(`WEB_VERSION_NAME = "${pkg}"`), "appVersion.js");
  const code = app.match(/WEB_VERSION_CODE = "(\d+)"/)[1];
  assert.ok(gradle.includes(`versionCode ${code}`), "build.gradle versionCode");
});

// Icon native-size checks live in shrinkIcons.test.js: Filament Forge must
// stay 128px, and an exact nearest-neighbour enlargement must not be stored
// oversized. A picture that is not an exact enlargement is left as-is
// (a few 1024px files), because shrinking those would lose pixels.
