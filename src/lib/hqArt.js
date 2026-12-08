// Room art for each HQ floor (GD-15 item 9). Andrew approved version 1 of the
// five 1970s floor rooms (Nov 27, 2026); they are 360x200 hand-cleaned pixel
// rooms, one per floor. Later eras don't have their own pictures yet (a
// per-era set needs a Retro Diffusion estimate and his OK), so every era shows
// the 1970s room until that set exists: add a decade under a floor and
// hqFloorArt picks the newest decade not past the company's year.
//
// B2 (storage), 1F (game) and 4F (plants) now draw the layered v5 rooms instead
// (src/lib/hqFill.js, src/lib/hqLayers.js); the 1F shop floor below stays as
// the record of the approved 1970s set (the 4F picture too).
export const HQ_FLOOR_ART = {
  boost: { 1970: "/rooms/hq/4f-boardroom.png" },
  rd: { 1970: "/rooms/hq/3f-rd-lab.png" },
  plants: { 1970: "/rooms/hq/2f-hardware-plants.png" },
  progress: { 1970: "/rooms/hq/1f-archives.png" },
  game: { 1970: "/rooms/hq/g-shop-floor.png" },
};

export function hqFloorArt(floorId, year = 1977) {
  const set = HQ_FLOOR_ART[floorId];
  if (!set) return null;
  const decades = Object.keys(set).map(Number).sort((a, b) => a - b);
  const pick = decades.filter((d) => d <= year).pop() ?? decades[0];
  return set[pick];
}
