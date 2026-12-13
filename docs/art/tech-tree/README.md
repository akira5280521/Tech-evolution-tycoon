# Tech tree icons

Icons for the 30 research tech tree nodes (layer 2, still in review; not used
in the game yet). Numbers match the node list.

- `public/icons/tech/NN-name.png`: since the v5 non-hardware wiring (Dec 13,
  2026) these are the v5 SotN icons from Batch 12B
  (`art/staging/nonhw-12b-v5-grok/`, approved by Andrew). They are listed in
  `scripts/art/v5_locked_icons.txt`, so the art scripts won't overwrite them.
- The first 32x32 SVG drafts (`public/icons/tech/placeholder/`) were removed in
  the same wiring; nothing in the game used them. `icons.mjs` still holds
  their source.

The older (pre-v5) drawing, for reference only; don't copy its output over
the v5 icons. To redraw: `python3 -c "exec(open('a.py').read()); exec(open('b.py').read()); exec(open('c.py').read())
for k,f in I.items(): save(f(),k)"` in this folder (needs Pillow), then copy
`nNN.png` to `public/icons/tech/` under its name. `icons.mjs` holds the SVG
placeholders.
