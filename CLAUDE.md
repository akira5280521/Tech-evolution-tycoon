# CLAUDE.md: Tech Evolution Tycoon guardrails

Read `AGENTS.md` and `docs/game-rules.md` first; everything there still
applies. The rules below are permanent and come before any task. Set by the
owner on Dec 6, 2026.

## 1. Plan-First Gate

- Never edit code in the first reply to a task.
- First inspect the code, then reply with a 3-5 bullet plan: what you found
  and the exact files you will create or edit.
- Wait for the owner to say "Go ahead". Nothing is edited, committed or
  pushed before that.
- If the work turns out to need a file that is not in the approved plan,
  stop and ask before touching it.

## 2. Strict Scope Lock

- Edit only the component or bug that was asked about, in the files of the
  approved plan. No refactors, renames or "while I'm here" changes.
- Never touch, unless the task is about them: game math and balance, CSS
  speeds and animations, save formats, other screens, the news ticker.
- During a UI-only task, these are read-only:
  - `PARTS` and every part field (ids, years, costs, ratings) in
    `src/lib/facilities.js`;
  - the shared simulation helpers in `src/lib/` (`facilities.js`,
    `roomStatus.js`, `plantValue.js`, `research.js`, `eraYear.js`,
    `machineSpecs.js`, `empire.js`).
- Part, era and research ids are save keys: never rename them. Display names
  and description text may change only when the task asks for it.

## 3. Single Source of Truth

- Room simulation math lives in `src/lib/` and nowhere else: power, cooling,
  heat, compute, memory, storage, network, shortages and what a part adds.
  - Room status bars: `roomStatus()` in `src/lib/roomStatus.js`.
  - Room stock and shortages: `plantStock()`, `plantShort()`, `liveCounts()`
    in `src/lib/facilities.js`.
  - What a part adds: `partValue()` in `src/lib/plantValue.js`.
  - Real machine figures (kW, FLOPS, bytes): `MACHINE_SPECS` in
    `src/lib/machineSpecs.js`.
- `.jsx` components only display what these return. Never sum watts,
  cooling, FLOPS or shortages inside a component, and never keep a second
  table of the same figures. If a screen needs a new figure, add a function
  in `src/lib/` with a unit test, then show it.

## 4. Historical Timeline Integrity

- Hardware, research and museum items are listed strictly by their
  historical year, oldest first. Items from the same year keep their order.
- The in-game year is `playerYear(state)` in `src/lib/eraYear.js`. Anything
  from a later year must never show its name, specs, description or
  unmasked art:
  - parts: `partLock()` / `partOpen()` in `src/lib/facilities.js`;
  - research: `researchLock()` in `src/lib/research.js`;
  - art: the museum silhouette (`silhouetteOf()` in `src/lib/silhouette.js`,
    shown with `MuseumIcon` and the `museum-sil` style).
- A future item shows only its year, "???", a silhouette with a "?", and
  "Requires YEAR".
- Every hardware description starts with its own year: `"YYYY: ..."`.
- Suggestions and "best next part" hints only ever name parts that are open
  (year reached and researched).

## 5. Official Pixel Art Standard

The Dec 5, 2026 standard in `docs/game-rules.md` and the `retro-pixel-sprites`
skill, plus a strict grid:

- Look: between SNES/PS1 Final Fantasy (FF6, Tactics) and Castlevania:
  Symphony of the Night. Style only: never copy or trace a sprite.
- 4-6 tone hue-shifted ramps per material; intentional checkerboard or
  stipple dithering between ramp steps, never flat single-colour fills.
- One top-left key light, deep shadows (down to `#0d0b1e`), crisp rim
  highlights.
- Selective outlines (sel-out) tinted to the material: deep navy, bronze or
  charcoal, lighter on the lit side. Never a uniform pure-black outline.
- Strict 1:1 pixel grid: no anti-aliasing, no smooth gradients, no soft blur
  or glow, no mixed pixel sizes.
- Shown with `image-rendering: pixelated` (`.pixel-art`).
- Grounds:
  - item and part icons sit on the game's dark ground `#0D0E20` (163 of 171
    part icons are drawn this way; keep them);
  - room sprites and layers are transparent PNG.
- Sizes:
  - item and part icons on the 128 x 128 grid of the set;
  - 16, 32 or 48 px only for small UI marks;
  - Museum pictures keep their true-scale mm-per-pixel sizing;
  - room banners stay 360 wide.
- Perspective: icons and Museum pictures straight-on front view; room props
  and rooms in JRPG 3/4 view.
- Save at native size (`save_small` in `scripts/art/shrink_icons.py`);
  `shrink_icons.py --check` must report `would shrink 0`.
- No real logos, wordmarks or brand names on any sprite.

## 6. Mandatory Verification Gate

- After every approved edit, run:
  1. `npm run lint`
  2. `npm test`
  3. `npm run android:bundle`, then the e2e specs for the screens touched
     (`npx playwright test tests/e2e/<spec> --reporter=line`); the full
     suite before a release.
- A failing test is fixed inside the task before reporting back. Never
  loosen a test to make it pass; if a test pinned the behaviour the owner
  asked to change, update it and say so in the report.
- If a merged commit breaks `main` or the owner says a change broke
  something: revert that commit right away (`git revert <sha>`), then
  investigate.
- Never build an APK or AAB, make a GitHub release, or touch signing unless
  the owner asks.

## 7. Reports

- Every reply to the owner is plain text in one fenced code block, so it can
  be copied and pasted.
- Reports give test results as numbers and list the files changed.
