// Test helper: load a stored save the way useGame's loadSave does, for the
// parts that decide research and plants (migrateSave, the facility reader,
// settleClosedParts, grantStarter, the bestEra remap, then
// upgradeSaveResearch). useGame.js imports React and "@/" paths, so node
// tests can't load it; keep this in step with loadSave when that changes.
import { migrateSave, remapBestEra } from "../../src/lib/gameSave.js";
import { grantStarter, migrateFacilities, settleClosedParts } from "../../src/lib/facilities.js";
import { readTechDone, readTechJob, readTechQueue, refundMuseumSupplyResearch } from "../../src/lib/research.js";
import { readTutorial } from "../../src/lib/tutorial.js";
import { cleanLab } from "../../src/lib/empire.js";
import { upgradeSaveResearch } from "../../src/lib/saveUpgrades.js";

export function loadLikeGame(raw) {
  const data = migrateSave(JSON.parse(JSON.stringify(raw)));
  const m = data.meta;
  const prior = Number.isFinite(m.version) ? m.version : 1;
  const state = {
    ...data,
    biz: data.biz.map((b) => ({ ...b })),
    facilities: migrateFacilities(m.facilities).facilities,
    lastPlants: migrateFacilities(m.lastPlants).facilities,
    techDone: readTechDone(m.techDone),
    techJob: readTechJob(m.techJob),
    techJob2: readTechJob(m.techJob2),
    techQueue: readTechQueue(m.techQueue),
    tutorial: readTutorial(m.tutorial, true),
    lab: cleanLab(m.lab),
    data: Number(m.data) || 0,
    bestEra: m.bestEra == null ? null : Math.floor(Number(m.bestEra)),
    news: [],
  };
  refundMuseumSupplyResearch(state, m);
  settleClosedParts(state);
  grantStarter(state);
  if (state.bestEra != null) state.bestEra = remapBestEra(state.bestEra, prior);
  const before = { techDone: [...state.techDone], servers: { ...(state.facilities.servers || {}) }, mine: { ...(state.facilities.mine || {}) } };
  upgradeSaveResearch(state, prior);
  return { state, prior, before };
}
