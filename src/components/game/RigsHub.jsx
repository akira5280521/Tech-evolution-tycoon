import { useEffect } from "react";
import { Link } from "@tanstack/react-router";
import { FlaskConical, Gamepad2, Lock, Package, Trophy, Zap } from "lucide-react";
import { HUB_ITEMS, HUB_LABEL } from "@/lib/hub";
import { setViaHq } from "@/lib/hqNav";
import { cleanCompanyName, companyName } from "@/lib/company";
import { investorsFor } from "@/lib/gameConfig";
import { refiningOpen } from "@/lib/empire";
import { useGameState } from "./GameState";
import ScreenShell from "./chrome";
import { hqCardHasDot, readyDots } from "@/lib/ready";
import { ReadyDot } from "./ReadyDot";
import FloorArt from "./FloorArt";
import HqLobby, { useHqLobby } from "./HqLobby";
import StageBar from "./StageBar";
import { roomJob } from "@/lib/facilities";
import { expansionNeed, floorInfo, hqExpansions, stateFlavor, stateFloorFlavor } from "@/lib/hqFloors";

function GoButton({ id, disabled }) {
  const cls = `inline-flex min-h-12 min-w-14 shrink-0 self-center items-center justify-center border-2 px-3 font-pixel text-[0.55rem] shadow-[3px_3px_0_0_#000] ${
    disabled
      ? "cursor-not-allowed border-[var(--game-border)] bg-[var(--game-panel)] text-[var(--game-dim)]"
      : "border-[var(--game-accent)] bg-[var(--game-accent)] text-black"
  }`;
  return (
    <span aria-disabled={disabled ? "true" : undefined} data-action={`go-${id}`} className={cls}>
      GO &gt;
    </span>
  );
}

const tileBase = "relative flex min-h-14 min-w-0 flex-col items-center justify-center gap-1 border-2 p-2 text-center shadow-[3px_3px_0_0_#000]";

// One room on a floor card: a small tappable tile. Locked rooms are greyed
// with a lock and what opens them, and can't be tapped.
function RoomTile({ id, label, to, hash, locked, dot, need }) {
  if (locked) {
    return (
      <div aria-disabled="true" data-hub-room={id} data-locked="" className={`${tileBase} border-[var(--game-border)] bg-[var(--game-panel)] text-[var(--game-dim)] opacity-60`}>
        <span className="font-pixel text-[0.5rem] leading-4">??? {label}</span>
        <span className="flex items-center gap-1 font-term text-sm leading-4"><Lock className="h-3 w-3 shrink-0" aria-hidden="true" />{need || "Locked"}</span>
      </div>
    );
  }
  return (
    <Link to={to} hash={hash || undefined} data-hub-room={id} onClick={() => setViaHq(true)} className={`${tileBase} border-[var(--game-border-strong)] bg-[var(--game-bg)] text-[var(--game-fg)] hover:border-[var(--game-accent)]`}>
      <ReadyDot show={!!dot} testId={`room-${id}`} />
      <span className="font-pixel text-[0.5rem] leading-4">{label}</span>
    </Link>
  );
}

// A department: a card labelled with its floor, a heading that opens the
// department, and its rooms as tiles.
function Floor({ id, floor, title, icon: Icon, to, hash, dot, children, headAttr, art = true }) {
  return (
    <section data-hq-floor={id} className="border-2 border-[var(--game-border-strong)] bg-[var(--game-card)] p-2 shadow-[4px_4px_0_0_#000]">
      {art && <Link to={to} hash={hash} tabIndex={-1} aria-hidden="true" onClick={() => setViaHq(true)} className="mb-2 block"><FloorArt floor={id} /></Link>}
      <Link to={to} hash={hash} {...headAttr} onClick={() => setViaHq(true)} className="relative flex min-h-12 items-center gap-2 px-1">
        <span data-floor-label className="shrink-0 border-2 border-[var(--game-violet-border)] px-1 font-pixel text-[0.5rem] leading-5 text-[var(--game-violet)]">{floor}</span>
        <Icon className="h-5 w-5 shrink-0 text-[var(--game-accent)]" aria-hidden="true" />
        <span className="min-w-0 flex-1 font-pixel text-[0.6rem] leading-5 text-[var(--game-accent)]">{title} &gt;</span>
        <ReadyDot show={!!dot} testId={`floor-${id}`} />
      </Link>
      <div className="mt-2 grid grid-cols-2 gap-2 min-[480px]:grid-cols-4">{children}</div>
    </section>
  );
}

// A line of everyday life on the floor, from the company's decade
// (FLOOR_FLAVOR in src/lib/hqFloors.js). It changes only when the decade
// does, so it never moves the rows below while the game runs.
function FloorFlavor({ id, state }) {
  const line = stateFloorFlavor(state, id);
  if (!line) return null;
  return <p data-floor-flavor={id} className="mt-1 break-words px-1 font-term text-base leading-5 text-[var(--game-muted)]">{line}</p>;
}

// The building's one NEXT AVAILABLE EXPANSION (src/lib/hqFloors.js): caution
// tape and what opens it, or, while its room is being built, the renovation
// bar and a line of construction news from the company's decade.
function ExpansionCard({ exp, state }) {
  const job = roomJob(state, exp.facilityId);
  const renovating = exp.status === "renovating";
  const body = (
    <>
      <div className="caution-tape" aria-hidden="true" />
      <div className="px-1 py-2">
        <p className="font-pixel text-[0.5rem] leading-4 text-[var(--game-accent)]">NEXT AVAILABLE EXPANSION</p>
        <p data-expansion-label className="mt-1 font-pixel text-[0.55rem] leading-5 text-[var(--game-fg)]">{exp.label}</p>
        {renovating ? (
          <>
            {job ? <StageBar job={job} kind="room" title={`RENOVATING ${exp.label}`} className="mt-1" /> : <p className="mt-1 font-term text-base leading-5 text-[var(--game-muted)]">The crew is on its way.</p>}
            <p data-expansion-flavor className="mt-1 break-words font-term text-base leading-5 text-[var(--game-muted)]">{stateFlavor(state)}</p>
          </>
        ) : (
          <p data-hub-need className="mt-1 flex items-start gap-1 font-pixel text-[0.5rem] leading-4 text-[var(--game-dim)]">
            <Lock data-lock-icon className="mt-px h-3 w-3 shrink-0" aria-hidden="true" />
            <span className="min-w-0 break-words">{expansionNeed(state, exp)}</span>
          </p>
        )}
      </div>
      <div className="caution-tape" aria-hidden="true" />
    </>
  );
  const cls = "block overflow-hidden border-2 border-[var(--game-accent)] bg-[var(--game-panel)] shadow-[3px_3px_0_0_#000]";
  if (renovating) {
    return (
      <Link to="/facilities/$facilityId" params={{ facilityId: exp.facilityId }} data-hq-expansion={exp.id} data-expansion-status="renovating" data-hub-item={exp.facilityId} onClick={() => setViaHq(true)} className={cls}>
        {body}
      </Link>
    );
  }
  return (
    <div data-hq-expansion={exp.id} data-expansion-status="locked" data-hub-item={exp.facilityId} data-locked="" aria-label={`${exp.label}, next available expansion`} className={cls}>
      {body}
    </div>
  );
}

// HQ (T3 item 32): the company building, one card per department, top floor
// first (the B2-to-5F directory in src/lib/hqFloors.js). Each card lists its
// rooms; a red dot means something is ready there. Rooms that open later
// appear one at a time as the NEXT AVAILABLE EXPANSION; anything further
// ahead stays hidden.
export default function RigsHub() {
  const { state, noteTutorialPage } = useGameState();
  useEffect(() => { noteTutorialPage?.("hq"); }, [noteTutorialPage]);
  const dots = readyDots(state);
  const research = dots.research || [];
  const prestigeOpen = (state.investors || 0) > 0 || !!state.prestiged || (state.lifetime || 0) >= 1e8 || investorsFor(state.lifetime) > 0;
  const plantDot = HUB_ITEMS.some((item) => item.open(state) && hqCardHasDot(dots, item.id));
  const lobby = useHqLobby();
  const exps = hqExpansions(state);
  const exp = (id) => exps.find((e) => e.id === id);
  const plant = (id) => HUB_ITEMS.find((item) => item.id === id);
  return (
    <ScreenShell title={HUB_LABEL} subtitle={cleanCompanyName(state.companyName) ? `${companyName(state)}: your company, floor by floor.` : "Your company, floor by floor."}>
      <div data-hq-floors data-picked={lobby.picked || undefined} onClickCapture={lobby.onClickCapture} className="space-y-3">
        <Floor id="boost" floor={floorInfo("boost").floor} title={floorInfo("boost").title} icon={Zap} to="/boost" dot={(dots.boost || []).length > 0}>
          <RoomTile id="boost-now" label="NOW" to="/boost" hash="now" />
          <RoomTile id="boost-upgrades" label="UPGRADES" to="/boost" hash="upgrades" dot={(dots.boost || []).length > 0} />
          <RoomTile id="boost-bonuses" label="BONUSES" to="/boost" hash="bonuses" />
          <RoomTile id="boost-prestige" label="PRESTIGE" to="/boost" hash="prestige" locked={!prestigeOpen} need="Later" />
          <RoomTile id="boost-contracts" label="CONTRACTS" to="/boost" hash="contracts" dot={state.contract?.status === "offered"} />
        </Floor>
        <section data-hq-floor="plants" className="border-2 border-[var(--game-border-strong)] bg-[var(--game-card)] p-2 shadow-[4px_4px_0_0_#000]">
          <div className="mb-2"><FloorArt floor="plants" /></div>
          <div className="relative flex min-h-12 items-center gap-2 px-1">
            <span data-floor-label className="shrink-0 border-2 border-[var(--game-violet-border)] px-1 font-pixel text-[0.5rem] leading-5 text-[var(--game-violet)]">{floorInfo("plants").floor}</span>
            <span className="min-w-0 flex-1 font-pixel text-[0.6rem] leading-5 text-[var(--game-accent)]">{floorInfo("plants").title}</span>
            <ReadyDot show={plantDot} testId="floor-plants" />
          </div>
          <FloorFlavor id="plants" state={state} />
          <div data-hub-menu className="mt-2 grid grid-cols-1 gap-2 min-[480px]:grid-cols-2">
            <PlantCard item={plant("servers")} state={state} dots={dots} />
            {["mine", "cluster"].map((id) => {
              const e = exp(id);
              if (!e.show) return null;
              return e.status === "built" ? <PlantCard key={id} item={plant(id)} state={state} dots={dots} /> : <ExpansionCard key={id} exp={e} state={state} />;
            })}
          </div>
          {/* The machine room's disk storage (data, not materials): moved up
              from B2 when B2 became the material warehouse (Dec 7, 2026). */}
          <div className="mt-2 grid grid-cols-2 gap-2 min-[480px]:grid-cols-4">
            <RoomTile id="storage-room" label="DISK STORAGE" to="/facilities/servers" hash="storage" />
          </div>
        </section>
        {exp("bench").show && (exp("bench").status === "built" ? (
          <section data-hq-floor="bench" className="border-2 border-[var(--game-border-strong)] bg-[var(--game-card)] p-2 shadow-[4px_4px_0_0_#000]">
            <div className="relative flex min-h-12 items-center gap-2 px-1">
              <span data-floor-label className="shrink-0 border-2 border-[var(--game-violet-border)] px-1 font-pixel text-[0.5rem] leading-5 text-[var(--game-violet)]">{floorInfo("bench").floor}</span>
              <span className="min-w-0 flex-1 font-pixel text-[0.6rem] leading-5 text-[var(--game-accent)]">{floorInfo("bench").title}</span>
            </div>
            <FloorFlavor id="bench" state={state} />
            <div className="mt-2 grid grid-cols-1 gap-2">
              <PlantCard item={plant("bench")} state={state} dots={dots} />
            </div>
          </section>
        ) : (
          <ExpansionCard exp={exp("bench")} state={state} />
        ))}
        <Floor id="rd" floor={floorInfo("rd").floor} title={floorInfo("rd").title} icon={FlaskConical} to="/research" headAttr={{ "data-hub-rd": "" }} dot={research.length > 0 || (dots.tech || []).length > 0}>
          <RoomTile id="rd-queue" label="QUEUE" to="/research" hash="" />
          <RoomTile id="rd-tech" label="TECH" to="/research" hash="tech" dot={(dots.tech || []).length > 0} />
          <RoomTile id="rd-specialty" label="SPECIALTY" to="/research" hash="specialty" dot={research.some((k) => k.startsWith("specialty:"))} />
          <RoomTile id="rd-lab" label="LAB" to="/research" hash="lab" dot={research.some((k) => k.startsWith("lab:"))} />
        </Floor>
        <Floor id="game" floor={floorInfo("game").floor} title={floorInfo("game").title} icon={Gamepad2} to="/">
          <RoomTile id="game-businesses" label="BUSINESSES" to="/" />
          <RoomTile id="game-refinery" label="REFINERY" to="/warehouse" hash="refinery" locked={!refiningOpen(state)} need="Integrated Circuits" />
        </Floor>
        {/* The lobby is the ground floor (G in HQ_DIRECTORY): below 1F and
            above B1, as the building reads (tester, Dec 9, 2026). */}
        <HqLobby lobby={lobby} />
        <Floor id="progress" floor={floorInfo("progress").floor} title={floorInfo("progress").title} icon={Trophy} to="/progress">
          <RoomTile id="progress-runs" label="RUNS" to="/progress" hash="runs" />
          <RoomTile id="progress-badges" label="BADGES" to="/progress" hash="badges" />
          <RoomTile id="progress-museum" label="MUSEUM" to="/progress" hash="museum" />
          <RoomTile id="progress-stats" label="STATS" to="/progress" hash="stats" />
        </Floor>
        <Floor id="storage" floor={floorInfo("storage").floor} title={floorInfo("storage").title} icon={Package} to="/warehouse">
          <RoomTile id="warehouse-shelves" label="SHELVES" to="/warehouse" />
          <RoomTile id="warehouse-refinery" label="REFINERY" to="/warehouse" hash="refinery" locked={!refiningOpen(state)} need="Integrated Circuits" />
        </Floor>
      </div>
    </ScreenShell>
  );
}

function PlantCard({ item, state, dots }) {
  const open = item.open(state);
  const icon = item.icon ? (
    <img src={item.icon} alt="" width={40} height={40} className="pixel-art h-10 w-10 shrink-0 border-2 border-[var(--game-border-strong)] bg-[var(--game-bg)] object-contain" />
  ) : null;
  if (!open) {
    return (
      <div
        aria-disabled="true"
        aria-label={`${item.label}, locked`}
        data-hub-item={item.id}
        data-locked=""
        className="flex h-20 items-center gap-3 overflow-hidden border-2 border-[var(--game-border)] bg-[var(--game-panel)] p-2 text-[var(--game-dim)] opacity-60"
      >
        {icon}
        <div className="min-w-0 flex-1">
          <p className="truncate font-pixel text-[0.55rem] leading-5">??? <span className="text-[var(--game-dim)]">{item.label}</span></p>
          <p data-hub-need className="flex items-start gap-1 font-pixel text-[0.5rem] leading-4">
            <Lock data-lock-icon className="mt-px h-3 w-3 shrink-0" aria-hidden="true" />
            <span className="min-w-0 break-words">{item.need?.(state) || "Unlocks later in the timeline."}</span>
          </p>
        </div>
        <GoButton id={item.id} disabled />
      </div>
    );
  }
  return (
    <Link
      to={item.to}
      params={item.params}
      data-hub-item={item.id}
      onClick={() => setViaHq(true)}
      className="relative flex h-20 items-center gap-3 overflow-hidden border-2 border-[var(--game-border-strong)] bg-[var(--game-bg)] p-2 hover:border-[var(--game-accent)]"
    >
      <ReadyDot show={hqCardHasDot(dots, item.id)} testId={item.id} />
      {icon}
      <div className="min-w-0 flex-1">
        <p className="truncate font-pixel text-[0.55rem] leading-5 text-[var(--game-accent)]">{item.label} &gt;</p>
        <p data-hub-text className="truncate font-term text-base leading-5 text-[var(--game-fg)]">{item.text}</p>
      </div>
      <GoButton id={item.id} />
    </Link>
  );
}
