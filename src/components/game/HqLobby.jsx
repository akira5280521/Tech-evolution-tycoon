import { useCallback, useRef, useState } from "react";
import { LOBBY_FULL_ROWS, LOBBY_GROW_MS, LOBBY_GROW_STEPS, LOBBY_REST_ROWS, lobbyFor, lobbyWindowPct, pickedFloor } from "@/lib/hqLobby";
import { useGameState } from "./GameState";
import { useReducedMotion, useRoomFrame } from "./roomFrame";
import { StripLayer } from "./RoomStrip";
import { LOBBY_LOOP, lobbyFrame, lobbyMotionFor } from "@/lib/hqLobbyMotion";
import HqChristmasOverlay from "./HqChristmasOverlay";
import HqSeasonalOverlay from "./HqSeasonalOverlay";
import HqSpringOverlay from "./HqSpringOverlay";
import HqSummerOverlay from "./HqSummerOverlay";
import HqQ4Overlay from "./HqQ4Overlay";

// The replayed click must pass the capture handler of whichever HqLobby is
// mounted when it lands (the HQ page can remount in its first moments after
// you arrive), so the flag lives here, not in a ref.
let letThrough = false;

// The lobby on HQ's ground floor, between 1F and B1. Tap the picture to look up at the ceiling and
// sign, or tap a floor: the lobby grows, the floor you picked lights up, and
// then you go in. With Reduce motion (or ROOM ANIMATIONS off) the picture
// never grows and a floor opens at once.
export function useHqLobby() {
  const reduce = useReducedMotion();
  const [open, setOpen] = useState(false);
  const [picked, setPicked] = useState(null);
  const going = useRef(false);   // a floor tap is waiting for the grow to finish

  const toggle = useCallback(() => {
    if (reduce || going.current) return;
    setPicked(null);
    setOpen((o) => !o);
  }, [reduce]);

  // Capture phase on the floors: the first tap on a floor link grows the lobby,
  // then replays the same click so the router and its handlers run as before.
  const onClickCapture = useCallback((e) => {
    if (letThrough) {
      letThrough = false;
      return;
    }
    const link = e.target?.closest?.("a[href]");
    if (!link || reduce) return;
    if (open && !going.current) return;   // already looking up: just go
    e.preventDefault();
    e.stopPropagation();
    if (going.current) return;
    going.current = true;
    setPicked(pickedFloor(link));
    setOpen(true);
    // Not cleared on unmount: if the page remounts during the grow, the tap
    // still goes through (by href), and if you left HQ there is nothing to find.
    const href = link.getAttribute("href");
    setTimeout(() => {
      going.current = false;
      const target = link.isConnected ? link : document.querySelector(`[data-hq-floors] a[href="${href}"]`);
      if (!target) return;
      letThrough = true;
      target.click();
      letThrough = false;
    }, LOBBY_GROW_MS);
  }, [open, reduce]);

  return { open, picked, reduce, toggle, onClickCapture };
}

export default function HqLobby({ lobby }) {
  const { state } = useGameState();
  const { era, decade, src } = lobbyFor(state);
  // Decade motion (lib/hqLobbyMotion.js): the cat, the floor indicator, the
  // clock and the door glass. Frame 0 is the picture itself; the shared room
  // clock holds it off-screen, in the background, under a sheet, for reduced
  // motion and with Room animations off.
  const motion = lobbyMotionFor(state);
  const { frame, ref: motionRef, reduce: still } = useRoomFrame(motion.length > 0, undefined, LOBBY_LOOP);
  const rows = lobby.open ? LOBBY_FULL_ROWS : LOBBY_REST_ROWS;
  const ms = lobby.reduce ? 0 : LOBBY_GROW_MS;
  return (
    <section data-hq-lobby data-lobby-era={era} data-lobby-open={lobby.open ? "" : undefined}>
      <button
        type="button"
        data-lobby-toggle
        onClick={lobby.toggle}
        aria-expanded={lobby.open}
        aria-label={`Company lobby, ${era} style. Tap to look up at the ceiling and the sign.`}
        className="mx-auto block w-[364px] max-w-full border-2 border-[var(--game-border-strong)] bg-[#0d0b1e] p-0 shadow-[4px_4px_0_0_#000]"
      >
        {/* The frame is 360 px of picture + the border, so the art draws at 1x
            on a phone (whole device pixels at 2x and 3x) and never at the
            1.07x of a full-width strip. The window box is as wide as the art
            and as tall as the rows showing: percent padding is rows / 360 of
            the width, so the pixels stay square and the art stays pinned to
            the floor while the ceiling slides in. */}
        <span
          data-lobby-window
          data-lobby-rows={rows}
          className="relative block w-full overflow-hidden"
          style={{ paddingTop: `${lobbyWindowPct(rows)}%`, transition: ms ? `padding-top ${ms}ms steps(${LOBBY_GROW_STEPS}, end)` : "none" }}
        >
          <img
            key={src}
            src={src}
            alt=""
            width={360}
            height={240}
            draggable={false}
            data-lobby-art={era}
            className="pixel-art absolute inset-x-0 bottom-0 block h-auto w-full max-w-none"
          />
          <span
            ref={motionRef}
            data-lobby-motion={era}
            aria-hidden="true"
            className="pointer-events-none absolute inset-x-0 bottom-0 block w-full"
            style={{ aspectRatio: "360 / 240" }}
          >
            {motion.map((l) => (
              <StripLayer
                key={l.src}
                src={l.src}
                frames={l.frames}
                frame={lobbyFrame(l, frame, still)}
                reduce={still}
                data-lobby-layer={l.name}
                style={{ position: "absolute", left: `${(l.x / 360) * 100}%`, top: `${(l.y / 240) * 100}%`, width: `${(l.w / 360) * 100}%`, height: `${(l.h / 240) * 100}%` }}
              />
            ))}
            {/* December HQ holiday decorations: separate transparent layer over the motion strips. */}
            <HqChristmasOverlay floor="lobby" decade={decade} />
            {/* Q1 seasonal overlays (New Year's, Valentine's, St. Patrick's): same separate layer. */}
            <HqSeasonalOverlay floor="lobby" decade={decade} />
            {/* Spring / Easter decorations: separate transparent layer, same spot. */}
            <HqSpringOverlay room="lobby" decade={decade} />
            {/* July HQ summer decorations: separate transparent layer, hidden while Christmas shows. */}
            <HqSummerOverlay floor="lobby" decade={decade} />
            {/* October / November HQ holiday decorations: separate transparent layer. */}
            <HqQ4Overlay room="lobby" decade={decade} />
          </span>
        </span>
      </button>
    </section>
  );
}
