# Art reference lock: 26 unknown-counterpart items (Tech Evolution Tycoon)

Refreshed Thu Dec 10, 2026, 1:25 PM CT against main ae9748d (v0.0.37). Original pass: Tue Dec 8, 2026 against main f76916f. The Dec 8 copy of this file and the CSV is kept in work/reference-lock.dec8.md and work/reference-lock.dec8.csv.

Date: Tue Dec 8, 2026 (America/Chicago). Research only: no code change, no PR, no art, no Drive upload, no APK.

Counts: CONFIRMED 15, PARTIAL 11, UNCONFIRMED 0 (total 26).

## Refresh on main ae9748d (Dec 10, 2026)
- Main is ae9748d6e7d2de2cf24d2ff9cc773c5d27bb6855 (merge of #234, version 0.0.37). 71 commits after f76916f.
- The 26 items' game data is unchanged: facilities.js lines 110-113, 117, 129 and museum.js lines 10-31 are byte-identical to f76916f. Only museum.js LAUNCH_DAYS moved the ms-wooden line (1968-12-09) to the top for date order.
- New on main: docs/hardware/real-counterparts-2026-12-09.md (#230, commit 458ced3) records the real counterpart for all 26. Compared row by row with this lock: the counterparts agree on all 26 ids. The doc is shorter (no dates or photo links); this lock keeps the dates, sources and photo links. The doc's rack-t6 row says "before ready-made frames were sold", which is the same claim as the game text flagged below.
- The Drive catalog file on the box (/workspace/audits/catalog/..., source main 7f544a2) still shows "unknown" for all 26, because its generator reads /workspace/audits/real-specs-2026-12-03.csv, which has no rows for the 26. So the catalog needs a regeneration that reads the Dec 9 doc (or 26 rows added to the CSV).
- Current museum icons (re-rendered from ae9748d; the files are unchanged since f76916f): 13 of the 20 still carry a baked text caption, and several mice and keyboards are drawn in 3/4 on a pad. They fail both the zero-text rule and the top-face camera decision. The four GPUs and rack-t6 have no text.

## Rule update applied (Andrew, Dec 8 evening)
Icons carry zero text and zero parody markings, including ROC (docs/game-rules.md:261 'No text, labels, logos or brands', :293). Each item still records the real badge as reference only, marked 'NOT DRAWN on icon'. Camera, landmarks and lighting are below.

## Lighting (all items)
Lighting for all 26: warm top-left key light, deep shadow on the right/bottom sides (#0d0b1e / #05040d), 1 px specular rim on the lit edges, half-step checker/stipple falloff, 48-64 colours, no blur or gradient, no text or parody markings baked in, content centred inside x18-110 / y18-110 of the 128x128 and readable at 64 px.

## Camera (decided)
Andrew decided on Dec 8, 2026, and this pass keeps it: keyboard and mouse icons show the TOP FACE FLAT TO THE CAMERA (the keyboard stood up facing the viewer, the mouse seen from above with the cable at the top), still straight-on, never 3/4 or isometric. The 4 mining GPUs, rack-t6 and ddr3_2 keep straight front elevation (cooler face, open frame, stick face-on). Zero baked-in text or logos, including ROC. The repo's docs/game-rules.md:311-315 still lists "peripherals" under straight front elevation, and docs/art-rulebook.md:13 says planar 90-degree top-down for icons; the doc wording was not changed here (see claude-data-batch.md, item D-9).

## How the 26 were identified
The Drive-catalog footer line "Real-world counterpart 'unknown' (26)" in /workspace/audits/catalog/Grok - Current In-Game Hardware & Parts Catalog (main).md (line 895, same as catalog/regen-pr222/notes.txt:8), cross-checked against src/lib/facilities.js lines 110-113, 117, 129 and src/lib/museum.js lines 10-31 at f76916f. The 4 mining GPUs are artix5870, artix5970, alder6990 and alder7970 (not raster1080/raster4090). Catalog names for 5 of them differ from main because of renames in #219/#222 (e.g. 'Artix 5870' vs 'Artix 5870 mining card').

## Items

### 1. artix5870 - Artix 5870 mining card (2009) - CONFIRMED
- Real model: ATI Radeon HD 5870 (Cypress XT), 23 Sep 2009, 1 GB GDDR5, 188 W, 2.72 TFLOPS FP32
- Spec/date sources: https://en.wikipedia.org/wiki/Radeon_HD_5000_series; https://www.tomshardware.com/reviews/radeon-hd-5870,2422-5.html
- Reference photo(s): https://commons.wikimedia.org/wiki/File:Sapphire_Radeon_HD_5870-front_oblique_PNr%C2%B00310.jpg
- Era/colour cues: Matte black shroud with dark-red tint and red lettering panel, big black blower fan with silver-blue partner hub, silver bracket with 3 video outputs plus vent slots, gold PCIe fingers. 2009 ATI era: black and red.
- Camera: straight front elevation (cooler face toward the viewer, bracket on the left)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Long black slab shroud spanning the full x18-110 width | (2) Large round blower fan at the right end with a heavy red ring and dark hub | (3) Red-tinted panel/stripe on the shroud left of the fan | (4) Silver I/O bracket on the left edge with stacked port slots and vent grille | (5) Short gold PCIe finger strip along the bottom edge
- Real badge/label (reference only): Real: ATI logo and 'Radeon' wordmark on shroud; the photo is a Sapphire partner card (Sapphire hub logo). NOT DRAWN on icon.
- Missing/unconfirmed: Photo is a partner-branded reference-design card; power-connector count not read from a source (read it off the photo at art time).

### 2. artix5970 - Artix 5970 (2009) - CONFIRMED
- Real model: ATI Radeon HD 5970 (Hemlock, two Cypress), announced 12 Oct 2009, retail 18 Nov 2009, 2 GB GDDR5 (2x1 GB), 294 W, 4.64 TFLOPS FP32
- Spec/date sources: https://en.wikipedia.org/wiki/Radeon_HD_5000_series; https://www.techspot.com/specs/gpu/44411-amd-radeon-hd-5970.html
- Reference photo(s): https://commons.wikimedia.org/wiki/File:ATI_Radeon_HD_5970_Graphics_Card-oblique_view.jpg; https://commons.wikimedia.org/wiki/File:ATI_Radeon_HD_5970_Graphics_Card-top_view.jpg
- Era/colour cues: Longest of the four: black shroud, one thin red line running its whole length, red-glowing ring fan with a red hub at the right end, two red-orange vent slots at the rear end cap, silver bracket.
- Camera: straight front elevation (cooler face toward the viewer, bracket on the left)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Very long black slab, edge to edge across x18-110 | (2) Thin bright-red pinstripe running the full length of the shroud | (3) Red-ringed fan with a red hub at the right end | (4) Two red rear-end vent slots at the far right | (5) Silver bracket left, gold finger strip along the bottom
- Real badge/label (reference only): Real: ATI logo in the fan hub, 'Radeon' text. NOT DRAWN on icon.
- Missing/unconfirmed: Year basis: game 2009 matches the Nov 2009 retail date (announced Oct 12). Card length in mm not sourced this pass.

### 3. alder6990 - Alder 6990 (2011) - CONFIRMED
- Real model: AMD Radeon HD 6990 (Antilles, two Cayman), 8 Mar 2011 (AMD PR; Wikipedia says 9 Mar), 4 GB GDDR5, 375 W Performance BIOS (450 W Extreme BIOS), 5.1 TFLOPS FP32, $699
- Spec/date sources: https://en.wikipedia.org/wiki/Radeon_HD_6000_series; https://ir.amd.com/news-events/press-releases/detail/342/amd-extends-graphics-performance-lead-launches-worlds-fastest-graphics-card-again; https://www.geeks3d.com/20110308/amd-radeon-hd-6990-launch-day-a-500w-and-700-dual-gpu-graphics-card-for-the-fanatic/
- Reference photo(s): https://www.legitreviews.com/images/reviews/1566/radeon-6990.jpg; https://www.legitreviews.com/amd-radeon-hd-6990-4gb-dual-gpu-video-card-review_1566
- Era/colour cues: Matte black shroud with angular red shard/fang decals sweeping across it, centred red-ringed fan, silver bracket, black PCB edge.
- Camera: straight front elevation (cooler face toward the viewer, bracket on the left)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Full-length black slab across x18-110 | (2) Centred fan with a bold red ring and red hub | (3) Angular red shard/fang decals sweeping left and right of the fan | (4) Silver bracket on the left | (5) Gold finger strip along the bottom
- Real badge/label (reference only): Real: AMD logo along the bottom edge, 'Radeon' badge in the fan hub. NOT DRAWN on icon.
- Missing/unconfirmed: 375 W is not in the AMD press release text I fetched (no TDP in it); it comes from launch coverage (Geeks3D quoting the Performance BIOS 375 W). Output ports not sourced. The photo is a promo shot in a presentation case.
- Flag: Date: AMD PR 8 Mar 2011 vs Wikipedia 9 Mar 2011 (game year 2011 fine either way).

### 4. alder7970 - Alder 7970 mining card (2012) - CONFIRMED
- Real model: AMD Radeon HD 7970 (Tahiti XT), announced 22 Dec 2011, in stores 9 Jan 2012, 3 GB GDDR5, 250 W, 3.79 TFLOPS FP32
- Spec/date sources: https://en.wikipedia.org/wiki/Radeon_HD_7000_series; https://ir.amd.com/news-events/press-releases/detail/201/amd-launches-worlds-fastest-single-gpu-graphics-card----the-amd-radeontm-hd-7970; https://www.legitreviews.com/amd-radeon-hd-7970-3gb-video-card-review_1805
- Reference photo(s): https://www.legitreviews.com/images/reviews/1805/radeon-7970.jpg; https://www.legitreviews.com/images/reviews/1805/radeon-7970-angle.jpg
- Era/colour cues: Black shroud with a large red recessed rectangular plate on the left half, red stripe along the lower edge, red-ringed blower at the right with a small badge hub. (Commons 7970 files show a bare PCB, so they are not used for the shroud.)
- Camera: straight front elevation (cooler face toward the viewer, bracket on the left)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Black slab shroud across x18-110 | (2) Big red rectangular plate on the left half of the shroud (plain red, no letters) | (3) Red-ringed blower fan at the right end | (4) Red stripe along the lower edge | (5) Silver bracket left, gold finger strip at the bottom
- Real badge/label (reference only): Real: embossed 'Radeon' wordmark on the red plate, AMD badge in the fan hub. NOT DRAWN on icon (leave the plate blank).
- Missing/unconfirmed: nothing outstanding
- Flag: Game year 2012 follows the 9 Jan 2012 retail date; AMD's launch PR and the Legit Reviews review are dated Dec 2011 (22 and 21 Dec).

### 5. rack-t6 - 6-card T-slot frame (2014) - PARTIAL
- Real model: Closest real product: Spotswood 'Open-frame Mining Tray' (Rich Chomiczewski), anodized aluminium T-slot extrusion, six GPUs about 25 mm apart, two PSU mounts; first seen in the Linus Tech Tips forum 16 Jan 2014. A generic home-built T-slot/80-20 type, not a single SKU.
- Spec/date sources: https://linustechtips.com/topic/102760-open-mining-tray/ (curl got a 403; WebFetch read it); https://richchomiczewski.wordpress.com/open-frame-mining-tray/; https://web.archive.org/web/20150124052236/https://richchomiczewski.wordpress.com/open-frame-mining-tray/; https://www.reddit.com/r/vertcoin/comments/2244tt/project_update_gpu_rack/
- Reference photo(s): https://i0.wp.com/i715.photobucket.com/albums/ww153/Spotswood_/Open-frame%20Mining%20Tray/ModelBwPosts-640_zps05ab7505.jpg; https://i0.wp.com/i715.photobucket.com/albums/ww153/Spotswood_/Open-frame%20Mining%20Tray/Manual/Open-framelower-640_zpsf7cb08a4.jpg
- Era/colour cues: Silver anodized extrusion with deep T-grooves, open air, no panels; cards on risers above a low tray holding the board and PSUs. Dull silver-grey, bolt-corner brackets.
- Camera: straight front elevation (open frame, cards standing side by side)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Two tall silver uprights with visible groove lines at the left and right | (2) One horizontal GPU bar across the top spanning x18-110 | (3) Six evenly spaced card slots (about 13 px pitch) | (4) Low base tray with a green board block and a black PSU block | (5) Thin cross rail near the base with corner bracket dots
- Real badge/label (reference only): Real: none printed on the frame in the photos; the maker's name is a real small business. Nothing drawn.
- Missing/unconfirmed: The generic frame is not one SKU; the Spotswood tray is the best-documented 2014 match, and its photos are watermarked photobucket copies. No wide/deep variant is chosen for the game.
- Flag: Game spec says miners bolted these together 'before shops sold them'; the Spotswood trays were sold as a kit in Jan 2014, so the sentence is only roughly right (the first big-retail 6-GPU frames are 2017). Not changed.

### 6. ddr3_2 - 2 GB DDR3-1333 mining stick (2008) - PARTIAL
- Real model: Unbuffered 2 GB DDR3-1333 (PC3-10600) DIMM; first 2 GB DDR3-1333 kits announced May 2007 (OCZ 23 May, Corsair 26 May 2007). Example photo: Kingston ValueRAM 2 GB DDR3-1333.
- Spec/date sources: https://en.wikipedia.org/wiki/DDR3_SDRAM; https://www.techpowerup.com/31637/ocz-offers-new-ddr3-gold-series-memory-kits; https://www.techpowerup.com/31805/corsair-reveals-upcoming-ddr3-lineup
- Reference photo(s): https://commons.wikimedia.org/wiki/File:Kingston_DDR3-1333_2_Gb.jpg; https://commons.wikimedia.org/wiki/File:Kingston_KVR1333D3N9_4G_IMGP5970_smial_wp.jpg
- Era/colour cues: Green PCB, black square DRAM chips in a row, white barcode/spec label, gold fingers with an off-centre key notch. Plain 2007-2009 value-RAM look (no heat spreader).
- Camera: straight front elevation (stick lying flat face-on, long edge horizontal)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Long thin green PCB strip filling x18-110 | (2) Row of black square DRAM chips (the photo shows 4 large chips; the count depends on the part, check) | (3) Gold finger strip along the bottom with an off-centre key notch | (4) White barcode/spec label block | (5) Small retention notches at both short ends
- Real badge/label (reference only): Real: maker logo and printed spec label (Kingston in the photo). NOT DRAWN on icon.
- Missing/unconfirmed: No SKU pinned (any maker's 2 GB DDR3-1333 UDIMM fits); chip count not confirmed for a single SKU.
- Flag: Game year 2008 vs first real 2 GB DDR3-1333 kits in May 2007 (the game's 2008 follows the X58/Core i7 era). The mine stick reuses the bench icon /icons/bench/m-ddr3a.png, so one redraw serves both.

### 7. kb-asr33 - Teletypo Model 33 ASR (1963) - CONFIRMED
- Real model: Teletype Model 33 ASR (automatic send-receive with paper-tape reader/punch), introduced 1963
- Spec/date sources: https://en.wikipedia.org/wiki/Teletype_Model_33
- Reference photo(s): https://commons.wikimedia.org/wiki/File:ASR-33_at_CHM.agr.jpg
- Era/colour cues: Cream upper housing, grey round-topped keys, olive-green tape unit and base, paper roll on top.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Cream upper housing box across the top | (2) Paper roll/platen bulging on top with a paper sheet | (3) Bank of round grey keycaps in staggered rows at the front | (4) Olive-green paper-tape reader/punch block on the left | (5) Olive base/stand under the cream housing
- Real badge/label (reference only): Real: 'Teletype' nameplate on the front. NOT DRAWN on icon.
- Missing/unconfirmed: nothing outstanding
- Flag: The tile is a whole terminal (printer + keyboard + tape unit), not a bare keyboard.

### 8. kb-modelf - Inland Model F (1981) - CONFIRMED
- Real model: IBM Model F keyboard (the IBM PC's, 83 keys, buckling spring), made 1981-1985
- Spec/date sources: https://en.wikipedia.org/wiki/Model_F_keyboard
- Reference photo(s): https://commons.wikimedia.org/wiki/File:IBM_Model_F_XT_keyboard_(German_QWERTZ_layout;_USB_converted).jpg
- Era/colour cues: Cream-white case, beige keys with a few grey modifiers, square badge top-left.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Wide cream-white slab with a stepped front edge | (2) Left block of function keys in two columns of five | (3) Main letter block of beige keycaps | (4) Long spacebar on the bottom row | (5) Square badge plate at the top-left of the case
- Real badge/label (reference only): Real: IBM badge top-left. NOT DRAWN on icon.
- Missing/unconfirmed: Photo is the German ISO-layout XT variant (US ANSI 83-key layout has the same left F-key block; the Enter shape differs).

### 9. kb-modelm - Inland Model M (1985) - CONFIRMED
- Real model: IBM Model M 101-key keyboard (1391401), family started 1985
- Spec/date sources: https://en.wikipedia.org/wiki/Model_M_keyboard
- Reference photo(s): https://commons.wikimedia.org/wiki/File:Model_M_1391401_keyboard.jpg
- Era/colour cues: Light grey-cream case, grey and dark-grey keys, badge top-left, indicator LEDs top-right.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Wide light-grey slab with a deep rear edge | (2) Function-key row across the top | (3) Dark-grey modifier keys framing the light letter keys | (4) Numeric keypad and arrow cluster on the right | (5) Square badge top-left and three LEDs top-right
- Real badge/label (reference only): Real: IBM logo badge top-left. NOT DRAWN on icon.
- Missing/unconfirmed: nothing outstanding
- Flag: Year: 1985 is the family start; the 101-key board shipped with the PC AT/XT from 1986 (Wikipedia). Game 1985 stays defensible.

### 10. kb-extended - Orchard Extended Keyboard (1987) - CONFIRMED
- Real model: Apple Extended Keyboard (M0115), 1987, Apple Desktop Bus, 105 keys
- Spec/date sources: https://en.wikipedia.org/wiki/Apple_Extended_Keyboard
- Reference photo(s): https://commons.wikimedia.org/wiki/File:Apple_Extended_Keyboard_M0115.jpg
- Era/colour cues: Platinum-beige case with grey-beige keys, indicator LEDs top-right, deep serrated body.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Wide platinum slab | (2) 15 function keys across the top | (3) Three LED indicators at the top-right | (4) Numeric keypad plus arrow and editing cluster on the right | (5) Long spacebar and a logo spot at the lower-left of the case
- Real badge/label (reference only): Real: Apple logo at the lower-left. NOT DRAWN on icon.
- Missing/unconfirmed: nothing outstanding

### 11. kb-natural - Microsquish Natural Keyboard (1994) - PARTIAL
- Real model: Microsoft Natural Keyboard, introduced 6 Sep 1994, released Oct 1994, $99.99 (the Win95 Windows/Menu keys came with the 1995 Elite)
- Spec/date sources: https://en.wikipedia.org/wiki/Microsoft_ergonomic_keyboards
- Reference photo(s): https://commons.wikimedia.org/wiki/File:MicrosoftNaturalKeyboardGen1.jpg
- Era/colour cues: Cream-white, split gull-wing layout with a raised middle and a wide front palm rest.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Two key halves angled in a V with a gap in the middle | (2) Raised central arch (gull wing) | (3) Wide palm rest across the front | (4) Cream-white body with light keys | (5) Curved overall outline, wider at the front
- Real badge/label (reference only): Real: Microsoft name near the top centre. NOT DRAWN on icon.
- Missing/unconfirmed: Photo not checked key by key for the absence of Windows keys (the 1994 original has none).

### 12. kb-g15 - Logiclick G15 (2005) - PARTIAL
- Real model: Logitech G15 (first G-series keyboard), launched Oct 2005, $79.99, 18 G-keys, fold-up LCD, blue backlight
- Spec/date sources: https://www.digitaltrends.com/gaming/logitech-goes-game-happy-with-g-series/; https://newatlas.com/logitechs-g15-keyboard-with-adjustable-tilt-lcd-display-and-extra-programmable-keys/4421/
- Reference photo(s): https://commons.wikimedia.org/wiki/File:Logitech_G15_Keyboard.jpg; https://commons.wikimedia.org/wiki/File:Logitech_Gaming-Keyboard_G15.jpg
- Era/colour cues: Silver and black frame, blue-lit keys, tilting LCD pod on top.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Raised LCD pod centred on top | (2) Block of G-keys down the left side | (3) Blue-lit keys on a dark base | (4) Silver trim bar framing the keys | (5) Palm rest across the front
- Real badge/label (reference only): Real: Logitech logo and G15 text on the case. NOT DRAWN on icon.
- Missing/unconfirmed: Photos may be the 2005 v1 or the later refresh; not confirmed which. Key counts for the G-key block not confirmed from a source.

### 13. kb-blackwidow - Lazer Redback (2010) - PARTIAL
- Real model: Razer BlackWidow (original), announced Aug/Sep 2010, Cherry MX Blue, NO backlight; the backlit one is the BlackWidow Ultimate
- Spec/date sources: https://www.razer.com/newsroom/product-news/the-worlds-first-mechanical-keyboard-designed-for-gaming-launched-at-gamescom-2010
- Reference photo(s): https://commons.wikimedia.org/wiki/File:Razer_BlackWidow_Ultimate_2014_Elite_Mechanical_Gaming_Keyboard.jpg
- Era/colour cues: Matte black, raised keycaps; the 2014 Ultimate photo is green-lit.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Wide matte-black slab | (2) Raised keys with visible gaps | (3) Full-size layout with a numeric pad | (4) Small logo spot at the top right (reference only) | (5) No backlight on the 2010 original, so no glow
- Real badge/label (reference only): Real: Razer three-snake logo. NOT DRAWN on icon.
- Missing/unconfirmed: No photo of the 2010 original found; the photo is a later model. Original's exact logo spot and side-key layout are unconfirmed.
- Flag: Do not draw a backlight: the 2010 original had none.

### 14. kb-k70 - Coresail K70 (2013) - CONFIRMED
- Real model: Corsair Vengeance K70, announced 21 Mar 2013, Cherry MX Red, brushed aluminium top, red backlight
- Spec/date sources: https://www.techpowerup.com/181737/corsair-announces-vengeance-k70-mechanical-gaming-keyboard; https://www.techspot.com/news/52018-corsair-intros-vengeance-k70-a-revamped-all-mechanical-k60.html; https://www.pcgamer.com/corsair-vengeance-k70-review/
- Reference photo(s): https://cdn.mos.cms.futurecdn.net/e26e2164eb38064140c1a7ba67ef31ab-1920-80.jpg
- Era/colour cues: Black brushed-aluminium plate, red-lit keys, red textured WASD and 1-6 keys, wrist rest.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Black brushed-metal plate across x18-110 | (2) Textured red WASD and 1-6 key cluster | (3) Row of media keys at the top right | (4) Wide wrist rest along the front edge | (5) Floating black keycaps with a thin red under-glow
- Real badge/label (reference only): Real: Corsair sails logo, Vengeance/K70 text. NOT DRAWN on icon.
- Missing/unconfirmed: The PC Gamer image is a product shot (review of the K70).
- Flag: Corsair press page: the fetch got a 403 (the TechPowerUp and TechSpot copies loaded).

### 15. kb-magic - Orchard Wonder Keyboard (2015) - PARTIAL
- Real model: Apple Magic Keyboard, introduced 13 Oct 2015, wireless, built-in battery charged by Lightning
- Spec/date sources: https://www.apple.com/newsroom/2015/10/13Apple-Updates-iMac-Family-with-Stunning-New-Retina-Displays/; https://www.theverge.com/2015/10/13/9512501/apple-imac-magic-keyboard-announced-mouse-2-trackpad-2
- Reference photo(s): https://commons.wikimedia.org/wiki/File:Apple_Keyboards_2nd_3rd_Gen_right.png
- Era/colour cues: Silver aluminium slab, white keys with grey legends, very low profile.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Very thin silver slab, wide and flat | (2) White flat keys in tight rows | (3) Rounded corners on a clean silver border | (4) Full-size layout with a number pad | (5) Short arrow cluster on the bottom right
- Real badge/label (reference only): Real: Apple logo is not on the face; nothing printed on the Magic Keyboard face except key legends. Key legends NOT DRAWN.
- Missing/unconfirmed: The Commons photo shows two generations side by side; which one is the 2015 Magic Keyboard is not labelled. Model number not verified this pass.
- Flag: In a true front elevation this slab is only a few pixels thick: needs the camera ruling below.

### 16. kb-60he - Hooting 60HE (2022) - CONFIRMED
- Real model: Wooting 60HE, first batch shipped Jun-Aug 2022 (Wooting posts), magnetic Hall-effect switches; announced late 2021 (earlier note: Oct 2021, not re-checked)
- Spec/date sources: https://wooting.io/post/mass-production-done; https://wooting.io/post/new-batches-and-lets-celebrate; https://www.pcgamer.com/wooting-60he-review/
- Reference photo(s): https://cdn.mos.cms.futurecdn.net/oQaqiCa4RjBFmjydjqgRuC-1920-80.jpg; https://lanoc.org/review/input-devices/wooting-60he?showall=1
- Era/colour cues: Black 60% board, black keys with front-printed legends, optional yellow strap, RGB underglow.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Compact black 60% slab (about 3:1 wide) | (2) Yellow strap loop at the upper-left corner | (3) Five rows of black keys with no function row or arrows | (4) Thick black chassis rim | (5) Thin RGB glow strip along the edge
- Real badge/label (reference only): Real: Wooting logo and the strap's printed slogan. NOT DRAWN on icon (leave the strap plain yellow).
- Missing/unconfirmed: Announce date not re-verified this pass.
- Flag: Game 2022 matches the shipping year.

### 17. ms-wooden - Stanbridge wooden mouse (1964) - PARTIAL
- Real model: Douglas Engelbart's first mouse prototype (built 1964, shown 9 Dec 1968); the CHM photo is a replica
- Spec/date sources: https://en.wikipedia.org/wiki/Computer_mouse
- Reference photo(s): https://commons.wikimedia.org/wiki/File:Douglas_Engelbart%27s_prototype_mouse_-_Computer_History_Museum.jpg
- Era/colour cues: Warm walnut wooden box with grain, one red button at the front, braided cable.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Chunky rounded-rectangle wooden block | (2) Warm walnut grain stripes | (3) Single red button on top near the front | (4) Braided cable leaving the front | (5) Metal wheel edge showing at the base
- Real badge/label (reference only): Real: none (no markings on the prototype). Nothing drawn.
- Missing/unconfirmed: The photo is a CHM replica (its placard says so); the original SRI photo is not freely linked. Wheel layout not seen in the photo.
- Flag: Game spec says built for the first demo; the year 1964 is the build, the demo was 1968.

### 18. ms-alto - Copyrox Alto mouse (1973) - CONFIRMED
- Real model: Xerox Alto mouse, 1973, three buttons
- Spec/date sources: https://en.wikipedia.org/wiki/Xerox_Alto
- Reference photo(s): https://commons.wikimedia.org/wiki/File:Xerox_Alto_mouse_-_Computer_History_Museum.jpg
- Era/colour cues: Cream-yellow shell, three black buttons in a row, cable with a grey D connector.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Small cream-yellow shell, rounded front | (2) Row of three black buttons at the front | (3) Wire leaving the back | (4) Grey D-sub connector at the cable end (optional) | (5) Slightly flat top
- Real badge/label (reference only): Real: none visible on the shell. Nothing drawn.
- Missing/unconfirmed: nothing outstanding

### 19. ms-lisa - Orchard Lisa mouse (1983) - CONFIRMED
- Real model: Apple Lisa mouse, 1983, one button
- Spec/date sources: https://en.wikipedia.org/wiki/Apple_Lisa
- Reference photo(s): https://commons.wikimedia.org/wiki/File:Apple_Museum_(Prague)_Lisa_Mouse_(1983).jpg
- Era/colour cues: Olive-khaki beige square box, one wide button across the front.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Boxy olive-khaki shell, nearly square | (2) Single wide rectangular button across the front | (3) Flat top with a sharp front edge | (4) Cable leaving the bottom edge | (5) Darker seam line under the button
- Real badge/label (reference only): Real: none visible on the shell. Nothing drawn.
- Missing/unconfirmed: nothing outstanding

### 20. ms-green - Microsquish Mouse (1983) - CONFIRMED
- Real model: Microsoft Mouse ('green-eyed mouse'), 1983, two green buttons
- Spec/date sources: https://en.wikipedia.org/wiki/Microsoft_Mouse
- Reference photo(s): https://commons.wikimedia.org/wiki/File:The_first_Microsoft_mouse_(2356496571).jpg
- Era/colour cues: Pale yellow shell with two teal-green buttons.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Pale-yellow wedge shell, rounded back | (2) Two teal-green buttons side by side at the front | (3) Cable out the front | (4) Slight shoulder slope toward the back | (5) Pale body against dark teal
- Real badge/label (reference only): Real: Microsoft name on the shell. NOT DRAWN on icon.
- Missing/unconfirmed: nothing outstanding

### 21. ms-mouseman - Logiclick MouseMarshal (1990) - PARTIAL
- Real model: Logitech MouseMan (right, left and large versions), 1990 (Logitech's own milestones PDF)
- Spec/date sources: https://www.logitech.com/assets/41042/logitech-milestones-july-2011.pdf
- Reference photo(s): https://commons.wikimedia.org/wiki/File:ADB_logitech_mouseman_(2215463902).jpg; https://commons.wikimedia.org/wiki/File:Logitech_MouseMan_M-S38.jpg
- Era/colour cues: Grey-white sculpted shell (the ADB unit), black OEM version in the M-S38 photo.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Sculpted right-hand hump, higher on the right | (2) Thumb groove on the left edge | (3) Three buttons (left, small middle, right) | (4) Cable out the front | (5) Two-tone grey-white body
- Real badge/label (reference only): Real: Logitech/OEM logo on the shell. NOT DRAWN on icon.
- Missing/unconfirmed: Neither Commons photo is confirmed as the 1990 original (the M-S38 is a black OEM unit). The UPI 1991 article fetch got a 403.
- Flag: Year 1990 is confirmed by Logitech's own milestones page (the 1991 date is the cordless model).

### 22. ms-intellimouse - Microsquish WiseMouse (1996) - PARTIAL
- Real model: Microsoft IntelliMouse (first mainstream scroll-wheel mouse), 1996
- Spec/date sources: https://en.wikipedia.org/wiki/IntelliMouse
- Reference photo(s): https://commons.wikimedia.org/wiki/File:Microsoft_IntelliMouse_Explorer_40A.jpg
- Era/colour cues: Off-white shell; the photo is the 1999 Explorer, silver and white, not the 1996 mouse.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Hump shell with a rounded back | (2) Two big front buttons with a scroll wheel between them | (3) Wheel is a ribbed dark disc | (4) Cable out the front | (5) Off-white body with grey seams
- Real badge/label (reference only): Real: Microsoft logo on the shell. NOT DRAWN on icon.
- Missing/unconfirmed: No photo of the 1996 original verified (the linked one is the later Explorer); shell colour of the 1996 unit unconfirmed.

### 23. ms-optical - Microsquish WiseMouse Optical (2000) - PARTIAL
- Real model: Microsoft IntelliMouse Optical (ambidextrous), introduced Jan 2000, on sale Apr 2000; the IntelliEye sensor first shipped in 1999 on the Explorer and the IntelliMouse with IntelliEye
- Spec/date sources: https://news.microsoft.com/source/1999/04/19/microsofts-sleek-new-intellimouse-explorer-and-intellieye-technology-toss-out-the-mouse-ball-today-at-comdex/; https://en.wikipedia.org/wiki/IntelliMouse; https://conventionalmemory.io/history/microsoft-intellimouse-with-intellieye-1999/
- Reference photo(s): https://commons.wikimedia.org/wiki/File:Microsoft_IntelliEye_mouse_1.jpg
- Era/colour cues: White symmetrical shell, silver or white, red sensor light under it.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Symmetrical white hump shell (same on both sides) | (2) Scroll wheel between two buttons | (3) Soft red glow from the sensor (underside, optional edge glow) | (4) Cable out the front | (5) Clean white body with light grey seams
- Real badge/label (reference only): Real: Microsoft logo on the back. NOT DRAWN on icon.
- Missing/unconfirmed: The Commons photo is the IntelliEye model (1999), not clearly the 2000 Optical; the 2000 date comes from a secondary summary (the Wikipedia IntelliMouse page).
- Flag: Game year 2000 matches the IntelliMouse Optical; 1999 is the first IntelliEye optical (flag only; Andrew fixed this to 2000).

### 24. ms-mx518 - Logiclick MX518 (2005) - CONFIRMED
- Real model: Logitech MX518, announced Mar 2005, released Apr 2005, 1600 dpi, successor to the MX510
- Spec/date sources: https://worthplaying.com/article/2005/3/9/news/23071-logitech-launches-gaming-grade-optical-mouse/; https://www.neowin.net/news/logitech-announces-mx518/ (the curl fetch got a 403)
- Reference photo(s): https://commons.wikimedia.org/wiki/File:Logitech_MX-518_Old_and_New_Front.JPG
- Era/colour cues: Dark grey/black shell with dimpled metallic-grey rubber grips.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Asymmetric hump shell | (2) Dimpled rubber side grips | (3) Two big buttons plus a scroll wheel | (4) Two thumb buttons on the left side | (5) Two small dpi buttons behind the wheel
- Real badge/label (reference only): Real: Logitech logo on the palm area. NOT DRAWN on icon.
- Missing/unconfirmed: nothing outstanding

### 25. ms-deathadder - Lazer DoomAdder (2006) - PARTIAL
- Real model: Razer DeathAdder (original), launched mid-Dec 2006, 1800 dpi, blue lit logo and wheel
- Spec/date sources: https://www.techpowerup.com/21156/razer-unveils-the-deathadder-gaming-mouse-with-3g-infrared-sensor-technology; https://techcrunch.com/2006/12/01/razer-deathadder-strikes/
- Reference photo(s): https://commons.wikimedia.org/wiki/File:Razer_DeathAdder_2013_Edition-front_oblique-ar_16to10-fs_PNr%C2%B00400.jpg
- Era/colour cues: Matte black, deep tall hump, blue light on the logo and wheel (original); the 2013 photo is green.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Tall asymmetric black hump | (2) Left thumb rest curve with two side buttons | (3) Two big buttons with a scroll wheel | (4) Blue-lit wheel (original) | (5) Logo glow spot at the rear
- Real badge/label (reference only): Real: Razer snake logo (lit blue on the original). NOT DRAWN on icon.
- Missing/unconfirmed: The photo is the 2013 Edition (green); the original 2006 look is only known from the text (blue).
- Flag: Current in-game icon uses a blue light; the original is blue, so keep it blue if any glow is used (no logo).

### 26. ms-superlight - Logiclick G Pro X Featherweight (2020) - CONFIRMED
- Real model: Logitech G Pro X Superlight, announced 18 Nov 2020, under 63 g, wireless
- Spec/date sources: https://news.logitech.com/press-releases/news-details/2020/Logitech-G-Unveils-Its-Lightest-Wireless-Esports-Gaming-Mouse-Yet/default.aspx; https://www.windowscentral.com/logitech-unveils-its-lightest-gaming-mouse-ever-logitech-g-pro-x-superlight
- Reference photo(s): https://cdn.mos.cms.futurecdn.net/UjoRUS3HxUtXdDwLMYz2G5-2048-80.jpg
- Era/colour cues: Smooth matte shell with no holes, small G logo near the back, tiny blue LED near the front (black version); the linked photo is the white version.
- Camera: top face flat to the camera (see Camera section)
- Bold macro landmarks (centred in x18-110 / y18-110, readable at 64 px): (1) Smooth solid hump with no holes | (2) Fine seam line splitting the two main buttons | (3) Small scroll wheel with a silver ring | (4) Thin side thumb buttons on the left | (5) Tiny status LED dot near the front
- Real badge/label (reference only): Real: G logo at the rear. NOT DRAWN on icon.
- Missing/unconfirmed: The black-version photo I used for colour has no recorded source link; the linked photo is the white one. The Commons Superlight photo is the 2023 Superlight 2 (pink), not this model.

## Current in-game icons vs the new rules (rendered from public/icons at f76916f)
- Museum peripherals: 13 of the 20 icons carry a baked-in text caption (kb-asr33, ms-wooden, ms-alto, kb-modelf, ms-green, ms-lisa, kb-modelm, kb-extended, kb-natural, kb-g15, ms-mx518, kb-k70, kb-60he), which the zero-text rule now forbids. Most of the keyboards and the sculpted mice (ms-mouseman, ms-intellimouse, ms-optical, ms-deathadder, ms-superlight) show a top/side face on a pad, i.e. 3/4, which the camera rule forbids. Whole pass needed.
- The four GPUs and rack-t6 carry no text; they are already side-on and close to the references (no change needed for text; redraw only if the landmarks above are missed).
- scripts/art/icon_text_check.py lists epyc/blackwidow/deathadder/intellimouse as banned words (line 46): useful for the check.

## Five verification checks (first run on f76916f; re-run on ae9748d, see below)

1. Seven duplicate display names: PASS.
   - src/lib/facilities.js:110 artix5870 'Artix 5870 mining card'; :113 alder7970 'Alder 7970 mining card'; :120 raster1080 'Raster 1080 compute card'; :125 raster4090 'Raster 4090 compute card'; :129 ddr3_2 '2 GB DDR3-1333 mining stick'; :191 psuAT '192 W AT plant supply'; :203 l-nvlink 'Raster Link cluster bridge'. The bench twins keep v-5870, v-7970, v-1080, v-4090, m-ddr3a, p-at150, br-nvlink names.
   - tests/unit/displayNames.test.js:15-23 (no shared name across PARTS + PERIPHERALS) and :25-41 (the seven pairs by id and name). I ran `node --test`: 4/4 pass; 43/43 across displayNames, ramChipset, bench and parodyNames.
   - My own scan of PARTS (745) + PERIPHERALS (20) + MUSEUM_BOARDS (3) found 0 duplicate names. Gap: the test does not include MUSEUM_BOARDS (no collision today).
2. EPYC spelling: PASS, with notes.
   - Repo: the real chip line is spelled EPYC in docs/closed-testing-names.md:67, docs/roadmap.md:82, src/lib/facilities.js:49 and the id sc-epyc7742; no 'AMD Epic' remains (tests/unit/displayNames.test.js:43-48 checks 5 files).
   - Audits: /workspace/audits/real-specs-2026-12-03.csv:643 and :681 now read 'AMD EPYC 7601/7742'. Stale 'AMD Epic' copies remain only in real-specs-2026-12-03.csv.bak-datefix:643,681 and two scratch JSONs (work/specs/report.json, work/photo-check/hits.json).
   - The in-game parody 'Alder Epic 7601/7742/...' (facilities.js:253,296; research.js:286; howto.js:44) intentionally keeps 'Epic'. Flag: 'Epic' is one letter from EPYC (a homophone), so Andrew should confirm it counts as a parody and not a near-copy.
3. WiseMouse Optical year 2000: PASS.
   - src/lib/museum.js:27 year 2000 and spec '2000: ...'; tests/unit/displayNames.test.js:50-54 asserts year 2000 and /^2000:/. (The pre-fix main 7f copy had 1999.)
   - releaseMonths.js and itemInfo.js have no ms-optical entry at all (museum peripherals are not keyed there), so nothing can disagree. docs/game-rules.md:399 mentions the id with no year.
4. RAM price multiplier: PASS, with nuances.
   - Wired: src/lib/benchParts.js:76-91 (STICK_BASE per memory type, STICK_MULT {capacity 0.12, speed 0.12, min 0.85, max 1.25}, stickPriceMult) and :92-94 stick() uses price(year, 0.06 * stickPriceMult(...)).
   - Tested: tests/unit/ramChipset.test.js:63-87 (base = 1, caps, smooth, chip banks and board-only memory stay x1, every stick within the clamp); the six memory tests all pass.
   - My script on all 11 new sticks: simm72-4 x0.920, ddr333 x1.116, ddr2-533 x0.973, ddr3-1066 x0.896, ddr3-1866 x1.132, ddr3-2400 x1.250 (at the cap), ddr4-2400 x1.014, ddr4-3000 x1.132, ddr5-5200 x1.010, ddr5-5600 x1.019, ddr5-6400 x1.125; cost equals price(year, 0.06*mult) for all 11; the 19 chip-bank sticks are exactly x1.
   - Nuance 1: the base is the first MAINSTREAM stick, not the first stick: DDR3's base is 2 GB-1333, so the earlier 1 GB-1066 stick prices below x1 (0.896); same for simm72 (4 MB) and DDR2 (533).
   - Nuance 2: price() rounds, so ddr5-5200/5600 show a ratio of 1.000 against a 1.010/1.019 multiplier (inside the test tolerance).
   - Speed: src/lib/facilities.js:1665-1671 memSpeed = min(stick speed, board memMax, board.memLock ? CPU rating : no cap); tested at tests/unit/bench.test.js:89-90. Nuance: the CPU rating only caps on boards that hold memory to rated speed (memLock), not on every board.
5. Board chipset field and tier: FAIL as worded (field is not on every board); price part PASS.
   - benchParts.js:44-57 board() takes optional chipset/tier; line 244-245 sets six more. Only 17 of 139 boards have a chipset field (the 11 new boards plus b-be6, b-bp6, b-kt7, b-915btx, b-x58c, b-zenith); 11 have a tier. The other 122 are either whole computers (65) or boards whose name already carries the chipset (57), as the comment at benchParts.js:243 says 'catalog only'.
   - No price effect: all 139 boards cost exactly price(year, 0.3) (my script). No test asserts that directly.
   - Tested: tests/unit/ramChipset.test.js:162-169 checks the 17 ids for a chipset string and that any tier is one of entry/mainstream/enthusiast/hedt.
   - Not 'every board' unless Andrew wants the field added to the other 122 (a catalog data task, not done here).

Known bug (not fixed, as asked): src/lib/itemInfo.js:463 builds 'It needs a ${SOCKET_NAMES[...]} board ...', which reads 'It needs a AM3+ board' (also 'a AM4', 'a AM5', 'a LGA...'); socket names set at facilities.js:1249.

## Link check
93 URLs checked with curl and a browser user agent; 89 returned 200. Not 200: linustechtips.com topic (curl got a 403; WebFetch read it fine), corsair.com press release (the fetch got a 403), neowin.net MX518 news (the fetch got a 403), and the http:// Wayback link (the fetch got a 500; the https:// form returned 200). Raw list: work/linkcheck.txt. Two pages were not used because the fetch failed: guru3d K70 review (403) and a BusinessWire press image (no response).

## Proposed skill lessons (not applied)
- tet-hardware-audit: when Commons has no photo of the original model, record the press/review page as the photo source and mark the item PARTIAL rather than using a later revision silently.
- tet-hardware-audit: an old-hardware year is the first retail/ship date; list the announce date beside it (Wooting, 7970, 5970, DDR3).
- tet-pixel-art-and-icons: new icon rule: zero text and parody markings baked in; record the real badge as reference 'not drawn'.
- tet-pixel-art-and-icons: keyboards and mice under 'straight front elevation' need a ruling (face-on top face vs thin edge) before the art pass.
- tet-hardware-audit: do not draw a DIY frame type as a named SKU; pair it with the best dated real product and mark PARTIAL.
- tet-hardware-audit: check a photo's model/revision and colour (DeathAdder blue vs green, Superlight 2 vs Superlight) before using it for cues.
- tet-feedback-and-lists: after renames, regenerate the catalog so the 'unknown' list and names match main.

## Re-run of checks 1-5 on main ae9748d (Dec 10, 2026)
Unit tests run: displayNames, ramChipset, bench, parodyNames, dataIntegrity = 57 tests, 57 pass, 0 fail.

1. Seven display names: PASS, unchanged. facilities.js:110 artix5870 "Artix 5870 mining card", :113 alder7970 "Alder 7970 mining card", :120 raster1080 "Raster 1080 compute card", :125 raster4090 "Raster 4090 compute card", :129 ddr3_2 "2 GB DDR3-1333 mining stick", :191 psuAT "192 W AT plant supply", :203 l-nvlink "Raster Link cluster bridge". Bench twins keep their names (v-5870, v-7970, v-1080, v-4090, m-ddr3a, p-at150, br-nvlink); displayNames.test.js:26-34 lists the pairs. Scan of all 768 names: 0 duplicates. No further change needed.
2. EPYC: PASS, unchanged. No "AMD Epic" in the repo (only the test's own regex at displayNames.test.js:46). In-game "Alder Epic 7601/7742" stays (Andrew approved).
3. WiseMouse Optical 2000: PASS, unchanged. museum.js:27 year 2000, spec "2000: ...".
4. RAM multiplier and speed: PASS, unchanged. benchParts.js:76-91; all 11 new sticks match price(year, 0.06 x multiplier), 19 chip-bank sticks x1. Speed at facilities.js:1680-1683 = min(stick, board cap, CPU rating on memLock boards).
5. Chipset and tier: FAIL as worded, same as Dec 8. 17 of 139 boards have a chipset field, 11 have a tier; all 139 boards cost exactly price(year, 0.3).
   NEW since f76916f: the chipset field of b-nf3gb now reads the parody "nFuse3 250Gb" (benchParts.js:229, renamed in #225) although the comment at benchParts.js:48 calls the field "the real chipset code". Players see "nFuse3 250Gb chipset, ..." in the board's ? box (itemInfo.js:462). docs/hardware/ram-chipset-2026-12-08.md:43 also says nFuse3. Needs Andrew: is the chipset field meant to hold the real code or the parody?

## GD-84 chipset-backfill draft PR
No PR exists. GitHub has only two open PRs, #235 (claude/play-only-cleanup, draft) and #229 (claude/icon-batch-d, draft). No remote branch named chipset-backfill exists. The only trace is a local git worktree /workspace/tet-chipset on branch feat/chipset-backfill, created from f76916f (reflog: "branch: Created from f76916f"), with no commits of its own and a clean tree. So there is nothing to check CI on or test for merge, and nothing was merged. "GD-84" appears in no file on the box.
