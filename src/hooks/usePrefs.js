import { useLayoutEffect, useState } from "react";
import { PREFS_EVENT, PREF_DEFAULTS, readPrefs } from "@/lib/gamePrefs";

// The phone settings, kept up to date when they change. Storage is read in a
// layout effect (before the first paint, so no flash of the defaults), never
// while drawing or in a useState initialiser (AGENTS.md; audit Dec 5, 2026).
export function usePrefs() {
  const [prefs, setPrefs] = useState(PREF_DEFAULTS);
  useLayoutEffect(() => {
    const read = () => setPrefs(readPrefs());
    read();
    window.addEventListener(PREFS_EVENT, read);
    return () => window.removeEventListener(PREFS_EVENT, read);
  }, []);
  return prefs;
}
