import { useCallback, useEffect, useLayoutEffect, useState } from "react";
import { useLocation, useNavigate } from "@tanstack/react-router";
import { fullNumber } from "@/lib/fullNumber";
import { BUSINESSES, ERA_GATE, REFINED, SUPPLY_KEYS, blockedByGlass, eraOpen, frontierEra, isManaged, money, pluralName } from "@/lib/gameConfig";
import { activeChallengeGoal, businessIncomePerSecond, incomePerSecond, refiningOpen, shortageOn, supplyCap, supplyFullShown } from "@/lib/empire";
import StorageSheet, { amount } from "./StorageSheet";
import { ladderOf, spaceOnScreen } from "@/lib/world";
import { spaceNextLocked, spaceRowOpen } from "@/lib/worldSpace";
import WorldToggle from "./WorldToggle";
import { MOON_ROCKS_ICON, moonOf, nextMoonRockAt } from "@/lib/moonRocks";
import { PREFS_EVENT, PREF_DEFAULTS, readPrefs, writePrefs } from "@/lib/gamePrefs";
import { SECTIONS, makerOf, rowSection, sectionOfId, sectionOfTarget, shownSection, supplyAlerts, pendingRowId, focusRowLater } from "@/lib/sections";
import { currentTip } from "@/lib/tips";
import { applyAudioPrefs } from "@/lib/sfx";
import { useGameState } from "./GameState";
import TopBar from "./TopBar";
import BusinessRow, { rowCashKey, rowSupplyKey } from "./BusinessRow";
import LockedRow, { SpaceLockedRow } from "./LockedRow";
import WelcomeBack from "./WelcomeBack";
import PrestigeReport from "./PrestigeReport";
import BottomTabs from "./BottomTabs";
import DilemmaModal from "./DilemmaModal";
import ArrivalCard from "./ArrivalCard";
import ContractCard, { ContractChip } from "./ContractCard";
import StoryEventModal from "./StoryEventModal";
import { currentArrival } from "@/lib/arrivals";
import BubbleBanner from "./BubbleBanner";
import { CompanyNameCard, CompanyNameScreen } from "./CompanyName";
import AnniversaryBanner from "./AnniversaryBanner";
import { ItemHelp, TipCard } from "./HintSheet";
import { currentTutorialStep, stepTarget, tutorialActive } from "@/lib/tutorial";
import { StickyHud } from "./chrome";
import { shouldCollapseRow, rowFullyUpgraded } from "@/lib/rowCollapse";
import { isRefined, parseStorageHash } from "@/lib/refineHint";

// The first-run Timber note stays up until the player has both run a business
// by hand and bought one. Either action on its own is not the whole loop.
function playedAndBought(state) {
  if (!state?.sawPit) return false;
  if ((state.businessesBought || 0) > 0) return true;
  return (state.biz || []).some((row, i) => (row?.owned || 0) > (i === 0 ? 1 : 0));
}

// A material shows in the supply strip once the row that makes it is on
// screen, so materials from undiscovered eras stay hidden.
function supplyShown(state, key) {
  // Refined grades show once the refinery is open and you have some (or a batch is on).
  if (REFINED[key]) return refiningOpen(state) && ((state.supply?.[key] || 0) > 0 || state.refineJob?.id === key);
  const i = BUSINESSES.findIndex((cfg) => cfg.makes && cfg.makes[key]);
  if (i < 0) return false;
  return eraOpen(state, i);
}

export default function GameScreen() {
  const game = useGameState();
  const { state, buyMode, setBuyMode, buy, hire, run, runAll, toggleManager, dismissOffline,
    dismissPrestigeReport, dismissArrivalCard, chooseDilemma, chooseStoryEvent, acceptContractOffer, skipContractOffer, cashOut, tutorialNext, tutorialSkip } = game;
  const [compact, setCompact] = useState(false);
  const [collapseMaxed, setCollapseMaxed] = useState(true);
  const [expandedRows, setExpandedRows] = useState({});
  const [storageKey, setStorageKey] = useState(null);
  const [storageHighlight, setStorageHighlight] = useState(false);
  const location = useLocation();
  const navigate = useNavigate();
  // Read with the other prefs in the layout effect below, not while drawing.
  const [savedSection, setSavedSection] = useState(PREF_DEFAULTS.gameSection);
  // A dilemma or shortage event takes the screen: close the material sheet
  // so the two never stack.
  useEffect(() => {
    if (state.dilemma || state.storyEvent || state.contract?.status === "offered") setStorageKey(null);
  }, [state.dilemma, state.storyEvent, state.contract]);
  // /#storage-ofcopper (from a locked era or a TECH row): open that sheet
  // with REFINE highlighted.
  useEffect(() => {
    const key = parseStorageHash(location.hash);
    if (!key) return;
    setStorageKey(key);
    setStorageHighlight(true);
  }, [location.hash]);
  const [scrollTo, setScrollTo] = useState(() => pendingRowId());
  useLayoutEffect(() => {
    const apply = () => {
      const prefs = readPrefs();
      setCompact(prefs.compact);
      setCollapseMaxed(prefs.collapseMaxed !== false);
      setSavedSection(prefs.gameSection);
      applyAudioPrefs(prefs);
    };
    apply();
    window.addEventListener(PREFS_EVENT, apply);
    return () => window.removeEventListener(PREFS_EVENT, apply);
  }, []);


  // Space on screen (Space Age C2): Space's rows and cash only. Earth's
  // materials, sections, events and goal cards wait on Earth; Earth's plants
  // are paused, so the income is the Space businesses'.
  const space = spaceOnScreen(state);
  const cps = space ? businessIncomePerSecond(state, Date.now()) : incomePerSecond(state, Date.now());
  const glass = !space && state.challenge?.id === "glass";
  const canRunAll = !!state.foreman && state.biz.some((st, i) => st.owned > 0 && !isManaged(st) && !st.running && (space || !blockedByGlass(state, i)) && !((st.commissionUntil || 0) > Date.now()));
  const firstLocked = space ? -1 : glass ? -1 : frontierEra(state);
  const spaceLocked = space ? spaceNextLocked(state.biz) : -1;
  const supply = state.supply || {};

  // TECH or SUPPLY. A tutorial step or tip that points at a row in the other
  // section, or a row asked for by NEXT MOVE, switches the view to it.
  const coachTarget = tutorialActive(state) ? stepTarget(currentTutorialStep(state), state) : null;
  const tipTarget = currentTip(state, "game")?.target || null;
  const forced = sectionOfTarget(coachTarget) || sectionOfTarget(tipTarget);
  const section = shownSection(state, savedSection);
  const chooseSection = useCallback((id) => {
    setSavedSection(id);
    writePrefs({ gameSection: id });
  }, []);
  useEffect(() => {
    if (forced && forced !== section) chooseSection(forced);
  }, [forced, section, chooseSection]);
  useEffect(() => {
    if (!scrollTo) return;
    const want = sectionOfId(scrollTo);
    if (want && want !== section) {
      chooseSection(want);
      return;
    }
    // Wait for the row to draw (the screen may still be loading), scroll to
    // it, then once more after the page settles (a route change resets scroll).
    let tries = 0;
    let found = 0;
    const iv = setInterval(() => {
      tries += 1;
      const el = document.querySelector(`[data-row="${scrollTo}"]`);
      if (el) {
        el.scrollIntoView({ block: "center" });
        found += 1;
      }
      if (found >= 3 || tries >= 30) {
        clearInterval(iv);
        focusRowLater(null);
        setScrollTo(null);
      }
    }, 100);
    return () => clearInterval(iv);
  }, [scrollTo, section, chooseSection]);
  // "Needs wood" on a TECH row: open SUPPLY at the row that makes it.
  // One callback for every row (BusinessRow passes its id), so the rows'
  // memo isn't broken by a new function each render.
  const toggleRow = useCallback((id) => setExpandedRows((m) => ({ ...m, [id]: !m[id] })), []);
  const showMaker = useCallback((key) => {
    const maker = makerOf(key);
    // A refined grade has no maker row: open its sheet (REFINE lives there).
    if (maker < 0) {
      setStorageKey(key);
      setStorageHighlight(isRefined(key));
      return;
    }
    setScrollTo(BUSINESSES[maker].id);
  }, []);
  const alerts = supplyAlerts(state);
  const techOpen = BUSINESSES.some((cfg, i) => rowSection(i) === "tech" && eraOpen(state, i) && !blockedByGlass(state, i));

  return (
    <div className="game-root game-clip-x min-h-screen bg-[var(--game-bg)] text-[var(--game-fg)]">
      <div className="crt-scanlines pointer-events-none fixed inset-0 z-50 opacity-30" />
      <WelcomeBack report={state.offlineReport} onDismiss={dismissOffline} state={state} />
      <PrestigeReport report={state.offlineReport ? null : state.prestigeReport} onDismiss={dismissPrestigeReport} />
      {!space && !state.offlineReport && !state.prestigeReport && !tutorialActive(state) && (
        <ArrivalCard arrival={currentArrival(state)} onDismiss={dismissArrivalCard} />
      )}
      {!space && !state.offlineReport && !state.prestigeReport && !currentArrival(state) && (
        <StoryEventModal event={state.storyEvent} onChoose={chooseStoryEvent} />
      )}
      {!space && !state.offlineReport && !state.prestigeReport && !currentArrival(state) && !state.storyEvent && (
        <ContractCard contract={state.contract} state={state} onAccept={acceptContractOffer} onSkip={skipContractOffer} />
      )}
      {!space && !state.offlineReport && !state.prestigeReport && !currentArrival(state) && !state.storyEvent && state.contract?.status !== "offered" && (
        <DilemmaModal dilemma={state.dilemma} onChoose={chooseDilemma} />
      )}

      <StickyHud state={state} cps={cps} />
      {!space && storageKey && <StorageSheet state={state} materialKey={storageKey} onUpgrade={game.upgradeStorage} onRefine={game.refine} onSell={game.sellStock} onSwap={game.swapStock} shown={SUPPLY_KEYS.filter((key) => supplyShown(state, key))} highlight={storageHighlight} onClose={() => { setStorageKey(null); setStorageHighlight(false); if (parseStorageHash(location.hash)) navigate({ to: "/", hash: "", replace: true }); }} />}

      <div className="game-frame">
        <div className="game-side">
          <div className="safe-x mx-auto max-w-4xl px-3 pt-2 empty:hidden">
            <WorldToggle state={state} onSwitch={game.switchWorld} />
            {/* Moon Rocks on the Space screen (Space Age Stage 4): what you
                have, what this Space run has earned, and when the next comes.
                Spent in BOOST > BONUSES. E2 (Dec 21, 2026): two fixed lines,
                so "next at" never wraps or cuts off at 320-412 px. */}
            {space && (
              <div data-moon-chip className="mt-2 flex h-[3.75rem] items-center gap-2 border-2 border-[var(--game-border)] bg-[var(--game-panel)] px-2 font-term text-base leading-5">
                <img src={MOON_ROCKS_ICON} alt="" className="pixel-art h-8 w-8 shrink-0" />
                <div className="min-w-0 flex-1">
                  <p className="flex items-baseline gap-2">
                    <span className="font-pixel text-[0.45rem] leading-4 text-[var(--game-accent)]">MOON ROCKS</span>
                    <span data-moon-chip-have className="tabular-nums">{moonOf(state).have.toLocaleString("en-US")}</span>
                  </p>
                  <p data-moon-chip-next className="whitespace-nowrap tabular-nums text-[var(--game-muted)]">next at {money(nextMoonRockAt(moonOf(state).run))} earned</p>
                </div>
                <ItemHelp kind="moonrocks" state={state} name="Moon Rocks" className="my-0 shrink-0" />
              </div>
            )}
          </div>
          <TopBar
            state={state}
            buyMode={buyMode}
            setBuyMode={(mode) => {
              setBuyMode(mode);
              // Tapping the amount button is the action, whichever amount it shows.
              if (currentTutorialStep(state)?.id === "modes") tutorialNext("modes");
            }}
            canRunAll={canRunAll}
            onRunAll={runAll}
          />
          {!space && <div className="safe-x mx-auto max-w-4xl px-3 pt-2">
            <p
              data-supply
              onClick={(event) => {
                if (event.target.closest("[data-help]")) return;
                if (currentTutorialStep(state)?.id === "materials") tutorialNext("materials");
              }}
              className="border-2 border-[var(--game-border)] bg-[var(--game-card)] px-2 py-1 font-term text-[var(--game-muted)]"
            >
              {/* A fixed grid, one slot per material (T4 item 5): FULL or
                  SHORT never changes a slot's size, so nothing rewraps. The
                  panel only grows when a new material unlocks. */}
              <span className="flex items-center justify-between">
                <span className="font-pixel text-[0.45rem] leading-4">MATERIALS</span>
                <ItemHelp kind="materials" id={SUPPLY_KEYS.filter((key) => supplyShown(state, key))} state={state} name="materials" className="my-0" />
              </span>
              <span data-supply-grid className="mt-1 grid grid-cols-3 gap-1">
              {SUPPLY_KEYS.filter((key) => supplyShown(state, key)).map((key) => {
                const full = supplyFullShown(state, key);
                const short = shortageOn(state, Date.now()) === key;
                return (
                  <button
                    key={key}
                    type="button"
                    data-material={key}
                    data-full={full ? "yes" : "no"}
                    onClick={() => setStorageKey(key)}
                    // pt-2.5 keeps a strip at the top for FULL on every cell (so
                    // nothing moves when it appears), and px-0.5 gives the name
                    // room: "germanium" ran under FULL with XL text on a 360 px
                    // phone (Dec 5, 2026).
                    className={`relative flex min-h-12 min-w-0 flex-col items-start justify-center overflow-hidden border px-0.5 pb-1 pt-2.5 text-left tabular-nums ${full ? "border-[var(--game-danger)] text-[var(--game-danger)]" : "border-[var(--game-border)]"}`}
                  >
                    <span className="w-full truncate text-sm leading-4">{REFINED[key]?.short || key}</span>
                    <span data-exact={`${fullNumber(supply[key])} / ${fullNumber(supplyCap(state, key))}`} className="w-full truncate text-sm leading-4">{amount(supply[key])}/{amount(supplyCap(state, key))}</span>
                    {full && <span className="absolute right-0.5 top-0.5 font-pixel text-[0.35rem] leading-none">FULL</span>}
                    {short && <span data-short={key} className="absolute bottom-0.5 right-0.5 font-pixel text-[0.35rem] leading-none text-[var(--game-violet)]">SHORT</span>}
                  </button>
                );
              })}
              </span>
            </p>
            <ContractChip contract={state.contract} now={Date.now()} />
            <div data-section-toggle role="group" aria-label="Game section" className="mt-2 grid grid-cols-2 border-2 border-[var(--game-border)] bg-[var(--game-panel)] shadow-[3px_3px_0_0_#000]">
              {SECTIONS.map((item) => {
                const on = section === item.id;
                const alert = item.id === "supply" && alerts.length > 0;
                return (
                  <button
                    key={item.id}
                    type="button"
                    data-section={item.id}
                    aria-pressed={on}
                    disabled={item.id === "tech" && !techOpen}
                    onClick={() => chooseSection(item.id)}
                    className={`relative min-h-12 px-2 font-pixel text-[0.6rem] leading-4 ${
                      on
                        ? "bg-[var(--game-accent)] text-[var(--game-accent-fg)]"
                        : "text-[var(--game-muted)] disabled:text-[var(--game-dim)]"
                    }`}
                  >
                    {item.label}
                    {alert && (
                      <span
                        data-supply-alert={alerts.map((a) => `${a.key}:${a.kind}`).join(" ")}
                        aria-label="A material is empty or full"
                        className="absolute right-2 top-1.5 h-2 w-2 bg-[var(--game-danger)] shadow-[1px_1px_0_0_#000]"
                      />
                    )}
                  </button>
                );
              })}
            </div>
            {!playedAndBought(state) && !tutorialActive(state) && (
              <p data-onboard className="mt-2 border-2 border-[var(--game-accent)] bg-[var(--game-accent-bg)] p-2 font-term text-lg leading-6 text-[var(--game-fg)]">
                Tap the Timber Camp picture to run the business. Then tap BUY. BUY spends cash.
                {section !== "supply" && (
                  <button type="button" data-onboard-supply onClick={() => chooseSection("supply")} className="hit48 relative ml-2 font-pixel text-[0.5rem] text-[var(--game-accent)] underline">
                    SHOW SUPPLY
                  </button>
                )}
              </p>
            )}
          </div>}
        </div>

        <main className="safe-x mx-auto min-w-0 max-w-4xl space-y-2 overflow-x-hidden px-3 py-2">
          {!space && <BubbleBanner state={state} onCashOut={cashOut} />}
          {!space && <CompanyNameCard state={state} onName={game.nameCompany} />}
          {!space && <AnniversaryBanner state={state} />}
          {!space && state.challenge && (
            <p className="break-words border-2 border-[var(--game-accent)] bg-[var(--game-accent-bg)] p-3 font-term text-lg leading-6 text-[var(--game-accent)]">
              Challenge running: {state.challenge.id} · {money(state.challenge.earnings)} / {money(activeChallengeGoal(state))} this run.
            </p>
          )}
          {/* Prestige moved to BOOST > PRESTIGE (T3 item 10). */}

          {ladderOf(state).map((cfg, i) => {
            if (space) {
              if (!spaceRowOpen(state.biz, i)) return null;
            } else {
              if (blockedByGlass(state, i)) return null;
              if (!eraOpen(state, i)) return null;
              if (rowSection(i) !== section) return null;
            }
            return (
              <BusinessRow
                key={cfg.id}
                index={i}
                row={state.biz[i]}
                cash={state.cash}
                cashKey={rowCashKey(i, state.biz[i], state.cash, state, buyMode)}
                investors={state.investors}
                modStamp={state.modStamp || 0}
                boostUntil={state.boostUntil || 0}
                supplyKey={space ? "" : rowSupplyKey(i, state)}
                state={state}
                buyMode={buyMode}
                compact={compact}
                collapsed={shouldCollapseRow(state, i, { collapseMaxed }, !!expandedRows[cfg.id])}
                canCollapse={collapseMaxed && rowFullyUpgraded(state, i)}
                onToggleCollapse={toggleRow}
                supplyCard={!space && section === "supply"}
                onNeed={showMaker}
                tapHint={tutorialActive(state)}
                onBuy={buy}
                onHire={hire}
                onRun={run}
                onToggleManager={toggleManager}
              />
            );
          })}

          {/* The next era waits at the end of the TECH list (or of SUPPLY
              before any TECH row is open). */}
          {spaceLocked > 0 && <SpaceLockedRow index={spaceLocked} state={state} />}
          {firstLocked > 0 && (section === "tech" || !techOpen) && (
            <LockedRow index={firstLocked} id={ladderOf(state)[firstLocked].id} state={state} onOpen={game.openEraAt} onNeed={showMaker} />
          )}
        </main>
      </div>

      <footer className="safe-x mx-auto max-w-4xl px-3 pb-4 pt-2 font-term text-base leading-5 text-[var(--game-dim)]">
        <p className="border-t-2 border-[var(--game-border)] pt-3">
          Progress saves on this device. Close the app and managers keep earning at half speed for up to 24 hours.
        </p>
      </footer>
      <BottomTabs />
      {/* A new game names the company first; the coach waits for it (CoachHost). */}
      <CompanyNameScreen state={state} onName={game.nameCompany} />
      <TipCard />
    </div>
  );
}
