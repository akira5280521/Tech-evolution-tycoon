import csv, json
C="CONFIRMED"; P="PARTIAL"; U="UNCONFIRMED"
CM="https://commons.wikimedia.org/wiki/File:"
WP="https://en.wikipedia.org/wiki/"
FRONT="straight front elevation"
items=[]
def add(**k): items.append(k)

add(id="artix5870",name="Artix 5870 mining card",year=2009,group="mining GPU",
 real="ATI Radeon HD 5870 (Cypress XT), 23 Sep 2009, 1 GB GDDR5, 188 W, 2.72 TFLOPS FP32",
 src=[WP+"Radeon_HD_5000_series","https://www.tomshardware.com/reviews/radeon-hd-5870,2422-5.html"],
 photo=[CM+"Sapphire_Radeon_HD_5870-front_oblique_PNr%C2%B00310.jpg"],
 cues="Matte black shroud with dark-red tint and red lettering panel, big black blower fan with silver-blue partner hub, silver bracket with 3 video outputs plus vent slots, gold PCIe fingers. 2009 ATI era: black and red.",
 camera=FRONT+" (cooler face toward the viewer, bracket on the left)",
 lm=["Long black slab shroud spanning the full x18-110 width","Large round blower fan at the right end with a heavy red ring and dark hub","Red-tinted panel/stripe on the shroud left of the fan","Silver I/O bracket on the left edge with stacked port slots and vent grille","Short gold PCIe finger strip along the bottom edge"],
 badge="Real: ATI logo and 'Radeon' wordmark on shroud; the photo is a Sapphire partner card (Sapphire hub logo). NOT DRAWN on icon.",
 conf=C,missing="Photo is a partner-branded reference-design card; power-connector count not read from a source (read it off the photo at art time).",flags="")
add(id="artix5970",name="Artix 5970",year=2009,group="mining GPU",
 real="ATI Radeon HD 5970 (Hemlock, two Cypress), announced 12 Oct 2009, retail 18 Nov 2009, 2 GB GDDR5 (2x1 GB), 294 W, 4.64 TFLOPS FP32",
 src=[WP+"Radeon_HD_5000_series","https://www.techspot.com/specs/gpu/44411-amd-radeon-hd-5970.html"],
 photo=[CM+"ATI_Radeon_HD_5970_Graphics_Card-oblique_view.jpg",CM+"ATI_Radeon_HD_5970_Graphics_Card-top_view.jpg"],
 cues="Longest of the four: black shroud, one thin red line running its whole length, red-glowing ring fan with a red hub at the right end, two red-orange vent slots at the rear end cap, silver bracket.",
 camera=FRONT+" (cooler face toward the viewer, bracket on the left)",
 lm=["Very long black slab, edge to edge across x18-110","Thin bright-red pinstripe running the full length of the shroud","Red-ringed fan with a red hub at the right end","Two red rear-end vent slots at the far right","Silver bracket left, gold finger strip along the bottom"],
 badge="Real: ATI logo in the fan hub, 'Radeon' text. NOT DRAWN on icon.",
 conf=C,missing="Year basis: game 2009 matches the Nov 2009 retail date (announced Oct 12). Card length in mm not sourced this pass.",flags="")
add(id="alder6990",name="Alder 6990",year=2011,group="mining GPU",
 real="AMD Radeon HD 6990 (Antilles, two Cayman), 8 Mar 2011 (AMD PR; Wikipedia says 9 Mar), 4 GB GDDR5, 375 W Performance BIOS (450 W Extreme BIOS), 5.1 TFLOPS FP32, $699",
 src=[WP+"Radeon_HD_6000_series","https://ir.amd.com/news-events/press-releases/detail/342/amd-extends-graphics-performance-lead-launches-worlds-fastest-graphics-card-again","https://www.geeks3d.com/20110308/amd-radeon-hd-6990-launch-day-a-500w-and-700-dual-gpu-graphics-card-for-the-fanatic/"],
 photo=["https://www.legitreviews.com/images/reviews/1566/radeon-6990.jpg","https://www.legitreviews.com/amd-radeon-hd-6990-4gb-dual-gpu-video-card-review_1566"],
 cues="Matte black shroud with angular red shard/fang decals sweeping across it, centred red-ringed fan, silver bracket, black PCB edge.",
 camera=FRONT+" (cooler face toward the viewer, bracket on the left)",
 lm=["Full-length black slab across x18-110","Centred fan with a bold red ring and red hub","Angular red shard/fang decals sweeping left and right of the fan","Silver bracket on the left","Gold finger strip along the bottom"],
 badge="Real: AMD logo along the bottom edge, 'Radeon' badge in the fan hub. NOT DRAWN on icon.",
 conf=C,missing="375 W is not in the AMD press release text I fetched (no TDP in it); it comes from launch coverage (Geeks3D quoting the Performance BIOS 375 W). Output ports not sourced. The photo is a promo shot in a presentation case.",flags="Date: AMD PR 8 Mar 2011 vs Wikipedia 9 Mar 2011 (game year 2011 fine either way).")
add(id="alder7970",name="Alder 7970 mining card",year=2012,group="mining GPU",
 real="AMD Radeon HD 7970 (Tahiti XT), announced 22 Dec 2011, in stores 9 Jan 2012, 3 GB GDDR5, 250 W, 3.79 TFLOPS FP32",
 src=[WP+"Radeon_HD_7000_series","https://ir.amd.com/news-events/press-releases/detail/201/amd-launches-worlds-fastest-single-gpu-graphics-card----the-amd-radeontm-hd-7970","https://www.legitreviews.com/amd-radeon-hd-7970-3gb-video-card-review_1805"],
 photo=["https://www.legitreviews.com/images/reviews/1805/radeon-7970.jpg","https://www.legitreviews.com/images/reviews/1805/radeon-7970-angle.jpg"],
 cues="Black shroud with a large red recessed rectangular plate on the left half, red stripe along the lower edge, red-ringed blower at the right with a small badge hub. (Commons 7970 files show a bare PCB, so they are not used for the shroud.)",
 camera=FRONT+" (cooler face toward the viewer, bracket on the left)",
 lm=["Black slab shroud across x18-110","Big red rectangular plate on the left half of the shroud (plain red, no letters)","Red-ringed blower fan at the right end","Red stripe along the lower edge","Silver bracket left, gold finger strip at the bottom"],
 badge="Real: embossed 'Radeon' wordmark on the red plate, AMD badge in the fan hub. NOT DRAWN on icon (leave the plate blank).",
 conf=C,missing="",flags="Game year 2012 follows the 9 Jan 2012 retail date; AMD's launch PR and the Legit Reviews review are dated Dec 2011 (22 and 21 Dec).")
add(id="rack-t6",name="6-card T-slot frame",year=2014,group="mining frame",
 real="Closest real product: Spotswood 'Open-frame Mining Tray' (Rich Chomiczewski), anodized aluminium T-slot extrusion, six GPUs about 25 mm apart, two PSU mounts; first seen in the Linus Tech Tips forum 16 Jan 2014. A generic home-built T-slot/80-20 type, not a single SKU.",
 src=["https://linustechtips.com/topic/102760-open-mining-tray/ (curl got a 403; WebFetch read it)","https://richchomiczewski.wordpress.com/open-frame-mining-tray/","https://web.archive.org/web/20150124052236/https://richchomiczewski.wordpress.com/open-frame-mining-tray/","https://www.reddit.com/r/vertcoin/comments/2244tt/project_update_gpu_rack/"],
 photo=["https://i0.wp.com/i715.photobucket.com/albums/ww153/Spotswood_/Open-frame%20Mining%20Tray/ModelBwPosts-640_zps05ab7505.jpg","https://i0.wp.com/i715.photobucket.com/albums/ww153/Spotswood_/Open-frame%20Mining%20Tray/Manual/Open-framelower-640_zpsf7cb08a4.jpg"],
 cues="Silver anodized extrusion with deep T-grooves, open air, no panels; cards on risers above a low tray holding the board and PSUs. Dull silver-grey, bolt-corner brackets.",
 camera=FRONT+" (open frame, cards standing side by side)",
 lm=["Two tall silver uprights with visible groove lines at the left and right","One horizontal GPU bar across the top spanning x18-110","Six evenly spaced card slots (about 13 px pitch)","Low base tray with a green board block and a black PSU block","Thin cross rail near the base with corner bracket dots"],
 badge="Real: none printed on the frame in the photos; the maker's name is a real small business. Nothing drawn.",
 conf=P,missing="The generic frame is not one SKU; the Spotswood tray is the best-documented 2014 match, and its photos are watermarked photobucket copies. No wide/deep variant is chosen for the game.",flags="Game spec says miners bolted these together 'before shops sold them'; the Spotswood trays were sold as a kit in Jan 2014, so the sentence is only roughly right (the first big-retail 6-GPU frames are 2017). Not changed.")
add(id="ddr3_2",name="2 GB DDR3-1333 mining stick",year=2008,group="mining RAM",
 real="Unbuffered 2 GB DDR3-1333 (PC3-10600) DIMM; first 2 GB DDR3-1333 kits announced May 2007 (OCZ 23 May, Corsair 26 May 2007). Example photo: Kingston ValueRAM 2 GB DDR3-1333.",
 src=[WP+"DDR3_SDRAM","https://www.techpowerup.com/31637/ocz-offers-new-ddr3-gold-series-memory-kits","https://www.techpowerup.com/31805/corsair-reveals-upcoming-ddr3-lineup"],
 photo=[CM+"Kingston_DDR3-1333_2_Gb.jpg",CM+"Kingston_KVR1333D3N9_4G_IMGP5970_smial_wp.jpg"],
 cues="Green PCB, black square DRAM chips in a row, white barcode/spec label, gold fingers with an off-centre key notch. Plain 2007-2009 value-RAM look (no heat spreader).",
 camera=FRONT+" (stick lying flat face-on, long edge horizontal)",
 lm=["Long thin green PCB strip filling x18-110","Row of black square DRAM chips (the photo shows 4 large chips; the count depends on the part, check)","Gold finger strip along the bottom with an off-centre key notch","White barcode/spec label block","Small retention notches at both short ends"],
 badge="Real: maker logo and printed spec label (Kingston in the photo). NOT DRAWN on icon.",
 conf=P,missing="No SKU pinned (any maker's 2 GB DDR3-1333 UDIMM fits); chip count not confirmed for a single SKU.",flags="Game year 2008 vs first real 2 GB DDR3-1333 kits in May 2007 (the game's 2008 follows the X58/Core i7 era). The mine stick reuses the bench icon /icons/bench/m-ddr3a.png, so one redraw serves both.")

# peripherals
def per(id,name,year,kind,real,src,photo,cues,lm,badge,conf,missing,flags,camera=None):
    add(id=id,name=name,year=year,group="museum "+kind,real=real,src=src,photo=photo,cues=cues,camera=camera or FRONT+" (see the camera note)",lm=lm,badge=badge,conf=conf,missing=missing,flags=flags)

per("kb-asr33","Teletypo Model 33 ASR",1963,"keyboard","Teletype Model 33 ASR (automatic send-receive with paper-tape reader/punch), introduced 1963",[WP+"Teletype_Model_33"],[CM+"ASR-33_at_CHM.agr.jpg"],
 "Cream upper housing, grey round-topped keys, olive-green tape unit and base, paper roll on top.",
 ["Cream upper housing box across the top","Paper roll/platen bulging on top with a paper sheet","Bank of round grey keycaps in staggered rows at the front","Olive-green paper-tape reader/punch block on the left","Olive base/stand under the cream housing"],
 "Real: 'Teletype' nameplate on the front. NOT DRAWN on icon.",C,"","The tile is a whole terminal (printer + keyboard + tape unit), not a bare keyboard.")
per("kb-modelf","Inland Model F",1981,"keyboard","IBM Model F keyboard (the IBM PC's, 83 keys, buckling spring), made 1981-1985",[WP+"Model_F_keyboard"],[CM+"IBM_Model_F_XT_keyboard_(German_QWERTZ_layout;_USB_converted).jpg"],
 "Cream-white case, beige keys with a few grey modifiers, square badge top-left.",
 ["Wide cream-white slab with a stepped front edge","Left block of function keys in two columns of five","Main letter block of beige keycaps","Long spacebar on the bottom row","Square badge plate at the top-left of the case"],
 "Real: IBM badge top-left. NOT DRAWN on icon.",C,"Photo is the German ISO-layout XT variant (US ANSI 83-key layout has the same left F-key block; the Enter shape differs).","")
per("kb-modelm","Inland Model M",1985,"keyboard","IBM Model M 101-key keyboard (1391401), family started 1985",[WP+"Model_M_keyboard"],[CM+"Model_M_1391401_keyboard.jpg"],
 "Light grey-cream case, grey and dark-grey keys, badge top-left, indicator LEDs top-right.",
 ["Wide light-grey slab with a deep rear edge","Function-key row across the top","Dark-grey modifier keys framing the light letter keys","Numeric keypad and arrow cluster on the right","Square badge top-left and three LEDs top-right"],
 "Real: IBM logo badge top-left. NOT DRAWN on icon.",C,"","Year: 1985 is the family start; the 101-key board shipped with the PC AT/XT from 1986 (Wikipedia). Game 1985 stays defensible.")
per("kb-extended","Orchard Extended Keyboard",1987,"keyboard","Apple Extended Keyboard (M0115), 1987, Apple Desktop Bus, 105 keys",[WP+"Apple_Extended_Keyboard"],[CM+"Apple_Extended_Keyboard_M0115.jpg"],
 "Platinum-beige case with grey-beige keys, indicator LEDs top-right, deep serrated body.",
 ["Wide platinum slab","15 function keys across the top","Three LED indicators at the top-right","Numeric keypad plus arrow and editing cluster on the right","Long spacebar and a logo spot at the lower-left of the case"],
 "Real: Apple logo at the lower-left. NOT DRAWN on icon.",C,"","")
per("kb-natural","Microsquish Natural Keyboard",1994,"keyboard","Microsoft Natural Keyboard, introduced 6 Sep 1994, released Oct 1994, $99.99 (the Win95 Windows/Menu keys came with the 1995 Elite)",[WP+"Microsoft_ergonomic_keyboards"],[CM+"MicrosoftNaturalKeyboardGen1.jpg"],
 "Cream-white, split gull-wing layout with a raised middle and a wide front palm rest.",
 ["Two key halves angled in a V with a gap in the middle","Raised central arch (gull wing)","Wide palm rest across the front","Cream-white body with light keys","Curved overall outline, wider at the front"],
 "Real: Microsoft name near the top centre. NOT DRAWN on icon.",P,"Photo not checked key by key for the absence of Windows keys (the 1994 original has none).","")
per("kb-g15","Logiclick G15",2005,"keyboard","Logitech G15 (first G-series keyboard), launched Oct 2005, $79.99, 18 G-keys, fold-up LCD, blue backlight",["https://www.digitaltrends.com/gaming/logitech-goes-game-happy-with-g-series/","https://newatlas.com/logitechs-g15-keyboard-with-adjustable-tilt-lcd-display-and-extra-programmable-keys/4421/"],[CM+"Logitech_G15_Keyboard.jpg",CM+"Logitech_Gaming-Keyboard_G15.jpg"],
 "Silver and black frame, blue-lit keys, tilting LCD pod on top.",
 ["Raised LCD pod centred on top","Block of G-keys down the left side","Blue-lit keys on a dark base","Silver trim bar framing the keys","Palm rest across the front"],
 "Real: Logitech logo and G15 text on the case. NOT DRAWN on icon.",P,"Photos may be the 2005 v1 or the later refresh; not confirmed which. Key counts for the G-key block not confirmed from a source.","")
per("kb-blackwidow","Lazer Redback",2010,"keyboard","Razer BlackWidow (original), announced Aug/Sep 2010, Cherry MX Blue, NO backlight; the backlit one is the BlackWidow Ultimate",["https://www.razer.com/newsroom/product-news/the-worlds-first-mechanical-keyboard-designed-for-gaming-launched-at-gamescom-2010"],[CM+"Razer_BlackWidow_Ultimate_2014_Elite_Mechanical_Gaming_Keyboard.jpg"],
 "Matte black, raised keycaps; the 2014 Ultimate photo is green-lit.",
 ["Wide matte-black slab","Raised keys with visible gaps","Full-size layout with a numeric pad","Small logo spot at the top right (reference only)","No backlight on the 2010 original, so no glow"],
 "Real: Razer three-snake logo. NOT DRAWN on icon.",P,"No photo of the 2010 original found; the photo is a later model. Original's exact logo spot and side-key layout are unconfirmed.","Do not draw a backlight: the 2010 original had none.")
per("kb-k70","Coresail K70",2013,"keyboard","Corsair Vengeance K70, announced 21 Mar 2013, Cherry MX Red, brushed aluminium top, red backlight",["https://www.techpowerup.com/181737/corsair-announces-vengeance-k70-mechanical-gaming-keyboard","https://www.techspot.com/news/52018-corsair-intros-vengeance-k70-a-revamped-all-mechanical-k60.html","https://www.pcgamer.com/corsair-vengeance-k70-review/"],["https://cdn.mos.cms.futurecdn.net/e26e2164eb38064140c1a7ba67ef31ab-1920-80.jpg"],
 "Black brushed-aluminium plate, red-lit keys, red textured WASD and 1-6 keys, wrist rest.",
 ["Black brushed-metal plate across x18-110","Textured red WASD and 1-6 key cluster","Row of media keys at the top right","Wide wrist rest along the front edge","Floating black keycaps with a thin red under-glow"],
 "Real: Corsair sails logo, Vengeance/K70 text. NOT DRAWN on icon.",C,"The PC Gamer image is a product shot (review of the K70).","Corsair press page: the fetch got a 403 (the TechPowerUp and TechSpot copies loaded).")
per("kb-magic","Orchard Wonder Keyboard",2015,"keyboard","Apple Magic Keyboard, introduced 13 Oct 2015, wireless, built-in battery charged by Lightning",["https://www.apple.com/newsroom/2015/10/13Apple-Updates-iMac-Family-with-Stunning-New-Retina-Displays/","https://www.theverge.com/2015/10/13/9512501/apple-imac-magic-keyboard-announced-mouse-2-trackpad-2"],[CM+"Apple_Keyboards_2nd_3rd_Gen_right.png"],
 "Silver aluminium slab, white keys with grey legends, very low profile.",
 ["Very thin silver slab, wide and flat","White flat keys in tight rows","Rounded corners on a clean silver border","Full-size layout with a number pad","Short arrow cluster on the bottom right"],
 "Real: Apple logo is not on the face; nothing printed on the Magic Keyboard face except key legends. Key legends NOT DRAWN.",P,"The Commons photo shows two generations side by side; which one is the 2015 Magic Keyboard is not labelled. Model number not verified this pass.","In a true front elevation this slab is only a few pixels thick: needs the camera ruling below.")
per("kb-60he","Hooting 60HE",2022,"keyboard","Wooting 60HE, first batch shipped Jun-Aug 2022 (Wooting posts), magnetic Hall-effect switches; announced late 2021 (earlier note: Oct 2021, not re-checked)",["https://wooting.io/post/mass-production-done","https://wooting.io/post/new-batches-and-lets-celebrate","https://www.pcgamer.com/wooting-60he-review/"],["https://cdn.mos.cms.futurecdn.net/oQaqiCa4RjBFmjydjqgRuC-1920-80.jpg","https://lanoc.org/review/input-devices/wooting-60he?showall=1"],
 "Black 60% board, black keys with front-printed legends, optional yellow strap, RGB underglow.",
 ["Compact black 60% slab (about 3:1 wide)","Yellow strap loop at the upper-left corner","Five rows of black keys with no function row or arrows","Thick black chassis rim","Thin RGB glow strip along the edge"],
 "Real: Wooting logo and the strap's printed slogan. NOT DRAWN on icon (leave the strap plain yellow).",C,"Announce date not re-verified this pass.","Game 2022 matches the shipping year.")
per("ms-wooden","Stanbridge wooden mouse",1964,"mouse","Douglas Engelbart's first mouse prototype (built 1964, shown 9 Dec 1968); the CHM photo is a replica",[WP+"Computer_mouse"],[CM+"Douglas_Engelbart%27s_prototype_mouse_-_Computer_History_Museum.jpg"],
 "Warm walnut wooden box with grain, one red button at the front, braided cable.",
 ["Chunky rounded-rectangle wooden block","Warm walnut grain stripes","Single red button on top near the front","Braided cable leaving the front","Metal wheel edge showing at the base"],
 "Real: none (no markings on the prototype). Nothing drawn.",P,"The photo is a CHM replica (its placard says so); the original SRI photo is not freely linked. Wheel layout not seen in the photo.","Game spec says built for the first demo; the year 1964 is the build, the demo was 1968.")
per("ms-alto","Copyrox Alto mouse",1973,"mouse","Xerox Alto mouse, 1973, three buttons",[WP+"Xerox_Alto"],[CM+"Xerox_Alto_mouse_-_Computer_History_Museum.jpg"],
 "Cream-yellow shell, three black buttons in a row, cable with a grey D connector.",
 ["Small cream-yellow shell, rounded front","Row of three black buttons at the front","Wire leaving the back","Grey D-sub connector at the cable end (optional)","Slightly flat top"],
 "Real: none visible on the shell. Nothing drawn.",C,"","")
per("ms-lisa","Orchard Lisa mouse",1983,"mouse","Apple Lisa mouse, 1983, one button",[WP+"Apple_Lisa"],[CM+"Apple_Museum_(Prague)_Lisa_Mouse_(1983).jpg"],
 "Olive-khaki beige square box, one wide button across the front.",
 ["Boxy olive-khaki shell, nearly square","Single wide rectangular button across the front","Flat top with a sharp front edge","Cable leaving the bottom edge","Darker seam line under the button"],
 "Real: none visible on the shell. Nothing drawn.",C,"","")
per("ms-green","Microsquish Mouse",1983,"mouse","Microsoft Mouse ('green-eyed mouse'), 1983, two green buttons",[WP+"Microsoft_Mouse"],[CM+"The_first_Microsoft_mouse_(2356496571).jpg"],
 "Pale yellow shell with two teal-green buttons.",
 ["Pale-yellow wedge shell, rounded back","Two teal-green buttons side by side at the front","Cable out the front","Slight shoulder slope toward the back","Pale body against dark teal"],
 "Real: Microsoft name on the shell. NOT DRAWN on icon.",C,"","")
per("ms-mouseman","Logiclick MouseMarshal",1990,"mouse","Logitech MouseMan (right, left and large versions), 1990 (Logitech's own milestones PDF)",["https://www.logitech.com/assets/41042/logitech-milestones-july-2011.pdf"],[CM+"ADB_logitech_mouseman_(2215463902).jpg",CM+"Logitech_MouseMan_M-S38.jpg"],
 "Grey-white sculpted shell (the ADB unit), black OEM version in the M-S38 photo.",
 ["Sculpted right-hand hump, higher on the right","Thumb groove on the left edge","Three buttons (left, small middle, right)","Cable out the front","Two-tone grey-white body"],
 "Real: Logitech/OEM logo on the shell. NOT DRAWN on icon.",P,"Neither Commons photo is confirmed as the 1990 original (the M-S38 is a black OEM unit). The UPI 1991 article fetch got a 403.","Year 1990 is confirmed by Logitech's own milestones page (the 1991 date is the cordless model).")
per("ms-intellimouse","Microsquish WiseMouse",1996,"mouse","Microsoft IntelliMouse (first mainstream scroll-wheel mouse), 1996",[WP+"IntelliMouse"],[CM+"Microsoft_IntelliMouse_Explorer_40A.jpg"],
 "Off-white shell; the photo is the 1999 Explorer, silver and white, not the 1996 mouse.",
 ["Hump shell with a rounded back","Two big front buttons with a scroll wheel between them","Wheel is a ribbed dark disc","Cable out the front","Off-white body with grey seams"],
 "Real: Microsoft logo on the shell. NOT DRAWN on icon.",P,"No photo of the 1996 original verified (the linked one is the later Explorer); shell colour of the 1996 unit unconfirmed.","")
per("ms-optical","Microsquish WiseMouse Optical",2000,"mouse","Microsoft IntelliMouse Optical (ambidextrous), introduced Jan 2000, on sale Apr 2000; the IntelliEye sensor first shipped in 1999 on the Explorer and the IntelliMouse with IntelliEye",["https://news.microsoft.com/source/1999/04/19/microsofts-sleek-new-intellimouse-explorer-and-intellieye-technology-toss-out-the-mouse-ball-today-at-comdex/",WP+"IntelliMouse","https://conventionalmemory.io/history/microsoft-intellimouse-with-intellieye-1999/"],[CM+"Microsoft_IntelliEye_mouse_1.jpg"],
 "White symmetrical shell, silver or white, red sensor light under it.",
 ["Symmetrical white hump shell (same on both sides)","Scroll wheel between two buttons","Soft red glow from the sensor (underside, optional edge glow)","Cable out the front","Clean white body with light grey seams"],
 "Real: Microsoft logo on the back. NOT DRAWN on icon.",P,"The Commons photo is the IntelliEye model (1999), not clearly the 2000 Optical; the 2000 date comes from a secondary summary (the Wikipedia IntelliMouse page).","Game year 2000 matches the IntelliMouse Optical; 1999 is the first IntelliEye optical (flag only; Andrew fixed this to 2000).")
per("ms-mx518","Logiclick MX518",2005,"mouse","Logitech MX518, announced Mar 2005, released Apr 2005, 1600 dpi, successor to the MX510",["https://worthplaying.com/article/2005/3/9/news/23071-logitech-launches-gaming-grade-optical-mouse/","https://www.neowin.net/news/logitech-announces-mx518/ (the curl fetch got a 403)"],[CM+"Logitech_MX-518_Old_and_New_Front.JPG"],
 "Dark grey/black shell with dimpled metallic-grey rubber grips.",
 ["Asymmetric hump shell","Dimpled rubber side grips","Two big buttons plus a scroll wheel","Two thumb buttons on the left side","Two small dpi buttons behind the wheel"],
 "Real: Logitech logo on the palm area. NOT DRAWN on icon.",C,"","")
per("ms-deathadder","Lazer DoomAdder",2006,"mouse","Razer DeathAdder (original), launched mid-Dec 2006, 1800 dpi, blue lit logo and wheel",["https://www.techpowerup.com/21156/razer-unveils-the-deathadder-gaming-mouse-with-3g-infrared-sensor-technology","https://techcrunch.com/2006/12/01/razer-deathadder-strikes/"],[CM+"Razer_DeathAdder_2013_Edition-front_oblique-ar_16to10-fs_PNr%C2%B00400.jpg"],
 "Matte black, deep tall hump, blue light on the logo and wheel (original); the 2013 photo is green.",
 ["Tall asymmetric black hump","Left thumb rest curve with two side buttons","Two big buttons with a scroll wheel","Blue-lit wheel (original)","Logo glow spot at the rear"],
 "Real: Razer snake logo (lit blue on the original). NOT DRAWN on icon.",P,"The photo is the 2013 Edition (green); the original 2006 look is only known from the text (blue).","Current in-game icon uses a blue light; the original is blue, so keep it blue if any glow is used (no logo).")
per("ms-superlight","Logiclick G Pro X Featherweight",2020,"mouse","Logitech G Pro X Superlight, announced 18 Nov 2020, under 63 g, wireless",["https://news.logitech.com/press-releases/news-details/2020/Logitech-G-Unveils-Its-Lightest-Wireless-Esports-Gaming-Mouse-Yet/default.aspx","https://www.windowscentral.com/logitech-unveils-its-lightest-gaming-mouse-ever-logitech-g-pro-x-superlight"],["https://cdn.mos.cms.futurecdn.net/UjoRUS3HxUtXdDwLMYz2G5-2048-80.jpg"],
 "Smooth matte shell with no holes, small G logo near the back, tiny blue LED near the front (black version); the linked photo is the white version.",
 ["Smooth solid hump with no holes","Fine seam line splitting the two main buttons","Small scroll wheel with a silver ring","Thin side thumb buttons on the left","Tiny status LED dot near the front"],
 "Real: G logo at the rear. NOT DRAWN on icon.",C,"The black-version photo I used for colour has no recorded source link; the linked photo is the white one. The Commons Superlight photo is the 2023 Superlight 2 (pink), not this model.","")

CAM_NOTE=("CAMERA RULING NEEDED (flag): 'straight front elevation' for a keyboard or mouse would show only a thin edge. "
 "The landmarks above assume the top face presented flat to the camera (the keyboard stood up facing the viewer, the mouse seen from above with the cable at the top), "
 "which is flat and straight-on with no 3/4 view. If Andrew means a literal side edge, the key and button landmarks cannot be drawn.")
LIGHT=("Lighting for all 26: warm top-left key light, deep shadow on the right/bottom sides (#0d0b1e / #05040d), 1 px specular rim on the lit edges, half-step "
 "checker/stipple falloff, 48-64 colours, no blur or gradient, no text or parody markings baked in, content centred inside x18-110 / y18-110 of the 128x128 and readable at 64 px.")

cnt={C:0,P:0,U:0}
for i in items: cnt[i['conf']]+=1
json.dump(items,open("work/items.json","w"),indent=1)
with open("reference-lock.csv","w",newline="") as f:
    w=csv.writer(f)
    w.writerow(["id","display_name","game_year","group","real_model_and_dates","spec_source_urls","reference_photo_urls","era_colour_cues","camera","macro_landmarks_x18-110_y18-110","real_badge_reference_NOT_DRAWN_on_icon","confidence","missing","flags"])
    for i in items:
        w.writerow([i['id'],i['name'],i['year'],i['group'],i['real'],"; ".join(i['src']),"; ".join(i['photo']),i['cues'],i['camera']," | ".join(f"{n+1}. {l}" for n,l in enumerate(i['lm'])),i['badge'],i['conf'],i['missing'],i['flags']])
print(cnt,len(items))
open("work/cam_light.txt","w").write(CAM_NOTE+"\n"+LIGHT)
