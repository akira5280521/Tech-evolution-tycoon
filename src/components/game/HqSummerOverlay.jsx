import { useEffect, useLayoutEffect, useState } from "react";
import { PREFS_EVENT, PREF_DEFAULTS, readPrefs } from "@/lib/gamePrefs";
import {
  SUMMER_CAT_HAT_SIZE,
  SUMMER_CAT_HAT_SRC,
  SUMMER_FRAMES,
  SUMMER_LIE_HAT_SIZE,
  SUMMER_LIE_HAT_SRC,
  SUMMER_SIZES,
  SUMMER_STEP_MS,
  summerBenchCatPose,
  summerLieHatAt,
  summerLobbyHatPos,
  summerOn,
  summerOverlaySrc,
  summerSitHatAt,
} from "@/lib/seasonal";
import { ROOM_CATS } from "@/lib/roomCast";
import { useRoomFrame } from "./roomFrame";

// Transparent July 4th / Summer overlay for the HQ Lobby (G), B1 Archives &
// Museum, 5F Executive Suite, 2F R&D Lab and 3F Workbench. Same layering as
// HqChristmasOverlay: a separate layer over the room picture and its prop /
// motion layers, never taking taps (pointer-events-none).
//
// Shown by lib/seasonal.js summerOn(): Auto = Jul 1-31 on the local calendar,
// the Settings "Holiday decorations" choice (Auto / On / Off), ?summer=on|off,
// and never while the Christmas overlay is showing.
// A few sparkle pixels twinkle in place through frames a-d every ~0.95 s on
// the shared room clock and hold frame a when Room animations are off or the
// phone asks for reduced motion.
//
// Cat hats follow src/lib/roomCast.js. On the Lobby the hat is a separate
// sprite placed per decade; on B1, 5F and 2F the cat is painted into the room
// picture, so its hat is baked into the overlay. The 3F bench cats are room
// layers that appear with progress, so the bench passes the drawn cat sprite
// and the hat is only placed when that cat is on screen.

function useSummerOn() {
  const [on, setOn] = useState(false);
  useLayoutEffect(() => {
    const check = () => setOn(summerOn(new Date(), readPrefs().christmas ?? PREF_DEFAULTS.christmas));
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

function Hat({ src, at, size, w, h, tag }) {
  return (
    <img
      src={src}
      alt=""
      width={size.w}
      height={size.h}
      draggable={false}
      data-summer-cat-hat={tag}
      className="pixel-art absolute block"
      style={{
        left: pct(at.x, w),
        top: pct(at.y, h),
        width: pct(size.w, w),
        height: pct(size.h, h),
      }}
    />
  );
}

export default function HqSummerOverlay({ floor, decade, benchCat = null }) {
  const on = useSummerOn();
  // Hooks run in the same order whether or not the overlay shows.
  const { frame, ref, reduce } = useRoomFrame(on, SUMMER_STEP_MS, SUMMER_FRAMES.length);
  const size = SUMMER_SIZES[floor];
  useEffect(() => {
    if (!on) return;
    for (let i = 1; i < SUMMER_FRAMES.length; i += 1) {
      const img = new Image();
      img.src = summerOverlaySrc(floor, i);
    }
  }, [on, floor]);
  if (!on || !size) return null;
  const { w, h } = size;
  const f = reduce ? 0 : frame;
  const lobbyHat = floor === "lobby" ? summerLobbyHatPos(Number(decade)) : null;
  const pose = floor === "3f" ? summerBenchCatPose(benchCat) : null;
  const benchHat = pose === "sit" ? summerSitHatAt(ROOM_CATS["3f"]) : pose === "lie" ? summerLieHatAt(ROOM_CATS["3f-start"]) : null;
  return (
    <span
      ref={ref}
      aria-hidden="true"
      data-summer-overlay={floor}
      data-summer-frame={SUMMER_FRAMES[f] ?? "a"}
      data-summer-still={reduce ? "1" : undefined}
      className="pointer-events-none absolute inset-0 block"
    >
      <img
        src={summerOverlaySrc(floor, f)}
        alt=""
        width={w}
        height={h}
        draggable={false}
        className="pixel-art absolute inset-0 block h-full w-full"
      />
      {lobbyHat && <Hat src={SUMMER_CAT_HAT_SRC} at={lobbyHat} size={SUMMER_CAT_HAT_SIZE} w={w} h={h} tag={decade} />}
      {benchHat && (
        <Hat
          src={pose === "lie" ? SUMMER_LIE_HAT_SRC : SUMMER_CAT_HAT_SRC}
          at={benchHat}
          size={pose === "lie" ? SUMMER_LIE_HAT_SIZE : SUMMER_CAT_HAT_SIZE}
          w={w}
          h={h}
          tag={"3f-" + pose}
        />
      )}
    </span>
  );
}
