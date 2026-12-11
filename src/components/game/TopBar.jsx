import { Play } from "lucide-react";
import { buyModeLabel, nextBuyMode } from "@/lib/gameConfig";
import StarterGoal from "./StarterGoal";
import { NextGoalChip } from "./NextGoalChip";

const off = "border-[var(--game-border-strong)] bg-[var(--game-panel)] text-[var(--game-muted)]";

export default function TopBar({ state, buyMode, setBuyMode, onRunAll, canRunAll }) {
  const unlocked = !!state.foreman;
  return (
    <header className="safe-x px-3 pb-2 pt-2">
      <div className="mx-auto max-w-4xl space-y-1.5">
        {/* BUY AMOUNT and, once the Foreman is hired (BOOST > UPGRADES, T3
            item 17), RUN ALL share one row (Dec 11, 2026), so RUN ALL takes
            no row of its own. */}
        <div className="flex items-stretch gap-2">
          <button
            type="button"
            data-buy-modes
            data-mode={buyMode}
            aria-label={`Buy amount ${buyModeLabel(buyMode)}. Tap to change.`}
            onClick={() => setBuyMode(nextBuyMode(buyMode))}
            className="flex min-h-14 min-w-0 flex-1 flex-col items-center justify-center border-2 border-[var(--game-accent)] bg-[var(--game-accent)] px-2 py-1 text-black shadow-[3px_3px_0_0_#000]"
          >
            <span className="font-pixel text-sm leading-5">{buyModeLabel(buyMode)}</span>
            <span className="font-term text-lg leading-5">BUY AMOUNT</span>
          </button>
          {unlocked && (
            <button
              type="button"
              data-run-all
              aria-label="Run All"
              onClick={onRunAll}
              disabled={!canRunAll}
              className={`flex min-h-14 w-28 shrink-0 flex-col items-center justify-center gap-1 border-2 px-1 py-1 font-pixel text-[0.55rem] uppercase shadow-[3px_3px_0_0_#000] ${canRunAll ? `${off} hover:border-[var(--game-accent)] hover:text-[var(--game-accent)]` : "cursor-not-allowed border-[var(--game-border)] text-[var(--game-dim)]"}`}
            >
              <Play className="h-4 w-4 shrink-0" aria-hidden="true" />
              Run All
            </button>
          )}
        </div>
        {/* The NEXT goal sits under the buy-amount row (GAME only). */}
        <NextGoalChip state={state} />
        <StarterGoal state={state} />
      </div>
    </header>
  );
}
