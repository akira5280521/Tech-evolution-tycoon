// News ticker motion (Android WebView judder and jumps after PR #190).
// Whole device pixels per frame, constant px/s whatever the headline length,
// one-headline layers, and new headlines joining without a restart.
import { test } from "node:test";
import assert from "node:assert/strict";
import { TICKER_SPEED, nextHeadline, pixelsPerFrame, snapRefreshRate, tripFor } from "../../src/lib/tickerMotion.js";

const PHONES = [
  { dpr: 1, hz: 60 }, { dpr: 2, hz: 60 }, { dpr: 2.625, hz: 60 }, { dpr: 2.75, hz: 90 },
  { dpr: 3, hz: 120 }, { dpr: 3.5, hz: 120 }, { dpr: 2.625, hz: 90 }, { dpr: 1.5, hz: 144 },
];

test("every step is one device pixel and every frame moves a whole number of them", () => {
  for (const { dpr, hz } of PHONES) {
    const trip = tripFor({ width: 640, lane: 380, dpr, hz });
    assert.ok(Number.isInteger(trip.steps));
    // distance / steps is exactly one device pixel
    assert.ok(Math.abs((trip.distance / trip.steps) * dpr - 1) < 1e-9, `${dpr}x`);
    // a whole number of steps per frame, or one step every whole number of frames
    const stepsPerFrame = (trip.steps / trip.duration) * (1000 / hz);
    const even = stepsPerFrame >= 1 ? stepsPerFrame : 1 / stepsPerFrame;
    assert.ok(Math.abs(even - Math.round(even)) < 1e-9, `${dpr}x ${hz} Hz: ${stepsPerFrame}`);
    // starts on a device pixel, past the right edge
    assert.ok(Math.abs(trip.start * dpr - Math.round(trip.start * dpr)) < 1e-9);
    assert.ok(trip.start >= 380);
  }
});

test("speed stays near the readable target and does not depend on headline length", () => {
  for (const { dpr, hz } of PHONES) {
    const short = tripFor({ width: 200, lane: 380, dpr, hz });
    const long = tripFor({ width: 1400, lane: 380, dpr, hz });
    const speed = (t) => t.distance / (t.duration / 1000);
    assert.ok(Math.abs(speed(short) - speed(long)) < 1e-6, `${dpr}x ${hz} Hz`);
    const px = speed(short);
    assert.ok(px >= TICKER_SPEED * 0.5 && px <= TICKER_SPEED * 1.6, `${dpr}x ${hz} Hz: ${px.toFixed(1)} px/s`);
  }
});

test("the next headline launches when the previous one's tail clears the start", () => {
  const dpr = 2.625, hz = 60;
  const trip = tripFor({ width: 500, lane: 400, dpr, hz });
  const pxPerMs = trip.distance / trip.duration;
  assert.ok(Math.abs(trip.slot * pxPerMs - Math.ceil(500 * dpr) / dpr) < 1e-9);
  assert.ok(trip.slot < trip.duration);
});

test("refresh rates snap to common display rates", () => {
  assert.equal(snapRefreshRate(59.4), 60);
  assert.equal(snapRefreshRate(89.2), 90);
  assert.equal(snapRefreshRate(118.9), 120);
  assert.equal(snapRefreshRate(NaN), 60);
  assert.equal(pixelsPerFrame(1, 120), 1 / 3); // never 0: one pixel every 3 frames
  assert.equal(pixelsPerFrame(2.625, 60), 2);
});

test("new headlines go next; the rotation continues from the last one shown", () => {
  const lines = ["A", "B", "C"];
  assert.equal(nextHeadline(lines, null), "A");
  assert.equal(nextHeadline(lines, "A"), "B");
  assert.equal(nextHeadline(lines, "C"), "A");
  assert.equal(nextHeadline(["NEW", ...lines], "B", ["NEW"]), "NEW");
  // after the list changed, carry on after the last shown one by its text
  assert.equal(nextHeadline(["NEW", "A", "B", "C"], "B"), "C");
  // the last shown headline was removed: start over rather than stall
  assert.equal(nextHeadline(["A", "C"], "B"), "A");
  assert.equal(nextHeadline([], "A"), null);
});
