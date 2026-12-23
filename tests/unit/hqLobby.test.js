// The HQ lobby picture: one lobby per decade, chosen by the newest era reached.
import test from "node:test";
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { HQ_DIRECTORY } from "../../src/lib/hqFloors.js";
import { BUSINESSES } from "../../src/lib/gameConfig.js";
import { playerYear } from "../../src/lib/eraYear.js";
import {
  HQ_LOBBY_ART, LOBBY_DECADES, LOBBY_DIRECTORY, LOBBY_FULL_ROWS, LOBBY_REST_ROWS, LOBBY_W, hqLobbyArt, lobbyDecade, lobbyFor, lobbyWindowPct,
} from "../../src/lib/hqLobby.js";
import { PNG } from "./pngSize.mjs";

const at = (era) => ({ biz: BUSINESSES.map((b, i) => ({ id: b.id, owned: i <= BUSINESSES.findIndex((x) => x.id === era) ? 1 : 0 })) });

test("there are ten decade lobbies, each a 360x240 PNG in public/", () => {
  assert.deepEqual(LOBBY_DECADES, [1930, 1940, 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020]);
  for (const d of LOBBY_DECADES) {
    const file = new URL(`../../public${HQ_LOBBY_ART[d]}`, import.meta.url).pathname;
    assert.deepEqual(PNG(file), [360, 240], `${d}s lobby is 360x240`);
  }
});

// The approved Dec 5 picture (was 54c72f24a309e2e2) with only its directory
// board repainted for the new HQ floors (owner approved, Dec 6, 2026; was
// f40d7b2902a2faf7), then the desk cat redrawn at the shared 25 px size
// (owner approved, Dec 22, 2026, scripts/art/room_cat.py).
test("the 1970s lobby is the one Andrew approved, with the Dec 6 directory board and the Dec 22 cat", () => {
  const bytes = readFileSync(new URL(`../../public${HQ_LOBBY_ART[1970]}`, import.meta.url));
  assert.equal(createHash("sha256").update(bytes).digest("hex").slice(0, 16), "75144244b37dc3bd");
});

test("the lobby follows the decade of the newest era: everything before the 1940s is the 1930s", () => {
  assert.equal(lobbyDecade(0), 1930);
  assert.equal(lobbyDecade(1), 1930);
  assert.equal(lobbyDecade(1804), 1930);
  assert.equal(lobbyDecade(1920), 1930);
  assert.equal(lobbyDecade(1941), 1940);
  assert.equal(lobbyDecade(1951), 1950);
  assert.equal(lobbyDecade(1965), 1960);
  assert.equal(lobbyDecade(1971), 1970);
  assert.equal(lobbyDecade(1977), 1970);
  assert.equal(lobbyDecade(1982), 1980);
  assert.equal(lobbyDecade(1999), 1990);
  assert.equal(lobbyDecade(2006), 2000);
  assert.equal(lobbyDecade(2019), 2010);
  assert.equal(lobbyDecade(2024), 2020);
  assert.equal(lobbyDecade(2099), 2020);
  assert.equal(hqLobbyArt(1977), "/rooms/hq/lobby/lobby-1970s.png");
});

test("every era in the game maps to a lobby that exists", () => {
  for (const cfg of BUSINESSES) {
    const state = at(cfg.id);
    const lobby = lobbyFor(state);
    assert.equal(lobby.decade, lobbyDecade(playerYear(state)), cfg.id);
    assert.ok(LOBBY_DECADES.includes(lobby.decade), cfg.id);
    assert.equal(lobby.src, HQ_LOBBY_ART[lobby.decade]);
  }
  // spot checks the player sees: first run, relay, mainframes, micros, AI, chatbots
  assert.equal(lobbyFor(at("timber")).era, "1930s");
  assert.equal(lobbyFor(at("radios")).era, "1930s");
  assert.equal(lobbyFor(at("relay")).era, "1940s");
  assert.equal(lobbyFor(at("mainframes")).era, "1950s");
  assert.equal(lobbyFor(at("cpu")).era, "1970s");
  assert.equal(lobbyFor(at("ai")).era, "2010s");
  assert.equal(lobbyFor(at("chatbots")).era, "2020s");
  assert.equal(lobbyFor({}).era, "1930s");
  assert.equal(playerYear(at("homepc")), 1977);
});

test("at rest the window is the lower 200 rows; a tap grows it to the full 240 (+20%)", () => {
  assert.equal(LOBBY_W, 360);
  assert.equal(LOBBY_REST_ROWS, 200);
  assert.equal(LOBBY_FULL_ROWS, 240);
  assert.equal(LOBBY_FULL_ROWS / LOBBY_REST_ROWS, 1.2);
  assert.ok(Math.abs(lobbyWindowPct(LOBBY_REST_ROWS) - 55.5556) < 0.001);
  assert.ok(Math.abs(lobbyWindowPct(LOBBY_FULL_ROWS) - 66.6667) < 0.001);
});

test("the directory board painted in every lobby matches the HQ floors", () => {
  assert.deepEqual(LOBBY_DIRECTORY, ["5F EXEC", "4F MACHINES", "3F WORKBENCH", "2F R&D LAB", "1F MATERIALS", "B1 ARCHIVES", "B2 WAREHOUSE"]);
  // Every floor on the HQ screen except the lobby itself, in the same order
  // and with the same floor numbers.
  const floors = HQ_DIRECTORY.filter((f) => f.floor !== "G");
  assert.deepEqual(LOBBY_DIRECTORY.map((line) => line.split(" ")[0]), floors.map((f) => f.floor));
  for (const [i, line] of LOBBY_DIRECTORY.entries()) {
    const word = line.split(" ").slice(1).join(" ");
    assert.ok(floors[i].title.includes(word === "EXEC" ? "EXECUTIVE" : word === "MACHINES" ? "MACHINE" : word), `${line} / ${floors[i].title}`);
  }
});

test("the lobby grows only when motion is on, and a floor tap replays the click", () => {
  const src = readFileSync(new URL("../../src/components/game/HqLobby.jsx", import.meta.url), "utf8");
  assert.match(src, /useReducedMotion/);
  assert.match(src, /if \(!link \|\| reduce\) return;/);       // reduce motion: the floor opens at once
  assert.match(src, /target\.click\(\)/);                       // router and #188-style onClick handlers run as before
  assert.doesNotMatch(src, /requestAnimationFrame/);
});

test("tutorial, How to Play and the HQ tip mention the lobby and B1", () => {
  const tut = readFileSync(new URL("../../src/lib/tutorial.js", import.meta.url), "utf8");
  const how = readFileSync(new URL("../../src/lib/howto.js", import.meta.url), "utf8");
  const tips = readFileSync(new URL("../../src/lib/tips.js", import.meta.url), "utf8");
  const more = readFileSync(new URL("../../src/components/game/MorePage.jsx", import.meta.url), "utf8");
  assert.match(tut, /lobby picture on the ground floor between 1F and B1/);
  assert.match(tut, /Archives in the basement \(B1\)/);
  assert.match(tut, /the lobby grows as you head in/);
  assert.match(how, /LOBBY picture on HQ's ground floor \(between 1F and B1\) follows the decade/);
  assert.match(how, /B1 ARCHIVES/);
  assert.match(tips, /The lobby changes with your era/);
  assert.match(more, /lobby picture sits on the ground floor, between 1F and B1/);
});
