// Where BACK goes from each screen, and which bottom-bar tab is current when
// a department was opened from HQ rather than from its own tab.
import { HUB_ROUTE } from "./hub.js";

export { HUB_ROUTE };

function normPath(pathname) {
  const path = String(pathname || "/").split("?")[0].split("#")[0].replace(/\/+$/, "");
  return path || "/";
}

export function pathWithHash(pathname, hash) {
  const path = normPath(pathname);
  const tag = String(hash || "").replace(/^#/, "");
  return tag ? `${path}#${tag}` : path;
}

export function parseDest(dest) {
  const raw = dest == null || dest === "" ? "/" : String(dest);
  const i = raw.indexOf("#");
  if (i < 0) return { to: normPath(raw) };
  return { to: normPath(raw.slice(0, i)), hash: raw.slice(i + 1) };
}

export function isHqHub(pathname) {
  return normPath(pathname) === HUB_ROUTE;
}

// Departments that are both an HQ floor and their own bottom-bar tab (or an
// old path that redirects into one).
export function isHqTabPage(pathname) {
  const path = normPath(pathname);
  return (
    path.startsWith("/boost") ||
    path.startsWith("/board") ||
    path.startsWith("/research") ||
    path.startsWith("/tech") ||
    path.startsWith("/progress") ||
    path.startsWith("/runs") ||
    path.startsWith("/badges") ||
    path.startsWith("/museum")
  );
}

// Any screen reached from an HQ floor card, room tile or plant card.
export function isHqSubPage(pathname) {
  const path = normPath(pathname);
  return isHqTabPage(path) || path.startsWith("/facilities") || path.startsWith("/garage") || path.startsWith("/warehouse");
}

let viaHq = false;
let hqReturnTo = "/";
const listeners = new Set();

function notify() {
  for (const fn of listeners) fn({ viaHq, hqReturnTo });
}

export function isViaHq() {
  return viaHq;
}

export function hqReturnPath() {
  return hqReturnTo || "/";
}

export function setViaHq(value) {
  const next = !!value;
  if (viaHq === next) return;
  viaHq = next;
  notify();
}

// Remember where HQ was opened from, so BACK on HQ can return there. Ignore
// moves that are already inside HQ (a floor, or HQ itself) so returning from
// BOOST does not replace the original parent with /boost.
export function noteHqOpenFrom(pathname, hash) {
  const dest = pathWithHash(pathname, hash);
  const path = normPath(pathname);
  if (isHqHub(path) || isHqSubPage(path)) return;
  if (hqReturnTo === dest) return;
  hqReturnTo = dest || "/";
  notify();
}

export function subscribeHqNav(fn) {
  listeners.add(fn);
  return () => listeners.delete(fn);
}

export function resetHqNavForTests() {
  viaHq = false;
  hqReturnTo = "/";
  notify();
}

// Logical BACK target. Null on the shop floor, which has no BACK button.
export function backTarget(pathname) {
  const path = normPath(pathname);
  if (path === "/") return null;
  if (isHqHub(path)) return hqReturnPath();
  if (isHqSubPage(path)) return HUB_ROUTE;
  return "/";
}

// Which bottom-bar tab should look current. When a tab-page was opened from
// HQ, the HQ tab stays current so it matches the "HQ > …" breadcrumb.
export function tabIsActive(tab, pathname, fromHq = viaHq) {
  const path = normPath(pathname);
  if (fromHq && isHqTabPage(path)) return tab.id === "hq";
  // B2 Warehouse has no bottom-bar tab of its own: it is an HQ floor.
  if (path.startsWith("/warehouse")) return tab.id === "hq";
  return typeof tab.isActive === "function" ? !!tab.isActive(path) : false;
}

// The Android back button should do the same thing as the on-screen BACK
// control, after first closing a sheet or dilemma.
export function nativeBackAction({ path, canGoBack, overlay, hasBack }) {
  if (overlay) return { type: "click", selector: overlay };
  if (hasBack) return { type: "click", selector: "[data-back]" };
  if (normPath(path) !== "/") {
    return canGoBack ? { type: "history-back" } : { type: "go", to: "/" };
  }
  return { type: "exit-app" };
}

export function performNativeBack(action, { click, go, historyBack, exitApp } = {}) {
  if (!action) return;
  if (action.type === "click" && action.selector) click?.(action.selector);
  else if (action.type === "go") go?.(action.to || "/");
  else if (action.type === "history-back") historyBack?.();
  else if (action.type === "exit-app") exitApp?.();
}

function overlaySelector(root) {
  if (root.querySelector?.("[data-notes-close]")) return "[data-notes-close]";
  if (root.querySelector?.("[data-dilemma='defer']")) return "[data-dilemma='defer']";
  return null;
}

// Shared by the Capacitor back-button listener and the e2e hook.
export function handleBackButton(App, canGoBack, root = typeof document !== "undefined" ? document : null) {
  const path = typeof window !== "undefined"
    ? (window.location.pathname.replace(/\/$/, "") || "/")
    : "/";
  const action = nativeBackAction({
    path,
    canGoBack,
    overlay: root ? overlaySelector(root) : null,
    hasBack: !!root?.querySelector?.("[data-back]"),
  });
  performNativeBack(action, {
    click: (sel) => root.querySelector(sel)?.click(),
    go: (to) => { if (typeof window !== "undefined") window.location.assign(to); },
    historyBack: () => { if (typeof window !== "undefined") window.history.back(); },
    exitApp: () => App?.exitApp?.(),
  });
  return action;
}
