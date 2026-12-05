// Pointers from a locked era bill or a short TECH row to the REFINE panel.
// Refined grades (OF copper, polysilicon, high-purity germanium) have no
// maker row; REFINE lives on that material's storage sheet.
import { REFINED, SUPPLY_KEYS } from "./gameConfig.js";

export function isRefined(key) {
  return Boolean(REFINED[key]);
}

export function materialName(key) {
  return REFINED[key]?.short || key;
}

// The locked reason Andrew asked for (GD-15 item 13).
export function needsRefineLabel(key) {
  return `Needs ${materialName(key)}: tap to refine`;
}

export function storageHash(key) {
  return `storage-${key}`;
}

export function parseStorageHash(hash) {
  const raw = String(hash || "").replace(/^#/, "");
  const m = /^storage-([a-z0-9]+)$/.exec(raw);
  if (!m || !SUPPLY_KEYS.includes(m[1])) return null;
  return m[1];
}
