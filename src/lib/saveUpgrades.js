// Research and plant upgrades for a save from an older build, run once on
// load, oldest first (each step is "the save is older than vN"). Moved out of
// useGame.js unchanged so old-save fixtures can be tested in node
// (tests/unit/oldSaveUpgrades.test.js). A save from a newer build (`prior`
// above SAVE_VERSION) gets none of them.
import { migrateMineRigs } from "./facilities.js";
import { fillResearchGaps, grantOwnedResearch, inheritKitResearch, rescuePunchCardSave } from "./research.js";

export function upgradeSaveResearch(state, prior) {
  if (prior < 11) {
    grantOwnedResearch(state);
    fillResearchGaps(state);
  }
  if (prior < 16) {
    // 0.0.31 put every TECH line in date order; a project already done
    // keeps the ones now before it.
    fillResearchGaps(state);
    rescuePunchCardSave(state);
  }
  if (prior < 17) {
    // 0.0.32 (T3): the research queue. Old saves start with no queue and
    // no queue slots; the slots are earned in LAB PROJECTS.
    state.techQueue = [];
    state.lab = { ...(state.lab || {}), queueSlots: 0 };
  }
  if (prior < 18) {
    // Room air conditioner, motor-generator, Freon, Fluorinert and the
    // chilled-water loop used to unlock with a server project. Keep those
    // parts open on older saves, and fill any new prerequisite behind a
    // project they already finished.
    inheritKitResearch(state);
    fillResearchGaps(state);
  }
  if (prior < 19) {
    // Chippewa 1, Chippewa 2 and the Y-MP now require their cooling first.
    // A save that already researched the computer keeps it, and is granted
    // the matching cooling so the machine still runs.
    inheritKitResearch(state);
    fillResearchGaps(state);
  }
  if (prior < 20) {
    // The Bitbark mine now opens in 2010 with the GPU miner research, and
    // its cards need frame slots. A save that already had the mine keeps it
    // open, with frames for the cards it owns.
    // Its tour is for new miners: a save that already ran the mine isn't
    // pulled into it on load (the frames and rack card are in the page tip
    // and How to Play).
    if (migrateMineRigs(state) && state.tutorial) {
      state.tutorial = { ...state.tutorial, toursDone: [...new Set([...(state.tutorial.toursDone || []), "tour-mine"])] };
    }
    fillResearchGaps(state);
    // The old "MINE AND CLUSTER" tip split in two; a save that saw it has seen both.
    const tips = state.tutorial?.tips;
    if (Array.isArray(tips) && tips.includes("facilities")) state.tutorial = { ...state.tutorial, tips: [...new Set([...tips, "mine-open", "cluster-open"])] };
  }
}
