import { useLayoutEffect, useState } from "react";
import { PREFS_EVENT, PREF_DEFAULTS, readPrefs } from "@/lib/gamePrefs";
import {
  SPRING_EARS_LIE_SRC,
  SPRING_EARS_SRC,
  SPRING_ROOMS,
  benchSpringEars,
  lobbySpringEarsPos,
  springEarsAt,
  springOn,
  springOverlaySrc,
} from "@/lib/seasonal";
import { ROOM_CATS } from "@/lib/roomCast";

// Spring / Easter overlay (draft for review): a separate transparent layer
// drawn over the room picture and its prop / motion layers, like the December
// HqChristmasOverlay. No base room PNG, LedLayer or SHORT lamp is touched, and
// it never takes taps (pointer-events-none).
//
// Shown by lib/seasonal.js springOn(): Auto = Mar 20 - Apr 30 on the local
// calendar, the Settings "Holiday decorations" choice, ?spring=on|off, and it
// steps aside while the December overlay is on. The art is static, so there is
// no clock: reduced motion and Room animations off show the same single frame.

function useSpringOn() {
  const [on, setOn] = useState(false);
  useLayoutEffect(() => {
    const check = () =>
      setOn(
        springOn(new Date(), readPrefs().christmas ?? PREF_DEFAULTS.christmas),
      );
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

// room: lobby | b1 | 2f | 5f | 3f. decade: lobby decade. catSprite: the 3F
// bench cat sprite on show (null when the bench has no cat yet).
export default function HqSpringOverlay({ room, decade, catSprite = null }) {
  const on = useSpringOn();
  const size = SPRING_ROOMS[room];
  if (!on || !size) return null;
  const { w, h } = size;
  let ears = null;
  if (room === "lobby") ears = lobbySpringEarsPos(Number(decade));
  else if (room === "3f") ears = benchSpringEars(catSprite);
  else if (ROOM_CATS[room]) ears = springEarsAt(ROOM_CATS[room]);
  return (
    <span
      aria-hidden="true"
      data-spring-overlay={room}
      data-spring-frame="a"
      className={`pointer-events-none absolute block inset-0`}
    >
      <img
        src={springOverlaySrc(room)}
        alt=""
        width={w}
        height={h}
        draggable={false}
        className="pixel-art absolute inset-0 block h-full w-full"
      />
      {ears && (
        <img
          src={ears.lie ? SPRING_EARS_LIE_SRC : SPRING_EARS_SRC}
          alt=""
          width={ears.w}
          height={ears.h}
          draggable={false}
          data-spring-cat-ears={room === "lobby" ? decade : room}
          className="pixel-art absolute block"
          style={{
            left: pct(ears.x, w),
            top: pct(ears.y, h),
            width: pct(ears.w, w),
            height: pct(ears.h, h),
          }}
        />
      )}
    </span>
  );
}
