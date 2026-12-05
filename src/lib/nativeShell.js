import { setNativeHidden } from "@/lib/pageVisibility";
import { handleBackButton } from "@/lib/hqNav";

export { handleBackButton };

// On the installed app, Capacitor reports background/foreground and the
// hardware back button. The web build has no native bridge, so this stays a
// no-op and the tab's own visibility events keep driving audio and the
// offline budget. The same handler is exposed as window.__tetNativeBack so
// e2e can fire the phone-back path in the browser.
function attachE2eBackHook() {
  if (typeof window === "undefined") return;
  window.__tetNativeBack = (canGoBack = window.history.length > 1) => {
    handleBackButton({ exitApp() { /* web / e2e: stay on the shop floor */ } }, !!canGoBack);
  };
}
attachE2eBackHook();

export function installNativeLifecycle() {
  attachE2eBackHook();
  const cap = typeof window !== "undefined" ? window.Capacitor : undefined;
  if (!cap || typeof cap.isNativePlatform !== "function" || !cap.isNativePlatform()) return;
  import("@capacitor/app")
    .then(({ App }) => {
      App.addListener("appStateChange", ({ isActive }) => {
        setNativeHidden(!isActive);
      });
      App.addListener("backButton", ({ canGoBack }) => {
        handleBackButton(App, canGoBack);
      });
    })
    .catch(() => {
      /* the page still mutes on blur and visibilitychange */
    });
}
