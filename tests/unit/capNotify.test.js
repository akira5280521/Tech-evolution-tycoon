import { test, beforeEach } from "node:test";
import assert from "node:assert/strict";

// A fake Capacitor plugin that behaves like the real Proxy: every property,
// including `then`, is forwarded as a native call. The old capNotify code
// returned this from an async function, so `await` called then() and threw.
function fakePlugin(log) {
  const methods = {
    checkPermissions: async () => ({ display: "granted" }),
    requestPermissions: async () => ({ display: "granted" }),
    createChannel: async () => log.push("channel"),
    cancel: async () => log.push("cancel"),
    schedule: async (opts) => log.push(["schedule", opts.notifications.length]),
  };
  return new Proxy({}, {
    get(_, prop) {
      if (prop in methods) return methods[prop];
      return () => Promise.reject(new Error(`LocalNotifications.${String(prop)}() is not implemented on android`));
    },
  });
}

const store = new Map();
globalThis.window = {
  Capacitor: { isNativePlatform: () => true },
  localStorage: { getItem: (k) => store.get(k) ?? null, setItem: (k, v) => store.set(k, String(v)), removeItem: (k) => store.delete(k) },
  dispatchEvent: () => true,
};
if (typeof globalThis.CustomEvent === "undefined") globalThis.CustomEvent = class { constructor(type, init) { this.type = type; this.detail = init?.detail; } };

const cap = await import("../../src/lib/capNotify.js");

beforeEach(() => store.clear());

test("permission works with a plugin whose then() rejects, like Capacitor's proxy", async () => {
  const log = [];
  cap.setNotesLoaderForTest(async () => ({ notes: fakePlugin(log) }));
  assert.equal(await cap.requestNotifyPermission(), "granted");
  assert.equal(await cap.notificationPermission(), "granted");
  assert.ok(log.includes("channel"));
});

test("cancel runs against the plugin and never throws", async () => {
  const log = [];
  cap.setNotesLoaderForTest(async () => ({ notes: fakePlugin(log) }));
  await cap.cancelCapNotification();
  assert.ok(log.includes("cancel"));
});

test("a plugin that fails to load reports unavailable instead of throwing", async () => {
  cap.setNotesLoaderForTest(async () => {
    throw new Error("no plugin");
  });
  assert.equal(await cap.requestNotifyPermission(), "unavailable");
  assert.equal(await cap.notificationPermission(), "unavailable");
  await cap.cancelCapNotification();
  assert.match(cap.notifyFailReason(), /no plugin/);
});

test("scheduling reaches the plugin (cancel first) and does not throw", async () => {
  const { freshState } = await import("../../src/lib/playState.js");
  const log = [];
  cap.setNotesLoaderForTest(async () => ({ notes: fakePlugin(log) }));
  store.set("pc-tycoon-prefs-v1", JSON.stringify({ notifyCap: true }));
  await cap.scheduleCapNotification(freshState());
  assert.ok(log.includes("cancel"), "the old reminders are cleared before a new plan");
});
