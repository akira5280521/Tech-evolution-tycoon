import { useEffect, useLayoutEffect, useState } from "react";
import { PREFS_EVENT, PREF_DEFAULTS, readPrefs } from "@/lib/gamePrefs";
import {
  CAT_HATS,
  SEASON_FRAMES,
  Q4_ROOM_SIZE,
  SEASON_STEP_MS,
  activeHoliday,
  catHatPos,
  roomCatSpots,
  seasonOverlaySrc,
} from "@/lib/seasonal";
import { useRoomFrame } from "./roomFrame";

// Q4 seasonal overlay (Andrew, Dec 23, 2026): Halloween (October) and
// Thanksgiving / Autumn (November) decorations on the HQ Lobby (G), B1
// Archives, 5F Executive Suite, 2F R&D Lab and 3F Workbench, plus the
// December string lights on 5F and 3F (xmasExtra), which the December
// overlay never covered. A separate transparent layer over the room picture,
// like HqChristmasOverlay; it never takes taps (pointer-events-none).
//
// Cat hats (witch hat, pilgrim hat, and the Santa hat on 5F / 3F) are placed
// from the shared roomCast.js 0.5x cat spots. The garland bulbs twinkle and
// the jack-o'-lanterns and candles flicker through frames a-d on the shared
// room clock, and hold frame a when Room animations are off or the phone
// asks for reduced motion. Nothing pans.

function useActiveHoliday() {
  const [holiday, setHoliday] = useState(null);
  useLayoutEffect(() => {
    const check = () => setHoliday(activeHoliday(new Date(), readPrefs().christmas ?? PREF_DEFAULTS.christmas));
    check();
    window.addEventListener(PREFS_EVENT, check);
    window.addEventListener("popstate", check);
    return () => {
      window.removeEventListener(PREFS_EVENT, check);
      window.removeEventListener("popstate", check);
    };
  }, []);
  return holiday;
}

const pct = (v, of) => String((v / of) * 100) + "%";

export default function HqQ4Overlay({ room, decade, benchPose, xmasExtra = false }) {
  const active = useActiveHoliday();
  const holiday = xmasExtra ? (active === "christmas" ? "christmas" : null) : active === "halloween" || active === "thanksgiving" ? active : null;
  const on = !!holiday && !!Q4_ROOM_SIZE[room];
  const { frame, ref, reduce } = useRoomFrame(on, SEASON_STEP_MS, SEASON_FRAMES.length);
  useEffect(() => {
    if (!on) return;
    for (let i = 1; i < SEASON_FRAMES.length; i += 1) {
      const img = new Image();
      img.src = seasonOverlaySrc(holiday, room, i);
    }
  }, [on, holiday, room]);
  if (!on) return null;
  const { w, h } = Q4_ROOM_SIZE[room];
  const f = reduce ? 0 : frame;
  const hat = CAT_HATS[holiday];
  const hats = roomCatSpots(room, Number(decade), benchPose)
    .map(({ id, spot }) => ({ id, at: catHatPos(spot, holiday) }))
    .filter((e) => e.at);
  return (
    <span
      ref={ref}
      aria-hidden="true"
      data-season-overlay={room}
      data-season-holiday={holiday}
      data-season-frame={SEASON_FRAMES[f] ?? "a"}
      data-season-still={reduce ? "1" : undefined}
      className="pointer-events-none absolute inset-0 block"
    >
      <img
        src={seasonOverlaySrc(holiday, room, f)}
        alt=""
        width={w}
        height={h}
        draggable={false}
        className="pixel-art absolute inset-0 block h-full w-full"
      />
      {hats.map(({ id, at }) => (
        <img
          key={id}
          src={hat.src}
          alt=""
          width={at.w}
          height={at.h}
          draggable={false}
          data-season-cat-hat={id}
          className="pixel-art absolute block"
          style={{ left: pct(at.x, w), top: pct(at.y, h), width: pct(at.w, w), height: pct(at.h, h) }}
        />
      ))}
    </span>
  );
}
