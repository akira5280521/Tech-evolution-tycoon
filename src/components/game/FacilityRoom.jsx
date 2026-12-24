import { Fragment, useEffect, useRef } from "react";
import { useRoomFrame, layerStyle } from "./roomFrame";
import { StripLayer, LedLayer, MothLayer, ShadedStripLayer, useShadedSrc } from "./RoomStrip";
import { RoomAmbient, useBackdropLighting } from "./RoomAmbient";
import MineRoom from "./MineRoom";
import { LayeredRoom as HqLayeredRoom } from "./FloorArt";
import HqSeasonalOverlay from "./HqSeasonalOverlay";
import { benchCatSpotId } from "@/lib/seasonal";
import HqSpringOverlay from "./HqSpringOverlay";
import HqSummerOverlay from "./HqSummerOverlay";
import HqQ4Overlay from "./HqQ4Overlay";
import { Lock } from "lucide-react";
import { usePrefs } from "@/hooks/usePrefs";
import {
  pickPlacements,
  pickBase,
  resolveMonitorMode,
  monitorFlickerKind,
  resolveServersStage,
  roomFor,
  placeholdersFor,
  PLACEHOLDER_RACK_Z,
} from "@/lib/rooms";
import { STORAGE_ROOM, storageLayout, storageSummary, storageLoopFrames } from "@/lib/rooms/storageRoom";
import { ledsFor, ledOn, fanStrip, spriteStrip, screenStrip, LED_FRAMES, NO_BAKED_SHADOW } from "@/lib/rooms/roomAnim";
import { ROOM_FRAMES, ROOM_FRAME_MS } from "@/lib/roomClock";
import { serversMotion, roomAlert, ALERT_LABEL, AMBER_ON, AMBER_OFF } from "@/lib/roomMotion";
import { BENCH_BUILD_BOARD } from "@/lib/rooms/benchSlots";
import { boardMoving, lampFrame, nextBuildBoard, snapFrame } from "@/lib/rooms/benchBuild";

function useMonitorPref() {
  return usePrefs().monitorDisplay;
}

// A soft pixel shadow under the machines that stand on the server room floor,
// so they sit on it instead of floating (item 1).
const FLOOR_SHADOW = "/rooms/shared/floor-shadow.png";
function standsOnFloor(room, slot, variant) {
  if (room.facilityId !== "servers" || !variant.sprite || !variant.unlockId) return false;
  // Most machine sprites carry their own soft shadow; a second one on top read as a noisy
  // band under them. Only the sprites listed in NO_BAKED_SHADOW get this one.
  if (!NO_BAKED_SHADOW.has(variant.sprite)) return false;
  if (/^l-/.test(variant.unlockId)) return false;
  const bottom = variant.y + variant.h;
  return bottom >= 125 && bottom <= 192 && variant.h >= 24;
}

// A CRT's glass: a soft scan-line roll and a slow phosphor drift, baked into a
// 24-frame strip (scripts/art/room_anim.py). Nothing flashes: frames differ by
// at most a few percent of brightness. A flat panel (LCD/OLED) keeps its still.
function CrtScreen({ screen, kind, frame, reduce, room, screenKey, lighting }) {
  const strip = screenStrip(screen.sprite, kind);
  const style = { ...layerStyle(screen.x, screen.y, screen.w, screen.h, room), zIndex: 35 };
  const shadedStill = useShadedSrc(screen.sprite, lighting, screen.x, screen.y, screen.w, screen.h);
  const shadedStrip = useShadedSrc(strip, lighting, screen.x, screen.y, screen.w, screen.h);
  if (!strip) {
    return <img src={shadedStill} alt="" data-room-screen={screenKey} className="facility-room-layer pixel-art" style={style} draggable={false} />;
  }
  return <StripLayer src={shadedStrip} originalSrc={strip} frames={ROOM_FRAMES} frame={frame} reduce={reduce} data-room-screen={screenKey} data-room-crt="" style={style} />;
}

function crtGlow(screen, mode) {
  const green = mode === "green" || mode === "amber";
  return {
    x: screen.x, y: screen.y, w: screen.w, h: screen.h,
    r: green ? (mode === "amber" ? 220 : 70) : 90,
    g: green ? (mode === "amber" ? 150 : 210) : 150,
    b: green ? (mode === "amber" ? 50 : 80) : 90,
    strength: 1,
  };
}

// The hanging-lamp strip (glints and window motes); its moths are drawn by
// MothLayer on top.
const isLampMotes = (src) => !!(src && String(src).includes("lamp-motes"));

// The bench's build board (lib/rooms/benchBuild.js): a pegboard with a
// chalk silhouette per missing part, a test lamp, and a short snap when a
// part is fitted. Frame 0 of the lamp is its still; the snap shows only
// while it plays.
function BenchBoard({ view, frame, reduce, room }) {
  const B = BENCH_BUILD_BOARD;
  const now = Date.now();
  const at = ([x, y, w, h], z = B.z) => ({ ...layerStyle(x, y, w, h, room), zIndex: z });
  const lampSrc = B.lampFrames[view.lamp] > 1 ? `${B.dir}/lamp-${view.lamp}-strip.png` : `${B.dir}/lamp-${view.lamp}.png`;
  return (
    <>
      <img src={`${B.dir}/board.png`} alt="" data-build-board={view.lamp} className="facility-room-layer pixel-art" style={at(B.board)} draggable={false} />
      {view.gaps.map((k) => (
        <img key={k} src={`${B.dir}/sil-${k}.png`} alt="" data-build-gap={k} className="facility-room-layer pixel-art" style={at(B.kinds[k].sil)} draggable={false} />
      ))}
      {Object.keys(B.kinds).map((k) => {
        const f = snapFrame(view, k, now, reduce);
        return f < 0 ? null : <StripLayer key={`snap-${k}`} src={`${B.dir}/snap-${k}-strip.png`} frames={B.snapFrames} frame={f} data-build-snap={k} style={at(B.kinds[k].snap)} />;
      })}
      <StripLayer src={lampSrc} frames={B.lampFrames[view.lamp]} frame={lampFrame(view, frame, reduce)} reduce={reduce} data-build-lamp={view.lamp} data-build-testing={view.building ? "1" : "0"} style={at(B.lamp)} />
    </>
  );
}

// The servers room and its storage tab (owner, Dec 18, 2026; lib/roomMotion.js):
// they move only while the machines run; short of power or cooling, only the
// lights move, pulsing 4F's amber, and everything else holds frame 0. The
// amber hold (SHORT_CLEAR) remembers the last render's answer.
function useServersMotion(state, on) {
  const shortRef = useRef(false);
  const motion = on ? serversMotion(state, shortRef.current) : null;
  useEffect(() => {
    shortRef.current = !!motion?.short;
  });
  return motion;
}

function LayeredRoom({ room, state }) {
  const pref = useMonitorPref();
  const boardRef = useRef(null);
  const board = room.facilityId === "bench" ? nextBuildBoard(state, boardRef.current, Date.now()) : null;
  useEffect(() => {
    boardRef.current = board;
  });

  // Worked out on every render. `state` is one object the game changes in
  // place, so a memo keyed on it never refreshed: the base art swapped with
  // the era but the machines stayed as they were until the app reopened
  // (items 2 and 49).
  const drawn = [];
  const ctx = room.facilityId === "servers" ? { stage: resolveServersStage(state) } : {};
  for (const slot of [...(room.slots || [])].sort((a, b) => (a.z || 0) - (b.z || 0))) {
    for (const variant of pickPlacements(state, slot, room.facilityId, ctx)) {
      drawn.push({ slot, variant });
    }
  }

  // What moves on screen right now: the strips (cats, tab601, the PSU and case
  // fans), the CRT roll and the blinking lights. One clock for the room; it
  // stops by itself when the room is off-screen, the page is hidden or the
  // player asked for reduced motion (lib/roomClock.js).
  const benchCat = room.facilityId === "bench" ? drawn.find(({ slot }) => slot.id === "cat") : null;
  const benchCatPose = !benchCat ? null : benchCat.variant.sprite.includes("cat-start") ? "lie" : "sit";
  const onScreen = drawn.map(({ slot, variant }) => ({
    slot,
    variant,
    strip: variant.strip && variant.animation?.kind === "strip" ? { src: variant.strip, frames: variant.animation.frames || ROOM_FRAMES } : (variant.sprite && spriteStrip(variant.sprite) ? { src: spriteStrip(variant.sprite), frames: ROOM_FRAMES } : null),
    leds: variant.sprite ? ledsFor(variant.sprite, `${room.facilityId}:${variant.x},${variant.y}`) : null,
  }));
  const anyLeds = onScreen.some((o) => o.leds);
  // The lamp moths (lib/rooms/moths.js) loop over MOTH_LOOP = LED_FRAMES
  // (120) frames, so a room that shows them runs the 120-frame clock.
  // Lamp flicker and window dust (RoomAmbient) also loop over 120 frames, so a
  // room with ambient light runs the 120-frame clock too (a whole number of
  // 24-frame strip turns, so every strip stays in step).
  const anyMoths = onScreen.some((o) => isLampMotes(o.strip?.src));
  const base = pickBase(room, state);
  const lighting = useBackdropLighting(base.sprite);
  const anyAmbient = !!(lighting && (lighting.hangingLamp || lighting.deskLamp || lighting.shaft));
  const motion = useServersMotion(state, room.facilityId === "servers");
  const short = !!motion?.short;
  const anyAnim = anyLeds || anyAmbient || onScreen.some((o) => o.strip || o.variant.screenVariants) || boardMoving(board, Date.now());
  const animate = motion ? (short ? anyLeds : motion.running && anyAnim) : anyAnim;
  const { frame: clock, ref, reduce } = useRoomFrame(animate, ROOM_FRAME_MS, anyLeds || anyMoths || anyAmbient ? LED_FRAMES : ROOM_FRAMES);
  // Short: the lights pulse on the clock, the rest holds frame 0.
  const frame = short ? 0 : clock;

  // Back-row stand-ins (lib/rooms/placeholderRacks.js): owned computers with no
  // stage picture of their own stand in the back row, behind the machines that
  // do have art, each with its own v5 SotN sprite (grey rack as fallback).
  const stand = placeholdersFor(room, state);

  const glowRects = [];
  for (const { variant } of onScreen) {
    if (!variant.screenVariants) continue;
    const mode = resolveMonitorMode(pref, variant.eraDefault);
    const screen = variant.screenVariants[mode] || variant.screenVariants[variant.eraDefault] || variant.screenVariants.color;
    if (screen) glowRects.push(crtGlow(screen, mode));
  }

  return (
    <div
      ref={ref}
      data-facility-room={room.facilityId}
      data-room-running={motion ? (motion.running ? "1" : "0") : undefined}
      data-room-short={motion ? (short ? "1" : "0") : undefined}
      className="facility-room"
      style={{ aspectRatio: `${room.width} / ${room.height}` }}
    >
      <img
        src={base.sprite}
        alt=""
        className="facility-room-layer pixel-art"
        style={{ left: 0, top: 0, width: "100%", height: "100%", zIndex: 0 }}
        draggable={false}
      />
      <RoomAmbient lighting={lighting} frame={frame} reduce={reduce} glowRects={glowRects} />
      {stand.map((rack) => (
        <img
          key={`placeholder-${rack.partId}`}
          src={rack.sprite}
          alt=""
          data-room-placeholder={rack.partId}
          className="facility-room-layer pixel-art"
          style={{ ...layerStyle(rack.x, rack.y, rack.w, rack.h, room), zIndex: PLACEHOLDER_RACK_Z }}
          draggable={false}
        />
      ))}
      {onScreen.map(({ slot, variant, strip, leds }) => {
        const z = slot.z || variant.z || 1;
        const nodes = [];
        if (standsOnFloor(room, slot, variant)) {
          nodes.push(
            <img
              key={`${slot.id}-${variant.x}-${variant.y}-shadow`}
              src={FLOOR_SHADOW}
              alt=""
              data-room-shadow={slot.id}
              className="facility-room-layer pixel-art"
              style={{ ...layerStyle(variant.x - variant.w * 0.04, variant.y + variant.h - 4, variant.w * 1.08, 8, room), zIndex: z }}
              draggable={false}
            />,
          );
        }
        if (strip) {
          nodes.push(
            <ShadedStripLayer
              key={`${slot.id}-${variant.x}-${variant.y}`}
              src={strip.src}
              frames={strip.frames}
              frame={frame}
              reduce={reduce}
              lighting={lighting}
              x={variant.x}
              y={variant.y}
              w={variant.w}
              h={variant.h}
              catchLamp={isLampMotes(strip.src)}
              data-room-slot={slot.id}
              data-room-unlock={variant.unlockId || undefined}
              data-room-fan={fanStrip(variant.sprite) ? "" : undefined}
              style={{ ...layerStyle(variant.x, variant.y, variant.w, variant.h, room), zIndex: z }}
            />,
          );
          if (isLampMotes(strip.src)) {
            nodes.push(
              <MothLayer
                key={`${slot.id}-${variant.x}-${variant.y}-moths`}
                frame={frame}
                reduce={reduce}
                lighting={lighting}
                destX={variant.x}
                destY={variant.y}
                w={variant.w}
                h={variant.h}
                data-room-moths={slot.id}
                style={{ ...layerStyle(variant.x, variant.y, variant.w, variant.h, room), zIndex: z }}
              />,
            );
          }
        } else if (variant.sprite) {
          nodes.push(
            <img
              key={`${slot.id}-${variant.x}-${variant.y}`}
              src={variant.sprite}
              alt=""
              data-room-slot={slot.id}
              data-room-unlock={variant.unlockId || undefined}
              className="facility-room-layer pixel-art"
              style={{ ...layerStyle(variant.x, variant.y, variant.w, variant.h, room), zIndex: z }}
              draggable={false}
            />,
          );
        }
        if (leds) {
          nodes.push(
            <LedLayer
              key={`${slot.id}-${variant.x}-${variant.y}-leds`}
              leds={leds}
              frame={short ? clock : frame}
              amber={short}
              spriteW={variant.w}
              spriteH={variant.h}
              ledOn={ledOn}
              lighting={lighting}
              destX={variant.x}
              destY={variant.y}
              sprite={variant.sprite}
              motion={motion}
              data-room-leds={slot.id}
              style={{ ...layerStyle(variant.x, variant.y, variant.w, variant.h, room), zIndex: z }}
            />,
          );
        }
        if (variant.screenVariants) {
          const mode = resolveMonitorMode(pref, variant.eraDefault);
          const screen = variant.screenVariants[mode] || variant.screenVariants[variant.eraDefault] || variant.screenVariants.color;
          if (screen) {
            const mon = room.monitorDisplay?.monitors?.find((m) => m.unlockId === variant.unlockId);
            const kind = monitorFlickerKind(mon?.phosphorOrPanel, mode);
            nodes.push(
              <CrtScreen
                key={`${slot.id}-screen`}
                screen={screen}
                kind={kind}
                frame={frame}
                reduce={reduce}
                room={room}
                screenKey={`${variant.unlockId}+${mode}`}
                lighting={lighting}
              />,
            );
          }
        }
        return nodes;
      })}
      {board && <BenchBoard view={board} frame={frame} reduce={reduce} room={room} />}
      {/* 3F Q1 seasonal overlay: cat prop only on the cat the bench draws now. */}
      {room.facilityId === "bench" && (
        <HqSeasonalOverlay floor="3f" catSpot={benchCatSpotId(drawn.filter((d) => d.slot.id === "cat").map((d) => d.variant))} />
      )}
      {/* Spring / Easter decorations on the 3F bench: separate transparent layer over the slots. */}
      {room.facilityId === "bench" && (
        <HqSpringOverlay room="3f" catSprite={onScreen.find((o) => o.slot.id === "cat")?.variant.sprite || null} />
      )}
      {/* July HQ summer decorations on the 3F Workbench; the cat hat follows whichever bench cat is drawn. */}
      {room.facilityId === "bench" && (
        <HqSummerOverlay floor="3f" benchCat={onScreen.find((o) => o.slot.id === "cat")?.variant.sprite ?? null} />
      )}
      {/* December, October and November holiday decorations on the 3F
          Workbench: separate transparent layer over every sprite, with the
          cat's hat on whichever cat (lying starter / sitting later) shows. */}
      {room.facilityId === "bench" && (
        <>
          <HqQ4Overlay room="3f" benchPose={benchCatPose} xmasExtra />
          <HqQ4Overlay room="3f" benchPose={benchCatPose} />
        </>
      )}
    </div>
  );
}

// The STORAGE room (lib/rooms/storageRoom.js): the era backdrop plus the tape
// and disk storage the player owns, each drawn once with an "xN" chip, and a
// "+N" chip for the part types that don't fit.
export function StorageRoom({ state }) {
  const room = STORAGE_ROOM;
  const layout = storageLayout(state);
  const anim = layout.items.find((it) => it.animation)?.animation;
  const lighting = useBackdropLighting(layout.base);
  const anyAmbient = !!(lighting && (lighting.hangingLamp || lighting.deskLamp || lighting.shaft));
  // Cabinet and drive lights (roomLeds.js) blink on the same clock; the loop is LED_FRAMES
  // (a whole number of strip turns) when any are drawn. Window dust (RoomAmbient)
  // also loops over 120 frames, so the loop is LED_FRAMES when the backdrop has it.
  const ledMap = new Map(layout.items.map((it) => [it.partId, ledsFor(it.sprite, `storage:${it.x},${it.y}`)]));
  const anyLeds = [...ledMap.values()].some(Boolean);
  const motion = useServersMotion(state, true);
  const short = motion.short;
  const animate = short ? anyLeds : motion.running && (!!anim || anyAmbient || anyLeds);
  const { frame: clock, ref, reduce } = useRoomFrame(animate, short ? ROOM_FRAME_MS : anim?.durationMs || ROOM_FRAME_MS, storageLoopFrames(layout, (anyLeds ? LED_FRAMES : 0) || (anyAmbient ? LED_FRAMES : 0)) || ROOM_FRAMES);
  const frame = short ? 0 : clock;
  return (
    <div
      ref={ref}
      data-facility-room="servers"
      data-storage-room={layout.group.id}
      data-room-running={motion.running ? "1" : "0"}
      data-room-short={short ? "1" : "0"}
      role="img"
      aria-label={storageSummary(state)}
      className="facility-room"
      style={{ aspectRatio: `${room.width} / ${room.height}` }}
    >
      <img src={layout.base} alt="" className="facility-room-layer pixel-art" style={{ left: 0, top: 0, width: "100%", height: "100%", zIndex: 0 }} draggable={false} />
      <RoomAmbient lighting={lighting} frame={frame} reduce={reduce} />
      {layout.items.map((item) => {
        const spin = item.animation;
        const leds = ledMap.get(item.partId);
        const ledNode = leds ? (
          <LedLayer
            key={`${item.partId}-leds`}
            leds={leds}
            frame={short ? clock : frame}
            amber={short}
            spriteW={item.w}
            spriteH={item.h}
            ledOn={ledOn}
            lighting={lighting}
            destX={item.x}
            destY={item.y}
            data-storage-leds={item.partId}
            style={{ ...layerStyle(item.x, item.y, item.w, item.h, room), zIndex: 10 }}
          />
        ) : null;
        if (spin?.kind === "strip" && item.strip) {
          const n = spin.frames;
          return (
            <Fragment key={item.partId}>
            <ShadedStripLayer
              src={item.strip}
              frames={n}
              frame={frame}
              reduce={reduce}
              lighting={lighting}
              x={item.x}
              y={item.y}
              w={item.w}
              h={item.h}
              data-storage-item={item.partId}
              data-storage-zone={item.zone}
              data-storage-strip=""
              style={{ ...layerStyle(item.x, item.y, item.w, item.h, room), zIndex: 10 }}
            />
            {ledNode}
            </Fragment>
          );
        }
        return (
          <Fragment key={item.partId}>
            <img
              src={item.sprite}
              alt=""
              data-storage-item={item.partId}
              data-storage-zone={item.zone}
              className="facility-room-layer pixel-art"
              style={{ ...layerStyle(item.x, item.y, item.w, item.h, room), zIndex: 10 }}
              draggable={false}
            />
            {ledNode}
          </Fragment>
        );
      })}
      {layout.chips.map((chip) => (
        <span
          key={`${chip.kind}-${chip.partId || chip.zone}-${chip.bottom}`}
          data-storage-chip={chip.kind}
          data-storage-chip-part={chip.partId || undefined}
          aria-hidden="true"
          className="absolute whitespace-nowrap border-t border-[#c8c4b4] bg-[#24201e] px-[2px] font-pixel text-[0.375rem] leading-[0.5rem] text-[#f4f0dc]"
          style={{ left: `${(chip.cx / room.width) * 100}%`, top: `${(chip.bottom / room.height) * 100}%`, transform: "translate(-50%, -100%)", zIndex: 30 }}
        >
          {chip.text}
        </span>
      ))}
    </div>
  );
}

// The 4F AI WING (owner, Dec 18, 2026): the cluster's room is the v5 layered
// room "ai" (lib/hqFill.js, scripts/art/ai_wing.py), shown whole in the banner.
function ClusterRoom({ state }) {
  return (
    <div data-facility-room="cluster" className="facility-room" style={{ aspectRatio: "360 / 200" }}>
      <HqLayeredRoom floor="ai" room="ai" state={state} framed={false} className="h-full" />
    </div>
  );
}

function RoomArt({ room, state, onRack = null }) {
  if (room.facilityId === "mine") return <MineRoom state={state} onRack={onRack} />;
  if (room.facilityId === "cluster") return <ClusterRoom state={state} />;
  return <LayeredRoom room={room} state={state} />;
}

// Shortage sign on the room frame (owner, Dec 19, 2026; lib/roomMotion.js
// roomAlert): a "NO POWER" / "SHORT" pill in the top right corner and a 1 px
// amber line just inside the frame, in the amber pulse colours. The hold
// (SHORT_CLEAR) remembers the last render's answer.
function RoomAlertFrame({ facilityId, state, children }) {
  const prev = useRef(null);
  const alert = roomAlert(state, facilityId, prev.current);
  useEffect(() => {
    prev.current = alert;
  });
  return (
    <div data-room-alert-host={facilityId} data-room-alert={alert || undefined} className="relative">
      {children}
      {alert && (
        <>
          <div aria-hidden="true" data-room-alert-border className="pointer-events-none absolute inset-[2px] border" style={{ borderColor: AMBER_ON }} />
          <span
            role="status"
            data-room-alert-pill
            className="pointer-events-none absolute right-2 top-2 border-2 px-1.5 py-0.5 font-pixel text-[0.55rem] leading-3 shadow-[2px_2px_0_0_#000]"
            style={{ borderColor: AMBER_OFF, backgroundColor: "#2a1608", color: AMBER_ON }}
          >
            {ALERT_LABEL[alert]}
          </span>
        </>
      )}
    </div>
  );
}

// A room the player hasn't reached this run keeps its picture, dimmed, with a
// lock and what opens it. Only a room whose art isn't made yet says "coming
// soon" (the cluster).
export default function FacilityRoom({ facilityId, state, lockedNeed = null, view = "room", onRack = null }) {
  if (facilityId === "servers" && view === "storage") {
    return (
      <RoomAlertFrame facilityId="servers" state={state}>
        <StorageRoom state={state} />
      </RoomAlertFrame>
    );
  }
  const room = roomFor(facilityId);
  if (!room?.ready) {
    return (
      <div data-facility-room={facilityId} data-room-soon="" className="facility-room-soon">
        Room coming soon
      </div>
    );
  }
  if (lockedNeed) {
    return (
      <div data-room-locked={facilityId} className="relative">
        <div className="[filter:brightness(0.4)_saturate(0.5)]" aria-hidden="true">
          <RoomArt room={room} state={state} />
        </div>
        <div className="absolute inset-0 flex flex-col items-center justify-center gap-1 px-3 text-center">
          <Lock className="h-8 w-8 text-[var(--game-fg)]" aria-hidden="true" />
          <p data-room-locked-need className="font-pixel text-[0.55rem] leading-4 text-[var(--game-fg)] [text-shadow:1px_1px_0_#000]">LOCKED · {lockedNeed}</p>
        </div>
      </div>
    );
  }
  return (
    <RoomAlertFrame facilityId={facilityId} state={state}>
      <RoomArt room={room} state={state} onRack={onRack} />
    </RoomAlertFrame>
  );
}
