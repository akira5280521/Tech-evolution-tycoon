# Contributing to Tech Evolution Tycoon

For anyone working on the game: Claude, Cursor, Grok or a person. Read
`AGENTS.md` (the platform and its managed files) and `docs/game-rules.md`
(the game's own rules) first. Art follows `docs/art-rulebook.md`.

## Setup

```bash
npm ci                       # see AGENTS.md if the registry is behind a proxy
npm run dev                  # the game in a browser
npm run lint
npm test                     # unit tests, node:test, tests/unit/*.test.js
npm run android:bundle       # the build the e2e tests run against
git checkout -q src/routeTree.gen.ts   # generated; never commit it
npx playwright test          # e2e, tests/e2e/*.spec.js (about 50 minutes, nothing else running)
node scripts/sim/pace.js --help        # the pacing simulator
```

Work on a branch (`claude/<topic>`, `cursor/<topic>`, `fix/<topic>`) from
`origin/main`, open a pull request, and merge only when the owner says so.
Never build an APK or AAB, and never touch signing.

## Where things live

| Folder | What is in it |
| --- | --- |
| `src/routes/` | One page per file (`index.jsx` is GAME, `boost.jsx`, `tech.jsx`, `rigs.jsx` is the HQ hub, `facilities.$facilityId.jsx` the bench, servers, mine and cluster rooms, `museum.jsx`, `warehouse.jsx`, `research.jsx`, `runs.jsx`, `progress.jsx`, `board.jsx`, `badges.jsx`, `more.jsx`, `settings.jsx`, `garage.jsx`). `__root.jsx` is the document and providers. |
| `src/components/game/` | The game's screens and pieces. `chrome.jsx` is the shared screen frame (top bar, the HQ floor bar, section tabs); `GameState.jsx` hands the state to every screen. |
| `src/hooks/useGame.js` | The game loop: load and save, the tick, time away, every player action. |
| `src/lib/` | Game logic as pure functions of `state` and `now`: `empire.js` (eras, income, headlines), `gameConfig.js` (the era ladder and costs), `research.js`, `facilities.js` (parts, rooms, stages), `benchParts.js` (the PC parts catalog), `museum.js`, `history.js`, `gameSave.js`, `saveUpgrades.js`, `saveCode.js` and `saveBackups.js` (saves), `cloudSave.js` (Play Games). |
| `tests/unit/`, `tests/e2e/` | Unit tests and Playwright specs. `tests/e2e/helpers.js` seeds saves (`open(page, path, save)`). `tests/fixtures/old-saves.json` holds real saves from shipped builds. |
| `scripts/sim/` | The pacing simulator (`pace.js`, `src/lib/paceSim.js`). |
| `scripts/art/` | Pixel art scripts (the art lane only). |
| `docs/` | Rules, roadmap, release notes (`docs/releases/`), pacing reports (`docs/pacing/`), hardware notes (`docs/hardware/`). |

## Saves

- Ids (parts, eras, research) are save keys: rename display names only.
- A new save field needs a reader that accepts `undefined` and bad values,
  and a choice about prestige (`snapshotMeta` in `empire.js`).
- A change to the save's shape bumps `SAVE_VERSION` and adds an upgrade step
  in `saveUpgrades.js`. See `docs/release-notes-template.md` for the
  save-migration check every build goes through.

## Logging problems found in testing

Write down the build (More > About shows the version), the phone and its
Android System WebView version, and what you did just before. Then, by kind:

### A render stall (the screen freezes or stutters)

1. On a phone: connect it over USB, open `chrome://inspect` on a computer,
   pick the game's WebView, and record a Performance trace while it
   stutters. Note the longest task and what it was running.
2. In a browser: run the game at phone size (412 x 915) and watch long
   tasks with
   `new PerformanceObserver((l) => l.getEntries().forEach((e) => console.log(e.duration))).observe({ type: "longtask", buffered: true })`.
   Run it alone: an e2e run in the background inflates the numbers.
3. Usual causes: a state update on every tap, a CSS animation that changes
   `box-shadow` or layout every frame (animate `opacity` or `transform`
   instead), a number formatter built on every render, or a full-size image
   decoded at runtime.

### A clock change (the device clock moved forward or back)

1. Note the device time before and after, and what was running: an era
   set-up bar, a room build or part install, a refining batch, a research
   job, a lab overclock or boost.
2. Forward: the game pays the jump as time away at the away rate, up to
   the away cap. Back: running timers must not wait longer than their own
   length. The era set-up bar restarts from now (`settleEraBuildClock` in
   `gameConfig.js`); stages, lab timers and boosts are clamped the same way.
3. To reproduce in a test, seed a save whose `startedAt` is ahead of now
   (see `tests/e2e/save-safety.spec.js`).

### A save that won't import (save code or backup)

1. Copy the exact message shown. The save-code reader (`decodeSave` in
   `saveCode.js`) explains each refusal: empty, too long, not a game code, a
   typo or cut-off code, a phone that can't open compressed codes, or no save
   inside.
2. Keep the code: paste it into a text file and attach it (it holds no
   personal data beyond the company name).
3. A damaged save already on the phone is never overwritten: the game asks
   first and keeps a copy (`pc-tycoon-save-corrupt-v1`). A save from a newer
   build loads, keeps its version and extra fields, and keeps one untouched
   copy (`pc-tycoon-save-newer-v1`).
4. To reproduce: `migrateSave(JSON.parse(raw))` in `gameSave.js` returns
   `null` for anything that isn't a save object.
