import { activeWorldOf, spaceOpen } from "@/lib/world";

// EARTH | SPACE (Space Age Stage 3 C2, Andrew Dec 20, 2026): the switch
// between the two worlds, under the cash box on the Game screen. Hidden until
// the first fork opens Space. Going back to a world pays it for its time
// parked, like coming back to the app (lib/world.js enterWorld).
const WORLDS = [
  { id: "earth", label: "EARTH" },
  { id: "space", label: "SPACE" },
];

export default function WorldToggle({ state, onSwitch }) {
  if (!spaceOpen(state)) return null;
  const active = activeWorldOf(state);
  return (
    <div
      data-world-toggle={active}
      role="group"
      aria-label="World"
      className="grid grid-cols-2 border-2 border-[var(--game-border)] bg-[var(--game-panel)] shadow-[3px_3px_0_0_#000]"
    >
      {WORLDS.map((world) => {
        const on = world.id === active;
        return (
          <button
            key={world.id}
            type="button"
            data-world={world.id}
            aria-pressed={on}
            onClick={() => {
              if (!on) onSwitch(world.id);
            }}
            className={`min-h-12 px-2 font-pixel text-[0.6rem] leading-4 ${on ? "bg-[var(--game-accent)] text-[var(--game-accent-fg)]" : "text-[var(--game-muted)]"}`}
          >
            {world.label}
          </button>
        );
      })}
    </div>
  );
}
