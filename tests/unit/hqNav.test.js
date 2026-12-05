import { afterEach, test } from "node:test";
import assert from "node:assert/strict";
import {
  HUB_ROUTE,
  backTarget,
  handleBackButton,
  hqReturnPath,
  isHqHub,
  isHqSubPage,
  isHqTabPage,
  isViaHq,
  nativeBackAction,
  noteHqOpenFrom,
  parseDest,
  pathWithHash,
  performNativeBack,
  resetHqNavForTests,
  setViaHq,
  tabIsActive,
} from "../../src/lib/hqNav.js";

afterEach(() => {
  resetHqNavForTests();
});

test("path helpers strip slashes and keep a hash", () => {
  assert.equal(pathWithHash("/boost/", "upgrades"), "/boost#upgrades");
  assert.equal(pathWithHash("/", "#now"), "/#now");
  assert.deepEqual(parseDest("/more#settings"), { to: "/more", hash: "settings" });
  assert.deepEqual(parseDest("/rigs"), { to: "/rigs" });
  assert.deepEqual(parseDest(""), { to: "/" });
});

test("HQ hub and sub-page path checks", () => {
  assert.equal(isHqHub("/rigs"), true);
  assert.equal(isHqHub("/rigs/"), true);
  assert.equal(isHqHub("/boost"), false);
  assert.equal(isHqTabPage("/boost"), true);
  assert.equal(isHqTabPage("/boost#now"), true);
  assert.equal(isHqTabPage("/board"), true);
  assert.equal(isHqTabPage("/research#lab"), true);
  assert.equal(isHqTabPage("/tech"), true);
  assert.equal(isHqTabPage("/progress#museum"), true);
  assert.equal(isHqTabPage("/runs"), true);
  assert.equal(isHqTabPage("/badges"), true);
  assert.equal(isHqTabPage("/museum"), true);
  assert.equal(isHqTabPage("/facilities/servers"), false);
  assert.equal(isHqSubPage("/facilities/servers"), true);
  assert.equal(isHqSubPage("/garage"), true);
  assert.equal(isHqSubPage("/more"), false);
  assert.equal(isHqSubPage("/"), false);
  assert.equal(isHqSubPage("/settings"), false);
});

test("BACK from every HQ floor or room goes to HQ, BACK on HQ goes to its parent", () => {
  for (const path of [
    "/boost", "/boost#now", "/boost#upgrades", "/boost#bonuses", "/boost#prestige",
    "/board",
    "/research", "/research#tech", "/research#specialty", "/research#lab",
    "/tech",
    "/progress", "/progress#runs", "/progress#badges", "/progress#museum", "/progress#stats",
    "/runs", "/badges", "/museum",
    "/facilities/servers", "/facilities/bench", "/facilities/mine", "/facilities/cluster",
    "/garage",
  ]) {
    assert.equal(backTarget(path), HUB_ROUTE, `BACK from ${path} should return to HQ`);
  }
  assert.equal(backTarget("/rigs"), "/");
  assert.equal(backTarget("/"), null);
  assert.equal(backTarget("/more"), "/");
  assert.equal(backTarget("/more#settings"), "/");
  assert.equal(backTarget("/settings"), "/");
});

test("BACK on HQ returns to the screen that opened it, not a floor you just left", () => {
  noteHqOpenFrom("/");
  assert.equal(backTarget("/rigs"), "/");
  noteHqOpenFrom("/more", "settings");
  assert.equal(hqReturnPath(), "/more#settings");
  assert.equal(backTarget("/rigs"), "/more#settings");
  // Returning from a floor must not overwrite the parent with /boost.
  noteHqOpenFrom("/boost", "upgrades");
  assert.equal(hqReturnPath(), "/more#settings");
  noteHqOpenFrom("/rigs");
  assert.equal(hqReturnPath(), "/more#settings");
  noteHqOpenFrom("/facilities/servers");
  assert.equal(hqReturnPath(), "/more#settings");
});

const TABS = [
  { id: "game", isActive: (p) => p === "/" },
  { id: "hq", isActive: (p) => p.startsWith("/rigs") || p.startsWith("/facilities") || p.startsWith("/garage") },
  { id: "research", isActive: (p) => p.startsWith("/research") || p.startsWith("/tech") },
  { id: "boost", isActive: (p) => p.startsWith("/boost") || p.startsWith("/board") },
  { id: "progress", isActive: (p) => p.startsWith("/progress") || p.startsWith("/runs") || p.startsWith("/badges") || p.startsWith("/museum") },
  { id: "more", isActive: (p) => p.startsWith("/more") || p.startsWith("/settings") },
];

function activeId(path, fromHq) {
  return TABS.find((tab) => tabIsActive(tab, path, fromHq))?.id;
}

test("bottom-nav highlight follows the breadcrumb HQ root when a floor was opened from HQ", () => {
  assert.equal(activeId("/boost", true), "hq");
  assert.equal(activeId("/boost#now", true), "hq");
  assert.equal(activeId("/research#lab", true), "hq");
  assert.equal(activeId("/progress#museum", true), "hq");
  assert.equal(activeId("/board", true), "hq");
  // Entered from the tab itself: that tab stays current.
  assert.equal(activeId("/boost", false), "boost");
  assert.equal(activeId("/research", false), "research");
  assert.equal(activeId("/progress#runs", false), "progress");
  // Plants already belong to the HQ tab, with or without the trail.
  assert.equal(activeId("/facilities/servers", false), "hq");
  assert.equal(activeId("/facilities/servers", true), "hq");
  assert.equal(activeId("/rigs", false), "hq");
  assert.equal(activeId("/", true), "game");
  assert.equal(activeId("/more", true), "more");
});

test("setViaHq is what tabIsActive reads by default", () => {
  assert.equal(isViaHq(), false);
  assert.equal(activeId("/boost"), "boost");
  setViaHq(true);
  assert.equal(isViaHq(), true);
  assert.equal(activeId("/boost"), "hq");
  setViaHq(false);
  assert.equal(activeId("/boost"), "boost");
});

test("hardware back clicks the on-screen BACK button, after closing a sheet", () => {
  assert.deepEqual(
    nativeBackAction({ path: "/boost", canGoBack: true, overlay: "[data-notes-close]", hasBack: true }),
    { type: "click", selector: "[data-notes-close]" },
  );
  assert.deepEqual(
    nativeBackAction({ path: "/boost", canGoBack: true, overlay: "[data-dilemma='defer']", hasBack: true }),
    { type: "click", selector: "[data-dilemma='defer']" },
  );
  assert.deepEqual(
    nativeBackAction({ path: "/boost", canGoBack: true, overlay: null, hasBack: true }),
    { type: "click", selector: "[data-back]" },
  );
  assert.deepEqual(
    nativeBackAction({ path: "/research#lab", canGoBack: false, overlay: null, hasBack: true }),
    { type: "click", selector: "[data-back]" },
  );
  assert.deepEqual(
    nativeBackAction({ path: "/more", canGoBack: true, overlay: null, hasBack: false }),
    { type: "history-back" },
  );
  assert.deepEqual(
    nativeBackAction({ path: "/more", canGoBack: false, overlay: null, hasBack: false }),
    { type: "go", to: "/" },
  );
  assert.deepEqual(
    nativeBackAction({ path: "/", canGoBack: true, overlay: null, hasBack: false }),
    { type: "exit-app" },
  );
});

test("handleBackButton clicks data-back on a fake document", () => {
  const clicks = [];
  const root = {
    querySelector(sel) {
      if (sel === "[data-back]") return { click: () => clicks.push(sel) };
      return null;
    },
  };
  const action = handleBackButton({ exitApp() { clicks.push("exit"); } }, true, root);
  assert.equal(action.type, "click");
  assert.deepEqual(clicks, ["[data-back]"]);
});

test("performNativeBack runs the matching host hook", () => {
  const log = [];
  performNativeBack({ type: "click", selector: "[data-back]" }, { click: (s) => log.push(s) });
  performNativeBack({ type: "go", to: "/" }, { go: (s) => log.push(`go:${s}`) });
  performNativeBack({ type: "history-back" }, { historyBack: () => log.push("hist") });
  performNativeBack({ type: "exit-app" }, { exitApp: () => log.push("exit") });
  assert.deepEqual(log, ["[data-back]", "go:/", "hist", "exit"]);
});
