// Servers room motion (owner, Dec 18, 2026; PR 5 audit follow-up). The machine
// room and its storage tab move only while the machines run, and show 4F's
// amber shortage cue when power or cooling is short:
//   short   - plantShort() says power or cooling (not disk, RAM or the link),
//             held until every power and cooling bar reaches SHORT_CLEAR, the
//             same rule as 4F's lamps (hqFill machineLamps);
//   running - the room's compute bar is above zero, or every machine is a
//             tabulator (they need no power and always run).
// Display only: reads roomStatus() and plantShort(); changes nothing.
import { PARTS, liveCounts, plantShort, readFacilities } from "./facilities.js";
import { roomStatus } from "./roomStatus.js";
import { SHORT_CLEAR } from "./hqFill.js";

// 4F's amber lamp pixels (public/rooms/hq/v5/4f/tab-*-amber.png): the bright
// and the dim step. The one copy of these colours outside the art.
export const AMBER_ON = "#fac860";
export const AMBER_OFF = "#a05014";
// 4F's pulse: 12 frames bright, 12 dim, on the 24-frame room clock.
export const AMBER_PULSE = 24;

export function amberLit(frame) {
  const f = Number.isFinite(frame) ? Math.max(0, Math.floor(frame)) : 0;
  return f % AMBER_PULSE < AMBER_PULSE / 2;
}

const KIND = new Map(PARTS.map((p) => [p.id, p.kind]));

export function serversMotion(state, prevShort = false) {
  const status = roomStatus(state, "servers");
  const bars = status?.bars || [];
  const get = (id) => bars.find((b) => b.id === id);
  const limits = [get("power"), get("cooling")].filter((b) => b && b.need > 0);
  const gap = plantShort(state, "servers");
  const below = !!gap && (gap.kind === "power" || gap.kind === "cool");
  const clear = limits.every((b) => b.made >= b.need * SHORT_CLEAR);
  const short = below || (!!prevShort && limits.length > 0 && !clear);
  const counts = liveCounts({ ...state, facilities: readFacilities(state?.facilities) }, "servers");
  let machines = 0;
  let tabs = 0;
  for (const [id, n] of Object.entries(counts)) {
    if (!(n > 0)) continue;
    const kind = KIND.get(id);
    if (kind === "tabulator") tabs += n;
    if (kind === "tabulator" || kind === "server") machines += n;
  }
  const running = (get("compute")?.made || 0) > 0 || (machines > 0 && tabs === machines);
  return { running, short };
}

// The room frame's shortage sign (owner, Dec 19, 2026; UI polish before
// 0.0.40): the servers room (and its storage tab), the mine and the cluster
// show "NO POWER" while a POWER bar has made nothing against a need, and
// "SHORT" while power or cooling is below need, held until every power and
// cooling bar reaches SHORT_CLEAR (4F's rule). Memory, disk and the network
// link don't count. Display only: reads roomStatus().
export const ALERT_LIMITS = { servers: ["power", "cooling"], mine: ["power", "heat"], cluster: ["power", "heat"] };
export const ALERT_LABEL = { nopower: "NO POWER", short: "SHORT" };

export function roomAlert(state, facilityId, prev = null, status = null) {
  const ids = ALERT_LIMITS[facilityId];
  if (!ids) return null;
  const bars = (status || roomStatus(state, facilityId))?.bars || [];
  const limits = ids.map((id) => bars.find((b) => b.id === id)).filter((b) => b && b.need > 0);
  if (!limits.length) return null;
  const power = limits.find((b) => b.id === "power");
  if (power && !(power.made > 0)) return "nopower";
  if (limits.some((b) => b.made < b.need)) return "short";
  if (prev && !limits.every((b) => b.made >= b.need * SHORT_CLEAR)) return "short";
  return null;
}

// Cray-1 plinth panel lamps, isolated dimming (owner, Dec 20, 2026). Only the
// Cray-1's own 14 lamps change; every other machine's lights, the hanging
// lamp, its pool and the moths are untouched.
//   active   - unchanged (its own slow green/amber pattern)
//   idle     - all 14 steady at CRAY1_IDLE_DIM of their own lit colour
//   shortage - the same 4F amber pulse, dimmed to CRAY1_SHORT_DIM, so the
//              Cray-1 still echoes the room frame's SHORT pill
// Display only.
export const CRAY1_SPRITE = "/rooms/servers/sprites/cray1.png";
export const CRAY1_IDLE_DIM = 0.4;
export const CRAY1_SHORT_DIM = 0.28;

// "idle" | "short" | null (null = draw exactly as before).
export function cray1LampMode(sprite, motion) {
  if (sprite !== CRAY1_SPRITE || !motion) return null;
  if (motion.short) return "short";
  return motion.running ? null : "idle";
}

// One channel of a lamp colour taken down to `level`, rounded like the art.
export function dimChannel(v, level) {
  return Math.max(0, Math.min(255, Math.round(v * level)));
}
