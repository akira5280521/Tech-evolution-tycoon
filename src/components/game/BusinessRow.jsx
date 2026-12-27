import { needsRefineLabel, materialName, isRefined } from "@/lib/refineHint";
import { Fragment, memo, useEffect, useRef, useState } from "react";
import { fullMoney } from "@/lib/fullNumber";
import { formatLeft, stageAt } from "@/lib/stages";
import {
  BUSINESSES,
  COMMISSION_MS,
  MILESTONES,
  buyCount,
  costOf,
  cycleLabel,
  isManaged,
  formatFlow,
  managerNeed,
  milestoneMult,
  money,
  nextMilestone,
} from "@/lib/gameConfig";
import { ANNIVERSARY_MULT, anniversaryMult } from "@/lib/anniversaries";
import { heldShort, shortBusy } from "@/lib/shortHold";
import { effectiveCycleMs, empireFactors, makesOf, managerPrice, recallMult, runYield, supplyCap, supplyFactor, supplyFullShown, upgradesOf } from "@/lib/empire";
import { amount } from "./StorageSheet";
import { ladderOf } from "@/lib/world";
import { generationAt, generationPayMult } from "@/lib/generations";
import IconTile from "./IconTile";
import ProgressTrack from "./ProgressTrack";
import { ItemHelp } from "./HintSheet";

// Where long era names may break on a narrow card (a hyphen shows at the break).
const SOFT = "\u00AD";
const BREAKS = [
  ["Microprocessors", `Micro${SOFT}processors`],
  ["Superclusters", `Super${SOFT}clusters`],
  ["Supercomputers", `Super${SOFT}computers`],
  ["Workstations", `Work${SOFT}stations`],
  ["Multimedia", `Multi${SOFT}media`],
  ["Battlestations", `Battle${SOFT}stations`],
  ["Transistors", `Tran${SOFT}sistors`],
  ["Integrated", `Inte${SOFT}grated`],
  ["Computers", `Com${SOFT}puters`],
  ["Datacenters", `Data${SOFT}centers`],
  ["Accelerators", `Accel${SOFT}erators`],
  ["Minicomputers", `Mini${SOFT}computers`],
  ["Smartphones", `Smart${SOFT}phones`],
  ["Mainframes", `Main${SOFT}frames`],
];

function softWord(word) {
  return BREAKS.reduce((text, [whole, soft]) => text.replace(whole, soft), word);
}

// Each word is its own inline-block, so a name with a space wraps at the
// space ("Relay / Computers", not "Relay Com- / puters"). A word only
// hyphenates when it is wider than the whole line by itself.
function breakable(name) {
  const words = String(name).split(" ");
  if (words.length === 1) return softWord(name);
  return words.map((word, i) => (
    <Fragment key={i}>
      {i > 0 ? " " : null}
      <span className="inline-block max-w-full">{softWord(word)}</span>
    </Fragment>
  ));
}

// How far this business is from its next milestone, as a thin bar under the
// cycle line (from the previous milestone to the next one).
function MilestoneBar({ owned, next }) {
  const prev = [0, ...MILESTONES.map((ms) => ms.owned)].filter((n) => n < next).pop() || 0;
  const pct = Math.max(0, Math.min(100, ((owned - prev) / Math.max(1, next - prev)) * 100));
  return (
    <div data-milestone-bar aria-hidden="true" className="h-1.5 w-full border border-[var(--game-border)] bg-[var(--game-bg)]">
      <div className="h-full bg-[var(--game-accent)]" style={{ width: `${pct}%` }} />
    </div>
  );
}

// How much one run of this material row adds to the bins. The line is always
// reserved, so a bigger number or a brief highlight never changes the card height.
function YieldLine({ material, made }) {
  const prev = useRef(made);
  const [flash, setFlash] = useState(false);
  useEffect(() => {
    if (prev.current === made) return undefined;
    prev.current = made;
    setFlash(true);
    const t = setTimeout(() => setFlash(false), 700);
    return () => clearTimeout(t);
  }, [made]);
  return (
    <p
      data-run-yield={material}
      className={`truncate whitespace-nowrap tabular-nums ${flash ? "yield-flash" : ""}`}
    >
      +{amount(made)} {material} / run
    </p>
  );
}

function BusinessRow({ index, row, cash, state, buyMode, onBuy, onHire, onRun, onToggleManager = null, compact: compactPref, supplyCard = false, onNeed = null, tapHint = false, collapsed = false, canCollapse = false, onToggleCollapse = null }) {
  // SUPPLY rows always use the compact card, with their bins shown on it.
  const compact = compactPref || supplyCard;
  const holdRef = useRef(null);
  const heldRef = useRef(false);
  useEffect(() => () => {
    if (holdRef.current) clearTimeout(holdRef.current);
  }, []);
  const stopHold = () => {
    if (holdRef.current) clearTimeout(holdRef.current);
    holdRef.current = null;
    window.removeEventListener("pointermove", moveHold);
    window.removeEventListener("pointerup", stopHold);
    window.removeEventListener("pointercancel", stopHold);
  };
  const moveHold = (event) => {
    const start = holdRef.origin;
    if (!start) return;
    if (Math.hypot(event.clientX - start.x, event.clientY - start.y) > 14) stopHold();
  };
  const startHold = (event) => {
    if (!canBuy || (event.button && event.button !== 0)) return;
    heldRef.current = false;
    holdRef.origin = { x: event.clientX, y: event.clientY };
    let delay = 380;
    const arm = () => {
      holdRef.current = setTimeout(() => {
        heldRef.current = true;
        onBuy(index);
        delay = Math.max(55, Math.floor(delay * 0.72));
        arm();
      }, delay);
    };
    window.addEventListener("pointermove", moveHold);
    window.addEventListener("pointerup", stopHold);
    window.addEventListener("pointercancel", stopHold);
    arm();
  };
  const cfg = ladderOf(state)[index];
  const st = row;
  const managed = isManaged(st);
  const count = buyCount(buyMode, cfg, st.owned, cash, state);
  const cost = costOf(cfg, st.owned, count, state);
  const canBuy = cash >= cost;
  const mult = milestoneMult(st.owned);
  const next = nextMilestone(st.owned);
  const cycle = effectiveCycleMs(cfg, state);
  const cycleSeconds = cycleLabel(cycle);
  const rev = upgradesOf(state, cfg.id).rev ? 3 : 1;
  const fed = supplyFactor(state, cfg);
  // A Space row (Space Age C2): same card, its own "?" text; no materials,
  // TECH generations or opening timers (Space rows have none to show).
  const space = state?.activeWorld === "space";
  const face = space ? null : generationAt(cfg.id, st.owned, state?.techDone);
  const shownName = face?.name || cfg.name;
  const shownTag = face?.tagline || cfg.tagline;
  const shownEra = face?.year ? `c. ${face.year}` : cfg.era;
  const recalled = recallMult(state, cfg.id, Date.now()) < 1;
  const party = anniversaryMult(cfg.id, Date.now()) > 1;
  const perCycle = cfg.revenue * generationPayMult(cfg.id, st.owned, state?.techDone) * rev * st.owned * mult * empireFactors(state, Date.now()).total * fed * (party ? ANNIVERSARY_MULT : 1) * (recalled ? 0.5 : 1);
  // The materials this row is short of right now, for the warning line.
  const shortLive = st.owned > 0 && fed < 1 && cfg.uses
    ? Object.entries(cfg.uses).filter(([key, need]) => (state.supply?.[key] || 0) < need * st.owned).map(([key]) => key)
    : [];
  // Held a little past each delivery so the warning doesn't blink every cycle.
  const { list: shortOf, fed: shortFed } = heldShort(cfg.id, shortLive, fed, cycle);
  const commissioning = (st.commissionUntil || 0) > Date.now();
  const hireNeed = managerNeed(index);
  const hireLocked = st.owned < hireNeed;
  // Same price hire() charges, so a Master Key (free manager) lights the button.
  const hirePrice = managerPrice(state, index);
  const affordable = Number.isFinite(hirePrice) && cash >= hirePrice;
  const noBoss = state.challenge?.id === "noboss";
  const canHire = !commissioning && !st.manager && !hireLocked && !noBoss && affordable;
  const hireCostLine = hirePrice > 0 ? `${money(hirePrice)} cash · runs it automatically` : "Free · runs it automatically";
  const incomeLine = `${money(perCycle)} / ${cycleSeconds}`;

  if (collapsed) {
    return (
      <button
        type="button"
        data-row={cfg.id}
        data-row-collapsed=""
        data-cycle-ms={Math.round(cycle)}
        data-running={managed || st.running ? "1" : "0"}
        data-manager-off={st.manager && st.managerOff ? "1" : undefined}
        aria-expanded="false"
        onClick={() => onToggleCollapse?.(cfg.id)}
        className="flex min-h-12 w-full items-center gap-2 border-2 border-[var(--game-border)] bg-[var(--game-card)] px-2 py-1 text-left shadow-[3px_3px_0_0_#000]"
      >
        <img src={cfg.icon} alt="" width={16} height={16} className="pixel-art box-content h-8 w-8 shrink-0 border-2 border-[var(--game-border)] bg-[var(--game-bg)]" />
        <span className="min-w-0 flex-1 truncate font-pixel text-[0.55rem] leading-4 text-[var(--game-fg)]">{shownName}</span>
        <span data-row-count className="shrink-0 font-term text-base tabular-nums text-[var(--game-muted)]">{st.owned}</span>
        <span data-row-income className="shrink-0 font-term text-base tabular-nums text-[var(--game-success)]">{incomeLine}</span>
      </button>
    );
  }

  return (
    <div
      data-row={cfg.id}
      // Cycle clock read-outs for the timing tests (no visible effect).
      data-cycle-ms={Math.round(cycle)}
      data-running={managed || st.running ? "1" : "0"}
      data-manager-off={st.manager && st.managerOff ? "1" : undefined}
      data-gain={st.lastGain?.id || 0}
      data-gain-at={st.lastGain?.at || 0}
      data-cycle-start={st.cycleStart || 0}
      data-laps={st.paidLaps || 0}
      data-help-scope
      className={`era-row ${(st.milestoneAt || 0) > Date.now() - 1500 ? "milestone-flash" : ""} grid grid-cols-[auto_minmax(0,1fr)] items-start border-2 border-[var(--game-border)] bg-[var(--game-card)] shadow-[4px_4px_0_0_#000] sm:grid-cols-[auto_minmax(0,1fr)_auto] ${compact ? "gap-2 p-2" : "gap-3 p-3"}`}>
      <IconTile cfg={cfg} st={st} onRun={() => onRun(index)} tapHint={tapHint} cycleMs={cycle} stalled={shortOf.length > 0 && shortFed <= 0} />

      <div className="min-w-0 space-y-2">
        <div className="flex items-start gap-1">
        <div className="flex min-w-0 flex-1 flex-wrap items-baseline gap-x-2 gap-y-1">
          <h3 className="era-name min-w-0 break-words font-pixel text-sm leading-5 text-[var(--game-fg)] [overflow-wrap:anywhere]">{breakable(shownName)}</h3>
          <span className="border border-[var(--game-border-strong)] px-1 font-term text-sm leading-5 text-[var(--game-muted)]">
            {shownEra}
          </span>
          {mult > 1 && (
            <span className="border border-[var(--game-accent)] px-1 font-term text-sm leading-5 text-[var(--game-accent)]">
              ×{mult}
            </span>
          )}
        </div>
        <ItemHelp kind={space ? "space" : "era"} id={cfg.id} state={state} name={shownName} className="-mr-2 -mt-2.5 mb-0" />
        {canCollapse && (
          <button
            type="button"
            data-row-collapse
            onClick={() => onToggleCollapse?.(cfg.id)}
            className="min-h-12 shrink-0 px-1 font-pixel text-[0.45rem] leading-4 text-[var(--game-muted)] underline"
          >
            COLLAPSE
          </button>
        )}
        </div>
        {!compact && <p className="font-term text-base leading-5 text-[var(--game-muted)]">{shownTag}</p>}
        {commissioning ? (
          <>
            <OpeningLabel st={st} />
            <ProgressTrack cycleMs={st.commissionMs || COMMISSION_MS} cycleStart={(st.commissionUntil || 0) - (st.commissionMs || COMMISSION_MS)} progress={0} active loop={false} />
          </>
        ) : (
          <ProgressTrack
            cycleMs={cycle}
            progress={st.progress}
            cycleStart={st.cycleStart || 0}
            active={!!(managed || st.running)}
            loop={managed}
            holdUntil={st.holdUntil || 0}
          />
        )}
        {(cfg.uses || cfg.makes) && !compact && (
          <p className="font-term text-base leading-5 text-[var(--game-muted)]">
            {cfg.uses ? `Uses ${formatFlow(cfg.uses)} each` : ""}
            {cfg.uses && cfg.makes ? " · " : ""}
            {cfg.makes ? `Makes ${formatFlow(makesOf(state, cfg))} each` : ""}
          </p>
        )}
        {supplyCard && cfg.makes && (
          // Fixed layout: one line per bin with room kept for FULL, a yield
          // line per material, and the manager on its own line, so FULL, a
          // bigger yield, or the manager switch never changes the card's height.
          <div data-supply-bins className="font-term text-base leading-5 text-[var(--game-muted)] tabular-nums">
            {Object.keys(cfg.makes).map((key) => {
              const full = supplyFullShown(state, key);
              const made = (runYield(state, cfg, st.owned) || {})[key] || 0;
              return (
                <Fragment key={key}>
                <p data-bin={key} className={`truncate whitespace-nowrap ${full ? "text-[var(--game-danger)]" : ""}`}>
                  {key} {amount(state?.supply?.[key] || 0)}/{amount(supplyCap(state, key))}
                  <span data-full={full ? "" : undefined} aria-hidden={!full} className={`ml-1 font-pixel text-[0.4rem] ${full ? "" : "invisible"}`}>FULL</span>
                </p>
                <YieldLine material={key} made={made} />
                </Fragment>
              );
            })}
            <p data-manager-status className={`truncate whitespace-nowrap ${st.manager && st.managerOff ? "text-[var(--game-dim)]" : ""}`}>
              {!st.manager ? "Manager: none" : st.managerOff ? "Manager: off" : "Manager: on"}
            </p>
          </div>
        )}
        {recalled && (
          <p data-recall className="font-term text-base leading-5 text-[var(--game-danger)]">
            Riding out a recall: earning half for {Math.max(1, Math.ceil(((state.recall?.until || 0) - Date.now()) / 60000))} more min
          </p>
        )}
        {party && st.owned > 0 && (
          <p data-anniversary-row className="font-term text-base leading-5 text-[var(--game-success)]">
            Anniversary week: earning ×{ANNIVERSARY_MULT}
          </p>
        )}
        {shortOf.length > 0 && (
          <p data-short className="font-term text-base leading-5 text-[var(--game-danger)]">
            {shortFed <= 0 ? `Out of ${shortOf.join(" and ")}: making nothing` : `Short of ${shortOf.join(" and ")}: running at ${Math.round(shortFed * 100)}%`}
          </p>
        )}
        {onNeed && shortOf.length > 0 && (
          <div className="flex flex-wrap gap-2">
            {shortOf.map((key) => (
              <button
                key={key}
                type="button"
                data-needs={key}
                onClick={() => onNeed(key)}
                className="min-h-12 border-2 border-[var(--game-danger)] bg-[var(--game-panel)] px-2 font-pixel text-[0.5rem] leading-4 text-[var(--game-danger)] shadow-[2px_2px_0_0_#000]"
              >
                {isRefined(key) ? needsRefineLabel(key) : `Needs ${materialName(key)} >`}
              </button>
            ))}
          </div>
        )}
        {/* Always two lines on a phone: the pay figure changes width as it
            ticks (or drops to $0 while short), and side by side the milestone
            text would hop between one line and two. */}
        <div data-row-stats className="flex flex-col font-term text-base leading-5 text-[var(--game-muted)] tabular-nums sm:flex-row sm:flex-wrap sm:justify-between sm:gap-x-3">
          <span>
            {money(perCycle)} / {cycleSeconds}s cycle
          </span>
          <span data-next-milestone>
            {next
              ? // "(N left)" keeps the longest case ("next 2× speed at 100 (99
                // left)", 30 characters) on one line at 320 px (Dec 27, 2026).
                `next ${next.speed ? `${next.speed}× speed` : `${next.mult}× pay`} at ${next.owned} (${next.owned - st.owned}\u00a0left)`
              : "all milestones earned"}
          </span>
        </div>
        {next && (
          <MilestoneBar owned={st.owned} next={next.owned} />
        )}
      </div>

      <div data-help-guard className="era-actions col-span-2 flex gap-2 sm:col-span-1 sm:w-44 sm:flex-col sm:justify-center">
        <button
          type="button"
          onClick={() => {
            if (heldRef.current) {
              heldRef.current = false;
              return;
            }
            onBuy(index);
          }}
          onPointerDown={startHold}
          disabled={!canBuy}
          aria-label={`Buy ${cfg.name}`}
          data-buy={cfg.id}
          className={`min-h-12 flex-1 select-none border-2 px-2 py-2 text-center shadow-[3px_3px_0_0_#000] sm:w-full ${
            canBuy
              ? "border-[var(--game-accent)] bg-[var(--game-accent)] text-[var(--game-accent-fg)] hover:bg-[var(--game-accent-hover)]"
              : "cursor-not-allowed border-[var(--game-border-strong)] bg-[var(--game-panel)] text-[var(--game-dim)]"
          }`}
        >
          <span className="font-pixel text-sm uppercase leading-5">Buy ×{count}</span>
          <span data-exact={fullMoney(cost)} className="mt-1 block font-term text-lg leading-5 tabular-nums">{money(cost)}</span>
          {/* The "need more" line keeps its room when affordable, so the
              button (and the row) keeps one height as cash comes and goes. */}
          {Number.isFinite(cost) && (
            <span data-need={canBuy ? undefined : ""} aria-hidden={canBuy} className={`block truncate whitespace-nowrap font-term text-sm leading-4 tabular-nums ${canBuy ? "invisible" : ""}`}>
              {canBuy ? "\u00a0" : `${money(cost - cash)} to go`}
            </span>
          )}
        </button>

        {st.manager ? (
          // The manager's ON/OFF switch. Both states have the same two lines,
          // so switching never changes the row's height.
          <button
            type="button"
            onClick={() => onToggleManager?.(index)}
            aria-pressed={managed}
            aria-label={`${cfg.managerName}: ${managed ? "on, tap to pause" : "off, tap to switch on"}`}
            data-manager-toggle={cfg.id}
            data-on={managed ? "1" : "0"}
            className={`min-h-12 min-w-0 flex-1 select-none border-2 px-2 py-2 text-center font-term text-base leading-5 shadow-[3px_3px_0_0_#000] sm:w-full ${
              managed
                ? "border-[var(--game-success-border)] bg-[var(--game-success-bg)] text-[var(--game-success)]"
                : "border-[var(--game-border-strong)] bg-[var(--game-panel)] text-[var(--game-dim)]"
            }`}
          >
            <span className="block truncate">{managed ? "Auto ✓ ON" : "Auto OFF"}</span>
            {/* The name wraps instead of cutting off ("Keypunch Opera…"). It is
                the same in both states, so ON/OFF still never moves the row. */}
            <span data-manager-name className="block break-words text-sm leading-4 text-[var(--game-muted)]">{cfg.managerName}</span>
          </button>
        ) : (
          <button
            type="button"
            onClick={() => onHire(index)}
            disabled={!canHire}
            aria-label={`Hire ${cfg.managerName}`}
            data-hire={cfg.id}
            data-hire-blocked={!hireLocked && !affordable ? cfg.id : undefined}
            className={`min-h-12 flex-1 select-none border-2 px-2 py-2 text-center font-term text-base leading-5 shadow-[3px_3px_0_0_#000] sm:w-full ${
              canHire
                ? "border-[var(--game-success-border)] bg-[var(--game-success-panel)] text-[var(--game-success)] hover:bg-[var(--game-success-bg-hover)]"
                : "cursor-not-allowed border-[var(--game-border-strong)] bg-[var(--game-panel)] text-[var(--game-dim)]"
            }`}
          >
            <span className="block break-words">Hire {cfg.managerName}</span>
            <span className="block break-words text-sm leading-4">
              {hireLocked ? `Own ${hireNeed} to unlock · you have ${st.owned}` : noBoss ? "No managers in this challenge" : commissioning ? "Hire once it opens" : hireCostLine}
            </span>
            {/* Room kept for "need more cash" while it is affordable too. */}
            {!hireLocked && (
              <span data-hire-need={affordable ? undefined : ""} aria-hidden={affordable || noBoss} className={`block truncate whitespace-nowrap font-term text-sm leading-4 tabular-nums ${affordable || noBoss ? "invisible" : ""}`}>
                {affordable || noBoss ? "\u00a0" : `${money(hirePrice - cash)} to go`}
              </span>
            )}
          </button>
        )}
        <ItemHelp kind={space ? "space-manager" : "manager"} id={cfg.id} state={state} name={cfg.managerName} className="my-0 self-center" />
      </div>
    </div>
  );
}

// What cash changes on this row: how many BUY buys, whether BUY and HIRE are
// lit, and their "$... to go" lines. GameScreen passes it as `cashKey`, so a
// row redraws when one of those changes, not on every payout anywhere.
// Uses the same maths as BusinessRow below.
export function rowCashKey(index, row, cash, state, buyMode) {
  const cfg = ladderOf(state)[index];
  const count = buyCount(buyMode, cfg, row.owned, cash, state);
  const cost = costOf(cfg, row.owned, count, state);
  const hirePrice = managerPrice(state, index);
  const buyPart = cash >= cost ? "ok" : money(cost - cash);
  const hirePart = row.manager ? "-" : Number.isFinite(hirePrice) && cash >= hirePrice ? "ok" : money(hirePrice - cash);
  return `${count}|${buyPart}|${hirePart}`;
}

// The stock this row shows or depends on: the materials it uses (its short
// warning and pay) and makes (its bins and caps on the SUPPLY card).
export function rowSupplyKey(index, state) {
  const cfg = BUSINESSES[index];
  const supply = state?.supply || {};
  const parts = [];
  for (const key of Object.keys(cfg.uses || {})) parts.push(`${key}${Math.floor(supply[key] || 0)}`);
  for (const key of Object.keys(cfg.makes || {})) parts.push(`${key}${Math.floor(supply[key] || 0)}/${Math.floor(supplyCap(state, key))}`);
  return parts.join(":");
}

// The parts of a business record the row shows. The tick copies a running
// row's record every tick (its activeMs grows), so comparing the record
// itself redrew every running row on every tick. activeMs is never shown, and
// a running bar's progress is a CSS animation, so neither counts here.
function sameRowView(a, b) {
  if (a === b) return true;
  if (!a || !b) return false;
  const moving = isManaged(b) || b.running;
  return a.owned === b.owned
    && !!a.manager === !!b.manager
    && !!a.managerOff === !!b.managerOff
    && !!a.running === !!b.running
    && (a.cycleStart || 0) === (b.cycleStart || 0)
    && (a.paidLaps || 0) === (b.paidLaps || 0)
    && (a.commissionUntil || 0) === (b.commissionUntil || 0)
    && (a.commissionMs || 0) === (b.commissionMs || 0)
    && (a.holdUntil || 0) === (b.holdUntil || 0)
    && (a.milestoneAt || 0) === (b.milestoneAt || 0)
    && (a.lastGain?.id || 0) === (b.lastGain?.id || 0)
    && (moving || (a.progress || 0) === (b.progress || 0));
}

// A row showing something that changes with time alone redraws every tick:
// the opening countdown, a recall's minutes, the milestone flash, a short
// warning that is up or still settling.
function rowIsTimed(next, now) {
  const st = next.row;
  const id = ladderOf(next.state)[next.index]?.id;
  return (st.commissionUntil || 0) > now
    || (st.milestoneAt || 0) > now - 1600
    || (next.state?.recall?.era === id && (next.state.recall.until || 0) > now)
    || shortBusy(id);
}

// Only re-render when this row's own slice of the game state changes: its
// business record (the parts it shows), what cash and stock change on it
// (cashKey, supplyKey), the prestige multiplier, the buy mode, or the action
// callbacks. Idle rows then skip the parent's per-tick re-renders. Until
// Dec 5, 2026 every row compared raw cash and every material's stock, and was
// given a new collapse callback each render, so all 26 rows redrew on every
// tick (audit: ~1,300 components per commit).
function arePropsEqual(prev, next) {
  if (rowIsTimed(next, Date.now())) return false;
  return prev.index === next.index
    && prev.buyMode === next.buyMode
    && prev.compact === next.compact
    && prev.collapsed === next.collapsed
    && prev.canCollapse === next.canCollapse
    && prev.supplyCard === next.supplyCard
    && prev.tapHint === next.tapHint
    && prev.onNeed === next.onNeed
    && sameRowView(prev.row, next.row)
    && prev.cashKey === next.cashKey
    && prev.investors === next.investors
    && prev.modStamp === next.modStamp
    && prev.boostUntil === next.boostUntil
    && prev.supplyKey === next.supplyKey
    && !!prev.state?.shop?.freeManager === !!next.state?.shop?.freeManager
    && prev.state?.challenge?.id === next.state?.challenge?.id
    && prev.onBuy === next.onBuy
    && prev.onHire === next.onHire
    && prev.onRun === next.onRun
    && prev.onToggleManager === next.onToggleManager
    && prev.onToggleCollapse === next.onToggleCollapse;
}

export default memo(BusinessRow, arePropsEqual);

// The first opening's stage (T5 item 62): hiring, stocking, grand opening.
function OpeningLabel({ st }) {
  const ms = st.commissionMs || COMMISSION_MS;
  const now = Date.now();
  const at = stageAt({ set: "opening", startedAt: (st.commissionUntil || 0) - ms, readyAt: st.commissionUntil || 0 }, now);
  return (
    <p data-opening-stage={at.stage} className="flex justify-between gap-2 font-pixel text-[0.55rem] leading-4 text-[var(--game-accent)]">
      <span>{at.label.toUpperCase()}</span>
      <span className="tabular-nums">{formatLeft(at.leftMs)}</span>
    </p>
  );
}
