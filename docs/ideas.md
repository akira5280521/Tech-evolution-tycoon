# Ideas

Open ideas first: designs that are worked out but not built yet. Each one
links back to its item in [`roadmap.md`](roadmap.md). What has shipped is
listed under [Built](#built) at the end, with the original design notes kept
for reference. Rules that apply to all of them: parody or
generic names only (no real company or product names), no gambling or
chance-based rewards, and new content stays hidden ("???") until discovered.

## First minutes and UI

**Roadmap:** closed testing (pre-launch) for starter goals, the tab tidy-up
and feedback. The era arrival card ships with chip generations, in closed
testing.

- **Tabs appear when needed:** hide a tab until it has something in it, with
  a one-line "new tab" note when it appears. Dots on tabs when something is
  affordable or finished.
- **Quicker first manager:** check with the pacing sim that a new player
  can hire one within a few minutes.
- **Feedback:** floating "+$" numbers on manual payouts (capped so they
  don't flood), short vibration on buy through the device's haptics,
  hold-to-preview on Buy.
- **Settings:** number style; reduced motion (turns off scanlines, ticker
  scrolling and flashes); high-contrast theme; colors checked for common
  colorblindness.

## Sound and music

**Roadmap:** item 3 (a look and sound for each era), then item 11 once the
Workbench has a sound card. Separate volume sliders and pause-in-background
are closed-test work, not part of item 3.
All music and sounds original;
early styles can be generated in code (Web Audio), so no recordings needed.

| Sound card on the Workbench | Around | Music style |
|---|---|---|
| None: PC speaker | 1981 | Single-voice beeps |
| Early FM music card | late 1980s | Buzzy FM synth |
| Wavetable card | mid-1990s | Sampled instruments, MIDI style |
| CD audio | mid-1990s | Full recorded tracks |
| Onboard sound | 2000s on | Modern mix |

- The same few tunes are arranged in each style, so the upgrade is easy to
  hear. Before the Workbench ships, the style follows the furthest era.
- Hardware sounds play when that part is in use: floppy on save, drive seek
  on load, modem on network events, CRT on boot, fan hum by overclock
  level, era keyboard clacks on taps.
- Music and effects volume sliders in More; pause when the app is in the
  background; respect the phone's silent mode.

## Mid game

**Roadmap:** closed testing for the prestige guide, investor milestones and
early-era contracts (history events, step 1). Later contracts are in item 2.
Focus era is item 4. The prestige guide, investor milestones and contracts
are built (see [Built](#built)); best times per era (Run records) are not yet.
The mid game runs from the first prestige (about 3 hours) to the first
timeline fork (about 4 days nonstop, 11 days casual). No chance anywhere.

### Mega-projects in order

Put them in historical order with goals that match: Transcontinental Cable
(1860s telegraph) first and cheapest, then mainframe-era projects, ARPANET
(1969), the moon program (1969), Homebrew Computer Club (1975), Y2K (1999),
LAN parties (2000s), Orbital Array last. Rewards stay the same.

### Focus era

- Before a run's first purchase, pick one era (or none) to get x3 for that
  run. Shown on the row with a small badge. Can't change mid-run.
- Gives runs different shapes: rush the early chain, or boost a late era
  for a faster climb.

### Run records

- Best time to reach each era moves off the Runs tab onto the stats page in
  closed testing. Beating a record pays a few tokens (once per era per fork,
  so it can't be farmed).

## Chip generations

**Roadmap:** closed testing. **Built** for the Microprocessors and Graphics
Cards rows (`src/lib/generations.js`); other rows are in
[More row generations](#more-row-generations).

### Idea

Add generations inside the Microprocessors and Graphics Cards eras instead of
new eras on the main ladder. As a row passes owned-count milestones, it
evolves to the next generation of the technology: the row's name, picture and
tagline change, it pays a small bonus, and a Museum history card unlocks. The
technology visibly evolves on screen, which is the point of the game.

### Why generations, not new eras

- **Saves stay simple.** Generations live inside an existing row, so no new
  rows or save changes are needed. (Saves store rows by era id since v5, so
  new rows are possible too, but each one shifts pacing.)
- **Pacing barely moves.** The ladder is already tuned; new rows would mean
  re-tuning all of it.
- **It reuses what exists:** milestones, the Museum and the "???" hiding rule.

### Generations

Generic names with real dates:

| Microprocessors | Year | Graphics Cards | Year |
|---|---|---|---|
| 4-bit calculator chip | 1971 | 2D display card | ~1990 |
| 8-bit home chip | 1974 | 3D accelerator add-in | 1996 |
| 16-bit | 1978 | Geometry handled on the card (first "GPU") | 1999 |
| 32-bit | 1985 | Programmable shaders | 2001 |
| 64-bit | 2003 | Unified shaders and GPU computing | 2006 |
| Dual and multi-core | 2005 | AI tensor cores | 2017 |
| Many-core chiplets | 2017+ | Ray-tracing cores | 2018 |

Check each date against a source before shipping, as with the history cards.

### How it works

- Each generation unlocks at an owned count on the existing milestone steps,
  for example 1, 25, 50, 100, 200, 300 and 400 owned.
- On unlock: the row's name, picture and tagline switch to the new
  generation; a toast says what changed; the generation's history card goes
  into the Museum.
- Generations the player hasn't reached show as "???" in the Museum and in
  any list of generations, like other locked content.
- A generation reached once stays unlocked after prestige for the Museum and
  badges. The row itself shows the generation for its current owned count, so
  it evolves again each run.

### Data

A table per era in `src/lib/`, in the style of `HISTORY_CARDS`:

```js
export const GENERATIONS = {
  cpu: [
    { id: "cpu-4bit", need: 1, name: "4-bit Calculator Chips", year: "1971",
      icon: "/icons/gen/cpu-4bit.png", tagline: "...", card: { title: "...", text: "..." } },
    // ...
  ],
  gpu: [ /* ... */ ],
};
```

`state.generationsSeen` (saved, kept through prestige) records which ones the
player has reached, for the Museum and the "???" rule.

### Balance

- Keep each generation mostly cosmetic and historical: about +5% to that
  era's revenue, so the game doesn't speed up noticeably.
- Re-run the pacing simulation before shipping. The first fork should stay
  around 5-7 days of nonstop play.

### Art

About 14 new pixel icons, one per generation, in the existing style. Until
they exist, the row keeps its current icon and only the name and tagline
change.

### Later

The same system covers more rows: see [More row generations](#more-row-generations).

## Tab layout

**Roadmap:** closed testing (Research lab projects, then the rest of the tab
tidy-up), paired with the tutorial.

Each tab answers one question. Research became its own main tab in 0.0.19
(in Badges' old place) and Badges moved into More, so the table below is
updated to match. Today More mixes settings, help, Badges and the token
Market.

| Tab | Answers | Contents |
|---|---|---|
| Game | What am I building? | Era rows (chip generations show on their rows) |
| Boost | How do I earn more? | Upgrades · Workbench (later) |
| Research | What do I spend data on? | Specialties, lab projects (main tab since 0.0.19) |
| Board | What do I spend? | Investors, forks, Market (moved from More) |
| Runs | What goals can I chase? | Challenges, mega-projects |
| More | Settings, help and collection | Orientation, updates, save backup, account, reset, how-to, daily briefing, Badges · Museum (generation history cards go here) |

- Add switchers instead of tabs: the six tabs already fill two rows on a
  phone. Boost gets Upgrades · Workbench later; Badges gets Badges ·
  Museum, which also shortens a very long page.
- **Uses for spare data** (in the Research view; closed testing, with more
  uses in item 19). Data's only use today is
  specialties (80 each, one slot plus one per fork, three at most), and it
  keeps arriving from eras, mastery, dilemmas and research samples. Once
  the slots are full it piles up. Add lab projects that spend it, all fixed
  and shown up front, no chance:
  - **Rush install:** spend data to finish the current upgrade install now.
  - **Lab sprint:** a short income boost (for example +10% for 10 minutes)
    for a fixed amount of data; one at a time, inside the soft income
    ceiling.
  - **Patent filing:** trade data for era tokens at a fixed rate, with a
    daily cap so it can't replace the token Market.
  - Later the Workbench can take data for installs, as already planned.
  - When every slot is full, dilemma choices that pay data say what the
    data can still buy, so the choice isn't a dead pick.
  - Re-run the pacing sim with the boost and token rate.
- Remember the last switcher choice per tab (localStorage, as a convenience).
- Update the How to Play text and any "go to More" hints.
- Re-run the layout test (every screen, 26 sizes, text 85-200%) after.

## Parts catalog

**Roadmap:** item 6 (parts catalog step 1: the core build).

### Rules

- **Names are parody or fictional.** No real company, brand or product
  names, including defunct companies: their names may still be owned by
  whoever bought them. Parody names must be clearly original, not
  near-copies (get a trademark check before shipping if unsure).
- **Dates and specs are real.** Years, socket and bus types, clock speeds,
  core counts. The Museum can tell the real story in general terms.
- **Compatibility is real.** A part fits only where it fit in real life.
- **Standard names** (ISA, PCI, AGP, PCI Express, "Socket 7") are industry
  standards rather than company brands, but include them in the same
  trademark check, or use in-game labels like "Socket Type 7" and
  "Graphics Port".

### Processors by socket or slot

Real history the catalog follows (check each before shipping):

| Years | Socket or slot | Who made chips for it |
|---|---|---|
| 1993-1994 | The leader's first fifth-generation sockets | the market leader |
| 1995-1999 | Socket 7 family (later "Super Socket 7", 1998) | the leader, its main rival, and smaller makers including a third-party chip designer that later became part of a chipset maker, and a short-lived low-cost newcomer |
| 1997-1999 | Leader's cartridge slot | leader only |
| 1999-2000 | Rival's cartridge slot (different shape) | rival only |
| 1999-2000s | Leader's return to a socket | the leader, plus the chipset maker's processors from that third-party line |
| 2000-2000s | Rival's own socket | rival only |
| 2004 | Pins move from the chip to the motherboard | leader |

In game: Socket 7 is the fun one, where chips from four parody makers all
fit the same board. The two cartridge slots look alike but don't
interchange. Each era of sockets has a matching Motherboard part.

### Graphics cards by bus

| Years | Bus |
|---|---|
| 1980s | ISA |
| 1992-1994 | Local bus for faster 2D cards |
| 1993-1990s | PCI |
| 1997-2000s | AGP, a dedicated graphics slot |
| 2004 on | PCI Express |

Extra real detail: the first popular 3D add-in cards (1996) did 3D only and
needed a separate 2D card connected by a pass-through cable. On the
Workbench that could take a second graphics slot until combined 2D and 3D
cards arrive (1997).

### How it plays

- **Motherboard slot** sets the socket and bus. A new board opens new
  sockets and buses, and may make old parts incompatible, which is the real
  reason people rebuilt PCs.
- **Install screen** lists only parts that fit the current board and
  greys out the rest with the reason ("needs a Socket 7 board").
- **Parody makers** each have a short line of parts with fictional model
  names, real dates and real-style specs. Defunct makers' lines stop in the
  year the real company left that market, with a Museum card explaining why
  in general terms.
- **Period builds** (see PC workbench) get richer: a "1998 Socket 7 build"
  with an underdog chip could be its own achievement.

### Power supply

- Every part has a power draw in watts, using real-style figures for its
  period, and the Power Supply slot has a wattage. Rough real curve (check
  before shipping): the first PCs of the early 1980s had supplies of about
  65-130 W, and 1990s PCs about 200-250 W, when a processor drew 10-30 W; mid-2000s processors drew over 100 W alone; modern
  high-end graphics cards draw 300-450 W and 750-1000 W supplies are common.
- A part that would push the total draw past the supply's wattage won't
  install, and the install screen says why ("needs 550 W, your supply gives
  300 W"). Better than a build that silently stops working.
- Power supplies upgrade through generations: more wattage, then better
  efficiency, shown with a generic "efficiency rating" (the well-known
  certification labels are trademarks).
- **Power plugs change with the board**, so an old supply can't feed a newer
  board until it's replaced. From memory, check before shipping:

  | Plug | Around | Real detail for the game |
  |---|---|---|
  | Two 6-pin board plugs side by side | 1981 (early PCs), through AT boards | Easy to swap by mistake; the rule was "black wires together in the middle" |
  | Single 20-pin board plug | 1995 (ATX) | One keyed plug, and the PC can switch itself off |
  | Extra 4-pin 12 V processor plug | 2000 | Processors started needing more power |
  | 24-pin board plug | 2003-04 | The plug still used today |
  | 4-pin drive power plug | 1980s on | Hard drives and optical drives; later fans |
  | Small 4-pin floppy plug | mid-1980s on | 3.5-inch floppy drives |
  | SATA power plug | 2003 | Flat plug next to the SATA data cable |
  | 6-pin, then 8-pin graphics card plug | mid-2000s | Graphics cards outgrew what the slot could give |
  | 16-pin high-power graphics plug | 2022 | For the biggest modern cards |

  In game: the board's plug type and the supply's plugs must match, the same
  way sockets do; the PC picture shows the right plugs; and a Museum card
  can tell the "black wires together" story.

### Overclocking

- Levels: Stock, Mild, Strong, Extreme. Each adds a small amount to the
  build bonus; about 5-15% at Extreme, kept inside the soft income ceiling.
- Each level raises power draw and heat. The top level allowed is the lower
  of two limits:
  - **Power headroom:** spare watts above what the build draws.
  - **Cooling tier:** heatsink, fan, tower cooler, liquid.
- Fixed and visible: the screen shows what each level gives and needs. No
  random crashes or failure chances (no gambling).
- On the PC picture, fans spin faster and the lighting glows hotter at
  higher levels.
- Re-run the pacing simulation once it's built.

### Motherboard

The motherboard decides what else fits:

| Form factor | Year | Effect in game |
|---|---|---|
| AT | 1984 | Big board, desktop or tower case |
| ATX | 1995 | The long-running standard; more slots |
| micro-ATX | 1997 | Fewer expansion slots, smaller cases |
| mini-ITX | 2001 | One expansion slot, compact cases |

Each board also has a socket or slot, a memory type and slot count, drive
connectors and a graphics bus. Changing the board is the main upgrade step,
and can make older parts stop fitting.

### Memory

| Type | Around |
|---|---|
| 30-pin SIMM | 1980s |
| 72-pin SIMM | early 1990s |
| DIMM (SDRAM) | late 1990s |
| DDR | 2000 |
| DDR2 | 2003 |
| DDR3 | 2007 |
| DDR4 | 2014 |
| DDR5 | 2020 |

Fits only the board's memory type. Before DDR, matched sets were a
requirement, not a bonus: 30-pin SIMMs went in sets of four on many boards
and 72-pin SIMMs in pairs on fifth-generation boards, so a lone stick
won't install there. Dual-channel memory arrived in the early 2000s; from
then on a matched pair gives a small bonus.

### Storage and cables

From the very first disks, with real capacities to show how far storage came:

| What | Around | Real detail for the game |
|---|---|---|
| Room-sized disk unit | 1956 | The first commercial hard disk: dozens of 24-inch platters in a cabinet the size of two refrigerators, holding about 3.75 MB |
| Removable disk packs | 1960s-70s | Stacks of platters swapped by hand |
| Sealed "Winchester" drive | 1973 | The sealed design all later hard drives follow |
| 8-inch floppy | 1971 | Read-only at first |
| 5.25-inch floppy | 1976 | |
| First 5.25-inch hard drive | 1980 | 5 MB, two ribbon cables per drive (a wide control cable and a narrow data cable) |
| PC hard drives of 10-20 MB | early 1980s | A 10 MB drive was a big selling point |
| 3.5-inch floppy | early-mid 1980s | |
| Faster drive interface on two cables | 1983 | |
| Wide ribbon interface used by workstations and servers | 1980s (standard 1986) | Several devices on one cable, each with an ID |
| IDE: controller on the drive, one 40-pin ribbon | late 1980s (standard 1994) | Two drives per cable, set as "master" and "slave" with a jumper |
| 80-wire IDE ribbon | late 1990s | Same plug, more wires for faster transfers |
| SATA: thin cable, one drive each | 2003 | |
| SSD | late 2000s for home PCs | No moving parts |
| M.2 / NVMe stick | mid-2010s | Plugs straight into the board, no cable |

In game: each drive needs a matching connector on the board, cables show on
the PC picture (fat ribbons in the beige era, thin SATA later, none for
M.2), and IDE's two-drives-per-cable rule is a small, real puzzle. The
earliest units are Museum and period-build pieces rather than parts that fit
a PC. Interface names like the early drive standards should be generic or
parody in-game if they were tied to a company.

### Bench Score and parts bin

- **Bench Score** (generic name) for the whole build. Performance parts raise
  it; the weakest part and power or cooling limits hold it back; colors and
  period builds add collection points. The income bonus comes from score
  bands, kept small.
- **Parts bin:** every part collected stays in the bin to swap back in.
  Parts that don't fit the current board are greyed out with the reason.

## Expansion slots

**Roadmap:** item 8 (parts catalog step 2).

- **Modem card:** for the dial-up years (1980s bulletin boards to the
  1990s web). 300 baud up to 56k in 1998; fades with broadband.
- **Network card:** offices in the 1980s, then home LAN parties from the
  late 1990s; built into boards from the early 2000s.
- **Sound card:** essential from the late 1980s; optional once sound was
  built into boards around 2000. Mostly for period builds and the score.
- **Second graphics card:** running two cards together first appeared in
  1998, really helped in the mid-2000s to 2010s, then faded. In game it only pays off with parts from
  those periods, with a Museum card explaining why. The way cards were linked
  changed, and the game follows it (from memory, check before shipping; the
  real feature and company names are trademarks, so use generic or parody
  names like "Link Mode" and a parody red and green card maker):

  | How cards linked | Around | Real detail for the game |
  |---|---|---|
  | Two 3D add-in cards joined by a short ribbon inside the case | 1998 | Each card drew every other line of the screen |
  | Green maker: rigid bridge across the top of both cards | 2004 | Needs a board with two matching graphics slots |
  | Red maker: "master" card plus an external cable on the back plugs | 2005 | Needed a special master edition of the card |
  | Red maker: internal ribbon bridges | 2006-07 | Red maker was bought by a processor company in 2006 |
  | Up to 3-4 cards linked | 2007-08 | Big power and cooling needs; a period showpiece |
  | Red maker: no bridge, cards talk through the board | 2013 | Just two cards in the right slots |
  | Green maker: faster bridge | 2018 | Last generation of the idea |
  | Linking fades out | about 2020-21 | Single big cards win; bonus stops in later eras |

  In game: the link type must match the cards and board (bridge, cable or
  none), both cards must be the same maker and usually the same model, and
  the PSU and cooling must cover both. The PC picture shows the bridge or
  cable.
- Slot count comes from the motherboard's form factor.

## Colors and collecting

**Roadmap:** item 12 (parts catalog step 3).

- Period color schemes as cosmetic variants of parts: green circuit boards
  in the '90s, red or blue gaming boards in the 2000s, black in the 2010s,
  colored memory heat spreaders, then RGB lighting.
- **Case lighting** follows the real order (from memory, check before
  shipping):

  | Lighting | Around | How you pick colors in game |
  |---|---|---|
  | None: beige box, maybe a power and drive light | 1980s-90s | No choice |
  | Window side panel (cut by hand at first) | late 1990s-early 2000s | Unlocks lighting |
  | Cold cathode tubes | early-mid 2000s | One fixed color per tube (blue, red, green, UV...); add more tubes for more colors; UV tubes make UV-reactive cables and parts glow |
  | Single-color LED fans and strips | mid-late 2000s | One color per fan or strip |
  | RGB, one color for the whole strip at a time | mid-2010s | Any color, set for the whole strip |
  | Addressable RGB, every LED its own color | late 2010s on | Free color picker, rainbow and wave effects |

  Each lighting part takes a slot (tube, fan or strip) and needs the case
  window and spare power plugs, so it ties into the case and supply. The PC
  picture glows in the chosen colors.
- Cosmetic only: they add collection points to the Bench Score and Museum
  entries, not earnings.
- Made by recoloring the same sprite, so they cost little art.

## More row generations

**Roadmap:** item 1.

The [chip generations](#chip-generations) system applied to more rows, with
the same rules (owned-count milestones, small bonus, a history card each):

- **Home Computers:** 8-bit home micro (1977), office PC (1981), graphical
  desktop with a mouse (1984), laptop (late 1980s-1990s).
- **RGB Battlestations** (era c. 2015): glass-panel RGB tower (mid-2010s),
  custom liquid-cooling loop (late 2010s), compact small-form-factor build
  (2020s). The LAN-party tower is older than this era, so it is a history
  event instead.

This also covers several of the history theme's "fill the gaps" eras
without adding rows or a save migration.

## Hardware history events

**Roadmap:** closed testing (step 1, the early eras) and item 2 (the rest).
The event system (eras each event fits, one-time events once a game) shipped
in 0.0.19. The system is listed under [Built](#built); the
events below are the designs, check `src/lib/storyEvents.js` and
`src/lib/history.js` for which are in the game.

Short timed events in the style of the Dot-com Bubble, each tied to one era
and shown with a countdown. All effects are fixed and shown up front; no
chance involved.

| Event | Real history | Effect while it runs |
|---|---|---|
| Memory price spike | DRAM prices rose sharply in 2017-2018 | Home Computers pay x2, cost x1.5 |
| Hard-drive shortage | 2011 floods hit drive factories | Storage-related era pays x2, buying paused or pricier |
| Floppies to CDs | software moved to CD-ROM in the 1990s | A one-time choice: switch now for a boost, or later for free |
| LAN parties | late 1990s-2000s gatherings with linked PCs | Network card or linked builds pay more |
| Y2K | the 1999-2000 date bug | Older boards need a fixed-cost patch; patched builds get a bonus |
| Bad capacitors | faulty board capacitors around 2000-2007 | A fixed "recall": swap affected boards for a part credit, plus a Museum card |

Notes: one event at a time, never during challenges, never while the app is
closed. Re-run the pacing sim if the multipliers change.

## Period build challenges

**Roadmap:** item 13.

- A challenge names a year and a goal: "Build a 1996 gaming PC", "A 2004
  LAN-party rig", "A 1983 office PC". Only parts released by that year
  count, and the Workbench greys out the rest with the reason.
- Goal is a Bench Score (or a list of must-haves, such as a sound card for
  1990s gaming). Rewards are fixed: a badge, a Museum card about that year's
  typical PC, and tokens.
- Runs inside the existing challenge system; one at a time.

## Monitors and cooling

**Roadmap:** monitors in item 7, cooling in item 6. From memory, check before shipping.

| Monitor | Around | In game |
|---|---|---|
| Green or amber text screen | late 1970s-80s | Text only |
| Color CRT, 640x480 | 1987 | The standard color screen for years |
| Bigger CRTs, 800x600 to 1600x1200 | 1990s | Heavy; the desk sags |
| Flat LCD | early-mid 2000s | Takes over from CRTs |
| Widescreen, 1080p | late 2000s | |
| High refresh (120-144 Hz+), 1440p, 4K | 2010s | Rewards strong graphics cards |
| OLED | 2020s | |

The monitor caps how much the graphics card adds, so a top card on an old
screen is a real bottleneck.

| Cooling | Around | In game |
|---|---|---|
| Bare heatsink, no fan | 1980s-early 1990s | Stock only |
| Heatsink with a small fan | mid 1990s | Mild overclock |
| Big tower coolers with heat pipes | 2000s | Strong |
| Homemade water cooling kits | 2000s | Strong, more power and slot space |
| Ready-made liquid coolers | 2010s | Extreme |
| Oil-filled "fish tank" PC | 2000s hobby | Museum piece and period build only |

## Optical drives

**Roadmap:** item 10.

- CD-ROM drives in the early 1990s, then the speed race from 1x to about
  52x by the early 2000s; CD burners in the late 1990s; DVD drives in the
  late 1990s-2000s; Blu-ray in the late 2000s; then drives disappear from
  cases in the 2010s.
- Uses the IDE cable (sharing it with a hard drive as master and slave),
  later SATA.
- Ties into the "Floppies to CDs" event.

## Jumper puzzle

**Roadmap:** item 9.

- Before plug-and-play (around 1995), cards and drives were set by hand
  with jumpers and DIP switches, and two cards wanting the same setting
  would clash.
- In game: installing a pre-1995 card can open a short puzzle (pick
  settings so no two cards clash). There is always a right answer, nothing
  random, and a "set it for me" button for a small fee in tokens.
- Once the timeline reaches plug-and-play, the puzzle stops appearing and a
  Museum card explains why.

## Boot screens

**Roadmap:** item 11.

- When the Workbench PC powers on: an era start-up screen for a second or
  two. Memory counting up and a beep in the 1980s-90s, a parody OS logo
  later, a quick logo on modern builds.
- Skippable, and off by default after the first time (setting in More).
- Text and logos are all made up; no real OS or BIOS maker names.

## Desk scene

**Roadmap:** item 18.

- A desk around the Workbench PC with keyboard, mouse, modem and speakers.
- Keyboards: loud clicky early boards, cheap rubber-dome boards in the
  1990s-2000s, the mechanical comeback in the 2010s. Mice: ball mice, then
  optical around 1999, then gaming mice. Modems: 300 baud up to 56k in 1998,
  then broadband.
- Mostly cosmetic and collection points. The modem on the desk is the
  external kind; internal modem cards are in [Expansion slots](#expansion-slots).

## Vintage parts

**Roadmap:** item 17 (with Museum completion).

- A retired part becomes "vintage" a fixed number of game years after its
  period ends. Vintage parts in the bin add collection points and can be put
  in a display shelf in the Museum.
- Fixed rule shown up front; no random values or trading prices.

## Parts as materials

**Roadmap:** item 21.

### Idea

Later eras use up parts made by earlier rows: Home Computers consume chips,
memory and drives, Graphics Cards consume chips, and so on. The current
supply chain (sand, copper, silicon, wafers) never limits anything after the
opening, as the pacing and layout tests showed; this would make older rows
matter for the whole game.

### Risks

- The biggest balance change of the hardware ideas: a starved input stops a
  late era, which can feel bad in an idle game. Use a soft limit (slower, not
  stopped) like the current supply factor.
- Offline earnings must drain inputs over time, as the 0.0.8 offline fix
  already does for raw materials.
- Needs the full pacing test, including casual and offline players, before
  shipping.

## Sized material costs

**Not on the roadmap yet.** Saved from the era materials discussion
(November 2026), to go with the per-era bill of materials.

### Idea

Bigger machines cost more to open, the way a datacenter really is far more
metal than a phone. Each era's material cost gets a size multiplier:

| Size | Multiplier | Eras |
|---|---|---|
| Room-sized machines | x1.5 | Mainframes, Supercomputers, Cloud Datacenters, Quantum Servers, AI Superclusters |
| Office and desk machines | x1.0 | ICs, Minicomputers, Microprocessors, Workstations, Multimedia PCs, 3D Accelerators, Graphics Cards, AI Accelerators, Chatbots, Dial-up Web |
| Home and handheld | x0.75 | Home Computers, Game Consoles, Laptops, Smartphones, Tablets, VR Headsets, RGB Battlestations |

So Supercomputers asks for noticeably more than Home Computers just before
it, and Smartphones is a dip after Cloud Datacenters.

### Balance

A small bump, not a pacing change: scale the whole table so the total
materials over a game stay about the same as without the multiplier. Run
the pacing sim before and after.

### Later

The same idea could size the RIGS part costs, which today go by part type
(chips, glass, metal): a server rack would cost more metal than a graphics
card.

## Long term

**Roadmap:** items 14-24 (phase 4). Same rules: parody names, real dates, no
chance.

- **HQ picture:** steps unlock at fixed lifetime-earnings marks and survive
  prestige. Each step is one wide sprite; small details (a sign, a parking
  lot, a satellite dish) appear with milestones.
- **Rivals:** two or three made-up companies, each with a fixed schedule
  shown up front ("reaches Microprocessors at 2h 00m of run time"). Beat it
  for a bonus and a card about the kind of company it parodies. Schedules
  get tighter on later runs. Never random, never a penalty for losing.
- **Museum completion:** the Museum becomes a timeline wall with one shelf
  per era; filling a shelf pays tokens and a permanent small bonus.
- **Third prestige layer:** earned from singularity resets; buys permanent
  unlocks rather than bigger multipliers, so pacing stays sane. Needs full
  pacing tests.
- **Software track:** a second set of rows (machine code, early languages,
  operating systems, games, the web, apps). Hardware rows speed up software
  and the other way round. Biggest content item; plan it as its own world.
- **Free-build mode:** after the last era, a sandbox Workbench with every
  collected part and lighting, any period, for screenshots and collection.

## From GD-10 T5 (noted, not built)

- **Tiny buy progress bars (item 63, Spare):** a thin bar under each BUY
  button that fills toward the next affordable buy, so the player can see how
  close it is without reading numbers.
- **HQ R&D card queue-slot dot:** a small dot on the HQ R&D card when a
  research queue slot is free, so an empty slot is easy to spot.
- **Second "why am I stuck" line for the lightbulb:** when the main hint is
  waiting on time (earn, materials), add a second line with the next useful
  thing to do meanwhile.
- **Single-row bottom bar on narrow phones:** fold the bottom navigation
  into one row (icons only, labels on long-press) below about 360 px wide.
- **Free-roam first-person HQ view:** walk through the HQ rooms in first
  person, in the same 32-bit pixel style, modeled on real machine rooms.
- **No-railing variant of the room base art:** an alternative room base
  without the railing. The current railing art is to be left alone until
  this is decided.
- **Room tier upgrades with a renovating bar:** T5 item 62 asked for a stage
  bar on room upgrades, but rooms have no tier upgrade yet. If one is added,
  give it the same staged bar (Clearing the floor → Framing → Wiring →
  Fitting out) as the first room build.
- **Real-model room sprites for machines drawn as a grey rack (Dec 4, 2026):** 35 machine-room and rack computers (IBM 701/650/704/1401, PDP-1, CDC 6600/7600, IBM 3081/3090, z16, Earth Simulator, Fugaku, DL380, R710 and others) have no room picture yet. They stand in as one generic grey rack, marked PLACEHOLDER ART in src/lib/rooms/placeholderRacks.js. Wanted: a real-model sprite for each, then drop it from the placeholder list.
- **Bench room: whole computers with no case:** iMac, Power Mac and similar machines have no case part, so the bench desk shows nothing for them. Wanted: a flat front sprite for each.

## Built

Shipped features, newest last where known. The design notes they came from
are kept below the list.

- **Company name:** asked at the start, editable in More (`src/lib/company.js`).
- **Starter goals** (`src/lib/goals.js`).
- **Era arrival card** (`src/lib/arrivals.js`).
- **First prestige screen and prestige guide:** gain shown on the button, lit
  once a prestige would double investors.
- **Investor milestones:** the fixed ladder, kept through forks.
- **Historical contracts:** seven, in history's order: census, code-breaking,
  ballistics, then (HQ slice 2, #205) airline reservations, office PCs for a
  bank, Y2K patching and a render farm, which also take older materials from
  the warehouse when handed in. Moon program guidance is still an idea.
- **Hardware history events:** the event system (0.0.19).
- **Stats page** (`src/lib/statsText.js`). Best times per era (Run records)
  are still open.
- **Anniversaries** (`src/lib/anniversaries.js`).
- **PC workbench and Rigs:** the 3F bench and the Rigs garage (0.0.30).
- **Chip generations** for Microprocessors and Graphics Cards.
- **0.0.36 batch (Dec 6-7, 2026):** HQ floor directory, 5F to B2, and the
  next-expansion card (#203); smoother Android ticks with 1 s sliding bars
  (#204); B2 warehouse, 1F refinery, 4F disk storage and the 5F contract desk
  (#205); end-of-shift briefings and one-row BOOST tabs (#207); soft era caps,
  Design B: full away pay, earnings past the next era's gate held until it is
  opened (#208).

### Design notes for built features

#### First minutes

- **Company name:** asked once at the start, editable in More. Length limit
  and a simple word filter; it is only stored on the device. Used in ticker
  headlines and the later HQ picture.
- **Starter goals:** 3-5 fixed goals shown in a small card above the rows
  until done; each pays a small fixed amount, the last one a token. Teaches
  tap, buy, manager, next era.
- **First prestige screen:** "You keep: ... You lose: ... You gain: N
  investors (+X% income)". Shown before the first prestige only, then
  available from a help link.
- **Era arrival card:** year, era name, one history line and a sting; tap to
  close; skipped during fast offline catch-up.

#### Mid game

##### Prestige guide

- The prestige button shows the gain now: investors you'd get, and the
  income multiplier before and after.
- It lights up (and the NEXT hint mentions it) once the prestige would at
  least double your investors, a common idle-game rule of thumb. Before
  that it says how far off that point is.

##### Investor milestones

A fixed ladder, shown in full with locked rungs as "???" until the one
before is reached. Example rungs to tune with the pacing sim:

| Investors | Unlock |
|---|---|
| 10 | Start each run with 25 Sand Quarries |
| 50 | Material-row managers stay hired through prestige |
| 250 | Offline cap 36 hours |
| 1,000 | Auto-buy for upgrades (toggle) |
| 5,000 | Offline cap 48 hours |
| 10,000 | Start runs at Integrated Circuits with one of each earlier row |

- Unlocks are kept for good once reached, so a fork resetting investors
  doesn't take them away.
- This replaces the earlier "investor upgrade shop" idea: unlocks are
  earned, not bought, so investors keep their single job (income).

##### Historical contracts

- Each era has one or two contracts in a fixed order, offered when the era
  is reached: a kind of customer, an order, a deadline, a reward (cash
  minutes or tokens). Generic names like "census office", "moon program"
  or "bank"; parody names where a real company would be needed.
- One contract at a time; it waits until accepted, so it never runs while
  the player is away. Fail or skip: nothing lost, it comes back later.
- Examples: census tabulation (1890), wartime ballistics tables (1940s),
  airline reservations (1960s), moon program guidance (1960s), office PCs
  for a bank (1980s), Y2K patching (1999), a render farm (2000s).

#### Long term

- **Stats page** (closed testing): lifetime earnings, prestige count, best time
  to each era (as a simple chart, with a small token reward for beating it;
  these records move here from the Runs tab), parts and cards collected, play
  time.
- **Anniversaries:** a fixed list of real dates checked against sources
  (for example the first microprocessor in November 1971, the first PC in
  August 1981, the first web page in 1991). The event lasts a day or two;
  missed rewards come back next year, so nothing is lost for good.

#### PC workbench

**Roadmap:** item 5.

##### Idea

A Workbench view on the Boost tab (see [Tab layout](#tab-layout)) where the player assembles a PC from parts. Each part
slot upgrades through generations, and a complete build gives an empire-wide
revenue bonus that grows as the parts get better. It's the most "PC" feature
in the game and a long-term goal across runs.

##### Slots and generations

The simple version that ships first (item 5). The [parts catalog](#parts-catalog)
(item 6 on) replaces these tiers with real parts, adds the Motherboard,
Power Supply and Case slots, and replaces the build bonus below with the
Bench Score. Generic names with real dates (check each against a source
before shipping):

| Slot | Generations |
|---|---|
| Processor | follows the Microprocessors generations |
| Graphics | follows the Graphics Cards generations |
| Memory | magnetic core memory (1950s), DRAM chips (1970), DDR modules (2000) |
| Storage | magnetic tape (1951), floppy disk (1971), hard drive in a PC (1980s), CD-ROM (mid-1980s), solid-state drive (2000s) |
| Display | CRT monitor, flat LCD panel (2000s), OLED (2010s) |
| Cooling | heatsink, fan, liquid cooling |

##### How it works

- A slot's next generation unlocks when the player reaches the matching era
  or generation, then costs tokens or data to install. Cash would reset on
  prestige; tokens and data don't, which fits a long-term goal.
- The build bonus is the product of the slot levels, kept inside the
  existing soft income ceiling (for example up to +25% at a full top-tier
  build).
- The build survives prestige and forks.
- Locked generations show as "???" like other locked content.
- The screen shows the build as a pixel-art PC that changes as parts are
  added, a good spot for the new art.

##### How it grows as hardware is added

- **Slots open with the eras.** The Processor slot appears with
  Microprocessors, Graphics with Graphics Cards, and Memory, Storage,
  Display and Cooling with Home Computers. Slots for eras not discovered yet
  show as "???".
- **Part tiers come from generations.** Reaching a generation on an era row
  makes that part installable: hitting the 64-bit generation on
  Microprocessors unlocks the 64-bit processor part. Memory, Storage,
  Display and Cooling tiers come from the Home Computers and RGB
  Battlestations generations (more row generations).
- **Install, don't buy.** Installing a part costs tokens or data, which
  survive prestige, so the build is a long-term project across runs.
- **Bottleneck rule.** As with a real PC, the build is held back by its
  weakest part: the bonus grows with the average tier but can't go more than
  two tiers above the weakest slot. That nudges balanced upgrades and
  teaches a real idea.
- **Period builds.** A small extra bonus when every part is from the same
  decade (a "1984 build", a "2006 build"), with a Museum entry for each one
  completed. Fits the history theme and rewards collecting.
- **Events plug in.** Hardware history events can affect it: the memory
  price spike doubles Memory install costs for a while, and the floppies to
  CDs switch unlocks the CD drive part.
- **Later, parts as materials.** If parts as materials ships, parts could be
  assembled from items made by the era rows instead of bought with tokens.

##### Notes

- Needs new saved state (`state.workbench`), kept in `snapshotMeta`.
- Re-run the pacing simulation: the first fork should stay around 5-7 days
  of nonstop play.
- Art: the full sprite list, with years and priorities, is in
  [`docs/art/pc-build-sprites.md`](art/pc-build-sprites.md) (45 for a first
  Workbench, 141 in all).
- **Rigs (HQ button):** a garage of custom PCs built at the PC Build Bench.
  Each saved build shows its parts and stats so you can browse or show it
  off. Andrew's idea, Nov 24, 2026; shipped in 0.0.30.
