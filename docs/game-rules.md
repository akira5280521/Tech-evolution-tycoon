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
- Versions stay 0.0.x. Releases go out only as the Play AAB, which the owner
  builds and uploads to Play Console (Closed Testing first). Sideloading is
  retired from 0.0.36 (Dec 8, 2026): no sideload APK and no GitHub release.
  The AIs never build an APK or AAB. Signing keys and passwords are never
  shared, committed or mentioned.

## Names

- **Brand names are parodies; models may stay close to real.** A maker is a
  pun the player recognises (Rotorola, Taxes Instruments, Limb for ARM). A
  model number (Amiga 500, PowerEdge 2950) may stay. A trademarked product
  line gets a parody too (owner, Dec 8, 2026): Blare for Blaster, Rayon for
  Radeon, Raster Link for NVLink, ROC Swift for ROG Swift, WiseMouse for
  IntelliMouse. Real machine names in history stay (Titan, ASCI Red).
- No real company names on parts, makers or spec lines, and no near-copies one
  or two letters off a real brand. `tests/unit/parodyNames.test.js` checks.
- New maker names get a web check for real companies using them, and the owner
  signs off every name.
- **Pictures too.** Icons and sprites carry no real company name or near-copy
  either (the test above only reads code: "ATARI 800", "SINCLARE" and
  "OSBOURNE 1" sat in bench icons until Dec 8, 2026). Before any PR that adds
  or changes icons, run `python3 scripts/art/icon_text_check.py` (OCR, by
  hand, not in CI): fix every BLOCK line. WARN lines are real product lines
  baked into icons, queued for parody names (icon batch 3); don't add new
  ones. Real specs ("DDR4", "8 GB") may stay.
- **Homage names, real history.** Every machine, part and project keeps its
  real year, real specs and real story; only the maker's name is a homage
  (Chippewa 1 for the 1976 supercomputer). A real person in a history note
  is fine ("designed by Seymour Cray"); a real company or brand on a part
  name or spec line is not ("a 12-inch black-and-white CRT television", not
  a branded TV).

## Timeline integrity (no future spoilers)

- Hardware, research and museum items are listed strictly by their real
  year, oldest first.
- Anything from a year the player hasn't reached (`playerYear(state)` in
  `src/lib/eraYear.js`) shows only its year, "???", the museum's dark
  silhouette with a "?" and "Requires YEAR": never its name, specs,
  description or full art. A 1977 save never sees a 2009 part anywhere.
- Every hardware description starts with its year: `"YYYY: ..."`.

## Blueprint: where the game is going

The sections below are the owner's locked-in **target** design (Dec 6,
2026). Each says what is built today. Build toward the target in small,
approved steps; never present a target feature as finished.

### HQ building directory

Target, top to bottom:

- **Floor 5: Executive Suite & Contracts**: boosts, perks, client
  contracts.
- **Floor 4: Machine Room & Data Center**, with the Crypto (mine) and AI
  (cluster) wings opening late.
- **Floor 3: Workbench & Assembly**: the bench PC.
- **Floor 2: R&D Lab**: the research queue and TECH timeline.
- **Floor 1: Materials & Refining**.
- **Ground: Lobby**: the decade lobby picture.
- **B1: Archives & Museum**: progress and the Hardware Museum.
- **B2: Warehouse & Supply Vault**: stock and storage.

Built today (`src/lib/hqFloors.js`, `src/components/game/RigsHub.jsx`): the
whole directory, 5F to B2, above the decade lobby, whose painted board lists
it (slice 1, Dec 6, 2026). 5F is the Boost page with a CONTRACTS tab; 4F holds
the machine room (with its DISK STORAGE), mine and cluster; 1F is the GAME
screen's businesses plus a REFINERY tile; B2 is the material warehouse
(`/warehouse`, slice 2, Dec 7, 2026).

### Progressive single-floor expansion

Target: the building grows one floor at a time. Only the **next available
expansion** shows, behind caution tape, with a short renovation timer and
construction flavour text from its era. Floors two or more steps ahead stay
hidden.

Built today (slice 1): one NEXT AVAILABLE EXPANSION card behind caution tape
for the workbench, then the Crypto and AI wings, with the renovation bar
(`ROOM_BUILD_MS` in `src/lib/stages.js`) and decade flavour text
(`src/lib/hqFloors.js`). The other floors are present from the start.

### Evolving supply chain

Target: no resource goes dead after its era. Raw materials become refined
materials, then components, then devices and infrastructure, which feed
client contracts and museum prestige.

Built today: raw materials and the rows that make them; the refinery (ten
raw make one refined grade); refined grades and raw materials that eras and
RIGS parts are built from; the B2 warehouse, one shelf per material with its
bins (`src/lib/warehouse.js`, display only over `src/lib/empire.js`); and
historical contracts on 5F (`src/lib/contracts.js`). From the 1960s on a
contract also takes older materials (copper, glass, wood) from the warehouse
when handed in, never on accept, so failing or skipping costs nothing (slice
2, Dec 7, 2026). Next (slice 3): a components step between refined materials
and devices, with its own pacing check (design below, not built).

#### Slice 3 design: components (not built; owner signs off before code)

What the player gets: an ASSEMBLY room that turns materials into a few real
components, which later contracts ask for. Materials from every era keep a
use after their era ends.

- **Components** (real years, a source comment beside each when built):
  - vacuum tube: glass + filament + copper (1940s on);
  - germanium transistor: HP germanium + copper (1950s on);
  - printed circuit board: copper + paper, the paper-phenolic boards of the
    1950s and 60s;
  - IC die: wafers + polysilicon (1960s on).
- **How it works**: the refinery's pattern. A batch on a timer, a set number
  of inputs per component, one row per component, opening with the era that
  first made it. Timers take `now` and finish in `finishTimedWork`, so time
  away and the pacing sim handle them.
- **Where components go**: contracts from the 1960s on ask for components
  instead of some raw materials, taken on hand-in as today. A badge for the
  first of each. Era gates and RIGS parts don't use them in slice 3, so era
  pacing can't move; a later slice may, with a before and after pacing run.
- **Save**: `state.components` (`{ id: count }`) with a reader that accepts
  `undefined` and bad values; per run (cleared on prestige, like `supply`).
- **Screens**: a components shelf row on the B2 warehouse, and the ASSEMBLY
  tile on its floor card. No new bottom-bar or top-bar buttons.
- **Owner decides**:
  - which floor: 3F (Workbench & Assembly, the name fits, but the floor opens
    only with Home Computers, after tubes and transistors) or 1F (Materials
    & Refining, open from the start, beside the refinery). Recommended: 1F.
  - the component list above;
  - whether a later slice lets era gates ask for components.

### Pacing and shift-friendly design

- **Offline window (built today)**: 24 hours of time away pays, 36 hours with
  the Night Shift perk and 48 with the next (`offlineCapMs` in
  `src/lib/empire.js`), so a player can leave the game across an 8 to 16
  hour work shift and come back to a full day's progress.
- **Soft era caps (built Dec 7, 2026, Design B)**, so idle time never runs
  through several decades unattended. Time away always pays in full (cash,
  this run's earnings, investors, records). Earnings a shift away makes past
  the "Earn $X this run" gate of the next era not yet opened are held
  (`gateHold`): they don't count toward later eras' earn gates until the player
  opens that era (OPEN ERA, its set-up, or its first buy), then count in full
  at once. One absence clears at most one new era's gate; time spent playing is
  never held. `replayAway` in `src/lib/empire.js` sets it; `gateEarnings` in
  `src/lib/gameConfig.js` is what the gates count; it resets with each run.
  Welcome Back says how much was held. Pacing sim: unchanged (the first try,
  away pay at 25% past the gate, slowed casual players to Quantum by 3.5 days
  and was dropped).
- **End-of-shift briefing (built Dec 7, 2026)**: one dry line on Welcome Back
  from an hour away, by decade and length of absence (`shiftBriefing` in
  `src/lib/awayReport.js`).
- **Target: safety caps** on away time for the warehouse (full bins) and
  heat (rooms short of cooling), so nothing is lost or wrecked while away.
- Tone: dry, light tech-workplace humour; perks named for real workplace
  life (Night Shift, Night Operator).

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

The master style (owner, Dec 7, 2026; Drive: "MASTER ART STYLE RULES - Pure
32-Bit SotN Direction" and "Master Art Style Guide - Pure 32-Bit SotN
Standard"). It replaces the earlier Final Fantasy and SotN mix.

- **Pure 32-bit PlayStation look, in the spirit of Castlevania: Symphony of
  the Night** (1997): hand-placed pixels, dark gothic-industrial mood, high
  contrast. Style only: never copy or trace sprites from any game.
- **Ship standard**: finished room art has rich multi-tone shading, ordered
  dithering, bevelled edges, cast shadows, weathered textures and lived-in
  detail. Anything simpler is a placeholder and is labelled as one.
- **Figures**: 40 to 52 px tall on the 360 x 200 room canvas, 5 to 6 heads,
  grounded build, period workwear, a contact shadow. No chibi or big-head
  figures.
- **Camera**: a flat, straight-on side-scroller cross-section. Floor lines
  and beams run level; no isometric or angled rooms, so floors stack.
- **Light**: deep shadows from `#0B0D14` to `#1A2030` with cold slate-indigo,
  cut by warm amber light from real sources in the room (fireboxes, caged
  bulbs, CRT glow, soldering arcs). Falloff uses ordered (Bayer) or
  checkerboard dither only: no smooth gradients, no soft glow and no
  vignette.
- **Pixels**: 3 to 6 hue-shifted steps per material (cool violet shadows,
  warm highlights); outlines are tinted darks, not pure black; a 1 px rim
  highlight on lit metal and stone edges; no anti-aliasing blur.
- **Palette**: aged brick, sooty cinderblock, oxidised copper, tarnished
  brass, heavy steel and a dark teal dado band (`#1D3B3A`). No bright toy
  colours.
- **Pipeline**: each prop and figure is its own palette-locked sprite,
  placed onto the 360 x 200 scene by the art script, not the whole room
  drawn from rectangles.
- **Dynamic room fill** (built for B2 and 1F, Dec 7, 2026: `src/lib/hqFill.js`,
  `src/lib/hqLayers.js` from `scripts/art/hq_rooms_v5.py`; the 4F machine
  room Dec 8, 2026; the 3F bench and the 4F wings are still the target): each room is one static 360 x
  200 shell (walls, dado, windows, beams, floor, empty racks and benches)
  plus transparent prop sprites at fixed anchors inside the phone crop,
  drawn back to front and chosen by live game state:
  - B2: four fill tiers by warehouse fill (0-25, 25-50, 50-75, 75-100%),
    from empty bays with one pallet, the cat and the clipboard worker, up to
    full bays, overflow crates by the hand truck and double-stacked pallets.
  - 1F: the hopper's sand mound follows raw sand, the copper pallet shows 1
    to 3 coils, the glass rack 1 to 4 panes; the firebox is cold when idle
    and roaring, with glowing ingot moulds, while a refining batch runs.
  - 4F machine room: the look follows the newest machine installed, by its
    year (punch-card tabulators before 1951, machine-room computers to 1988,
    racks from 1989; the "room" group runs to the 2020s supercomputers, so
    the group alone can't pick it). Density by machines installed: 1, 2,
    3-7, 8+ (bench, then the mid bays with cable bundles, then every bay).
    Lamps: green while running, amber while power or cooling is short
    (clears only at 3% over the need), dark when idle.
  Prop sprites are exported at the room's 1:1 scale, palette-locked, with
  their cast shadows.
- **Phone crop**: the HQ card shows rows 76 to 167 of the 360 x 200 picture
  (`object-position: 50% 70%`); all workers, focal machines and action sit
  inside it.
- **No text, labels, logos or brands** in any art (plain barrels and drums).
  Real objects keep their period look and true proportions; sprites drawn
  from a real product name the exact model.
- **Hardware icons follow the real thing** (owner, Dec 8, 2026): every
  hardware icon is drawn from the real item of its year: its silhouette,
  layout, ports and signature parts (the 800's board with its modules
  standing in metal cases, the octal valve's eight-pin base and getter flash,
  the AGP card's gold fingers and 15-pin port). Pure 32-bit SotN style at
  128 px, dither-only shading, no baked text or logos. The script's docstring
  names the real model each icon follows.
- **Icon richness benchmark** (owner, Dec 8, 2026): the 32-bit PS1 SotN
  look, not flat 16-bit shading. Every hardware and era icon (batches 2-4
  and on) sits beside filament and glass without looking flat: about 48-64
  colours (`len(Image.open(p).getcolors(4096))`), from hand-picked 5-7 step
  ramps plus two hue-shifted in-between steps; form shading on every face,
  a specular step on metal and glass, a cold rim light and a cool bounce
  light on faces turned down, fine surface texture (grain, brushed lines),
  deep shadows and a dithered floor shadow. A single-material object earns
  its colours with a period-true second material (a card tray and its
  string, a glass header seal), never with noise. In
  `scripts/art/icon_batch1.py`, `richen()` does the shading pass and
  `cap_colours()` folds anything past 64 into the nearest kept colour.
- **Visual quality target** (owner, Dec 8, 2026): the Nov 30 Dark Hero
  board art, `museum_x570dh_art_noROG.png` (owner's mockups folder,
  `museum-detail/`), sets the depth, shading and detail every icon is held
  to from the five museum mouse and keyboard icons and batch 3b on:
  - deep multi-step value ramps: rich darks, mid-tones, crisp top-left
    specular highlights and a cool bounce light; never flat or
    low-contrast;
  - intricate, true-to-the-hardware parts (heatsink fins, capacitors,
    sockets, traces, connectors, ports, a game emblem such as ">_")
    drawn cleanly at 128 x 128, 48-64 colours, dither-only shading;
  - no letters, text or real logos (the target's own "ROC" letters are
    left out; the ">_" emblem stays).
  A copy of the target goes beside the new icons on every batch sheet.
- **Factory-integral hardware** (owner, Dec 9, 2026): a part icon shows
  the unit as it ships from the factory. Components that are factory-integral
  to that specific model are part of the unit and are drawn with it, for
  example an OEM liquid-cooling radiator and tubing loop on a graphics card
  sold that way (the Zaffre 6900 XT Noxie), or a card's own fans and shroud.
  Aftermarket coolers, loose cables, dongles, sockets and packaging stay
  out, as does any add-on the owner has not asked for (the standalone-piece
  rule). Reference images for the Noxie sit in the Drive art folder beside
  "Grok - x570dh_museum_noROG_v1".
- **Colours come from a real photo** (owner, Dec 8, 2026): before drawing
  or editing any icon, look up a real photo of that exact model first and
  take its colours from it: plastics and surface finishes, PCB shade,
  heatsink and shroud anodizing, connector accents, LED and indicator
  hues. Never guess colours from memory. The check is per item, one to
  one: the exact model and version the icon stands for (for the Vendetta
  kit, the exact Vengeance DDR4 kit, such as the LPX or the RGB Pro: its
  heatspreader fins, anodised colour, board height and DDR4 spec), never
  just the brand or the category. The script's docstring names the model
  and where the photo came from, and the batch PR lists it; anything a
  photo could not confirm is said so in the PR. This
  goes with the quality target above (128 x 128, 48-64 colours, dither
  only, top-left key light and cool bounce) and no text or real logos.
- **Camera and framing** (owner, Dec 8, 2026; boards mini-batch 1 and
  every batch after it: boards, CPUs, RAM, GPUs, cards, cases and racks,
  peripherals): no three-quarter or isometric views. Each icon is either
  a straight top-down view (motherboards, CPUs seen from above, cards
  laid flat) or a straight front elevation (front-panel systems such as
  the IMSAI and Altair 680, GPUs, RAM sticks, cases and racks,
  peripherals). About five bold landmarks per item, all inside x 18-110
  and y 18-110, because the bench list zooms icons 1.4x and shows only
  that middle area. Each icon must read at 128, at 64 px and in that crop.
  Fine sub-pixel clutter is left out. Light: warm top-left key, deep
  shadow sides, a 1 px specular rim, half-step dithered falloff, 48-64
  colours, no blur. No text or parody markings in icons, as above.
- Save at the drawn size, never enlarged (`save_small` in
  `scripts/art/shrink_icons.py`). Icons are 128 x 128 like their neighbours.
- **Shared Drive**: uploads to the "Tech evolution tycoon project" folder
  start with the contributor's name and a version (`Claude - ... v5 SotN`).
- **Status**: 0.0.36 (built from main at 56eed68) ships the v5 SotN B2, 1F
  and 4F rooms. The v4 floor art (FF6-scale figures) never shipped.
- **Icon queue** (from the Dec 8, 2026 icon audit):
  - Batch 0, done Dec 8: brand text off `b-atari800`, `r-atari410`,
    `b-zx80` and `b-osborne` (redrawn in SotN style, no text;
    `scripts/art/icon_batch0.py`), plus `scripts/art/icon_text_check.py`.
  - Batch 1, done Dec 8: the 10 GAME-row icons (punchcards, copper, tubes,
    transistors, ics, cpu, homepc, gpu, rgb, quantum) redrawn from real
    hardware (`scripts/art/icon_batch1.py`), then a richness pass to 47-64
    colours each.
  - Backlog (not scheduled): per-generation row icons following
    `src/lib/generations.js`. The Graphics Cards row keeps one 1999 AGP
    icon although its first generation is a 1990 ISA card.
  - Batch 2, done Dec 8: the 11 era icons (radios, supercomputers,
    workstations, multimedia, accel3d, laptops, phones, tablets, vr,
    chatbots, supercluster) redrawn from the real hardware of each era to
    the richness benchmark from the first pass, 49-64 colours each
    (`scripts/art/icon_batch2.py`). Phones and tablets follow the real
    slab form of 2007 and 2010 with no maker mark.
  - Cursor's parked PR #67 touches eight era icons (ai, cloud, consoles,
    dialup, mainframes, minis, phones, relay), copper and eight material
    icons; its pre-launch rebase keeps main's versions of all of them.
  - Batch 3a, done Dec 8: parody product lines in the display names (ids
    kept) and the nine icons that carried them redrawn to the benchmark
    (`scripts/art/icon_batch3.py`): every icon now reads 0 BLOCK, 0 WARN.
    `docs/closed-testing-names.md` synced (Raster, ROC Swift).
  - Batch 3b: the remaining parts, bench and museum icons (about 700, flat
    diagrams, many with spec labels) redrawn from real hardware to the
    benchmark, one category per PR (boards, CPUs, memory, graphics, sound,
    drives, power, cases, cooling, monitors, network, server parts, museum).
    Real specs ("DDR4", "8 GB") may stay as labels only where the owner
    keeps them.
    Order (owner, Dec 8): CPUs first, then boards, memory, graphics,
    sound, drives, power, cases, cooling, monitors, network, server parts,
    museum. Each PR has its own old-vs-new sheet on Drive.
    - CPUs (one PR, reviewed in three sheets): part A done Dec 8, the
      1974-1992 chips and the four coprocessors (29 icons,
      `scripts/art/icon_batch3b_cpus.py`): every chip in its real
      package (DIP40, DIP64, CERDIP, PLCC, PQFP, ceramic PGA), no text,
      48-64 colours. Part B done Dec 8 (1993-2000, 24 icons: Socket 4/5/7
      PGAs with nickel slugs or copper spreaders, the Pentium Pro, Slot 1
      and Slot A cartridges, the bare Celeron card, Socket A, PowerPC).
      Part C done Dec 8 (2001-2024, 36 icons: mPGA478, Socket A organic,
      754/939, LGA775/1366/115x/1700/1851, AM2-AM5 including the AM5
      octopus spreader and Threadripper's orange carrier). Boards next.
    - Memory and boards (owner, Dec 8): every part id gets its own real
      counterpart, checked one to one: for RAM, the exact module or kit
      for that speed and capacity (heatspreader fin profile, anodised
      finish, board height, DDR generation); for boards, the exact board
      class for that chipset tier (single-socket, value, mainstream,
      enthusiast, flagship: VRM heatsinks, chipset cover, slot counts,
      board and shroud colours). Parts that shared one picture get
      their own silhouettes. Anything a photo could not confirm is
      flagged on the sheet and in the PR.
  - Nov 30 mockups to bring in with their category batch (approved Nov 30,
    never merged; the Dark Hero museum art is also the visual quality
    target above; colours from photos of the real X570 Dark Hero; the drafts were 32x32 at about 31 colours, so each is
    redrawn at 128x128 and 48-64 colours to the Dec 7 standard):
    - Boards: `b-x570` is now "Abacus ROC Bullseye VIII Shadow Hero"
      (was "Alder X570 board"; web-checked and signed off Dec 8, "Hero"
      kept from the real line). Its siblings, signed off the same day:
      Abacus Summit Extreme (`b-zenith`), EVBA X58 Redacted (`b-x58c`),
      DFY LanFiesta nF4 (`b-lanparty`), Raster nFuse3 Ultra / nFuse4
      (`b-nf3`, `b-nf4`; "nFuse2" in the 8RDA+ spec line). Keep the Dark Hero silhouette and the
      ">_" mark where the real board has its eye logo; no "ROC" or other
      letters in the art. The name lives in the display name only.
      Reference drafts: `museum_x570dh_art_noROG.png`,
      `v-x570dh_sotn_32_noROG.png`.
    - Memory: the Vengeance kit, as "Vendetta" (owner, Dec 8, web-checked),
      on `m-ddr4c`, the top DDR4 kit. Photo reference: the Vengeance LPX
      16 GB (2 x 8 GB) DDR4-3600 C18 kit, black anodised aluminium.
    - Graphics: the 4090 (`v-4090`), the Zaffre 280X Toxin ("Toxic"
      parodied; "Venom" dropped Dec 8 after the web check found Patriot's
      Viper Venom memory) and the Zaffre 6900 XT Noxic (already a parody).
      The two Zaffre cards are new parts: Grok adds their ids, specs and
      slots first; their icons are drawn once the ids are in main.
    - Web check done Dec 8: Bullseye VIII Shadow Hero, Vendetta, Toxin
      clear (web check only, not a trademark search). References on Drive: "Grok - x570dh_museum_noROG_v1"
      (104x128) and "Grok - x570dh_icon32_noROG_v1" (32x32).
  - Batch 3c, Dec 8 (after #219): the second product-line pass in the
    display names, ids kept: Lazer Redback, Lazer DoomAdder, Orchard Wonder
    Keyboard, Logiclick MouseMarshal, Logiclick G Pro X Featherweight,
    Raster Duet (SLI) and Artix CrossFlame (CrossFire); Model M stays. The
    five museum icons and the three bridge icons that carried those names
    redrawn with no text (`scripts/art/icon_batch3c.py`).
  - Signed-off list for that pass (Dec 8): Lazer Redback,
    Lazer DoomAdder, Orchard Wonder Keyboard, Logiclick MouseMarshal,
    G Pro X Featherweight, Raster Duet, Artix CrossFlame; Model M stays.
    The five museum icons for them (kb-blackwidow, ms-deathadder, kb-magic,
    ms-mouseman, ms-superlight) are redrawn with no text in the same PR,
    following the Dec 8 mouse standard (ms-intellimouse for ball mice,
    ms-optical for optical ones).
  - Batch 4: tech and tech/placeholder icons, after checking nothing in
    `src/` uses them.
  - Then the 3F bench and 4F crypto and AI wing rooms (concepts on Drive).

### Dec 1, 2026 — icon resize

- Never use an RGBA `ImageChops.difference().getbbox()` as a pixel-exact
  check: it only sees alpha, so opaque icons always pass. Compare the full
  RGBA bytes (`native_size()` in `scripts/art/shrink_icons.py`).
- Keep icons at their native drawn size. Most are 128×128 (`c-286` was 64×64 until batch 3b, Dec 8);
  ten files that are not an exact enlargement stay 1024×1024. Never
  batch-shrink below native.
- After any batch resize, spot-check icons at phone size against the
  originals, and keep the `filament.png` 128 canary in
  `tests/unit/shrinkIcons.test.js`.

## Release notes

- Plain player-facing lines in `docs/releases/v0.0.N.md`. The Play Console
  part stays under 500 characters.
- Anything merged after the version bump that goes into the same build gets
  its line before the build. 0.0.36 was built after the v5 rooms merged, and
  its notes don't mention them.
