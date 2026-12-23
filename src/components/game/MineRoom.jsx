// The Bitbark mine room (see lib/rooms/mineRoom.js): the era's backdrop, up
// to two frames with their cards standing edge-on, tail end out, and the
// riser LEDs flickering while the mine runs. Each frame is a button that
// opens its rack sheet.
import { mineLayout } from "@/lib/rooms";
import { mineRun, liveCounts, readFacilities } from "@/lib/facilities";
import { useEffect, useRef } from "react";
import { useRoomFrame, layerStyle } from "./roomFrame";
import { ShadedStripLayer } from "./RoomStrip";
import { RoomAmbient, useBackdropLighting } from "./RoomAmbient";
import { tailStrip, wallFanFor } from "@/lib/rooms/roomAnim";
import { ROOM_FRAMES, LED_FRAMES, ROOM_FRAME_MS } from "@/lib/roomClock";
import { roomAlert, mineLedMode, mineLedLook } from "@/lib/roomMotion";

export default function MineRoom({ state, onRack = null }) {
  const layout = mineLayout(state);
  const counts = liveCounts({ ...state, facilities: readFacilities(state?.facilities) }, "mine");
  const running = mineRun(counts).speed > 0;
  // The riser LEDs follow the room frame's shortage sign (lib/roomMotion.js
  // roomAlert, the same hold as the SHORT / NO POWER pill): SHORT turns them
  // into a dimmed amber pulse; stopped or NO POWER keeps them dim green.
  const alertRef = useRef(null);
  const alert = roomAlert(state, "mine", alertRef.current);
  useEffect(() => {
    alertRef.current = alert;
  });
  const ledMode = mineLedMode(running, alert);
  // The room clock (lib/roomClock.js: 24 frames, 70 ms): the fan blades seen
  // through the tails of open-air cards, and the riser lights (a 420 ms step,
  // as before). Both stop with reduced motion, a hidden page or when the mine
  // isn't running.
  const wallFan = wallFanFor(layout.base);
  const lighting = useBackdropLighting(layout.base);
  const anyAmbient = !!(lighting && (lighting.hangingLamp || lighting.deskLamp || lighting.shaft));
  // The 2011 hanging lamp flickers on a 120-frame period (roomShade.js lampFlicker),
  // so a room with ambient light runs the 120-frame clock (LED_FRAMES, a whole number
  // of 24-frame strip turns) and the flicker wraps without a jump. Rooms with no
  // lamp or window keep the 24-frame clock.
  const { frame, ref, reduce } = useRoomFrame(running && (layout.total > 0 || wallFan || anyAmbient), ROOM_FRAME_MS, anyAmbient ? LED_FRAMES : ROOM_FRAMES);
  const ledStep = Math.floor(frame / 6);
  const ledLook = (i) => mineLedLook(ledMode, ledStep, i, frame);
  const room = layout;
  return (
    <div
      ref={ref}
      data-facility-room="mine"
      data-mine-base={layout.base}
      data-mine-cards={layout.total}
      className="facility-room"
      style={{ aspectRatio: `${room.width} / ${room.height}` }}
    >
      <img src={layout.base} alt="" className="facility-room-layer pixel-art" style={{ left: 0, top: 0, width: "100%", height: "100%", zIndex: 0 }} draggable={false} />
      <RoomAmbient lighting={lighting} frame={frame} reduce={reduce} />
      {wallFan && running && (
        <ShadedStripLayer
          src={wallFan.strip}
          frames={ROOM_FRAMES}
          frame={frame}
          reduce={reduce}
          lighting={lighting}
          x={wallFan.x}
          y={wallFan.y}
          w={wallFan.w}
          h={wallFan.h}
          data-mine-wall-fan=""
          style={{ ...layerStyle(wallFan.x, wallFan.y, wallFan.w, wallFan.h, room), zIndex: 1 }}
        />
      )}
      {layout.frames.map((f) => (
        <div key={`frame-${f.label}`}>
          <img
            src={f.sprite}
            alt=""
            data-mine-frame={f.id}
            className="facility-room-layer pixel-art"
            style={{ ...layerStyle(f.x, f.y, f.w, f.h, room), zIndex: 2 }}
            draggable={false}
          />
          {f.cards.map((c, i) => {
            const strip = tailStrip(c.cardId);
            const style = { ...layerStyle(c.x, c.y, c.w, c.h, room), zIndex: 3 };
            if (strip) {
              return (
                <ShadedStripLayer
                  key={`${f.label}-${i}`}
                  src={strip}
                  frames={ROOM_FRAMES}
                  frame={frame}
                  reduce={reduce}
                  lighting={lighting}
                  x={c.x}
                  y={c.y}
                  w={c.w}
                  h={c.h}
                  data-mine-card={c.cardId}
                  data-mine-fan=""
                  style={style}
                />
              );
            }
            return (
              <img
                key={`${f.label}-${i}`}
                src={c.sprite}
                alt=""
                data-mine-card={c.cardId}
                className="facility-room-layer pixel-art"
                style={style}
                draggable={false}
              />
            );
          })}
          {f.cards.map((c, i) => (
            <div
              key={`${f.label}-led-${i}`}
              aria-hidden="true"
              data-mine-led={ledLook(i).state}
              className="facility-room-layer"
              style={{ ...layerStyle(c.x + 5, c.y + c.h, 2, 1, room), zIndex: 4, backgroundColor: ledLook(i).color }}
            />
          ))}
          {onRack && (
            <button
              type="button"
              data-mine-rack={f.label}
              aria-label={`Rack ${f.label}: ${f.cards.length} of ${f.capacity} cards. Open the rack.`}
              onClick={() => onRack(f.index)}
              className="facility-room-layer cursor-pointer bg-transparent"
              style={{ ...layerStyle(f.x, Math.min(f.y, 186 - 46), f.w, Math.max(f.h, 46), room), zIndex: 6, minWidth: 44, minHeight: 44, pointerEvents: "auto" }}
            />
          )}
        </div>
      ))}
      {layout.plusN > 0 && (
        <span
          data-plus-n={layout.plusN}
          className="facility-room-layer flex items-center justify-center border-2 border-[#e8c24a] bg-[#14101f] px-1 font-pixel text-[0.5rem] text-[#e8c24a]"
          style={{ right: "1%", top: `${(152 / room.height) * 100}%`, zIndex: 7 }}
        >
          +{layout.plusN}
        </span>
      )}
    </div>
  );
}
