// The business ladder a run plays (Space Age Stage 1, docs/space-age-plan.md;
// owner, Dec 18, 2026). Run code (income, cycles, costs, managers, upgrades,
// milestones, away pay, the Game screen rows) reads its rows through
// ladderOf(state) instead of BUSINESSES, so Stage 2 can hand a Space run its
// own ladder (src/lib/worldSpace.js) without touching that code again.
//
// Today there is one world: this always returns the Earth ladder, the same
// array, so every number stays exactly as it was. Content that is Earth by
// nature (history cards, era materials and research, facilities, save
// migration, "?" text) keeps reading BUSINESSES directly.
import { BUSINESSES } from "./gameConfig.js";

export function ladderOf(_state) {
  return BUSINESSES;
}
