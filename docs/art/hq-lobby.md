# HQ lobby pictures

Ten 360x240 hand-drawn pixel lobbies, one per decade, in `public/rooms/hq/lobby/lobby-<decade>.png`.
Logic: `src/lib/hqLobby.js` (decade by the newest era reached, by its real year in `src/lib/eraYear.js`) and
`src/components/game/HqLobby.jsx` (rest = rows 40-239, tap = rows 0-239, +20%, pinned to the floor).

The 1970s lobby is the one Andrew approved on Dec 5, 2026 (`lobby_1970s_b1.png`, unchanged). The others were drawn to match
it with the 5:42-5:44 PM MT art standard (dithered 4-6 step ramps, tinted outlines, one pixel grid, front-3/4 props).
Everything before the 1940s (Timber Camp ... Radio Valves) shares the 1930s lobby. The company sign says FERRITE LABS in
every lobby (Andrew kept the placeholder); the directory lists 5F Exec, 4F Machines, 3F Workbench, 2F R&D Lab, 1F Materials, B1 Archives, B2 Warehouse (repainted Dec 6, 2026 with
`scripts/art/lobby_directory.py`, which rewrites only the board; it was 4F Boardroom, 3F RD Lab, 2F Hardware, G Shop Floor, B1 Archives).
The elevator indicators show G and 3; the orange boardroom cat sits on the desk in every era.

| Lobby | Style | Real-item references (Wikimedia Commons and public-domain photos) |
| --- | --- | --- |
| 1930s | Art Deco | Guardian Building (Detroit) elevator doors and lobby, Asheville City Hall and Pennsylvania State Capitol dial indicators, candlestick telephone, Underwood No.5 |
| 1940s | Streamline Moderne | LA Union Station ticket lobby, Western Electric 302, Philco portable radio 46-350, Ficus elastica plates |
| 1950s | Mid-century | Lever House, Western Electric Princess, Model 500 telephone, a Bell System ad |
| 1960s | International style | IBM Selectric II, Touch-Tone telephones, 375 Park Ave lobby, Princess phone |
| 1970s | Walnut and bronze (approved) | Highsmith office lobby, Sears Tower elevator lobby, LA City Hall elevator lobby (see the mockup notes) |
| 1980s | Neon and glass block | Curved glass-brick wall, Taipei lift lobby, IBM PC 5150 and 5151, Macintosh 128K, Trimline telephone, Sears Tower atrium |
| 1990s | Beige office | SCO office lobby (Watford 1996), Compaq Deskpro EP, Dell Dimension XPS D266, Rolodex |
| 2000s | Steel, glass and LCD | iMac G5, Cisco 7960, an elevator LED indicator, a museum lobby, Apple Cinema Display |
| 2010s | Loft and LED | iMac 27-inch, an iPad kiosk, Ficus lyrata photos, industrial steel-framed glass doors |
| 2020s | Dark glass and AI | Meta Quest 2, MacBook Air M1, bird-of-paradise images, Sears Tower lobby |

Sources and licences for each reference photo are kept with the mockups (`/workspace/mockups/hq-lobby-2026-12-05/eras/ref/index*.json`).
