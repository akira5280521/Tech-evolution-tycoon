// In-game crash reporter (Andrew, Dec 21, 2026): the last 5 crashes, kept on
// this phone only, so a tester can copy one and paste it into Stoat instead
// of writing an email. Nothing is ever sent anywhere.
//
// An entry holds: when, the app version, the screen (route), which world was
// on screen (earth or space, read from the save's activeWorld field and
// nothing else), the error message, a short stack, the screen size and how
// many times in a row it happened. No company name, no save data, no personal
// data.
//
// Every uncaught error and failed promise counts (errorLog.js's listeners
// call recordCrash), plus screens caught by DefaultCatchBoundary. The same
// crash again on the same screen only raises its count, so a crash loop never
// wipes the other slots. The browser's harmless "ResizeObserver loop" message
// is skipped.

export const CRASH_KEY = "pc-tycoon-crashes-v1";
export const CRASH_MAX = 5;
const SAVE_KEY = "pc-tycoon-save-v1"; // src/lib/gameSave.js SAVE_KEY
const MSG_LEN = 300;
const STACK_LINES = 12;
const STACK_LEN = 1500;
const SKIP = [/ResizeObserver loop/i];

// Long URLs down to their file name (capacitor://localhost/assets/x.js -> x.js).
function shortPaths(text) {
  return String(text).replace(/(https?|capacitor|file):\/\/[^\s)]+\/([^/\s)]+)/g, "$2");
}

function cleanMessage(text) {
  return shortPaths(String(text ?? "").replace(/\s+/g, " ").trim() || "Unknown error").slice(0, MSG_LEN);
}

export function cleanStack(stack) {
  if (typeof stack !== "string" || !stack.trim()) return "";
  return stack
    .split("\n")
    .map((line) => shortPaths(line.trim()))
    .filter(Boolean)
    .slice(0, STACK_LINES)
    .join("\n")
    .slice(0, STACK_LEN);
}

// The message and stack of whatever was thrown: an Error, a rejection reason,
// a string, or something odd.
export function describeError(error) {
  const err = error?.reason !== undefined && !(error instanceof Error) ? error.reason : error;
  let message;
  if (err instanceof Error || (err && typeof err.message === "string")) message = `${err.name && err.name !== "Error" ? `${err.name}: ` : ""}${err.message}`;
  else if (typeof err === "string") message = err;
  else {
    try {
      message = JSON.stringify(err);
    } catch {
      message = String(err);
    }
  }
  return { message: cleanMessage(message), stack: cleanStack(err?.stack) };
}

function storageOf(storage) {
  if (storage !== undefined) return storage;
  try {
    return typeof window !== "undefined" ? window.localStorage : null;
  } catch {
    return null;
  }
}

function readEntry(row) {
  if (!row || typeof row !== "object" || typeof row.message !== "string") return null;
  const world = row.world === "space" ? "space" : row.world === "earth" ? "earth" : "";
  return {
    at: Number.isFinite(row.at) ? row.at : 0,
    version: String(row.version || "").slice(0, 16),
    route: String(row.route || "").slice(0, 80),
    world,
    message: cleanMessage(row.message),
    stack: cleanStack(row.stack),
    screen: /^\d{1,5}x\d{1,5}$/.test(String(row.screen || "")) ? String(row.screen) : "",
    source: String(row.source || "").slice(0, 16),
    count: Math.max(1, Math.floor(Number(row.count) || 1)),
  };
}

export function readCrashes(storage) {
  try {
    const store = storageOf(storage);
    if (!store) return [];
    const raw = JSON.parse(store.getItem(CRASH_KEY) || "[]");
    if (!Array.isArray(raw)) return [];
    return raw.map(readEntry).filter(Boolean).slice(-CRASH_MAX);
  } catch {
    return [];
  }
}

export function clearCrashes(storage) {
  try {
    storageOf(storage)?.removeItem(CRASH_KEY);
    return true;
  } catch {
    return false;
  }
}

// Only the save's activeWorld field is read; the rest of the save is never
// kept or copied.
export function worldFromSave(storage) {
  try {
    const raw = storageOf(storage)?.getItem(SAVE_KEY);
    if (!raw) return "";
    const match = raw.match(/"activeWorld"\s*:\s*"(earth|space)"/);
    return match ? match[1] : "earth";
  } catch {
    return "";
  }
}

// Where the player is right now: the screen and its size.
function liveContext() {
  try {
    if (typeof window === "undefined") return {};
    const loc = window.location || {};
    return {
      route: `${loc.pathname || "/"}${loc.hash || ""}`,
      screen: `${Math.round(window.innerWidth || 0)}x${Math.round(window.innerHeight || 0)}`,
    };
  } catch {
    return {};
  }
}

// Records one crash. `ctx` overrides what is read from the page (tests, and
// the version from the caller). Returns the stored entry or null.
export function recordCrash(error, ctx = {}, storage) {
  try {
    const store = storageOf(storage);
    if (!store) return null;
    const { message, stack } = describeError(error);
    if (SKIP.some((re) => re.test(message))) return null;
    const live = ctx.route === undefined || ctx.screen === undefined ? liveContext() : {};
    const entry = readEntry({
      at: Number.isFinite(ctx.now) ? ctx.now : Date.now(),
      version: ctx.version || "",
      route: ctx.route ?? live.route ?? "",
      world: ctx.world ?? worldFromSave(store),
      message,
      stack,
      screen: ctx.screen ?? live.screen ?? "",
      source: ctx.source || "",
      count: 1,
    });
    const list = readCrashes(store);
    const same = list.find((row) => row.message === entry.message && row.route === entry.route);
    if (same) {
      // The same crash again: count it, keep its first stack, move it last.
      same.count += 1;
      same.at = entry.at;
      if (!same.stack && entry.stack) same.stack = entry.stack;
      list.splice(list.indexOf(same), 1);
      list.push(same);
    } else {
      list.push(entry);
    }
    const kept = list.slice(-CRASH_MAX);
    store.setItem(CRASH_KEY, JSON.stringify(kept));
    return kept[kept.length - 1];
  } catch {
    return null;
  }
}

export function latestCrash(storage) {
  const list = readCrashes(storage);
  return list.length ? list[list.length - 1] : null;
}

// A plain markdown block for Stoat: a short header, the facts, the stack in a
// code fence.
export function formatCrashReport(entry) {
  const row = readEntry(entry);
  if (!row) return "";
  const when = row.at > 0 ? new Date(row.at).toISOString().replace(/\.\d{3}Z$/, "Z") : "unknown";
  const lines = [
    "**Tech Evolution Tycoon crash report**",
    `- Version: ${row.version || "unknown"}`,
    `- When: ${when}`,
    `- Screen: ${row.route || "unknown"}`,
    `- World: ${row.world ? row.world.toUpperCase() : "unknown"}`,
    `- Size: ${row.screen || "unknown"}`,
    `- Times: ${row.count}`,
    `- Error: ${row.message}`,
  ];
  if (row.stack) lines.push("```", row.stack.replace(/```/g, "'''"), "```");
  return lines.join("\n");
}

// Copies text the way the WebView allows: the clipboard API, then the old
// textarea way. Returns true when it worked.
export async function copyText(text) {
  try {
    if (typeof navigator !== "undefined" && navigator.clipboard?.writeText) {
      await navigator.clipboard.writeText(text);
      return true;
    }
  } catch {
    /* fall through to the textarea copy */
  }
  try {
    const area = document.createElement("textarea");
    area.value = text;
    area.setAttribute("readonly", "");
    area.style.position = "fixed";
    area.style.opacity = "0";
    document.body.appendChild(area);
    area.select();
    const ok = document.execCommand("copy");
    area.remove();
    return !!ok;
  } catch {
    return false;
  }
}
