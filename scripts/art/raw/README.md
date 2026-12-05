# Raw art drop folder

Put a raw PNG here (pixel art from Resprite or another editor, or a downscaled
hardware photo), then run from the repo root:

    python3 scripts/art/import_raw.py --preview /tmp/icon-previews

It cuts the object out, fits it to the 64x64 grid, maps it onto the locked
`PALETTE` in `scripts/art/art_core.py`, adds the `#141824` outline and saves it
under `public/icons/` at its drawn size. Existing icons are never replaced
without `--force`.

Nothing in this folder except this README is committed: a photo is a drawing
reference only (`docs/game-rules.md`).
