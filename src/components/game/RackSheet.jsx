// A mine rack up close (tap a frame in the mine room): the frame's name,
// whether it runs full, its cards face-out with their fans turning and riser
// LEDs, the rack's hash rate, draw and efficiency, then the mine's HEAT and
// POWER bars. Numbers come from rackInfo() in lib/rooms/mineRoom.js.
import { rackInfo } from "@/lib/rooms";
import { roomStatus } from "@/lib/roomStatus";
import { StatusBar } from "./RoomStatus";
import { useRoomFrame } from "./roomFrame";

function Tile({ label, value, unit }) {
  return (
    <div className="border-2 border-[var(--game-border)] bg-black/40 px-1.5 py-1 text-center">
      <p className="font-pixel text-[0.4rem] leading-3 text-[var(--game-muted)]">{label}</p>
      <p className="font-term text-xl leading-6 text-[var(--game-fg)] tabular-nums">{value}</p>
      <p className="font-term text-sm leading-4 text-[var(--game-muted)]">{unit}</p>
    </div>
  );
}

const num = (n) => (n >= 100 ? Math.round(n).toLocaleString("en-US") : n >= 10 ? n.toFixed(1) : n.toFixed(2));

export default function RackSheet({ state, index, onClose }) {
  const info = rackInfo(state, index);
  const running = info && info.speed > 0 && info.cards.length > 0;
  const { frame, ref } = useRoomFrame(running, 160, 2);
  if (!info) return null;
  const bars = roomStatus(state, "mine").bars.filter((b) => b.id === "heat" || b.id === "power");
  const ghosts = Math.max(0, info.capacity - info.cards.length);
  const full = info.status === "RUNNING FULL";
  return (
    <div
      role="dialog"
      aria-label={`Rack ${info.label}: ${info.name}`}
      data-rack-sheet={info.label}
      className="hint-sheet fixed z-40 mx-auto max-w-md border-4 border-[var(--game-accent)] bg-[var(--game-card)] p-3 shadow-[6px_6px_0_0_#000]"
    >
      <div ref={ref} className="hint-sheet-body">
        <p className="font-pixel text-[0.45rem] text-[var(--game-muted)]">RACK {info.label}{info.maker ? ` · ${info.maker}` : ""}</p>
        <h2 data-rack-name className="mt-1 break-words font-pixel text-[0.6rem] leading-4 text-[var(--game-accent)]">{info.name}</h2>
        <p
          data-rack-status={info.status}
          className={`mt-1 inline-block border-2 px-1 font-pixel text-[0.45rem] leading-4 ${full ? "border-[#56ce74] text-[#56ce74]" : info.status === "EMPTY" ? "border-[var(--game-border)] text-[var(--game-muted)]" : "border-[#e24a4a] text-[#ffb4b4]"}`}
        >
          {info.status}
        </p>
        {!full && info.cards.length > 0 && <p className="mt-1 font-term text-base leading-5 text-[#ffb4b4]">{info.limit}</p>}
        <p data-rack-cards className="mt-2 font-term text-lg leading-6 text-[var(--game-fg)]">
          CARDS {info.cards.length} / {info.capacity}
          {info.byType.length > 0 && <span className="text-[var(--game-muted)]"> · {info.byType.map((t) => `${t.n}× ${t.name}`).join(", ")}</span>}
        </p>
        <div className="mt-2 grid grid-cols-3 gap-2">
          <Tile label="HASH RATE" value={num(info.hash)} unit="MH/s" />
          <Tile label="POWER DRAW" value={Math.round(info.watts).toLocaleString("en-US")} unit="W" />
          <Tile label="EFFICIENCY" value={num(info.efficiency)} unit="MH/s per kW" />
        </div>
        <div data-rack-faces className="mt-3 grid grid-cols-4 gap-x-2 gap-y-3">
          {info.cards.map((id, i) => (
            <img
              key={`${id}-${i}`}
              src={`/rooms/mine/face-${id}-f${running ? (frame + i) % 2 : 0}.png`}
              alt={id}
              data-rack-face={id}
              className="pixel-art h-[46px] w-full object-contain object-bottom"
              style={{ imageRendering: "pixelated" }}
              draggable={false}
            />
          ))}
          {Array.from({ length: ghosts }, (_, i) => (
            <div key={`ghost-${i}`} data-rack-empty className="flex h-[46px] items-center justify-center border-2 border-dashed border-[var(--game-border)] font-pixel text-[0.35rem] text-[var(--game-dim)]">
              EMPTY
            </div>
          ))}
        </div>
        <div className="status-frame mt-3 p-2">
          <p className="mb-1 font-status text-sm font-bold leading-5">MINE POWER + COOLING</p>
          {bars.map((b) => (
            <StatusBar key={b.id} b={b} />
          ))}
          <p className="font-term text-sm leading-4 text-[#9690ac]">
            Supplies: {info.psus.length ? info.psus.map((p) => `${p.n}× ${p.name}`).join(", ") : "none"}
            <br />
            Cooling: {info.cooling.length ? info.cooling.map((p) => `${p.n}× ${p.name}`).join(", ") : "none"}
          </p>
        </div>
      </div>
      <div className="hint-sheet-actions mt-2 flex justify-end">
        <button type="button" data-rack-close onClick={onClose} className="min-h-12 border-2 border-[var(--game-border-strong)] px-3 font-pixel text-[0.5rem] text-[var(--game-fg)] shadow-[3px_3px_0_0_#000]">
          CLOSE
        </button>
      </div>
    </div>
  );
}
