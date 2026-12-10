# v5 SotN handoff for Claude (reference only), Dec 10, 2026

Copied by Grok from its sandbox (`/workspace/audits/...`) so Claude can read it
from GitHub. Baseline: main ae9748d (v0.0.37). These are reference docs and
helper scripts. Nothing here is wired into the build, the app, the tests or CI,
and no file under `src/` or `public/` is changed by this branch.

## Files

| File | What it is |
| --- | --- |
| `claude-data-batch.md` | The ordered D-1 to D-12 data batch for Claude (counterparts, text and year flags). Andrew approved D-3 to D-7 and D-12 on Dec 10, 2026 (D-12 real codes, handled in the chipset draft PR). |
| `reference-lock.md`, `reference-lock.csv` | The art reference lock for the 26 items whose catalog counterpart was "unknown" (real hardware, sources, photo links, landmarks, camera). Refreshed Dec 10 against ae9748d. |
| `pipeline.md` | How the v5 SotN rooms and icons were made, and who made what. |
| `claude-spec.txt` | The reusable copy-paste art spec for Claude's D-10 museum icon pass and later v5 sprites. Section 9 (end of file) records Andrew's four D-10 decisions of Dec 10, 2:03 PM CT: style references c-6510, c-68030 and b-orchard1 only; kb-asr33 front elevation of the terminal; reframe all 20 museum peripherals; ground stays #0D0E20. |
| `museum-baseline-ae9748d.txt` | `icon_qa.py` results for the 20 museum icons on ae9748d. |
| `museum-current-ae9748d-2x.png` | Contact sheet of those 20 current museum icons at 2x (the picture the baseline goes with). |
| `scripts/icon_qa.py` | Read-only QA checker for 128x128 icons and 360x200 room sprites (Pillow + numpy). |
| `scripts/README.md` | Grok's notes on the scripts folder. |
| `scripts/rooms-v3/` | `eng3.py`, `pal3.py`, `comp3.py`: the palette-locked, ordered-dither room engine used for the v5 SotN B2 Vault / 1F Refining mockups. |
| `scripts/reference-only/` | `build_v3m.py`, `modbuild.py`, `qa_isolated_pixels_v2.py`: copied to read the QA and composite logic. They hard-code `/workspace/mockups/...` and import room content modules (`b2m`, `f1m`) that are not copied, so they will not run as-is. |
| `catalog-generator/gen.mjs` | The script that generated "Grok - Current In-Game Hardware & Parts Catalog (main).md" (the catalog on Drive). |
| `catalog-generator/real-specs-2026-12-03.csv` | Input for `gen.mjs`: the Dec 3 real-specs audit (id and real_model columns give the real-world counterpart). |
| `reference-lock-generator/gen.py`, `genmd.py`, `items.json`, `cam_light.txt` | The scripts that built the Dec 8 version of the reference lock. `gen.py` holds the 26 items inline and writes `reference-lock.csv`, `work/items.json` and `work/cam_light.txt`; `genmd.py` reads those two work files and writes `reference-lock.md`. Rerun in a scratch copy with an empty `work/` folder: both reproduce the **Dec 8** versions byte for byte, not the Dec 10 refreshed `reference-lock.md` / `.csv` above, which were edited by hand afterwards. |

## Running `scripts/icon_qa.py`

Needs Python 3 with Pillow and numpy. Run from anywhere; pass icon paths.

```bash
python3 docs/handoff/v5-sotn-2026-12-10/scripts/icon_qa.py public/icons/museum/*.png
python3 docs/handoff/v5-sotn-2026-12-10/scripts/icon_qa.py --sprite 360x200 --anchor 14,131 sprite.png
```

Checked on this branch: c-6510 PASS, c-68030 PASS, b-orchard1 WARN (bbox x17), and all 20 museum icons FAIL, matching `museum-baseline-ae9748d.txt`.

## Running `catalog-generator/gen.mjs`

```bash
node docs/handoff/v5-sotn-2026-12-10/catalog-generator/gen.mjs
```

- Run from anywhere (it finds the repo root four folders above itself).
- Reads the game data by importing `src/lib/facilities.js`, `benchParts.js`, `museum.js`, `gameConfig.js`, `techFog.js` and `releaseMonths.js` from the repo, hashes the icon files under `public/icons/`, and reads `real-specs-2026-12-03.csv` beside it for the "Real-World Counterpart" column.
- Writes `catalog-generator/out/Grok - Current In-Game Hardware & Parts Catalog (main).md` and prints the per-category counts and data notes.
- Overrides: `REPO=<repo root>`, `REAL_SPECS=<csv>`, `OUT=<file>`, `HASH=<commit>`. `HASH` defaults to `git rev-parse --short HEAD` of the repo.
- Checked on this branch (ae9748d), run from `/`: exit 0, 745 hardware parts plus 20 museum-only peripherals, and the output is byte-identical to the sandbox original run against the same commit.

Changes from the sandbox original (only for portability and lint):
- The sandbox copy defaulted `REPO` to `/workspace/tet-catalog`, read `/workspace/audits/real-specs-2026-12-03.csv`, wrote to `/workspace/audits/catalog/`, and crashed if `HASH` was not set. Those defaults are now relative, and `HASH` falls back to git.
- Removed unused code that `eslint .` in CI flags in `.mjs` files (an unused `eraYear.js` import, an unused `roomOf` helper, an unused loop variable) and added a `/* global process, console */` line, because the lint config gives Node globals only to `*.js` files.
- Left as-is: three "Real-World Counterpart" strings for rack-4u8, rack-t8 and rack-t12 cite `/workspace/audits/mine-rig-room-plan-2026-12-03.md`, which is not in the repo. They are source notes in the output text, not files the script reads.
- Not done: D-1 in `claude-data-batch.md` (make the generator read `docs/hardware/real-counterparts-2026-12-09.md`, which has the 26 counterparts). Until that is done, the footer says `Real-world counterpart "unknown" (54)` on ae9748d: the original 26 plus 28 parts added to main since the Dec 3 CSV.
- Also on ae9748d the notes list 17 parts with missing icon files, the same 17 flagged `iconSoon`.

## Sandbox paths mentioned in the docs

Some docs mention Grok's sandbox paths (`/workspace/audits/...`, `/workspace/mockups/...`). Those folders are not in the repo or on Drive. Where the file matters it is copied here (the catalog generator and the real-specs CSV).
