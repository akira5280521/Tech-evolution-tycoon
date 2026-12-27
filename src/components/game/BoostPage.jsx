import { ladderOf, spaceOnScreen, spaceOpen } from "@/lib/world";
import { spaceRowOpen } from "@/lib/worldSpace";
import { MOON_BOOSTS, MOON_ROCKS_ICON, moonEffectText, moonLevel, moonNext, moonOf } from "@/lib/moonRocks";
import { BUSINESSES, FOREMAN_COST, UPGRADE_MS, eraOpen, investorsFor, money } from "@/lib/gameConfig";
import { LAB_CLEAN, empireFactors, incomePerSecond, installSecondsLeft, hasPerk, isMastered, masteryNeed, overclockOn, upgradeOffer, upgradesOf } from "@/lib/empire";
import { useEffect, useRef } from "react";
import { useLocation, useNavigate } from "@tanstack/react-router";
import { useGameState } from "./GameState";
import ScreenShell, { Embedded, GoldButton, Panel, SubTabs } from "./chrome";
import { HelpTip, ItemHelp } from "./HintSheet";
import { generationAt } from "@/lib/generations";
import { facilityEverUnlocked, fieldEngineersQuote } from "@/lib/facilities";
import { FIELD_ENGINEERS } from "@/lib/stages";
import PrestigeBar from "./PrestigeBar";
import PrestigeReport from "./PrestigeReport";
import BoardPage, { forkIsReady } from "./BoardPage";
import { CONTRACTS, contractSpec, readContract } from "@/lib/contracts";
import { ContractMaterials } from "./ContractCard";

// BOOST (T3 items 10, 12, 17, 25): NOW (boosts on a timer), UPGRADES (the
// Foreman perk, then upgrades you can afford first, owned ones folded away),
// BONUSES (the old BOARD: permanent bonuses, the fork and the token shop) and
// PRESTIGE (investors and starting over, moved off the GAME screen) and
// CONTRACTS (5F Executive Suite & Contracts, HQ slice 2, Dec 7, 2026).
export const BOOST_TABS = ["now", "upgrades", "bonuses", "prestige", "contracts"];

function boostTimers(state, now) {
  const out = [];
  if (now < (state.boostUntil || 0)) out.push({ id: "crate", name: "INCOME BOOST", text: "x1.15 income", until: state.boostUntil });
  if (overclockOn(state, now)) out.push({ id: "overclock", name: "OVERCLOCK", text: "faster income from the Lab", until: state.lab.overclockUntil });
  if (now < (state.lab?.cleanUntil || 0)) out.push({ id: "cleanroom", name: "CLEAN ROOM", text: `TECH research x${LAB_CLEAN.speed}`, until: state.lab.cleanUntil });
  const job = state.upgradeJob;
  if (job && job.readyAt > now) out.push({ id: "install", name: "INSTALLING UPGRADE", text: ladderOf(state)[job.index]?.name || "an upgrade", until: job.readyAt });
  return out;
}

function left(ms) {
  const s = Math.max(0, Math.ceil(ms / 1000));
  const m = Math.floor(s / 60);
  return m >= 60 ? `${Math.floor(m / 60)}h ${m % 60}m` : `${m}:${String(s % 60).padStart(2, "0")}`;
}

// Whether a business has an upgrade it can buy right now (cash and owned count).
function upgradeReady(state, index) {
  const owned = state.biz[index]?.owned || 0;
  const offer = upgradeOffer(index, state);
  const up = upgradesOf(state, ladderOf(state)[index].id);
  return ["rev", "spd"].some((kind) => !up[kind] && owned >= offer[kind].need && state.cash >= offer[kind].cost);
}

export function prestigeReady(state) {
  const claimable = investorsFor(state.lifetime);
  return !state.challenge && claimable > 0 && claimable >= Math.max(1, state.investors || 0);
}

export default function BoostPage() {
  const { state, markReadyView } = useGameState();
  const location = useLocation();
  const navigate = useNavigate();
  const hash = (location.hash || "").replace("#", "");
  const tab = BOOST_TABS.includes(hash) ? hash : "upgrades";
  useEffect(() => { markReadyView?.("boost"); }, [markReadyView, state.cash, state.modStamp]);
  const now = Date.now();
  const timers = boostTimers(state, now);
  // Space on screen: Space's own multiplier (no Earth-only Moon Rocks income
  // boost), and the header says so (Space Age E2).
  const inSpace = spaceOnScreen(state);
  const total = empireFactors(state, now, { space: inSpace }).total;
  const anyUpgrade = ladderOf(state).some((cfg, i) => rowOpen(state, i) && upgradeReady(state, i));
  const tabs = [
    { id: "now", label: "NOW", dot: false },
    { id: "upgrades", label: "UPGRADES", short: "UPGRADE", dot: anyUpgrade || (!state.foreman && state.cash >= FOREMAN_COST) },
    { id: "bonuses", label: "BONUSES", dot: forkIsReady(state) },
    { id: "prestige", label: "PRESTIGE", dot: prestigeReady(state) },
    { id: "contracts", label: "CONTRACTS", short: "DEALS", dot: state.contract?.status === "offered" },
  ];
  return (
    <ScreenShell title="UPGRADES" subtitle="" floor="boost">
      <p data-boost-total className="font-term text-lg leading-6 text-[var(--game-accent)]">
        {inSpace ? "Space income" : "All boosts: income"} x{total < 100 ? total.toFixed(2) : Math.round(total).toLocaleString("en-US")}
        {timers.length ? ` · ${timers.length} running now` : ""}
      </p>
      <SubTabs tabs={tabs} active={tab} onPick={(id) => navigate({ to: "/boost", hash: id, replace: true })} name="boost" />
      {tab === "now" && <NowTab timers={timers} now={now} />}
      {tab === "upgrades" && <UpgradesTab />}
      {tab === "bonuses" && (
        <>
          <MoonRocksPanel />
          <Embedded><BoardPage /></Embedded>
        </>
      )}
      {tab === "prestige" && <PrestigeTab />}
      {tab === "contracts" && <ContractsTab now={now} />}
    </ScreenShell>
  );
}

// Moon Rocks (Space Age Stage 4, Andrew Dec 20, 2026): three permanent Earth
// boosts bought with rocks only. Shown from the first fork on.
// A row whose upgrades can show: Space rows open in their own sequence (own 1
// of the row before); Earth rows by their era (Space Age E1, Dec 20, 2026).
function rowOpen(state, index) {
  return spaceOnScreen(state) ? spaceRowOpen(state.biz, index) : eraOpen(state, index);
}

function MoonRocksPanel() {
  const { state, buyMoonBoost } = useGameState();
  if (!spaceOpen(state)) return null;
  const m = moonOf(state);
  return (
    <Panel className="mt-2">
      <div data-moon-panel className="flex items-start gap-3">
        <img src={MOON_ROCKS_ICON} alt="" className="pixel-art h-12 w-12 shrink-0" />
        <div className="min-w-0 flex-1">
          <div className="flex items-start justify-between gap-1">
            <h2 className="font-pixel text-[0.6rem] leading-5 text-[var(--game-accent)]">MOON ROCKS</h2>
            <ItemHelp kind="moonrocks" state={state} name="Moon Rocks" className="-mr-2 -mt-2.5" />
          </div>
          <p className="font-term text-lg leading-6">
            <span data-moon-have className="tabular-nums">{m.have.toLocaleString("en-US")}</span> to spend · {m.earned.toLocaleString("en-US")} earned in Space. Boosts are Earth's and kept forever.
          </p>
        </div>
      </div>
      <div className="mt-2 space-y-2">
        {MOON_BOOSTS.map((b) => {
          const level = moonLevel(state, b.id);
          const next = moonNext(state, b.id);
          const can = !!next && m.have >= next.cost;
          return (
            <div key={b.id} data-moon-boost={b.id} data-level={level} className="flex items-center gap-2 border-2 border-[var(--game-border)] p-2">
              <div className="min-w-0 flex-1">
                <p className="font-pixel text-[0.5rem] leading-4">{b.label} · LV {level}/{b.cap}</p>
                <p className="font-term text-base leading-5 text-[var(--game-muted)]">{level > 0 ? moonEffectText(b.id, level) : "Not bought yet"}{next ? ` → ${moonEffectText(b.id, next.level)}` : " · MAX"}</p>
              </div>
              <button
                type="button"
                data-moon-buy={b.id}
                disabled={!can}
                onClick={() => buyMoonBoost(b.id)}
                className={`min-h-12 w-24 shrink-0 border-2 px-1 font-pixel text-[0.5rem] leading-4 shadow-[3px_3px_0_0_#000] ${can ? "border-[var(--game-accent)] bg-[var(--game-accent)] text-black" : "cursor-not-allowed border-[var(--game-border)] text-[var(--game-dim)]"}`}
              >
                {next ? `BUY · ${next.cost} ${next.cost === 1 ? "ROCK" : "ROCKS"}` : "MAX"}
              </button>
            </div>
          );
        })}
      </div>
    </Panel>
  );
}

function NowTab({ timers, now }) {
  if (!timers.length) {
    return (
      <Panel>
        <p data-boost-now-empty className="font-term text-lg leading-6 text-[var(--game-muted)]">
          No boosts on a timer right now. Overclock and the clean room are in R&D LAB &gt; LAB PROJECTS; the Daily Crate can give a timed income boost.
        </p>
      </Panel>
    );
  }
  return (
    <div data-boost-now className="space-y-2">
      {timers.map((t) => (
        <Panel key={t.id}>
          <div data-boost-timer={t.id} className="flex items-center justify-between gap-2">
            <div className="min-w-0">
              <h2 className="font-pixel text-[0.6rem] leading-5 text-[var(--game-accent)]">{t.name}</h2>
              <p className="break-words font-term text-base leading-5 text-[var(--game-muted)]">{t.text}</p>
            </div>
            <span className="shrink-0 font-term text-xl text-[var(--game-fg)]">{left(t.until - now)}</span>
          </div>
        </Panel>
      ))}
    </div>
  );
}

// The contract desk: the one on offer or running, what's next, and what's
// done. The GAME screen's pop-up and chip stay as they were.
function ContractsTab({ now }) {
  const { state, acceptContractOffer, skipContractOffer } = useGameState();
  const live = readContract(state.contract);
  const spec = live && contractSpec(live.id);
  const done = new Set(state.contractsDone || []);
  const next = CONTRACTS.find((c) => !done.has(c.id) && c.id !== live?.id);
  const eraName = (id) => BUSINESSES.find((b) => b.id === id)?.name || id;
  const pay = (c) => {
    const cash = c.reward?.cash ? Math.max(100, incomePerSecond(state, now) * c.reward.cash) : 0;
    return [c.reward?.tokens ? `+${c.reward.tokens} era tokens` : null, cash ? `${money(cash)} (cash)` : null].filter(Boolean).join(", ");
  };
  return (
    <div data-boost-contracts className="space-y-2">
      {spec ? (
        <Panel>
          <div data-contract-desk={spec.id} data-contract-status={live.status}>
            <p className="font-pixel text-[0.5rem] text-[var(--game-violet)]">{live.status === "offered" ? "ON OFFER" : "UNDER WAY"}</p>
            <h2 className="mt-1 font-pixel text-[0.6rem] leading-5 text-[var(--game-fg)]">{spec.title}</h2>
            <p className="mt-1 break-words font-term text-lg leading-6">{spec.text}</p>
            {live.status === "active" ? (
              <p data-contract-progress className="mt-1 font-term text-lg leading-6 text-[var(--game-accent)] tabular-nums">
                {Math.min(spec.need, Math.floor(live.progress || 0))}/{spec.need} runs ·{" "}
                {live.progress >= spec.need ? "waiting for materials" : left(Math.max(0, (live.deadlineAt || 0) - now))}
              </p>
            ) : null}
            <ContractMaterials state={state} spec={spec} />
            <p className="mt-2 font-term text-base text-[var(--game-muted)]">Pay: {pay(spec)}</p>
            {live.status === "offered" ? (
              <div className="mt-2 grid grid-cols-2 gap-2">
                <button type="button" data-desk-accept onClick={acceptContractOffer} className="min-h-12 border-2 border-[var(--game-border-strong)] bg-[var(--game-panel)] px-2 font-pixel text-[0.5rem] text-[var(--game-fg)]">ACCEPT</button>
                <button type="button" data-desk-skip onClick={skipContractOffer} className="min-h-12 border-2 border-[var(--game-violet-border)] px-2 font-pixel text-[0.5rem] text-[var(--game-violet)]">SKIP FOR NOW</button>
              </div>
            ) : null}
          </div>
        </Panel>
      ) : (
        <Panel>
          <p data-contract-none className="font-term text-lg leading-6 text-[var(--game-muted)]">
            {next ? `No contract on the desk. Next: ${next.title}, with ${eraName(next.era)}.` : "Every contract is done."}
          </p>
        </Panel>
      )}
      {done.size > 0 ? (
        <Panel>
          <h2 className="font-pixel text-[0.55rem] text-[var(--game-accent)]">DONE</h2>
          <ul data-contracts-done className="mt-1 font-term text-base leading-5 text-[var(--game-fg)]">
            {CONTRACTS.filter((c) => done.has(c.id)).map((c) => <li key={c.id} data-contract-done={c.id}>{c.title}</li>)}
          </ul>
        </Panel>
      ) : null}
    </div>
  );
}

function PrestigeTab() {
  const { state, prestige, dismissPrestigeReport } = useGameState();
  return (
    <div data-boost-prestige>
      <PrestigeReport report={state.offlineReport ? null : state.prestigeReport} onDismiss={dismissPrestigeReport} />
      {state.challenge ? (
        <Panel>
          <p className="font-term text-lg leading-6 text-[var(--game-muted)]">You can't prestige during a challenge run.</p>
        </Panel>
      ) : (
        <PrestigeBar state={state} onPrestige={prestige} />
      )}
    </div>
  );
}

function ForemanPerk() {
  const { state, buyForeman } = useGameState();
  const hired = !!state.foreman;
  const afford = state.cash >= FOREMAN_COST;
  return (
    <Panel>
      <div data-foreman-perk={hired ? "hired" : "open"} data-help-scope className="flex items-start gap-2">
        <div className="min-w-0 flex-1">
          <h2 className="font-pixel text-[0.6rem] leading-5 text-[var(--game-violet)]">PERK · FOREMAN</h2>
          <p className="break-words font-term text-base leading-5 text-[var(--game-muted)]">
            {hired ? "Hired. RUN ALL is on the FACTORY screen: it starts every business at once." : "Adds a RUN ALL button on the FACTORY screen that starts every business at once. Kept for good."}
          </p>
        </div>
        <ItemHelp kind="foreman" state={state} name="the Foreman" className="my-0 self-start" />
      </div>
      {!hired && (
        <div className="mt-2">
          <GoldButton disabled={!afford} onClick={buyForeman} dataAttr="buy-foreman">
            <span className="block font-pixel text-[0.6rem]">HIRE THE FOREMAN</span>
            <span className="font-term text-xl">{money(FOREMAN_COST)}</span>
          </GoldButton>
        </div>
      )}
    </Panel>
  );
}

// Field engineers (T5 item 61): server installs take half as long. Bought
// with R&D points once the server room has opened; kept for good.
function FieldEngineersPerk() {
  const { state, buyFieldEngineers } = useGameState();
  const q = fieldEngineersQuote(state);
  const hired = !!q.owned;
  const reached = facilityEverUnlocked(state, "servers");
  return (
    <Panel>
      <div data-field-engineers={hired ? "hired" : reached ? "open" : "locked"} className={`flex items-start gap-2 ${reached ? "" : "opacity-60"}`}>
        <div className="min-w-0 flex-1">
          <h2 className="font-pixel text-[0.6rem] leading-5 text-[var(--game-violet)]">PERK · FIELD ENGINEERS</h2>
          <p className="break-words font-term text-base leading-5 text-[var(--game-muted)]">
            {hired
              ? "Hired. New research servers come online in half the time."
              : `A field-engineering crew installs research servers in half the time. ${FIELD_ENGINEERS.cost} R&D points, kept for good.${reached ? "" : " Needs Mainframes."}`}
          </p>
        </div>
      </div>
      {!hired && (
        <div className="mt-2">
          <GoldButton disabled={!q.ok} onClick={buyFieldEngineers} dataAttr="buy-field-engineers">
            <span className="block font-pixel text-[0.6rem]">{reached ? "HIRE FIELD ENGINEERS" : "NEEDS MAINFRAMES"}</span>
            <span className="font-term text-xl">{FIELD_ENGINEERS.cost} R&amp;D points</span>
          </GoldButton>
        </div>
      )}
    </Panel>
  );
}

function UpgradesTab() {
  const { state, purchaseUpgrade, setAutoUpgrades } = useGameState();
  const open = ladderOf(state).map((cfg, index) => ({ cfg, index })).filter(({ index }) => rowOpen(state, index));
  const done = ({ cfg }) => { const up = upgradesOf(state, cfg.id); return up.rev && up.spd; };
  // Each card keeps the group it had when the tab opened, so buying, or cash
  // ticking up and down, never moves a card under the player's finger. A
  // card that finishes both upgrades stays put until the tab is reopened,
  // then sits in ALL BOUGHT. Rows seen later join the end of their group.
  // (Playtest, Dec 26, 2026.)
  const groups = useRef(new Map());
  const groupOf = (row) => {
    const seen = groups.current.get(row.cfg.id);
    if (seen) return seen;
    const has = (state.biz[row.index]?.owned || 0) > 0;
    const group = !has ? "locked" : done(row) ? "owned" : upgradeReady(state, row.index) ? "ready" : "waiting";
    groups.current.set(row.cfg.id, group);
    return group;
  };
  const sorted = open.map((row) => ({ row, group: groupOf(row) }));
  const inGroup = (name) => sorted.filter((entry) => entry.group === name).map((entry) => entry.row);
  const ready = inGroup("ready");
  const waiting = inGroup("waiting");
  const locked = inGroup("locked");
  const owned = inGroup("owned");
  const card = (row) => <BizUpgrades key={row.cfg.id} state={state} cfg={row.cfg} index={row.index} onBuy={purchaseUpgrade} />;
  return (
    <div data-boost-upgrades className="space-y-3">
      <ForemanPerk />
      <FieldEngineersPerk />
      {hasPerk(state, "auto-upgrades") && (
        <Panel>
          <h2 className="font-pixel text-[0.6rem] text-[var(--game-violet)]">PURCHASING DEPARTMENT</h2>
          <p className="mt-1 font-term text-base leading-5 text-[var(--game-muted)]">
            Buys the cheapest upgrade you can afford, one at a time.
          </p>
          <div className="mt-2">
            <GoldButton dataAttr="auto-upgrades" onClick={() => setAutoUpgrades(!state.autoUpgrades)}>
              <span className="font-pixel text-[0.6rem]">{state.autoUpgrades ? "AUTO-BUY: ON" : "AUTO-BUY: OFF"}</span>
            </GoldButton>
          </div>
        </Panel>
      )}
      {ready.map(card)}
      {waiting.map(card)}
      {locked.map(card)}
      {owned.length > 0 && (
        <details data-boost-owned className="border-2 border-[var(--game-border)] bg-[var(--game-panel)] p-2 shadow-[3px_3px_0_0_#000]">
          <summary className="cursor-pointer font-pixel text-[0.6rem] leading-6 text-[var(--game-success)]">ALL BOUGHT ({owned.length})</summary>
          <div className="mt-2 space-y-3">{owned.map(card)}</div>
        </details>
      )}
    </div>
  );
}

function BizUpgrades({ state, cfg, index, onBuy }) {
  const owned = state.biz[index]?.owned || 0;
  const offer = upgradeOffer(index, state);
  const up = upgradesOf(state, cfg.id);
  const mastered = isMastered(state, index);
  const face = generationAt(cfg.id, owned, state?.techDone);
  const title = face?.name || cfg.name;
  if (owned <= 0) {
    // The next era: show that it exists, keep its upgrades a surprise.
    return (
      <Panel>
        <div data-boost-locked={cfg.id} data-help-scope className="flex items-center gap-3">
          <img src={cfg.icon} alt="" className="pixel-art h-[64px] w-[64px] shrink-0 border-2 border-[var(--game-border-strong)] object-contain opacity-60 grayscale" />
          <div className="min-w-0 flex-1 opacity-60">
            <h2 className="break-words font-term text-2xl leading-6">{title}</h2>
            <p className="font-term text-base leading-5 text-[var(--game-muted)]">Buy your first {cfg.name} to see its upgrades.</p>
          </div>
          <ItemHelp kind="era" id={cfg.id} state={state} name={title} className="my-0 self-start" />
        </div>
      </Panel>
    );
  }
  return (
    <Panel>
      <div data-boost-biz={cfg.id} className="flex items-center gap-3">
        <img src={cfg.icon} alt="" className="pixel-art h-[64px] w-[64px] shrink-0 border-2 border-[var(--game-border-strong)] object-contain" />
        <div className="min-w-0 flex-1">
          <h2 className="break-words font-term text-2xl leading-6">{title}</h2>
          <p className="break-words font-term text-base leading-5 text-[var(--game-muted)]">{owned} owned</p>
        </div>
        <ItemHelp kind="era" id={cfg.id} state={state} name={title} className="my-0 self-start" />
      </div>
      <UpgradeCard state={state} id={cfg.id} piece={offer.rev} owned={owned} bought={up.rev} cash={state.cash} job={state.upgradeJob} index={index} onBuy={() => onBuy(index, "rev")} />
      <UpgradeCard state={state} id={cfg.id} piece={offer.spd} owned={owned} bought={up.spd} cash={state.cash} job={state.upgradeJob} index={index} onBuy={() => onBuy(index, "spd")} />
      <p className="mt-3 flex items-start gap-2 break-words font-term text-base leading-5 text-[var(--game-muted)]">
        <span>
          {/* Checklist marks as elsewhere: a success-coloured ✓ when met, no
              mark when not (Dec 26, 2026). */}
          ERA MASTERY:{" "}
          <span data-mastery-owned data-met={owned >= masteryNeed(index, state) ? "1" : "0"}>
            {owned >= masteryNeed(index, state) ? <span className="text-[var(--game-success)]">✓ </span> : null}
            {Math.min(owned, masteryNeed(index, state))}/{masteryNeed(index, state)} owned
          </span>
          {" · "}
          <span data-mastery-upgrades data-met={up.rev && up.spd ? "1" : "0"}>
            {up.rev && up.spd ? <span className="text-[var(--game-success)]">✓ </span> : null}
            upgrades {(up.rev ? 1 : 0) + (up.spd ? 1 : 0)}/2
          </span>
          {mastered ? " · +5% to all income this run" : " → +5% to all income this run"}
        </span>
        <HelpTip term="mastery" />
      </p>
    </Panel>
  );
}

function UpgradeCard({ piece, owned, bought, cash, onBuy, job, index, state, id }) {
  const locked = owned < piece.need;
  const afford = cash >= piece.cost;
  const installing = job && job.index === index && job.kind === piece.kind;
  const pct = installing ? Math.max(0, Math.min(100, ((Date.now() - job.startedAt) / UPGRADE_MS) * 100)) : 0;
  const busy = job && !installing;
  // Another upgrade is installing: say so, with the seconds left, instead of a dead BUY.
  const waitLeft = busy ? installSecondsLeft(job) : 0;
  if (locked && !bought) {
    // Not unlocked yet: greyed out, name and effect stay hidden.
    return (
      <div data-upgrade-locked={piece.kind} data-help-scope className="mt-3 border-2 border-dashed border-[var(--game-border)] p-3">
        <div className="flex items-start justify-between gap-2">
          <h3 className="font-pixel text-[0.6rem] leading-5 text-[var(--game-dim)] opacity-60">???</h3>
          <ItemHelp kind={`upgrade-${piece.kind}`} id={id} state={state} name="this locked upgrade" className="-mr-2 -mt-2.5" />
        </div>
        <p className="mt-2 font-term text-lg leading-6 text-[var(--game-muted)] opacity-60">
          Unlocks at {piece.need} owned · you have {owned}
        </p>
      </div>
    );
  }
  return (
    <div data-help-scope className="mt-3 border-2 border-[var(--game-border)] p-3">
      <div className="flex items-start gap-2">
        <h3 className="min-w-0 flex-1 break-words font-pixel text-[0.6rem] leading-5">{piece.name}</h3>
        <span className="shrink-0 border-2 border-[var(--game-accent)] px-1 font-pixel text-[0.5rem] text-[var(--game-accent)]">{piece.badge}</span>
        <ItemHelp kind={`upgrade-${piece.kind}`} id={id} state={state} name={piece.name} className="-mr-2 -mt-2.5" />
      </div>
      <p className="mt-2 font-term text-lg leading-6 text-[var(--game-muted)]">{piece.blurb}</p>
      {bought ? (
        <p className="mt-2 font-pixel text-[0.55rem] text-[var(--game-success)]">OWNED</p>
      ) : installing ? (
        <div className="mt-2">
          <p className="font-pixel text-[0.55rem] text-[var(--game-accent)]">INSTALLING (12 SECONDS)</p>
          <div className="mt-2 h-5 border-2 border-[var(--game-border-strong)] bg-[var(--game-bg)]">
            <div className="h-full bg-[var(--game-accent)]" style={{ width: `${pct}%` }} />
          </div>
        </div>
      ) : (
        <div className="mt-2">
          <GoldButton disabled={!afford || busy} onClick={onBuy} dataAttr={`upgrade-${piece.kind}`}>
            {/* The wait takes the BUY line's place, so the button (and every
                card below it) keeps its height while another upgrade
                installs (playtest, Dec 26, 2026). */}
            {waitLeft > 0 ? (
              <span data-upgrade-wait className="block font-term text-base leading-4">Installing, {waitLeft}s left</span>
            ) : (
              <span className="block font-pixel text-[0.65rem]">BUY</span>
            )}
            <span className="font-term text-xl">{money(piece.cost)}</span>
          </GoldButton>
        </div>
      )}
    </div>
  );
}
