import { useEffect, useState } from "react";
import { Lock } from "lucide-react";
import MuseumIcon from "./MuseumIcon";
import { ICON_FALLBACK, onIconError } from "@/lib/iconFallback";
import { Link, Navigate, useLocation, useNavigate } from "@tanstack/react-router";
import { REFINED, money } from "@/lib/gameConfig";
import { businessIncomePerSecond, incomePerSecond } from "@/lib/empire";
import {
  FACILITIES,
  PARTS,
  facilitiesOpen,
  facilityHint,
  facilityNeed,
  facilityReport,
  diskSize,
  memSize,
  facilityUnlocked,
  partPlantOpen,
  fitPart,
  MINE_FULL_REASON,
  mineCards,
  mineCapacity,
  nextPurchase,
  partCost,
  partLock,
  partMax,
  partMaxed,
  isRoomSupply,
  REBUILD_SECONDS,
  rebuildCost,
  rebuildReady,
  partMaterials,
  partShort,
  benchJob,
  benchIncluded,
  benchTabSoon,
  benchListOrder,
  benchSwapOut,
  benchDriveText,
  misfitLabel,
  cpuBoardNote,
  roomJob,
  stageJobs,
} from "@/lib/facilities";
import { extrasText, partValue } from "@/lib/plantValue";
import { toast } from "sonner";
import { playerYear, researchItem, serverOutput } from "@/lib/research";
import { HUB_ROUTE } from "@/lib/hub";
import { useGameState } from "./GameState";
import ScreenShell, { Embedded, GoldButton, Panel, SubTabs, TabLabel } from "./chrome";
import RigsGarage from "./RigsGarage";
import { HelpTip, ItemHelp } from "./HintSheet";
import FacilityRoom from "./FacilityRoom";
import RackSheet from "./RackSheet";
import { setRoomCovered } from "@/lib/roomClock";
import RoomStatus, { MachineSpecBars } from "./RoomStatus";
import { supplyReadout } from "@/lib/roomStatus";
import StageBar from "./StageBar";
import { machineSpec, specBars } from "@/lib/machineSpecs";

function percent(share) {
  if (!(share > 0)) return "0%";
  const pct = share * 100;
  return pct >= 10 ? `${Math.round(pct)}%` : `${pct.toFixed(1)}%`;
}

function PartRow({ part, owned, open, cash, onBuy, facilityId, state, best, business }) {
  // Hardware from a year the company hasn't reached stays a mystery in every
  // room: the museum's dark silhouette, no name or specs, just the year
  // (docs/game-rules.md, timeline integrity). The bench lists only reached
  // parts, so this is the machine room, the mine and the cluster.
  if (facilityId !== "bench" && open && !part.soon && !part.starter && !owned && playerYear(state) < (part.year || 0)) {
    return (
      <div data-part={part.id} data-part-future className="border-2 border-[var(--game-border)] bg-[var(--game-bg)] p-2" aria-label={`Unknown part from ${part.year}`}>
        <div className="flex items-start gap-2">
          <div className="relative h-14 w-14 shrink-0 overflow-hidden border-2 border-[var(--game-border-strong)] bg-[var(--game-card)]">
            {part.icon && <MuseumIcon src={part.icon} soon={!!part.iconSoon} shade="museum-sil" className="pixel-art h-full w-full scale-[1.4] object-contain" />}
            <span aria-hidden="true" className="absolute inset-0 flex items-center justify-center font-pixel text-base text-[var(--game-muted)]">?</span>
          </div>
          <div className="min-w-0 flex-1">
            <p className="font-pixel text-[0.55rem] leading-4 text-[var(--game-muted)]">{part.year}: ???</p>
            <p data-part-lock className="font-term text-base leading-5 text-[var(--game-muted)]">Requires {part.year}.</p>
          </div>
        </div>
        <div className="mt-2">
          <GoldButton dataAttr={`buy-${part.id}`} disabled onClick={() => {}}>
            <span className="font-pixel text-[0.55rem]">Requires {part.year}</span>
          </GoldButton>
        </div>
      </div>
    );
  }
  const output = facilityId === "servers" ? supplyReadout(state, part) : null;
  const cost = partCost(part, owned);
  // Memory goes in the board's slots: the board can refuse a stick (full, or
  // the wrong DDR generation), or a stick can replace others.
  const fit = fitPart(state.facilities?.[facilityId] || {}, facilityId, part.id);
  // Each part opens in its real year, once it's researched on TECH.
  const lock = open && !part.soon ? partLock(state, part, researchItem(part.research)?.name) : null;
  const dim = part.soon || !open || !!lock;
  const short = partShort(state, part);
  const mats = partMaterials(part);
  const building = !part.starter && !!roomJob(state, facilityId);
  // At its cap (room units: 60, or more for cooling as the machines grow, one switch, 8 sticks...): MAXED, no price
  // (GD-15 item 11; tester Dec 3). Bench boards and CPUs say ON THE BENCH.
  const onBench = facilityId === "bench" && owned > 0 && part.kind !== "stick";
  const plantCounts = state.facilities?.[facilityId] || {};
  // Room cooling has a live cap that grows with the machines installed.
  const cap = partMax(part, facilityId, plantCounts);
  const maxed = !onBench && partMaxed(part, owned, facilityId, plantCounts);
  const affordable = open && !building && !lock && !part.soon && !maxed && !fit.reason && !short.length && Number.isFinite(cost) && cash >= cost && owned < cap;
  const boardNote = facilityId === "bench" ? cpuBoardNote(state, part, state.facilities?.bench || {}) : null;
  const misfit = facilityId === "bench" && !(owned > 0 && part.kind !== "stick") ? misfitLabel(part, fit.reason) : facilityId === "mine" && fit.reason === MINE_FULL_REASON ? "RACKS FULL" : null;
  // Mine cards and frames show the frame slots in use.
  const mineSlots = facilityId === "mine" && (part.kind === "gpu" || part.kind === "frame") ? { used: mineCards(plantCounts), cap: mineCapacity(plantCounts) } : null;
  const installs = stageJobs(state).filter((j) => j.kind === "install" && j.facilityId === facilityId && j.partId === part.id);
  // Bench parts are one of a kind (sticks aside): show IN THIS PC instead of a
  // x0/x1 count, and name what a purchase would swap out and where it goes.
  const benchOne = facilityId === "bench" && part.kind !== "stick";
  const swap = facilityId === "bench" && !(benchOne && owned > 0) && open && !lock && !part.soon && !fit.reason ? benchSwapOut(plantCounts, part.id) : null;
  const swapN = swap ? swap.out.reduce((n, x) => n + x.n, 0) : 0;
  return (
    <div data-part={part.id} data-best-part={best ? "" : undefined} data-help-scope className={`border-2 ${best ? "border-[var(--game-accent)]" : "border-[var(--game-border)]"} bg-[var(--game-bg)] p-2 data-[part-focus]:border-[var(--game-accent)] data-[part-focus]:shadow-[0_0_0_2px_var(--game-accent)]`}>
      {best && <p className="mb-1 font-pixel text-[0.5rem] leading-4 text-[var(--game-accent)]">BEST NEXT PART</p>}
      {facilityId === "bench" && !owned && !lock && !part.soon && !fit.reason && (
        <p data-fits-build className="mb-1 font-pixel text-[0.5rem] leading-4 text-[var(--game-success)]">FITS CURRENT BUILD</p>
      )}
      <div className="flex items-start justify-between gap-2">
        {part.icon && (
          // The art leaves a wide empty border; zoom in so the part fills the box.
          <div data-icon-soon={part.iconSoon ? "" : undefined} className={`h-14 w-14 shrink-0 overflow-hidden border-2 border-[var(--game-border-strong)] bg-[var(--game-bg)] ${dim || part.iconSoon ? "opacity-60" : ""}`}>
            <img src={part.iconSoon ? ICON_FALLBACK : part.icon} alt="" onError={onIconError} className="pixel-art h-full w-full scale-[1.4] object-contain" />
          </div>
        )}
        <div className={`min-w-0 flex-1 ${dim ? "opacity-60" : ""}`}>
          <p className="break-words font-pixel text-[0.55rem] leading-4 text-[var(--game-fg)] [overflow-wrap:anywhere]">{part.name}</p>
          <p className="break-words font-term text-base leading-5 text-[var(--game-muted)]">{part.spec}</p>
          {output && <p data-part-output className="break-words font-term text-base leading-5 text-[var(--game-fg)]">{output}</p>}
          {facilityId === "bench" && part.kind === "cpu" && boardNote && (
            <p data-fits-board className="break-words font-term text-base leading-5 text-[var(--game-muted)]">{boardNote}.</p>
          )}
          {mineSlots && (
            <p data-mine-slots className={`break-words font-term text-base leading-5 ${mineSlots.used >= mineSlots.cap ? "text-[var(--game-danger)]" : "text-[var(--game-muted)]"}`}>
              Frame slots: {mineSlots.used} / {mineSlots.cap} used.{part.kind === "gpu" && mineSlots.used >= mineSlots.cap ? ` ${MINE_FULL_REASON}` : ""}
            </p>
          )}
          {lock ? (
            <p data-part-lock className="break-words font-term text-base leading-5 text-[var(--game-muted)]">{lock}.</p>
          ) : (
            <PartValue state={state} facilityId={facilityId} part={part} business={business} />
          )}
        </div>
        <span className="flex shrink-0 flex-col items-end">
          {benchOne ? (
            owned > 0 && <span data-bench-in-pc className="border-2 border-[var(--game-success)] px-1 font-pixel text-[0.45rem] leading-3 text-[var(--game-success)]">IN PC</span>
          ) : (
            <span className="font-term text-base leading-5 text-[var(--game-accent)]">×{owned}</span>
          )}
          {maxed && <span data-part-maxed-badge className="border-2 border-[var(--game-success)] px-1 font-pixel text-[0.45rem] leading-3 text-[var(--game-success)]">MAX</span>}
        </span>
        <ItemHelp kind="part" id={`${facilityId}:${part.id}`} state={state} name={part.name} className="-mr-1 -mt-2.5" />
      </div>
      {swap?.out.length > 0 && (
        <p data-bench-swap={swap.out.map((x) => x.part.id).join(" ")} className="mt-1 break-words font-term text-base leading-5 text-[var(--game-muted)]">
          Swaps out the {swap.out.map((x) => (x.n > 1 ? `${x.n} x ${x.part.name}` : x.part.name)).join(", the ")}: {swapN === 1 ? "it comes" : "they come"} off the bench and {swapN === 1 ? "sells" : "sell"} back at half price, {money(swap.refund)}.
        </p>
      )}
      {facilityId === "servers" && part.kind === "server" && (
        <div className={dim ? "opacity-60" : ""}>
          <MachineSpecBars bars={specBars(part)} real={machineSpec(part.id)?.real} />
        </div>
      )}
      {installs.length > 0 && (
        <div data-installing={installs.length} className="mt-2 space-y-1">
          {installs.slice(0, 3).map((job, i) => (
            <StageBar key={job.id} job={job} kind="install" title={i === 0 ? `COMING ONLINE: ${installs.length} of ${owned}` : undefined} />
          ))}
          {installs.length > 3 && <p className="font-term text-base leading-5 text-[var(--game-muted)]">+{installs.length - 3} more being installed</p>}
        </div>
      )}
      {part.soon ? (
        <p className="mt-2 font-pixel text-[0.5rem] leading-4 text-[var(--game-muted)] opacity-60">COMING SOON</p>
      ) : maxed && open && !lock ? (
        <p data-part-maxed className="mt-2 flex min-h-12 items-center justify-center border-2 border-[var(--game-success)] px-3 font-pixel text-[0.55rem] text-[var(--game-success)]">
          MAXED · {owned} OF {cap}
          {isRoomSupply(part) && <span data-maxed-note className="block font-term text-base leading-5 normal-case">The limit grows with the machines that need this {part.kind === "cool" ? "cooling" : "power"}.</span>}
        </p>
      ) : (
        <div className="mt-2">
          <GoldButton dataAttr={`buy-${part.id}`} disabled={!affordable} onClick={onBuy}>
            <span className="font-pixel text-[0.55rem]">{lock ? lock : !open ? "LOCKED" : building ? "UNDER CONSTRUCTION" : facilityId === "bench" && owned > 0 && part.kind !== "stick" ? "ON THE BENCH" : misfit ? misfit : `BUY ${money(cost)}`}</span>
            {open && !lock && !misfit && !(facilityId === "bench" && owned > 0 && part.kind !== "stick") && mats && (
              <span data-part-materials className={`block font-term text-base leading-5 ${short.length ? "text-[var(--game-danger)]" : ""}`}>
                {short.length
                  ? `Needs ${short.map((x) => `${x.need} ${REFINED[x.key]?.short || x.key} (have ${x.have})`).join(", ")}`
                  : `+ ${Object.entries(mats).map(([k, n]) => `${n} ${REFINED[k]?.short || k}`).join(", ")}`}
              </span>
            )}
          </GoldButton>
        </div>
      )}
    </div>
  );
}

function rate(n) {
  return n >= 10 ? n.toFixed(1) : n >= 0.1 ? n.toFixed(2) : n.toFixed(3);
}

// What this part would add right now, with what it needs to run.
function PartValue({ state, facilityId, part, business }) {
  const v = partValue(state, facilityId, part.id, business);
  if (!v) return null;
  const fit = fitPart(state.facilities?.[facilityId] || {}, facilityId, part.id);
  const note = fit.note && facilityId !== "bench" ? ` Buying it ${fit.note}; what comes out sells back at half price.` : "";
  let text;
  let good = false;
  if (v.maxed) text = facilityId === "bench" ? "On the bench." : "At the most you can own.";
  else if (v.why) text = v.why;
  else {
    good = true;
    const gain = v.kind === "rd"
      ? [v.added > 0 ? `+${rate(v.added)} R&D/s` : null, v.awayHours > 0 ? `+${Number(v.awayHours.toFixed(1))} h away bank` : null].filter(Boolean).join(", ")
      : `+${money(v.added)}/s (+${(v.share * 100).toFixed(2)}%)`;
    const extras = v.extras?.length ? ` with ${extrasText(v.extras)} (${money(v.cost)} in all)` : "";
    const payback = v.payback ? ` · pays back in ${Math.max(1, Math.round(v.payback / 60)).toLocaleString("en-US")} min` : "";
    // A room too many units short for one plan: this is what one more adds on
    // its own, and how many more of it the room still lacks.
    const alone = v.alone ? ` for one more${v.more > 0 ? `; the room needs about ${v.more.toLocaleString("en-US")} more` : ""}` : "";
    text = `${gain}${alone}${extras}${payback}`;
  }
  if (!v.maxed && note) text += note;
  return (
    <p data-part-value className={`break-words font-term text-base leading-5 ${good ? "text-[var(--game-success)]" : "text-[var(--game-muted)]"}`}>
      {text}
    </p>
  );
}

function Plant({ facility, state, report, business, cash, onBuy, next, onToggleOc, focus }) {
  const open = facilityUnlocked(state, facility.id);
  const row = report[facility.id];
  const research = facility.id === "servers";
  // Before Mainframes the server room opens only its tabulating corner: the
  // starter machine. The machine room stays greyed out until then.
  const starterOnly = research && !open;
  const bench = facility.id === "bench";
  const counts = state.facilities?.[facility.id] || {};
  const [benchTab, setBenchTab] = useState("cpu");
  // Research servers (T3 item 52): machines, room equipment, and a pointer to
  // the Home PC parts on the bench.
  const [serverTab, setServerTab] = useState("machines");
  const [showAll, setShowAll] = useState(false);
  // A status alert was tapped (RoomStatus onFix): open the tab that lists the
  // part it names, then bring that part's row into view.
  useEffect(() => {
    if (!focus || focus.facilityId !== facility.id) return undefined;
    const part = PARTS.find((p) => p.id === focus.partId);
    if (facility.id === "servers") setServerTab(SERVER_TABS.find((t) => t.kinds.includes(part?.kind))?.id || "room");
    const timer = setTimeout(() => {
      const row = document.querySelector(`[data-facility='${facility.id}'] [data-part='${focus.partId}']`);
      document.querySelectorAll("[data-part-focus]").forEach((el) => el.removeAttribute("data-part-focus"));
      row?.scrollIntoView({ block: "center" });
      row?.setAttribute("data-part-focus", "");
    }, 60);
    const clear = setTimeout(() => document.querySelectorAll("[data-part-focus]").forEach((el) => el.removeAttribute("data-part-focus")), 4000);
    return () => { clearTimeout(timer); clearTimeout(clear); };
  }, [focus, facility.id]);
  let parts = PARTS.filter((part) => part.fits.includes(facility.id));
  // The bench has close to a hundred parts across 50 years: show one kind at a
  // time, only what the company's year has reached: the newest few, oldest to
  // newest (parts that fit the PC carry a FITS CURRENT BUILD badge), and the
  // older ones on request.
  let hiddenOld = 0;
  let hiddenLater = 0;
  let tabSoon = null;
  if (bench) {
    const year = playerYear(state);
    const kinds = BENCH_TABS.find(([id]) => id === benchTab)?.[2] || [benchTab];
    const all = parts.filter((part) => kinds.includes(part.kind));
    const reached = all.filter((part) => part.year <= year);
    hiddenLater = all.length - reached.length;
    tabSoon = benchTabSoon(reached.length, hiddenLater);
    const order = benchListOrder(reached, { counts, showAll, fits: (part) => (counts[part.id] || 0) > 0 || !fitPart(counts, "bench", part.id).reason });
    hiddenOld = order.hiddenOld;
    parts = order.parts;
  }
  // Before Mainframes, the server room only lists the starter machine.
  // Other locked plants show the need, not a wall of greyed parts.
  if (starterOnly) parts = parts.filter((part) => part.starter);
  else if (!open) parts = [];
  if (research && open) {
    const kinds = SERVER_TABS.find((t) => t.id === serverTab)?.kinds || [];
    parts = parts.filter((part) => kinds.includes(part.kind));
  }
  // Every room lists its parts strictly by year, oldest first; parts of one
  // year keep their order (docs/game-rules.md). The bench orders its own.
  if (!bench) {
    parts = parts
      .map((part, i) => ({ part, i }))
      .sort((a, b) => (a.part.year || 0) - (b.part.year || 0) || a.i - b.i)
      .map(({ part }) => part);
  }
  const limited = research && open && /^(Power|Cooling) limited$/.test(row.limit || "");
  const showRoomTab = () => {
    setServerTab("room");
    setTimeout(() => document.querySelector("[data-server-tabs]")?.scrollIntoView({ block: "start" }), 50);
  };
  return (
    <Panel>
      <div id={facility.id} data-facility={facility.id} data-locked={open || starterOnly ? undefined : ""} className="scroll-mt-[var(--hud-h,0px)]">
        <div data-help-scope className="flex items-start gap-2">
          <div className={`h-14 w-14 shrink-0 overflow-hidden border-2 border-[var(--game-border-strong)] bg-[var(--game-bg)] ${open || starterOnly ? "" : "opacity-60"}`}>
            <img src={facility.icon} alt="" className="pixel-art h-full w-full scale-[1.4] object-contain" />
          </div>
          <div className="min-w-0 flex-1">
            <h2 className={`break-words font-pixel text-[0.6rem] leading-4 [overflow-wrap:anywhere] ${open || starterOnly ? "text-[var(--game-accent)]" : "text-[var(--game-dim)]"}`}>{facility.name}</h2>
          </div>
          <ItemHelp kind="facility" id={facility.id} state={state} name={facility.name} className="-mr-2 -mt-2.5" />
        </div>
        <p className={`mt-2 break-words font-term text-base leading-5 ${open ? "text-[var(--game-fg)]" : "text-[var(--game-muted)] opacity-60"}`}>{facility.blurb}</p>
        <p data-facility-yield className="mt-2 break-words font-term text-base leading-5 text-[var(--game-success)]">
          {bench ? `+${rate(row.perSecond)} R&D points a second` : research ? `+${rate(serverOutput(state).perSecond - serverOutput(state).bench)} R&D points a second` : money(row.perSecond) + "/s"}
          {!research && !bench && open && business > 0 ? ` · ${percent(row.share)} of the businesses` : ""}
        </p>
        {open ? (
          <>
            {bench ? (
              <p data-facility-limit className="break-words font-pixel text-[0.5rem] leading-4 text-[var(--game-accent)]">
                {row.limit}
                {/Bottleneck/.test(row.limit || "") ? <HelpTip term="bottleneck" /> : null}
              </p>
            ) : row.tier ? (
              <p data-facility-tier className="break-words font-pixel text-[0.5rem] leading-4 text-[var(--game-accent)]">
                Training the {row.tier} model
              </p>
            ) : null}
            {limited && serverTab !== "room" && (
              <button type="button" data-limit-shortcut onClick={showRoomTab} className="mt-1 min-h-12 w-full border-2 border-[var(--game-danger)] px-2 text-left font-pixel text-[0.5rem] leading-4 text-[var(--game-danger)]">
                ADD ROOM EQUIPMENT &gt;
              </button>
            )}
            <p data-facility-hint className="break-words font-term text-base leading-5 text-[var(--game-muted)]">{facilityHint(state, facility.id, business)}</p>
          </>
        ) : (
          // Not reached this run (or reset by a prestige): greyed out, with what it needs.
          <>
            {starterOnly && (
              <p data-tabulating-room className="break-words font-pixel text-[0.5rem] leading-4 text-[var(--game-accent)]">
                TABULATING ROOM OPEN: the punch-card machine works from the start. The other machines:
              </p>
            )}
            <p data-facility-limit data-facility-needs className="flex items-start gap-1 break-words font-pixel text-[0.5rem] leading-4 text-[var(--game-dim)]">
              <Lock className="mt-px h-3 w-3 shrink-0" aria-hidden="true" />
              <span className="min-w-0">LOCKED · {facilityNeed(facility.id, state)}</span>
            </p>
          </>
        )}
        {open && facility.id === "bench" && (
          <p data-bench-build className="break-words font-term text-base leading-5 text-[var(--game-muted)]">
            Board: {row.board?.name || "none"} · CPU: {row.cpu?.name || "none"} · Memory: {memSize(row.ramMb)}
            {row.cpu ? ` of the ${memSize(row.needMb)} it wants` : ""}
            {row.board ? `, ${row.sticks} of ${row.board.slots} slots used` : ""}
            {row.memSpeed ? ` · memory at ${row.memSpeed} MT/s (rated ${row.rated})` : ""}
            {row.overclock > 1 ? " · overclocked +10%" : ""}
            {row.board ? ` · Graphics: ${row.card?.name || (row.cpu?.igpu ? "on the CPU" : row.board.ownVideo ? "the computer's own" : "none")}` : ""}
            {row.board && (!row.board.builtin || row.board.builtinWatts > 0) ? ` · Power: ${Math.round(row.draw)} W of ${row.supply || 0} W` : row.board ? " · Power: the computer's own supply" : ""}
            {row.link ? ` · PCIe ${row.link}.0` : ""}
            {row.cpu && row.cpu.watts > 5 ? ` · Cooling: ${row.cooler ? `${row.cooler.name}, ${row.coolCap} W for ${Math.round(row.heat)} W` : row.board?.builtin ? "the computer's own" : "none"}` : ""}
            {row.board ? ` · Drive: ${benchDriveText(row)}` : ""}
          </p>
        )}
        {open && !research && !bench && row.gpus > 0 && (
          <p data-card-memory className="break-words font-term text-base leading-5 text-[var(--game-muted)]">
            {Math.round(row.vram)} GB on the cards
          </p>
        )}
        {open && row.board && !bench && (
          <p data-board className="break-words font-term text-base leading-5 text-[var(--game-muted)]">
            Memory: {row.board.used} of {row.board.slots} slots used on the {row.board.name}.
          </p>
        )}
        {open && bench && benchJob(state) && (
          <div data-bench-building className="mt-2">
            <StageBar job={benchJob(state)} kind="bench" title="SETTING UP THE PC" />
          </div>
        )}
        {open && bench && row.canOc && (
          <div className="mt-2">
            <GoldButton dataAttr="bench-oc" onClick={onToggleOc}>
              <span className="font-pixel text-[0.55rem]">OVERCLOCK: {state.benchOc === false ? "OFF" : row.ocOn ? "ON" : "ON (TOO HOT, AT STOCK)"}</span>
            </GoldButton>
          </div>
        )}
        {open && bench && (
          <div role="tablist" className="mt-2 flex flex-wrap gap-2">
            {BENCH_TABS.map(([id, label]) => (
              <button
                key={id}
                type="button"
                role="tab"
                aria-selected={benchTab === id}
                data-bench-tab={id}
                onClick={() => setBenchTab(id)}
                className={`min-h-12 border-2 px-3 font-pixel text-[0.5rem] ${benchTab === id ? "border-[var(--game-accent)] text-[var(--game-accent)]" : "border-[var(--game-border-strong)] text-[var(--game-muted)]"}`}
              >
                {label}
              </button>
            ))}
          </div>
        )}
        {open && bench && (
          <p data-bench-swap-rule className="mt-2 break-words font-term text-base leading-5 text-[var(--game-muted)]">
            A PC takes one of each part (memory sticks aside). Buying a new one swaps out the old: it comes off the bench and sells back at half price. The bench keeps no spares.
          </p>
        )}
        {research && open && <h3 data-machines-head className="mt-3 font-status text-lg font-bold leading-6 text-[var(--game-fg)]">MACHINES</h3>}
        {research && open && (
          <div data-server-tabs role="tablist" className="mt-2 grid scroll-mt-[var(--hud-h,0px)] grid-cols-4 gap-2">
            {SERVER_TABS.map((t) => (
              <button
                key={t.id}
                type="button"
                role="tab"
                aria-selected={serverTab === t.id}
                data-server-tab={t.id}
                onClick={() => setServerTab(t.id)}
                className={`min-h-12 min-w-0 border-2 px-1.5 font-pixel text-[0.5rem] leading-4 ${serverTab === t.id ? "border-[var(--game-accent)] text-[var(--game-accent)]" : "border-[var(--game-border-strong)] text-[var(--game-muted)]"}`}
              >
                <TabLabel text={t.label} short={t.short} />
              </button>
            ))}
          </div>
        )}
        {research && open && serverTab === "home" && (
          <div data-server-home className="mt-2 space-y-2">
            <p className="break-words font-term text-base leading-5 text-[var(--game-muted)]">
              Home PC parts (boards, CPUs, memory, cases, power supplies, sound and video) go on the PC Build Bench. Its PC makes R&amp;D points too.
            </p>
            {facilityUnlocked(state, "bench") ? (
              <Link to="/facilities/$facilityId" params={{ facilityId: "bench" }} data-server-bench-link className="flex min-h-12 items-center justify-center border-2 border-[var(--game-accent)] bg-[var(--game-accent)] px-3 font-pixel text-[0.55rem] text-black shadow-[3px_3px_0_0_#000]">
                PC BUILD BENCH &gt;
              </Link>
            ) : (
              <p aria-disabled="true" data-server-bench-locked className="flex items-start gap-1 border-2 border-[var(--game-border)] p-2 font-pixel text-[0.5rem] leading-4 text-[var(--game-dim)] opacity-60">
                <Lock className="mt-px h-3 w-3 shrink-0" aria-hidden="true" />
                <span className="min-w-0">PC BUILD BENCH · LOCKED · {facilityNeed("bench")}</span>
              </p>
            )}
          </div>
        )}
        <div className="mt-2 space-y-2">
          {open && bench && benchIncluded(row.board, benchTab) && (
            <div data-bench-included aria-disabled="true" className="border-2 border-[var(--game-border)] bg-[var(--game-bg)] p-2 opacity-60">
              <p className="font-pixel text-[0.5rem] leading-4 text-[var(--game-muted)]">INCLUDED WITH THIS BOARD</p>
              <p className="break-words font-term text-base leading-5 text-[var(--game-muted)]">{benchIncluded(row.board, benchTab)}.</p>
            </div>
          )}
          {open && bench && tabSoon && (
            <p data-bench-soon aria-disabled="true" className="border-2 border-[var(--game-border)] p-2 font-pixel text-[0.5rem] leading-4 text-[var(--game-dim)] opacity-60">
              {tabSoon}
            </p>
          )}
          {parts.map((part) => (
            <PartRow
              key={part.id}
              part={part}
              owned={counts[part.id] || 0}
              open={partPlantOpen(state, facility.id, part)}
              cash={cash}
              onBuy={() => {
                // What comes out is read before the purchase, from the bench
                // as it stands, so the toast names the part just installed and
                // the parts it replaced, with the money actually paid back.
                const out = facility.id === "bench" ? benchSwapOut(counts, part.id).out : [];
                const done = onBuy(facility.id, part.id);
                if (!done?.ok) return;
                const back = done.refund > 0 ? `, sold back at half price: ${money(done.refund)}` : "";
                if (out.length) toast(`${part.name} installed`, { description: `Out: the ${out.map((x) => (x.n > 1 ? `${x.n} x ${x.part.name}` : x.part.name)).join(", the ")}${back}.` });
                else if (done.refund > 0) toast(`${part.name} installed`, { description: `It ${done.note}${back}.` });
              }}
              facilityId={facility.id}
              state={state}
              best={next?.facilityId === facility.id && next?.partId === part.id}
              business={business}
            />
          ))}
        </div>
        {open && bench && hiddenOld > 0 && (
          <div className="mt-2">
            <GoldButton dataAttr="bench-show-all" onClick={() => setShowAll(true)}>
              <span className="font-pixel text-[0.55rem]">SHOW {hiddenOld} OLDER</span>
            </GoldButton>
          </div>
        )}
        {open && bench && hiddenLater > 0 && !tabSoon && (
          <p data-bench-later className="mt-2 break-words font-term text-base leading-5 text-[var(--game-muted)]">
            {hiddenLater} more come with later eras.
          </p>
        )}
      </div>
    </Panel>
  );
}

const SERVER_TABS = [
  { id: "machines", label: "SERVER MACHINES", short: "SERVERS", kinds: ["tabulator", "server"] },
  { id: "room", label: "ROOM EQUIPMENT", short: "ROOM", kinds: ["power", "cool", "disk", "link"] },
  { id: "upgrades", label: "SERVER UPGRADES", short: "UPGRADES", kinds: ["smem", "scpu", "saccel"] },
  { id: "home", label: "HOME PC PARTS", short: "HOME PC", kinds: [] },
];

const BENCH_TABS = [
  ["board", "BOARDS", ["board"]],
  ["cpu", "CPUS", ["cpu", "fpu"]],
  ["stick", "MEMORY", ["stick", "cache"]],
  ["video", "GRAPHICS", ["video", "bridge", "accel"]],
  ["monitor", "DISPLAYS", ["monitor"]],
  ["sound", "SOUND", ["sound"]],
  ["addin", "CARDS", ["addin"]],
  ["psu", "POWER", ["psu"]],
  ["case", "CASES", ["case"]],
  ["drive", "DRIVES", ["drive", "media"]],
  ["net", "NETWORK", ["net", "modem"]],
  ["cooler", "COOLING", ["cooler"]],
];

// After a prestige or fork the plants start empty; this buys last run's
// layout back, cheapest parts first, as far as cash allows.
function RebuildPanel({ state, onRebuild }) {
  const left = rebuildCost(state);
  if (left.parts <= 0) return null;
  const cash = state.cash || 0;
  const now = Date.now();
  const ready = rebuildReady(state, { maxCost: Math.max(0, incomePerSecond(state, now)) * REBUILD_SECONDS, businessPerSecond: businessIncomePerSecond(state, now) });
  const first = ready.cheapestCost;
  const can = first != null && cash >= first;
  const later = left.parts - ready.parts;
  const press = () => {
    const done = onRebuild();
    if (done?.bought > 0) {
      const rest = rebuildCost(state).parts;
      toast(`Rebuilt ${done.bought} part${done.bought === 1 ? "" : "s"}`, { description: `${money(done.spent)} spent.${rest > 0 ? ` ${rest} more when cash and income allow.` : " Last run's plants are back."}` });
    }
  };
  return (
    <Panel>
      <div data-rebuild data-help-scope>
        <h2 className="font-pixel text-[0.6rem] text-[var(--game-accent)]">REBUILD LAST RUN'S PLANTS</h2>
        <p className="mt-1 break-words font-term text-base leading-5 text-[var(--game-fg)]">
          {left.parts} part{left.parts === 1 ? "" : "s"} to go. {ready.parts > 0 ? `${ready.parts} ready now` : "None ready yet"}
          {later > 0 ? `; ${later} wait until each pays for itself within 15 minutes` : ""}. Mine and cluster only, cheapest first, so power and cooling come with the cards.
        </p>
        <div className="mt-2">
          <GoldButton disabled={!can} onClick={press} dataAttr="rebuild">
            <span className="font-pixel text-[0.6rem]">{can ? "REBUILD" : first != null ? `NEED ${money(first)}` : "NOT YET"}</span>
          </GoldButton>
        </div>
      </div>
    </Panel>
  );
}

export default function FacilitiesPage({ facilityId }) {
  const { state, buyFacilityPart, rebuildFacilities, toggleBenchOc, noteTutorialPage, markReadyView } = useGameState();
  const facility = FACILITIES.find((item) => item.id === facilityId);
  const business = businessIncomePerSecond(state, Date.now());
  const report = facilityReport(state, business);
  const plantsOpen = facilitiesOpen(state);
  const location = useLocation();
  const navigate = useNavigate();
  // The bench's saved PCs (the old RIGS garage) are its SAVED BUILDS tab (T3 item 27).
  const benchView = facilityId === "bench" && (location.hash || "").replace("#", "") === "saved" ? "saved" : "build";
  // The servers page shows the machine room or the storage room (#storage).
  const roomView = facilityId === "servers" && (location.hash || "").replace("#", "") === "storage" ? "storage" : "room";
  const next = plantsOpen ? nextPurchase(state, business) : null;
  const [focus, setFocus] = useState(null);
  const [rack, setRack] = useState(null);
  useEffect(() => setRack(null), [facilityId]);
  useEffect(() => {
    setRoomCovered(rack != null);
    return () => setRoomCovered(false);
  }, [rack]);
  useEffect(() => {
    if (facilityId === "servers") noteTutorialPage?.("servers");
  }, [facilityId, noteTutorialPage]);
  useEffect(() => { markReadyView?.("hq", `${facilityId}:`); }, [markReadyView, facilityId, state.techDone]);
  if (!facility) return <Navigate to={HUB_ROUTE} replace />;
  // Not reached this run (the servers' starter corner is always open).
  const roomLocked = !facilityUnlocked(state, facility.id) && facility.id !== "servers";
  const showRebuild = facilityId === "mine" || facilityId === "cluster";
  const showNext = showRebuild && plantsOpen && next;
  return (
    <ScreenShell title={facility.name} subtitle={facility.blurb} backTo={HUB_ROUTE} crumbVia="HARDWARE">
      {facilityId === "bench" && (
        <SubTabs
          tabs={[{ id: "build", label: "BUILD" }, { id: "saved", label: "SAVED BUILDS", short: "SAVED" }]}
          active={benchView}
          onPick={(id) => navigate({ to: "/facilities/$facilityId", params: { facilityId: "bench" }, hash: id === "saved" ? "saved" : "", replace: true })}
          name="bench"
        />
      )}
      {benchView === "saved" ? (
        <Embedded><RigsGarage /></Embedded>
      ) : (
      <>
      {facilityId === "servers" && (
        <SubTabs
          tabs={[{ id: "room", label: "MACHINE ROOM", short: "MACHINES" }, { id: "storage", label: "STORAGE ROOM", short: "STORAGE" }]}
          active={roomView}
          onPick={(id) => navigate({ to: "/facilities/$facilityId", params: { facilityId: "servers" }, hash: id === "storage" ? "storage" : "", replace: true })}
          name="servers-room"
        />
      )}
      <FacilityRoom facilityId={facility.id} state={state} view={roomView} lockedNeed={roomLocked ? facilityNeed(facility.id, state) : null} onRack={facility.id === "mine" && !roomLocked ? setRack : null} />
      {rack != null && facility.id === "mine" && <RackSheet state={state} index={rack} onClose={() => setRack(null)} />}
      {roomJob(state, facility.id) && (
        <div data-room-building className="status-frame p-3">
          <StageBar job={roomJob(state, facility.id)} kind="room" title={`BUILDING THE ${facility.name.toUpperCase()}`} />
          <p className="mt-1 font-term text-base leading-5 text-[#9690ac]">The crew keeps working while the app is closed. Parts can go in once it is built.</p>
        </div>
      )}
      <RoomStatus
        facilityId={facility.id}
        state={state}
        locked={roomLocked}
        onFix={(fix) => (fix.techId ? navigate({ to: "/research", hash: `tech-${fix.techId}` }) : setFocus({ ...fix, n: Date.now() }))}
        summary={facility.id === "servers" ? `+${rate(serverOutput(state).perSecond - serverOutput(state).bench)} R&D/s` : facility.id === "bench" ? `+${rate(report.bench.perSecond)} R&D/s` : `${money(report[facility.id]?.perSecond || 0)}/s`}
      />
      {facilityId === "servers" && (
        <Link to="/research" data-servers-rd className="flex min-h-12 items-center justify-between border-2 border-[var(--game-accent)] bg-[var(--game-panel)] px-3 font-pixel text-[0.55rem] text-[var(--game-accent)] shadow-[3px_3px_0_0_#000]">
          <span>R&amp;D: SPEND THESE POINTS</span>
          <span>&gt;</span>
        </Link>
      )}
      {showRebuild && plantsOpen && (
        <p className="break-words px-1 font-term text-base leading-5 text-[var(--game-muted)]">
          Both plants together pay {money(report.perSecond)}/s, {percent(report.share)} of the businesses. Short power or cooling throttles the cards. The cluster also needs enough memory for its model.
        </p>
      )}
      {showNext && (
        <p data-next-part className="break-words px-1 font-term text-base leading-5 text-[var(--game-accent)]">
          {`Best next part: ${next.name} for the ${next.facilityId === "mine" ? "mine" : "cluster"}${next.extras?.length ? `, with ${extrasText(next.extras)} to run it` : ""}, ${money(next.bundleCost || next.cost)}${next.payback ? `; pays for itself in about ${Math.max(1, Math.round(next.payback / 60))} min` : " to get it running"}.`}
        </p>
      )}
      {showRebuild && <RebuildPanel state={state} onRebuild={rebuildFacilities} />}
      <Plant facility={facility} state={state} report={report} business={business} cash={state.cash || 0} onBuy={buyFacilityPart} next={next} onToggleOc={toggleBenchOc} focus={focus} />
      </>
      )}
    </ScreenShell>
  );
}
