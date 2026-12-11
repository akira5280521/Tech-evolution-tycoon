"""Museum keyboards and mice, v5 SotN (data batch D-10, Dec 10, 2026).

Redraws all 20 museum-only peripherals (PERIPHERALS in src/lib/museum.js) in
the pure 32-bit SotN style of the shipped c-6510, c-68030 and b-orchard1 icons
(the only style references; owner, Dec 10, D1). Spec: Grok's claude-spec.txt
in the Dec 10 handoff (PR #237, docs/handoff/v5-sotn-2026-12-10/), sections 1-5
and 9.

- 128 x 128 on the game ground #0D0E20 (owner, D4), saved with save_small.
- Keyboards and mice: the top face flat to the camera (owner, Dec 8); a
  keyboard is the key field seen straight on, a mouse is seen from straight
  above with its cable leaving the top edge. kb-asr33 is the exception: a
  straight front elevation of the whole Teletype terminal (owner, D2).
- About five landmarks per item inside x 18-110 / y 18-110; nothing outside it.
- Pipeline: shapes in the top face only -> icon_batch1.finish() (richen():
  warm key light top left, cool bounce lower right, 4x4 Bayer ordered dither
  at the half-steps; tinted ink outline; cool rim on the right) -> a 1 px warm
  specular rim by hand on the lit top and left edges (spec S5) -> a dithered
  floor shadow offset down-right -> cap_colours(64) -> save_small.
- New hue-shifted ramps (keycap greys, case creams, platinum, black plastics,
  khaki, pale yellow, olive, paper, walnut uses the existing wood ramp) live in
  this script, not in icon_batch0.
- No text, letters, logos, badges or legends: blank plates or nothing.
- Re-running the script gives byte-identical files.

Usage: python3 scripts/art/icon_museum_v5.py [outdir]   (default public/icons/museum)

--- Master Art Rulebook v1 (owner, Dec 9, 2026): docs/art-rulebook.md
Every part icon drawn for the bench (CPUs, cards, storage, memory, sound,
networking, cooling, power, cases, boards) follows these rules, whoever
draws it: Claude, Cursor, Grok or a person. `scripts/art/rulebook_check.py`
checks the measurable ones on every top-down icon and that each art
script's header carries this rulebook word for word.

## 1. Canvas, framing and palette
- 128x128 PNG at native size (`save_small`; `shrink_icons.py --check` reports would shrink 0).
- Ground: part icons are drawn on the game's dark ground #0D0E20, as every shipped bench icon is; room layers and sprites are transparent PNG. (Dec 9: the owner's rulebook asked for transparent part icons; held until the owner confirms, because all 238 drawn icons and the game's tiles use the dark ground.)
- Landmarks inside the 17-110 safe zone; only pins, tags, bracket tabs and shadows may bleed to 14-114.
- Planar 90-degree top-down projection; a straight front or rear elevation only for case and PSU front-face icons.
- 48-64 colours per icon, never under 48.
- Highlights #FDFBF7 at most; no pure #FFFFFF anywhere.
- No baked-in text, model numbers, logos or faux lettering: `icon_text_check.py` reports 0 block, 0 warn.
- Every part reads cleanly at 64 px and in the 1.4x bench crop.
- Light: warm key light from the top left, cool rim and bounce on the lower right (SotN style, `retro-pixel-sprites`).

## 2. Scale and aspect ratio
- Expansion cards (graphics, network, sound, capture): about 2.0-2.3 to 1. Full-length cards about 88-93 px wide at y 40-86 (about 46 px tall); two-slot coolers y 38-88 (about 50 px); short or half-length cards about 64-72 px wide by 40-44 px tall.
- Memory sticks (SIMMs and DIMMs): slim horizontal sticks, scaled consistently across generations.
- Storage: 8-inch > 5.25-inch > 3.5-inch > compact. A 3.5-inch drive (d-ro352) stands about 14 px shorter than the 5.25-inch drives (d-st412, d-st225).
- External dongles and adapters: drawn to fill the safe zone so they read at 64 px (n-localtalk at about 84x62 px; owner, Dec 9), never larger than a full-length card.
- Capacity tiers of one family: the short low-capacity board is visibly shorter (m-cpq1 and m-cpq2 about 66 px wide; m-cpq4 and m-cpq8 about 88 px).
- CPUs and sockets: sizes follow the real packages (c-i7920's LGA1366 at about 88x86 is larger than LGA775 and LGA1156); look-alike parts get distinct silhouettes or palettes (c-1800x apart from c-a64, c-3950x apart from c-1100t, c-k6 apart from c-c6).

## 3. Gold edge connectors and pin placement
- Expansion cards: the steel rear I/O bracket on the left with the era's ports; gold bus fingers along the bottom edge laid out for the bus in benchParts.js: 8-bit ISA one coarse strip; 16-bit ISA two segments; VLB the 16-bit strip plus a fine extension; PCI set in from the bracket with its key near the back; AGP set further back with its key near the front; PCI Express x16 a short key tab and a long fine strip; PCI Express x1 the tab and a short strip. Auxiliary power plugs (white 4-pin, black 6- or 8-pin) on the top-right or end edge. S-100 and Apple II cards have no bracket and keep their own finger rows.
- Memory sticks: gold contacts along the bottom edge with the generation's keys: 30-pin SIMM no centre notch; 72-pin SIMM one off-centre notch; 168-pin SDRAM two notches; DDR, DDR2, DDR3 and DDR4 one notch each, placed per generation.
- CPUs: the gold pin-1 triangle in the top-left corner of every new lidded package (batch B on; the approved batch 1-5 and batch A CPUs stay as they are); legs even all round on DIP, PLCC and QFP; the true bare centre or capacitor island on packages shown pin or land side up.

## 4. Rollout and safeguards
- 5-category mixed batches, oldest release year first within each kind, nine of each kind, one 9-row proof sheet per kind, uploaded to Drive and sent for sign-off. Part C boards go in at their release years once CPUs and cards reach them.
- Approved icons are never changed without the owner's word. Re-running an art script must leave every approved icon byte-identical.
- Never re-run `icon_batch3b_cpus.py` over the top-down CPU icons.
- Art work never touches saves, save ids, save migrations, progression, economy, sell-back or offline math, or existing tests.
- No APK, AAB or release builds unless the owner asks.
- Phase 3 stays parked until the owner says "go ahead".

## 5. Reference verification (owner, Dec 9)
- Before drawing any new icon, check its real look against an actual hardware photo (TechPowerUp GPU Database, CPU-World, Wikimedia Commons, archival hardware photos): board and shroud colours, heatsink and spreader shape, bus connector keys and notches, power plug placement.
- Log the checked details (source and what it showed) in the icon's docstring and in the PR notes, and flag every part where retail variants differ or a layout choice had to be made.
- Icons stay pure pixel art drawn by hand in code: 48-64 colours, #FDFBF7 at most, no text, never traced from or downsampled from a photo.

## Known exceptions (approved before this rulebook)
- c-k5 (CPU batch 4, signed off Dec 9) has 44 colours. Left as approved; `rulebook_check.py` lists it.
--- end of rulebook

Per-icon log (claude-spec.txt section 3; data from reference-lock.md, Dec 10):

  id:                  museum/kb-asr33   (public/icons/museum/kb-asr33.png)
  display name / year: Teletypo Model 33 ASR / 1963
  real counterpart:    Teletype Model 33 ASR (automatic send-receive with paper-tape reader/punch), introduced 1963      status: CONFIRMED
  reference photo:     https://commons.wikimedia.org/wiki/File:ASR-33_at_CHM.agr.jpg (from reference-lock.md, Dec 10, 2026); shows: Cream upper housing, grey round-topped keys, olive-green tape unit and base, paper roll on top.
  camera:              front elevation of the terminal
  5 landmarks:         1. Cream upper housing box across the top | 2. Paper roll/platen bulging on top with a paper sheet | 3. Bank of round grey keycaps in staggered rows at the front | 4. Olive-green paper-tape reader/punch block on the left | 5. Olive base/stand under the cream housing
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         none recorded
  drawn as:            front elevation of the whole terminal (owner, Dec 10, D2)
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/kb-modelf   (public/icons/museum/kb-modelf.png)
  display name / year: Inland Model F / 1981
  real counterpart:    IBM Model F keyboard (the IBM PC's, 83 keys, buckling spring), made 1981-1985      status: CONFIRMED
  reference photo:     https://commons.wikimedia.org/wiki/File:IBM_Model_F_XT_keyboard_(German_QWERTZ_layout)....jpg  [URL cut in the lock CSV; exact file name: see reference-lock.csv] (from reference-lock.md, Dec 10, 2026); shows: Cream-white case, beige keys with a few grey modifiers, square badge top-left.
  camera:              top face flat to the camera (keyboard stood up facing the viewer)
  5 landmarks:         1. Wide cream-white slab with a stepped front edge | 2. Left block of function keys in two columns of five | 3. Main letter block of beige keycaps | 4. Long spacebar on the bottom row | 5. Square badge plate at the top-left of the case
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         Photo is the German ISO-layout XT variant (US ANSI 83-key layout has the same left F-key block; the Enter shape differs).
  drawn as:            US 83-key layout (the photo is the German XT variant); badge plate blank
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/kb-modelm   (public/icons/museum/kb-modelm.png)
  display name / year: Inland Model M / 1985
  real counterpart:    IBM Model M 101-key keyboard (1391401), family started 1985      status: CONFIRMED
  reference photo:     https://commons.wikimedia.org/wiki/File:Model_M_1391401_keyboard.jpg (from reference-lock.md, Dec 10, 2026); shows: Light grey-cream case, grey and dark-grey keys, badge top-left, indicator LEDs top-right.
  camera:              top face flat to the camera (keyboard stood up facing the viewer)
  5 landmarks:         1. Wide light-grey slab with a deep rear edge | 2. Function-key row across the top | 3. Dark-grey modifier keys framing the light letter keys | 4. Numeric keypad and arrow cluster on the right | 5. Square badge top-left and three LEDs top-right
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         none recorded
  drawn as:            badge plate left blank (no logo); three lights over the pad
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/kb-extended   (public/icons/museum/kb-extended.png)
  display name / year: Orchard Extended Keyboard / 1987
  real counterpart:    Apple Extended Keyboard (M0115), 1987, Apple Desktop Bus, 105 keys      status: CONFIRMED
  reference photo:     https://commons.wikimedia.org/wiki/File:Apple_Extended_Keyboard_M0115.jpg (from reference-lock.md, Dec 10, 2026); shows: Platinum-beige case with grey-beige keys, indicator LEDs top-right, deep serrated body.
  camera:              top face flat to the camera (keyboard stood up facing the viewer)
  5 landmarks:         1. Wide platinum slab | 2. 15 function keys across the top | 3. Three LED indicators at the top-right | 4. Numeric keypad plus arrow and editing cluster on the right | 5. Long spacebar and a logo spot at the lower-left of the case
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         none recorded
  drawn as:            logo spot at the lower left left blank
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/kb-natural   (public/icons/museum/kb-natural.png)
  display name / year: Microsquish Natural Keyboard / 1994
  real counterpart:    Microsoft Natural Keyboard, introduced 6 Sep 1994, released Oct 1994, $99.99 (the Win95 Windows/Menu keys came ...      status: PARTIAL
  reference photo:     https://commons.wikimedia.org/wiki/File:MicrosoftNaturalKeyboardGen1.jpg (from reference-lock.md, Dec 10, 2026); shows: Cream-white, split gull-wing layout with a raised middle and a wide front palm rest.
  camera:              top face flat to the camera (keyboard stood up facing the viewer)
  5 landmarks:         1. Two key halves angled in a V with a gap in the middle | 2. Raised central arch (gull wing) | 3. Wide palm rest across the front | 4. Cream-white body with light keys | 5. Curved overall outline, wider at the front
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         Photo not checked key by key for the absence of Windows keys (the 1994 original has none).
  drawn as:            split halves shown by staggered rows and the widening raised arch; no side faces
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/kb-g15   (public/icons/museum/kb-g15.png)
  display name / year: Logiclick G15 / 2005
  real counterpart:    Logitech G15 (first G-series keyboard), launched Oct 2005, $79.99, 18 G-keys, fold-up LCD, blue backlight ...      status: PARTIAL
  reference photo:     https://commons.wikimedia.org/wiki/File:Logitech_G15_Keyboard.jpg (from reference-lock.md, Dec 10, 2026); shows: Silver and black frame, blue-lit keys, tilting LCD pod on top.
  camera:              top face flat to the camera (keyboard stood up facing the viewer)
  5 landmarks:         1. Raised LCD pod centred on top | 2. Block of G-keys down the left side | 3. Blue-lit keys on a dark base | 4. Silver trim bar framing the keys | 5. Palm rest across the front
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         Photos may be the 2005 v1 or the later refresh; not confirmed which. Key counts for the G-key block not confirmed from a source.
  drawn as:            keys at a 3 px pitch so the 18 G-keys (3 x 6), the LCD pod, the arrows and the pad fit 18-110; LCD shows a lit blank screen
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/kb-blackwidow   (public/icons/museum/kb-blackwidow.png)
  display name / year: Lazer Redback / 2010
  real counterpart:    Razer BlackWidow (original), announced Aug/Sep 2010, Cherry MX Blue, NO backlight; the backlit one is the Blac ...      status: PARTIAL
  reference photo:     https://commons.wikimedia.org/wiki/File:Razer_BlackWidow_Ultimate_2014_Elite_Mechanical_Gaming_Keyboard.jpg (from reference-lock.md, Dec 10, 2026); shows: Matte black, raised keycaps; the 2014 Ultimate photo is green-lit.
  camera:              top face flat to the camera (keyboard stood up facing the viewer)
  5 landmarks:         1. Wide matte-black slab | 2. Raised keys with visible gaps | 3. Full-size layout with a numeric pad | 4. Small logo spot at the top right (reference only) | 5. No backlight on the 2010 original, so no glow
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         No photo of the 2010 original found; the photo is a later model. Original's exact logo spot and side-key layout are unconfirmed.
  drawn as:            no backlight (2010 original); the five macro keys of the original are not drawn (side-key layout unconfirmed, and they do not fit the 18-110 box at this key pitch); logo spot left blank
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/kb-k70   (public/icons/museum/kb-k70.png)
  display name / year: Coresail K70 / 2013
  real counterpart:    Corsair Vengeance K70, announced 21 Mar 2013, Cherry MX Red, brushed aluminium top, red backlight      status: CONFIRMED
  reference photo:     https://cdn.mos.cms.futurecdn.net/e26e2164eb38064140c1a7ba67ef31ab-1920-80.jpg (from reference-lock.md, Dec 10, 2026); shows: Black brushed-aluminium plate, red-lit keys, red textured WASD and 1-6 keys, wrist rest.
  camera:              top face flat to the camera (keyboard stood up facing the viewer)
  5 landmarks:         1. Black brushed-metal plate across x18-110 | 2. Textured red WASD and 1-6 key cluster | 3. Row of media keys at the top right | 4. Wide wrist rest along the front edge | 5. Floating black keycaps with a thin red under-glow
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         The PC Gamer image is a product shot (review of the K70).
  drawn as:            wrist rest kept as the bottom band; red textured WASD and 1-6 keys
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/kb-magic   (public/icons/museum/kb-magic.png)
  display name / year: Orchard Wonder Keyboard / 2015
  real counterpart:    Apple Magic Keyboard, introduced 13 Oct 2015, wireless, built-in battery charged by Lightning      status: PARTIAL
  reference photo:     https://commons.wikimedia.org/wiki/File:Apple_Keyboards_2nd_3rd_Gen_right.png (from reference-lock.md, Dec 10, 2026); shows: Silver aluminium slab, white keys with grey legends, very low profile.
  camera:              top face flat to the camera (keyboard stood up facing the viewer)
  5 landmarks:         1. Very thin silver slab, wide and flat | 2. White flat keys in tight rows | 3. Rounded corners on a clean silver border | 4. Full-size layout with a number pad | 5. Short arrow cluster on the bottom right
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         The Commons photo shows two generations side by side; which one is the 2015 Magic Keyboard is not labelled. Model number not verified this pass.
  drawn as:            drawn as the 2015 Magic Keyboard: compact, NO number pad, half-height arrows (the lock's landmark 4 'number pad' belongs to the 2017 keyboard; flagged)
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/kb-60he   (public/icons/museum/kb-60he.png)
  display name / year: Hooting 60HE / 2022
  real counterpart:    Wooting 60HE, first batch shipped Jun-Aug 2022 (Wooting posts), magnetic Hall-effect switches; announced late ...      status: CONFIRMED
  reference photo:     https://cdn.mos.cms.futurecdn.net/oQaqiCa4RjBFmjydjqgRuC-1920-80.jpg (from reference-lock.md, Dec 10, 2026); shows: Black 60% board, black keys with front-printed legends, optional yellow strap, RGB underglow.
  camera:              top face flat to the camera (keyboard stood up facing the viewer)
  5 landmarks:         1. Compact black 60% slab (about 3:1 wide) | 2. Yellow strap loop at the upper-left corner | 3. Five rows of black keys with no function row or arrows | 4. Thick black chassis rim | 5. Thin RGB glow strip along the edge
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         Announce date not re-verified this pass.
  drawn as:            yellow strap loop, USB-C port on the back edge, RGB strip along the front edge
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/ms-wooden   (public/icons/museum/ms-wooden.png)
  display name / year: Stanbridge wooden mouse / 1964
  real counterpart:    Douglas Engelbart's first mouse prototype (built 1964, shown 9 Dec 1968); the CHM photo is a replica      status: PARTIAL
  reference photo:     https://commons.wikimedia.org/wiki/File:Douglas_Engelbart%27s_prototype_mouse_-_Computer_History_Museum.jpg (from reference-lock.md, Dec 10, 2026); shows: Warm walnut wooden box with grain, one red button at the front, braided cable.
  camera:              top face flat to the camera, mouse seen from above, cable leaving the top edge
  5 landmarks:         1. Chunky rounded-rectangle wooden block | 2. Warm walnut grain stripes | 3. Single red button on top near the front | 4. Braided cable leaving the front | 5. Metal wheel edge showing at the base
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         The photo is a CHM replica (its placard says so); the original SRI photo is not freely linked. Wheel layout not seen in the photo.
  drawn as:            L5 'metal wheel edge' is not visible from above: replaced by darker rounded corner chamfers; cable drawn as a two-tone braid
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/ms-alto   (public/icons/museum/ms-alto.png)
  display name / year: Copyrox Alto mouse / 1973
  real counterpart:    Xerox Alto mouse, 1973, three buttons      status: CONFIRMED
  reference photo:     https://commons.wikimedia.org/wiki/File:Xerox_Alto_mouse_-_Computer_History_Museum.jpg (from reference-lock.md, Dec 10, 2026); shows: Cream-yellow shell, three black buttons in a row, cable with a grey D connector.
  camera:              top face flat to the camera, mouse seen from above, cable leaving the top edge
  5 landmarks:         1. Small cream-yellow shell, rounded front | 2. Row of three black buttons at the front | 3. Wire leaving the back | 4. Grey D-sub connector at the cable end (optional) | 5. Slightly flat top
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         none recorded
  drawn as:            L3 'wire leaving the back' drawn out of the top edge (R3 cable rule); L5 'flat top' replaced by the grey D-sub connector at the cable end (L4)
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/ms-lisa   (public/icons/museum/ms-lisa.png)
  display name / year: Orchard Lisa mouse / 1983
  real counterpart:    Apple Lisa mouse, 1983, one button      status: CONFIRMED
  reference photo:     https://commons.wikimedia.org/wiki/File:Apple_Museum_(Prague)_Lisa_Mouse_(1983).jpg (from reference-lock.md, Dec 10, 2026); shows: Olive-khaki beige square box, one wide button across the front.
  camera:              top face flat to the camera, mouse seen from above, cable leaving the top edge
  5 landmarks:         1. Boxy olive-khaki shell, nearly square | 2. Single wide rectangular button across the front | 3. Flat top with a sharp front edge | 4. Cable leaving the bottom edge | 5. Darker seam line under the button
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         none recorded
  drawn as:            L4 'cable leaving the bottom edge' drawn out of the top edge (R3 cable rule)
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/ms-green   (public/icons/museum/ms-green.png)
  display name / year: Microsquish Mouse / 1983
  real counterpart:    Microsoft Mouse ('green-eyed mouse'), 1983, two green buttons      status: CONFIRMED
  reference photo:     https://commons.wikimedia.org/wiki/File:The_first_Microsoft_mouse_(2356496571).jpg (from reference-lock.md, Dec 10, 2026); shows: Pale yellow shell with two teal-green buttons.
  camera:              top face flat to the camera, mouse seen from above, cable leaving the top edge
  5 landmarks:         1. Pale-yellow wedge shell, rounded back | 2. Two teal-green buttons side by side at the front | 3. Cable out the front | 4. Slight shoulder slope toward the back | 5. Pale body against dark teal
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         none recorded
  drawn as:            as the landmarks
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/ms-mouseman   (public/icons/museum/ms-mouseman.png)
  display name / year: Logiclick MouseMarshal / 1990
  real counterpart:    Logitech MouseMan (right, left and large versions), 1990 (Logitech's own milestones PDF)      status: PARTIAL
  reference photo:     https://commons.wikimedia.org/wiki/File:ADB_logitech_mouseman_(2215463902).jpg (from reference-lock.md, Dec 10, 2026); shows: Grey-white sculpted shell (the ADB unit), black OEM version in the M-S38 photo.
  camera:              top face flat to the camera, mouse seen from above, cable leaving the top edge
  5 landmarks:         1. Sculpted right-hand hump, higher on the right | 2. Thumb groove on the left edge | 3. Three buttons (left, small middle, right) | 4. Cable out the front | 5. Two-tone grey-white body
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         Neither Commons photo is confirmed as the 1990 original (the M-S38 is a black OEM unit). The UPI 1991 article fetch got a 403.
  drawn as:            as the landmarks
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/ms-intellimouse   (public/icons/museum/ms-intellimouse.png)
  display name / year: Microsquish WiseMouse / 1996
  real counterpart:    Microsoft IntelliMouse (first mainstream scroll-wheel mouse), 1996      status: PARTIAL
  reference photo:     https://commons.wikimedia.org/wiki/File:Microsoft_IntelliMouse_Explorer_40A.jpg (from reference-lock.md, Dec 10, 2026); shows: Off-white shell; the photo is the 1999 Explorer, silver and white, not the 1996 mouse.
  camera:              top face flat to the camera, mouse seen from above, cable leaving the top edge
  5 landmarks:         1. Hump shell with a rounded back | 2. Two big front buttons with a scroll wheel between them | 3. Wheel is a ribbed dark disc | 4. Cable out the front | 5. Off-white body with grey seams
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         No photo of the 1996 original verified (the linked one is the later Explorer); shell colour of the 1996 unit unconfirmed.
  drawn as:            shell drawn off-white; the 1996 colour is unconfirmed (photo is the 1999 Explorer)
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/ms-optical   (public/icons/museum/ms-optical.png)
  display name / year: Microsquish WiseMouse Optical / 2000
  real counterpart:    Microsoft IntelliMouse Optical (ambidextrous), introduced Jan 2000, on sale Apr 2000; the IntelliEye sensor fi ...      status: PARTIAL
  reference photo:     https://commons.wikimedia.org/wiki/File:Microsoft_IntelliEye_mouse_1.jpg (from reference-lock.md, Dec 10, 2026); shows: White symmetrical shell, silver or white, red sensor light under it.
  camera:              top face flat to the camera, mouse seen from above, cable leaving the top edge
  5 landmarks:         1. Symmetrical white hump shell (same on both sides) | 2. Scroll wheel between two buttons | 3. Soft red glow from the sensor (underside, optional edge glow) | 4. Cable out the front | 5. Clean white body with light grey seams
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         The Commons photo is the IntelliEye model (1999), not clearly the 2000 Optical; the 2000 date comes from a secondary summary (the Wikipedia IntelliMouse page).
  drawn as:            red sensor light drawn as a faint 1 px edge at the rear only
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/ms-mx518   (public/icons/museum/ms-mx518.png)
  display name / year: Logiclick MX518 / 2005
  real counterpart:    Logitech MX518, announced Mar 2005, released Apr 2005, 1600 dpi, successor to the MX510      status: CONFIRMED
  reference photo:     https://commons.wikimedia.org/wiki/File:Logitech_MX-518_Old_and_New_Front.JPG (from reference-lock.md, Dec 10, 2026); shows: Dark grey/black shell with dimpled metallic-grey rubber grips.
  camera:              top face flat to the camera, mouse seen from above, cable leaving the top edge
  5 landmarks:         1. Asymmetric hump shell | 2. Dimpled rubber side grips | 3. Two big buttons plus a scroll wheel | 4. Two thumb buttons on the left side | 5. Two small dpi buttons behind the wheel
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         none recorded
  drawn as:            L4 thumb buttons shown as two small dark tabs at the left edge
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/ms-deathadder   (public/icons/museum/ms-deathadder.png)
  display name / year: Lazer DoomAdder / 2006
  real counterpart:    Razer DeathAdder (original), launched mid-Dec 2006, 1800 dpi, blue lit logo and wheel      status: PARTIAL
  reference photo:     https://commons.wikimedia.org/wiki/File:Razer_DeathAdder_2013_Edition-front_oblique-ar_16to10-fs_PNr%C2%B00400.jpg (from reference-lock.md, Dec 10, 2026); shows: Matte black, deep tall hump, blue light on the logo and wheel (original); the 2013 photo is green.
  camera:              top face flat to the camera, mouse seen from above, cable leaving the top edge
  5 landmarks:         1. Tall asymmetric black hump | 2. Left thumb rest curve with two side buttons | 3. Two big buttons with a scroll wheel | 4. Blue-lit wheel (original) | 5. Logo glow spot at the rear
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         The photo is the 2013 Edition (green); the original 2006 look is only known from the text (blue).
  drawn as:            blue wheel and a plain blue rear glow (2006 original), not the green of the 2013 photo
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)

  id:                  museum/ms-superlight   (public/icons/museum/ms-superlight.png)
  display name / year: Logiclick G Pro X Featherweight / 2020
  real counterpart:    Logitech G Pro X Superlight, announced 18 Nov 2020, under 63 g, wireless      status: CONFIRMED
  reference photo:     https://cdn.mos.cms.futurecdn.net/UjoRUS3HxUtXdDwLMYz2G5-2048-80.jpg (from reference-lock.md, Dec 10, 2026); shows: Smooth matte shell with no holes, small G logo near the back, tiny blue LED near the front (black version); the linked photo is the white version.
  camera:              top face flat to the camera, mouse seen from above, cable leaving the top edge
  5 landmarks:         1. Smooth solid hump with no holes | 2. Fine seam line splitting the two main buttons | 3. Small scroll wheel with a silver ring | 4. Thin side thumb buttons on the left | 5. Tiny status LED dot near the front
  NOT DRAWN badge:     any maker badge, logo or legend (blank plate or omitted)
  unconfirmed:         The black-version photo I used for colour has no recorded source link; the linked photo is the white one. The Commons Superlight photo is the 2023 Superlight 2 (pink), not this model.
  drawn as:            drawn in the black launch colour (photo is white); no cable (wireless)
  status line:         APPROVED by Andrew (proof sheet, Dec 10, 2026)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icon_batch0 import N, R, RIM, Icon  # noqa: E402
from icon_batch1 import BOUNCE, EMITTERS, ROUGH, SHADOW, cap_colours, finish  # noqa: E402
from shrink_icons import save_small  # noqa: E402

# New hue-shifted ramps, dark to light (cool violet shadows, warm lights).
# Sampled from the reference photos, then shifted. None of them repeats a
# colour already in R, so richen() keeps each material apart.
R.update({
    "cream": [(50, 44, 52), (98, 88, 86), (148, 136, 120), (194, 182, 156), (226, 216, 190), (246, 240, 220)],
    "kgrey": [(44, 44, 58), (84, 84, 98), (128, 126, 136), (170, 168, 170), (208, 204, 198), (236, 232, 222)],
    "kmid": [(30, 30, 44), (58, 58, 74), (90, 90, 104), (124, 122, 132), (158, 156, 160)],
    "plat": [(52, 50, 60), (98, 96, 100), (144, 140, 136), (186, 182, 172), (218, 214, 202), (238, 234, 222)],
    "black": [(9, 8, 17), (19, 18, 31), (33, 31, 47), (51, 49, 67), (77, 75, 93), (111, 109, 125)],
    "dgrey": [(17, 17, 27), (35, 35, 49), (57, 57, 73), (85, 85, 101), (119, 119, 133)],
    "grip": [(40, 42, 56), (72, 76, 92), (110, 114, 128), (152, 156, 164), (196, 198, 200)],
    "yel": [(82, 52, 12), (150, 104, 20), (212, 162, 34), (244, 208, 82), (252, 236, 158)],
    "olive": [(24, 28, 18), (48, 56, 32), (78, 88, 50), (110, 120, 72), (148, 156, 102), (184, 188, 136)],
    "khaki": [(46, 40, 30), (88, 78, 54), (132, 120, 84), (170, 158, 116), (202, 192, 148), (228, 220, 182)],
    "pyel": [(68, 56, 38), (126, 110, 70), (182, 166, 108), (220, 208, 148), (242, 234, 188), (250, 246, 216)],
    "wht": [(60, 60, 74), (112, 112, 124), (164, 162, 168), (206, 204, 202), (234, 232, 226), (250, 248, 240)],
    "paper": [(92, 88, 90), (150, 146, 140), (200, 196, 184), (232, 228, 214), (248, 246, 236)],
})

# R6: the cool lower-right bounce goes on these plastics and metals too
# (richen() applies it to materials in BOUNCE); khaki, cream and wood keep a
# rough-surface speckle (ROUGH).
BOUNCE.update({"wood", "cream", "kgrey", "kmid", "plat", "black", "dgrey", "grip", "pyel", "wht", "khaki", "olive", "petg"})
ROUGH.update({"khaki", "olive"})

FIELD = (19, 109)          # usable interior; the outline lands on 18 and 110


# ---------------------------------------------------------------- helpers
def rect(ic, x0, y0, x1, y1, m, s):
    for y in range(y0, y1):
        for x in range(x0, x1):
            ic.put(x, y, m, s)


def slab(ic, x0, y0, x1, y1, m, s, r=2):
    """A flat top face with rounded corners and a bevel: lit top and left
    band, darker bottom and right band. Top view only, no side faces."""
    cells = []
    for y in range(y0, y1):
        for x in range(x0, x1):
            dx = min(x - x0, x1 - 1 - x)
            dy = min(y - y0, y1 - 1 - y)
            if dx < r and dy < r and (r - dx) ** 2 + (r - dy) ** 2 > r * r + 1:
                continue
            cells.append((x, y))
            k = s
            if y == y0 or x == x0:
                k = s + 2
            elif y == y0 + 1 or x == x0 + 1:
                k = s + 1
            elif y == y1 - 1 or x == x1 - 1:
                k = s - 1
            ic.put(x, y, m, k)
    return cells


def cap(ic, x, y, w, h, m, s):
    """One keycap seen from above: lit top row, body, dark bottom row."""
    if hasattr(ic, "caps"):
        ic.caps.update((xx, yy) for yy in range(y, y + h) for xx in range(x, x + w))
    for yy in range(y, y + h):
        for xx in range(x, x + w):
            k = s + 2 if yy == y else (s - 1 if yy == y + h - 1 and h > 2 else s)
            if xx == x and yy != y:
                k = max(k, s + 1) if yy != y + h - 1 else k
            ic.put(xx, yy, m, k)


def shadow_of(ic, cells, dx=3, dy=3):
    """Floor shadow: the object's own outline moved down-right, half density."""
    cs = set(cells)
    for (x, y) in cs:
        q = (x + dx, y + dy)
        if q not in cs and (q[0] + q[1]) % 2 == 0:
            ic.raw(q[0], q[1], SHADOW)


def warm_rim(im, cells, mats):
    """S5: the first pixel inside the outline on the lit top and left edges
    takes the top step of its material (emitters and ink left alone)."""
    px = im.load()
    cs = set(cells)
    for (x, y) in cells:
        if (x, y - 1) in cs and (x - 1, y) in cs:
            continue
        m = mats.get((x, y))
        if not m or m in EMITTERS or m == "ink":
            continue
        px[x, y] = R[m][-1]


def materials(ic):
    look = {}
    for m, r in R.items():
        for c in r:
            look.setdefault(c, m)
    return {q: look.get(c) for q, c in ic.p.items()}


def render(ic, cells):
    mats = materials(ic)
    shadow_of(ic, cells)
    im = finish(ic)
    warm_rim(im, cells, mats)
    return cap_colours(im, 64)


# ---------------------------------------------------------------- keyboards
# Key layout in key units (u). One unit is `pitch` px; a cap is the unit less
# a 1 px gap. 0 = a gap of that width. Rows of the full-size 101/104-key
# board: function row, then five rows.
MAIN = [
    [(1, "m"), (1, 0), (1, "k"), (1, "k"), (1, "k"), (1, "k"), (0.5, 0), (1, "k"), (1, "k"), (1, "k"), (1, "k"), (0.5, 0), (1, "k"), (1, "k"), (1, "k"), (1, "k")],
    [(1, "k")] * 13 + [(2, "m")],
    [(1.5, "m")] + [(1, "k")] * 12 + [(1.5, "m")],
    [(1.75, "m")] + [(1, "k")] * 11 + [(2.25, "m")],
    [(2.25, "m")] + [(1, "k")] * 10 + [(2.75, "m")],
    [(1.5, "m"), (1, 0), (1.5, "m"), (7, "k"), (1.5, "m"), (1, 0), (1.5, "m")],
]
NAV = [[(1, "m")] * 3, [(1, "m")] * 3, [(1, "m")] * 3, [(3, 0)], [(1, 0), (1, "m"), (1, 0)], [(1, "m")] * 3]
PAD = [[(4, 0)], [(1, "m")] * 4, [(1, "k")] * 3 + [(1, "M2")], [(1, "k")] * 3 + [(1, 0)], [(1, "k")] * 3 + [(1, "M2")], [(2, "k"), (1, "k"), (1, 0)]]


def keys(ic, x0, y0, blocks, pitch, kh, kinds, frow_gap=2, row_pitch=None):
    """Draw blocks of key rows side by side. blocks = [(rows, gap_after_px)].
    kinds maps "k"/"m" to (material, step); a callable can pick per key.
    Returns the field width."""
    row_pitch = row_pitch or kh + 1
    x = x0
    for rows, gap in blocks:
        width = 0
        for r, row in enumerate(rows):
            y = y0 + r * row_pitch + (frow_gap if r else 0)
            u = 0.0
            for (w, kind) in row:
                a = x + round(u * pitch)
                b = x + round((u + w) * pitch) - 1
                if kind:
                    tall = kind.endswith("2")
                    base = kind.rstrip("2").lower()
                    m, s = kinds(base, r, a - x0) if callable(kinds) else kinds[base]
                    cap(ic, a, y, b - a, kh + (row_pitch + (0 if r else frow_gap) if tall else 0), m, s)
                u += w
            width = max(width, round(u * pitch) - 1)
        x += width + gap
    return x - x0 - gap


def unbed(ic, x0, y0, x1, y1, case, s):
    """Keep the dark key bed only as the 1 px gap round each cap; empty
    spaces in the key field show the case plastic."""
    caps = getattr(ic, "caps", set())
    for y in range(y0, y1):
        for x in range(x0, x1):
            if (x, y) in caps:
                continue
            if not any((x + dx, y + dy) in caps for dx in (-1, 0, 1) for dy in (-1, 0, 1)):
                ic.put(x, y, case, s)


def board(ic, x0, y0, x1, y1, case, s, r=3):
    return slab(ic, x0, y0, x1, y1, case, s, r)


def full_board(ic, case, cs, kinds, top=6, bottom=4, pitch=4, extra=None, domed=False):
    """A full-size board: main block, navigation block and number pad."""
    blocks = [(MAIN, 2), (NAV, 2), (PAD, 0)]
    width = 89 if pitch == 4 else None
    x0 = FIELD[0]
    h = 3 + 2 + 5 * 4 - 1 + 1
    y0 = 64 - (h + top + bottom) // 2
    cells = (dome_slab if domed else board)(ic, x0, y0, x0 + width + 2, y0 + top + h + bottom, case, cs, 3)
    rect(ic, x0 + 1, y0 + top - 1, x0 + width + 1, y0 + top + h, case, cs - 1)    # darker key bed
    ic.caps = set()
    keys(ic, x0 + 1, y0 + top, blocks, pitch, 3, kinds)
    unbed(ic, x0 + 1, y0 + top - 1, x0 + width + 1, y0 + top + h, case, cs)
    return cells, x0, y0, width, h


def kb_modelm():
    ic = Icon()
    cells, x0, y0, w, h = full_board(ic, "cream", 3, {"k": ("kgrey", 3), "m": ("kmid", 1)}, top=7, bottom=4)
    rect(ic, x0 + 3, y0 + 2, x0 + 9, y0 + 5, "kmid", 3)          # blank badge plate, top left (no logo)
    for i in range(3):                                         # three indicator lights over the pad
        ic.raw(x0 + w - 12 + i * 5, y0 + 3, R["lime"][2])
        ic.raw(x0 + w - 11 + i * 5, y0 + 3, R["lime"][1])
    rect(ic, x0 + 1, y0 + 1, x0 + w + 1, y0 + 2, "cream", 5)    # deep rear edge reads as a lit band
    return render(ic, cells)


def kb_modelf():
    ic = Icon()
    # 83-key PC keyboard: function keys in two columns on the left, main
    # block, number pad merged on the right; no separate arrow block.
    frows = [[(1, "m"), (1, "m")]] * 5
    main = [
        [(1, "m")] + [(1, "k")] * 12 + [(2, "m")],
        [(1.5, "m")] + [(1, "k")] * 12 + [(1.5, "M2")],
        [(1.75, "m")] + [(1, "k")] * 11 + [(1.25, 0)],
        [(1.25, "m")] + [(1, "k")] * 11 + [(1.75, "m")],
        [(1.5, "m"), (9, "k"), (1.5, "m"), (3, 0)],
    ]
    pad = [[(1, "m")] * 4, [(1, "k")] * 3 + [(1, "m")], [(1, "k")] * 3 + [(1, "M2")], [(1, "k")] * 3 + [(1, 0)], [(2, "k"), (1, "k"), (1, 0)]]
    h = 5 * 4 - 1
    top, bottom = 7, 6
    y0 = 64 - (h + top + bottom) // 2
    x0 = FIELD[0]
    cells = slab(ic, x0, y0, x0 + 91, y0 + top + h + bottom, "cream", 3, 3)
    rect(ic, x0 + 2, y0 + top - 1, x0 + 89, y0 + top + h, "cream", 2)
    keys(ic, x0 + 2, y0 + top, [(frows, 3), (main, 3), (pad, 0)], 4, 3, {"k": ("beige", 4), "m": ("kgrey", 2)}, frow_gap=0)
    rect(ic, x0 + 3, y0 + 2, x0 + 9, y0 + 5, "kmid", 3)          # square badge plate, blank
    for x in range(x0 + 2, x0 + 89):                            # stepped front edge
        ic.put(x, y0 + top + h + 3, "cream", 1)
    return render(ic, cells)


def kb_extended():
    ic = Icon()
    frow = [(1, "m"), (1, 0)] + [(1, "k")] * 4 + [(0.5, 0)] + [(1, "k")] * 4 + [(0.5, 0)] + [(1, "k")] * 4
    main = [frow] + MAIN[1:]
    nav = [[(1, "k")] * 3] + NAV[1:]                         # F13-F15 over the arrow block
    pad = [[(4, 0)]] + PAD[1:]
    x0 = FIELD[0]
    h = 3 + 2 + 5 * 4 - 1 + 1
    top, bottom = 7, 6
    y0 = 64 - (h + top + bottom) // 2
    cells = slab(ic, x0, y0, x0 + 91, y0 + top + h + bottom, "plat", 3, 3)
    rect(ic, x0 + 1, y0 + top - 1, x0 + 90, y0 + top + h, "plat", 2)
    ic.caps = set()
    keys(ic, x0 + 1, y0 + top, [(main, 2), (nav, 2), (pad, 0)], 4, 3, {"k": ("kgrey", 3), "m": ("kmid", 3)})
    unbed(ic, x0 + 1, y0 + top - 1, x0 + 90, y0 + top + h, "plat", 3)
    for i in range(3):                                         # three lights at the top right
        ic.raw(x0 + 76 + i * 4, y0 + 3, R["lime"][2])
    rect(ic, x0 + 3, y0 + top + h + 2, x0 + 8, y0 + top + h + 4, "plat", 4)   # plain spot, lower left (logo not drawn)
    return render(ic, cells)


def kb_blackwidow():
    ic = Icon()
    cells, x0, y0, w, h = full_board(ic, "black", 2, {"k": ("dgrey", 2), "m": ("dgrey", 1)}, top=6, bottom=5, domed=True)
    rect(ic, x0 + w - 6, y0 + 2, x0 + w - 1, y0 + 4, "black", 4)   # plain spot, top right (logo not drawn)
    cells += cable(ic, [(x0 + 30, y0 - 1), (x0 + 30, y0 - 6), (x0 + 24, y0 - 10)], "dgrey", 2)   # cord off the back edge
    cells += boot(ic, x0 + 29, y0 - 1, "dgrey")
    return render(ic, cells)


def kb_k70():
    ic = Icon()
    red_keys = set()

    def kinds(kind, row, xoff):
        # textured red WASD and 1-6 (rows 1-3 of the main block, left side)
        if kind == "k" and ((row == 1 and 4 <= xoff <= 26) or (row == 2 and 8 <= xoff <= 12) or (row == 3 and 7 <= xoff <= 15)):
            return ("red", 1)
        return ("black", 2) if kind == "k" else ("black", 1)

    x0 = FIELD[0]
    h = 3 + 2 + 5 * 4 - 1 + 1
    top, bottom, rest = 7, 2, 9
    y0 = 64 - (h + top + bottom + rest) // 2
    cells = slab(ic, x0, y0, x0 + 91, y0 + top + h + bottom, "alu", 1, 2)       # dark brushed plate
    rect(ic, x0 + 1, y0 + top - 1, x0 + 90, y0 + top + h, "red", 0)    # red under-glow between the floating caps
    keys(ic, x0 + 1, y0 + top, [(MAIN, 2), (NAV, 2), (PAD, 0)], 4, 3, kinds)
    for i in range(4):                                         # media keys, top right
        cap(ic, x0 + 70 + i * 4, y0 + 2, 3, 2, "black", 3)
    rect(ic, x0 + 86, y0 + 2, x0 + 89, y0 + 4, "alu", 3)       # volume roller
    cells += slab(ic, x0 + 4, y0 + top + h + bottom, x0 + 87, y0 + top + h + bottom + rest, "black", 1, 3)   # wrist rest
    for y in range(y0 + top + h + bottom + 2, y0 + top + h + bottom + rest - 1):
        for x in range(x0 + 6, x0 + 85):
            if (x * 3 + y * 5) % 7 == 0:
                ic.put(x, y, "black", 3)                      # soft-touch texture
    return render(ic, cells)


def kb_g15():
    ic = Icon()
    # Narrower pitch (3 px) so the 18 G-keys, the main block, the arrows and
    # the pad all fit the 18-110 box.
    x0 = FIELD[0]
    gk = [[(1, "g")] * 3] * 6
    main = [MAIN[0]] + MAIN[1:]
    h = 3 + 2 + 5 * 4 - 1 + 1
    pod_h, top, bottom, rest = 9, 4, 3, 8
    y0 = 64 - (pod_h + h + top + bottom + rest) // 2
    yk = y0 + pod_h
    cells = slab(ic, x0, yk, x0 + 91, yk + top + h + bottom, "dgrey", 1, 2)
    cells += slab(ic, x0 + 30, y0, x0 + 61, yk + 1, "alu", 2, 2)        # LCD pod, centred on top
    rect(ic, x0 + 33, y0 + 2, x0 + 58, y0 + 8, "cyan", 1)               # the lit screen (no text)
    for x in range(x0 + 34, x0 + 57, 3):
        ic.raw(x, y0 + 4, R["cyan"][2])
    rect(ic, x0 + 1, yk + 1, x0 + 90, yk + 2, "alu", 4)                 # silver trim bar
    rect(ic, x0 + 2, yk + top - 1, x0 + 89, yk + top + h, "blue", 1)     # blue backlight between keys
    keys(ic, x0 + 2, yk + top, [(gk, 3), (main, 2), (NAV, 2), (PAD, 0)], 3, 3,
         {"k": ("black", 2), "m": ("black", 1), "g": ("dgrey", 3)})
    cells += slab(ic, x0 + 2, yk + top + h + bottom, x0 + 89, yk + top + h + bottom + rest, "dgrey", 2, 3)   # palm rest
    return render(ic, cells)


def kb_magic():
    ic = Icon()
    # 2015 Magic Keyboard: compact, no number pad, half-height arrows.
    main = [
        [(1.5, "k")] + [(1, "k")] * 12 + [(1.5, "k")],
        [(1, "k")] * 13 + [(2, "k")],
        [(1.5, "k")] + [(1, "k")] * 12 + [(1.5, "k")],
        [(1.75, "k")] + [(1, "k")] * 11 + [(2.25, "k")],
        [(2.25, "k")] + [(1, "k")] * 10 + [(2.75, "k")],
        [(1, "k")] * 4 + [(5, "k")] + [(1, "k")] * 2 + [(1, "a")] * 3,
    ]
    pitch = 5
    w = round(15 * pitch) - 1
    h = 2 + 1 + 5 * 5 - 1
    x0 = 64 - (w + 6) // 2
    y0 = 64 - (h + 8) // 2
    cells = slab(ic, x0, y0, x0 + w + 6, y0 + h + 8, "alu", 3, 4)
    rect(ic, x0 + 3, y0 + 3, x0 + w + 3, y0 + h + 4, "alu", 2)
    keys(ic, x0 + 3, y0 + 4, [(main, 0)], pitch, 4, {"k": ("wht", 4), "a": ("wht", 3)}, frow_gap=-2, row_pitch=5)
    rect(ic, x0 + 8, y0, x0 + 13, y0 + 1, "chip", 1)                    # charging port on the back edge
    ic.raw(x0 + w, y0 + 1, R["lime"][3])                                # power switch, green when on
    ic.raw(x0 + w + 1, y0 + 1, R["lime"][1])
    return render(ic, cells)


def kb_60he():
    ic = Icon()
    rows = [
        [(1, "k")] * 13 + [(2, "m")],
        [(1.5, "m")] + [(1, "k")] * 12 + [(1.5, "m")],
        [(1.75, "m")] + [(1, "k")] * 11 + [(2.25, "m")],
        [(2.25, "m")] + [(1, "k")] * 10 + [(2.75, "m")],
        [(1.25, "m")] * 3 + [(6.25, "k")] + [(1.25, "m")] * 4,
    ]
    pitch = 5
    w = 15 * pitch - 1
    h = 5 * 5 - 1
    rimw = 4
    x0 = 64 - (w + 2 * rimw) // 2 + 2
    y0 = 64 - (h + 2 * rimw + 3) // 2
    cells = dome_slab(ic, x0, y0, x0 + w + 2 * rimw, y0 + h + 2 * rimw, "black", 2, 3)
    rect(ic, x0 + rimw - 1, y0 + rimw - 1, x0 + rimw + w + 1, y0 + rimw + h + 1, "black", 0)
    keys(ic, x0 + rimw, y0 + rimw, [(rows, 0)], pitch, 4, {"k": ("black", 3), "m": ("black", 2)}, frow_gap=0, row_pitch=5)
    glow = [R["red"][2], R["amber"][2], R["yel"][3], R["lime"][2], R["cyan"][2], R["blue"][3], R["magenta"][2], R["magenta"][3]]
    for x in range(x0 + 3, x0 + w + 2 * rimw - 3):                     # RGB strip along the front edge
        ic.raw(x, y0 + h + 2 * rimw, glow[((x - x0) * len(glow)) // (w + 2 * rimw)])
        cells.append((x, y0 + h + 2 * rimw))
    # yellow strap loop at the upper-left corner
    strap = []                                                          # fabric loop off the top-left corner
    cx, cy = x0 + 1, y0 - 1
    for y in range(cy - 6, cy + 3):
        for x in range(cx - 7, cx + 3):
            e = ((x - cx) / 6.5) ** 2 + ((y - cy) / 5.0) ** 2
            if 0.45 <= e <= 1.0 and (x < x0 + 2 or y < y0):
                ic.put(x, y, "yel", 4 if y < cy - 4 else (3 if y < cy - 1 else 2))
                strap.append((x, y))
    rect(ic, x0 + 44, y0, x0 + 51, y0 + 2, "alu", 2)                    # USB-C port on the back edge
    rect(ic, x0 + 45, y0, x0 + 50, y0 + 1, "chip", 0)
    return render(ic, cells + strap)


def kb_natural():
    ic = Icon()
    # Split gull-wing board seen from above. Each half is turned so its key
    # rows dip toward the middle (a V) and the split between the halves
    # widens toward the front; a lighter raised arch runs down the split and
    # a wide palm rest fills the front.
    x0, x1 = FIELD[0] + 1, FIELD[1] - 1
    y0, y1 = 38, 92
    cells = []
    for y in range(y0, y1):
        t = (y - y0) / (y1 - y0)
        inset = round(7 * (1 - t) ** 1.4)                        # wider at the front
        for x in range(x0 + inset, x1 - inset):
            cells.append((x, y))
            s = 3
            if y == y0 or x == x0 + inset:
                s = 5
            elif y == y0 + 1:
                s = 4
            elif y == y1 - 1 or x == x1 - inset - 1:
                s = 2
            ic.put(x, y, "wht", s)
    cs = set(cells)
    for y in range(y0 + 2, y1 - 13):                             # raised arch down the split, widening forward
        half = 2 + (y - y0) * 2 // 5 // 2
        for x in range(64 - half, 64 + half):
            ic.put(x, y, "wht", 4)
    for y in range(y1 - 12, y1 - 1):                             # palm rest band
        for x in range(x0 + 3, x1 - 3):
            if (x, y) in cs:
                ic.put(x, y, "wht", 2 if (x + y) % 2 == 0 else 3)
    rows = 6
    for r in range(rows):
        for side in (-1, 1):
            n = 7 if r < 5 else 2
            for i in range(n):                                   # i = 0 is the key next to the split
                drop = (n - 1 - i) // 2 if r < 5 else 0          # rows dip toward the middle
                x = 64 + side * (3 + r * 2) + (side * i * 5 if side > 0 else -i * 5 - 4)
                y = y0 + 3 + r * 5 + drop
                if r == 5:                                       # split space bar halves
                    if i == 0:
                        cap(ic, 64 - 18 if side < 0 else 64 + 6, y, 12, 4, "kgrey", 3)
                    continue
                if (x, y) in cs and (x + 3, y + 3) in cs:
                    cap(ic, x, y, 4, 4, "kgrey", 4 if r else 3)
    return render(ic, cells)


def kb_asr33():
    """Front elevation of the whole Teletype terminal (owner, Dec 10)."""
    ic = Icon()
    cells = []
    x0, x1 = 24, 104
    cells += slab(ic, 30, 92, 98, 110, "olive", 2, 2)                # olive stand
    rect(ic, 34, 96, 94, 98, "olive", 1)
    cells += slab(ic, x0, 44, x1, 92, "cream", 3, 4)                  # cream upper housing
    cells += slab(ic, 40, 30, 92, 45, "cream", 4, 3)                  # platen hood
    for x in range(42, 90):                                           # paper roll (cylinder seen side-on)
        cells.append((x, 26))
        ic.put(x, 26, "paper", 2)
        for y in range(27, 30):
            ic.put(x, y, "paper", 3 if y == 27 else 2)
            cells.append((x, y))
    cells += slab(ic, 52, 19, 82, 27, "paper", 3, 1)                  # paper sheet rising out
    cells += slab(ic, x0 + 1, 58, 46, 90, "olive", 2, 2)              # tape reader/punch block, left
    rect(ic, 30, 64, 42, 67, "tape", 1)                               # tape slot
    rect(ic, 30, 72, 42, 74, "olive", 4)
    cells += slab(ic, 48, 74, x1 - 2, 92, "olive", 3, 2)              # keyboard shelf
    for r in range(4):                                                # round grey key tops, staggered
        for i in range(9 - (r == 3) * 2):
            x = 51 + r * 2 + i * 6
            y = 76 + r * 4
            if x + 3 < x1 - 3:
                for dx, dy, s in ((1, 0, 4), (2, 0, 4), (0, 1, 3), (1, 1, 3), (2, 1, 3), (3, 1, 2), (1, 2, 1), (2, 2, 1)):
                    ic.put(x + dx, y + dy, "kgrey", s)
    return render(ic, cells)


# ---------------------------------------------------------------- mice
def shell(ic, cx, y0, y1, half, m, s, skew=0.0):
    """A mouse body seen from straight above. half(t) gives the half width at
    t (0 front/top to 1 back/bottom); skew shifts the hump to one side."""
    cells = []
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0 - 1)
        hw = half(t)
        off = skew * t
        for x in range(round(cx - hw + off), round(cx + hw + off) + 1):
            cells.append((x, y))
            nx = (x - (cx + off)) / max(1.0, hw)
            ic.put(x, y, m, s + dome(nx, t))
    return cells


def dome(nx, t):
    """Step offset for a rounded top face: lit on the left and toward the
    front (key light top-left), falling off to the right and the rear."""
    k = 0
    k += 2 if nx < -0.62 else (1 if nx < -0.2 else (0 if nx < 0.3 else (-1 if nx < 0.72 else -2)))
    k += 1 if t < 0.1 else (-1 if t > 0.88 else 0)
    return max(-2, min(2, k))


def dome_slab(ic, x0, y0, x1, y1, m, s, r):
    """A boxy shell from above: rounded corners, domed shading."""
    cells = slab(ic, x0, y0, x1, y1, m, s, r)
    for (x, y) in cells:
        nx = (x - (x0 + x1) / 2) / ((x1 - x0) / 2)
        t = (y - y0) / max(1, y1 - y0 - 1)
        if 1 < x - x0 < x1 - x0 - 2 and 1 < y - y0 < y1 - y0 - 2:
            ic.put(x, y, m, s + dome(nx, t))
    return cells


def boot(ic, cx, y, m="black"):
    """Cable strain-relief boot where the cord leaves the shell."""
    out = []
    for yy in range(y - 4, y + 1):
        for x in range(cx - 1, cx + 3):
            ic.put(x, yy, m, 3 if x == cx - 1 else (1 if x == cx + 2 else 2))
            out.append((x, yy))
    return out


def egg(front, back, pinch=0.0):
    def f(t):
        import math
        r = front + (back - front) * t
        end = math.sqrt(max(0.0, 1 - (2 * t - 1) ** 6))
        return r * end * (1 - pinch * math.sin(math.pi * t) ** 2)
    return f


def cable(ic, pts, m="dgrey", s=2):
    out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(abs(x1 - x0), abs(y1 - y0))
        for i in range(n + 1):
            x = round(x0 + (x1 - x0) * i / max(1, n))
            y = round(y0 + (y1 - y0) * i / max(1, n))
            for dx in (0, 1, 2):
                ic.put(x + dx, y, m, s + (1 - dx))
                out.append((x + dx, y))
    return out


def seam(ic, cells, y, m, s):
    cs = set(cells)
    for (x, yy) in cells:
        if yy == y:
            ic.put(x, y, m, s)
    return cs


def buttons(ic, cells, y_split, xs_split, m, s):
    cs = set(cells)
    for (x, y) in cells:
        if y == y_split or (y < y_split and x in xs_split):
            ic.put(x, y, m, s)


def wheel(ic, cx, y, m="dgrey", h=7):
    for yy in range(y, y + h):
        for x in range(cx - 1, cx + 2):
            ic.put(x, yy, m, 3 if (yy - y) % 2 == 0 else 1)
    for yy in range(y - 1, y + h + 1):
        ic.put(cx - 2, yy, "black", 0)
        ic.put(cx + 2, yy, "black", 1)


def ms_wooden():
    ic = Icon()
    cells = []
    x0, x1, y0, y1 = 40, 90, 30, 100
    cells = dome_slab(ic, x0, y0, x1, y1, "wood", 3, 6)
    for (x, y) in cells:                                              # walnut grain stripes
        g = (x * 2 + (y // 9) * 3) % 11
        if g == 0:
            ic.put(x, y, "wood", 2)
        elif g == 5 and (x + y) % 2:
            ic.put(x, y, "wood", 4)
    for (x, y) in cells:                                              # dark rounded chamfer at the corners
        if min(x - x0, x1 - 1 - x) + min(y - y0, y1 - 1 - y) < 5:
            ic.put(x, y, "wood", 1)
    rect(ic, 57, 38, 73, 46, "red", 2)                                # the single red button, hand-lit
    rect(ic, 57, 38, 73, 39, "red", 3)
    rect(ic, 57, 39, 58, 46, "red", 3)
    rect(ic, 57, 45, 73, 46, "red", 1)
    rect(ic, 72, 39, 73, 46, "red", 0)
    cells += cable(ic, [(64, 30), (63, 24), (66, 20)], "manila", 2)  # braided cable out the front
    for (x, y) in cells:                                              # two-tone braid
        if y < 30:
            ic.put(x, y, "brown", 2 + (x + y) % 3) if (x + y) % 2 else None
    return render(ic, cells)


def ms_alto():
    ic = Icon()
    cells = shell(ic, 64, 36, 98, egg(24, 26, 0.0), "pyel", 3)
    for i, x in enumerate((48, 60, 72)):                              # three black buttons in a row at the front
        rect(ic, x, 40, x + 9, 48, "black", 2)
        rect(ic, x, 40, x + 9, 41, "black", 4)
    cells += cable(ic, [(64, 36), (60, 28), (48, 24)], "dgrey", 2)
    cells += slab(ic, 36, 19, 49, 28, "alu", 3, 1)                   # grey D-sub connector at the cable end
    rect(ic, 39, 22, 46, 25, "alu", 1)
    cells += boot(ic, 63, 36)
    return render(ic, cells)


def ms_green():
    ic = Icon()
    cells = shell(ic, 64, 32, 100, egg(18, 27, 0.0), "pyel", 4)
    for (x, y) in cells:                                              # shoulder slope toward the back
        if y > 82 and (x + y) % 2 == 0:
            ic.put(x, y, "pyel", 3)
    rect(ic, 51, 38, 63, 52, "teal", 3)                               # two teal-green buttons
    rect(ic, 65, 38, 77, 52, "teal", 3)
    rect(ic, 51, 38, 63, 39, "teal", 4)
    rect(ic, 65, 38, 77, 39, "teal", 4)
    cells += cable(ic, [(64, 32), (64, 26), (70, 21)], "dgrey", 2)
    cells += boot(ic, 63, 32)
    return render(ic, cells)


def ms_lisa():
    ic = Icon()
    cells = dome_slab(ic, 42, 34, 87, 96, "khaki", 3, 5)              # boxy, nearly square shell
    rect(ic, 46, 38, 83, 52, "khaki", 4)                              # single wide button across the front
    rect(ic, 46, 38, 83, 39, "khaki", 5)
    rect(ic, 45, 53, 84, 54, "khaki", 0)                              # dark seam under the button
    cells += cable(ic, [(64, 34), (64, 27), (60, 21)], "dgrey", 2)
    cells += boot(ic, 63, 34)
    return render(ic, cells)


def ms_mx518():
    ic = Icon()
    cells = shell(ic, 62, 26, 104, egg(19, 27, 0.18), "dgrey", 2, skew=5)
    for (x, y) in cells:                                              # dimpled metallic-grey grips on the sides
        nx = x - (62 + 5 * (y - 26) / 78)
        if abs(nx) > 15 and 50 < y < 96:
            ic.put(x, y, "grip", 2 if (x + y) % 3 else 3)
    for y in range(32, 58):                                           # two big buttons, split by a seam
        ic.put(63, y, "black", 0)
    for x in range(44, 84):
        if (x, 58) in set(cells):
            ic.put(x, 58, "black", 0)
    wheel(ic, 63, 36, "kmid", 9)
    rect(ic, 61, 48, 66, 50, "black", 3)                              # two small dpi buttons behind the wheel
    rect(ic, 61, 52, 66, 54, "black", 3)
    rect(ic, 43, 62, 46, 70, "black", 2)                              # thumb buttons: dark tabs at the left edge
    rect(ic, 43, 72, 46, 80, "black", 2)
    cells += cable(ic, [(63, 26), (63, 21), (70, 19)], "dgrey", 2)
    cells += boot(ic, 62, 26)
    return render(ic, cells)


def ms_deathadder():
    ic = Icon()
    cells = shell(ic, 62, 26, 104, egg(19, 28, 0.22), "black", 3, skew=6)
    for y in range(30, 60):
        ic.put(63, y, "black", 0)
    for x in range(40, 88):
        if (x, 60) in set(cells):
            ic.put(x, 60, "black", 1)
    wheel(ic, 63, 36, "blue", 10)                                     # blue-lit wheel (2006 original)
    for (x, y) in cells:                                              # plain blue glow spot at the rear (no logo)
        if (x - 68) ** 2 + (y - 86) ** 2 <= 16:
            ic.raw(x, y, R["blue"][3] if (x + y) % 2 else R["blue"][2])
    for (x, y) in cells:                                              # the glow ring round the wheel
        if 2 <= abs(x - 63) <= 3 and 35 <= y <= 46 and (x + y) % 2 == 0:
            ic.raw(x, y, R["blue"][1])
    rect(ic, 42, 60, 45, 68, "dgrey", 3)                              # two glossy side buttons on the left
    rect(ic, 42, 70, 45, 78, "dgrey", 3)
    ic.put(42, 60, "dgrey", 4)
    ic.put(42, 70, "dgrey", 4)
    cells += cable(ic, [(63, 26), (63, 21), (56, 19)], "dgrey", 1)
    cells += boot(ic, 62, 26)
    return render(ic, cells)


def ms_intellimouse():
    ic = Icon()
    cells = shell(ic, 64, 26, 104, egg(18, 27, 0.08), "petg", 4, skew=1)
    for y in range(30, 58):
        ic.put(64, y, "petg", 1)
    for x in range(40, 90):
        if (x, 58) in set(cells):
            ic.put(x, 58, "petg", 1)                                  # grey seams
    wheel(ic, 64, 36, "dgrey", 9)                                     # ribbed dark wheel
    cells += cable(ic, [(64, 26), (64, 21), (58, 19)], "kmid", 2)
    cells += boot(ic, 63, 26)
    return render(ic, cells)


def ms_mouseman():
    ic = Icon()
    cells = shell(ic, 62, 26, 104, egg(19, 27, 0.15), "wht", 3, skew=6)
    cs = set(cells)
    for (x, y) in cells:                                              # thumb groove: a grey band in from the left edge
        if 60 < y < 92 and (x - 3, y) not in cs and (x - 5, y) in cs:
            ic.put(x, y, "kgrey", 2)
        elif 60 < y < 92 and (x - 2, y) not in cs:
            ic.put(x, y, "kgrey", 1)
    for x in range(40, 88):
        if (x, 56) in set(cells):
            ic.put(x, 56, "kgrey", 1)
    for y in range(30, 56):                                           # left, small middle and right buttons
        ic.put(57, y, "kgrey", 1)
        ic.put(68, y, "kgrey", 1)
    rect(ic, 59, 34, 67, 50, "kgrey", 3)
    cells += cable(ic, [(62, 26), (62, 21), (70, 19)], "kmid", 2)
    cells += boot(ic, 61, 26)
    return render(ic, cells)


def ms_optical():
    ic = Icon()
    cells = shell(ic, 64, 26, 104, egg(19, 25, 0.0), "wht", 4)       # symmetrical
    for y in range(30, 58):
        ic.put(64, y, "wht", 2)
    for x in range(40, 90):
        if (x, 58) in set(cells):
            ic.put(x, 58, "wht", 2)
    wheel(ic, 64, 37, "kgrey", 9)
    for (x, y) in cells:                                              # faint red sensor light at the rear edge
        if y == 103 and abs(x - 64) < 6:
            ic.raw(x, y, R["red"][2])
    cells += cable(ic, [(64, 26), (64, 21), (72, 19)], "kgrey", 2)
    cells += boot(ic, 63, 26)
    return render(ic, cells)


def ms_superlight():
    ic = Icon()
    cells = shell(ic, 64, 24, 104, egg(20, 26, 0.12), "black", 3, skew=2)    # no cable: wireless
    for y in range(26, 56):
        ic.put(64, y, "black", 1)                                     # fine seam between the buttons
    wheel(ic, 64, 34, "dgrey", 8)
    for yy in range(33, 43):                                          # silver ring round the wheel
        ic.put(62, yy, "alu", 4)
    rect(ic, 43, 60, 45, 68, "black", 4)                              # thin side buttons, left
    rect(ic, 43, 70, 45, 78, "black", 4)
    ic.raw(64, 30, R["blue"][4])                                      # tiny status light near the front
    return render(ic, cells)


ICONS = {
    "kb-asr33": kb_asr33, "kb-modelf": kb_modelf, "kb-modelm": kb_modelm, "kb-extended": kb_extended,
    "kb-natural": kb_natural, "kb-g15": kb_g15, "kb-blackwidow": kb_blackwidow, "kb-k70": kb_k70,
    "kb-magic": kb_magic, "kb-60he": kb_60he,
    "ms-wooden": ms_wooden, "ms-alto": ms_alto, "ms-lisa": ms_lisa, "ms-green": ms_green,
    "ms-mouseman": ms_mouseman, "ms-intellimouse": ms_intellimouse, "ms-optical": ms_optical,
    "ms-mx518": ms_mx518, "ms-deathadder": ms_deathadder, "ms-superlight": ms_superlight,
}


def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    for name, fn in ICONS.items():
        save_small(fn(), os.path.join(outdir, f"{name}.png"))


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "..", "..", "public", "icons", "museum"))
