# Roadmap

Planned updates, in order. Each one is meant to ship on its own. Nothing in
"Next" or "Later" is in the game yet. Longer designs live in
[`docs/ideas.md`](ideas.md), which also keeps a Built list. When an item
ships, move it to "Done" and list the next items under "Coming soon" in the
release notes (see `docs/release-notes-template.md`).

Refreshed Dec 23, 2026 (main 5d6c338): the current closed-test build is
0.0.40 ("Test build .19", uploaded Dec 22, 2026), and releases are the Play
AAB only. Earlier refreshes: Dec 8, Dec 9 and Dec 17, 2026.

## Done

Every release up to 0.0.38, newest first. Player-facing notes for each are
in `docs/releases/`. The detailed notes kept from earlier versions of this
roadmap are in the appendix at the end.

- **0.0.38** (main 49638c8; version bump #243, merged Dec 14). Google Play
  closed testing, "Test build .19", uploaded Dec 15, 2026. **Play AAB only.**
  Bottom bar of five buttons in one row with PROGRESS in MORE and RUN ALL
  beside BUY AMOUNT (#242), the Zaffre 280X Noxic and 6900 XT Noxic cards
  (#238), real chipset codes on standalone motherboards (#236), catalog data
  batch D-1 to D-11 and v5 SotN museum icons (#239), the Graphics v5 SotN
  icons (#241), the v5 hardware icons for 687 ids (#244), the v5
  non-hardware icons (#245), the last Museum icons so no item shows
  ICON SOON (#247), the refined material and badge pictures (#249), the
  Play-only cleanup that removed the sideload updater (#235) and the UI
  cleanup with one way to HQ (#240).
- **0.0.37** (#234, Dec 10): the floor bar for jumping to HQ or any floor,
  bigger 48x48 buttons, polish and clock guards (#233), the WebView polish
  with GPU-layer glows (#232), plus the icon batches, parody product-line
  names and catalog work listed under "Merged since 0.0.36" below.
- **0.0.36** (main 56eed68; version bump #212, Dec 7). Google Play closed
  testing, uploaded and sent for review Dec 8, 2026. **Play AAB only.**
  HQ floor directory 5F to B2 with the next-expansion card (#203), the B2
  warehouse, 1F refinery, 4F disk storage and 5F contract desk (#205), the
  end-of-shift briefing and one-row BOOST tabs (#207), soft era caps,
  Design B (#208), the 4F and 3F floor lines (#211), the v5 SotN B2, 1F and
  4F rooms (#213, #214), the Loom test clock (#210) and the ideas.md tidy
  (#209).
- **0.0.35** (#196, Dec 5): the HQ lobby picture for each decade with the
  Archives on B1 (#193), the HQ BACK fix (#188), the cooling alert matching
  the heat bar (#192), a smoother Android news ticker (#194), the run
  calendar stopping at 2024 (#195).
- **0.0.34** (#191, Dec 5): the 12 findings from the 0.0.33 audit (#189),
  a smoother game screen on Android (#190). A damaged save asks before it
  is replaced, and clock changes no longer pay extra time away.
- **0.0.33** (#186, Dec 5): the Bitbark mine rig room (#182), the server
  storage room and flat Cray sprites (#181), room animations (#184, #185),
  bench art for the iMac and Power Mac 6100 (#183), the frame maker names
  Rosewon't and Alphawarm (#187).
- **0.0.32** (#162, Nov 30): away-time reminders on the phone, no layout
  jumps at FULL, correct number rollover, the Model I floppy needing the
  Expansion Interface.
- **0.0.31** and **0.0.30** (Nov 26; #152 and #151): HQ and navigation,
  R&D reorganized with TECH and a research queue, room Status panels,
  staged installs, naming the company, colorblind-safe colors, Away
  Shifts, the OPEN ERA set-up bar and rolling save backups. Earlier the
  same week: Ahead of History, the Museum RECORDS wing, product recalls
  and anniversary weeks (#120-#123).
- **0.0.29** (#118, Nov 22): Museum room badges, Today in History, R&D
  only from research machines, managers switched on or off.
- **0.0.28** (#114, Nov 21): the PC build bench, six new eras
  (Supercomputers, Workstations, Laptops, Multimedia PCs, 3D Accelerators,
  Tablets), the Hardware Museum, material bins, real shortages.
- **0.0.27** (#90, Nov 20): the mine and cluster rebalance, the away bank
  for R&D, tester tools, old-save fixtures.
- **0.0.25-0.0.26** (#83, #86, Nov 20): new pixel art and icons, "?" on
  every item, R&D pacing, six bottom-bar buttons.
- **0.0.24** (#80, Nov 19): Facilities (research servers, mine, cluster),
  the Tech timeline, one R&D currency.
- **0.0.23** (#74, Nov 19): starter goals, eight new eras filling the
  timeline gaps (Relay Computers to AI Accelerators).
- **0.0.22**: buy modes that buy what they say, round milestones, investor
  milestones, the prestige guide, the first-prestige screen, challenges
  after the first prestige.
- **0.0.19-0.0.21**: landscape fixes, Research as a main tab, materials
  used per machine, history-following world events, the new-player
  tutorial, auto-rotate, half rate while away, Play Games sign-in fix.
- **0.0.18**: own 10 of an era to open the next, the Jacquard Loom,
  one-time tips and How to Play sections.
- **0.0.17**: the guided tutorial, the Timber Camp.
- **0.0.15-0.0.16**: eras in historical order with four material rows,
  Play Games sign-in and cloud save (off until set up). The last GitHub
  release (v0.0.15) is from this period.

Earlier, as written before Dec 8, 2026:

- **0.0.9** - NEXT buy, eight boardroom dilemmas, six new mega-projects, more
  headlines, What's New / Coming Soon in the updater.
- **0.0.10** - History cards and the Museum (26 stories, two per era), and the
  Dot-com Bubble. The pop time is chosen when the stock appears and shown as a
  countdown.
- **0.0.11** - Safer updater: strict link check, private staging, package,
  version and signer checks before install.
- **0.0.12** - Save backup: export a save code, restore from one. (No
  separate release; first shipped in the 0.0.13 APK.)
- **0.0.13** - Display and polish: locked badges, upgrades, Museum rows and
  projects stay hidden until discovered; badge pictures fit their frames;
  slower news ticker that pauses when held; landscape layout (full-width era
  cards, side column stays put, COLLECT always visible); long era names,
  buy-mode labels, Boost tags and Board values fit on narrow phones and with
  large text. Checked with a layout test of every screen at 26 screen sizes,
  portrait and landscape, and text sizes 85-200%.
- **0.0.14** - Maintenance release. Needs a fresh install: export your save
  first, then import it. Gameplay unchanged.

## Now: Closed testing (pre-launch), as of Dec 17, 2026

The current closed-test build is **0.0.40 (versionCode 40)**: main 8a6f599,
uploaded to Google Play closed testing ("Closed testing - Test build .19")
on Dec 22, 2026. Google still needs at least 12 testers opted in for 14 days
in a row before an application for production. See
`docs/play-store/console-checklist.md`. Phase 1 starts when the game is
live on Google Play after all testing.

**Distribution:** Google Play only, as a Play AAB. Sideload APKs and GitHub
releases were dropped on Dec 8, 2026. The last GitHub release is v0.0.15.

### Merged since 0.0.38 (on main, not yet in a build)

- **#250** GAME stops dead at the top: the old pull-to-refresh is removed
  (Dec 16).
- **#251** Servers-room moths fly a smooth 120-frame loop (Dec 16).
- **#252** Fixes: no floor bar on Settings and How to Play, the MPU-401
  moves to SOUND, the three 1970s power supplies become museum-only with the
  R&D spent on them refunded, and bench lists run in strict year order
  (Dec 16).
- **#253** Post-0.0.38 cleanup: rooms test timeout, p2 badge lock guard,
  ICON SOON leftover, 0.0.38 old-save fixtures (Dec 16).
- **#254** Bench room: board fronts recut from the v5 icons, plus the 5
  missing ones (Dec 17).
- **#255** GAME polish: name wrapping, manager names, income rate,
  cycle-synced icon motion (Dec 17).
- **#256** HQ B2 + 1F: clean fill-tier steps and state-driven room motion
  (Dec 17).
- **#257** 3F bench: build board with missing-part silhouettes, test lamp
  and snap cue (Dec 17).
- **#258** 4F machine room motion (Claude), merged on `e975793`
  (Dec 17, 2026).
- **#260** Mega-project badges earned by finishing the project, shortage
  and recall backward-clock guard, dark rim-lit locked look, and the
  locked-rim speck fix (Dec 18).
- **#259** Cleanup: committed graphics proofs removed, 9 approved Space
  icons staged (not wired), roadmap and names doc refreshed (Dec 18).

### Next release: 0.0.39 (shipped)

Andrew decided on Dec 17, 2026 to cut **0.0.39** right after **#258**
(4F machine room motion, Claude) merged. **#258** is merged on `e975793`
(Dec 17, 2026). **#259** and **#260** merged on Dec 18, 2026 (main
`37a5e39`). 0.0.39 carries #250-#260 and is cut from main `37a5e39`
(Dec 18, 2026). The 0.0.39 bump (**#262**) merged on Dec 18, 2026.

### Merged since 0.0.39 (on main, for 0.0.40)

- **#261** G Lobby: decade motion layers (cat, floor indicator, clock,
  door light) (Dec 18).
- **#263** B1 Archives & Museum: archive boxes, decade case lamps,
  archivist at the reader (Dec 18).
- **#264** 2F R&D Lab: bench props by research done; scopes, lamp and
  scientist while research runs (Dec 18).
- **#265** 5F Executive Suite: banker's lamp and rolling ticker tied to
  boosts (Dec 18).
- **#266** Room motion audit: servers, storage and mine hold frame 0 with
  reduce motion or Room animations off; mine stops when not running
  (Dec 18).
- **#267** Servers room: idle motion stops when machines aren't running;
  4F amber pulse when short of power or cooling (Dec 18).
- **#268** 1979 8086 S-100 board and NuBus/MCA cards for the Mac II and
  the PS/2 Model 50 (Dec 18).
- **#269** v5 SotN icons for the #268 parts (Dec 18).
- **#270** 4F AI Wing: the cluster's layered room (Dec 18).
- **#271** Server/Home PC R&D gaps filled, NuBus/MCA sound & storage
  cards, legacy 1970s PSU v19 save fixture (Dec 18).
- **#272** Space Age Stage 1: run code reads the ladder through
  `ladderOf(state)` (Dec 18).
- **#273** UI polish: toasts above the tab bar, room-frame NO POWER/SHORT
  pill, ROOM STATUS contrast, stepped ticker fade, tabular figures
  (Dec 19).
- **#274** Space Age Stage 2: two worlds in the save behind the first
  fork (Dec 19).
- **#275** 2022 immersion tank prop in the 4F AI Wing (Dec 20).
- **#276** v5 SotN icons for the #271 NuBus/MCA cards (Dec 20).
- **#277** Servers room: isolated Cray-1 plinth lamp dimming (Dec 20).
- **#278**, **#279** Space Age Stage 3: Earth-only guards, world
  switching, EARTH | SPACE switch, Space rows, tip and guide (Dec 20).
- **#280** Approved Moon Rocks v5 icon staged for Space Age Stage 4
  (Dec 20).
- **#281** Space Age Stage 4: Moon Rocks, with permanent Earth boosts
  (Dec 20).
- **#282** 0.0.40 quick wins: mine riser LEDs follow SHORT, X-MP plinth
  lamp dimming, 9 v5 icons locked, b-scp200b board front (Dec 21).
- **#283** Space Age E1 fixes: badges, news era, BOOST gating, Earth
  cash, welcome-back SPACE (Dec 21).
- **#284** HQ Christmas overlay for the Lobby, 2F R&D Lab and B1, with
  the Holiday decorations setting (Dec 21).
- **#285** In-game crash reporter: crash reports kept on the device,
  copied from the crash screen or MORE > SETTINGS > ABOUT > CRASH
  REPORTS, nothing sent (Dec 21).
- **#286** Bespoke v5 SotN icons for the 7 Home PC R&D gap parts
  (Dec 21).
- **#287** Space Age E2 UI quick wins: moon chip, switch toast, waiting
  cue, 60 s grace, BOOST header, managers (Dec 21).
- **#288** Pre-0.0.40 copy polish: live HQ directory in How to Play,
  crash reporter and Space cue help, crash copy-fail wording (Dec 21).

### Next release: 0.0.40

0.0.40 carries #261 and #263-#288 and is cut from main `97ebcd3`
(Dec 21, 2026). It ships only as a Google Play AAB to closed testing,
with no sideload APK or GitHub release.

### Approved work in progress (Dec 17, 2026)

Each is its own branch and PR, and nothing merges without Andrew's OK.

- **#260 Badges, clock safety and locked look** (merged Dec 18, 2026): the pr-cable,
  pr-mainframe and pr-orbital badges become "finish that mega-project" and
  are granted on load to saves that already finished it (Andrew picked
  option A). The shortage and recall timers (`shortage.until`,
  `recall.until`) get backward-clock safety. Locked items get dark rim-lit
  silhouettes with no baked text or logos.
- **#259 Cleanup, staging and docs** (merged Dec 18, 2026): removes the committed
  `art/staging/graphics-v5-grok/proofs/` files, stages the 9 approved
  Space-tier v5 icons under `art/staging/space-v5-grok/` without wiring
  them, and refreshes this roadmap and `docs/closed-testing-names.md`.
- **After 0.0.39: hardware gaps** (approved Dec 17, 2026; merged in
  **#268** and **#271**, Dec 18, 2026): a 1979-era 8086 S-100 CPU board, so the 1978 Chipwright 8086 does not
  wait until 1982 for a board, and NuBus and MCA cards for the Mac II and
  the PS/2 Model 50.

### Backward-clock timer safety

- **Guarded on main:** research, upgrade, project and refine jobs
  (`jobDone` in `src/lib/empire.js`, about line 1376), the era set-up
  bar (`settleEraBuildClock`), stage timers (`settleStageClock`), the lab
  timers (`settleLabClock`) and boosts (`rewindBoostClock`).
- **Fixed in #260:** the shortage and recall timers (`shortage.until` and
  `recall.until`, `src/lib/empire.js` about lines 305 and 313). Fixed in
  #260 (merged Dec 18, 2026).
- **Deferred:** offline project speed (project timers advance by the
  full elapsed time while away, with no away rate, `research.js`
  `progressMs` line) and the two different away caps
  (up to 48h+ on load and hide/show, 24h on a visible stall or clock jump).

### Space Age: built for 0.0.40

The 9 Space-tier v5 icons are approved as-is (Dec 17, 2026) and staged in
`art/staging/space-v5-grok/`. Wiring them into `public/icons/space/`
waited on Space Age Stage 3. Space Age Stages 1-4 are now merged (#272,
#274, #278, #279, #281), including the EARTH | SPACE switch and Moon
Rocks, with the E1 and E2 follow-ups (#283, #287).

### Earlier queued work (after 0.0.36), status on Dec 17, 2026

- **PR 1: Safety & Save Fixes (#217, merged Dec 9).** An era set-up bar saved with
  the clock ahead restarts from now, so OPEN ERA can't lock. A save from a
  newer build keeps its version and unknown fields. The Welcome Back R&D
  line shows the R&D servers banked while away. Adds old-save fixtures for
  v12-v16, v18 and v19, and records the save and clock invariants and a
  roadmap check in `docs/pacing/log.md`. Andrew chose (Dec 8) to keep the
  newer-save behavior as built: load and keep playing.
- **PR 2: servers-on pace-sim mode (#220, merged Dec 9).** The pacing bot in `src/lib/paceSim.js`
  stopped at its six starter research machines and only followed era-gate
  chains, so it never bought the real server machines. PR 2 adds a
  purchasing loop behind a flag. Buying servers will shift the pace
  baselines, so it needs Andrew's pace call.

### Merged since 0.0.36 (shipped in 0.0.37 or 0.0.38)

- **Icon art:** batches 0, 1, 2 and 3 with parody product-line names
  (#215, #216, #218, #219, #221), the top-down CPU batches 3b and the
  Master Art Rulebook (#223, #228), the 2009-2017 boards (#225, #227).
- **Catalog:** the RAM and chipset pass, 11 sticks, LGA1200, Socket 370,
  gap boards and 68k workstations (#224); duplicate display names, the
  EPYC spelling check and the WiseMouse Optical year (#222); the
  real-world counterparts of 26 items recorded in
  `docs/hardware/real-counterparts-2026-12-09.md` (#230).
- **Fixes:** the Dec 1977 findings (#226).
- **Safety and save fixes (#217)** and the **servers-on pace-sim mode
  (#220)**, rebased onto main and merged Dec 9.
- **WebView polish:** the prestige and hint glows run on their own GPU
  layer instead of repainting every frame; the HIDE and dice buttons are
  48 px wide (#232).
- **Roadmap:** the parked Play Games Services items (#231, below).

### Open pull requests

Checked Dec 17, 2026:

- **#258** 4F machine room motion (Claude), merged on `e975793` (Dec 17, 2026).
- **#229** Icon batch D was closed without merging: the 17 ICON_QUEUE parts
  got their v5 SotN art in the v5 hardware wiring (PR #244, Dec 13, 2026).
- **#67** was closed Dec 9: main already has the 11 live Play Games
  achievement ids; any new achievements are built fresh on main in the
  Play Games Services pass below.

### Closed-testing items still open

Checked against `src/` on main 968e3b8 (Dec 17):

- **Play Games sign-in and cloud save:** the Play Console steps in
  `docs/play-games.md`.
- **Play Games achievements:** built fresh in the Play Games Services pass (parked below; #67 closed).
- **Parody company names:** the parody name-check tests are on main, and
  near-copy maker names were swapped in 0.0.33 (#187). The approval list
  is `docs/closed-testing-names.md` (synced to 0.0.38 on Dec 17); check it
  before calling this done.
- **Bug and balance fixes from testers:** ongoing.
- **Hold Buy to preview "+$X per second":** not found in `src/`.
- **12 testers for 14 days,** then the production application.

Done since the old list: colorblind colors and naming the company
(0.0.30), the RESEARCH DONE notification switch, starter goals (0.0.23),
the first-prestige screen and abandoning a challenge (0.0.22), lab
projects, and the eras that fill the timeline gaps (0.0.23, 0.0.28).
## Parked: Play Games Services (after the hardware art bundle)

Two Play Console Inbox items for Tech Evolution Tycoon (owner, Dec 9, 2026).
Parked until the hardware item art bundle is finalized; docs only for now.

1. **Play Games Services v1 shutdown (May 31, 2027).** Move anything still
   on the PGS v1 APIs to PGS v2 before the deadline. State of main
   (Dec 9): the Android wrapper already uses the v2 SDK
   (`play-services-games-v2` 22.1.0 in `android/variables.gradle`,
   `PlayGamesSdk.initialize` in `TycoonApp.java`, `GamesSignInClient`
   `isAuthenticated()` / `signIn()` in `PlayGamesPlugin.java`, the
   `games.APP_ID` meta-data in the manifest), and no v1 sign-in classes
   (`GoogleSignIn`, `Games.getXClient(account)`) were found. To do: confirm
   in Play Console which call or setting the Inbox item points at (the
   cloud-save calls in `PlayGamesPlugin.java` included), and fix whatever
   it names.
2. **Finish Play Games Services setup for 0-click sign-in.** In Play
   Console: the PGS project linked to the app, the Android credential for
   the Play-signed app, the achievements (see `docs/play-games.md` and
   `docs/play-games-achievements.md`), testers, then publish the PGS
   configuration. In the wrapper: v2 signs players in automatically at
   launch once that is live; check that the game reads `status()` on start
   (`src/lib/cloudSave.js`) and only shows the SIGN IN button when that
   fails. Branch `cursor/play-games-checking-171a` did not start this:
   it fixed the account panel stuck on "Checking" (the Capacitor plugin
   proxy returned through a promise), and that fix is already on main
   through `claude/play-games-checking`. That branch can be deleted.

## How the order was chosen

1. **Closed testing first**, while the Play launch is under way (see Now):
   real icons, parody names, tester fixes, sound and settings, investor
   milestones, Play Games, starter goals, Research lab projects and the rest
   of the tab tidy-up, the early history events, chip generations and the
   era arrival screen, and the missing eras (relay computers, mainframes,
   minicomputers, game consoles, the web, cloud and datacenters,
   smartphones, AI accelerators). Chip generations and those new eras are
   paced in closed testing, on the 0.0.22 numbers, so live saves aren't
   re-paced after launch. Investor milestones go out before launch for the
   same reason.
2. **After launch, Phase 1.** Generations on more rows (item 1), then history
   events step 2 with headlines, pioneers and trivia (item 2). Chip
   generations and the era arrival screen moved to closed testing.
3. **Then history on what's already there:** a look and sound for each era
   (item 3) and Focus era (item 4). The missing eras moved to closed testing
   so that pacing change happens once, before launch. Saves store rows by era
   id since 0.0.15, so new eras are safe to add there.
4. **Then the Workbench and parts** (items 5-13), in the order the parts
   appeared in history, as far as their links allow.
5. **Long-term systems last** (items 14-24), once there is enough content to
   collect and replay.

Each numbered item is roughly one release. Items marked "small" can be
folded into a neighbouring release.

## Next: phase 1, after launch

Starts when the game is live on Google Play after all testing. First
post-launch content. [Design](ideas.md#more-row-generations).

1. **Generations on more rows**, using the same system. Parody company
   names, real model numbers and specs. In year order inside each row:
   - **Mainframes** (the row opens in closed testing, c. 1951): UNIVAC I
     (1951), the mid-1950s machines, CDC 6600 (delivered September 1964),
     System/360 (announced 7 April 1964, first delivered April 1965),
     Cray-1 (delivered 4 March 1976). The 6600 and System/360 share 1964;
     the 6600 was delivered first, so it comes first. The Cray-1 is the
     later supercomputer generation on this same row.
   - **Home Computers:** the Altair 8800 kit (1975) first, then the 8-bit
     micro (1977), office PC (1981), graphical desktop (1984) and laptop
     (late 1980s). Once generations are on, one owned shows the 1975 kit.
   - **Smartphones:** Motorola DynaTAC brick phone (1983), then 1990s
     feature and flip phones, then the 2007 smartphone, then the 4G
     phablet (early 2010s), wearables (fitness trackers and smartwatches,
     c. 2015) and the foldable (2019). The 2015 wearables come before the
     2019 foldable. The closed-testing row is the 2007 phone; with generations
     on, the row starts as the 1983 brick and reaches that phone later.
     The 1990s feature phones come before the 2007 phone.
   - **RGB Battlestations** (era c. 2015): glass-panel RGB tower
     (mid-2010s), custom liquid loop, compact small-form-factor build
     (2020s). The LAN-party tower predates this era's 2015 date, so it
     belongs to the history events instead.
   [Design](ideas.md#more-row-generations).

**Status (Dec 8, 2026):** seven historical contracts are in the game
(`docs/ideas.md`, Built list). Moon program guidance is still an idea.

2. **History events, step 2, with headlines, pioneers and trivia.** The
   rest of the history events, each tied to its eras and in the order they
   happened: Ethernet (the 1973 experimental network, then the 1980
   standard), TCP/IP flag day (1 January 1983), the 1983 video game crash,
   floppies to CDs (early-mid 1990s), Wi-Fi (802.11 in 1997, 802.11b in
   1999) and home broadband, LAN parties (late 1990s-2000s), the
   bad-capacitor years (about 2000-2007), the hard-drive shortage (2011
   floods), the memory price spike (2017-2018), GPU mining rushes
   (2017-2018 and 2021) and the 2021 chip shortage; plus contracts for the
   later eras ("Moon program: 150 Integrated Circuits", 1960s). One event
   at a time, fixed effects shown up front. Text-only extras in the same
   release: more headlines per era (the ticker already follows the era
   being built, since 0.0.17), pioneer notes on history cards (Ada
   Lovelace, Grace Hopper and others), kept factual, with managers staying
   fictional job titles, and "Which came first?" trivia as an occasional
   dilemma paying a bonus for a right answer.
   [Design](ideas.md#hardware-history-events).

## Next: phase 2, history on what's already there

3. **A look and sound for each era.** Unlockable screen themes (green
   phosphor terminal, beige desktop, CRT, neon RGB) and era sounds. Music
   follows the furthest era for now (PC speaker beeps, early FM synth,
   wavetable/MIDI, CD audio, modern mix); the Workbench sound card takes
   over later (item 11). Sound pause and separate volume sliders are in
   closed testing, not here. Original sounds only; no real logos or startup sounds.
   [Design](ideas.md#sound-and-music).

4. **Focus era.** At the start of a run, pick one era to get x3 for that
    run (rush the early chain or boost a late era; no chance). Best times
    per era, with a small token reward for beating one, live on the stats
    page in closed testing. [Design](ideas.md#mid-game).

## Next: phase 3, the PC workbench

**Rules for all parts:** parody or fictional names only, including for
defunct companies and product lines; real dates and specs; parts fit only
where they fit in real life; no chance-based outcomes; locked parts stay
"???". Check every date against a source before shipping.

**Status (Dec 8, 2026, checked against `src/`):** items 5 and 6 are
built as the Build Bench (0.0.28) and the PC bench and Rigs garage
(0.0.30). Monitors, optical drives, modems, network and sound cards and
second-card bridges are bench parts. No jumper puzzle or boot screen was
found in `src/`.

5. **PC workbench.** A Workbench view on the Boost tab with part slots
    (processor, graphics, memory, storage, display, cooling, power supply,
    case). A finished build gives an empire-wide bonus that grows with the
    build. The build is drawn as a layered pixel-art PC: each installed part
    swaps its own layer (cooler, graphics card, memory, drives, monitor),
    and the Case slot changes the look by period (beige desktop box, beige
    tower, black tower with a window, glass RGB case), with see-through
    cases showing the parts. About 45 sprites on one grid to start; placeholder
    shapes until the art exists; the sprite list is in
    `docs/art/pc-build-sprites.md`. [Design](ideas.md#pc-workbench).

6. **Parts catalog, step 1: the core build.** Workbench parts from parody
    makers, real dates and specs, real compatibility (rules above). Slots:
    motherboard, processor, graphics, memory, storage, power supply, cooling
    and case, plus a parts bin and the Bench Score.
    - **Motherboard** sets everything else: its form factor (AT 1984, ATX
      1995, micro-ATX 1997, mini-ITX 2001) decides the number of memory and
      expansion slots and which cases it fits; its socket, memory type, drive
      connectors and graphics bus decide which parts install.
    - **Processors** fit by socket or slot type (several makers' chips shared
      one socket in the mid-1990s; the 1997-1999 cartridge slots were
      maker-specific). **Graphics cards** fit by bus (ISA, local bus, PCI, AGP,
      PCI Express).
    - **Memory** by real type: 30-pin and 72-pin SIMMs, DIMMs, DDR (2000),
      DDR2 (2003), DDR3 (2007), DDR4 (2014), DDR5 (2020). Early boards need
      SIMMs in matched sets to work at all; from the early 2000s a matched
      pair gives a small dual-channel bonus.
    - **Storage and cables, from the start:** room-sized disk units of the
      1950s that held a few megabytes, early PC hard drives of a few to tens
      of megabytes on two ribbon cables each, then wider single cables, IDE
      ribbons (two drives per cable), SATA (2003), SSDs and M.2 sticks. Each
      drive needs the matching connector on the board. Floppy and tape too.
    - **Cooling** from bare heatsinks to fans, tower coolers, homemade water
      kits and ready-made liquid coolers. It sets the overclock cap.
    - **Power supply and overclocking:** every part has a real-style power
      draw and the Power Supply slot sets the wattage and plugs (two 6-pin
      board plugs in the early PC and AT years, 20-pin with ATX in 1995, an
      extra 4-pin processor plug in 2000, 24-pin from 2003-04, then graphics
      card plugs), so a supply only fits boards of its time; a part that would
      overload the supply won't install, and the game says why ("needs 550 W,
      your supply gives 300 W"). Overclock levels (Stock, Mild, Strong,
      Extreme) add a small bonus (about 5-15% at most); the top level allowed
      is the lower of spare wattage and cooling tier. Fixed outcomes shown up
      front, no random crashes.
    - **Bench Score** for the whole build (generic name; the well-known
      benchmark names are trademarks). Performance parts raise it; the
      weakest part and power or cooling limits hold it back. The income bonus
      comes from score bands, so it stays small and predictable.
    - **Parts bin:** every part collected stays available to swap back in;
      parts that don't fit the current board are greyed out with the reason.
    [Design](ideas.md#parts-catalog).

7. **Monitors.** From green and amber text screens (late 1970s-80s) to
    color CRTs (640x480 in 1987), bigger CRTs, flat LCDs (mid-2000s),
    high-refresh screens (2010s) and OLED, with real resolution steps capping
    what a strong graphics card adds. First after the core build because the
    screen is the oldest part of the picture. VR/AR headsets are a branch of
    this display slot, in year order with those screens: a developer kit in
    the style of the Oculus DK1 (2012; first units shipped in 2013), then
    consumer headsets from 2016, before OLED. Parody maker names, with the
    real model numbers and specs. A headset installs in the display slot once
    its year is reached, the same way a monitor does.
    [Design](ideas.md#monitors-and-cooling).

8. **Parts catalog, step 2: expansion slots** (the PC's add-in slots date
    from 1981). In the order they appeared: modem cards (1980s to the
    dial-up years of the 1990s), network cards (1980s offices, then the
    LAN-party years), add-in sound cards (essential from the
    late 1980s, optional once sound moved onto boards around 2000), then a
    second graphics card (it only pays off with late-1990s to 2010s parts,
    when running two cards was a real thing, then fades as it did; linked
    the way it really was: a ribbon inside the case in 1998, a bridge on top
    from 2004, the red maker's external cable in 2005, then ribbon bridges,
    then through the board itself from 2013, under generic names). Number of
    slots comes from the motherboard. [Design](ideas.md#expansion-slots).

9. **Jumper puzzle** (small, with item 8): from the first PCs (1981) until
    plug-and-play (about 1995), set jumpers and DIP switches and sort out
    two cards wanting the same setting. Fixed answers; goes away once plug-and-play arrives.
    [Design](ideas.md#jumper-puzzle).

10. **Optical drives.** CD-ROM drives reached home PCs in the late 1980s
    and early 1990s, then the 1x-to-52x speed race, burners (late 1990s),
    DVD, Blu-ray (late 2000s), then fading out in the 2010s. They share IDE
    cables with hard drives, jumpered as master or slave, so they follow the
    jumper puzzle. [Design](ideas.md#optical-drives).

11. **Boot screens and hardware sound.** A short start-up screen per era
    (memory count-up, beep, parody OS logo) when the Workbench PC powers on.
    The installed sound card now picks the music style, and parts make
    their sounds: floppy grind on save, drive seek clicks, modem handshake,
    CRT thunk and whine, fan hum that rises with overclock, era keyboard
    clacks. After sound cards and optical drives, since the music styles
    need them (CD audio needs a CD drive). [Design](ideas.md#boot-screens).

12. **Parts catalog, step 3: colors and collecting.** Period color schemes
    as cosmetic variants (green boards in the '90s, red or blue gaming
    boards in the 2000s, black in the 2010s, colored memory heat spreaders,
    RGB). They add to the Bench Score's collection points and the Museum,
    not to earnings. Made by recoloring sprites, so little extra art. Case
    lighting follows the real order: window panels, cold cathode tubes in
    the early-mid 2000s (one color per tube), single-color LED fans, then
    RGB and finally per-LED RGB. [Design](ideas.md#colors-and-collecting).

13. **Period build challenges**: "Build a 1996 gaming PC" with only parts
    from that year, for a badge and a Museum card, plus a weekly one that is
    the same for everyone (full reward even when late). Last in this phase
    because it needs the whole catalog. [Design](ideas.md#period-build-challenges).

## Later: phase 4, long term

In this order. [Design](ideas.md#long-term).

14. **Garage-to-campus HQ**: a picture of the company that grows with
    lifetime earnings: garage, office park, campus, space-age HQ. **In
    progress:** the HQ lobby by decade (#193, 0.0.35), the floor directory
    (#203) and the v5 SotN B2, 1F and 4F rooms (#213, #214) shipped in 0.0.36.

15. **Parody rival companies** racing through history at a fixed, visible
    pace; beating one to an era pays a bonus and a Museum card.

16. **History anniversaries** on the real calendar: a short event with a
    fixed cosmetic or Museum card on the day. **Started:** Today in History
    in the Museum (0.0.28) and anniversary weeks (0.0.30).

17. **Museum completion**: a timeline wall; finishing an era's set pays.
    Vintage parts (retired parts become "vintage" after a fixed number of
    game years) go on its shelves. [Design](ideas.md#vintage-parts).

18. **Desk scene**: keyboards (clicky, then rubber-dome, then the mechanical
    comeback), mice (ball, then optical around 1999), modems (300 baud to
    56k in 1998, then broadband) and speakers around the PC.
    [Design](ideas.md#desk-scene).

19. **More research uses for data**: era research (a small permanent
    per-era upgrade ladder that keeps soaking up data), archive research
    (reveal one "???" Museum card or generation early, name and year only)
    and forecasting (see the next event or dilemma a few minutes ahead).
    Fixed prices, no chance. [Design](ideas.md#tab-layout).

20. **Third prestige layer** ("Legacy" or similar) kept through everything:
    starting eras, Workbench slots, challenge modes.

21. **Parts as materials**: later eras use up chips, memory and drives made
    by earlier rows, so the supply chain matters again. Biggest balance
    change of the hardware ideas; needs full pacing tests.
    [Design](ideas.md#parts-as-materials).

22. **Software track**: rows for programming languages, operating systems
    and game eras alongside the hardware, each boosting the other.

23. **Space Age world**, using the draft in `src/lib/worldSpace.js`.

24. **Free-build mode** after the last era, with everything collected.

Also, whenever the text settles: translations.

## Appendix: detailed notes from earlier roadmap versions

Kept as written before Dec 8, 2026. Some headings say "Ships in" for
versions that have since shipped; see "Done" above for what shipped when.

### To change

Nothing open. The display and polish list from playtesting and the layout
test shipped in 0.0.13 (see Done).

### In progress

- **HQ rooms** (Cursor, PR #119): side-on rooms in the 32-bit style for
  HQ, changing with the era and what you've unlocked. The PC bench and
  research server rooms come first; the mine and AI cluster rooms show
  "Coming soon" until their art is done. This is the start of item 14,
  the garage-to-campus HQ.
- **Play Games achievements** (PR #67): on hold until the achievement ids
  are set up in Play Console.

### Merged for 0.0.30

- **Ahead of History** (#120): every run has a calendar that moves through
  real history; opening an era before it really arrived puts you years
  ahead. A toast, a line on the locked era, and a table on RUNS with the
  best for each era (kept through prestige). No income change.
- **Museum RECORDS wing** (#121): compute power (supercomputer cabinets and
  compute cards at their FP64 peak) against the real record holders, from
  Chippewa 1 to Summit, each +10 era tokens once. Plus a Moore's Law chart
  of 19 real PC chips against the doubling line, and its badge.
- **Product recalls** (#122): five famous hardware flaws, once each in
  their years (1994 division bug to 2016 phone battery fires). Recall for
  a minute of income, or ride it out with that row at half for ten
  minutes. Also fixes shortages coming back as the government grant after
  a reload.
- **Anniversary weeks** (#123): for the week of 16 real launch days, that
  era's row earns x1.25, with a banner on the game screen.

### Ships in 0.0.28

- **Part value on every row.** Each Facilities part shows what it would add
  right now (cash a second and share for the mine and cluster, R&D a second
  and away-bank hours for the servers), with the power, cooling, memory or
  disk it needs and how fast it pays for itself; or why it adds nothing
  ("power to spare", "at the 5% cap"). `src/lib/plantValue.js`.
- **Rebuild last run's plants.** A prestige or fork empties the plants; the
  mine and cluster layout is kept (`lastPlants`) and REBUILD buys it back
  cheapest first, but only parts that pay for themselves within 15 minutes at
  that point of the run. Sim (nonstop Quantum / fork-ready): suggestion only
  12.7 h / 44.4 h; rebuild everything as soon as affordable 13.1 h / 45.3 h;
  rebuild including research servers 12.9 h / 46.3 h; rebuild mine and
  cluster with the payback rule 12.6 h / 45.8 h, casual unchanged. The
  servers are left out of REBUILD for that reason.
- **Memory boards with real slots.** Modelled on the real hardware:
  - Mine: a 2017 mining board (like the ASUS B250 Mining Expert) with 2
    desktop DDR4 slots, 32 GB at most. It takes a new 16 GB DDR4-2400 stick;
    the mine needs 16 GB. The 32/64/128 GB server sticks are cluster-only.
  - Cluster: a 32-slot server board, DDR4 (EPYC Rome, A100-era servers, up
    to 1 TB with 32 GB sticks) until the first DDR5 stick, which swaps in a
    DDR5 board (H100-era servers, 2 TB in 32 slots). DDR4 and DDR5 don't
    fit the same slots, so the DDR4 sticks are sold back at half what they
    cost, and no more DDR4 can be added.
  - Full board: a bigger stick replaces the smallest (sold back at half);
    a same-size stick is refused. Up to 32 of one stick (other parts stay
    at 24).
  - New top model, **Foundation**: 1,400 GB on the cards and 2 TB of RAM,
    x3.5. Only a DDR5 board can hold 2 TB, which is what makes the 64 and
    128 GB sticks worth it.
  - The Facilities page shows "n of 32 slots used on the DDR4/DDR5 server
    board", each stick's row says when buying it switches boards or replaces
    a stick, and the "?" card has a BOARD row.
  - Old saves: sticks that don't fit their plant, DDR4 sharing a board with
    DDR5, or sticks over a board's slots or size are removed and refunded in
    full on load (the rules changed, not the player).
  - Sim with boards (nonstop Quantum / fork-ready, casual): 12.8 h / 2.0 d,
    4.3 d / 8.8 d, the same as before. The bot switches the cluster to DDR5
    and reaches Foundation (12x 64 GB + 10x 128 GB) in long runs.
- **Frontier model.** A fourth cluster model above Mural: 400 GB on the
  cards and 512 GB of RAM, x3.0 (Mural x2.2). Before, the 128 GB stick was the
  dearest memory per GB at every point and never worth buying; at 512 GB it's
  the cheapest way up. A memory stick is judged as the set of sticks it
  takes to reach the next model, so the suggestion and the row values see it.
- **Hardware by year and research** (PR after the memory boards):
  - Every Facilities part opens in its real year (the company's newest era
    must have reached it) and, past the first machine-room kit, once it's
    researched on TECH. Research stays done across prestiges; the year has to
    be reached again each run. Each project that opens a part shows its
    picture and "Opens on RIGS: ..." on the Tech page; a locked part says
    "Requires 1959" or "Research Inland 7090 on the Tech page".
  - Research servers open with Mainframes (1951), not Microprocessors:
    Irwell Mark 1 (1951), Inland 7090 (1959), Inland 360/50 (1965), Maynard
    11/20 (1970), Maynard 11/780 (1977), Rackhaus Tower T4 (1989), Rackhaus 2U
    (1999), Rackhaus Blade B2 (2006), Rackhaus Rack R1 and R4 (2012). New
    SERVERS tab on TECH.
  - Machine-room computers each need a motor-generator set and a room air
    conditioner; rack servers draw watts from AT (1984) and ATX (1995)
    supplies and rack fans.
  - Storage by year: tape (1951), Inland 350 disk (1956), 2311 pack (1964),
    3330 pack (1970), 3380 disk (1980), 9 GB 10,000 rpm SCSI (1996), 1 TB
    (2007), 2 TB SSD (2015). Each machine needs the disk of its day for full
    speed; the away bank adds an hour per set of that disk.
  - Mine and cluster start with 2016 hardware (Raster 1080, Raster P100);
    the V100 (2017) comes with Quantum; the 3090 and A100 (2020), 3060 (2021),
    4090, H100, 64 GB DDR5 and immersion (2022), B200 and 128 GB DDR5 (2024)
    with the new eras. Cooling and power parts are opened by the Cooling and
    Power projects that were already on TECH (case fan, heatpipe, 360 mm
    loop, 80 Plus Gold and Platinum, plus a new 80 Plus Titanium).
  - Three eras after Quantum: VR Headsets (2020), Chatbots (2022), AI
    Superclusters (2024), with history cards, tips, headlines and "?" text.
    Fixes DDR5 research, which needed 2020 and could never be finished.
  - Old saves: a part owned in a year the company has reached is kept and its
    research marked done; a part owned too early is refunded in full.
  - Sim (nonstop Quantum / fork-ready; casual): before 12.8 h / 2.0 d,
    4.3 d / 8.8 d; after 13.9 h / 1.7 d, 4.8 d / 9.4 d (casual runs vary by
    about half a day with prestige timing).
  - The 23 new pictures are drawn in code in the game's pixel style, simpler
    than the existing art.
- **PC build bench, stage 1 of 4** (CPUs, motherboards, memory):
  - A fourth plant from Home Computers (1977). One PC at a time; it makes
    R&D points. Parts open in their real year once researched (CPUs on the
    CPU tab, boards on a new BOARDS tab, sticks on MEMORY).
  - 63 CPUs: Chipwright and Alder through 2024, plus Moth Tech 6502, Zylar Z80
    and the defunct makers Cyclix (486DLC, 5x86, 6x86, 6x86MX, MII), NexGenesis
    Nx586, Minotaur C6 and Riser mP6.
  - 65 boards by chipset, each supporting only the CPU families it really
    did: e.g. 430FX single-voltage (no MMX-era chips), 440LX vs 440BX, Z170
    vs Z370, AM4's A320 to X570 and B550 (no Ryzen 1000/2000), the DDR4 and
    DDR5 Z690, the 4790K needing a 9-series board. Defunct makers: Abacus
    (Abit), Epox, DFY (DFI), Compass (Compaq), Mighty Systems (MITS).
  - Memory by type and real speed: memory runs at the slowest of the
    sticks, the board's limit and, on boards that hold it, the CPU's rating.
    Slow memory costs up to about 10%, fast memory adds up to 3.75%; an unlocked
    CPU on an overclocking board adds 10%.
  - Boards record their graphics slot (ISA, VLB, PCI, AGP 3.3 V or 1.5 V,
    PCIe generation), IDE mode, SATA generation and M.2 generation for the
    next stages.
  - A new board takes out what doesn't fit, a new CPU replaces the old one,
    a bigger stick replaces the smallest when slots are full; all sold back
    at half price.
- **Supercomputers and defunct server makers:** Chippewa (Cray) 1, X-MP/48,
  2, Y-MP, C90, T3D, T90, T3E, XT3, XT5, XC30, EX; Thinking Engines CM-5,
  Maynard AlphaServer 8400, Silicon Pictures Origin 2000, Sunrise
  Enterprise 10000. Supercomputers need two or more generators and coolers
  of their own coolant: Freon, Fluorinert or chilled water.
- **PC build bench, stage 2** (graphics, sound, power, cases, coprocessors):
  - 38 graphics cards from the 1981 CGA to the 2024 B580, plus two 3D-only
    add-ins that need a 2D card beside them. Defunct makers: Herculean
    (Hercules), Zeng Labs (Tseng Labs), S-Squared (S3), Rendezvous (Rendition),
    Threefold (3dfx), Artix (ATI).
  - Slots: 8- and 16-bit ISA, VL-Bus, PCI, keyed AGP (3.3 V and 1.5 V slots;
    universal cards fit both), PCI Express by generation; a card runs at the
    slowest PCIe generation of card, slot and CPU, 3% less for each step.
  - The PC's speed is its CPU's, held back by weak graphics; a card faster
    than the CPU can feed is partly idle. The bench names the bottleneck.
  - 12 sound cards (Ad Libitum, Creativox, Gravy, Unsoniq, Aurora), 2-7% each.
  - 10 power supplies with the board plugs of their day: AT; ATX 20-pin;
    4-pin CPU plug (2000); 24-pin (2004); 8-pin EPS (2008); and card plugs
    (drive power, 6-pin, 8-pin, 16-pin). The PC slows when it draws more
    than the supply gives.
  - 8 cases: board sizes they take, longest card, radiator mounts (for the
    AIO stage), +5% airflow.
  - Math coprocessors: 8087, 287, 387 and Cyclix FasMath, +15% for a CPU
    without floating point.
- **PC build bench, stage 3** (drives, removable drives, network, modems):
  - 23 hard drives and SSDs: MFM (on an ISA controller card), IDE by mode
    (a paddle card before boards had IDE ports), SATA 1.5/3/6 Gbit/s and
    NVMe by PCIe generation (Z97's M.2 is PCIe 2.0 x2). A drive runs at the
    slowest of itself and the board's port; a slow disk, or none, costs up
    to 10% against the drive of the CPU's day. Defunct makers: Corner,
    Quanta, Maxtorque, OCD Storage; also Seabird, Wayward Digital, Inland, Hikari,
    Samsprung, Critical.
  - More drives: Rodeo Drives RO352 (first 3.5-inch disk), Quantumble Fireball,
    Fujisan MPG, Samsprung SpinPoint, Samsprung 850 Evo, Critical MX500, Coresail
    MP600, Wayward Digital SN850, and the Chipwright Optane 900P on a PCIe card
    (runs at the slot's PCIe generation).
  - 16 floppy, optical and cartridge drives (Inland 8-inch, Shoegart SA-400,
    Orchard Disk II to Blu-ray, Ioalpha Zip and Jaz, SyQuery EZ135 on the
    printer port, Imitation LS-120, CD-RW, DVD-RW, HD DVD), 12 network cards
    (Tricycle Networks EtherLink 1982, Inland Token Ring, Lucid Orinoco and Blinksys
    Wi-Fi, Chipwright PRO/1000 to Wi-Fi 7, Sasquatch Networks Killer NIC, Aquarium
    10 GbE) and 6 modems (Hayseed 300 to Uncle Sam Robotics 56K), each adding a little.
    Formats and networks that lost go out of production once the winner is
    researched: HD DVD after Blu-ray, Token Ring after Fast Ethernet.
  - 27 sound cards, including Covoice Speech Thing and Castle Sound Source on
    the printer port, Rolando LAPC-I, Media Mirage Pro Audio Spectrum,
    Unsoniq Soundscape, Tortoise Beach Tropez, Aurora Vortex and Rhinestone
    MX300, Aussietech X-Meridian and Abacus Xonar; boards have onboard sound
    from 1999 (AC'97) and 2004 (HD Audio), and a card beats it.
  - All eight 3D-only add-in cards (1996-1998: Orchestra Righteous 3D, Rhinestone
    Monster 3D and Monster 3D II, VideoMagic Apocalypse 3D and 3Dx, Matrocks
    m3D, Creativox 3D Blaster V2, Spectral 3D Obsidian2). Each needs a 2D
    card beside it; two of the same Voodoo2 card can be linked (SLI). They
    go out of production once combined 2D/3D cards are researched (the
    Threefold 3000 for the Voodoo boards, the Raster 256 for PowerVR); one
    already on the bench keeps working.
- **RIGS networks and two Tech slots:**
  - Racks of research servers need a network (Myoptics 10BASE-T hub 1990,
    Frisco Systems Catalyst 5000 and 6500, Frisco Systems Nexus 5000, Melonox InfiniScale
    IV, Switch-IB and Quantum); without one each rack works alone at half
    speed, and one too slow for the racks' work shows Network-limited.
    The training cluster's cards need linking (InfiniBand, Raster NVLink
    bridge, NVSwitch) or lose up to 15%. Old saves get the first network
    of their day.
  - A CPU with four or more cores on the PC bench lets two Tech projects
    run at once.
  - Glossary and "?" entries: PC build bench, bottleneck, network.
  - Research fixes: DDR2-533 and DDR3-1066 at launch, the Alder 1950X its
    own project, the 80 Plus Titanium date.
- **PC build bench, stage 4** (coolers):
  - 15 air coolers (clip-on heatsink 1989 to Nocturne NH-D15 G2 2024, incl.
    Thermalbake Golden Orb, Beta Nova PAL8045, Zillman CNPS7000, Sickle
    Ninja, Cooler Mister Hyper 212, Be Calm Dark Rock Pro 4, Thermalwrite
    Peerless Assassin) and 7 AIOs (Coresail H50 2009 to Antarctic Liquid
    Freezer III), each with the sockets its mounting kits fit.
  - Air coolers must fit the case's height; an AIO's radiator (120 to 420
    mm) must match a mount in the case.
  - Heat: CPUs past the 386 need a cooler that moves their watts or they
    slow down. Overclocking adds a third more heat; an OVERCLOCK switch on
    the bench turns it on or off, and a cooler that can't take it keeps
    the CPU at stock speed.
- **PC build bench, stage 5** (cases, monitors, odd cards):
  - 35 era cases (AT desktop 1984 to Fracture Design North XL 2024), each with an
    airflow rating that scales what the cooler can take. Mini-ITX and
    E-ATX boards, a BTX board and case (out of production once the 2008
    cases arrive), and SFX supplies: a small case takes only SFX, an ATX
    case either.
  - 15 monitors (Inland 5151 1981 to a 2024 4K OLED). A monitor needs a port
    in common with the card (TTL, VGA, DVI, HDMI, DisplayPort, as on the
    real cards of each year) and caps the graphics it can show; with no
    monitor the PC uses a borrowed screen at 90%.
  - Expansion cards: TV tuners, RAID controllers, the PhysX chip (out of
    production in 2008), capture cards. Two fit at once.
  - COAST cache modules for Pentium boards.
  - Two graphics cards (2004–2020): a second matching card on a board with
    SLI or CrossFire support, linked by the right bridge (SLI, SLI HB,
    NVLink, CrossFire; none for the 2013 XDMA Artix cards). About 70% more
    graphics early on, 50% by the end; twice the power; the monitor still
    caps what shows. The 2022 cards can't pair.
  - Research servers: the ARM line on the CPU tab (ARM1 1985 to Neoverse
    N1), low-power ARM rack servers (Calcedonia 2012, Ohmpere Altra 2020)
    and storage arrays (Emcee Storage Symmetrix 1990 to all-flash 2015).
- **Hardware Museum** (MORE > MUSEUM): four wings (Computers & servers, PC
  parts, Peripherals, History cards), a room per kind with found/total
  counts, decade chips and a maker filter, an icon grid oldest first, and a
  sheet per piece with its status (in use, researched, out of production).
  Locked pieces are silhouettes with only their decade. Keyboards and mice
  are museum-only and open by year. View-only.
- **Space Age plan.** How to add it, in stages: `docs/space-age-plan.md`.

### Shipped in 0.0.25-0.0.26

- **R&D pacing.** Eras make 0.001 R&D a second each (was 0.008); research
  servers are the main source (0.005 per unit of work; a starter rack makes
  0.04 a second). Rack prices rise 5x per rack (Rackhaus R1 from $10M, R4
  from $400M), so the plant grows a rack or two per era instead of filling at
  once. Timeline prices double every 15 years of the project's year (4004 =
  67, 486 = 539, DDR = 768, 2017-19 projects about 3,400-4,200). Every other
  R&D price and grant was cut 8x with the era rate (specialties 10, Overclock
  4, Patent Filing 3, Install Crew 8, Research Sample +5, dilemma grants 2-3),
  so the early game feels the same. Saves keep their balance.
- **Tips for the new systems**: one-time tips when TECH opens, when the
  research servers open, and when the mine and cluster open, plus page tips
  on the Tech and Facilities screens. How to Play has R&D points, Tech
  timeline and Facilities sections. Tips wait for What's New to close and
  never move up over the starter goal card.
- **Tutorial step 7, WHAT'S AHEAD**: after materials, the coach points at the
  locked ??? buttons and says what TECH and RIGS are, with a DONE button.
  Finished players don't see it; anyone mid-tutorial gets it at the end.
- **A "?" on every item.** Every business card, manager, upgrade, chip,
  material, research project, plant and part, the prestige and fork panels,
  shop and lab items, specialties, milestones, challenges, mega-projects and
  the money panel has a "?" that opens a short description (what it is, what
  it does, current numbers). All the text lives in `src/lib/itemInfo.js`.
  Locked "???" items say only that they unlock later; "Coming soon" items say
  so. Every "?" (the glossary ones too) is a 44x44 tap target; the sheet closes
  on a tap outside, stays clear of the money panel, ticker and tab bar, and
  moves (or nudges the page) so it doesn't cover that item's BUY or Hire.

### Ships in 0.0.27

- **Mine and cluster rebalance.** One full Raster 3060 used to hit the 0.5%
  cap, so every other part added nothing. Now a plant's share is
  STARTER_SHARE x sqrt(power) (power = work x speed x memory factor, in
  3060s), STARTER_SHARE 0.09%, both plants capped at 5% (`SHARE_CAP`). The
  best-next-part helper (`nextPurchase`) judges each part with the cheapest
  power, cooling and memory it needs; before, it stalled once power matched
  the cards, because a supply alone added nothing while cooling was short.
  The Facilities page now shows its suggestion and highlights the part. Sim
  (bot follows the suggestion): plants reach 0.2% on the first run, 2-4.6%
  on later runs, 5% in long runs; Quantum 12.8 h, fork-ready about 48 h
  nonstop (45.9 h before), casual unchanged. Part prices unchanged.
- **Away bank for R&D.** While the game is closed or in the background, the
  research servers bank at most 1 hour of full output, plus 1 hour per TB of
  disk, up to 8 hours (`AWAY_BANK` in `src/lib/research.js`). Live play, the
  eras' trickle and the project timer aren't capped. Casual sim (two 45 min
  sessions a day): R&D balance on reaching Quantum 55,099 -> 4,455; projects
  done by 72 h 42 -> 34. Business pacing unchanged (casual fork-ready 8.9 d,
  nonstop 45.3 h, Quantum 12.7 h / 4.3 d).
- **Tester tools.** Copy my stats (More > Stats) with a milestone log and the
  last 10 errors kept on the phone (`src/lib/errorLog.js`); SEND FEEDBACK can
  attach the same text (on by default, can be turned off). Nothing is sent
  except what the player emails.
- **Save safety.** `tests/fixtures/old-saves.json` holds real saves written by
  0.0.24, 0.0.25 and 0.0.26; the browser tests load each one in the current
  build and check nothing is lost. Add the current build's saves when it
  ships (play it briefly from the fixtures and keep what it writes).
- **Tests.** `npm test` (logic, node:test) and `npm run test:e2e` (Playwright
  against the Android web bundle; build it first with `npm run android:bundle`)
  run on every pull request in `.github/workflows/tests.yml`.

### Earlier: after 0.0.22

- **One research currency: R&D points.** The research servers and the eras
  now fill the same pool (the save field stays `data`), and specialties,
  lab projects and the tech timeline all spend it. Older saves add any
  server Research Data into it once. Server output is 0.01 R&D a second per
  unit of work (a starter rack is about 0.08 a second, about ten eras'
  worth); timeline projects cost 5x their table value (6,130 R&D for all 47).
- **Prestige, forks and challenges keep the tech timeline**, the project in
  progress and the ticker's own news (they were being wiped).
- **Half rate while away**: plants and all R&D (eras and servers) earn at
  OFFLINE_RATE when the game is minimized or closed, like the businesses.
  Project timers still run on the real clock.
- Locked timeline projects say "Research <name> first" instead of an
  already-passed year.
- The TECH and FACILITIES shortcuts and the RIGS tab stay greyed out ("???")
  until reached (first timeline year, 1956; Microprocessors for the plants).
- Parody names: Chipwright 586 (was a real brand name), Raster graphics
  cards (was Novidia), and no company name on the 1956 disk.
- package-lock.json back to the last good version (it had drifted to
  alpha/beta Cloudflare dev builds with no package change).

- **Lab projects** on the Research tab, so spare data always has a use.
  Fixed prices, no chance: **Overclock** (30 data: all income x1.5 for 10
  minutes, then a 20-minute cool-down; the money bar shows the time left),
  **Patent Filing** (25 data for 1 era token, 5 a day; these tokens don't
  count as tokens earned from play) and **Install Crew** (60 data, once:
  upgrades install instantly, kept forever). With perfect use, Overclock
  averages about +16% income while playing.
- The grey bars down the screen edges are gone; Android's own scroll
  indicator stays. The Investors text uses the full width on phones.
- Next up for review: the research tech tree (layer 2).

### Ships in 0.0.22

- **Buy buttons buy what they say.** ×10 and ×100 always buy that many and
  MAX buys everything affordable; they used to stop at the next milestone,
  speed or mastery count (×10 at 70 Timber Camps bought 2). NEXT still
  stops at the next goal and now shows where it lands (BUY ×5 → 75).
- **Round milestones, AdCap style:** 25 (2× speed), 50 (2× speed), 75 (2×
  pay), 100 (2× speed), 150 (2× pay), 200 (3× pay). Speed-upgrade and
  mastery counts are in steps of 25 too; badge counts in steps of 5.
- **Milestone feedback:** each row shows its next milestone and how many to
  go with a small bar; reaching one flashes the row and says what it gave.
  A grey buy button shows how much more cash is needed.
- **Investor milestones** (Board tab, and "Next unlock at N investors" on
  the Investors panel): 10 head start (25 Timber Camps), 50 material
  managers stay hired, 250 time away up to 36 h, 1,000 upgrades buy
  themselves (toggle on Boost), 5,000 time away up to 48 h, 10,000 start
  with 10 of each business before Integrated Circuits. Counted by the most
  investors ever held, so a fork doesn't take them away; older saves add
  back the investors spent on forks.
- **Slower late eras:** Microprocessors to Quantum cost more (×1.5 up to
  ×30), so Quantum comes at about 6 hours of nonstop play (was 2.7). The
  first investor now comes at $100B in a run (was $1T) so the first
  prestige still lands near Quantum and investors keep flowing.
- **Battery:** the game ticks 4 times a second (was 10) and redraws at most
  that often; progress bars draw at up to 30 fps and stop when off screen.
- Pacing sim (nonstop): Quantum 5.8 h, first prestige 5.9 h, first fork
  3.7 d. Casual: Quantum 45 h, first prestige 2.3 d, first fork 12 d.
- **Prestige guide:** income now and after on the Investors panel and in
  the prompt; the button glows and Next Move suggests it once a prestige
  would at least double your investors.
- **First-prestige screen:** what you gained, kept and started over, any
  investor milestone unlocked and the next one.
- **Challenges** open after the first prestige (a Speedrun started before
  it couldn't be won), and an active challenge can be abandoned.

### Ships in 0.0.19

PRs #48-#50 shipped in the uploaded 0.0.19 Play bundle (versionCode 19).
This release is 0.0.20 (versionCode 20) and adds PR #47.

- **Landscape fixes from two testers' phones:** the side tab bar no longer
  loses its width to the camera cutout (labels were wrapping one letter per
  line), the empty strip between the tab bar and the page is gone, and text
  no longer scrolls under the status bar.
- **Research is a main tab** in place of Badges; Badges and the Museum
  moved into the More menu. Old Badges links open the new place, and tips,
  toasts and the tutorial point there.
- **Materials are used per machine.** Each copy of a machine now uses its
  own share each cycle, as each copy of a maker adds one (before, 100 Glass
  Works used 1 sand a cycle in total, so stockpiles grew into the millions).
  A machine only makes and pays for what its materials cover; an empty bin
  makes nothing and pays nothing (the old 15% floor is gone), and the row
  shows a red "Out of sand" or "Short of sand: running at 40%" line.
  Ratios stay 1 to 1, and existing stockpiles are kept.
- **World events follow history.** Each boardroom event only appears in
  the eras it fits (expos from Home Computers, hackathons from Graphics
  Cards, and so on). Real one-time events happen once a game, even across
  prestige and forks: the Dot-com Bubble and Y2K, both only during Home
  Computers to Graphics Cards. The bubble now arrives 5-15 minutes into that
  stretch instead of every 40-80 minutes, so it isn't missed.
- **A tutorial for people who've never played an idle game.** A tester
  said it assumed you'd played one: what is a machine, why tap it, what's
  the goal, what order do things come in? It now opens with the goal
  (grow through the real history of computing, 19 eras, then prestige),
  points at the new ERA counter at the top (for example ERA 3/19), the
  cash panel and a whole business row (picture, bar, owned count, BUY,
  Hire) before asking for the first tap, and ends with what comes next.
  The game says "business" everywhere instead of "machine", How to Play
  starts with The Goal, and the Investors panel stays out of the way until
  the run has earned $1B.
- **The game follows the phone's auto-rotate switch.** With auto-rotate
  off, it no longer turns on its own (it used the sensor and ignored the
  switch). The Portrait and Landscape settings still hold it.
- **Closed earns half of open.** Testers earned more with the app closed
  than open. Now managers earn at half speed while the app is closed or in
  the background (a look at another app under 30 seconds still counts as
  playing), for up to 24 hours, so keeping the game open pays about twice
  as well. Time away is paid fairly: makers first, and businesses that use
  the same material split it (before, the first one in line took the whole
  bin). In the background the game stops paying live and pays the time
  away when you come back, with the welcome-back report. Checked on five
  factories over 15 minutes to 24 hours (49-50% of open) and in the app
  (51%).

### In 0.0.18

- **Own 10 of an era to open the next one.** Before, buying one opened the
  next era, and the pacing sim showed players reaching Microprocessors in
  about 36 minutes with only 3-4 upgrades bought. Now the next era shows as
  "???" with a counter (for example 6/10) until you own 10 of the one before
  it. The NEXT buy button stops at 10, and the Next Move hint and the
  tutorial explain it. Pacing sim (nonstop): Microprocessors at about 55
  minutes (72 for a slower player) with about 17 upgrades bought on the way;
  the first prestige stays at about 3 hours and the first fork at about 4
  days. Eras you already own stay open.
- Safer save codes and saves: a compressed code that expands past 4 MB is
  refused instead of freezing the game; challenge and project rewards only
  count real, distinct ones; a research, upgrade or project timer can't be
  longer than a minute, and finishes if the phone's clock is set back; a row's
  start-up timer and the daily streak are kept in range.
- Note: a Speedrun challenge started before your first prestige may not be
  winnable in 90 minutes now; after the first prestige it takes about 30.

- **New era: the Jacquard Loom (c. 1804)**, between the Paper Mill and
  Punch Cards. The first machine run by instructions on punched cards; it
  uses the Paper Mill's card stock. Own icon, the Master Weaver manager,
  two upgrades (Silk Brocade, Steam Drive), two Museum cards (the loom, and
  Ada Lovelace on weaving algebra) and two headlines. The tutorial's
  history step now points at it. Saves that already reached Punch Cards
  get the loom started with its manager (save v7). Pacing sim: the loom
  opens at about 6 minutes; later eras, the first prestige (about 3 hours)
  and the first fork (about 4 days nonstop) are unchanged.
- **Materials gather 1 at a time** per machine until that row's x3 upgrade,
  which now triples the material as well as the pay (it was 3 from the
  start, so the upgrade did little for material rows). When a row runs
  short, a one-time tip and the Next Move hint say which row to feed and
  how (more machines, its manager, or its x3 upgrade).
- **Plain words for new players.** A tester new to idle games found terms
  like prestige, fork and singularity confusing. The game now explains them
  in everyday words: the Investors panel says what starting over does and
  when it unlocks (exact numbers moved behind "Details"), and the confirm
  boxes list what you lose and
  what you keep. Board, Boost, Runs and Research use the same plain words.
- **One-time tips (tutorial part 2):** the first time something new shows
  up (buy modes, the Foreman, upgrades, tokens, research, starting over,
  challenges, forking, the stock bubble) and on the first visit to each tab,
  a short card explains it and outlines it on screen. "No more tips" turns
  them off; More > How to Play turns them back on.
- **"?" buttons** next to game terms open a one-line explanation.
- **How to Play** is now short sections you can open (The basics,
  Materials, Managers, Buying faster, Upgrades, Starting over, What you
  keep forever, Challenges, The bigger reset, While you're away) plus a
  "Words to know" list.
- Fixed: Era Mastery said "permanent", but it lasts for the run.
- The top bar says "earned this run" instead of "lifetime", since that
  number resets when you start over.
- The end of every page now scrolls clear of the tab bar on phones with the
  3-button navigation bar or large text (a tester couldn't read the end of
  How to Play). Page headers on Boost, Board, Runs, Badges and More stay at
  the top while scrolling instead of sliding under the status bar.

### In 0.0.17

- **Tutorial for new players:** an 8-step guided start on the Game screen
  (tap, buy, a new row, materials, hire a manager, the first history era).
  A coach bubble points at one thing at a time and moves on when the player
  does it; it never blocks play. Skip any time; replay from More > How to
  Play. Dilemmas wait until it's over. Existing players aren't shown it.

- The news ticker follows history: each headline belongs to an era and only
  shows once you've reached it, newest era first (no moon landing in 1890).

- **Timber Camp** is the new first row: trees make wood, the Paper Mill turns
  it into card stock for Punch Cards (c. 1890). Sand Quarry and Copper Seam
  now come after Punch Cards, right before the glass and wire that vacuum
  tubes need. Paper went from rags to wood pulp in the 1840s-1880s, so the
  1890 cards were made from trees. Save v6; existing players with a Paper
  Mill get a Timber Camp started with its manager.

### In the closed test build (0.0.15-0.0.16)


- Eras in historical order: Sand Quarry, Copper Seam, **Paper Mill**, Punch
  Cards (c. 1890), **Glassworks**, **Filament Forge**, Vacuum Tubes (c. 1946),
  **Germanium Refinery**, Transistors (c. 1954), Silicon Still, Wafer Bench,
  Integrated Circuits and on. Tubes are made from glass, copper and
  filament; the first transistors from germanium. Four new rows with
  managers, upgrades and Museum cards. Saves are stored by era id (save v5)
  and older saves carry over.
- Managers unlock after owning enough of a row: 5 of the first row, 10 of
  each row up to Wafer Bench, 5 of each era from Integrated Circuits on.
- New games, prestige, challenges and timeline forks start at $0 instead of
  $4 (which couldn't buy anything).
- The header says Tech Evolution Tycoon; the supply strip only shows
  materials you've discovered; "1 wafers" reads "1 wafer".
- Google Play Games sign-in and cloud save (More > Settings > Account). Off
  until the Play Games project id is added; see `docs/play-games.md`.
- The app id is now `tech.evolution.tycoon` (Play Console). Sideloaded
  copies can't update in place: export the save, install, import.

#### Earlier "Now: Closed testing" list (before Dec 8, 2026)

The 0.0.18 Play bundle is the current closed-test build. Google still needs
at least 12 testers opted in for 14 days in a row, then an application for
production. See `docs/play-store/console-checklist.md`. Phase 1 starts when
the game is live on Google Play after all testing. Work that already shipped
in 0.0.18, or that is merged for 0.0.19, is not repeated here.

- ~~**Real icons** for all 9 placeholder material businesses~~ Done (icons
  pass 1, November 2026).
- **Approve parody company names.**
- **Bug and balance fixes from testers.** The landscape fixes from testers'
  phones ship in 0.0.19 (see above).
- ~~**Sound pauses in the background**, plus separate music and effects
  volume~~ Done. Era themes and era music wait for item 3.
- **Feedback and settings.** Done: floating "+$" on payouts, light
  vibration on buy (can be turned off), number style (letters, names,
  scientific), high contrast, reduced motion for the tips, the STATS tab
  and the prestige guide. Still to do: hold Buy to preview "+$X per
  second", colorblind-friendly colors, and a small token reward for beating
  your best time to an era.
  [Design](ideas.md#first-minutes-and-ui). [Design](ideas.md#mid-game).
- **Play Games sign-in and cloud save.** Add the Android credentials (app
  signing key and upload key SHA-1s), turn on Saved games, add testers, put
  the project id in `strings.xml`, then update the Data safety answers. See
  `docs/play-games.md`.
- **Play Games achievements** for the existing badges (needs achievement ids
  from Play Console).
- **Notifications.** Done: the away-time notification when offline
  earnings hit their cap. Still to do: research done.
- **Starter goals and company name** (starter goals done; naming the
  company is still to do): name your company at the start
  (shown in headlines and later on the HQ picture), plus a short goal list
  (buy 5 Timber Camps, hire a first manager, unlock the next era) with a
  fixed reward. Also: the last few one-time tips (the first dilemma,
  offline earnings), a quicker first manager, a first-prestige screen that
  shows exactly what you keep and gain, and an "abandon challenge" button
  ship in 0.0.22, with investor milestones and the lower tick rate. Tutorial part 2 shipped in 0.0.18,
  including the "row ran out of materials" tip; 0.0.19 adds a red warning
  on the row itself. Paired with the new tutorial.
  [Design](ideas.md#first-minutes-and-ui).
- **Research lab projects, then the rest of the tab tidy-up**, paired with
  the tutorial. Research became a main tab in the 0.0.19 changes (in Badges'
  old place; Badges and the Museum moved into More). Once every specialty
  slot is filled, data has nothing to buy until the next fork, so a main tab
  sits empty most of the game and dilemma choices that pay data go to waste.
  Add lab projects that spend spare data on the Research tab: a faster
  upgrade install, a short income boost, or data traded for era tokens, each
  at a fixed price shown up front. Then: the Market moves from More to Board,
  so More keeps settings, help and Badges; Badges gets a switcher (Badges ·
  Museum); tabs stay hidden until they have something in them (Boost when the
  first upgrade is affordable, Investors near the first prestige), with
  "something to do" dots. Six tabs, no seventh. Claude's current version of
  the tab tidy-up is the one to follow.
  [Design](ideas.md#tab-layout).
- **History events, step 1: the early eras.** The event system it needs
  ships in 0.0.19: each event names the eras it fits, and real one-time
  events happen once a game (Y2K and the Dot-com Bubble already work this
  way). Before Vacuum Tubes there are only two events (the patent troll and
  the intern), so start there. **Historical contracts**: real kinds of
  customers place a fixed order with a deadline and a set reward, in a set
  order as eras are reached, never random ("Census office: 200 Punch Cards
  in 10 minutes", 1890; then wartime code-breaking and ballistics orders for
  the tube era). Now that materials run out (0.0.19), contracts also give
  the material chain a reason to be built up. Plus the first era events,
  each once a game: the first "bug" (1947, a moth in the Harvard Mark II, a
  dilemma) and Moore's Law (1965, a research upgrade that makes each newer
  era cheaper). Also put the mega-projects in historical order with goals
  that match their era (the 1860s Transcontinental Cable currently needs
  $10B, later than several 1970s-90s projects).
  [Design](ideas.md#mid-game). [Design](ideas.md#hardware-history-events).
- **Chip generations and the era arrival screen.** Microprocessors and
  Graphics Cards evolve as they pass owned-count milestones (8-bit to
  multi-core; 2D card to ray tracing): new name, picture and tagline, a
  small bonus, and a Museum history card. No new rows, so no save
  migration. New eras and new generations both get a short arrival card
  with the year, name, one history line and a sound sting. Re-run the
  pacing sim with generation bonuses stacked on 0.0.22 numbers.
  [Design](ideas.md#chip-generations).
- **Fill the gaps in the timeline.** New eras, each with its own icon,
  manager, two history cards and upgrade names. They go in before launch,
  with the gaps already planned here, so the ladder is paced once and live
  saves aren't re-paced after launch. Parody company names, with the real
  model numbers and specs. Material rows stay where they are (each one still
  sits just before the first era that uses it). The order below is the
  computing eras.

  Full planned computing-era order. Years already in the game are from
  `src/lib/gameConfig.js`:

  Jacquard Loom (c. 1804) > Punch Cards (c. 1890) > Relay Computers
  (c. 1941-44) > Vacuum Tubes (c. 1946) > Mainframes (c. 1951) >
  Transistors (c. 1954) > Integrated Circuits (c. 1965) > Minicomputers
  (c. 1965-70) > Microprocessors (c. 1971) > Home Computers (c. 1977) >
  Game Consoles (c. 1977-94+) > Dial-up / WWW (mid-1990s) > Graphics Cards
  (c. 1999) > Cloud and Datacenters (c. 2006) > Smartphones (2007 era) >
  RGB Battlestations (c. 2015) > AI Accelerators (2016) > Quantum Servers
  (c. 2019).

  Order is by each row's anchor year. Where two rows share a year, the one
  with the earlier first shipment stays first.

  Still to add, in that order:
  - Relay Computers (c. 1941-44), after Punch Cards and before the tube
    materials (Sand Quarry, Copper Seam, Glassworks, Filament Forge) and
    Vacuum Tubes. Zuse Z3 (1941) and Harvard Mark I (1944), under parody
    maker names.
  - Mainframes (c. 1951, the first commercial computers), after Vacuum
    Tubes and before the Germanium Refinery. Punch Cards moved to 1890, so
    the 1950s mainframe years are a gap. Generations on this row, including
    the supercomputers, are item 1.
  - Minicomputers (c. 1965-70), after Integrated Circuits (c. 1965) and
    before Microprocessors (c. 1971). PDP-8 (1965) and PDP-11 (1970), as a
    parody of DEC. Both rows are anchored in 1965. Commercial integrated
    circuits were already on sale in March 1961; the PDP-8 was introduced
    on 22 March 1965 and the first machines were delivered that summer, so
    the IC row stays first.
  - Game Consoles (c. 1977-94+), after Home Computers (c. 1977) and before
    dial-up. Atari 2600 (1977), NES (1985; the Japanese original in 1983),
    PlayStation (1994) and later, under parody maker names. Both rows open
    in 1977. The Apple II shipped on 10 June 1977 and the Atari 2600 on
    11 September 1977, so Home Computers stays first. Later consoles stay
    on this row; its place on the ladder is its start.
  - Mid-1990s: dial-up internet and the World Wide Web, after Game Consoles
    and before Graphics Cards (c. 1999). The first public website is 6
    August 1991, still inside this slot.
  - Cloud and Datacenters (c. 2006), after Graphics Cards (c. 1999) and
    before Smartphones (2007). Rented virtual storage went on sale in March
    2006; the 2007 phone shipped in June 2007. Parody of the big cloud
    hosts.
  - Smartphones, the 2007 era, after Cloud and Datacenters and before RGB
    Battlestations (c. 2015). A parody of the 2007 original phone, with the
    real specs (412 MHz ARM11, 128 MB RAM, 3.5-inch 320×480), its own
    manager, two Museum cards, and upgrades such as multi-touch and an app
    store. Generations on this row are item 1, in year order, starting with
    the 1983 brick phone and the 1990s feature phones, then this 2007 phone.
  - AI accelerators (2016), after RGB Battlestations (c. 2015) and before
    Quantum Servers (c. 2019). The TPU was announced in May 2016 after
    running inside Google through 2015. RGB lighting was already on sale in
    July 2012, and this game's RGB row is anchored at c. 2015, so AI stays
    after that row.
  The Jacquard loom (1804) shipped in 0.0.18.
  The office PC (1981), graphical desktops (1984) and laptops are covered
  by Home Computers generations (item 1) instead. Saves store rows by era
  id, so new rows can go anywhere. Re-run the pacing sim after, and
  re-check investor milestones and first-prestige timing, so live saves
  aren't re-paced after launch.

## Backlog details (Dec 9, 2026; queued, not started)

More detail for four queued items already named above. None of them is in
the game yet; each needs the owner's design call (and a pacing check where it
touches income) before work starts. Play Store and Play Games items are in
their own parked section.

- **Era market and supply waves** (with item 2, history events). A wave is
  a short, announced swing in one material's price or supply, tied to a real
  event of that era: the 1973 and 1979 oil shocks (plastics and power), the
  1988 DRAM shortage, the 2011 Thai floods (hard drives), the 2017-2018 and
  2021 graphics-card squeezes, the 2021 chip shortage. One wave at a time,
  a ticker headline when it starts and ends, the effect and its length shown
  up front, and nothing a player can lose permanently. It builds on the
  existing shortages (`nextShortageAt`), not a second system.
- **"Which Came First?" history checkpoints** (with item 2). Now and then a
  card asks which of two real events or machines came first (the Orchard II
  or the Paddle Arts 2600; the first transistor or ENIAC), drawn only from
  history cards the player has already found, so it never spoils an era. A
  right answer pays a small token bonus; a wrong one shows the dates and
  costs nothing. Questions are written from `history.js` and the Museum's
  launch days, with their dates checked.
- **Screen theme palettes** (item 3). Unlockable colour themes from the
  displays of each era: green and amber phosphor, the 4-colour CGA palette,
  16-colour EGA, a VGA grey desktop, and a modern dark theme. Each keeps the
  colorblind-safe pairs (`docs/game-rules.md`) and the same contrast for
  text, and changes colours only (no layout).
- **Build-bench compatibility and bottleneck hints** (phase 3). The bench
  already names the bottleneck. The next step is a short reason under a part
  that won't fit (the wrong socket, slot, memory type or power plug, with the
  part it needs), and a "what would help most" line that points at the one
  upgrade that lifts the bench score the most. Reads the catalog's real
  compatibility; changes no part data or prices.
