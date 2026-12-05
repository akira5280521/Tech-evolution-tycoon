// A row whose input arrives in batches can be short for most of each cycle
// and fed for a moment when a batch lands (or the other way round), so a live
// "Out of paper" warning blinks on and off and the row, and everything under
// it, jumps. The warning follows a smoothed level instead: it comes on once
// the row has been short most of the recent past and goes off once it has
// been fed most of it. Display only: production still uses the live supply.
export const SHORT_ON = 0.6;
export const SHORT_OFF = 0.25;
const held = new Map();

// How quickly the level follows: about one of the row's cycles, 2 to 15 s.
export function shortTauMs(cycleMs) {
  return Math.min(15000, Math.max(2000, Number(cycleMs) || 0));
}

// shortNow: the materials the row is short of right now; fed: its live supply
// factor (0 to 1). Returns what to show: { list, fed }.
export function heldShort(id, shortNow, fed, cycleMs, now = Date.now()) {
  const isShort = shortNow.length > 0;
  let h = held.get(id);
  if (!h) {
    // First look: show what is true now.
    h = { level: isShort ? 1 : 0, at: now, shown: isShort, list: shortNow, fed };
    held.set(id, h);
  } else {
    const dt = Math.max(0, now - h.at);
    const alpha = 1 - Math.exp(-dt / shortTauMs(cycleMs));
    h.level += alpha * ((isShort ? 1 : 0) - h.level);
    h.at = now;
    h.shown = h.shown ? h.level > SHORT_OFF : h.level >= SHORT_ON;
  }
  if (isShort) {
    // While the warning is up, keep every material it has named, so its
    // "Needs ..." buttons don't come and go one at a time.
    h.list = h.shown && h.list.length ? [...new Set([...h.list, ...shortNow])] : shortNow;
    // The percentage follows the live supply while short, so it climbs as a
    // shortage eases; a moment fully fed (not short) leaves the last value.
    h.fed = fed;
  }
  if (!h.shown && !isShort) h.list = [];
  return h.shown ? { list: h.list, fed: h.fed } : { list: [], fed };
}

// Whether a row's warning is up right now. A row showing one keeps redrawing
// every tick (BusinessRow's memo), so the smoothed level can fall and take the
// warning down even when nothing else on the row changes.
export function shortShown(id) {
  return !!held.get(id)?.shown;
}

export function resetShortHold() {
  held.clear();
}
