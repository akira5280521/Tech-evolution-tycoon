import { useEffect, useLayoutEffect, useState } from "react";
import { PREFS_EVENT, PREF_DEFAULTS, readPrefs } from "@/lib/gamePrefs";
import {
  SEASON_FRAMES,
  SEASON_ROOM_SIZE,
  SEASON_STEP_MS,
  activeSeason,
  lobbyCatSpotId,
  seasonCatPropAt,
  seasonOverlaySrc,
} from "@/lib/seasonal";
import { useRoomFrame } from "./roomFrame";

// Q1 seasonal overlays (draft, Dec 23, 2026): New Year's, Valentine's Day and
// St. Patrick's Day. A separate transparent layer over the room picture and
// its prop / motion layers, like the December HqChristmasOverlay; no base room
// PNG, LedLayer or lamp is touched. It never takes taps (pointer-events-none).
//
// Shown by lib/seasonal.js activeSeason(): Auto = the holiday's date window on
// the local calendar, Settings HOLIDAY DECORATIONS Off hides it, and
// ?season=newyear|valentine|patrick|off is the dev / tester check.
// Garlands and sparkles cycle frames a-d every ~0.95 s on the shared room
// clock and hold frame a when Room animations are off or the phone asks for
// reduced motion. Cat props (party hat, heart bow, green top hat) are placed
// from the shared roomCast.js 0.5x cat spots.

function useActiveSeason() {
  const [season, setSeason] = useState(null);
  useLayoutEffect(() => {
    const check = () => setSeason(activeSeason(new Date(), readPrefs().christmas ?? PREF_DEFAULTS.christmas));
    check();
    window.addEventListener(PREFS_EVENT, check);
    window.addEventListener("popstate", check);
    return () => {
      window.removeEventListener(PREFS_EVENT, check);
      window.removeEventListener("popstate", check);
    };
  }, []);
  return season;
}

const pct = (v, of) => String((v / of) * 100) + "%";

// catSpot: a ROOM_CATS id, or null for no cat prop (3F with no cat yet).
export default function HqSeasonalOverlay({ floor, decade, catSpot }) {
  const season = useActiveSeason();
  const { frame, ref, reduce } = useRoomFrame(!!season, SEASON_STEP_MS, SEASON_FRAMES.length);
  const size = SEASON_ROOM_SIZE[floor];
  useEffect(() => {
    if (!season) return;
    for (let i = 1; i < SEASON_FRAMES.length; i += 1) {
      const img = new Image();
      img.src = seasonOverlaySrc(season, floor, i);
    }
  }, [season, floor]);
  if (!season || !size) return null;
  const { w, h } = size;
  const f = reduce ? 0 : frame;
  const spot = floor === "lobby" ? lobbyCatSpotId(decade) : catSpot === undefined ? floor : catSpot;
  const prop = spot ? seasonCatPropAt(season, spot) : null;
  return (
    <span
      ref={ref}
      aria-hidden="true"
      data-season-overlay={floor}
      data-season={season}
      data-season-frame={SEASON_FRAMES[f] ?? "a"}
      data-season-still={reduce ? "1" : undefined}
      className="pointer-events-none absolute inset-0 block"
    >
      <img
        src={seasonOverlaySrc(season, floor, f)}
        alt=""
        width={w}
        height={h}
        draggable={false}
        className="pixel-art absolute inset-0 block h-full w-full"
      />
      {prop && (
        <img
          src={prop.src}
          alt=""
          width={prop.w}
          height={prop.h}
          draggable={false}
          data-season-cat-prop={spot}
          className="pixel-art absolute block"
          style={{
            left: pct(prop.x, w),
            top: pct(prop.y, h),
            width: pct(prop.w, w),
            height: pct(prop.h, h),
          }}
        />
      )}
    </span>
  );
}
