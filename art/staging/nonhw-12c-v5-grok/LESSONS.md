Batch 12C lessons (Dec 13 2026)
- Research rows overlap earlier subjects (4004 die, IMP cabinet, Altair front, Hollerith tabulator in 12B): pick a different real view (package, panel close-up, lid-off chassis, card press).
- PixelMark's LCG (n*1664525+1013904223)>>>0 with n&7 gives period-8 low bits: it draws 1-2 columns, not speckle. Render it from the JS loop, don't port the maths to Python.
- Radius-2 discs still read as + glyphs at 8x; use 3x3 blocks.
- blk() in the kit needs HI[ramp]; add HI for any cpukit ramp (cerdk etc) before use.

## Andrew approved Batch 12C as drawn (Dec 13, 2026)
- Staged lean on grok/nonhw-12c-icons-v5 under art/staging/nonhw-12c-v5-grok/ (no PR).
- flags.json now carries Andrew's acceptance line per icon; mkdocs12c.py no longer overwrites flags.json.

## Bugs to fix when research.js is wired (logged on request, Dec 13, 2026)
- PixelMark (src/components/game/ResearchPage.jsx:41-58; LCG at line 47, (n & 7) test at line 49): low 3 bits of the LCG repeat every 8 steps,
  so the mark shows 1-2 vertical stripes instead of speckle. Use high bits or a better mix when the research rows are wired.
- tab-hollerith (src/lib/research.js:129): year: 1, should be 1890 (the spec text already says 1890). Check FIRST_RESEARCH_ID (line 393) and year display before changing.
