// B2 Warehouse & Supply Vault (HQ slice 2, owner, Dec 7, 2026): one shelf per
// material, drawn as a bay of pallet rack that fills as the bins fill, with
// the bins you bought shown as tiers. Display only: the stock, the bins' size,
// their price and what is lost past them all come from src/lib/empire.js.
import { BUSINESSES, REFINED, SUPPLY_KEYS, eraOpen } from "./gameConfig.js";
import { STORAGE_MAX, refiningOpen, storageCost, storageLevel, supplyCap, supplyFullShown } from "./empire.js";
import { canSpendEarthCash } from "./world.js";

// The shelf picture: public/rooms/hq/warehouse-shelf.png, four 64x40 frames
// (empty, a few cartons, half, full), drawn by scripts/art/warehouse_shelves.py.
export const SHELF_ART = "/rooms/hq/warehouse-shelf.png";
export const SHELF_FRAME = { width: 64, height: 40, count: 4 };

// The picture beside a shelf: a refined grade shows its own icon (P2 batch,
// Dec 14, 2026); a raw material shows the icon of the row that makes it.
export function materialIcon(key) {
  if (REFINED[key]?.icon) return REFINED[key].icon;
  const raw = REFINED[key]?.from || key;
  return BUSINESSES.find((cfg) => cfg.makes?.[raw])?.icon || null;
}

// Which frame a shelf shows: empty only when there is nothing, full from the
// same 99% FULL hold the bins use, and a few cartons / half in between.
export function shelfFrame(have, cap, full = false) {
  if (full) return 3;
  if (!(have > 0) || !(cap > 0)) return 0;
  return have / cap < 0.5 ? 1 : 2;
}

// A material is on the shelves once a row that makes it is open, once you
// hold some, and (refined grades) once the refinery is open.
export function shelfShown(state, key) {
  if ((state?.supply?.[key] || 0) > 0) return true;
  if (REFINED[key]) return refiningOpen(state);
  const i = BUSINESSES.findIndex((cfg) => cfg.makes?.[key]);
  return i >= 0 && eraOpen(state, i);
}

export function shelf(state, key) {
  const have = state?.supply?.[key] || 0;
  const cap = supplyCap(state, key);
  const full = supplyFullShown(state, key);
  const level = storageLevel(state, key);
  const cost = storageCost(state, key);
  return {
    key,
    name: REFINED[key]?.short || key,
    refined: !!REFINED[key],
    have,
    cap,
    full,
    frame: shelfFrame(have, cap, full),
    level,
    maxLevel: STORAGE_MAX,
    cost,
    nextCap: cost == null ? null : supplyCap(state, key, level + 1),
    afford: cost != null && canSpendEarthCash(state, cost),
  };
}

// Every shelf on view, raw materials in the order the eras open them, then the
// refined grades.
export function warehouseShelves(state) {
  return SUPPLY_KEYS.filter((key) => shelfShown(state, key)).map((key) => shelf(state, key));
}
