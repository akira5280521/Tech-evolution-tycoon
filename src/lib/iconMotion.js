// Small moving marks drawn over a GAME row's icon while that row is working.
// Display only: no game math. The icon PNGs are never changed; each mark is
// a tiny rectangle on an overlay on top of the still icon, in the icon's own
// 128 x 128 pixel grid (top-left 0,0), placed on a part that really moves.
//
// Rows not listed here (Microprocessors / Chipwright 4004 and every other
// static chip or material) get no marks and stay still.
//
// Timing follows the row's cycle: the motion repeats a whole number of times
// per cycle (`laps`), so it starts with the cycle and lands on its end.
// IconTile drives it from the shared room clock (useRoomFrame), which stops
// off-screen, while the app is hidden or a sheet covers the screen, and for
// reduced motion or Room animations off (then no marks are drawn at all).
//
// Colours are low-contrast tints of the icon's own ramps (Dec 17, 2026).
//
// 1970s rows (Dec 24, 2026): Home Computers (green CRT) and Game Consoles
// (Pong TV) move whole pixels inside the glass, which flat marks cannot do,
// so they use a vertical strip of full 128 x 128 frames instead
// (public/icons/motion/<id>-strip.png, drawn by
// scripts/art/era_1970s_icon_motion.py). IconTile blits frame `step` of the
// strip over the still icon with the same timing and pause rules.
//
// 1980s rows (Dec 25, 2026): Supercomputers (gleam down the column panels),
// Workstations (GUI arrow pointer + tower LED) and Laptops (LCD block
// cursor + base LED) use the same vertical frame strips, drawn by
// scripts/art/era_1980s_icon_motion.py.
//
// 1990s-2020s rows (Dec 25, 2026): Dial-up Web, Multimedia PCs, 3D
// Accelerators, Graphics Cards, Cloud Datacenters, Smartphones, Tablets,
// RGB Battlestations, AI Accelerators, Quantum Servers, VR Headsets,
// Chatbots, and AI Superclusters use the same vertical frame strips, drawn
// by scripts/art/era_remaining_icon_motion.py.
//
// Space world rows (Dec 26, 2026): Sounding Rockets, Satellites, Moon
// Landers, Space Shuttles, Space Stations, Reusable Boosters, Orbital Data
// Centers, Asteroid Miners, and Dyson Swarm use the same vertical frame
// strips, drawn by scripts/art/space_world_icon_motion.py. Space rows render
// through the same BusinessRow / IconTile, so the timing and fallback rules
// are unchanged.

export const ICON_GRID = 128;

const rect = (x, y, w, h, c) => ({ x, y, w, h, c });

// 0,1,..,n-1,n-2,..,1: back and forth without repeating the ends.
function pingPong(step, n) {
  const span = n * 2 - 2;
  const k = step % span;
  return k < n ? k : span - k;
}

// Jacquard Loom: the shuttle runs across the warp above the cloth, and the
// lit card in the card chain steps down one card at a time.
const LOOM_CARD_ROWS = [24, 32, 40, 48, 56, 64, 72, 80, 88, 96];
const LOOM_SHUTTLE_X = [36, 42, 48, 54, 60, 66, 72];

// Relay Computers: 6 x 6 contacts (4 x 2 px orange tops).
const RELAY_COLS = [36, 47, 58, 69, 80, 91];
const RELAY_ROWS = [32, 43, 54, 65, 76, 87];
// A fixed scramble so the ticks hop around the board, not in reading order.
const RELAY_ORDER = [7, 22, 3, 29, 14, 33, 9, 18, 26, 1, 31, 12];

// Mainframes: three tape reels (green), centres and the four spoke spots.
const REEL_CENTRES = [[34, 42], [63, 42], [93, 42]];
const REEL_SPOKE = [[0, -4], [3, -3], [4, 0], [3, 3], [0, 4], [-3, 3], [-4, 0], [-3, -3]];

// Minicomputers: the front-panel lamp rows (1 px lamps).
const MINI_LAMPS = [32, 35, 38, 41, 44, 47, 53, 59, 65, 68, 71, 74, 77, 80, 83, 89, 95];
const MINI_ROWS = [38, 44, 50];

export const ICON_MOTION = {
  loom: {
    steps: 12,
    periodMs: 1800,
    marks(step) {
      const x = LOOM_SHUTTLE_X[pingPong(step, LOOM_SHUTTLE_X.length)];
      const card = LOOM_CARD_ROWS[Math.floor(step / 2) % LOOM_CARD_ROWS.length];
      return [
        rect(x, 68, 5, 2, "rgba(232, 214, 168, 0.85)"),
        rect(90, card, 15, 6, "rgba(255, 246, 214, 0.32)"),
      ];
    },
  },
  punchcards: {
    steps: 8,
    periodMs: 1600,
    marks(step) {
      // The read line steps down the card.
      return [rect(24, 34 + step * 7, 82, 1, "rgba(255, 250, 226, 0.45)")];
    },
  },
  radios: {
    steps: 4,
    periodMs: 2000,
    marks(step) {
      // Filaments warm and cool: two steps brighter, two at rest.
      const a = [0.18, 0.34, 0.34, 0.18][step];
      return [
        rect(47, 46, 3, 9, `rgba(255, 228, 160, ${a})`),
        rect(65, 46, 3, 9, `rgba(255, 228, 160, ${a})`),
      ];
    },
  },
  relay: {
    steps: RELAY_ORDER.length,
    periodMs: 2400,
    marks(step) {
      const cell = RELAY_ORDER[step % RELAY_ORDER.length];
      const x = RELAY_COLS[cell % 6];
      const y = RELAY_ROWS[Math.floor(cell / 6)];
      return [rect(x, y, 4, 2, "rgba(255, 234, 176, 0.6)")];
    },
  },
  tubes: {
    steps: 4,
    periodMs: 2400,
    marks(step) {
      // A faint warm glow inside the glass, between the plates.
      const a = [0.06, 0.12, 0.16, 0.12][step];
      return [rect(57, 44, 15, 36, `rgba(255, 168, 92, ${a})`)];
    },
  },
  mainframes: {
    steps: REEL_SPOKE.length,
    periodMs: 1600,
    marks(step) {
      // Each reel turns: a light spot walks round its hub. The middle reel
      // runs a half turn behind, as real drives never ran in step.
      return REEL_CENTRES.map(([cx, cy], i) => {
        const [dx, dy] = REEL_SPOKE[(step + i * 3) % REEL_SPOKE.length];
        return rect(cx + dx - 1, cy + dy - 1, 2, 2, "rgba(176, 240, 176, 0.45)");
      });
    },
  },
  minis: {
    steps: 16,
    periodMs: 3200,
    marks(step) {
      // The address lamps count up in binary; a single data lamp walks the
      // second row.
      const out = [];
      for (let bit = 0; bit < 4; bit++) {
        if (step & (1 << bit)) out.push(rect(MINI_LAMPS[MINI_LAMPS.length - 1 - bit * 2], MINI_ROWS[0], 1, 1, "rgba(255, 244, 210, 0.85)"));
      }
      out.push(rect(MINI_LAMPS[step % MINI_LAMPS.length], MINI_ROWS[1], 1, 1, "rgba(255, 244, 210, 0.7)"));
      return out;
    },
  },
  homepc: {
    steps: 8,
    periodMs: 1600,
    strip: "/icons/motion/homepc-strip.png",
  },
  consoles: {
    steps: 20,
    periodMs: 3000,
    strip: "/icons/motion/consoles-strip.png",
  },
  supercomputers: {
    steps: 16,
    periodMs: 3200,
    strip: "/icons/motion/supercomputers-strip.png",
  },
  workstations: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/workstations-strip.png",
  },
  laptops: {
    steps: 8,
    periodMs: 1600,
    strip: "/icons/motion/laptops-strip.png",
  },
  dialup: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/dialup-strip.png",
  },
  multimedia: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/multimedia-strip.png",
  },
  accel3d: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/accel3d-strip.png",
  },
  gpu: {
    steps: 8,
    periodMs: 1600,
    strip: "/icons/motion/gpu-strip.png",
  },
  cloud: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/cloud-strip.png",
  },
  phones: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/phones-strip.png",
  },
  tablets: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/tablets-strip.png",
  },
  rgb: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/rgb-strip.png",
  },
  ai: {
    steps: 16,
    periodMs: 2400,
    strip: "/icons/motion/ai-strip.png",
  },
  quantum: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/quantum-strip.png",
  },
  vr: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/vr-strip.png",
  },
  chatbots: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/chatbots-strip.png",
  },
  supercluster: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/supercluster-strip.png",
  },
  rockets: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/rockets-strip.png",
  },
  satellites: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/satellites-strip.png",
  },
  landers: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/landers-strip.png",
  },
  shuttles: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/shuttles-strip.png",
  },
  stations: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/stations-strip.png",
  },
  boosters: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/boosters-strip.png",
  },
  orbitaldc: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/orbitaldc-strip.png",
  },
  asteroids: {
    steps: 12,
    periodMs: 2400,
    strip: "/icons/motion/asteroids-strip.png",
  },
  dyson: {
    steps: 16,
    periodMs: 3200,
    strip: "/icons/motion/dyson-strip.png",
  },
};

export function hasIconMotion(id) {
  return Object.prototype.hasOwnProperty.call(ICON_MOTION, id);
}

// How many times the motion repeats in one cycle: at least once, about one
// period each, so a 1 s cycle and a 60 s cycle both move at a calm pace.
export function motionLaps(spec, cycleMs) {
  if (!spec || !(cycleMs > 0)) return 1;
  return Math.max(1, Math.round(cycleMs / spec.periodMs));
}

// The step to draw at `now`, or -1 when nothing should move (row idle, no
// clock yet, or not a moving row). `loop` is true for a managed row; a
// manual run holds its last step once the cycle is done.
export function motionStep(id, { cycleStart, cycleMs, now, loop }) {
  const spec = ICON_MOTION[id];
  if (!spec || !(cycleStart > 0) || !(cycleMs > 0) || !Number.isFinite(now)) return -1;
  const elapsed = Math.max(0, now - cycleStart);
  // A cycle much shorter than one period (a fast late-game row) would make
  // the marks flicker. Those run at their own calm period instead.
  if (cycleMs * 2 < spec.periodMs) {
    return Math.floor(((elapsed % spec.periodMs) / spec.periodMs) * spec.steps) % spec.steps;
  }
  const into = loop ? elapsed % cycleMs : Math.min(elapsed, cycleMs - 1);
  const laps = motionLaps(spec, cycleMs);
  const total = spec.steps * laps;
  return Math.floor((into / cycleMs) * total) % spec.steps;
}

// The marks for a step, in icon pixels ({ x, y, w, h, c }). IconTile paints
// them on a 128 x 128 canvas laid exactly over the icon and scaled the same
// way (pixelated), so a mark lands on the icon's own pixel grid. Empty for
// an idle row or a row with no motion.
export function motionMarks(id, step) {
  const spec = ICON_MOTION[id];
  if (!spec || step < 0 || spec.strip) return [];
  return spec.marks(step);
}

// The strip for a row, or null for mark rows and still rows.
export function motionStrip(id) {
  return ICON_MOTION[id]?.strip || null;
}
