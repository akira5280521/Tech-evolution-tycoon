// The Space Age: the second world, open from the first fork (Andrew, Dec 18-20,
// 2026; docs/space-age-plan.md). A separate ladder with its own cash, lifetime,
// businesses and upgrades, played from the EARTH | SPACE switch on the Game
// screen; investors, forks, tokens, badges and R&D are shared (lib/world.js).
// The numbers copy the Vacuum Tubes -> Quantum ladder one to one, because that
// ladder is already tuned and simulated; the theme and names are new.
// Raw materials (sand, paper, glass and the rest) are Earth-only, so these rows
// have no `uses`, no TECH generations and no opening or retooling timers.
// Moon Rocks (Stage 4) are still to come.

export const SPACE_UNLOCK = { singularities: 1 };

export const SPACE_BUSINESSES = [
  {
    id: "rockets",
    name: "Sounding Rockets",
    era: "c. 1957",
    tagline: "Light the fuse, count to ten, and sell the altitude data.",
    icon: "/icons/space/rockets.png",
    baseCost: 4,
    revenue: 3,
    cycleMs: 1800,
    coef: 1.071,
    managerName: "Launch Pad Chief",
    managerCost: 1000,
  },
  {
    id: "satellites",
    name: "Satellites",
    era: "c. 1962",
    tagline: "A beeping metal ball in orbit. Every pass rents out bandwidth.",
    icon: "/icons/space/satellites.png",
    baseCost: 2160,
    revenue: 60,
    cycleMs: 3000,
    coef: 1.14,
    managerName: "Orbit Planner",
    managerCost: 540000,
  },
  {
    id: "landers",
    name: "Moon Landers",
    era: "c. 1969",
    tagline: "One small step, one large invoice.",
    icon: "/icons/space/landers.png",
    baseCost: 25920,
    revenue: 945,
    cycleMs: 6000,
    coef: 1.14,
    managerName: "Flight Director",
    managerCost: 3600000,
  },
  {
    id: "shuttles",
    name: "Space Shuttles",
    era: "c. 1981",
    tagline: "Fly it up, glide it home, bill the next payload.",
    icon: "/icons/space/shuttles.png",
    baseCost: 311040,
    revenue: 13230,
    cycleMs: 12000,
    coef: 1.14,
    managerName: "Mission Commander",
    managerCost: 18000000,
  },
  {
    id: "stations",
    name: "Space Stations",
    era: "c. 1998",
    tagline: "A lab the size of a football field, leased by the hour.",
    icon: "/icons/space/stations.png",
    baseCost: 3732480,
    revenue: 277830,
    cycleMs: 24000,
    coef: 1.12,
    managerName: "Station Quartermaster",
    managerCost: 43200000,
  },
  {
    id: "boosters",
    name: "Reusable Boosters",
    era: "c. 2015",
    tagline: "The rocket lands itself. The profit margin takes off.",
    icon: "/icons/space/boosters.png",
    baseCost: 44789760,
    revenue: 5834430,
    cycleMs: 48000,
    coef: 1.11,
    managerName: "Recovery Captain",
    managerCost: 432000000,
  },
  {
    id: "orbitaldc",
    name: "Orbital Data Centers",
    era: "c. 2030",
    tagline: "Free cooling, endless sun, zero neighbours complaining about fans.",
    icon: "/icons/space/orbitaldc.png",
    baseCost: 537477120,
    revenue: 122523030,
    cycleMs: 96000,
    coef: 1.1,
    managerName: "Uplink Engineer",
    managerCost: 3996000000,
  },
  {
    id: "asteroids",
    name: "Asteroid Miners",
    era: "c. 2045",
    tagline: "One rock holds more platinum than every mine on Earth.",
    icon: "/icons/space/asteroids.png",
    baseCost: 6449725440,
    revenue: 2572983630,
    cycleMs: 192000,
    coef: 1.09,
    managerName: "Prospector General",
    managerCost: 19999999980,
  },
  {
    id: "dyson",
    name: "Dyson Swarm",
    era: "c. 2090",
    tagline: "Wrap the sun in solar panels. Send the bill to the galaxy.",
    icon: "/icons/space/dyson.png",
    baseCost: 77396705280,
    revenue: 54032656230,
    cycleMs: 384000,
    coef: 1.08,
    managerName: "Stellar Architect",
    managerCost: 360000000000,
  },
];

// Space runs as its own sequence (Andrew, Dec 20, 2026): a row opens once you
// own one of the row before it. Until then the next row shows only its year,
// "???" and a silhouette (LockedRow), never its name, picture or numbers.
export function spaceRowOpen(biz, index) {
  if (index <= 0) return true;
  const rows = Array.isArray(biz) ? biz : [];
  return (rows[index]?.owned || 0) > 0 || (rows[index - 1]?.owned || 0) >= 1;
}

// The first Space row that isn't open yet, or -1 when all are.
export function spaceNextLocked(biz) {
  for (let i = 1; i < SPACE_BUSINESSES.length; i++) if (!spaceRowOpen(biz, i)) return i;
  return -1;
}

export function spaceIndexOf(id) {
  return SPACE_BUSINESSES.findIndex((b) => b.id === id);
}
