import { useEffect, useLayoutEffect, useState } from "react";
import { PREFS_EVENT, PREF_DEFAULTS, readPrefs } from "@/lib/gamePrefs";
import {
  LOBBY_CAT_HAT_SIZE,
  XMAS_FRAMES,
  XMAS_LOBBY_HAT_SRC,
  XMAS_STEP_MS,
  christmasOn,
  lobbyCatHatPos,
  xmasOverlaySrc,
} from "@/lib/seasonal";
import { useRoomFrame } from "./roomFrame";

// Transparent Christmas overlay for the HQ Lobby (G), 2F R&D Lab and B1
// Archives & Museum (Andrew, Dec 21, 2026). It is a separate layer drawn over
// the room picture and its prop / motion layers; no base room PNG, LedLayer
// or SHORT lamp is touched. It never takes taps (pointer-events-none).
//
// Shown by lib/seasonal.js: Auto = Dec 1-31 on the local calendar, the
// Settings "Holiday decorations" choice (Auto / On / Off), and ?xmas=on|off.
// The string lights, mini-lights and tree bulbs cycle frames a-d every
// ~0.95 s on the shared room clock and hold frame a when Room animations are
// off or the phone asks for reduced motion.

const SIZES = { lobby: [360, 240], "2f": [360, 200], b1: [360, 200] };

// Is the overlay on? Read after mount (storage and the URL are never read
// while drawing on the server), and again when Settings change.
function useChristmasOn() {
  const [on, setOn] = useState(false);
  useLayoutEffect(() => {
    const check = () => setOn(christmasOn(new Date(), readPrefs().christmas ?? PREF_DEFAULTS.christmas));
    check();
    window.addEventListener(PREFS_EVENT, check);
    window.addEventListener("popstate", check);
    return () => {
      window.removeEventListener(PREFS_EVENT, check);
      window.removeEventListener("popstate", check);
    };
  }, []);
  return on;
}

const pct = (v, of) => String((v / of) * 100) + "%";

export default function HqChristmasOverlay({ floor, decade }) {
  const on = useChristmasOn();
  // Hooks run in the same order whether or not the overlay shows.
  const { frame, ref, reduce } = useRoomFrame(on, XMAS_STEP_MS, XMAS_FRAMES.length);
  const size = SIZES[floor];
  useEffect(() => {
    if (!on) return;
    // Warm the other twinkle frames so the first blink does not flicker.
    for (let i = 1; i < XMAS_FRAMES.length; i += 1) {
      const img = new Image();
      img.src = xmasOverlaySrc(floor, i);
    }
  }, [on, floor]);
  if (!on || !size) return null;
  const [w, h] = size;
  const f = reduce ? 0 : frame;
  const hat = floor === "lobby" ? lobbyCatHatPos(Number(decade)) : null;
  return (
    <span
      ref={ref}
      aria-hidden="true"
      data-xmas-overlay={floor}
      data-xmas-frame={XMAS_FRAMES[f] ?? "a"}
      data-xmas-still={reduce ? "1" : undefined}
      className="pointer-events-none absolute inset-0 block"
    >
      <img
        src={xmasOverlaySrc(floor, f)}
        alt=""
        width={w}
        height={h}
        draggable={false}
        className="pixel-art absolute inset-0 block h-full w-full"
      />
      {hat && (
        <img
          src={XMAS_LOBBY_HAT_SRC}
          alt=""
          width={LOBBY_CAT_HAT_SIZE.w}
          height={LOBBY_CAT_HAT_SIZE.h}
          draggable={false}
          data-xmas-cat-hat={decade}
          className="pixel-art absolute block"
          style={{
            left: pct(hat.x, w),
            top: pct(hat.y, h),
            width: pct(LOBBY_CAT_HAT_SIZE.w, w),
            height: pct(LOBBY_CAT_HAT_SIZE.h, h),
          }}
        />
      )}
    </span>
  );
}
