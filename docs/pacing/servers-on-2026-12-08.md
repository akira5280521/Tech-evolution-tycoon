# Pace sim: starter-only vs servers on

Generated Dec 8, 2026 on feat/pace-sim-servers-on (from main 56eed68, 0.0.36) with `node scripts/sim/pace.js --compare`. Wall time about 25 min. See the "Pace sim: servers on" section of log.md.

| Profile | Milestone | Starter-only (legacy) | Servers on | Drift |
|---|---|---|---|---|
| Nonstop | First prestige | 6h 1m | 6h 23m | +22m (+6%) |
| Nonstop | Quantum | 3d 4h | 1d 19h | -1d 8h (-43%) |
| Nonstop | First fork | 6d 10h | 4d 10h | -1d 23h (-31%) |
| Nonstop | Stopped | done | done | |
| Casual | First prestige | 1d 11h | 1d 11h | -0s (0%) |
| Casual | Quantum | 9d 20h | 11d 7h | +1d 11h (+15%) |
| Casual | First fork | — | 18d 5h | +18d 5h (0%) |
| Casual | Stopped | cap | done | |

### Nonstop, servers on: era arrivals and 4F machines installed

Counts are exact machines installed (tabulators + servers, installs still running not counted), split tab/room/rack; tier is the hqFill density tier (1, 2, 3 = 3-7, 4 = 8+).

```
Timber Camp (1) @ 0s: arrival 0 (tab 0, room 0, rack 0) tier 0 none; peak 4 (tab 4, room 0, rack 0) tier 3 tab 1931
Paper Mill (105) @ 6m: arrival 4 (tab 4, room 0, rack 0) tier 3 tab 1931; peak 5 (tab 5, room 0, rack 0) tier 3 tab 1931
Jacquard Loom (1804) @ 14m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 6 (tab 6, room 0, rack 0) tier 3 tab 1931
Punch Cards (1890) @ 17m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 6 (tab 6, room 0, rack 0) tier 3 tab 1931
Sand Quarry (1920) @ 19m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 6 (tab 6, room 0, rack 0) tier 3 tab 1931
Copper Seam (1920) @ 27m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 6 (tab 6, room 0, rack 0) tier 3 tab 1931
Glassworks (1920) @ 31m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 6 (tab 6, room 0, rack 0) tier 3 tab 1931
Filament Forge (1920) @ 35m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 6 (tab 6, room 0, rack 0) tier 3 tab 1931
Radio Valves (1920) @ 41m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 6 (tab 6, room 0, rack 0) tier 3 tab 1931
Relay Computers (1941) @ 43m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 6 (tab 6, room 0, rack 0) tier 3 tab 1931
Vacuum Tubes (1946) @ 44m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 6 (tab 6, room 0, rack 0) tier 3 tab 1931
Mainframes (1951) @ 47m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 7 (tab 6, room 1, rack 0) tier 3 room 1951
Germanium Refinery (1948) @ 51m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 8 (tab 6, room 2, rack 0) tier 4 room 1951
Transistors (1954) @ 54m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 10 (tab 6, room 4, rack 0) tier 4 room 1954
Silicon Still (1959) @ 57m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 13 (tab 6, room 7, rack 0) tier 4 room 1959
Wafer Bench (1960) @ 1h 4m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 31 (tab 6, room 25, rack 0) tier 4 room 1959
Integrated Circuits (1965) @ 1h 56m: arrival 23 (tab 6, room 17, rack 0) tier 4 room 1959; peak 31 (tab 6, room 25, rack 0) tier 4 room 1959
Minicomputers (1965) @ 1h 57m: arrival 24 (tab 6, room 18, rack 0) tier 4 room 1959; peak 32 (tab 6, room 26, rack 0) tier 4 room 1959
Microprocessors (1971) @ 2h 1m: arrival 24 (tab 6, room 18, rack 0) tier 4 room 1959; peak 50 (tab 6, room 44, rack 0) tier 4 room 1970
Home Computers (1977) @ 3h 47m: arrival 49 (tab 6, room 43, rack 0) tier 4 room 1967; peak 56 (tab 6, room 50, rack 0) tier 4 room 1967
Game Consoles (1977) @ 4h 37m: arrival 56 (tab 6, room 50, rack 0) tier 4 room 1967; peak 69 (tab 6, room 63, rack 0) tier 4 room 1977
Supercomputers (1982) @ 5h 11m: arrival 60 (tab 6, room 54, rack 0) tier 4 room 1967; peak 78 (tab 6, room 72, rack 0) tier 4 room 1977
Workstations (1985) @ 6h 8m: arrival 68 (tab 6, room 62, rack 0) tier 4 room 1967; peak 80 (tab 6, room 74, rack 0) tier 4 room 1985
Laptops (1988) @ 11h 55m: arrival 71 (tab 6, room 65, rack 0) tier 4 room 1967; peak 80 (tab 6, room 74, rack 0) tier 4 room 1985
Dial-up Web (1991) @ 17h 22m: arrival 71 (tab 6, room 65, rack 0) tier 4 room 1967; peak 80 (tab 6, room 74, rack 0) tier 4 room 1985
Multimedia PCs (1993) @ 17h 32m: arrival 71 (tab 6, room 65, rack 0) tier 4 room 1967; peak 81 (tab 6, room 75, rack 0) tier 4 room 1985
3D Accelerators (1996) @ 17h 53m: arrival 77 (tab 6, room 71, rack 0) tier 4 room 1967; peak 84 (tab 6, room 78, rack 0) tier 4 room 1977
Graphics Cards (1999) @ 23h 57m: arrival 77 (tab 6, room 71, rack 0) tier 4 room 1985; peak 87 (tab 6, room 81, rack 0) tier 4 room 1985
Cloud Datacenters (2006) @ 1d: arrival 77 (tab 6, room 71, rack 0) tier 4 room 1985; peak 91 (tab 6, room 85, rack 0) tier 4 room 1985
Smartphones (2007) @ 1d 7h: arrival 91 (tab 6, room 85, rack 0) tier 4 room 1985; peak 105 (tab 6, room 99, rack 0) tier 4 room 1985
Tablets (2010) @ 1d 12h: arrival 97 (tab 6, room 91, rack 0) tier 4 room 1985; peak 110 (tab 6, room 104, rack 0) tier 4 room 1985
RGB Battlestations (2015) @ 1d 12h: arrival 110 (tab 6, room 104, rack 0) tier 4 room 1985; peak 116 (tab 6, room 110, rack 0) tier 4 room 1985
AI Accelerators (2016) @ 1d 12h: arrival 116 (tab 6, room 110, rack 0) tier 4 room 1985; peak 148 (tab 6, room 142, rack 0) tier 4 room 1985
Quantum Servers (2019) @ 1d 19h: arrival 128 (tab 6, room 122, rack 0) tier 4 room 1985; peak 170 (tab 6, room 164, rack 0) tier 4 rack 1995
VR Headsets (2020) @ 2d 7h: arrival 170 (tab 6, room 164, rack 0) tier 4 rack 1995; peak 280 (tab 6, room 274, rack 0) tier 4 rack 1995
Chatbots (2022) @ 4d 2h: arrival 280 (tab 6, room 274, rack 0) tier 4 rack 1995; peak 285 (tab 6, room 279, rack 0) tier 4 rack 1995
```

First Mark 1 1h 8m; first room machine 1h 8m; first rack —; 3+ machines 3m; 8+ machines 1h 8m; most machines at once 285.

Buys: machine 2092, power 1206, cool 1750, disk 348. Machine projects researched: 42. Final room: 0 (tab 0, room 0, rack 0) tier 0 none.
Wait reasons (bot passes): machines installing 50538; saving for a machine 3553; servers room under construction 1303; no machine adds R&D 2.

| Era | Starter-only | Servers on | Drift |
|---|---|---|---|
| Timber Camp | 0s | 0s | +0s (0%) |
| Paper Mill | 6m | 6m | +0s (0%) |
| Jacquard Loom | 14m | 14m | +0s (0%) |
| Punch Cards | 17m | 17m | +0s (0%) |
| Sand Quarry | 19m | 19m | +0s (0%) |
| Copper Seam | 27m | 27m | +0s (0%) |
| Glassworks | 31m | 31m | +0s (0%) |
| Filament Forge | 35m | 35m | +0s (0%) |
| Radio Valves | 41m | 41m | +0s (0%) |
| Relay Computers | 43m | 43m | +0s (0%) |
| Vacuum Tubes | 44m | 44m | +0s (0%) |
| Mainframes | 47m | 47m | +0s (0%) |
| Germanium Refinery | 52m | 51m | -20s (-1%) |
| Transistors | 55m | 54m | -1m 38s (-3%) |
| Silicon Still | 58m | 57m | -56s (-2%) |
| Wafer Bench | 1h 4m | 1h 4m | -25s (-1%) |
| Integrated Circuits | 1h 59m | 1h 56m | -3m 25s (-3%) |
| Minicomputers | 2h 1m | 1h 57m | -3m 7s (-3%) |
| Microprocessors | 2h 5m | 2h 1m | -3m 30s (-3%) |
| Home Computers | 3h 39m | 3h 47m | +7m 33s (+3%) |
| Game Consoles | 4h 19m | 4h 37m | +18m (+7%) |
| Supercomputers | 4h 54m | 5h 11m | +16m (+6%) |
| Workstations | 5h 44m | 6h 8m | +23m (+7%) |
| Laptops | 11h 11m | 11h 55m | +44m (+7%) |
| Dial-up Web | 16h 32m | 17h 22m | +50m (+5%) |
| Multimedia PCs | 16h 41m | 17h 32m | +50m (+5%) |
| 3D Accelerators | 17h 2m | 17h 53m | +50m (+5%) |
| Graphics Cards | 22h 40m | 23h 57m | +1h 17m (+6%) |
| Cloud Datacenters | 22h 56m | 1d | +1h 18m (+6%) |
| Smartphones | 1d 5h | 1d 7h | +1h 53m (+6%) |
| Tablets | 1d 10h | 1d 12h | +2h 3m (+6%) |
| RGB Battlestations | 1d 10h | 1d 12h | +1h 47m (+5%) |
| AI Accelerators | 1d 14h | 1d 12h | -1h 20m (-4%) |
| Quantum Servers | 3d 4h | 1d 19h | -1d 8h (-43%) |
| VR Headsets | — | 2d 7h | — |
| Chatbots | — | 4d 2h | — |

### Casual, servers on: era arrivals and 4F machines installed

Counts are exact machines installed (tabulators + servers, installs still running not counted), split tab/room/rack; tier is the hqFill density tier (1, 2, 3 = 3-7, 4 = 8+).

```
Timber Camp (1) @ 0s: arrival 0 (tab 0, room 0, rack 0) tier 0 none; peak 4 (tab 4, room 0, rack 0) tier 3 tab 1931
Paper Mill (105) @ 6m: arrival 4 (tab 4, room 0, rack 0) tier 3 tab 1931; peak 5 (tab 5, room 0, rack 0) tier 3 tab 1931
Jacquard Loom (1804) @ 14m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 6 (tab 6, room 0, rack 0) tier 3 tab 1931
Punch Cards (1890) @ 17m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 6 (tab 6, room 0, rack 0) tier 3 tab 1931
Sand Quarry (1920) @ 19m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 6 (tab 6, room 0, rack 0) tier 3 tab 1931
Copper Seam (1920) @ 27m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 6 (tab 6, room 0, rack 0) tier 3 tab 1931
Glassworks (1920) @ 31m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 6 (tab 6, room 0, rack 0) tier 3 tab 1931
Filament Forge (1920) @ 35m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 6 (tab 6, room 0, rack 0) tier 3 tab 1931
Radio Valves (1920) @ 41m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 6 (tab 6, room 0, rack 0) tier 3 tab 1931
Relay Computers (1941) @ 43m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 6 (tab 6, room 0, rack 0) tier 3 tab 1931
Vacuum Tubes (1946) @ 44m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 6 (tab 6, room 0, rack 0) tier 3 tab 1931
Mainframes (1951) @ 8h 46m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 7 (tab 6, room 1, rack 0) tier 3 room 1951
Germanium Refinery (1948) @ 8h 46m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 7 (tab 6, room 1, rack 0) tier 3 room 1951
Transistors (1954) @ 8h 53m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 10 (tab 6, room 4, rack 0) tier 4 room 1954
Silicon Still (1959) @ 8h 53m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 12 (tab 6, room 6, rack 0) tier 4 room 1954
Wafer Bench (1960) @ 8h 57m: arrival 6 (tab 6, room 0, rack 0) tier 3 tab 1931; peak 30 (tab 6, room 24, rack 0) tier 4 room 1959
Integrated Circuits (1965) @ 17h 31m: arrival 24 (tab 6, room 18, rack 0) tier 4 room 1959; peak 30 (tab 6, room 24, rack 0) tier 4 room 1959
Minicomputers (1965) @ 17h 31m: arrival 25 (tab 6, room 19, rack 0) tier 4 room 1959; peak 31 (tab 6, room 25, rack 0) tier 4 room 1959
Microprocessors (1971) @ 17h 36m: arrival 25 (tab 6, room 19, rack 0) tier 4 room 1959; peak 44 (tab 6, room 38, rack 0) tier 4 room 1967
Home Computers (1977) @ 1d 2h: arrival 38 (tab 6, room 32, rack 0) tier 4 room 1967; peak 56 (tab 6, room 50, rack 0) tier 4 room 1967
Game Consoles (1977) @ 1d 2h: arrival 50 (tab 6, room 44, rack 0) tier 4 room 1967; peak 67 (tab 6, room 61, rack 0) tier 4 room 1967
Supercomputers (1982) @ 3d 15h: arrival 61 (tab 6, room 55, rack 0) tier 4 room 1967; peak 75 (tab 6, room 69, rack 0) tier 4 room 1977
Workstations (1985) @ 5d 2h: arrival 68 (tab 6, room 62, rack 0) tier 4 room 1967; peak 77 (tab 6, room 71, rack 0) tier 4 room 1977
Laptops (1988) @ 5d 11h: arrival 74 (tab 6, room 68, rack 0) tier 4 room 1967; peak 78 (tab 6, room 72, rack 0) tier 4 room 1985
Dial-up Web (1991) @ 5d 11h: arrival 74 (tab 6, room 68, rack 0) tier 4 room 1967; peak 78 (tab 6, room 72, rack 0) tier 4 room 1985
Multimedia PCs (1993) @ 5d 11h: arrival 75 (tab 6, room 69, rack 0) tier 4 room 1967; peak 78 (tab 6, room 72, rack 0) tier 4 room 1967
3D Accelerators (1996) @ 5d 11h: arrival 78 (tab 6, room 72, rack 0) tier 4 room 1967; peak 82 (tab 6, room 76, rack 0) tier 4 room 1977
Graphics Cards (1999) @ 5d 11h: arrival 82 (tab 6, room 76, rack 0) tier 4 room 1977; peak 87 (tab 6, room 81, rack 0) tier 4 room 1977
Cloud Datacenters (2006) @ 5d 20h: arrival 87 (tab 6, room 81, rack 0) tier 4 room 1977; peak 88 (tab 6, room 82, rack 0) tier 4 room 1985
Smartphones (2007) @ 7d 7h: arrival 88 (tab 6, room 82, rack 0) tier 4 room 1985; peak 94 (tab 6, room 88, rack 0) tier 4 room 1985
Tablets (2010) @ 8d 9h: arrival 94 (tab 6, room 88, rack 0) tier 4 room 1985; peak 98 (tab 6, room 92, rack 0) tier 4 room 1985
RGB Battlestations (2015) @ 9d 12h: arrival 97 (tab 6, room 91, rack 0) tier 4 room 1985; peak 100 (tab 6, room 94, rack 0) tier 4 room 1985
AI Accelerators (2016) @ 10d 13h: arrival 91 (tab 6, room 85, rack 0) tier 4 room 1985; peak 101 (tab 6, room 95, rack 0) tier 4 room 1985
Quantum Servers (2019) @ 11d 7h: arrival 100 (tab 6, room 94, rack 0) tier 4 room 1985; peak 129 (tab 6, room 123, rack 0) tier 4 room 1985
VR Headsets (2020) @ 13d 12h: arrival 122 (tab 6, room 116, rack 0) tier 4 room 1985; peak 159 (tab 6, room 153, rack 0) tier 4 rack 1995
Chatbots (2022) @ 17d 3h: arrival 159 (tab 6, room 153, rack 0) tier 4 rack 1995; peak 216 (tab 6, room 210, rack 0) tier 4 rack 1995
```

First Mark 1 9h; first room machine 9h; first rack —; 3+ machines 3m; 8+ machines 9h 1m; most machines at once 216.

Buys: machine 1380, power 839, cool 1102, disk 240. Machine projects researched: 42. Final room: 0 (tab 0, room 0, rack 0) tier 0 none.
Wait reasons (bot passes): machines installing 33419; servers room under construction 1286; saving for a machine 748; no machine adds R&D 1.

| Era | Starter-only | Servers on | Drift |
|---|---|---|---|
| Timber Camp | 0s | 0s | +0s (0%) |
| Paper Mill | 6m | 6m | +0s (0%) |
| Jacquard Loom | 14m | 14m | +0s (0%) |
| Punch Cards | 17m | 17m | +0s (0%) |
| Sand Quarry | 19m | 19m | +0s (0%) |
| Copper Seam | 27m | 27m | +0s (0%) |
| Glassworks | 31m | 31m | +0s (0%) |
| Filament Forge | 35m | 35m | +0s (0%) |
| Radio Valves | 41m | 41m | +0s (0%) |
| Relay Computers | 43m | 43m | +0s (0%) |
| Vacuum Tubes | 44m | 44m | +0s (0%) |
| Mainframes | 8h 46m | 8h 46m | +0s (0%) |
| Germanium Refinery | 8h 46m | 8h 46m | +0s (0%) |
| Transistors | 8h 52m | 8h 53m | +47s (0%) |
| Silicon Still | 8h 55m | 8h 53m | -1m 42s (0%) |
| Wafer Bench | 8h 57m | 8h 57m | -25s (0%) |
| Integrated Circuits | 17h 31m | 17h 31m | -5s (0%) |
| Minicomputers | 17h 32m | 17h 31m | -31s (0%) |
| Microprocessors | 17h 36m | 17h 36m | -28s (0%) |
| Home Computers | 1d 2h | 1d 2h | -0s (0%) |
| Game Consoles | 1d 2h | 1d 2h | +4m 55s (0%) |
| Supercomputers | 1d 2h | 3d 15h | +2d 12h (+227%) |
| Workstations | 2d 13h | 5d 2h | +2d 13h (+98%) |
| Laptops | 4d 1h | 5d 11h | +1d 10h (+35%) |
| Dial-up Web | 5d 11h | 5d 11h | -45s (0%) |
| Multimedia PCs | 5d 11h | 5d 11h | -2m 16s (0%) |
| 3D Accelerators | 5d 11h | 5d 11h | -6m 4s (0%) |
| Graphics Cards | 6d 22h | 5d 11h | -1d 10h (-21%) |
| Cloud Datacenters | 6d 22h | 5d 20h | -1d 2h (-16%) |
| Smartphones | 6d 22h | 7d 7h | +8h 25m (+5%) |
| Tablets | 8d 9h | 8d 9h | +30m (0%) |
| RGB Battlestations | 8d 9h | 9d 12h | +1d 2h (+13%) |
| AI Accelerators | 8d 9h | 10d 13h | +2d 4h (+26%) |
| Quantum Servers | 9d 20h | 11d 7h | +1d 11h (+15%) |
| VR Headsets | 12d 18h | 13d 12h | +17h 34m (+6%) |
| Chatbots | — | 17d 3h | — |

