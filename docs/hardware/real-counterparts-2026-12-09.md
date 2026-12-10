# Real-world counterparts for the 26 "unknown" catalog items (Dec 9, 2026)

The catalog audit at main 7f544a2 listed 26 items with no real-world
counterpart: the 4 mine-only graphics cards, the `rack-t6` mining frame, the
`ddr3_2` mining stick and the 20 museum peripherals. This file records the real
hardware behind each one, for the art lane and for anyone checking dates and
specs.

Real company and product names appear only here, in docs. The game itself
keeps the parody names (`tests/unit/parodyNames.test.js` checks every module
players read), so no display name, id, year, spec or price changed.

## Mining cards and parts (`src/lib/facilities.js`)

| Id | Game name | Year | Real counterpart |
| --- | --- | --- | --- |
| artix5870 | Artix 5870 mining card | 2009 | ATI Radeon HD 5870 (Cypress XT), 1 GB GDDR5, 188 W |
| artix5970 | Artix 5970 | 2009 | ATI Radeon HD 5970 (Hemlock: two Cypress chips), 2 GB GDDR5, 294 W |
| alder6990 | Alder 6990 | 2011 | AMD Radeon HD 6990 (Antilles: two Cayman chips), 4 GB GDDR5, 375 W |
| alder7970 | Alder 7970 mining card | 2012 | AMD Radeon HD 7970 (Tahiti XT), 3 GB GDDR5, 250 W |
| rack-t6 | 6-card T-slot frame | 2014 | No single product: the home-built open mining frame of aluminium T-slot extrusion (2020-series profile) with six cards on PCI Express x1-to-x16 risers; ready-made T-slot trays were sold from Jan 2014 |
| ddr3_2 | 2 GB DDR3-1333 mining stick | 2007 | A generic JEDEC 2 GB DDR3-1333 unbuffered desktop DIMM, PC3-10600 (240-pin) |

The other mining-capable cards (raster1080, raster3060, raster3090,
raster4090) already have their counterparts in their spec lines
("A 1080-class card" and so on): GeForce GTX 1080, RTX 3060, RTX 3090 and
RTX 4090.

## Museum peripherals (`PERIPHERALS` in `src/lib/museum.js`)

| Id | Game name | Year | Real counterpart |
| --- | --- | --- | --- |
| kb-asr33 | Teletypo Model 33 ASR | 1963 | Teletype Model 33 ASR |
| kb-modelf | Inland Model F | 1981 | IBM Model F (the 83-key PC keyboard) |
| kb-modelm | Inland Model M | 1985 | IBM Model M (101-key Enhanced Keyboard) |
| kb-extended | Orchard Extended Keyboard | 1987 | Apple Extended Keyboard (M0115, ADB) |
| kb-natural | Microsquish Natural Keyboard | 1994 | Microsoft Natural Keyboard |
| kb-g15 | Logiclick G15 | 2005 | Logitech G15 |
| kb-blackwidow | Lazer Redback | 2010 | Razer BlackWidow |
| kb-k70 | Coresail K70 | 2013 | Corsair Vengeance K70 |
| kb-magic | Orchard Wonder Keyboard | 2015 | Apple Magic Keyboard |
| kb-60he | Hooting 60HE | 2022 | Wooting 60HE |
| ms-wooden | Stanbridge wooden mouse | 1964 | The SRI prototype mouse by Douglas Engelbart and Bill English |
| ms-alto | Copyrox Alto mouse | 1973 | Xerox Alto three-button mouse |
| ms-lisa | Orchard Lisa mouse | 1983 | Apple Lisa mouse |
| ms-green | Microsquish Mouse | 1983 | Microsoft Mouse (the green-button mouse) |
| ms-mouseman | Logiclick MouseMarshal | 1990 | Logitech MouseMan |
| ms-intellimouse | Microsquish WiseMouse | 1996 | Microsoft IntelliMouse |
| ms-optical | Microsquish WiseMouse Optical | 2000 | Microsoft IntelliMouse Optical (see the note below) |
| ms-mx518 | Logiclick MX518 | 2005 | Logitech MX518 |
| ms-deathadder | Lazer DoomAdder | 2006 | Razer DeathAdder |
| ms-superlight | Logiclick G Pro X Featherweight | 2020 | Logitech G Pro X Superlight |

## Date notes (data batch, Dec 10, 2026)

- **ddr3_2 and its bench twin m-ddr3a** moved from 2008 to 2007, with their
  research (`mem-ddr3-1333`): DDR3 desktop modules were on sale from May 2007.
  The research opens in September 2007 (Intel X38, the first chipset rated
  for DDR3-1333), after DDR3-1066 in June 2007, which it builds on.
- **rack-t6**: ready-made T-slot mining trays were on sale from Jan 2014
  (Spotswood); before that, miners bolted their own frames together. The item
  year stays 2014.
- **ms-optical**: Microsoft's optical mice date from 1999 (IntelliMouse
  Explorer); the IntelliMouse Optical itself followed in 2000, which is the
  year the game keeps.
- **ms-wooden**: built in 1964 and shown publicly on Dec 9, 1968; the item year
  stays 1964.
- **kb-modelm**: introduced in 1985; the 101-key board shipped from 1986. The
  item year stays 1985.
