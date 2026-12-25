// How to Play guides for research and each facility. Locked entries stay
// shown locked (a padlock and what opens them) until that plant has unlocked
// this career.
import { facilityEverUnlocked } from "./facilities.js";
import { HUB_LABEL } from "./hub.js";
import { spaceOpen } from "./world.js";

export const HOWTO_GUIDES = [
  {
    id: "howto-nav",
    title: "FINDING YOUR WAY",
    always: true,
    lines: [
      "The bottom bar has five buttons: FACTORY, R&D LAB, HQ HUB, UPGRADES and MORE; the one you are on is lit gold. Under it, a line shows what you earn per hour while the app is closed and your next goal. At the top of every screen, the gear opens MORE > SETTINGS and the red alert button counts what is ready (research done, upgrades you can buy, new parts, rooms short of something) and takes you to the first one. Under that, the stats bar shows your cash and income, your era and the month, and your R&D points (or MOON ROCKS once Space is open, with R&D points under them). Tap the lightbulb beside the gear for one line on what to do next on the screen you are on.",
      "HQ is your company building, floor by floor: tap a room to go there. BACK, or the HQ HUB button in the bottom bar, returns you to HQ, and the floor buttons at the top of a floor's screen (not on MORE > SETTINGS or HOW TO PLAY) jump to any other floor. BACK on HQ returns to the screen you opened it from. R&D LAB has QUEUE, TECH, SPECIALTY and LAB tabs. UPGRADES has NOW, UPGRADES (with the Foreman), BONUSES and PRESTIGE. MORE has SETTINGS, HOW TO PLAY and PROGRESS, and PROGRESS has RUNS, BADGES, MUSEUM and STATS. A red dot on a button or tab means something there is ready; a room with a padlock is still locked and says what opens it.",
      "A business's first opening in a run (hiring, stocking, grand opening) and a new era (retooling) each show a bar with what is happening. Later eras take longer, up to a few minutes. Ordinary buys are instant. Numbers are short (1.20B). Press and hold cash, income or an amount to see the exact figure. In MORE > SETTINGS you can turn on a tick or a buzz for every tap, pick one of three text sizes, and switch on colorblind colors. Settings come in groups: GAME, SOUND, NOTIFICATIONS, DISPLAY, SAVE (export and import a save code) and ABOUT.",
      "Only PRESTIGE and selling materials ask you to tap twice; everything else happens on one tap. Time away pays for up to 24 hours at first: investor milestones and the AWAY SHIFTS projects in R&D LAB > LAB PROJECTS (bought with R&D points) make it longer.",
      "The LOBBY picture on HQ's ground floor (between 1F and B1) follows the decade your company has reached (everything before the 1940s shares one Art Deco lobby). Tap it to look up at the ceiling and the sign; tapping a floor does the same as you head in. The directory lists 5F EXECUTIVE SUITE, 4F MACHINE ROOM, 3F WORKBENCH, 2F R&D LAB, 1F MATERIALS, B1 ARCHIVES and B2 WAREHOUSE. With Reduce motion or ROOM ANIMATIONS off in SETTINGS, the lobby stays put and a floor opens at once.",
      "Through the year the HQ rooms dress up for the holidays: New Year's bunting and party hats, Valentine's hearts, St. Patrick's shamrocks and green top hats, and in December twinkling string lights, stockings and Santa hats on the cats. MORE > SETTINGS > DISPLAY > HOLIDAY DECORATIONS picks AUTO (each holiday on its own dates), ON (Christmas all year) or OFF. In July the HQ Lobby, B1 ARCHIVES, 5F EXECUTIVE SUITE, 2F R&D LAB and 3F WORKBENCH hang red, white and blue bunting and the cats wear patriotic hats (a straw hat on the cat lying on the bench); AUTO shows them Jul 1 to Jul 31, and they stay hidden whenever the Christmas decorations are showing. In October the HQ Lobby, B1 ARCHIVES, 5F EXECUTIVE SUITE, 2F R&D LAB and 3F WORKBENCH get Halloween pumpkins, candles and witch hats on the cats, and in November autumn leaf garlands, gourds, pie and pilgrim hats (AUTO: Halloween Oct 1 to Oct 31, Thanksgiving Nov 1 to Nov 30); December also brings string lights and Santa hats to 5F and 3F.",
      "If a screen breaks, a crash screen says your last save is safe and offers COPY CRASH REPORT, RELOAD, TRY AGAIN and HOME (or GO BACK). The last 5 crashes are kept on your device only and never sent anywhere. After a crash, MORE > SETTINGS > ABOUT shows CRASH REPORTS under FEEDBACK, with COPY LATEST and CLEAR.",
    ],
  },
  {
    id: "howto-starter",
    title: "RESEARCH MACHINES AND TECH",
    always: true,
    lines: [
      `Open ${HUB_LABEL} in the bottom bar and tap RESEARCH SERVERS. Buy the Inland 601 Multiplying Punch: it is cheap, and it starts making R&D points at once.`,
      "R&D LAB > TECH lists real inventions. Use the search box to filter by name or model. Spend R&D points to research one at a time; the timer keeps going while the app is closed. \"Requires 1985\" means your company hasn't reached that year yet. Finished research is kept when you prestige. A project or part from a year your company hasn't reached shows as a dark shape with a thin rim of light, its year, ??? and Requires YEAR, never its name or picture.",
      "Once you have a queue slot, ADD TO QUEUE puts a project behind the one that is running. A queued row counts down to when it will start, or says why it is waiting (points, materials, or a project it needs first).",
    ],
  },
  {
    id: "howto-servers",
    title: "RESEARCH SERVERS",
    facilityId: "servers",
    unlocks: "Mainframes",
    lines: [
      "Mainframes open the rest of the machine room. Research a computer in R&D LAB > TECH, and its power and cooling under POWER and COOLING, then buy them here. Each computer needs 1 to 5 units of power and of cooling, as its card says: a motor-generator or room air conditioner gives 1 unit, a UPS 3, a computer-room air unit 3, a standby generator 6 and a coolant unit 5. The Chippewa machines need their cooling researched first: Freon before the Chippewa 1, Fluorinert before the Chippewa 2, and the chilled-water loop before the Y-MP.",
      "Big things take a while and keep going while the app is closed. A new HQ room is built first, a few minutes at most. A new computer is delivered, installed and configured before it comes online: a couple of minutes for an early mainframe, up to an hour for the biggest supercomputers. Several can install at once, and nothing skips the wait. A repeat of something you did in an earlier run takes about half as long. The FIELD ENGINEERS perk in UPGRADES > UPGRADES (R&D points) halves install times.",
      "Tape drives and disks also need their TECH project before you can buy them. Machines make far more R&D points than the punch-card starter.",
      "The STORAGE ROOM tab above the room picture shows the tapes and disks you own, drawn as the real drives and media: tape drives with their reels, the 350 disk cabinet, disk packs, cartridges and hard drives. The room changes with your era (reels and packs, mainframe disks, open systems, then network and flash). Cabinets stand on the floor, the newest three of them, and small media and drives sit on the shelves, the newest six. Each kind shows once with xN for how many you own, and a +N tag counts the kinds that don't fit. The MACHINE ROOM tab shows the computers, power and cooling.",
      "The rooms move a little: rack, switch, drive and Cray lights blink, the storage tape reels and disks spin, disk-pack heads seek from track to track, coolant pulses through the hoses of liquid-cooled machines, and power supply fans turn. It all holds still when your phone has Reduce motion turned on, or Room animations is off in Settings.",
      "ROOM STATUS, under the room, has a bar each for compute, storage, heat and power (and network once you have racks). The bar is what the room makes or has (compute running, disk space, cooling, power supplied) and the white marker is what it needs, so the marker moves as you add machines. Power and heat are the real machines' kilowatts: every watt a computer draws comes out as heat, and each coolant cools only its own machines. So while one coolant is short (chilled water, say), the HEAT bar shows just that coolant's cooling against just its machines' heat, the same two numbers as the red box; once every coolant is covered it shows them all together. A bar that stops short of its marker turns red, with a box saying what to add, or that you already own the most you can. When the box names a part (a disk, a power or cooling unit, a network switch), tap it to jump to that part in the shop below. When a bigger part is the better buy but not researched yet (the Glacier Works CHx650 coolant unit, worth five chilled-water loops, once loops get dear), the box says which TECH project to research and tapping it opens TECH. A part's card in the shop says what one more adds; when the room is many parts short, it says it is the gain of one more and about how many more the room needs, never that there is nothing left to buy. A computer that has no big room picture of its own stands in the back row of the room as its own smaller picture.",
      "After the first mainframes come the PDP-10, NonStop, MicroVAX, AS/400 and zSeries for the machine room, the supercomputers from the CM-2 to Fugaku, and rack servers from a Beowulf of PCs to the PowerEdge R710. Generators, smart UPSes, hot-aisle, free-air and direct liquid cooling keep them running.",
      "Each machine card has spec bars from the real computer it is modeled on: SPEED, MEMORY, STORAGE, POWER and HEAT. They use a log scale so a 1951 machine and a 2021 one fit on the same bar. Its heat is its power draw and adds to the room's HEAT bar.",
      "The SERVER UPGRADES tab holds memory, CPU and accelerator upgrades: core planes and the 2361 for the machine room, then RDIMMs, FB-DIMMs, Zeon, Optimon and Epic chips, Raster compute cards and later Instinct and Cerebral accelerators for the racks. Each lifts every machine of its kind (room or rack) by the percent it shows. One of each kind per room or rack row; a newer one replaces the old.",
    ],
  },
  {
    id: "howto-bench",
    title: "PC BUILD BENCH",
    facilityId: "bench",
    unlocks: "Home Computers",
    lines: [
      "The bench builds one PC at a time from parts that fit: a board, a CPU for that board's socket, memory for its slots, and a power supply. Every PC has one: a whole computer's own supply shows greyed on the POWER tab as INCLUDED WITH THIS BOARD; other boards need one that matches their form (XT, AT, ATX).",
      "The bench tells you if a part doesn't fit. The finished PC makes R&D points. TECH runs one project at a time.",
      "Each tab lists every part your year has reached, oldest to newest and then cheapest, so the 1970s parts sit at the top. A part that fits the PC you are building carries a FITS CURRENT BUILD badge. A part that won't fit says DOESN'T FIT, or the socket it needs, instead of a price.",
      "ROOM STATUS under the bench shows the PC's speed, memory, CPU heat against the cooler, and power against the supply. A red bar says what to add. The room picture shows the case you built the PC with.",
      "The case you built has working parts: a fan that spins where you can see one, and a disk light that flickers. A CRT monitor has a faint scan line that rolls down its glass. The desk lamp flickers softly, and a little dust drifts in the window light. Reduce motion on your phone, or Room animations off in Settings, holds it all still.",
      "The first computers (Altair, Orchard II, Model I, Inland PC) came whole: their case and supply show greyed as INCLUDED WITH THIS BOARD. They still take the cards, displays, drives and modems they really could. The Inland PC has no video of its own and needs a display card; the others play on a TV until you add a display.",
      "A tab with nothing for your year yet says COMING SOON. A part that adds nothing says why.",
      "Home computers from 1975 to 1989 are boards too: the PET, Atomari 800, Commodious 64, Orchard IIe, Macintosh, Amiga and more, each with the CPU it really used (6510, 68000, 8086, 386SX). Tape decks fit only the computers that took them: a Datasette only a Commodious, the 410 only an Atomari.",
      "The Orchard II takes its own cards (Language Card, SoftCard, Mockingboard, Micromodem II); the Altair takes S-100 cards; the Model I its Expansion Interface, which it needs before it can take a floppy drive. A MIDI synthesizer needs a MIDI card first.",
      "More whole computers run to 1998: the Sunclare ZX80 and Spectrum, Broadcast Micro B, Commodious 128, Amiga 500 and 1200, Orchard IIGS, Mac Plus and Mac II, PS/2 Model 50, Archimedes and the iMac. The 1541 disk drive and the VICModem need a Commodious; the 810 drive needs an Atomari's SIO port; a USB key needs a USB port, from 1998 on.",
      "Memory runs from 1972's 2102 and 2107 chips through the 4 Kbit TMS4030, 4096 and 4027 to 16 and 64 Kbit banks. The Altair and IMSANE take S-100 memory cards (the 88-4MCD and 88-16MCS); the Orchard II's Language Card adds its last 16 KB.",
      "The Amiga 1200 takes a 68020, 68030 or 68040 on a trapdoor card. The Mac II's NuBus slots take the Orchard Macintosh II Video Card, EtherTalk NB Card, Audiomedia audio card and QuickSCSI card; the PS/2 Model 50's Micro Channel slots take the Inland 8514/A, Token-Ring Network Adapter/A, Micro Channel SCSI Adapter and Creativox Blare MCV. Both boards still use their own video when no card is fitted.",
      "Three 68k workstations come whole too: the Amiga 2000 (a 68000), the Amiga 4000 and the Sequel Cube (each a 68040 of its own). The Amiga 4000 fills four 72-pin SIMM slots, the Cube sixteen 30-pin ones; their own card slots have no cards in the game yet.",
      "A socket can span boards and years: Socket 370 takes the 300A and the P-III 1000 on the single-socket 815E and Pro133A boards; LGA1200 (2020) takes the 10900K and 11900K, but a B460 board runs only the 10900K. The 790FX AM3 board (April 2009) runs the Alder X4 955 from the same month, before the six-core X6 1100T (2010). A standalone motherboard's ? box names its chipset with the real chipset code; whole computers and a few early boards with no named chipset don't show one.",
      "Memory costs what its year costs, and a little more when it is faster or bigger than the first stick of its kind: at most a quarter more, and never under 85%. Chip banks and a computer's own memory keep the plain year price.",
    ],
  },
  {
    id: "howto-mine",
    title: "BITBARK MINE",
    facilityId: "mine",
    unlocks: "Tablets, once you research the Artix 5870 and then the GPU miner",
    lines: [
      "Graphics cards in the mine mint Bitbark, a game coin that cannot be traded or taken out of the game. It adds a little extra income.",
      "The plant opens in 2010 with Tablets, but only after you research the Artix 5870 in R&D LAB > TECH, then the GPU miner. Milk crates come with the plant and hold 4 cards. There is no starter card: buy an Artix 5870 mining card, then enough power and cooling. Later cards (the Artix 5970, Alder 6990, Alder 7970, then the Raster 1080 and after) each need their own TECH project first.",
      "Buy a card, then enough power and cooling. The plant runs slower if either can't keep up: ROOM STATUS under the room shows hash, power, heat and memory. Each bar is what the room makes or has; the white marker is what it needs. A bar that stops short of its marker turns red and says what to add; tap it to jump to that part. The mining board takes two 2 GB DDR3 sticks until your first DDR4 stick, which wants 16 GB.",
      "Research bigger frames in R&D LAB > TECH and buy them here: a 6-card T-slot frame (2014), then the 8-card Rosewon't R2030002-0118 and the 12-card Alphawarm Mining Rig 12 (both 2018). The Gridbay SYS-4027GR-TR (2013) is a 4U server that holds 8 cards: not bigger, just earlier. Capacity is the slots on every frame you own. The room shows at most two frames; a +N chip counts cards that do not fit in the picture. Cards fill oldest type first, left to right, bottom tray first, then the second frame.",
      "While the mine runs, cards with an open-air cooler show their fan blades sweeping past the tail vents, closed-tail cards breathe at the exhaust, and the wall fan spins if the room has one. Reduce motion, or Room animations off in Settings, holds them still.",
      "Tap a rack to open its card. It shows that rack's hash rate, power draw and efficiency, the cards face-out with their fans spinning, and the mine's heat and power bars (those two are shared by every rack). CLOSE puts the card away.",
      "Parts are lost when you prestige. Finished research is kept, so the plant reopens in a new run once you reach Tablets again.",
    ],
  },
  {
    id: "howto-cluster",
    title: "TRAINING CLUSTER",
    facilityId: "cluster",
    unlocks: "AI Accelerators",
    lines: [
      "The cluster trains a model and bills the studio. A bigger model needs more memory.",
      "Buy graphics cards, memory, power and cooling. ROOM STATUS under the room shows compute, power, heat, memory and the card network; a red bar says what to add, including RAM for the next model size; tap it to jump to that part. Parts are lost when you prestige.",
    ],
  },
  {
    id: "howto-ladder",
    title: "MILESTONES AND NEW ERAS",
    always: true,
    lines: [
      "Each new era opens with a full-screen card: the era's picture, its year and one line of history. Tap anywhere to carry on.",
      "After your first prestige, MORE > PROGRESS > RUNS has a MILESTONE LADDER: rungs on the way to your first timeline fork, like 100 investors, reaching Microprocessors or finishing a mega-project. Each rung pays era tokens once.",
    ],
  },
  {
    id: "howto-space",
    title: "SPACE AGE",
    always: true,
    hiddenUntil: "space",
    lines: [
      "Your first timeline fork opens a second world. EARTH | SPACE at the top of every screen switches between them. The stats bar says SPACE CASH while you are there.",
      "Space has its own cash, earnings, businesses and upgrades, starting with one Sounding Rocket. Investors, forks, tokens, badges, specialties, R&D and your rooms are shared. Space has no materials, no TECH rows and no opening timers.",
      "A Space row opens when you own one of the row before it; until then it shows only its year, ??? and a dark shape.",
      "While you are in Space, Earth waits: its plants, materials, events and goals pause, and R&D, research, the lab and boosts keep running. Going back to a world pays its managers for the time it was left, at half speed, up to your away cap, the same as coming back to the app. The parked side of EARTH | SPACE shows what it has waiting (+$X waiting; Earth's is an estimate, so ~+$X waiting), and switching to it shows a toast with what it paid (EARTH: +$X or SPACE: +$X). Back on Earth, a dilemma, bubble or windfall that came due while you were in Space waits 60 seconds before it can happen.",
      "A prestige or a fork starts both worlds over, Space back at one Sounding Rocket. Investors come from your Earth run only.",
      "MOON ROCKS come from Space's earnings as they grow, on the same curve as investors, and stay yours through prestiges and forks. Spend them in UPGRADES > BONUSES on three permanent Earth boosts: Earth income, faster Earth cycles and cheaper TECH research. Money can't buy them.",
    ],
  },
  {
    id: "howto-museum",
    title: "HARDWARE MUSEUM",
    always: true,
    lines: [
      "The Hardware Museum is in MORE > PROGRESS > MUSEUM. It shows every piece of hardware in the game, room by room and decade by decade.",
      "The B1 ARCHIVES picture in HQ is a signal: when an exhibit you have not opened or a new history card is waiting, a reader and an archivist come in to look at it. Opening B1 (PROGRESS) marks it all seen, so they go back out until something new turns up. That is how it should work, not a missing person.",
      "Tap an exhibit to read about it. Dark ones are still to find. Use the search box to filter by name or model; locked pieces stay hidden as ??? and will not match. Finish a room for its badge.",
      "Some pieces are only exhibits: the keyboards and mice, three workstations in MOTHERBOARDS (the SPARCstation 1, Indigo2 and Indy), and three 1970s power supplies in POWER SUPPLIES (the Altair 8800 linear supply, the Orchard II switching supply and the Model I supply brick) that used to be POWER research. If an old save paid to research them, that R&D is given back once when the save loads. They go on display when your year reaches theirs. A piece whose picture isn't drawn yet shows a placeholder.",
    ],
  },
];

// A guide that must not exist yet: the SPACE AGE guide stays out of the list
// entirely (not padlocked) until the first fork, so nothing about Space shows
// before then (timeline rule, Andrew Dec 20, 2026).
export function guideShown(state, guide) {
  if (guide?.hiddenUntil === "space") return spaceOpen(state);
  return !!guide;
}

export function guideLocked(state, guide) {
  if (!guide || guide.always || !guide.facilityId) return false;
  return !facilityEverUnlocked(state, guide.facilityId);
}
