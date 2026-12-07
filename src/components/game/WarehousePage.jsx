import { useEffect } from "react";
import { useLocation } from "@tanstack/react-router";
import { useGameState } from "./GameState";
import ScreenShell, { Panel } from "./chrome";
import { BUSINESSES, REFINED, REFINE_MS, REFINE_RATIO, fmt, money } from "@/lib/gameConfig";
import { STORAGE_STEP, refineAmount, refineBlock, refiningOpen } from "@/lib/empire";
import { commas } from "@/lib/fullNumber";
import { SHELF_ART, SHELF_FRAME, warehouseShelves } from "@/lib/warehouse";

// B2 WAREHOUSE & SUPPLY VAULT (HQ slice 2, Dec 7, 2026): every material on a
// shelf of pallet rack that fills as its bins fill, with BIGGER BINS on each,
// and the 1F refinery below (#refinery). Same bins, prices and refinery as
// the storage sheet on the GAME screen.

const SCALE = 2; // the 64x40 bay drawn at 128x80 CSS px
const amount = (n) => {
  const v = Math.floor(n || 0);
  return v < 1e6 ? commas(v) : fmt(v);
};

function iconOf(key) {
  const raw = REFINED[key]?.from || key;
  return BUSINESSES.find((cfg) => cfg.makes?.[raw])?.icon || null;
}

export default function WarehousePage() {
  const { state, upgradeStorage, refine, markReadyView } = useGameState();
  const location = useLocation();
  const hash = (location.hash || "").replace("#", "");
  useEffect(() => { markReadyView?.("warehouse"); }, [markReadyView]);
  useEffect(() => {
    if (hash !== "refinery") return;
    document.querySelector("[data-refinery]")?.scrollIntoView({ block: "start" });
  }, [hash]);
  const shelves = warehouseShelves(state);
  return (
    <ScreenShell title="WAREHOUSE" subtitle="B2 · WAREHOUSE & SUPPLY VAULT">
      <p className="font-term text-lg leading-6 text-[var(--game-muted)]">
        Every material on its own shelf. Output past a full shelf is lost; bigger bins stay through prestige.
      </p>
      <div data-warehouse className="mt-2 space-y-2">
        {shelves.map((s) => <Shelf key={s.key} s={s} onUpgrade={upgradeStorage} />)}
      </div>
      <Refinery state={state} onRefine={refine} />
    </ScreenShell>
  );
}

function Shelf({ s, onUpgrade }) {
  const icon = iconOf(s.key);
  const pct = Math.min(100, s.cap > 0 ? (s.have / s.cap) * 100 : 0);
  return (
    <Panel>
      <div data-shelf={s.key} data-shelf-frame={s.frame} data-shelf-level={s.level} data-full={s.full ? "" : undefined} className="flex items-start gap-3">
        <div className="shrink-0">
          <div
            data-shelf-art
            aria-hidden="true"
            className="pixel-art"
            style={{
              width: SHELF_FRAME.width * SCALE,
              height: SHELF_FRAME.height * SCALE,
              backgroundImage: `url("${SHELF_ART}")`,
              backgroundSize: `${SHELF_FRAME.width * SHELF_FRAME.count * SCALE}px ${SHELF_FRAME.height * SCALE}px`,
              backgroundPosition: `-${s.frame * SHELF_FRAME.width * SCALE}px 0`,
              imageRendering: "pixelated",
            }}
          />
          <div data-shelf-tiers aria-label={`bins level ${s.level} of ${s.maxLevel}`} className="mt-1 flex gap-[2px]">
            {Array.from({ length: s.maxLevel }, (_, i) => (
              <span key={i} data-tier={i < s.level ? "bought" : "open"} className={`h-[6px] w-[8px] ${i < s.level ? "bg-[var(--game-accent)]" : "bg-[var(--game-border)]"}`} />
            ))}
          </div>
        </div>
        <div className="min-w-0 flex-1">
          <div className="flex items-center gap-2">
            {icon ? <img src={icon} alt="" width={24} height={24} className="pixel-art shrink-0 bg-[#0D0E20]" draggable={false} /> : null}
            <h2 className="font-pixel text-[0.55rem] uppercase leading-5 text-[var(--game-accent)]">{s.name}</h2>
            {/* Always laid out, hidden when not FULL, so the row keeps its height. */}
            <span aria-hidden={!s.full} className={`border-2 border-[var(--game-danger)] px-1 font-pixel text-[0.45rem] text-[var(--game-danger)] ${s.full ? "" : "invisible"}`}>FULL</span>
          </div>
          <p data-shelf-count className="font-term text-lg leading-6 text-[var(--game-fg)] tabular-nums">
            {amount(s.have)} / {amount(s.cap)}
          </p>
          <div className="h-2 border border-[var(--game-border)] bg-black">
            <div className={`h-full ${s.full ? "bg-[var(--game-danger)]" : "bg-[var(--game-accent)]"}`} style={{ width: `${pct}%` }} />
          </div>
          {s.cost != null ? (
            <button
              type="button"
              data-shelf-upgrade={s.key}
              disabled={!s.afford}
              onClick={() => onUpgrade(s.key)}
              className="mt-2 min-h-12 w-full border-2 border-[var(--game-accent)] px-2 font-pixel text-[0.45rem] text-[var(--game-accent)] shadow-[3px_3px_0_0_#000] disabled:border-[var(--game-border)] disabled:text-[var(--game-dim)]"
            >
              BIGGER BINS ×{STORAGE_STEP} · {money(s.cost)}
              <span className="block font-term text-base leading-5">holds {amount(s.nextCap)}</span>
            </button>
          ) : (
            <p className="mt-2 font-pixel text-[0.45rem] text-[var(--game-muted)]">LARGEST BINS</p>
          )}
        </div>
      </div>
    </Panel>
  );
}

// 1F refinery: ten of a raw material make one of its refined grade, a batch
// at a time on the same timer as the storage sheet's REFINE.
function Refinery({ state, onRefine }) {
  const open = refiningOpen(state);
  const job = state.refineJob;
  const left = job ? Math.max(0, Math.ceil((job.readyAt - Date.now()) / 1000)) : 0;
  return (
    <section id="refinery" data-refinery={open ? "open" : "closed"} className="mt-4">
      <h2 className="font-pixel text-[0.6rem] text-[var(--game-accent)]">1F · REFINERY</h2>
      {!open ? (
        <Panel className="mt-2">
          <p className="font-term text-lg leading-6 text-[var(--game-muted)]">Opens with Integrated Circuits.</p>
        </Panel>
      ) : (
        <div className="mt-2 space-y-2">
          {/* Always laid out, so the list below doesn't move when a batch starts or ends. */}
          <p data-refine-running={job ? "" : undefined} className={`font-term text-lg leading-6 text-[var(--game-accent)] tabular-nums ${job ? "" : "invisible"}`}>
            {job ? `Refining ${job.amount} ${REFINED[job.id]?.short || job.id}: ${left}s left` : " "}
          </p>
          {Object.entries(REFINED).map(([grade, spec]) => {
            const can = refineAmount(state, grade);
            return (
              <Panel key={grade}>
                <div data-refine={grade}>
                  <p className="break-words font-term text-lg leading-6 text-[var(--game-fg)]">
                    {REFINE_RATIO} {spec.from} make 1 {spec.name}.
                  </p>
                  <button
                    type="button"
                    data-refine-start={grade}
                    disabled={!(can > 0)}
                    onClick={() => onRefine?.(grade)}
                    className="mt-1 min-h-12 w-full border-2 border-[var(--game-accent)] px-3 font-pixel text-[0.5rem] text-[var(--game-accent)] shadow-[3px_3px_0_0_#000] disabled:border-[var(--game-border)] disabled:text-[var(--game-dim)]"
                  >
                    {can > 0 ? `REFINE ${can} · ${Math.round(REFINE_MS / 1000)}s` : refineBlock(state, grade) || `NEED ${REFINE_RATIO} ${spec.from.toUpperCase()} PER UNIT`}
                    <span className="block font-term text-base leading-5">uses {(can * REFINE_RATIO).toLocaleString("en-US")} {spec.from}</span>
                  </button>
                </div>
              </Panel>
            );
          })}
        </div>
      )}
    </section>
  );
}
