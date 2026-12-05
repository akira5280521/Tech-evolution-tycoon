// The Bitbark mine room (see lib/rooms/mineRoom.js): the era's backdrop, up
// to two frames with their cards standing edge-on, tail end out, and the
// riser LEDs flickering while the mine runs. Each frame is a button that
// opens its rack sheet.
import { mineLayout } from "@/lib/rooms";
import { mineRun, liveCounts, readFacilities } from "@/lib/facilities";
import { useRoomFrame, layerStyle } from "./roomFrame";

const LED_ON = "#62ff8a";
const LED_DIM = "#1f6a34";

export default function MineRoom({ state, onRack = null }) {
  const layout = mineLayout(state);
  const counts = liveCounts({ ...state, facilities: readFacilities(state?.facilities) }, "mine");
  const running = mineRun(counts).speed > 0;
  // Two-frame activity flicker, 450 ms a step; held still with reduced motion.
  const { frame, ref } = useRoomFrame(running && layout.total > 0, 450, 2);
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
          {f.cards.map((c, i) => (
            <img
              key={`${f.label}-${i}`}
              src={c.sprite}
              alt=""
              data-mine-card={c.cardId}
              className="facility-room-layer pixel-art"
              style={{ ...layerStyle(c.x, c.y, c.w, c.h, room), zIndex: 3 }}
              draggable={false}
            />
          ))}
          {f.cards.map((c, i) => (
            <div
              key={`${f.label}-led-${i}`}
              aria-hidden="true"
              data-mine-led={(frame + i) % 2 ? "dim" : "on"}
              className="facility-room-layer"
              style={{ ...layerStyle(c.x + 5, c.y + c.h, 2, 1, room), zIndex: 4, backgroundColor: running && (frame + i) % 2 === 0 ? LED_ON : LED_DIM }}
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
