# Pacing log

Times are America/Chicago (CT).

## 2026-11-24, morning CT — item A, baseline

- Added `src/lib/playState.js` so the live hook and the sim share buy / hire / run / prestige / fork.
- Extended `replayAway` with optional `alsoManual` (active tapping) and `slices` (shorter steps for short jumps). Default away catch-up is unchanged.
- Added `src/lib/paceSim.js` and `scripts/sim/pace.js` (`npm run sim:pace`).
- Active bot: follows the live next-move priorities, hires, opens eras, buys MAX of the newest row, starts TECH research for the next era gate (including prereqs, without skipping to a later cheaper chain), buys up to six starter research machines and modest extra servers while a gate project is waiting, and prestiges when that would at least double investors, but not over a next era that is close or still waiting on research. Casual bot: 45-minute sessions, then 8 hours away at OFFLINE_RATE (0.5) with the 24-hour cap.
- Baseline saved at `docs/pacing/baseline-2026-11-24.md` (sim wall time about 7 minutes).
- Nonstop: first prestige 7h 15m, Quantum Servers 15d 7h, first fork not reached in 21 days. Late eras after Supercomputers are gated by earnings, by TECH projects (GPU, RGB, Quantum), and by the $100B first-investor point landing before those gates unless the bot delays a close era. This is later than the 0.0.22 “Quantum ~6h / prestige near Quantum” note, because many eras and research gates were added after that tune. Not retuned in this commit.
- Casual (21 days calendar, 1d 19h active play): first prestige 1d 11h; Quantum and fork not reached.


## 2026-11-24, morning CT — item B, arrival cards

- Short era and CPU/GPU generation cards (year, parody name with real model numbers, one history line). Queued, tap to dismiss. Fast offline catch-up (a minute or more) collapses to one summary. The sting uses the effects bus and is skipped when sound is off, effects are muted, or reduced motion is on. The starting Timber Camp is not announced.

## 2026-11-24, morning CT — item C, notifications

- On the existing away-reminder hook: optional RESEARCH DONE and BINS FULL notices, same permission as the cap reminder. One of each kind, with a 30-minute cooldown. Opening the app still cancels pending notices.

## 2026-11-24, morning CT — item D, history events step 1

- Early-era contracts (one at a time): Census Office (200 Punch Cards in 10 minutes), Wartime Code-Breaking (80 Relay Computers), Wartime Ballistics (100 Vacuum Tubes). Offered when that era is owned. The deadline and production only run while the app is open; fail or skip loses nothing and the office asks again later (5 or 10 minutes). Reward is era tokens plus a couple of minutes of income.
- The 1947 moth is a once-a-game story event in the relay–mainframes window. It has no 45-second timer. Done is marked when the player chooses, so deferring it (5 minutes) can bring it back. Design call: pin-it pays +4 R&D, clear-it is a 5-minute income boost.
- Moore's Law (1965) is a once-a-game research upgrade offered from Integrated Circuits on. Accepting it marks `moore` in `eventsDone` and cuts buy costs of eras dated 1965 or later by 15% (including ICs and minicomputers). The 15% figure is a design call; docs did not specify the discount. Earn gates are unchanged.
- Mega-projects are in historical order: cable, mainframe, ARPANET, Apollo, Homebrew, Y2K, LAN, Orbital, Parallel Timeline. Career goals recosted so the 1860s Transcontinental Cable is first and cheapest ($5.00M, was $10B) and the National Mainframe is $100M (was $1T). Those dollar amounts are a design call. Existing project badges (higher lifetime totals) were left as they were.
- The pacing bot accepts Moore, the moth, and contracts during active sessions so the post-D comparison includes them. True away catch-up still pauses contracts.
- SAVE_VERSION is 15. Live contract / story offers are not kept across prestige; completed contracts and events are.

## 2026-11-24, 7:45 AM CT — item E, post-D comparison

- Re-ran `npm run sim:pace` after D (wall time 417.6s). Saved `docs/pacing/after-d-2026-11-24.md` and `docs/pacing/compare-d-2026-11-24.md`.
- Active: first prestige 6h 28m (was 7h 15m, −10.8%), Quantum 15d 6h (was 15d 7h, −0.3%), fork still not reached in 21 days.
- Casual: first prestige still 1d 11h; Quantum and fork still not reached.
- Workstations / Laptops / Dial-up jumped earlier on the active profile because the recosted early mega-projects (and then Moore) let those eras open on the first run, before prestige. That is an expected reason, so no numbers were retuned.

## 2026-11-24, late morning CT — Quantum must be reachable

- History-event knobs (even Moore at 50% off, a stronger moth, cheaper cable/mainframe) leave Quantum at 15d 5h nonstop / 28d 2h casual. The wall is late TECH (SSD and Tensor P100) at 0.006 R&D/s from the six starter machines.
- Three local balance branches raise only the starter machine's R&D rate. Results and the recommendation are in `docs/pacing/balance-options-2026-11-24.md`. No option was made the default on `feature/core-history`.

## 2026-11-24, 11:11 AM CT — Option B chosen

- Andrew picked Option B, medium: starter machine R&D 0.005/s each (0.030/s for six). Cherry-picked `balance/starter-rd-medium` onto `feature/core-history`. Local only; not pushed.
- Expected sim times from the options run: nonstop Quantum about 3d 1h, casual about 7d 7h, first prestige unchanged (6h 28m / 1d 11h), fork still not reached.

## 2026-11-26, 3:45 PM CT — T5 item 29, why the first prestige was 22h 39m

- Cause: a pacing-sim bug, not the game. Since 2e4ef74 (Nov 24, "OPEN ERA starts a setup bar") OPEN ERA takes the material and starts `state.eraBuild`, which the game's tick finishes in `useGame` (`finishEraBuild`). `finishTimedWork` doesn't finish it, and the sim never called `finishEraBuild`. It also called `openEra` without the sim clock, so the bar's `readyAt` was the real wall-clock time.
- So in the sim's first run, Mainframes stayed "setting up" forever after 200 copper was paid at about 44m. The bot sat at Vacuum Tubes until a prestige (22h 39m). Mainframes then opened on the next run (23h 18m), because a paid era opens by itself in later runs. In the real game the bar finishes after 20 s, so players were not stuck.
- Fix (sim only): pass `now` to `openEra` and call `finishEraBuild(state, end)` in `advance`. Unit test added. No game balance change.
- Rerun (`docs/pacing/t5-final-2026-11-26.md`, wall time 819s):
  - Active: first prestige 6h 7m (was 22h 39m in the T4/T5 runs; 6h 28m on Nov 24 before the set-up bar); Mainframes 47m; Quantum 3d 4h; fork still not reached in 21 days.
  - Casual: first prestige 1d 11h (was 2d 13h); Quantum 8d 18h; fork not reached.
- Those are in line with the Option B expectations above (Quantum about 3d 1h nonstop, 7d 7h casual) plus the T4/T5 content. No retune.

## 2026-12-01, CT — casual pace kept

- Andrew decided on Dec 1, 2026 to keep the current casual pace: about **10d 22h to Quantum Servers** for the casual profile (45-minute sessions, 8 hours away). It was 8d 18h in the Nov 26 T5 run (`t5-final-2026-11-26.md`); changes merged since then moved it to 10d 22h, and that is now the intended pace. No retune.
- Rerun on `fix/dec1-batch` (from main 7ebcfd4, 0.0.32; sim wall time 350s), saved as `docs/pacing/casual-kept-2026-12-01.md`:
  - Nonstop: first prestige 6h 5m, Quantum 3d 4h (unchanged), first fork 6d 10h.
  - Casual: first prestige 1d 11h, Quantum 10d 22h, fork not reached in the 21-day cap.
- The Dec 1 fixes in that branch (notifications, the Model I floppy needing the Expansion Interface, FULL shown at 99% / cleared below 98%, number rollover, market decimals) don't touch the pace: the sim still uses the real storage cap (`supplyFull`), not the display buffer.
- Treat 3d 4h nonstop and 10d 22h casual as the baseline for later pacing checks.

## 2026-12-03, CT — permanent perk prices by year (priority batch 2)

- Andrew decided (Dec 3, 2026, 3:43 PM CT): SCALE, VELOCITY and SIGNAL cost 500 x 2^((year - 1970) / 15) R&D points at the game year they are bought (rounded to two significant figures, never under 10). Was a flat 10.
- The pace sim never buys specialties, so the numbers did not move. Rerun on `fix/priority-batch-2` (sim wall time about 350s): nonstop first prestige 6h 5m, Quantum 3d 4h, first fork 6d 10h; casual first prestige 1d 11h, Quantum 10d 22h, fork not reached in the 21-day cap. Same as the Dec 1 baseline.
- The price is saved on the research job when it begins; a job started before this change finishes at the old 10.

## 2026-12-03, CT — perk points paid at the start, board memory data (priority batch 2 follow-up)

- Perk R&D points are now deducted when the research starts (Andrew, 4:32 PM CT), and the three boards (Deskpro 386, A310, A1200) got their real memory parts. The sim never buys perks and its bench build is unchanged, so the pace did not move. Rerun on the rebased tip (sim wall time 331s): nonstop first prestige 6h 5m, Quantum 3d 4h, first fork 6d 10h; casual first prestige 1d 11h, Quantum 10d 22h, fork not reached in the 21-day cap.

## 2026-12-08, 11:05 AM CT — PR 1 (Safety & Save Fixes), after 0.0.36

0.0.36 (versionCode 36) is in Google Play closed-testing review from main 56eed68. It is a Play AAB only: sideload APKs and GitHub releases were dropped on Dec 8, 2026. Main stays frozen; this PR is opened against it and not merged. No version bump and no save-format change (SAVE_VERSION stays 20).

### Fixes

- **OPEN ERA can't lock after a clock change.** `readEraBuild` (gameConfig.js) only capped `readyAt` at `startedAt` + 10 min. It never checked `startedAt` against now, and `eraCanOpen` is false while any `eraBuild` exists. A bar started with the clock ahead, then the clock moved back, kept every later OPEN ERA locked until the clock caught up. `settleEraBuildClock` restarts such a bar from now with its own length, at most `ERA_BUILD.maxMs`, both on load (`readEraBuild(raw, now)`) and on every tick (`finishEraBuild`).
- **Newer saves aren't downgraded.** `migrateSave` accepted any version and the next write stamped v20, which dropped every field this build doesn't read. A save with version > SAVE_VERSION is now loaded as-is with `newerVersion` set. None of the `prior < N` upgrade steps run on it. Each write keeps its version (`stampNewerSave`) and its unknown top-level fields. The untouched original text is kept once in `pc-tycoon-save-newer-v1` (`keepNewerSave`). Limit: unknown fields inside objects this build rewrites (facilities, tutorial, biz rows) aren't carried. They can still be recovered from that key.
- **The Welcome Back R&D line works.** `useGame` worked out `dataGain` from `dataPerSecond`, which has returned 0 since 0.0.29, so `report.data` was always 0 and WelcomeBack.jsx never showed "+N R&D points". `advanceResearch` now reports what it really banked (after `awayBankCap` and `RD_CAP`), `replayAway` returns it as `data`, and both away paths (cold load and back from the background) use it. Added a How to Play line (MORE > HOW TO PLAY > WHILE YOU'RE AWAY): research servers keep making R&D points at half speed, up to what their disks can hold. WelcomeBack.jsx is unchanged.
- **Old-save coverage.** The `prior < 11` ... `prior < 20` research and plant steps moved unchanged from useGame.js into `src/lib/saveUpgrades.js` (`upgradeSaveResearch`), so node tests can run them. New fixtures in `tests/fixtures/old-saves.json` cover v12, v13, v14, v15, v16, v18 and v19. Each is built from a shipped save and conformed to the schema of the last commit that wrote that save version: v12 c44cd6e, v13 cf0630f, v14 ddd46e1, v15 c806028, v16 6e8b511, v18 b013257, v19 e0aee38. That means only the fields that build's `pack()` wrote, plus the research, part and era ids it knew. Each fixture loads in its own build's `migrateSave` as that version. Scenarios:
  - v12 and v13: punch-card rescue.
  - v14: date-order research gap and a saved rig.
  - v15: Cray-1 with Freon.
  - v16: a running TECH job and no queue.
  - v18: Chippewa 1 and 2 without their coolers.
  - v19: the 2016 mine with more cards than the crates hold.
  - v18 and v19 were dev-only versions inside 0.0.32; 0.0.33 shipped v20.

### Save and clock invariants, verified by tests

1. Every save version from 11 to 20 has a stored fixture, and each loads in the game (e2e `oldsaves.spec.js`) and in node (`oldSaveUpgrades.test.js`).
2. Loading never drops finished research or owned servers. After the load, no finished project is missing a prerequisite.
3. Upgrade steps are "older than vN", run oldest first, and are safe to repeat. A v20 save, or one from a newer build, gets none of them.
4. A save with version > 20 is never written back with a lower version. Its unknown top-level fields survive every write, prestige and fork included. Reset or a new game clears that.
5. After load and after every tick, `eraBuild.startedAt <= now` and `eraBuild.readyAt - now <= ERA_BUILD.maxMs` (10 min). A set-up bar can block OPEN ERA for at most 10 minutes, whatever the clock does.
6. Already true before this PR: time away is `max(0, now - lastSeen)`, capped by `offlineCapMs`, so a clock moved back pays nothing and never a negative amount. A row's `commissionUntil` is capped at `now + commissionMs` on load. An unreadable save is left alone and autosave pauses.
7. Welcome Back `data` equals the R&D points the replay actually added.

Not covered here: other saved timers also use wall-clock end times and could wait out a clock moved back. These are the `researchJob`, `upgradeJob`, `projectJob` and `refineJob` start and ready times (gameSave.js `job()` checks only readyAt >= startedAt), stage timers, `shortage.until`, `recall.until` and `boostUntil`. They are candidates for a later safety PR. Also deferred, as agreed: offline project speed (research.js `job.progressMs` line), the 24h/48h away caps, and extreme edge cases.

### docs/roadmap.md against the release state (Dec 8, 2026)

`docs/roadmap.md` was last edited Nov 30, 2026 and is well behind:
- "Done" stops at 0.0.14.
- "In progress" still lists PR #119 (HQ rooms, merged long ago) and PR #67 (Play Games achievements; still open, last updated Nov 20).
- "Now: Closed testing" still names 0.0.18 as the current build.
- The 0.0.11 updater and 0.0.13 APK lines are history, because sideload builds are dropped.

It was left unedited in this PR. Updating it is Andrew's call. Items still open by the roadmap's own lists, with a check against `src/`:
- **Closed testing:** approve the remaining parody names; tester bug and balance fixes; hold Buy to preview +$/s (not in src); colorblind colors (some code exists, so check); a token reward for beating your best time to an era; Play Games sign-in and cloud save console steps; Play Games achievements (PR #67 open); 12 testers for 14 days, then the production application.
- **Phase 1:** generations on more rows (Mainframes and later rows); history events step 2 (headlines, pioneers, trivia).
- **Phase 2:** era looks and sound (no era themes in src); Focus era (not in src).
- **Phase 3:** the workbench and parts catalog steps 1–2 are largely built (Build Bench). Still check: monitors, the jumper puzzle, optical drives, boot screens (not in src), colours and collecting, period build challenges.
- **Phase 4:** garage-to-campus HQ (in progress: HQ floors and rooms); rival companies; anniversaries (started); Museum completion and vintage parts; desk scene; more research uses for data; a third prestige layer; parts as materials (see the Dec 5 materials proposal); software track; Space Age world (only the `src/lib/worldSpace.js` draft exists); free-build mode; translations.
