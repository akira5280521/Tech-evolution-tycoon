import { createContext, useCallback, useContext, useEffect, useMemo, useState } from "react";
import { useGame } from "@/hooks/useGame";
import { PREFS_EVENT, readPrefs } from "@/lib/gamePrefs";
import { setNumberFormat } from "@/lib/gameConfig";
import { applyAudioPrefs } from "@/lib/sfx";
import CloudSync from "./CloudSync";
import LoadingScreen from "./LoadingScreen";
import { WhatsNewGate } from "./WhatsNew";
import { RestartOfferGate } from "./RestartOffer";
import { SaveTroubleGate } from "./SaveTrouble";
import TapFeedback from "./TapFeedback";

const GameContext = createContext(null);

let sessionStartDone = false;

function startScreenQueryMode() {
  if (typeof window === "undefined") return null;
  let s = window.location.search || "";
  const hash = window.location.hash || "";
  const q = hash.indexOf("?");
  if (!s && q >= 0) s = hash.slice(q);
  if (!s) return null;
  try {
    const params = new URLSearchParams(s.replace(/^[^?]*\?/, ""));
    const raw = (params.get("start") ?? params.get("title") ?? "").trim().toLowerCase();
    if (raw === "hold" || raw === "skip") return raw;
    return null;
  } catch {
    return null;
  }
}

function applyDisplay(prefs) {
  if (typeof document === "undefined") return;
  const root = document.documentElement;
  root.dataset.text = prefs.textSize === "large" || prefs.textSize === "xl" ? prefs.textSize : "normal";
  root.dataset.contrast = prefs.contrast ? "high" : "off";
  root.dataset.colorblind = prefs.colorblind ? "on" : "off";
  setNumberFormat(prefs.numberFormat);
}

export function GameStateProvider({ children }) {
  const game = useGame();
  const [startMode] = useState(() => startScreenQueryMode());
  const [startDone, setStartDone] = useState(() => sessionStartDone || startMode === "skip");
  // Display prefs (number format, text size, contrast) are read in the
  // effect below, never while drawing. It runs before the game screens first
  // draw (they wait for the save to load), and a change gives the screens a
  // new context value so they redraw at once.
  const [prefsTick, setTick] = useState(0);
  const api = useMemo(() => ({ ...game, prefsTick }), [game, prefsTick]);
  useEffect(() => {
    const apply = () => {
      const prefs = readPrefs();
      applyDisplay(prefs);
      applyAudioPrefs(prefs);
      setTick((n) => n + 1);
    };
    apply();
    window.addEventListener(PREFS_EVENT, apply);
    return () => window.removeEventListener(PREFS_EVENT, apply);
  }, []);
  const finishStart = useCallback(() => {
    sessionStartDone = true;
    setStartDone(true);
  }, []);
  const holdStart = startMode === "hold";
  if (!api.ready || holdStart || !startDone) {
    return <LoadingScreen ready={api.ready} hold={holdStart} onDone={finishStart} />;
  }
  return (
    <GameContext.Provider value={api}>
      {children}
      <CloudSync game={api} />
      <WhatsNewGate />
      <RestartOfferGate game={api} />
      <SaveTroubleGate game={api} />
      <TapFeedback />
    </GameContext.Provider>
  );
}

export function useGameState() {
  const api = useContext(GameContext);
  if (!api) throw new Error("useGameState must be used inside GameStateProvider");
  return api;
}
