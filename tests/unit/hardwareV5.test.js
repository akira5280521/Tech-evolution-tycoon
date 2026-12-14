// Hardware v5 SotN icons (Grok; approved by Andrew Dec 5-12, 2026; wired in v0.0.40):
// every id in each staged icon_id_map.json is a real part, and the game's icon for it
// is the staged file, byte for byte. Graphics v5 has its own test (graphicsV5.test.js).
import test from "node:test";
import assert from "node:assert/strict";
import { readdirSync, readFileSync, existsSync } from "node:fs";
import { PARTS } from "../../src/lib/facilities.js";

const STAGING = new URL("../../art/staging/", import.meta.url);
const DIRS = readdirSync(STAGING).filter((d) => d.endsWith("-v5-grok") && d !== "graphics-v5-grok" && !d.startsWith("nonhw-")).sort();
const EXPECTED = { "cases-v5-grok": 36, "cooling-v5-grok": 39, "cpus-v5-grok": 92, "monitors-v5-grok": 22, "motherboards-v5-grok": 139, "network-v5-grok": 39, "other-v5-grok": 39, "power-v5-grok": 24, "ram-v5-grok": 62, "server-machines-11a-v5-grok": 36, "server-machines-11b-v5-grok": 27, "server-machines-11c-v5-grok": 43, "sound-v5-grok": 33, "storage-v5-grok": 56 };

// The maps come in three shapes: { id: "icons_v5/KEY_v5sotn.png" }, { id: [key] } or { id: key }, and the
// motherboard map wraps its table in { note, map }.
function load(dir) {
  let m = JSON.parse(readFileSync(new URL(`${dir}/icon_id_map.json`, STAGING), "utf8"));
  if (m.map) m = m.map;
  return Object.entries(m).map(([id, v]) => {
    const key = String(Array.isArray(v) ? v[0] : v).split("/").pop().replace(/_v5sotn\.png$/, "");
    return { id, file: new URL(`${dir}/icons_v5/${key}_v5sotn.png`, STAGING) };
  });
}

test("the 14 hardware staging folders hold the approved counts (687 ids)", () => {
  assert.deepEqual(DIRS, Object.keys(EXPECTED).sort());
  let total = 0;
  for (const d of DIRS) { const n = load(d).length; assert.equal(n, EXPECTED[d], d); total += n; }
  assert.equal(total, 687);
});

test("each staged icon is the part's game icon, byte for byte, with its own file", () => {
  const seenPaths = new Map();
  for (const d of DIRS) for (const { id, file } of load(d)) {
    const part = PARTS.find((p) => p.id === id);
    assert.ok(part, `${d}: ${id} is a part`);
    assert.ok(!part.iconSoon, `${id} shows its art, not ICON SOON`);
    assert.ok(!seenPaths.has(part.icon), `${id} shares ${part.icon} with ${seenPaths.get(part.icon)}`);
    seenPaths.set(part.icon, id);
    assert.ok(existsSync(file), `${id}: staged file`);
    const game = readFileSync(new URL(`../../public${part.icon}`, import.meta.url));
    assert.ok(game.equals(readFileSync(file)), `${id}: public${part.icon} differs from the approved staged file`);
  }
});
