# Zaffre GPUs: sources (Dec 10, 2026)

Two new PC Build Bench graphics cards. Docs only; the part data is in
`src/lib/benchParts.js` (`BENCH_CARDS`). Zaffre = Sapphire and Noxic =
Sapphire's Toxic edition (Andrew, Nov 30, 2026). Andrew picked
"Zaffre 280X Noxic" over "Zaffre 280X Venom" and the older "Toxic" mockup
name on Dec 10, 2026 (docs/game-rules.md still says "Toxin" for this card;
that doc is Claude's lane and was not edited here).

## Zaffre 280X Noxic (`v-zaffre280x`)

Real counterpart: Sapphire R9 280X Toxic Edition, part 11221-01.

| Field | Game value | Real value | Source |
| --- | --- | --- | --- |
| Year / month | 2013 / Oct | Available from 11 Oct 2013; reviews 10-29 Oct 2013 | Sapphire press release (vmodtech, 17 Oct 2013); HEXUS 22 Oct 2013; PC Perspective 29 Oct 2013 |
| GPU | Tahiti (spec text) | Tahiti XTL | TechPowerUp, Hardwareluxx |
| Memory | 3 GB GDDR5, 384-bit | 3 GB GDDR5, 384-bit, 6.4 Gbps effective | HEXUS, LanOC, gpuzoo |
| Clocks | not shown | 1100 MHz base / 1150 MHz boost | Sapphire PR, HEXUS |
| Bus | PCIe 3.0 | PCIe 3.0 x16 | Alza, gpuzoo |
| Power | 250 W | 250 W (typical board power) | gpuzoo, Hardware-Magazin |
| Plug | 8pin | 2 x 8-pin | LanOC, Fudzilla, PC Perspective |
| Length | 308 mm | 308(L) x 113(W) x 41(H) mm, dual-slot (2.2 slot) | Fudzilla, LanOC, Overclockers Club, Alza |
| Cooler | triple fan (spec text) | Tri-X, three fans, backplate | Sapphire PR |
| Two-card | CrossFlame with a bridge (`cf`) | Box includes a CrossFire bridge; bridge connectors on the card | LanOC, Overclockers Club |

Conflicting figures (not used): TechPowerUp lists 301 mm; gpuzoo calls it
triple-slot.

## Zaffre 6900 XT Noxic (`v-zaffre6900xt`)

Real counterpart: Sapphire Radeon RX 6900 XT Toxic Limited Edition.

| Field | Game value | Real value | Source |
| --- | --- | --- | --- |
| Year / month | 2021 / Feb | Announced and shipping 18 Feb 2021 | Sapphire PR (VideoCardz, 18 Feb 2021); KitGuru 18 Feb 2021 |
| GPU | Navi 21 (spec text) | Navi 21 XTX, 5120 stream processors | Sapphire PR, TechPowerUp |
| Memory | 16 GB GDDR6 | 16 GB GDDR6, 256-bit, 16 Gbps | Sapphire PR |
| Clocks | not shown | 2135 MHz game / 2365 MHz boost (default BIOS); Toxic Boost 2660 MHz | Sapphire PR |
| Bus | PCIe 4.0 | PCI-Express 4.0 | Sapphire PR |
| Power | 360 W | Sapphire: <400 W. KitGuru: 350 W quiet / 360 W performance BIOS, 400 W with Toxic Boost. wccftech: 289 W performance | Sapphire PR, KitGuru, wccftech |
| Plug | 8pin | 2 x 8-pin + 1 x 6-pin | Sapphire PR |
| Length | 270 mm | Board 270(L) x 130(W) x 45(H) mm, 2.5 slot; 360 mm radiator separate | Sapphire PR |
| Cooler | 360 mm AIO (spec text) | All-in-one liquid cooler with 360 mm radiator | Sapphire PR |

Flag: the game has no radiator-mount check for graphics cards, so a case
without a 360 mm radiator mount can still take this card.

## Game numbers

- Price: `price(year, 0.35)`, the same formula as every bench graphics card.
  2013 = $33B (same as Alder 290X), 2021 = $1,500T.
- gfx (game scale): Zaffre 280X Noxic 22 (between Alder 7970 21 and Alder
  290X 23; the Toxic is a faster-clocked HD 7970/R9 280X chip). Zaffre
  6900 XT Noxic 34 (just above Alder 6800 XT 33, below Alder 7900 XTX 37).
  These are game values picked against neighbours, not published figures.
- Research: both get auto-generated TECH rows on the GPU tab. Zaffre is a
  new maker line, so the 280X row has no prerequisite (same as Alder 7970,
  card-1080 and Chipwright A770); the 6900 XT row needs the 280X row.

## Sources

- https://www.vmodtech.com/en/news/sapphire-r-series (Sapphire press release, 17 Oct 2013)
- https://hexus.net/tech/reviews/graphics/61413-sapphire-radeon-r9-280x-toxic/
- https://pcper.com/2013/10/amd-radeon-r9-280x-roundup-asus-msi-and-sapphire/3/
- https://fudzilla.com/sapphire-toxic-r9-280x-toxic-previewed-for-nele/
- https://lanoc.org/review/video-cards/sapphire-r9-280x-toxic
- https://www.overclockersclub.com/reviews/sapphire_r9_280x_toxic/2.htm
- https://videocardz.com/press-release/sapphire-announces-radeon-rx-6900-xt-toxic-limited-edition
- http://sapphiretech.com/en/consumer/toxic-radeon-rx-6900-xt-le-16g-gddr6
- https://www.kitguru.net/components/graphic-cards/dominic-moass/sapphire-toxic-rx-6900-xt-limited-edition-review/
- https://wccftech.com/sapphire-radeon-rx-6900-xt-toxic-atomic-big-navi-custom-graphics-card-unveiled/
