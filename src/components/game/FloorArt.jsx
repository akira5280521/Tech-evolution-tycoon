import { useEffect, useMemo, useState } from "react";
import { hqFloorArt } from "@/lib/hqArt";
import { HQ_ROOM_LAYERS } from "@/lib/hqLayers";
import { layeredRoom, roomLayers, roomSelection, selectionKey } from "@/lib/hqFill";
import { playerYear } from "@/lib/research";
import { useGameState } from "./GameState";

const frame = "border-2 border-[var(--game-border-strong)]";

// A layered room (B2, 1F, 4F): the 360x200 shell with its prop layers on top,
// cropped like the single pictures (object-cover, 50% 70%). The layers only
// change when the fill tier or room state changes, and the box has a fixed
// height, so nothing below it moves.
function LayeredRoom({ floor, room, state, className }) {
  const [held, setHeld] = useState(null);
  const sel = roomSelection(room, state, held);
  const key = selectionKey(sel);
  useEffect(() => {
    if (!held || selectionKey(held) !== key) setHeld(sel);
  }, [key]);
  const layers = useMemo(() => roomLayers(room, sel), [room, key]);
  const info = HQ_ROOM_LAYERS[room];
  return (
    <div
      data-room-layers={room}
      data-fill-tier={sel.tier ?? undefined}
      data-refining={sel.refining === undefined ? undefined : sel.refining ? "1" : "0"}
      data-machine-family={sel.family}
      data-machine-lamps={sel.led}
      data-room-state={key}
      className={`relative w-full overflow-hidden ${frame} ${className}`}
    >
      <div className="absolute inset-x-0 top-[70%] aspect-[360/200] -translate-y-[70%]">
        <img src={info.shell} alt="" width={360} height={200} data-floor-art={floor} className="pixel-art absolute inset-0 h-full w-full" />
        {layers.map((l) => (
          <img
            key={l.src}
            src={l.src}
            alt=""
            width={l.w}
            height={l.h}
            data-room-layer={l.src.split("/").pop().replace(".png", "")}
            className="pixel-art absolute"
            style={{ left: `${(l.x / 360) * 100}%`, top: `${(l.y / 200) * 100}%`, width: `${(l.w / 360) * 100}%`, height: `${(l.h / 200) * 100}%` }}
          />
        ))}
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
