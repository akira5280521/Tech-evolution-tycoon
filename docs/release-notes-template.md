# Release notes template

Each version's notes live in `docs/releases/v0.0.N.md`. The app reads that
file for What's New (`src/lib/releaseNotes.js`), and the part below the line
is pasted into the Play Console listing for the build. Releases are the Play
AAB only (since 0.0.36, Dec 8, 2026): there is no GitHub release and no
sideload APK. The owner builds and uploads; the AIs never build an APK or
AAB.

```
Paste everything below the line into the Play Console listing for 0.0.N (keep it under 500 characters).

---

versionCode: C

## What's new
- One plain line per change a player notices
- What the player gets, not how it was built

## Coming soon
- Only work that is not in this build yet
```

Rules the app uses:
- Every line starting with `-`, `*`, `•` or `1.` is one point. Up to 15 per list.
- A heading (`## ...`) or a line ending in `:` starts a new section.
- Sections whose heading says Coming soon, Planned, On the way, Next up or Roadmap go in the COMING SOON list. Everything else goes in WHAT'S NEW.
- Bold, code marks and links are shown as plain text.

## Writing the notes

- List every player-visible change merged since the last version
  (`git log --merges <last-version-commit>..origin/main`). Leave out tests,
  refactors and tooling.
- Plain words, one line each. No version talk and no internal names (PR
  numbers, ids, file names).
- Count the Play Console part: `awk '/^---$/{f=1;next} f' docs/releases/v0.0.N.md | wc -c`
  must be under 500. If it is over, merge lines or cut the least visible ones.
- `versionCode` goes up by one from the last build, even if the version
  name skips. Keep `package.json`, `package-lock.json`,
  `android/app/build.gradle`, `src/lib/appVersion.js`,
  `src/lib/releaseNotes.js` and `README.md` in step (a content test checks
  they match).

## Save-migration check (every build)

A build must load every older save it might meet. Before the version PR:

1. If the save shape changed, `SAVE_VERSION` in `src/lib/gameSave.js` went up
   by one, `migrateSave` reads the old shape, and the upgrade step is in
   `src/lib/saveUpgrades.js` ("the save is older than vN"). Part, era and
   research ids never change: they are save keys.
2. Every new save field has a reader that accepts `undefined` and bad values,
   and a decision on whether it survives prestige, forks and challenges.
3. `tests/fixtures/old-saves.json` keeps its saves from every shipped build
   (0.0.24 to 0.0.35, plus the v12 to v19 fixtures), and `npm test`
   (`oldSaveUpgrades.test.js`, `saveSafety.test.js`) and
   `tests/e2e/oldsaves.spec.js` pass on all of them.
4. A save from a newer build still loads and keeps its version and unknown
   fields (`tests/e2e/save-safety.spec.js`).
5. Add real saves from the build going out (early, late, mid-tutorial) to the
   fixtures, taken from that build with its prompts answered as a player
   would.

## Test check (every build)

```bash
npm run lint
npm test
npm run android:bundle          # the build the e2e tests run against
git checkout -q src/routeTree.gen.ts
npx playwright test --reporter=line > /tmp/e2e.log 2>&1   # nothing else running
```

- Report the numbers: lint, unit pass count, e2e passed / failed / skipped.
- If balance changed, run `node scripts/sim/pace.js` before and after and
  compare with the latest report in `docs/pacing/`.
- If art changed, look at the changed screens at phone size (412 x 915)
  against the last shipped build before merging; tests don't see blur.
