import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { resetFullShown } from "@/lib/empire";
import { resetShortHold, shortBusy } from "@/lib/shortHold";
import { toast } from "sonner";
import { awayLabel } from "@/lib/awayReport";
import { applyBriefing } from "@/lib/briefing";
import { readMoonRocks, buyMoonBoost, moonOf } from "@/lib/moonRocks";
import { activeWorldOf, earthView, enterWorld, ensureSpace, ladderOf, payParked, paySpaceOnScreen, saveWorlds, spaceAwayBlock, spaceOnScreen, switchWorld } from "@/lib/world";
import {
  AWAY_GRACE_MS,
  AWAY_MODAL_MS,
  BUSINESSES,
  REFINED,
  finishEraBuild,
  openEra,
  COMMISSION_MS,
  MILESTONES,
  NORMAL_TICK_MS,
  OFFLINE_CAP_MS,
  OFFLINE_RATE,
  cappedTick,
  visibleCatchup,
  normalizeBuyMode,
  investorsFor,
  isManaged,
  money,
  readGateHold,
} from "@/lib/gameConfig";
import {
  CHALLENGES,
  PROJECTS,
  scaledChallengeGoal,
  beginResearch,
  specialtyBlock,
  collectBadges,
  legacyBadgeIds,
  buyShopItem,
  buyLabProject,
  cleanLab,
  buyUpgrade,
  replayAway,
  failChallenge,
  empireFactors,
  investorPeak,
  INVESTOR_MILESTONES,
  peakFromSave,
  offlineCapMs,
  ensureManagersHired,
  autoBuyUpgrade,
  businessIncomePerSecond,
  incomePerSecond,
  creditAmount,
  creditCycles,
  dataPerSecond,
  effectiveCycleMs,
  ensureSupply,
  finishTimedWork,
  rewindBoostClock,
  resolveDilemma,
  describeEffects,
  isDilemmaId,
  forkCost,
  singularityMult,
  snapshotMeta,
  tickDilemma,
  buyStorage,
  startRefine,
  sellMaterial,
  swapMaterial,
} from "@/lib/empire";
import { blankTutorial, readTutorial, TUTORIAL_STEPS, FACILITY_TOURS, tutorialCleared, markOpened } from "@/lib/tutorial";
import { markReadySeen, readReadySeen, seedReadySeen } from "@/lib/ready";
import { cashOutBubble, cleanBubble, tickBubble } from "@/lib/bubble";
import { collectHistory, isHistoryCardId } from "@/lib/history";
import { FACILITIES, PARTS, REBUILD_SECONDS, buyFieldEngineers as takeFieldEngineers, facilityReport, noteFacilityNews, purchasePart, readFacilities, grantMissingPsu, readNews, migrateFacilities, rebuildPlants, settleClosedParts, grantStarter } from "@/lib/facilities";
import { OPENING, readStages } from "@/lib/stages";
import { noteHubSeen } from "@/lib/hub";
import { upgradeSaveResearch } from "@/lib/saveUpgrades";
import { advanceResearch, rdFull, researchSpeed, buyAwayShift, buyQueueSlot, noteCompanyYear, queueResearch, readResearchData, readTechDone, readTechJob, readTechQueue, refundMuseumSupplyResearch, startResearch, unqueueResearch } from "@/lib/research";
import { readGoalsDone, settleGoals } from "@/lib/goals";
import { applyOrientation } from "@/lib/orientation";
import { notesUnseen } from "@/lib/releaseNotes";
import { SAVE_VERSION, clearSaveData, keepCorruptSave, keepNewerSave, readSaveSlot, remapBestEra, stampNewerSave, writeSaveData } from "@/lib/gameSave";
import { readBackups } from "@/lib/saveBackups";
import { deleteRig, readRigs, saveRig } from "@/lib/rigs";
import { applyFork, applyPrestige, applyStoryChoice, buyBusiness, buyForeman as takeForeman, freshBiz, freshState, hireManager, playHistory, startAllRuns, startRun } from "@/lib/playState";
import { acceptContract, skipContract } from "@/lib/contracts";
import { beginArrivalCatchup, currentArrival, dismissArrival, endArrivalCatchup, queueEraArrival, queueGenerationArrival } from "@/lib/arrivals";
import { encodeSave } from "@/lib/saveCode";
import { isPageHidden } from "@/lib/pageVisibility";
import { playBuy, playCollect } from "@/lib/sfx";
import { buzzLight, buzzStrong } from "@/lib/haptics";
import { cancelCapNotification, scheduleCapNotification } from "@/lib/capNotify";
import { COMPUTE_RECORD_TOKENS, flopsLabel, noteComputeRecords, readComputeRecords } from "@/lib/compute";
import { aheadLabel, noteCalendar, readCalendar, readHistoryBest } from "@/lib/calendar";
import { ERA_YEAR } from "@/lib/eraYear";
import { cleanCompanyName, setCompanyName } from "@/lib/company";
import { noteMilestones, playStep, pushRun, readMilestones, readRuns, eraReachedIndex, ensureRunStartedAt, settleCareerEarnings, settlePlayMs, settleRunRecords, startMilestones } from "@/lib/records";
import { noteProgress } from "@/lib/achievements";

const SAVE_INTERVAL_MS = 5000;
// The live game tick. Payouts follow each business's own cycle clock (and a
// timer per row lands each lap on time), so the tick only settles laps and
// updates the screen: 4 a second is plenty and was 10, which cost battery.
const TICK_MS = 250;
// Badge checks while time passes (actions check at once through the save).
const BADGE_EVERY_MS = 5000;
// A clock that moves back by more than this while the game is open.
const CLOCK_BACK_MS = 1000;
const RENDER_MS = 250;
// Cash and R&D points move every tick, but the screen only needs a fresh
// number about once a second. Payouts and finished projects still paint immediately.
const DISPLAY_MS = 1000;
// A running job (R&D, tech, upgrade, refining, lab project) only needs the
// fast paint in its last moments, so its bar lands on time; before that its
// countdown and bar paint once a second and the bars slide between paints
// (CSS, 1 s linear). Finishing still paints at once (Dec 6, 2026, Android).
const JOB_FINISH_MS = 2000;

// Display only: does a running job finish within JOB_FINISH_MS of wall?
function jobFinishingSoon(s, wall) {
  for (const key of ["researchJob", "upgradeJob", "projectJob", "refineJob"]) {
    const job = s[key];
    if (job && Number.isFinite(job.readyAt) && job.readyAt - wall <= JOB_FINISH_MS) return true;
  }
  const speed = s.techJob || s.techJob2 ? Math.max(0.25, researchSpeed(s, wall) || 1) : 1;
  for (const key of ["techJob", "techJob2"]) {
    const job = s[key];
    if (job && (job.durationMs - job.progressMs) / speed <= JOB_FINISH_MS) return true;
  }
  return false;
}
// 24 hours / 720 = 2 minute slices at the cap; shorter absences slice finer.


// The FULL badge and the short-of warning remember what they showed, so they
// don't blink. A new run, a loaded save or a challenge starts that memory over,
// or a row could show the last run's warning for a few seconds.
function resetDisplayHolds() {
  resetFullShown();
  resetShortHold();
}

function num(n, fallback = 0) {
  return typeof n === "number" && Number.isFinite(n) && n >= 0 ? n : fallback;
}

function applySavedMeta(state, raw) {
  const m = raw?.meta || {};
  state.careerEarnings = num(m.careerEarnings);
  state.singularities = Math.floor(num(m.singularities));
  state.tokens = num(m.tokens);
  state.grants = Array.isArray(m.grants) ? m.grants.filter((id) => typeof id === "string").slice(0, 800) : [];
  state.data = num(m.data);
  state.specialties = Array.isArray(m.specialties)
    ? m.specialties.filter((id) => id === "scale" || id === "velocity" || id === "signal")
    : [];
  state.upgrades = {};
  if (m.upgrades && typeof m.upgrades === "object") {
    for (const cfg of BUSINESSES) {
      const row = m.upgrades[cfg.id];
      if (row && typeof row === "object") state.upgrades[cfg.id] = { rev: !!row.rev, spd: !!row.spd };
    }
  }
  // Only real, distinct ids: each one is a permanent income bonus, so a
  // hand-edited code must not repeat or invent them.
  const known = (list, ids) => (Array.isArray(list) ? [...new Set(list.filter((id) => ids.includes(id)))] : []);
  state.challengesDone = known(m.challengesDone, CHALLENGES.map((c) => c.id));
  state.projectsDone = known(m.projectsDone, PROJECTS.map((p) => p.id));
  const shop = m.shop && typeof m.shop === "object" ? m.shop : {};
  state.shop = {
    freeManager: !!shop.freeManager,
    cashBuys: Math.floor(num(shop.cashBuys)),
    samples: Math.floor(num(shop.samples)),
    crateDay: typeof shop.crateDay === "string" ? shop.crateDay : null,
  };
  state.boostUntil = num(m.boostUntil);
  state.lab = cleanLab(m.lab);
  state.dilemmaDeferUntil = num(m.dilemmaDeferUntil);
  state.nextDilemmaAt = num(m.nextDilemmaAt);
  state.lastDilemma = typeof m.lastDilemma === "string" ? m.lastDilemma : null;
  state.nextWindfallAt = num(m.nextWindfallAt);
  state.prestiged = !!m.prestiged;
  // Investor milestones go by the most investors ever held; older saves add
  // back the investors spent on forks.
  state.investorPeak = Math.max(Math.floor(num(m.investorPeak)), peakFromSave(num(raw?.investors), num(m.singularities)));
  state.autoUpgrades = !!m.autoUpgrades;
  // Saves from before the tutorial: anyone with real progress has played already.
  state.tutorial = readTutorial(m.tutorial, num(m.careerEarnings) > 0 || num(raw?.investors) > 0 || (raw?.biz || []).some((b, i) => (b?.owned || 0) > (i === 0 ? 1 : 0)));
  state.badgesEarned = Array.isArray(m.badgesEarned) ? m.badgesEarned.filter((id) => typeof id === "string") : [];
  state.museum = Array.isArray(m.museum) ? m.museum.filter((id) => isHistoryCardId(id)) : [];
  state.rigs = readRigs(m.rigs);
  state.bubble = cleanBubble(m.bubble);
  state.eventsDone = Array.isArray(m.eventsDone) ? [...new Set(m.eventsDone.filter((id) => typeof id === "string"))] : [];
  state.contractsDone = Array.isArray(m.contractsDone) ? [...new Set(m.contractsDone.filter((id) => typeof id === "string"))] : [];
  state.contract = m.contract && typeof m.contract === "object" ? m.contract : null;
  state.contractDeferUntil = num(m.contractDeferUntil);
  state.storyEvent = m.storyEvent && typeof m.storyEvent === "object" && typeof m.storyEvent.id === "string" ? { id: m.storyEvent.id } : null;
  state.storyDeferUntil = num(m.storyDeferUntil);
  state.nextBubbleAt = num(m.nextBubbleAt);
  state.modStamp = 1;
  const orient = raw?.orientation;
  state.orientation = orient === "portrait" || orient === "landscape" || orient === "auto" ? orient : "auto";
  state.challenge = readChallenge(m.challenge);
  state.dilemma =
    m.dilemma && Number(m.dilemma.expiresAt) > Date.now()
      ? { id: isDilemmaId(m.dilemma.id) ? m.dilemma.id : "grant", expiresAt: Number(m.dilemma.expiresAt) }
      : null;
  state.businessesBought = m.businessesBought == null ? null : Math.floor(num(m.businessesBought));
  state.managersHired = m.managersHired == null ? null : Math.floor(num(m.managersHired));
  state.prestigeCount = m.prestigeCount == null ? null : Math.floor(num(m.prestigeCount));
  state.playMs = m.playMs == null ? null : num(m.playMs);
  state.runStartedAt = m.runStartedAt == null ? 0 : num(m.runStartedAt);
  state.bestEra = m.bestEra == null ? null : Math.floor(num(m.bestEra));
  state.runs = readRuns(m.runs);
  state.milestones = readMilestones(m.milestones);
  state.companyName = cleanCompanyName(m.companyName);
  state.companyAsked = !!m.companyAsked;
  state.computeRecords = readComputeRecords(m.computeRecords);
  state.calendar = readCalendar(m.calendar);
  state.historyBest = readHistoryBest(m.historyBest);
  state.calendarTokens = Math.max(0, Math.floor(num(m.calendarTokens)));
  state.lastPlants = migrateFacilities(m.lastPlants).facilities;
  state.trackedSince = m.trackedSince == null ? 0 : num(m.trackedSince);
  state.trackedFromStart = !!m.trackedFromStart;
  // Parts that no longer fit their plant or its memory board are refunded
  // (see migrateFacilities).
  const { facilities, refund } = migrateFacilities(m.facilities);
  state.facilities = facilities;
  // Saves from before every build needed a supply get one free, once.
  if (!m.psuRule) grantMissingPsu(state.facilities);
  state.psuRule = true;
  if (refund > 0) state.cash = (state.cash || 0) + refund;
  state.news = readNews(m.news);
  // Older saves kept server output separately; it joins the one R&D pool.
  state.data = (Number.isFinite(state.data) ? state.data : 0) + readResearchData(m.researchData);
  state.techDone = readTechDone(m.techDone);
  state.techJob = readTechJob(m.techJob);
  state.techJob2 = readTechJob(m.techJob2);
  state.techQueue = readTechQueue(m.techQueue);
  // 1970s supplies moved to the Museum: give back the R&D old saves paid for
  // them, once (the ids are gone afterwards).
  refundMuseumSupplyResearch(state, m);
  state.companyYear = m.companyYear && Number.isFinite(m.companyYear.year) && Number.isFinite(m.companyYear.at) ? { year: m.companyYear.year, at: m.companyYear.at } : null;
  state.goalsDone = readGoalsDone(m.goalsDone);
  state.boughtX10 = !!m.boughtX10;
  state.hubSeen = !!m.hubSeen;
  // Saves from before 0.0.29 have no flag: grantStarter gives them one machine.
  state.starterGranted = !!m.starterGranted;
  state.readySeen = readReadySeen(m.readySeen || raw?.readySeen);
  state.benchOc = m.benchOc !== false;
  state.restartSeen = !!m.restartSeen;
}

function readChallenge(raw) {
  if (!raw || typeof raw.id !== "string") return null;
  const spec = CHALLENGES.find((entry) => entry.id === raw.id);
  const stored = raw.goal;
  const goal = typeof stored === "number" && Number.isFinite(stored) && stored > 0 ? stored : spec?.goal || 0;
  return { id: raw.id, startedAt: num(raw.startedAt), earnings: num(raw.earnings), goal };
}

// A save from a newer build loaded this session ({ version, extra }), or none.
// Every write keeps its version and the fields this build doesn't know
// (gameSave.js stampNewerSave), across prestige and forks too. Cleared when
// the save is reset or replaced.
let newerLoaded = null;

function pack(s) {
  collectBadges(s);
  settleRunRecords(s);
  ensureRunStartedAt(s);
  settleCareerEarnings(s);
  ensureManagersHired(s);
  // Written Earth-side up (lib/world.js), with the parked Space world and
  // which world was on screen beside it.
  const { view, worlds } = saveWorlds(s, Date.now());
  return stampNewerSave({ ...packFields(view), worlds, activeWorld: activeWorldOf(s) }, newerLoaded);
}

function packFields(s) {
  return {
    version: SAVE_VERSION,
    cash: Number.isFinite(s.cash) && s.cash >= 0 ? s.cash : 0,
    lifetime: Number.isFinite(s.lifetime) && s.lifetime >= 0 ? s.lifetime : 0,
    moonRocks: readMoonRocks(s.moonRocks),
    investors: Number.isFinite(s.investors) && s.investors >= 0 ? Math.floor(s.investors) : 0,
    investorPeak: investorPeak(s),
    autoUpgrades: !!s.autoUpgrades,
    briefingDay: s.briefingDay,
    streak: s.streak || 1,
    careerEarnings: s.careerEarnings || 0,
    singularities: s.singularities || 0,
    tokens: s.tokens || 0,
    grants: s.grants || [],
    data: s.data || 0,
    specialties: s.specialties || [],
    upgrades: s.upgrades || {},
    challengesDone: s.challengesDone || [],
    projectsDone: s.projectsDone || [],
    shop: s.shop,
    boostUntil: s.boostUntil || 0,
    lab: s.lab || null,
    dilemmaDeferUntil: s.dilemmaDeferUntil || 0,
    nextDilemmaAt: s.nextDilemmaAt || 0,
    lastDilemma: s.lastDilemma || null,
    nextWindfallAt: s.nextWindfallAt || 0,
    prestiged: !!s.prestiged,
    badgesEarned: s.badgesEarned || [],
    museum: s.museum || [],
    rigs: readRigs(s.rigs),
    eventsDone: s.eventsDone || [],
    contractsDone: s.contractsDone || [],
    contract: s.contract || null,
    contractDeferUntil: s.contractDeferUntil || 0,
    storyEvent: s.storyEvent || null,
    storyDeferUntil: s.storyDeferUntil || 0,
    bubble: s.bubble || null,
    nextBubbleAt: s.nextBubbleAt || 0,
    supply: s.supply,
    storage: s.storage || {},
    materialsMade: s.materialsMade || {},
    materialsSold: s.materialsSold || 0,
    erasOpened: s.erasOpened || [],
    eraBuild: s.eraBuild || null,
    gateHold: s.gateHold || null,
    // Staged timers (T5 items 61 and 62) and the HQ rooms built this run.
    stages: s.stages || [],
    roomsBuilt: Array.isArray(s.roomsBuilt) ? s.roomsBuilt : null,
    shortage: s.shortage || null,
    recall: s.recall || null,
    erasPaid: s.erasPaid || [],
    foreman: !!s.foreman,
    sawPit: !!s.sawPit,
    goalsDone: Array.isArray(s.goalsDone) ? s.goalsDone : [],
    boughtX10: !!s.boughtX10,
    hubSeen: !!s.hubSeen,
    starterGranted: !!s.starterGranted,
    readySeen: s.readySeen || null,
    benchOc: s.benchOc !== false,
    restartSeen: !!s.restartSeen,
    tutorial: s.tutorial || null,
    orientation: s.orientation || "auto",
    buyMode: normalizeBuyMode(s.buyMode),
    // While the app is in the background nothing is paid live, so a reload
    // must replay from the moment it was hidden.
    lastSeen: s.hiddenAt || Date.now(),
    researchJob: s.researchJob || null,
    upgradeJob: s.upgradeJob || null,
    projectJob: s.projectJob || null,
    refineJob: s.refineJob || null,
    challenge: s.challenge,
    dilemma: s.dilemma,
    businessesBought: Math.floor(s.businessesBought || 0),
    managersHired: Math.floor(s.managersHired || 0),
    prestigeCount: Math.floor(s.prestigeCount || 0),
    playMs: s.playMs || 0,
    // The one-time play time repair has run on this save.
    playMsChecked: true,
    runStartedAt: s.runStartedAt || 0,
    bestEra: Math.max(0, Math.floor(s.bestEra || 0)),
    runs: Array.isArray(s.runs) ? s.runs.slice(-40) : [],
    milestones: s.milestones || {},
    companyName: s.companyName || null,
    companyAsked: !!s.companyAsked,
    // The free-supply repair for builds from before every PC needed one has run.
    psuRule: true,
    computeRecords: s.computeRecords || [],
    calendar: s.calendar || null,
    historyBest: s.historyBest || {},
    calendarTokens: s.calendarTokens || 0,
    lastPlants: s.lastPlants || undefined,
    trackedSince: s.trackedSince || 0,
    trackedFromStart: !!s.trackedFromStart,
    facilities: readFacilities(s.facilities),
    news: readNews(s.news),
    techDone: readTechDone(s.techDone),
    techJob: readTechJob(s.techJob),
    techJob2: readTechJob(s.techJob2),
    techQueue: readTechQueue(s.techQueue),
    companyYear: s.companyYear || null,
    biz: s.biz.map((b, i) => ({
      id: BUSINESSES[i].id,
      owned: b.owned,
      manager: b.manager,
      managerOff: !!b.managerOff,
      running: b.running,
      progress: b.progress,
      activeMs: b.activeMs,
      commissionUntil: b.commissionUntil || 0,
    })),
  };
}

// `corrupt` is the unreadable save text when the slot holds one (or a save
// whose load threw): the caller pauses autosave and asks the player what to
// do, instead of a fresh game quietly saving over it.
function loadSave() {
  const slot = readSaveSlot();
  const data = slot.status === "ok" ? slot.data : null;
  // A newer build's save: keep its untouched text once, and its version and
  // unknown fields on every write (see migrateSave / stampNewerSave).
  newerLoaded = data?.newerVersion ? { version: data.newerVersion, extra: data.meta } : null;
  if (newerLoaded) keepNewerSave(slot.raw, newerLoaded.version);
  const state = freshState();
  if (!data) {
    applyBriefing(state);
    applyOrientation(state.orientation);
    return { state, offlineReport: null, corrupt: slot.status === "corrupt" ? slot.raw : null };
  }
  try {
    if (Number.isFinite(data.cash) && data.cash >= 0) state.cash = data.cash;
    if (Number.isFinite(data.lifetime) && data.lifetime >= 0) state.lifetime = data.lifetime;
    if (Number.isFinite(data.investors) && data.investors >= 0) state.investors = Math.floor(data.investors);
    state.streak = Math.min(10000, Math.max(1, Math.floor(num(data.streak, 1))));
    state.briefingDay = data.briefingDay || null;
    applySavedMeta(state, data);
    (Array.isArray(data.biz) ? data.biz : []).forEach((b, i) => {
      if (!state.biz[i] || !b) return;
      const cfg = BUSINESSES[i];
      const owned = Number.isFinite(b.owned) && b.owned > 0 ? Math.floor(b.owned) : 0;
      state.biz[i].owned = owned;
      state.biz[i].manager = !!b.manager;
      // Old saves have no switch: their managers load on.
      state.biz[i].managerOff = !!b.manager && !!b.managerOff;
      const progress = Number.isFinite(b.progress) && b.progress > 0 ? b.progress : 0;
      state.biz[i].progress = Math.min(progress, cfg.cycleMs);
      state.biz[i].running = !!b.running && !isManaged(state.biz[i]) && owned > 0;
      state.biz[i].activeMs = Number.isFinite(b.activeMs) && b.activeMs > 0 ? b.activeMs : 0;
      // A start-up timer can't be longer than a real one (a bad clock or an
      // edited code would otherwise lock the row).
      state.biz[i].commissionMs = Number.isFinite(b.commissionMs) && b.commissionMs > 0 ? Math.min(b.commissionMs, OPENING.maxMs) : COMMISSION_MS;
      state.biz[i].commissionUntil = Number.isFinite(b.commissionUntil) ? Math.min(b.commissionUntil, Date.now() + state.biz[i].commissionMs) : 0;
    });
    // Parts now open by year and research: keep what was bought fairly, refund
    // the rest (see settleClosedParts).
    const closedRefund = settleClosedParts(state);
    if (closedRefund > 0) state.cash = (state.cash || 0) + closedRefund;
    // Eras stopped making R&D points in 0.0.29: a save before Mainframes with
    // no research machine gets one free starter machine, once.
    grantStarter(state);
    // Existing saves shouldn't get unlock tours for plants they already have.
    if (!state.tutorial?.toursReady) {
      const hadProgress = (state.careerEarnings || 0) > 0 || (state.investors || 0) > 0 || (state.biz || []).some((b, i) => (b?.owned || 0) > (i === 0 ? 1 : 0));
      if (hadProgress) {
        state.tutorial.toursDone = FACILITY_TOURS.filter((tour) => tour.when(state)).map((tour) => tour.id);
      }
      state.tutorial.toursReady = true;
    }
    seedReadySeen(state);
    state.supply = data.supply;
    ensureSupply(state);
    state.storage = data.storage || {};
    state.materialsMade = data.materialsMade || {};
    state.materialsSold = data.materialsSold || 0;
    state.erasOpened = Array.isArray(data.erasOpened) ? data.erasOpened : [];
    state.eraBuild = data.eraBuild || null;
    state.gateHold = readGateHold(data.gateHold);
    state.stages = readStages(data.stages);
    state.roomsBuilt = Array.isArray(data.roomsBuilt) ? data.roomsBuilt : null;
    state.shortage = data.shortage && typeof data.shortage === "object" && Number.isFinite(data.shortage.until) ? data.shortage : null;
    // The parked Space world (Space Age Stage 2); a save from the first fork
    // on, written before Stage 2, gets a fresh one.
    state.worlds = data.worlds && typeof data.worlds === "object" ? data.worlds : {};
    state.moonRocks = readMoonRocks(data.moonRocks);
    ensureSpace(state);
    state.recall = data.recall || null;
    state.foreman = !!data.foreman;
    state.sawPit = !!data.sawPit;
    state.buyMode = normalizeBuyMode(data.buyMode);
    if (state.businessesBought == null) {
      state.businessesBought = state.biz.reduce((n, row, i) => n + Math.max(0, (row.owned || 0) - (i === 0 ? 1 : 0)), 0);
    }
    if (state.prestigeCount == null) state.prestigeCount = state.prestiged ? 1 : 0;
    // Before time away is replayed, so the estimate is time with the app open.
    settlePlayMs(state, Date.now(), !!data.meta?.playMsChecked);
    const storedEra = state.bestEra;
    if (storedEra == null) state.bestEra = Math.max(0, eraReachedIndex(state));
    // Saves from before HQ stayed open: open it if they ever had it.
    noteHubSeen(state);
    settleRunRecords(state);
    ensureRunStartedAt(state);
    settleCareerEarnings(state);
    ensureManagersHired(state);
    // Milestones for "Copy my stats": an older save starts the log now.
    if (!state.milestones || !state.trackedSince) startMilestones(state);
    state.orientation = data.orientation === "portrait" || data.orientation === "landscape" ? data.orientation : "auto";
    state.researchJob = data.researchJob || null;
    state.upgradeJob = data.upgradeJob || null;
    state.projectJob = data.projectJob || null;
    state.refineJob = data.refineJob || null;
    const prior = Number.isFinite(data.meta?.version) ? data.meta.version : 1;
    if (storedEra != null) state.bestEra = remapBestEra(storedEra, prior);
    // Era materials are paid once. A save from before them has paid for every
    // era it ever reached.
    state.erasPaid = Array.isArray(data.erasPaid)
      ? data.erasPaid.filter((id) => BUSINESSES.some((cfg) => cfg.id === id))
      : BUSINESSES.filter((cfg, i) => i > 0 && (i <= (state.bestEra || 0) || (state.biz[i]?.owned || 0) > 0 || (state.erasOpened || []).includes(cfg.id))).map((cfg) => cfg.id);
    // A save from before the hardware and era rework (v12): offer a fresh
    // start once. The save keeps working either way.
    state.restartSuggested = prior < 12 && ((state.lifetime || 0) > 0 || (state.investors || 0) > 0);
    if (prior < 3) {
      const held = new Set(state.badgesEarned || []);
      for (const id of legacyBadgeIds(state)) held.add(id);
      state.badgesEarned = [...held];
    }
    // Research and plant upgrades for saves from older builds (v11-v20);
    // none run on a save from a newer build (src/lib/saveUpgrades.js).
    upgradeSaveResearch(state, prior);
    noteCompanyYear(state);
    collectBadges(state);
    if (state.goalsDone == null || prior < 9) {
      state.goalsDone = state.goalsDone || [];
      settleGoals(state, { pay: false, migrate: true });
    }
    // Opened on a phone whose clock is behind the save: timed boosts keep the
    // time they had left.
    if (Number.isFinite(data.lastSeen) && data.lastSeen > Date.now()) rewindBoostClock(state, data.lastSeen - Date.now());
    // Earth is replayed from when it was last paid: the last save, or, when
    // Space was on screen, the moment Earth was parked (Space Age Stage 3).
    const earthFrom = data.activeWorld === "space" && Number.isFinite(data.earthPaidTo) ? Math.min(data.earthPaidTo, data.lastSeen || Date.now()) : data.lastSeen || Date.now();
    const rawAway = Math.max(Date.now() - earthFrom, 0);
    const elapsed = Math.min(rawAway, offlineCapMs(state));
    let offlineGain = 0;
    let rows = [];
    let short = [];
    let full = [];
    let held = null;
    let dataGain = 0;
    let rdCap = null;
    if (elapsed > 0) {
      // Managers, plants and R&D earn at OFFLINE_RATE while the app is closed.
      const rate = elapsed < AWAY_GRACE_MS ? 1 : OFFLINE_RATE;
      beginArrivalCatchup(state);
      // R&D comes from the research servers inside the replay (data).
      ({ gain: offlineGain, rows, short, full, held, data: dataGain, rdCap } = replayAway(state, elapsed, Date.now(), rate));
      endArrivalCatchup(state, elapsed);
    }
    // The parked Space world is paid from its own paidTo stamp (an older save
    // without one: from the last save), at OFFLINE_RATE, up to the away cap.
    if (state.worlds?.space && !Number.isFinite(state.worlds.space.paidTo)) state.worlds.space.paidTo = data.lastSeen || Date.now();
    const parked = {};
    payParked(state, Date.now(), parked);
    // The parked Space world's pay and Moon Rocks join the welcome-back sheet
    // (Space Age E1); Earth's rows come from the replay above.
    const space = parked.space ? spaceAwayBlock(parked.space.paid, parked.space.ms, parked.space.rocks) : null;
    if ((offlineGain > 0 || space) && elapsed >= AWAY_MODAL_MS) {
      state.offlineReport = { amount: offlineGain, awayMs: elapsed, rawAwayMs: rawAway, data: dataGain, rows, short, full, held, space, rdCap, rdFull: rdFull(state) };
    }
    applyBriefing(state);
    finishTimedWork(state, Date.now());
    // Back to the world that was on screen (nothing switches in play before
    // Stage 3, so this is Earth for every save today).
    if (data.activeWorld === "space" && switchWorld(state, "space")) state.worlds.earth.paidTo = Date.now();
    applyOrientation(state.orientation);
    return { state };
  } catch {
    const fallback = freshState();
    applyBriefing(fallback);
    return { state: fallback, offlineReport: null, corrupt: slot.raw };
  }
}

function announce(notes) {
  for (const note of notes) {
    if (note.type === "windfall") {
      toast("PATENT WINDFALL!", { description: `A licensing deal pays ${money(note.amount)}.` });
    }
    if (note.type === "speedfail") {
      const spec = CHALLENGES.find((entry) => entry.id === "speed");
      const minutes = spec ? Math.round(spec.limitMs / 60000) : 90;
      toast("Speedrun missed", { description: `${minutes} minutes ran out before ${money(note.goal || (spec ? spec.goal : 3.2e9))}.` });
    }
    if (note.type === "research") toast("Specialty committed", { description: "The other branches wait until the timeline is forked." });
    // Short (2 s, default 4 s): at 320-360 px it sits over the bought card's
    // ERA MASTERY line (playtest, Dec 26, 2026).
    if (note.type === "upgrade") toast("Upgrade installed", { description: "The line is back up.", duration: 2000 });
    if (note.type === "projectstart") toast("Project started", { description: "Crews are on site. Give them a moment." });
    if (note.type === "project") toast("Project finished", { description: "The bonus is permanent." });
    if (note.type === "ladder") toast(`Milestone: ${note.title}`, { description: `+${note.tokens} era tokens. Next rung in MORE > PROGRESS > RUNS.` });
    if (note.type === "stage") {
      const name = note.partId ? PARTS.find((p) => p.id === note.partId)?.name : null;
      const room = FACILITIES.find((f) => f.id === note.facilityId)?.name || "The room";
      if (note.kind === "install") toast(`${name || "A machine"} is online!`, { description: "It makes R&D points now." });
      else if (note.kind === "room") toast(`${room} is built`, { description: "You can fit it out now." });
      else if (note.kind === "bench") toast("The bench PC is ready", { description: "Benchmark done. It makes R&D points now." });
    }
    if (note.type === "refined") toast("Refinery batch done", { description: `${note.amount} ${REFINED[note.id]?.name || note.id} added.` });
    if (note.type === "history") {
      if (note.cards.length === 1) toast(`History card: ${note.cards[0].title}`, { description: "Added to MORE > PROGRESS > MUSEUM." });
      else toast(`${note.cards.length} history cards found`, { description: "Read them in MORE > PROGRESS > MUSEUM." });
    }
    if (note.type === "compute") {
      toast(`Compute record: ${note.record.name}`, {
        description: `Your plants pass ${flopsLabel(note.record.flops)}, the ${note.record.year} record. +${COMPUTE_RECORD_TOKENS} era tokens. See MORE > MUSEUM > RECORDS.`,
      });
    }
    if (note.type === "calendar") {
      const cfg = BUSINESSES.find((b) => b.id === note.id);
      const year = ERA_YEAR[note.id];
      toast(`${cfg?.name || note.id}: ${aheadLabel(note.ahead).toLowerCase()}`, {
        description: `Run calendar: ${year - note.ahead}. History got there in ${year}.${note.newBest ? " A new best." : ` Best: ${aheadLabel(note.best).toLowerCase()}.`}${note.tokens ? ` +${note.tokens} era token.` : ""}`,
      });
    }
    if (note.type === "era-open") {
      const cfg = BUSINESSES.find((b) => b.id === note.id);
      toast(`${cfg?.name || note.id} is open`, { description: "Set up and ready. Buy the first one on the game screen." });
    }
    if (note.type === "bubble") toast("DOT-COM BUBBLE!", { description: "Your web stock is soaring. The banner counts down to the pop." });
    if (note.type === "bubblepop") toast("The bubble popped", { description: "The web stock is worth nothing now. Sell sooner next time." });
    if (note.type === "contract-done") toast(note.spec?.title || "CONTRACT COMPLETE", { description: "The office paid in cash and era tokens." });
    if (note.type === "contract-fail") toast(note.spec?.title || "CONTRACT LAPSED", { description: "Nothing lost. The office will ask again later." });
  }
}

// Writes the save and tells the player, at most every 5 minutes, when the
// device refuses it (storage full or blocked) instead of failing silently.
const SAVE_WARN_EVERY_MS = 5 * 60 * 1000;
// How often a bump checks for new achievements.
const PROGRESS_NOTE_MS = 5000;
let saveWarnedAt = 0;
function storeSave(data, opts) {
  const ok = writeSaveData(data, opts);
  if (!ok) {
    const now = Date.now();
    if (now - saveWarnedAt >= SAVE_WARN_EVERY_MS) {
      saveWarnedAt = now;
      toast("Couldn't save your game", { description: "Device storage is full or blocked. Your progress stays while the game is open; free some space so it can save." });
    }
  }
  return ok;
}

export function useGame() {
  const stateRef = useRef(null);
  if (!stateRef.current) stateRef.current = freshState();
  const [renderTick, force] = useState(0);
  const [buyMode, setBuyModeState] = useState("x1");
  const setBuyMode = useCallback((mode) => {
    const next = normalizeBuyMode(mode);
    if (stateRef.current) stateRef.current.buyMode = next;
    setBuyModeState(next);
  }, []);
  const [ready, setReady] = useState(false);
  // False until a save is loaded, and while an unreadable save waits for the
  // player's choice: nothing is written over the slot until then.
  const restoredRef = useRef(false);
  const progressNotedRef = useRef(0);
  // An unreadable save found on load: { backup } (the newest backup, or null).
  const [saveTrouble, setSaveTrouble] = useState(null);
  const corruptRef = useRef(null);
  const bump = useCallback(() => {
    const s = stateRef.current;
    // Doing the last step finishes the tutorial. There is no extra Done button.
    if (s && tutorialCleared(s)) s.tutorial = { ...s.tutorial, done: true, replay: false };
    if (s) settleGoals(s, { pay: false });
    // Achievements are worked out from the whole state, so checking every
    // few seconds misses nothing; every bump (up to 4 a second) read the
    // achievement book from storage each time (audit Dec 5, 2026).
    const now = Date.now();
    if (now - progressNotedRef.current >= PROGRESS_NOTE_MS) {
      progressNotedRef.current = now;
      noteProgress(s);
    }
    force((n) => n + 1);
  }, []);
  const saveNow = useCallback(() => {
    if (!restoredRef.current) return;
    const s = stateRef.current;
    if (s && tutorialCleared(s)) s.tutorial = { ...s.tutorial, done: true, replay: false };
    storeSave(pack(s));
  }, []);

  useEffect(() => {
    const { state, corrupt } = loadSave();
    resetDisplayHolds();
    stateRef.current = state;
    setBuyModeState(normalizeBuyMode(state.buyMode));
    if (corrupt != null) {
      // Leave the unreadable save where it is and pause autosave until the
      // player picks a backup or a new game.
      corruptRef.current = corrupt;
      restoredRef.current = false;
      setSaveTrouble({ backup: readBackups()[0] || null });
    } else {
      restoredRef.current = true;
    }
    setReady(true);
    void cancelCapNotification();
    bump();
  }, [bump]);

  useEffect(() => {
    let lastWall = Date.now();
    let lastBadges = 0;
    // Refilled in full on every return to the screen (onVisibility). Kept as
    // it is on purpose (owner, Dec 9, 2026): it decides what short background
    // trips pay, which is economy. tests/unit/clockGuards.test.js pins it.
    let awayBudget = OFFLINE_CAP_MS;
    const dueTimers = new Map();

    const clearDue = (i) => {
      const entry = dueTimers.get(i);
      if (entry) clearTimeout(entry.id);
      dueTimers.delete(i);
    };

    // Pay from the cycle clock (cycleStart + cycleMs), not from summed ticks.
    // A late timer still pays the laps that already finished, and only once.
    const settleIndex = (i, dt) => {
      const s = stateRef.current;
      if (s.hiddenAt) return false;
      const st = s.biz[i];
      if (!st || st.owned <= 0) return false;
      const wall = Date.now();
      const cycle = effectiveCycleMs(ladderOf(s)[i], s);
      if (!(cycle > 0)) return false;
      if (!isManaged(st) && !st.running) {
        if (st.holdUntil && wall >= st.holdUntil) {
          s.biz[i] = { ...st, holdUntil: 0 };
          return true;
        }
        return false;
      }
      let next = st;
      if (!next.cycleStart) {
        const into = Math.min(Math.max(next.progress || 0, 0), Math.max(cycle - 1, 0));
        next = { ...next, cycleStart: wall - into, cycleAt: cycle, paidLaps: 0 };
      } else if (!next.cycleAt || Math.abs(next.cycleAt - cycle) > 0.5) {
        const old = next.cycleAt || cycle;
        const elapsedOld = wall - next.cycleStart;
        const frac = old > 0 ? (elapsedOld % old) / old : 0;
        next = { ...next, cycleStart: wall - frac * cycle, cycleAt: cycle, paidLaps: 0 };
      }
      const elapsed = Math.max(0, wall - next.cycleStart);
      next = { ...next, activeMs: next.activeMs + (dt || 0) };
      let paint = !st.cycleStart;
      if (isManaged(next)) {
        const laps = Math.floor(elapsed / cycle);
        const already = next.paidLaps || 0;
        next.progress = elapsed % cycle;
        if (laps > already) {
          const gain = creditCycles(s, i, laps - already, wall);
          next.paidLaps = laps;
          if (gain > 0) next.lastGain = { id: ++s.gainSeq, amount: gain, at: wall };
          paint = true;
        }
      } else if (elapsed >= cycle) {
        const gain = creditCycles(s, i, 1, wall);
        playCollect();
        next = {
          ...next,
          running: false,
          progress: 0,
          cycleStart: 0,
          paidLaps: 0,
          holdUntil: wall + 120,
        };
        if (gain > 0) next.lastGain = { id: ++s.gainSeq, amount: gain, at: wall };
        paint = true;
      } else {
        next.progress = elapsed;
        paint = !st.cycleStart;
      }
      if (next !== st) s.biz[i] = next;
      return paint;
    };

    const armDue = (i) => {
      const st = stateRef.current.biz[i];
      if (!st?.cycleStart || !(isManaged(st) || st.running)) {
        clearDue(i);
        return;
      }
      const cycle = effectiveCycleMs(ladderOf(stateRef.current)[i], stateRef.current);
      if (!(cycle > 0)) return;
      const key = `${st.cycleStart}:${Math.round(cycle)}`;
      const existing = dueTimers.get(i);
      if (existing?.key === key) return;
      clearDue(i);
      const elapsed = Math.max(0, Date.now() - st.cycleStart);
      const into = isManaged(st) ? elapsed % cycle : elapsed;
      const remain = Math.max(0, cycle - into);
      const token = st.cycleStart;
      const id = setTimeout(() => {
        dueTimers.delete(i);
        requestAnimationFrame(() => {
          const live = stateRef.current.biz[i];
          if (!live || live.cycleStart !== token) return;
          if (settleIndex(i, 0)) bump();
          armDue(i);
        });
      }, remain);
      dueTimers.set(i, { key, id });
    };

    // In the background the game stops paying live. Coming back pays the
    // time away like a closed app: at OFFLINE_RATE (full for a quick look),
    // up to the 24 hour cap, with the welcome-back report for long absences.
    // Pay `away` ms of time away (`rawAway` is how long it really was) the
    // way a closed app is paid, and restart every managed row's clock from
    // where the replay leaves it, so settleIndex does not pay the gap again
    // from the wall clock. Then save at once: until the next autosave the
    // stored save still points at the old moment, and a kill or crash in that
    // window paid the same absence twice (audit Dec 5, 2026).
    const payAway = (s, rawAway, away, now) => {
      s.biz = s.biz.map((st) => {
        if (!isManaged(st) || !st.cycleStart) return st;
        const cycle = st.cycleAt || effectiveCycleMs(ladderOf(s)[s.biz.indexOf(st)], s);
        const into = cycle > 0 ? Math.max(0, now - away - st.cycleStart) % cycle : 0;
        return { ...st, progress: into, cycleStart: 0, paidLaps: 0 };
      });
      let earthOut = null;
      let space = null;
      if (away > 0) {
        const rate = away < AWAY_GRACE_MS ? 1 : OFFLINE_RATE;
        if (spaceOnScreen(s)) {
          // Space on screen: its managers are paid; Earth's full replay runs
          // Earth-side up inside payParked below (Space Age Stage 3).
          const rocksBefore = moonOf(s).earned;
          const paid = paySpaceOnScreen(s, away, offlineCapMs(s), rate, now);
          space = spaceAwayBlock(paid, away, moonOf(s).earned - rocksBefore);
        } else {
          beginArrivalCatchup(s);
          earthOut = replayAway(s, away, now, rate);
          endArrivalCatchup(s, away);
        }
      }
      // Every parked world from its own paidTo stamp: no time is paid twice.
      const parked = {};
      payParked(s, now, parked);
      // Earth parked (Space on screen): its rows come from the parked replay.
      if (!earthOut && parked.earth?.ms > 0) earthOut = parked.earth;
      if (!space && parked.space) space = spaceAwayBlock(parked.space.paid, parked.space.ms, parked.space.rocks);
      const gain = earthOut?.gain || 0;
      if ((gain > 0 || space) && away >= AWAY_MODAL_MS) {
        const { rows = [], short = [], full = [], held = null, data: dataGain = 0, rdCap = null } = earthOut || {};
        s.offlineReport = { amount: gain, awayMs: away, rawAwayMs: rawAway, data: dataGain, rows, short, full, held, space, rdCap, rdFull: rdFull(s) };
      }
      lastWall = now;
      saveNow();
    };
    const onVisibility = () => {
      const s = stateRef.current;
      if (isPageHidden()) {
        if (!s.hiddenAt) s.hiddenAt = Date.now();
        void scheduleCapNotification(s);
        return;
      }
      void cancelCapNotification();
      if (!s.hiddenAt) return;
      const now = Date.now();
      if (s.hiddenAt > now + CLOCK_BACK_MS) rewindBoostClock(s, s.hiddenAt - now);
      const rawAway = Math.max(0, now - s.hiddenAt);
      s.hiddenAt = 0;
      payAway(s, rawAway, Math.min(rawAway, offlineCapMs(s)), now);
      awayBudget = OFFLINE_CAP_MS;
      bump();
    };
    let lastRender = 0;
    let iv = 0;
    const stopTick = () => {
      if (iv) clearInterval(iv);
      iv = 0;
      dueTimers.forEach((entry) => clearTimeout(entry.id));
      dueTimers.clear();
    };
    const tick = () => {
      const wall = Date.now();
      if (stateRef.current.hiddenAt) return;
      // Badges are worked out from the whole state: every few seconds is
      // enough while time passes (BADGE_EVERY_MS). Player actions still count
      // at once, through the save they trigger (pack -> collectBadges).
      if (wall - lastBadges >= BADGE_EVERY_MS || wall < lastBadges) {
        lastBadges = wall;
        collectBadges(stateRef.current);
      }
      // The clock moved back while the game is open: timed boosts keep the
      // time they had left (rewindBoostClock); stages and lab timers settle
      // themselves in finishTimedWork.
      if (wall < lastWall - CLOCK_BACK_MS) rewindBoostClock(stateRef.current, lastWall - wall);
      const raw = Math.max(0, wall - lastWall);
      lastWall = wall;
      // A stalled timer or a clock moved forward while the game is on screen
      // is paid like time away: OFFLINE_RATE, out of the catch-up budget.
      const jump = isPageHidden() ? null : visibleCatchup(raw, awayBudget);
      if (jump) {
        const s = stateRef.current;
        awayBudget = jump.budget;
        payAway(s, raw, Math.min(jump.away, offlineCapMs(s)), wall);
        bump();
        return;
      }
      const slice = cappedTick(raw, isPageHidden(), awayBudget);
      awayBudget = slice.budget;
      const dt = slice.dt;
      if (!(dt > 0)) return;
      const s = stateRef.current;
      let dirty = false;
      s.biz.forEach((st, i) => {
        if (st.owned <= 0) return;
        if ((st.commissionUntil || 0) > wall && !isManaged(st) && !st.running) {
          dirty = true;
          return;
        }
        if (settleIndex(i, dt)) dirty = true;
        armDue(i);
      });
      s.data = (s.data || 0) + dataPerSecond(s) * (dt / 1000);
      // Space on screen (Space Age Stage 3): Earth-only systems pause (plant
      // cash, era set-up, Earth events, calendar and records); shared timers
      // (R&D points, research, lab, boosts) keep running.
      const space = spaceOnScreen(s);
      const business = space ? 0 : businessIncomePerSecond(s, wall);
      const plant = space ? 0 : facilityReport(s, business).perSecond * (dt / 1000);
      if (plant > 0) creditAmount(s, plant, wall);
      if (!space && noteFacilityNews(s, business)) dirty = true;
      if (noteHubSeen(s)) dirty = true;
      const researchMoved = advanceResearch(s, dt);
      if (researchMoved === "done") dirty = true;
      if (!s.runStartedAt) s.runStartedAt = wall;
      s.playMs = (s.playMs || 0) + playStep(dt, NORMAL_TICK_MS);
      if (!space && noteMilestones(s, wall)) dirty = true;
      const reachedNow = space ? [] : noteCalendar(s, wall);
      if (reachedNow.length) dirty = true;
      if (autoBuyUpgrade(s, wall)) dirty = true;
      // No dilemma starts while Welcome Back, the prestige report, What's New
      // or the fresh-start offer is up.
      const blocked = !!s.offlineReport || !!s.prestigeReport || (!!s.restartSuggested && !s.restartSeen) || notesUnseen() || !!currentArrival(s);
      const historyNotes = space ? [] : playHistory(s, wall, { blocked, hidden: false });
      const eventUp = !!s.storyEvent || s.contract?.status === "offered";
      const notes = (space ? [] : tickDilemma(s, wall, { blocked: blocked || eventUp })).concat(finishTimedWork(s, wall), space ? [] : tickBubble(s, wall), historyNotes);
      const cards = space ? [] : collectHistory(s);
      if (cards.length) notes.push({ type: "history", cards });
      const built = space ? null : finishEraBuild(s, wall);
      if (built) {
        queueEraArrival(s, built);
        notes.push({ type: "era-open", id: built });
      }
      for (const r of space ? [] : noteComputeRecords(s)) notes.push({ type: "compute", record: r });
      for (const r of reachedNow) notes.push({ type: "calendar", ...r });
      if (notes.length) {
        announce(notes);
        dirty = true;
      }
      // A running TECH project (techJob) advances every tick, so the R&D nav
      // bar, its rows and the queue countdowns paint with it (GD-15, Dec 2):
      // once a second while it runs, on the fast cadence near the end
      // (JOB_FINISH_MS). Short row timers (commission, hold) stay fast.
      const jobRunning = !!(s.researchJob || s.techJob || s.techJob2 || s.upgradeJob || s.projectJob || s.refineJob);
      if (s.biz.some((row) => (row.commissionUntil || 0) > wall || (row.holdUntil || 0) > wall)) dirty = true;
      else if (jobRunning && jobFinishingSoon(s, wall)) dirty = true;
      // Long stage bars (installs up to an hour, era set-up) only need a
      // once-a-second paint, not the 4 Hz one (T5 item 45, battery).
      // A row whose short warning is up or still settling needs a look now
      // and then for its smoothed level to move (shortHold.js), even when
      // nothing else on the screen changes: a stopped manual row that just
      // ran out of paper never painted again (Dec 5, 2026). Display only.
      const passive = plant > 0 || jobRunning || researchMoved === "gain" || (s.stages || []).length > 0 || !!s.eraBuild
        || (!space && s.biz.some((row, i) => row.owned > 0 && shortBusy(BUSINESSES[i]?.id)));
      // Payouts and finished work paint on the short cadence. A plant or
      // research counter that is merely counting paints about once a second.
      if (dirty && wall - lastRender >= RENDER_MS) {
        lastRender = wall;
        bump();
      } else if (!dirty && passive && wall - lastRender >= DISPLAY_MS) {
        lastRender = wall;
        bump();
      }
    };
    const startTick = () => {
      if (iv) return;
      lastWall = Date.now();
      iv = setInterval(tick, TICK_MS);
    };
    const hideWork = () => {
      document.documentElement.dataset.paused = "1";
      stopTick();
    };
    const showWork = () => {
      delete document.documentElement.dataset.paused;
      startTick();
      stateRef.current.biz.forEach((_, i) => armDue(i));
    };
    const onVisibilityWrapped = () => {
      if (isPageHidden()) {
        onVisibility();
        hideWork();
        return;
      }
      onVisibility();
      showWork();
    };
    document.addEventListener("visibilitychange", onVisibilityWrapped);
    if (isPageHidden()) onVisibilityWrapped();
    else startTick();
    return () => {
      document.removeEventListener("visibilitychange", onVisibilityWrapped);
      delete document.documentElement.dataset.paused;
      stopTick();
    };
  }, [bump, saveNow]);

  useEffect(() => {
    const save = () => {
      const s = stateRef.current;
      if (!restoredRef.current) return;
      storeSave(pack(s));
    };
    const iv = setInterval(save, SAVE_INTERVAL_MS);
    const onHide = () => {
      if (isPageHidden()) save();
    };
    window.addEventListener("pagehide", save);
    document.addEventListener("visibilitychange", onHide);
    return () => {
      save();
      clearInterval(iv);
      window.removeEventListener("pagehide", save);
      document.removeEventListener("visibilitychange", onHide);
    };
  }, []);

  const buy = useCallback(
    (i) => {
      const s = stateRef.current;
      const now = Date.now();
      const purchased = buyBusiness(s, i, buyMode, now);
      if (!purchased.ok) return;
      const { count, before, after, beforeGen, afterGen, goalPay } = purchased;
      const cfg = ladderOf(s)[i];
      if (before === 0) queueEraArrival(s, cfg.id);
      if (afterGen && afterGen.id !== beforeGen?.id) queueGenerationArrival(s, cfg.id, afterGen);
      playBuy();
      // Celebrate each milestone this purchase reached.
      const reached = MILESTONES.filter((ms) => before < ms.owned && after >= ms.owned);
      if (reached.length) buzzStrong();
      else buzzLight();
      if (reached.length) {
        const what = reached.map((ms) => (ms.speed ? `${ms.speed}× speed` : `${ms.mult}× pay`)).join(", ");
        toast(`${cfg.name}: ${reached[reached.length - 1].owned} owned!`, { description: `${what} · +${2 * reached.length} era tokens` });
        s.biz[i] = { ...s.biz[i], milestoneAt: now };
      }
      if (afterGen && afterGen.id !== beforeGen?.id && before > 0) {
        toast(afterGen.name, { description: `${afterGen.year}. ${afterGen.tagline}` });
      }
      if (goalPay?.reward > 0) toast("Goal complete", { description: `+${money(goalPay.reward)} cash` });
      saveNow();
      bump();
    },
    [buyMode, bump]
  );

  const hire = useCallback(
    (i) => {
      const s = stateRef.current;
      if (!hireManager(s, i, Date.now())) return;
      buzzLight();
      saveNow();
      bump();
    },
    [bump]
  );

  // Pause or resume a hired manager. Off: the row stops where it is (the
  // part-done cycle is dropped) and runs by tap. On: a clean cycle from now.
  const toggleManager = useCallback(
    (i) => {
      const s = stateRef.current;
      const st = s.biz[i];
      if (!st?.manager) return;
      const off = !st.managerOff;
      const now = Date.now();
      const cycle = effectiveCycleMs(ladderOf(s)[i], s);
      s.biz = s.biz.map((b, j) =>
        j === i
          ? off
            ? { ...b, managerOff: true, running: false, progress: 0, cycleStart: 0, paidLaps: 0, holdUntil: 0 }
            : { ...b, managerOff: false, running: true, progress: 0, cycleStart: now, cycleAt: cycle, paidLaps: 0, holdUntil: 0 }
          : b,
      );
      buzzLight();
      saveNow();
      bump();
    },
    [bump, saveNow]
  );

  const run = useCallback(
    (i) => {
      const s = stateRef.current;
      const st = s.biz[i];
      const now = Date.now();
      if ((st.commissionUntil || 0) > now) return;
      // Already running: the picture shakes by itself (IconTile); nothing
      // in the game changes, so nothing redraws.
      if (st.owned > 0 && !isManaged(st) && st.running) return;
      if (startRun(s, i, now)) {
        saveNow();
        bump();
      }
    },
    [bump, saveNow]
  );

  const runAll = useCallback(() => {
    const s = stateRef.current;
    if (!startAllRuns(s, Date.now())) return;
    saveNow();
    bump();
  }, [bump, saveNow]);

  const buyForeman = useCallback(() => {
    if (!takeForeman(stateRef.current)) return;
    playBuy();
    saveNow();
    bump();
  }, [bump]);

  // Field engineers (T5 item 61): installs take half as long. R&D points.
  const buyFieldEngineers = useCallback(() => {
    if (!takeFieldEngineers(stateRef.current).ok) return;
    playBuy();
    saveNow();
    bump();
  }, [bump]);

  const upgradeStorage = useCallback(
    (key) => {
      if (!buyStorage(stateRef.current, key)) return;
      playBuy();
      saveNow();
      bump();
    },
    [bump]
  );

  const refine = useCallback(
    (key) => {
      if (!startRefine(stateRef.current, key, Date.now())) return;
      playBuy();
      saveNow();
      bump();
    },
    [bump]
  );

  const sellStock = useCallback(
    (key, amount) => {
      const cash = sellMaterial(stateRef.current, key, amount, Date.now());
      if (!(cash > 0)) return;
      playBuy();
      saveNow();
      bump();
    },
    [bump]
  );

  const swapStock = useCallback(
    (from, to, amount) => {
      if (!swapMaterial(stateRef.current, from, to, amount, Date.now())) return;
      playBuy();
      saveNow();
      bump();
    },
    [bump]
  );

  const openEraAt = useCallback(
    (index) => {
      // The era sets up first; its arrival card comes when it opens (tick).
      if (!openEra(stateRef.current, index, Date.now())) return;
      playBuy();
      saveNow();
      bump();
    },
    [bump]
  );

  const purchaseUpgrade = useCallback(
    (index, kind) => {
      if (!buyUpgrade(stateRef.current, index, kind)) return;
      playBuy();
      saveNow();
      bump();
    },
    [bump]
  );

  const purchaseShop = useCallback(
    (id) => {
      const result = buyShopItem(stateRef.current, id, Date.now());
      if (!result.ok) return result;
      if (result.detail) toast(result.detail);
      saveNow();
      bump();
      return result;
    },
    [bump]
  );

  const runLabProject = useCallback(
    (id) => {
      const result = buyLabProject(stateRef.current, id, Date.now());
      if (!result.ok) return result;
      if (result.detail) toast(result.detail);
      saveNow();
      bump();
      return result;
    },
    [bump]
  );

  const chooseSpecialty = useCallback(
    (id) => {
      const why = specialtyBlock(stateRef.current, id);
      if (why || !beginResearch(stateRef.current, id, Date.now())) {
        if (why) toast("Can't start that research", { description: why });
        return;
      }
      toast("Researching", { description: "The R&D points are spent; the lab needs 20 seconds to finish." });
      saveNow();
      bump();
    },
    [bump]
  );

  // Leave the current challenge: no reward, and you keep playing this run as
  // a normal run.
  const abandonChallenge = useCallback(() => {
    const s = stateRef.current;
    const spec = CHALLENGES.find((entry) => entry.id === s.challenge?.id);
    if (!spec) return;
    if (!window.confirm(`Abandon the ${spec.name} challenge?\n\nYou won't get its reward this time. You keep playing this run as a normal run, and you can try the challenge again later.`)) return;
    failChallenge(s);
    s.modStamp = (s.modStamp || 0) + 1;
    saveNow();
    bump();
    toast("Challenge abandoned", { description: "This run carries on as a normal run." });
  }, [bump, saveNow]);

  const startChallenge = useCallback((id) => {
    const s = stateRef.current;
    if (s.challenge) return;
    // Challenges open after the first prestige.
    if (!s.prestiged) return;
    if ((s.challengesDone || []).includes(id)) return;
    const label = id === "glass" ? "Glass Ceiling" : id === "noboss" ? "No Bosses" : "Speedrun";
    if (!window.confirm(`Start the ${label} challenge?\n\nYou lose this run's cash, businesses, managers, upgrades and facility parts.\nYou keep investors, research, tokens and badges.`)) return;
    pushRun(s, { investorsGained: 0 });
    const meta = snapshotMeta(s, { resetRunUpgrades: true });
    const next = freshState();
    Object.assign(next, meta);
    next.biz = freshBiz(id === "glass" ? "glass" : undefined);
    next.cash = 0;
    next.lifetime = 0;
    const spec = CHALLENGES.find((entry) => entry.id === id);
    const startedAt = Date.now();
    next.runStartedAt = startedAt;
    next.challenge = { id, startedAt, earnings: 0, goal: scaledChallengeGoal(spec, next) };
    next.dilemma = null;
    resetDisplayHolds();
    stateRef.current = next;
    saveNow();
    bump();
  }, [bump, saveNow]);

  const chooseDilemma = useCallback(
    (choice) => {
      const result = resolveDilemma(stateRef.current, choice, Date.now());
      if (!result) return;
      if (result.type === "choice") toast(result.title, { description: `${result.summary}.` });
      if (result.type === "defer") toast("Deferred", { description: "The board will ask again in 5 minutes." });
      saveNow();
      bump();
    },
    [bump]
  );

  const chooseStoryEvent = useCallback(
    (choice) => {
      const result = applyStoryChoice(stateRef.current, choice, Date.now());
      if (!result) return;
      if (result.type === "choice") {
        const summary = describeEffects(result.effects || {}) || "The event is in the logbook.";
        toast(result.title, { description: `${summary}.` });
      }
      if (result.type === "defer") toast("Deferred", { description: "The story will wait 5 minutes." });
      saveNow();
      bump();
    },
    [bump]
  );

  const acceptContractOffer = useCallback(() => {
    if (!acceptContract(stateRef.current, Date.now())) return;
    saveNow();
    bump();
  }, [bump]);

  const skipContractOffer = useCallback(() => {
    if (!skipContract(stateRef.current, Date.now())) return;
    toast("Contract skipped", { description: "Nothing lost. The office will ask again later." });
    saveNow();
    bump();
  }, [bump]);

  const cashOut = useCallback(() => {
    const result = cashOutBubble(stateRef.current, Date.now());
    if (!result) return;
    playCollect();
    toast("Sold at the top", { description: `Your web stock paid ${money(result.amount)}.` });
    saveNow();
    bump();
  }, [bump, saveNow]);

  const dismissPrestigeReport = useCallback(() => {
    const s = stateRef.current;
    if (!s.prestigeReport) return;
    s.prestigeReport = null;
    bump();
  }, [bump]);

  const dismissOffline = useCallback(() => {
    const s = stateRef.current;
    if (!s.offlineReport) return;
    s.offlineReport = null;
    playCollect();
    bump();
  }, [bump]);

  // Tutorial: a manual step's button, skipping, and replaying from Help.
  const dismissArrivalCard = useCallback(() => {
    dismissArrival(stateRef.current);
    bump();
  }, [bump]);

  const tutorialNext = useCallback((id) => {
    const s = stateRef.current;
    const t = s.tutorial || blankTutorial();
    if (!TUTORIAL_STEPS.some((step) => step.id === id) || t.seen.includes(id)) return;
    const seen = [...t.seen, id];
    const finished = id === TUTORIAL_STEPS[TUTORIAL_STEPS.length - 1].id;
    s.tutorial = { ...t, seen, done: finished || t.done, replay: finished ? false : t.replay };
    saveNow();
    bump();
  }, [bump, saveNow]);

  const tutorialSkip = useCallback(() => {
    const s = stateRef.current;
    s.tutorial = { ...(s.tutorial || blankTutorial()), skipped: true, replay: false };
    saveNow();
    bump();
  }, [bump, saveNow]);

  const tutorialReplay = useCallback(() => {
    const s = stateRef.current;
    const t = s.tutorial || blankTutorial();
    s.tutorial = {
      ...blankTutorial(),
      replay: true,
      tips: [...(t.tips || [])],
      tipsOff: !!t.tipsOff,
      toursSeen: [...(t.toursSeen || [])],
      toursSkipped: [...(t.toursSkipped || [])],
      toursDone: [...(t.toursDone || [])],
      toursReady: true,
    };
    saveNow();
    bump();
  }, [bump, saveNow]);

  const noteTutorialPage = useCallback((id) => {
    const s = stateRef.current;
    if (!markOpened(s, id)) return;
    saveNow();
    bump();
  }, [bump, saveNow]);

  const tourNext = useCallback((stepId) => {
    const s = stateRef.current;
    const t = s.tutorial || blankTutorial();
    if ((t.toursSeen || []).includes(stepId)) return;
    const toursSeen = [...(t.toursSeen || []), stepId];
    const toursDone = [...(t.toursDone || [])];
    for (const tour of FACILITY_TOURS) {
      if (toursDone.includes(tour.id) || (t.toursSkipped || []).includes(tour.id)) continue;
      if (tour.steps.every((step) => toursSeen.includes(step.id)) && !toursDone.includes(tour.id)) toursDone.push(tour.id);
    }
    s.tutorial = { ...t, toursSeen, toursDone };
    saveNow();
    bump();
  }, [bump, saveNow]);

  const tourSkip = useCallback((tourId) => {
    const s = stateRef.current;
    const t = s.tutorial || blankTutorial();
    if (!tourId || (t.toursSkipped || []).includes(tourId)) return;
    s.tutorial = { ...t, toursSkipped: [...(t.toursSkipped || []), tourId] };
    saveNow();
    bump();
  }, [bump, saveNow]);

  // One-time tips: mark one seen, turn them all off, or bring them back.
  const tipSeen = useCallback((id) => {
    const s = stateRef.current;
    const t = s.tutorial || blankTutorial();
    if ((t.tips || []).includes(id)) return;
    s.tutorial = { ...t, tips: [...(t.tips || []), id], tipsShown: (t.tipsShown || []).filter((x) => x !== id) };
    saveNow();
    bump();
  }, [bump, saveNow]);

  // A tip went on screen: keep it up until GOT IT (see currentTip).
  const tipShown = useCallback((id) => {
    const s = stateRef.current;
    const t = s.tutorial || blankTutorial();
    if ((t.tipsShown || []).includes(id) || (t.tips || []).includes(id)) return;
    s.tutorial = { ...t, tipsShown: [...(t.tipsShown || []), id] };
    saveNow();
  }, [saveNow]);

  const setAutoUpgrades = useCallback((on) => {
    const s = stateRef.current;
    s.autoUpgrades = !!on;
    saveNow();
    bump();
  }, [bump, saveNow]);

  const setTipsOff = useCallback((off) => {
    const s = stateRef.current;
    const t = s.tutorial || blankTutorial();
    // Turning tips back on shows them all again from the start.
    s.tutorial = { ...t, tipsOff: !!off, tips: off ? [...(t.tips || [])] : [], tipsShown: [] };
    saveNow();
    bump();
  }, [bump, saveNow]);

  const prestige = useCallback(() => {
    const s = stateRef.current;
    if (s.challenge) return;
    const gained = investorsFor(s.lifetime);
    if (!Number.isFinite(gained) || gained < 1) return;
    const nextInvestors = s.investors + gained;
    if (!Number.isFinite(nextInvestors) || nextInvestors < 0) return;
    const noun = gained === 1 ? "investor" : "investors";
    const now = Date.now();
    const incomeNow = empireFactors(s, now).total;
    const after = empireFactors({ ...s, investors: nextInvestors }, now).total;
    const have = s.investors || 0;
    const doubles = gained >= Math.max(1, have);
    const lines = [
      `Prestige and start over with ${gained} new ${noun}?`,
      "",
      `Investors: ${have} now → ${nextInvestors} after.`,
      `Income: ×${incomeNow.toFixed(2)} now → ×${after.toFixed(2)} after.`,
    ];
    if (!doubles && have > 0) {
      lines.push("", "This is less than double your investors. Most players wait until a prestige at least doubles them.");
    }
    lines.push("", "You lose your cash, businesses, managers, upgrades and facility parts.", "You keep your investors (each one boosts all income forever), research, tokens and badges.");
    if (!window.confirm(lines.join("\n"))) return;
    buzzStrong();
    const applied = applyPrestige(s, now);
    if (!applied) return;
    const { next, firstTime } = applied;
    resetDisplayHolds();
    stateRef.current = next;
    saveNow();
    bump();
    toast(`${applied.gained} ${noun} joined!`, { description: "Everything now earns more. Rebuild faster than before." });
    if (firstTime || applied.gained) {
      for (const ms of INVESTOR_MILESTONES) {
        if (investorPeak(s) < ms.at && next.investorPeak >= ms.at) toast(`Unlocked: ${ms.title}`, { description: ms.text });
      }
    }
  }, [bump]);

  const forkTimeline = useCallback(() => {
    const s = stateRef.current;
    if (s.challenge) return;
    const bill = forkCost(s.singularities || 0);
    if ((s.investors || 0) < bill) return;
    if (singularityMult((s.singularities || 0) + 1) <= singularityMult(s.singularities || 0)) return;
    if (!window.confirm(`Fork the timeline?\n\nThis spends ${bill} investors and starts your run over (cash, businesses, managers, upgrades and facility parts).\nYou get: income x${singularityMult((s.singularities || 0) + 1).toFixed(1)} forever (now x${singularityMult(s.singularities || 0).toFixed(1)}) and another research slot.\nYou keep: your other investors, research, tokens and badges.`)) return;
    const applied = applyFork(s, Date.now());
    if (!applied) return;
    resetDisplayHolds();
    stateRef.current = applied.next;
    saveNow();
    bump();
    toast("Timeline forked", { description: `Income x${singularityMult(applied.next.singularities).toFixed(1)} forever. Another research slot is open.` });
  }, [bump]);

  const reset = useCallback(() => {
    if (corruptRef.current != null) return;
    clearSaveData();
    newerLoaded = null;
    const next = freshState();
    applyBriefing(next);
    resetDisplayHolds();
    stateRef.current = next;
    bump();
  }, [bump]);

  // Backup code for the current empire. Saves first so the code is up to date.
  const exportSave = useCallback(async () => {
    const packed = pack(stateRef.current);
    if (restoredRef.current) storeSave(packed);
    return encodeSave(packed);
  }, []);

  // Replace the whole empire with a save from a backup code (already decoded
  // and checked by decodeSave). The normal loader runs on it, so it is cleaned
  // the same way as any save, and away time since the backup is paid as usual.
  const importSave = useCallback(
    (data) => {
      if (!data || typeof data !== "object") return false;
      // An unreadable save being replaced is copied aside first.
      if (corruptRef.current != null) keepCorruptSave(corruptRef.current);
      if (!storeSave(data, { backup: "force" })) return false;
      const { state, corrupt } = loadSave();
      if (corrupt != null) return false;
      resetDisplayHolds();
      stateRef.current = state;
      corruptRef.current = null;
      restoredRef.current = true;
      setSaveTrouble(null);
      saveNow();
      bump();
      return true;
    },
    [bump, saveNow]
  );

  // The two ways out of an unreadable save (Save Data Corrupted prompt).
  // Both copy the unreadable text aside (CORRUPT_KEY) before replacing it.
  const restoreLatestBackup = useCallback(() => {
    const latest = readBackups()[0];
    if (!latest) return false;
    const ok = importSave(latest.data);
    if (ok) toast("Backup restored", { description: "Autosave is back on." });
    return ok;
  }, [importSave]);
  const startNewAfterCorrupt = useCallback(() => {
    if (corruptRef.current != null) keepCorruptSave(corruptRef.current);
    clearSaveData();
    newerLoaded = null;
    const next = freshState();
    applyBriefing(next);
    resetDisplayHolds();
    stateRef.current = next;
    corruptRef.current = null;
    restoredRef.current = true;
    setSaveTrouble(null);
    saveNow();
    bump();
  }, [bump, saveNow]);

  const touchBriefing = useCallback(() => {
    if (applyBriefing(stateRef.current)) bump();
  }, [bump]);

  const markReadyView = useCallback((bucket, prefix) => {
    if (markReadySeen(stateRef.current, bucket, Date.now(), prefix || "")) {
      saveNow();
      bump();
    }
  }, [bump, saveNow]);

  // One object per render tick (bump), so consumers of the game context see a
  // new value only when the game has something new to show, not on every
  // re-render of the provider (audit Dec 5, 2026).
  return useMemo(() => ({
    ready,
    state: stateRef.current,
    saveTrouble,
    restoreLatestBackup,
    startNewAfterCorrupt,

    buyMode,
    setBuyMode,
    markReadyView,
    // EARTH / SPACE (Space Age Stage 3; the toggle itself is C2). The world
    // you go back to is paid for its time parked (lib/world.js enterWorld).
    // Moon Rocks (Space Age Stage 4): rocks only, never cash.
    buyMoonBoost: (id) => {
      if (!buyMoonBoost(stateRef.current, id)) return false;
      saveNow();
      bump();
      return true;
    },
    switchWorld: (id) => {
      const s = stateRef.current;
      const entered = enterWorld(s, id, Date.now());
      if (!entered) return false;
      resetDisplayHolds();
      // What the world just earned while parked (Space Age E2).
      if (entered.paid > 0) toast(`${id === "space" ? "SPACE" : "EARTH"}: +${money(entered.paid)}`, { description: `Earned while parked for ${awayLabel(entered.ms)}, at half speed.` });
      saveNow();
      bump();
      return true;
    },
    buy,
    hire,
    run,
    runAll,
    toggleManager,
    buyForeman,
    buyFieldEngineers,
    startTech: (id) => {
      const started = startResearch(stateRef.current, id);
      if (!started.ok) return;
      saveNow();
      bump();
    },
    queueTech: (id) => {
      if (!queueResearch(stateRef.current, id).ok) return;
      saveNow();
      bump();
    },
    unqueueTech: (id) => {
      if (!unqueueResearch(stateRef.current, id).ok) return;
      saveNow();
      bump();
    },
    buyQueueSlot: () => {
      if (!buyQueueSlot(stateRef.current).ok) return;
      saveNow();
      bump();
    },
    buyAwayShift: () => {
      if (!buyAwayShift(stateRef.current).ok) return;
      saveNow();
      bump();
    },
    // Name the company (or keep the default: null). Either way it was asked.
    nameCompany: (name) => {
      setCompanyName(stateRef.current, name);
      saveNow();
      bump();
    },
    dismissRestart: () => {
      const s = stateRef.current;
      s.restartSeen = true;
      s.restartSuggested = false;
      saveNow();
      bump();
    },
    toggleBenchOc: () => {
      const s = stateRef.current;
      s.benchOc = s.benchOc === false;
      saveNow();
      bump();
    },
    rebuildFacilities: () => {
      const s = stateRef.current;
      const now = Date.now();
      // Plants are Earth's: Earth's income sets the budget and pays (Space Age E1).
      const earth = earthView(s);
      const done = rebuildPlants(s, { maxCost: Math.max(0, incomePerSecond(earth, now)) * REBUILD_SECONDS, businessPerSecond: businessIncomePerSecond(earth, now) });
      if (done.bought > 0) {
        if (!spaceOnScreen(s)) noteFacilityNews(s, businessIncomePerSecond(s, Date.now()));
        buzzLight();
        playBuy();
        saveNow();
        bump();
      }
      return done;
    },
    buyFacilityPart: (facilityId, partId) => {
      const bought = purchasePart(stateRef.current, facilityId, partId);
      if (!bought.ok) return bought;
      noteFacilityNews(stateRef.current, businessIncomePerSecond(stateRef.current, Date.now()));
      buzzLight();
      playBuy();
      saveNow();
      bump();
      return bought;
    },
    setOrientation: (orientation) => {
      const s = stateRef.current;
      if (orientation !== "auto" && orientation !== "portrait" && orientation !== "landscape") return;
      s.orientation = orientation;
      applyOrientation(orientation);
      saveNow();
      bump();
    },
    saveBenchRig: () => {
      const done = saveRig(stateRef.current);
      if (done.ok) {
        saveNow();
        bump();
      }
      return done;
    },
    deleteBenchRig: (id) => {
      const done = deleteRig(stateRef.current, id);
      if (done.ok) {
        saveNow();
        bump();
      }
      return done;
    },
    prestige,
    reset,
    dismissOffline,
    dismissArrivalCard,
    chooseStoryEvent,
    acceptContractOffer,
    skipContractOffer,
    purchaseUpgrade,
    upgradeStorage,
    openEraAt,
    sellStock,
    swapStock,
    refine,
    purchaseShop,
    chooseSpecialty,
    runLabProject,
    startChallenge,
    abandonChallenge,
    dismissPrestigeReport,
    chooseDilemma,
    cashOut,
    forkTimeline,
    touchBriefing,
    exportSave,
    importSave,
    tutorialNext,
    tipShown,
    tutorialSkip,
    tutorialReplay,
    noteTutorialPage,
    tourNext,
    tourSkip,
    tipSeen,
    setTipsOff,
    setAutoUpgrades,
  }), [renderTick, ready, saveTrouble, restoreLatestBackup, startNewAfterCorrupt, buyMode, setBuyMode, markReadyView, buy, hire, run, runAll, toggleManager, buyForeman, buyFieldEngineers, saveNow, bump, prestige, reset, dismissOffline, dismissArrivalCard, chooseStoryEvent, acceptContractOffer, skipContractOffer, purchaseUpgrade, upgradeStorage, openEraAt, sellStock, swapStock, refine, purchaseShop, chooseSpecialty, runLabProject, startChallenge, abandonChallenge, dismissPrestigeReport, chooseDilemma, cashOut, forkTimeline, touchBriefing, exportSave, importSave, tutorialNext, tipShown, tutorialSkip, tutorialReplay, noteTutorialPage, tourNext, tourSkip, tipSeen, setTipsOff, setAutoUpgrades]);
}
