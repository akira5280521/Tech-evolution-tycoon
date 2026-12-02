# Game rules for everyone working on this repo

Claude, Cursor and Grok all work here. These are the game's own rules, on top
of `AGENTS.md`. When a change would break one, stop and ask the owner.

## What the game is

- Tech-themed only. No ads, microtransactions, pay-to-win, loot boxes or
  premium currency.
- Historically accurate: real years, specs and record figures, with a source
  comment beside each new figure. One source per fact: if a figure already
  exists (FLOPS, kW and years in `src/lib/machineSpecs.js`, `eraYear.js`),
  read it instead of copying it into a second table.
- Versions stay 0.0.x. No APK, AAB or GitHub release unless the owner asks.
  Signing keys and passwords are never shared, committed or mentioned.

## Names

- **Brand names are parodies; models may stay close to real.** A maker is a
  pun the player recognises (Rotorola, Taxes Instruments, Limb for ARM). A
  model number or product line (Amiga 500, PowerEdge 2950) may stay.
- No real company names on parts, makers or spec lines, and no near-copies one
  or two letters off a real brand. `tests/unit/parodyNames.test.js` checks.
- New maker names get a web check for real companies using them, and the owner
  signs off every name.

## Interface

- The bottom bar stays at 6 buttons. No new top-bar buttons.
- Anything unfinished is greyed out and labelled "Coming soon".
- Taps stay smooth: animate with `el.animate`, not a state change per tap.
- Nothing jumps while the game runs: lines that come and go keep their room,
  ticking numbers use tabular figures, and indicators that would blink each
  cycle (FULL, short of) follow a held level. `tests/e2e/layout-jumps.spec.js`
  checks the main screens.

## Saves

- Old saves must load. Every new save field gets a reader that accepts
  `undefined` and bad values (see `readCalendar`, `readComputeRecords`), is
  loaded and saved in `src/hooks/useGame.js`, and goes through `snapshotMeta`
  in `src/lib/empire.js` only if it should survive prestige.
- Never rename part, era or research ids: they are save keys. Change display
  names only.
- Each shipped version adds real saves from its own build to
  `tests/fixtures/old-saves.json`.

## Balance

- Any change to costs, income, timers or what an era needs: run
  `node scripts/sim/pace.js` before and after, save the whole output to a
  file, and compare era times with the latest report in `docs/pacing/`.
- Game logic takes `now` as an argument; it never calls `Date.now()` itself.

## Tests

- `npm run lint`, `npm test`, then `npm run android:bundle` (the build e2e
  runs against, not `npm run build`) and `npx playwright test`.
- New logic gets a unit test; a new screen or flow gets an e2e test. E2E tests
  check the save (`saved(page)`), not a toast, which can stack or vanish.
- Run the full e2e suite with nothing else running: a second Playwright run or
  a rebuild in the middle breaks it.

## Art

- 32-bit console pixel art in the spirit of Final Fantasy and Symphony of the
  Night: hand-placed pixels, hue-shifted ramps, dark tinted outlines, one
  top-left light. Style only: never copy or trace sprites from any game.
- No real logos, wordmarks or emblems; the real object's period look and
  true proportions. Sprites drawn from a real product name the exact model.
- Save at the drawn size, never enlarged (`save_small` in
  `scripts/art/shrink_icons.py`). New icons on a 32 x 32 grid. Details in
  `docs/art/pc-build-sprites.md`.

### Dec 1, 2026 — icon resize

- Never use an RGBA `ImageChops.difference().getbbox()` as a pixel-exact
  check: it only sees alpha, so opaque icons always pass. Compare the full
  RGBA bytes (`native_size()` in `scripts/art/shrink_icons.py`).
- Keep icons at their native drawn size. Most are 128×128; `c-286` is 64×64;
  ten files that are not an exact enlargement stay 1024×1024. Never
  batch-shrink below native.
- After any batch resize, spot-check icons at phone size against the
  originals, and keep the `filament.png` 128 canary in
  `tests/unit/shrinkIcons.test.js`.

## Release notes

- Plain player-facing lines in `docs/releases/v0.0.N.md`. The Play Console
  part stays under 500 characters.
