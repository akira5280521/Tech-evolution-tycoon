// Performance and UI fixes from the 0.0.33 audit (Dec 5, 2026): the audio
// unlock listener, and device storage read only in effects and handlers.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync, statSync } from "node:fs";
import { join } from "node:path";
import { armGestureUnlock } from "../../src/lib/gestureUnlock.js";
import { PREF_DEFAULTS, normalizePrefs } from "../../src/lib/gamePrefs.js";

// A target that counts its listeners.
function target() {
  const t = new EventTarget();
  let n = 0;
  const add = t.addEventListener.bind(t);
  const remove = t.removeEventListener.bind(t);
  t.addEventListener = (...a) => {
    n += 1;
    add(...a);
  };
  t.removeEventListener = (...a) => {
    n -= 1;
    remove(...a);
  };
  t.count = () => n;
  return t;
}
const tick = () => new Promise((r) => setTimeout(r, 0));

// --- Fix 11: the unlock listeners go once audio is unlocked ---

test("the tap listeners are removed after the first unlock that works", async () => {
  const t = target();
  let calls = 0;
  const arm = armGestureUnlock(t, () => {
    calls += 1;
    return Promise.resolve(true);
  });
  assert.equal(t.count(), 2, "pointerdown and touchstart");
  t.dispatchEvent(new Event("pointerdown"));
  await tick();
  assert.equal(t.count(), 0, "both removed");
  assert.equal(arm.armed(), false);
  t.dispatchEvent(new Event("pointerdown"));
  t.dispatchEvent(new Event("touchstart"));
  await tick();
  assert.equal(calls, 1, "later taps don't run the unlock again");
});

test("a tap that doesn't unlock keeps listening for the next one", async () => {
  const t = target();
  const results = [false, true];
  let calls = 0;
  armGestureUnlock(t, () => Promise.resolve(results[calls++]));
  t.dispatchEvent(new Event("pointerdown"));
  await tick();
  assert.equal(t.count(), 2, "still listening after a failed unlock");
  t.dispatchEvent(new Event("pointerdown"));
  await tick();
  assert.equal(t.count(), 0);
  assert.equal(calls, 2);
});

test("one tap fires pointerdown and touchstart: the unlock runs once", async () => {
  const t = target();
  let calls = 0;
  armGestureUnlock(t, () => {
    calls += 1;
    return new Promise((r) => setTimeout(() => r(true), 5));
  });
  t.dispatchEvent(new Event("touchstart"));
  t.dispatchEvent(new Event("pointerdown"));
  await new Promise((r) => setTimeout(r, 20));
  assert.equal(calls, 1);
  assert.equal(t.count(), 0);
});

test("an unlock that throws leaves the listeners for another try", async () => {
  const t = target();
  armGestureUnlock(t, () => Promise.reject(new Error("no audio")));
  t.dispatchEvent(new Event("pointerdown"));
  await tick();
  assert.equal(t.count(), 2);
});

// --- Fixes 9 and 10: no device storage read while drawing ---

test("the prefs defaults are the settings with nothing stored, frozen", () => {
  assert.deepEqual(PREF_DEFAULTS, normalizePrefs({}));
  assert.ok(Object.isFrozen(PREF_DEFAULTS));
  assert.equal(PREF_DEFAULTS.gameSection, "tech");
  assert.equal(PREF_DEFAULTS.monitorDisplay, "era");
});

function sources(dir) {
  return readdirSync(dir).flatMap((name) => {
    const p = join(dir, name);
    if (statSync(p).isDirectory()) return sources(p);
    return /\.(jsx?|mjs)$/.test(name) ? [p] : [];
  });
}

test("no screen reads device storage in a useState initialiser or a JSX prop", () => {
  const readers = "readPrefs|readBackups|getSaveData|localStorage|sessionStorage|matchMedia";
  const initialiser = new RegExp(`useState\\(\\s*\\(\\)\\s*=>[^;]*?\\b(${readers})\\b`);
  const prop = new RegExp(`=\\{\\s*(${readers})\\(`);
  const bad = [];
  for (const file of [...sources("src/components"), ...sources("src/hooks"), ...sources("src/routes")]) {
    const text = readFileSync(file, "utf8");
    text.split("\n").forEach((line, i) => {
      if (initialiser.test(line) || prop.test(line)) bad.push(`${file}:${i + 1}: ${line.trim()}`);
    });
  }
  assert.deepEqual(bad, []);
});

test("the provider and the pages named in the audit read storage only in effects", () => {
  const body = (file, start) => {
    const text = readFileSync(file, "utf8");
    const at = text.indexOf(start);
    assert.ok(at >= 0, `${start} in ${file}`);
    return text.slice(at);
  };
  // GameStateProvider: up to its first effect, nothing reads the device.
  const provider = body("src/components/game/GameState.jsx", "export function GameStateProvider");
  assert.doesNotMatch(provider.slice(0, provider.indexOf("useEffect(")), /readPrefs\(|localStorage/);
  // The MORE page no longer reads the save at all; PROGRESS reads it in StatsTab's effect.
  assert.doesNotMatch(readFileSync("src/components/game/MorePage.jsx", "utf8"), /getSaveData\(/);
  const progress = readFileSync("src/components/game/ProgressPage.jsx", "utf8");
  assert.equal((progress.match(/getSaveData\(/g) || []).length, 1);
  assert.match(progress, /useEffect\(\(\) => \{\s*const read = \(\) => setData\(getSaveData\(\)\);/);
});
