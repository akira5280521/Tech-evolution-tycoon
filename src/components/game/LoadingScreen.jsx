import { useEffect, useLayoutEffect, useRef, useState } from "react";
import { WEB_VERSION_CODE, WEB_VERSION_NAME, formatAppVersion } from "@/lib/appVersion";
import { PREFS_EVENT, PREF_DEFAULTS, readPrefs } from "@/lib/gamePrefs";
import { loadingFacts } from "@/lib/loadingTips";
import { START_SCREEN_DIR, currentHoliday, startScreenOverlaySrc } from "@/lib/seasonal";
import { useRoomFrame } from "./roomFrame";

// Start Screen Option A (v5 SotN auto-advancing loading/title screen):
// 320x200 architectural cross-section base plate + 8px-grid pixel logo +
// 120-frame ambient motion (LCM(12, 20, 24, 15) = 120 on the shared 70 ms
// room clock) + all 8 seasonal overlays + subtle version footer.
// Auto-advances cleanly once ready (no extra tap gate); tap/click/key skips
// immediately. Holds frame 0 when Room animations are off or reduced motion
// is requested. ?start=hold or ?title=hold keeps the screen up for inspection.

const STAGE_W = 320;
const STAGE_H = 200;
const TOTAL_FRAMES = 120;
const FRAME_MS = 70;
const AUTO_ADVANCE_MS = 850;

const STRIPS = Object.freeze([
  { id: "sky", src: START_SCREEN_DIR + "/sky-strip.png", frames: 24, x: 96, y: 74, w: 128, h: 64 },
  { id: "leds", src: START_SCREEN_DIR + "/leds-strip.png", frames: 20, x: 0, y: 92, w: 320, h: 80 },
  { id: "crt", src: START_SCREEN_DIR + "/crt-strip.png", frames: 12, x: 83, y: 122, w: 36, h: 24 },
  { id: "cat", src: START_SCREEN_DIR + "/cat-strip.png", frames: 15, x: 148, y: 128, w: 24, h: 28 },
]);

const pct = (v, of) => String((v / of) * 100) + "%";

function stripPos(frame, frames) {
  if (frames <= 1) return "0% 0%";
  const step = ((frame % frames) + frames) % frames;
  return String((step / (frames - 1)) * 100) + "% 0%";
}

export default function LoadingScreen({ ready = false, hold = false, onDone } = {}) {
  const [facts] = useState(() => loadingFacts());
  const [index, setIndex] = useState(0);
  const [holiday, setHoliday] = useState(null);
  const [versionLabel, setVersionLabel] = useState(() => formatAppVersion(WEB_VERSION_NAME, WEB_VERSION_CODE));
  const { frame, ref, reduce } = useRoomFrame(true, FRAME_MS, TOTAL_FRAMES);
  const onDoneRef = useRef(onDone);
  onDoneRef.current = onDone;

  useEffect(() => {
    if (facts.length < 2) return undefined;
    const id = setInterval(() => setIndex((n) => (n + 1) % facts.length), 2800);
    return () => clearInterval(id);
  }, [facts.length]);

  useLayoutEffect(() => {
    const check = () => {
      const pref = readPrefs().christmas ?? PREF_DEFAULTS.christmas;
      setHoliday(currentHoliday(new Date(), pref));
    };
    check();
    window.addEventListener(PREFS_EVENT, check);
    window.addEventListener("popstate", check);
    return () => {
      window.removeEventListener(PREFS_EVENT, check);
      window.removeEventListener("popstate", check);
    };
  }, []);

  useEffect(() => {
    let cancel = false;
    (async () => {
      try {
        const cap = window.Capacitor;
        if (!(cap && typeof cap.isNativePlatform === "function" && cap.isNativePlatform())) return;
        const { App } = await import("@capacitor/app");
        const info = await App.getInfo();
        const next = formatAppVersion(info?.version, info?.build);
        if (!cancel) setVersionLabel(next);
      } catch {
        /* keep the web fallback already on screen */
      }
    })();
    return () => {
      cancel = true;
    };
  }, []);

  useEffect(() => {
    if (!ready || hold || typeof onDoneRef.current !== "function") return undefined;
    const id = setTimeout(() => onDoneRef.current?.(), AUTO_ADVANCE_MS);
    return () => clearTimeout(id);
  }, [ready, hold]);

  useEffect(() => {
    if (!ready || hold || typeof onDoneRef.current !== "function") return undefined;
    const onKey = (e) => {
      if (e.key === "Enter" || e.key === " " || e.key === "Escape") onDoneRef.current?.();
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [ready, hold]);

  const handleSkip = () => {
    if (ready && !hold && typeof onDone === "function") onDone();
  };

  const seasonalSrc = startScreenOverlaySrc(holiday);

  return (
    <div
      ref={ref}
      data-start-screen
      data-start-frame={String(frame)}
      data-start-reduced={reduce ? "1" : "0"}
      data-start-holiday={holiday || "none"}
      onClick={handleSkip}
      className="flex min-h-screen flex-col items-center justify-center gap-4 bg-[#0B0D18] px-3 py-4 text-center text-[var(--game-fg)] select-none"
    >
      <div
        data-start-stage
        className="relative w-full max-w-[640px] overflow-hidden border-2 border-[#353E60] bg-[#0B0D18] shadow-[0_6px_24px_rgba(11,13,24,0.85)]"
        style={{ aspectRatio: "320 / 200" }}
      >
        <img
          src={START_SCREEN_DIR + "/base.png"}
          alt="Tech Evolution Tycoon HQ workshop"
          draggable={false}
          className="pointer-events-none block h-full w-full"
          style={{ imageRendering: "pixelated" }}
        />
        {STRIPS.map((strip) => (
          <div
            key={strip.id}
            aria-hidden="true"
            data-start-strip={strip.id}
            className="pointer-events-none absolute bg-no-repeat"
            style={{
              left: pct(strip.x, STAGE_W),
              top: pct(strip.y, STAGE_H),
              width: pct(strip.w, STAGE_W),
              height: pct(strip.h, STAGE_H),
              backgroundImage: "url(" + strip.src + ")",
              backgroundSize: String(strip.frames * 100) + "% 100%",
              backgroundPosition: stripPos(frame, strip.frames),
              imageRendering: "pixelated",
            }}
          />
        ))}
        <img
          src={START_SCREEN_DIR + "/logo.png"}
          alt="Tech Evolution Tycoon"
          draggable={false}
          className="pointer-events-none absolute left-0 top-0 w-full"
          style={{ height: pct(64, STAGE_H), imageRendering: "pixelated" }}
        />
        {seasonalSrc && (
          <img
            src={seasonalSrc}
            alt=""
            aria-hidden="true"
            data-start-seasonal={holiday}
            draggable={false}
            className="pointer-events-none absolute inset-0 h-full w-full"
            style={{ imageRendering: "pixelated" }}
          />
        )}
      </div>

      <p className="font-pixel text-[0.55rem] tracking-wider text-[var(--game-muted)]">
        {ready ? (hold ? "PREVIEW MODE" : "ENTERING HQ…") : "LOADING…"}
      </p>
      <p data-loading-tip className="max-w-md font-term text-xl leading-6 text-[var(--game-fg)]">
        {facts[index]}
      </p>
      <footer data-start-version className="pt-1 font-term text-sm tracking-wide text-[var(--game-dim)] opacity-80">
        {versionLabel}
      </footer>
    </div>
  );
}
