// TECH fog of war: a project shows only once the company's current year has
// reached its year (docs/game-rules.md, timeline integrity). Before that it
// is "YYYY: ???" with a silhouette. It follows this run's year, not the best
// era ever reached, so after a prestige a 1977 run doesn't see 2009 projects
// again (owner, Dec 6, 2026). In the 1950s they did not know what a Pentium
// would be.
import { BUSINESSES } from "./gameConfig.js";
import { ERA_YEAR, playerYear } from "./eraYear.js";

// The company year once every era up to `index` has been owned: the max of
// those eras' years (they are not strictly increasing on the ladder).
export function yearReachedAt(index) {
  let year = 0;
  const last = Math.min(Math.max(0, index), BUSINESSES.length - 1);
  if (index < 0) return 0;
  for (let i = 0; i <= last; i++) year = Math.max(year, ERA_YEAR[BUSINESSES[i].id] || 0);
  return year;
}

// Earliest ladder index at which the company year first covers `year`.
// A year that isn't a finite number (undefined, NaN, text) reads as the start
// of the ladder, and a year past the last era reads as the last era, so a bad
// catalog entry can never index outside BUSINESSES.
export function eraIndexForYear(year) {
  const need = Number(year);
  if (!Number.isFinite(need) || !BUSINESSES.length) return 0;
  for (let i = 0; i < BUSINESSES.length; i++) {
    if (yearReachedAt(i) >= need) return i;
  }
  return BUSINESSES.length - 1;
}

export function techRevealed(state, entry) {
  if (!entry) return false;
  // A row with an earlier openYear (the Hollerith tabulator) shows from then.
  const opens = Number.isFinite(entry.openYear) ? entry.openYear : entry.year || 0;
  return opens <= playerYear(state);
}
