# Closed testing: era names for approval

Names only. Written for 0.0.22; synced to the names the live game shows as of
0.0.36 (Dec 8, 2026): Raster for the graphics maker, ROC Swift for the
monitors, and the parody product lines Blare, Rayon, Raster Link and WiseMouse.
Checked again against the code on main 968e3b8 (0.0.38) on Dec 17, 2026, ahead
of 0.0.39: every name below matches the game except the wording notes under
"Name check, Dec 17, 2026".

Row titles stay technology names, the way Microprocessors and Graphics Cards
already do. Company and product names inside the history are parody. Model
numbers and the specs below are the real ones. Real people stay real when a
card credits an inventor. Managers stay fictional job titles.

Makers already in the Museum, reused here: Inland Business Machines (the
tabulator company), Chipwright, Raster, Orchard, Calcicom.

## New eras, in ladder order

Material rows stay where they are. These are only the new computing rows.

| Row | Year | Parody | Maps to | Specs to use |
| --- | --- | --- | --- | --- |
| Relay Computers | 1941 | Crossbar Works, model 3 | Zuse Z3, shown working in Berlin on 12 May 1941 | About 2,600 relays, binary floating point, 22-bit words, 64 words of memory, clock about 5 Hz, a multiply in about 3 seconds, program on punched film |
| Relay Computers | 1944 | Inland Automatic Sequencer | IBM ASCC, the Harvard Mark I, presented 7 August 1944 | 51 feet long, about 3,500 relays, 72 numbers of 23 decimal digits, about 3 additions a second, a multiply in about 6 seconds, program on punched tape |
| Mainframes | 1951 | Irwell Electrics, Irwell Mark 1 | Ferranti Mark 1, delivered to Manchester in February 1951 | About 4,050 vacuum tubes, Williams-tube memory, 40-bit words, two 20-bit instructions in a word, a magnetic drum for the rest of the store |
| Minicomputers | 1965 | Maynard Equipment 8 | DEC PDP-8, introduced 22 March 1965 | 12-bit, diode-transistor logic, about the size of a refrigerator, introductory price about $18,500 |
| Minicomputers | 1970 | Maynard Equipment 11 | DEC PDP-11/20, introduced 1970 | 16-bit, one Unibus linking processor, memory and devices, a complete system listed at $10,800 |
| Game Consoles | 1977 | Paddle Arts 2600 | Atari Video Computer System, later called the 2600, on sale 11 September 1977 | MOS 6507 at 1.19 MHz, 128 bytes of RAM, games on cartridges, introductory price $189.95 |
| Game Consoles | 1983 | Kyoto Family Deck | Nintendo Famicom, 15 July 1983 in Japan. The export Home Deck is the NES, New York test 18 October 1985 | Ricochet 2A03 (a 6502 core) at 1.79 MHz, 2 KB of work RAM |
| Game Consoles | 1994 | Silverdisc Station | Sony PlayStation, 3 December 1994 in Japan | MIPS R3000A at 33.8688 MHz, 2 MB of main RAM, 1 MB of video RAM, games on CD |
| Dial-up Web | 1991 | (no company; the lab stays CERN) | First public website, info.cern.ch, 6 August 1991 | One page, served from Tim Berners-Lee's machine at CERN |
| Dial-up Web | 1994 | Mainsail Navigator, and a Stateside 28.8 modem | Netscape Navigator 1.0, December 1994, and a V.34 modem | Pictures and links in the browser. The modem moves 28.8 kbit/s over a phone line |
| Cloud Datacenters | 2006 | Canopy Bucket | Amazon S3, 14 March 2006 | Rented storage, billed by the amount kept and the amount moved, reached over the web |
| Cloud Datacenters | 2006 | Canopy Instances | Amazon EC2, public beta 25 August 2006 | Rented virtual computers, started and stopped by the hour |
| Smartphones | 2007 | Orchard Handset | Original iPhone. Announced 9 January 2007, on sale 29 June 2007 | 412 MHz ARM11, 128 MB of RAM, 3.5-inch 320×480 screen, 4, 8 or 16 GB of flash, 2-megapixel camera. The first model had no 3G |
| AI Accelerators | 2016 | Tensor Foundry T1 | Google TPU, announced May 2016 after use inside Google in 2015 | An inference chip. A 256 by 256 array of 8-bit multiply-accumulators. Not a general processor |

Suggested manager titles, if the row needs one: Relay Clerk, Mainframe
Operator, Minicomputer Technician, Cartridge Librarian, Modem Wrangler,
Datacenter Tech, Handset Lead, Accelerator Keeper.

## Name check, Dec 17, 2026 (main 968e3b8, 0.0.38)

- Game Consoles 1983: "Ricoh 2A03" is now **Ricochet 2A03**, the parody
  decided on Nov 30, 2026. The game text itself (src/lib/history.js) says
  only "A 2A03 chip, built on a 6502 core", with no maker name.
- Game Consoles 1994: this list says "Silverdisc Station"; the game writes
  "Silverdisc's Station". Same name, noted only.
- Relay Computers 1944: this list says "Inland Automatic Sequencer"; the
  game writes "Inland Business Machines' Automatic Sequencer". Same name.
- Cloud Datacenters 2006: "Canopy Bucket" is a list label; the game says
  "Canopy's bucket storage". "Canopy Instances" matches.
- Ledger I (UNIVAC I) is still only a phase 1 note here; it is not in src/.
- "Alder 32" matches the research row; the 2017 and 2019 server chips are
  "Alder Epic 7601/7742", which Andrew kept on Dec 8, 2026.

## Calls made on purpose

- The mainframe row opens on Irwell Mark 1 (Ferranti Mark 1, February 1951),
  the first commercial delivery. Ledger I (UNIVAC I, dedicated 14 June 1951:
  about 6,100 tubes, 1,000 words of 12 characters in mercury delay lines) is
  the next mainframe generation, for phase 1, not this row's opening machine.
- The console row opens on the 1977 Paddle Arts 2600, after Home Computers,
  because the Orchard II shipped on 10 June 1977 and the 2600 on 11 September
  1977. The 1983 and 1994 consoles stay on that same row.
- The Orchard Handset reuses Orchard, already the Apple parody. The name
  iPhone is not used.
- Tensor Foundry is not named Google. The TPU facts stay real.
- Dial-up Web has no parody of CERN. The 1994 half is the browser and the modem.

## Microprocessor generations

Same row as today (`cpu`, c. 1971). One model per generation, on the years
already in the design notes.

| Generation | Year | Parody | Maps to | Specs |
| --- | --- | --- | --- | --- |
| 4-bit calculator chip | 1971 | Chipwright 4004 | Intel 4004, for Calcicom | About 2,300 transistors, 740 kHz, 4-bit. Already on the Chipwright 4004 Museum card |
| 8-bit kit chip | 1974 | Chipwright 8080 | Intel 8080, April 1974 | 8-bit, 2 MHz, NMOS, 40-pin. The chip in the first hobby kits |
| 16-bit | 1978 | Chipwright 8086 | Intel 8086, 8 June 1978 | 16-bit, 5 to 10 MHz, about 29,000 transistors |
| 32-bit | 1985 | Chipwright 386 | Intel 80386, 17 October 1985 | 32-bit, 12 MHz at launch (the first 386 PCs ran 16 MHz), about 275,000 transistors |
| 64-bit | 2003 | Alder 64 | AMD Opteron, April 2003 | First chips to run the 64-bit PC instruction set. 130 nm. The desktop chip followed in September 2003 |
| Dual-core | 2005 | Chipwright Dual | Intel Pentium D, May 2005 | Two cores in one package. First desktop parts at 2.8 GHz. Alder shipped a two-core chip the same month |
| Many-core chiplets | 2017 | Alder 32 | AMD EPYC, 20 June 2017 | Up to 32 cores, four chips on one package, DDR4. The 2019 follow-on split compute chips from a separate I/O chip |

Alder Micro Devices is the new maker for the chips Chipwright did not ship
first.

## Graphics card generations

Same row as today (`gpu`, c. 1999). The 1999 card is the one the row already
uses.

| Generation | Year | Parody | Maps to | Specs |
| --- | --- | --- | --- | --- |
| 2D display card | 1990 | Zeng Labs ET4000AX | Tseng Labs ET4000 | SVGA, ISA bus, up to 1024×768 |
| 3D add-in | 1996 | Threefold Add-in | 3dfx Voodoo Graphics | 3D only, PCI, 4 MB. It sat beside a separate 2D card |
| Geometry on the card | 1999 | Raster 256 | Nvidia GeForce 256, October 1999 | Hardware transform and lighting. Already the Raster 256 Museum card |
| Programmable shaders | 2001 | Raster 3 | Nvidia GeForce 3, February 2001 | Programmable vertex and pixel shaders |
| Unified shaders | 2006 | Raster 8800 | Nvidia GeForce 8800 GTX, November 2006 | Unified shaders, 128 processors, 768 MB, and general computing on the card |
| Tensor cores | 2017 | Raster 100 | Nvidia Tesla V100, May 2017 | Tensor cores for matrix math, 16 GB of stacked memory. A data-center card; consumer cards with tensor cores came in 2018 |
| Ray tracing | 2018 | Raster 2080 | Nvidia GeForce RTX 2080, on sale 20 September 2018 | First consumer cards with hardware ray-tracing cores |

## Not in this list

Home Computer generations, later phone generations, and the mainframe
generations after Irwell Mark 1 are phase 1, after launch. The first of
those mainframe generations is Ledger Rand's Ledger I (UNIVAC I). This file
does not schedule them into the current build.

## Graphics card maker parodies (Zaffre GPUs, Dec 10, 2026)

| Parody | Maps to | Used on |
| --- | --- | --- |
| Zaffre | Sapphire (the board maker; approved by Andrew Nov 30, 2026) | Zaffre 280X Noxic (`v-zaffre280x`), Zaffre 6900 XT Noxic (`v-zaffre6900xt`) |
| Noxic | Sapphire's Toxic edition (approved by Andrew Nov 30, 2026) | Same two cards. Andrew picked "Zaffre 280X Noxic" over "Zaffre 280X Venom" and the older "Toxic" mockup name on Dec 10, 2026 |

Model numbers stay real (280X, 6900 XT). The real maker and edition names
(Sapphire, Toxic) and the real chip brands (Radeon, ATI) never appear in
player-facing text; `tests/unit/parodyNames.test.js` guards this.
