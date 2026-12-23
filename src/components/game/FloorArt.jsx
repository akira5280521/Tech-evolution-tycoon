import { useEffect, useMemo, useRef, useState } from "react";
import { hqFloorArt } from "@/lib/hqArt";
import { HQ_ROOM_LAYERS, layerFrame, layeredRoom, nextRoomView, roomLayers, roomLoop, selectionKey } from "@/lib/hqFill";
import { archiveSummary, archiveWaiting } from "@/lib/archiveRoom";
import { PREFS_EVENT, readPrefs } from "@/lib/gamePrefs";
import { StripLayer } from "./RoomStrip";
import { useRoomFrame } from "./roomFrame";
import { playerYear } from "@/lib/research";
import { useGameState } from "./GameState";
import HqChristmasOverlay from "./HqChristmasOverlay";
import HqSeasonalOverlay from "./HqSeasonalOverlay";
import HqSpringOverlay from "./HqSpringOverlay";
import HqSummerOverlay from "./HqSummerOverlay";
import HqQ4Overlay from "./HqQ4Overlay";

const frame = "border-2 border-[var(--game-border-strong)]";

// A layered room (B2, 1F, 4F): the 360x200 shell with its prop layers on top,
// cropped like the single pictures (object-cover, 50% 70%). The layers only
// change when the fill tier or room state changes (B2 and 1F also hold each
// look at least 2 s, lib/hqFill.js), and the box has a fixed height, so
// nothing below it moves.
//
// Layers with frames (the B2 worker, cat and forklift lamp; the 1F fire,
// firelight, moulds and stoking worker) are strips on the shared room clock.
// It runs only while one of them is on show, and holds frame 0 (the still
// picture) off-screen, in the background, under a sheet, for reduced motion
// and with Room animations off.
// B1's reader: is something new waiting? Museum exhibits not yet opened and
// cards earned since Progress was last opened, from prefs (read in effects
// only), checked again when the save or the prefs change.
function useArchiveWaiting(on, state) {
  const [waiting, setWaiting] = useState(false);
  const summary = on ? archiveSummary(state) : null;
  const key = summary ? `${summary.cardCount}:${summary.foundExhibits.length}` : "";
  const latest = useRef(summary);
  latest.current = summary;
  useEffect(() => {
    if (!on) return undefined;
    const check = () => setWaiting(archiveWaiting(latest.current, readPrefs()));
    check();
    window.addEventListener(PREFS_EVENT, check);
    return () => window.removeEventListener(PREFS_EVENT, check);
  }, [on, key]);
  return on && waiting;
}

// Also the 4F AI WING on the cluster's facility page (FacilityRoom.jsx):
// framed false drops the HQ card border so the room fills its banner.
export function LayeredRoom({ floor, room, state, className, framed = true }) {
  const view = useRef(null);
  const waiting = useArchiveWaiting(room === "b1", state);
  const next = nextRoomView(room, state, view.current, Date.now(), { waiting });
  useEffect(() => {
    view.current = next;
  });
  const sel = next.sel;
  const key = selectionKey(sel);
  const layers = useMemo(() => roomLayers(room, sel), [room, key]);
  const moving = layers.some((l) => l.frames > 1);
  const loop = useMemo(() => roomLoop(room), [room]);
  const { frame, ref, reduce } = useRoomFrame(moving, undefined, Math.max(2, loop));
  const info = HQ_ROOM_LAYERS[room];
  return (
    <div
      ref={ref}
      data-room-moving={moving ? "1" : "0"}
      data-room-layers={room}
      data-fill-tier={sel.tier ?? undefined}
      data-refining={sel.refining === undefined ? undefined : sel.refining ? "1" : "0"}
      data-machine-family={sel.family}
      data-machine-lamps={sel.led}
      data-room-state={key}
      data-archive-waiting={room === "b1" ? (sel.waiting ? "1" : "0") : undefined}
      className={`relative w-full overflow-hidden ${framed ? frame : ""} ${className}`}
    >
      <div className="absolute inset-x-0 top-[70%] aspect-[360/200] -translate-y-[70%]">
        <img src={info.shell} alt="" width={360} height={200} data-floor-art={floor} className="pixel-art absolute inset-0 h-full w-full" />
        {layers.map((l) => {
          const name = l.src.split("/").pop().replace(".png", "");
          const style = { left: `${(l.x / 360) * 100}%`, top: `${(l.y / 200) * 100}%`, width: `${(l.w / 360) * 100}%`, height: `${(l.h / 200) * 100}%` };
          if (l.frames > 1) {
            return <StripLayer key={l.src} src={l.src} frames={l.frames} frame={layerFrame(l, frame, reduce)} reduce={reduce} data-room-layer={name} style={style} />;
          }
          return <img key={l.src} src={l.src} alt="" width={l.w} height={l.h} data-room-layer={name} className="pixel-art absolute" style={style} />;
        })}
        {/* December HQ holiday decorations on 2F and B1: separate transparent layer over the prop layers. */}
        {(room === "2f" || room === "b1") && <HqChristmasOverlay floor={room} />}
        {(room === "2f" || room === "b1") && <HqSeasonalOverlay floor={room} />}
        {/* Spring / Easter decorations on 2F, B1 and 5F: separate transparent layer. */}
        {(room === "2f" || room === "b1" || room === "5f") && <HqSpringOverlay room={room} />}
        {/* July HQ summer decorations on B1, 5F and 2F: separate transparent layer over the prop layers. */}
        {(room === "b1" || room === "5f" || room === "2f") && <HqSummerOverlay floor={room} />}
        {/* October / November HQ holiday decorations on 2F and B1. */}
        {(room === "2f" || room === "b1") && <HqQ4Overlay room={room} />}
        {/* 5F Executive Suite: December string lights + Santa hat, and the
            October / November overlays (separate transparent layers). */}
        {room === "5f" && <HqQ4Overlay room="5f" xmasExtra />}
        {room === "5f" && <HqQ4Overlay room="5f" />}
      </div>
    </div>
  );
}

// The room picture for an HQ floor: a fixed-height strip (no layout jump while
// it loads), cropped to the middle of the 360x200 room.
export default function FloorArt({ floor, className = "h-24" }) {
  const { state } = useGameState();
  const room = layeredRoom(floor);
  if (room) return <LayeredRoom floor={floor} room={room} state={state} className={className} />;
  const src = hqFloorArt(floor, playerYear(state) || undefined);
  if (!src) return null;
  if (floor === "boost") {
    // 5F Executive Suite: the same single picture, in the layered rooms' crop
    // box (same 360x200 at 50% 70%), so the Q1 seasonal overlay lines up.
    return (
      <div className={`relative w-full overflow-hidden ${frame} ${className}`}>
        <div className="absolute inset-x-0 top-[70%] aspect-[360/200] -translate-y-[70%]">
          <img src={src} alt="" width={360} height={200} data-floor-art={floor} className="pixel-art absolute inset-0 h-full w-full" />
          <HqSeasonalOverlay floor="5f" />
          {/* Spring / Easter decorations on the 5F Executive Suite: same separate layer. */}
          <HqSpringOverlay room="5f" />
          {/* July HQ summer decorations on the 5F Executive Suite: same separate layer. */}
          <HqSummerOverlay floor="5f" />
          {/* 5F December string lights + Santa hat, and October / November overlays. */}
          <HqQ4Overlay room="5f" xmasExtra />
          <HqQ4Overlay room="5f" />
        </div>
      </div>
    );
  }
  return (
    <img
      src={src}
      alt=""
      width={360}
      height={200}
      data-floor-art={floor}
      className={`pixel-art w-full ${frame} object-cover [object-position:50%_70%] ${className}`}
    />
  );
}
