import { useEffect, useState } from "react";
import { money } from "@/lib/gameConfig";
import { activeWorldOf, parkedOwed, spaceOpen } from "@/lib/world";

// EARTH | SPACE (Space Age Stage 3 C2, Andrew Dec 20, 2026): the switch
// between the two worlds, under the cash box on the Game screen. Hidden until
// the first fork opens Space. Going back to a world pays it for its time
// parked, like coming back to the app (lib/world.js enterWorld).
// E2 (Dec 21, 2026): the parked side shows what it has waiting, "+$X waiting"
// (Earth's is an estimate, so "~+$X"), in a fixed line that never moves the
// switch. Worked out once a second, in an effect.
const WORLDS = [
  { id: "earth", label: "EARTH" },
  { id: "space", label: "SPACE" },
];

function waitingText(owed) {
  if (!owed || !(owed.amount > 0)) return "";
  return `${owed.exact ? "" : "~"}+${money(owed.amount)} waiting`;
}

export default function WorldToggle({ state, onSwitch }) {
  const open = spaceOpen(state);
  const active = activeWorldOf(state);
  const [owed, setOwed] = useState(null);
  useEffect(() => {
    if (!open) return undefined;
    const read = () => {
      try {
        setOwed(parkedOwed(state, Date.now()));
      } catch {
        setOwed(null);
      }
    };
    read();
    const timer = setInterval(read, 1000);
    return () => clearInterval(timer);
  }, [open, state, active]);
  if (!open) return null;
  return (
    <div
      data-world-toggle={active}
      role="group"
      aria-label="World"
      className="grid grid-cols-2 border-2 border-[var(--game-border)] bg-[var(--game-panel)] shadow-[3px_3px_0_0_#000]"
    >
      {WORLDS.map((world) => {
        const on = world.id === active;
        const waiting = !on && owed?.id === world.id ? waitingText(owed) : "";
        return (
          <button
            key={world.id}
            type="button"
            data-world={world.id}
            aria-pressed={on}
            onClick={() => {
              if (!on) onSwitch(world.id);
            }}
            className={`flex min-h-12 flex-col items-center justify-center px-2 ${on ? "bg-[var(--game-accent)] text-[var(--game-accent-fg)]" : "text-[var(--game-muted)]"}`}
          >
            <span className="font-pixel text-[0.6rem] leading-4">{world.label}</span>
            {!on && (
              <span data-world-waiting={waiting ? owed.amount : 0} className="h-4 max-w-full truncate font-term text-sm leading-4 tabular-nums text-[var(--game-success)]">
                {waiting}
              </span>
            )}
          </button>
        );
      })}
    </div>
  );
}
