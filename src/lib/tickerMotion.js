// News ticker motion, kept free of the DOM so it can be unit-tested.
//
// Android WebView lessons (after PR #190):
// - One wide track (two copies of every headline, >10,000 CSS px) is one huge
//   GPU layer; slow GPUs re-raster tiles mid-scroll and text blanks or hitches.
//   Each headline is its own small layer instead.
// - Crisp pixel text moved by fractional pixels judders (0.7 px/frame rounds
//   1,1,0,1,1,0) and shimmers. Motion is in whole device pixels, a whole number
//   of them per display frame.
// - Speed is a constant px/s, never "this many seconds for the whole line",
//   so adding or removing a headline changes neither position nor speed.

export const TICKER_SPEED = 42; // CSS px per second, as before PR #190's 126 s line

// Device pixels to move per display frame, as close to the target speed as an
// even cadence allows: a whole number per frame (1, 2, 3...), or on a fast,
// low-density screen one pixel every whole number of frames (1/2, 1/3...).
// Either way every frame looks like the one before it.
export function pixelsPerFrame(dpr, hz, speed = TICKER_SPEED) {
  const raw = (speed * dpr) / hz;
  if (raw >= 0.75) return Math.max(1, Math.round(raw));
  return 1 / Math.max(1, Math.round(1 / raw));
}

// Normalise a measured frame rate to the common display rates, so a noisy
// measurement (58.7 Hz) still gives the clean 60 Hz cadence.
export function snapRefreshRate(measured) {
  const rates = [30, 48, 50, 60, 72, 90, 96, 100, 120, 144, 165];
  if (!Number.isFinite(measured) || measured <= 0) return 60;
  return rates.reduce((best, r) => (Math.abs(r - measured) < Math.abs(best - measured) ? r : best), 60);
}

// One headline's trip, from just past the right edge to fully off the left.
//   width:  the item's width in CSS px (headline plus its gap)
//   lane:   the ticker's inner width in CSS px
// Returns the start offset, the distance, the step count and the times (ms):
//   duration: whole trip
//   slot:     when the item's tail has cleared the start, so the next may go
export function tripFor({ width, lane, dpr, hz, speed = TICKER_SPEED }) {
  const perFrame = pixelsPerFrame(dpr, hz, speed);
  const devicePxPerSecond = perFrame * hz;
  const start = Math.ceil(lane * dpr) / dpr; // on a device pixel
  const steps = Math.max(1, Math.ceil((lane + width) * dpr));
  const distance = steps / dpr;
  const duration = (steps / devicePxPerSecond) * 1000;
  const slot = (Math.ceil(width * dpr) / devicePxPerSecond) * 1000;
  return { start, distance, steps, duration, slot, perFrame };
}

// Which headline goes next. `fresh` (headlines that just appeared) go first,
// then the rotation carries on after the last one shown, found by its text so
// a list that changed underneath does not restart from the top.
export function nextHeadline(lines, lastShown, fresh = []) {
  if (!lines.length) return null;
  const waiting = fresh.find((text) => lines.includes(text));
  if (waiting) return waiting;
  const at = lines.indexOf(lastShown);
  return lines[(at + 1) % lines.length];
}
