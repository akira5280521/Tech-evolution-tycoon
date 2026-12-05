import { hqFloorArt } from "@/lib/hqArt";
import { playerYear } from "@/lib/research";
import { useGameState } from "./GameState";

// The room picture for an HQ floor: a fixed-height strip (no layout jump while
// it loads), cropped to the middle of the 360x200 room.
export default function FloorArt({ floor, className = "h-24" }) {
  const { state } = useGameState();
  const src = hqFloorArt(floor, playerYear(state) || undefined);
  if (!src) return null;
  return (
    <img
      src={src}
      alt=""
      width={360}
      height={200}
      data-floor-art={floor}
      className={`pixel-art w-full border-2 border-[var(--game-border-strong)] object-cover [object-position:50%_70%] ${className}`}
    />
  );
}
