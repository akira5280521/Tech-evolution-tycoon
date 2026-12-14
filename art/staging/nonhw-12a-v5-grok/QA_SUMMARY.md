# Batch 12A QA summary (final, Dec 13 2026 CT)

PASS 34 / WARN 5 / FAIL 0 of 39 staged icons. Determinism: 3 clean builds + icons_v5 byte-identical for 39/39 (qa/sha256_*.txt).

Rules checked: 128x128 on #0D0E20, <=50 colours, no #FFFFFF/#000000, brightest RGB sum <751, 0 AA/stray pixels, >=3 macro regions at 64 px, key light, no caption/text rows.

WARNs: loom, glass, homepc, minis = rec-level key-light (emissive glow / dark glass top-left); museum-32 = native 32x32 badge by design (128 rules n/a). Silicon centre WARN cleared; supercomputers key-light cleared.

| id | status | size | colours | max RGB sum | macro64 | stray | aa | note |
|---|---|---|---|---|---|---|---|---|
| loom | WARN | 128 | 48 | 691 | 7 | 0 | 0 | top-left quadrant is not brighter than bottom-right: key light should be warm top-left (re |
| punchcards | PASS | 128 | 48 | 691 | 4 | 0 | 0 |  |
| sand | PASS | 128 | 48 | 645 | 3 | 0 | 0 |  |
| copper | PASS | 128 | 48 | 622 | 3 | 0 | 0 |  |
| glass | WARN | 128 | 48 | 619 | 5 | 0 | 0 | top-left quadrant is not brighter than bottom-right: key light should be warm top-left (re |
| germanium | PASS | 128 | 48 | 619 | 8 | 0 | 0 |  |
| transistors | PASS | 128 | 48 | 690 | 3 | 0 | 0 |  |
| silicon | PASS | 128 | 48 | 607 | 4 | 0 | 0 |  |
| wafers | PASS | 128 | 48 | 543 | 6 | 0 | 0 |  |
| ics | PASS | 128 | 48 | 680 | 8 | 0 | 0 |  |
| homepc | WARN | 128 | 48 | 686 | 8 | 0 | 0 | top-left quadrant is not brighter than bottom-right: key light should be warm top-left (re |
| gpu | PASS | 128 | 48 | 622 | 4 | 0 | 0 |  |
| rgb | PASS | 128 | 48 | 649 | 4 | 0 | 0 |  |
| quantum | PASS | 128 | 48 | 678 | 8 | 0 | 0 |  |
| placeholder-era | PASS | 128 | 48 | 651 | 6 | 0 | 0 |  |
| servers | PASS | 128 | 48 | 678 | 8 | 0 | 0 |  |
| bench | PASS | 128 | 50 | 674 | 6 | 0 | 0 |  |
| mine | PASS | 128 | 48 | 670 | 12 | 0 | 0 |  |
| cluster | PASS | 128 | 48 | 520 | 7 | 0 | 0 |  |
| rigs | PASS | 128 | 48 | 674 | 8 | 0 | 0 |  |
| radios | PASS | 128 | 48 | 664 | 3 | 0 | 0 |  |
| relay | PASS | 128 | 48 | 572 | 8 | 0 | 0 |  |
| mainframes | PASS | 128 | 48 | 664 | 6 | 0 | 0 |  |
| minis | WARN | 128 | 48 | 678 | 9 | 0 | 0 | top-left quadrant is not brighter than bottom-right: key light should be warm top-left (re |
| consoles | PASS | 128 | 50 | 678 | 5 | 0 | 0 |  |
| supercomputers | PASS | 128 | 48 | 684 | 14 | 0 | 0 |  |
| workstations | PASS | 128 | 48 | 723 | 9 | 0 | 0 |  |
| laptops | PASS | 128 | 48 | 674 | 7 | 0 | 0 |  |
| dialup | PASS | 128 | 48 | 676 | 3 | 0 | 0 |  |
| multimedia | PASS | 128 | 48 | 674 | 12 | 0 | 0 |  |
| accel3d | PASS | 128 | 48 | 622 | 5 | 0 | 0 |  |
| cloud | PASS | 128 | 48 | 721 | 8 | 0 | 0 |  |
| phones | PASS | 128 | 48 | 678 | 5 | 0 | 0 |  |
| tablets | PASS | 128 | 48 | 678 | 7 | 0 | 0 |  |
| ai | PASS | 128 | 48 | 690 | 10 | 0 | 0 |  |
| vr | PASS | 128 | 48 | 716 | 5 | 0 | 0 |  |
| chatbots | PASS | 128 | 48 | 642 | 9 | 0 | 0 |  |
| supercluster | PASS | 128 | 48 | 551 | 7 | 0 | 0 |  |
| museum-32 | WARN | 32 | 11 | 620 | n/a | n/a | n/a | native 32x32 UI badge by design (title icon, test-locked 32); 128 rules for macro/64px n/a |

Zoom check (Dec 13): consoles, mine, silicon, germanium, radios, supercomputers, laptops viewed at 8x (crop 14-114) and 64 px; no strays, seams or clipping. Remaining blue dashes are the outer bottom-right bounce band only.
