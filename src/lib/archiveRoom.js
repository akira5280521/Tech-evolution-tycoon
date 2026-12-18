// B1 Archives & Museum room (owner, Dec 18, 2026): what the archive picture
// shows. Display only: it reads the history cards (state.museum) and the
// Museum's exhibits (exhibitStatus) and never changes the game.
//
//   share     history cards found + exhibits found, out of all of both:
//             the archive boxes step at 25/50/75% (lib/hqFill.js, 3% hold)
//   decades   a display-case lamp per decade (1930s-2020s), lit once that
//             decade's history cards AND Museum exhibits are all found
//   waiting   something new to look at: a found exhibit not yet opened in
//             the Museum (its NEW mark), or a history card earned since the
//             Progress page was last opened (prefs.archiveSeen, a count)
import { ERA_YEAR } from "./eraYear.js";
import { HISTORY_CARDS } from "./history.js";
import { generationCards } from "./generations.js";
import { allExhibits, decadeOf, exhibitStatus } from "./museum.js";

export const ARCHIVE_DECADES = [1930, 1940, 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020];

let cardsCache = null;
function allCards() {
  if (!cardsCache) cardsCache = [...HISTORY_CARDS, ...generationCards()];
  return cardsCache;
}

let exhibitsCache = null;
function exhibits() {
  if (!exhibitsCache) exhibitsCache = allExhibits();
  return exhibitsCache;
}

// The lamp a year belongs to. Everything before the 1940s shares the 1930s
// lamp, as it shares the 1930s lobby (the loom, punch cards, materials).
export function archiveDecade(year) {
  const d = decadeOf(Number(year) || 0);
  return Math.min(ARCHIVE_DECADES[ARCHIVE_DECADES.length - 1], Math.max(ARCHIVE_DECADES[0], d));
}

// The decade a history card belongs to: its era's real year.
export function cardDecade(card) {
  return archiveDecade(ERA_YEAR[card.era] || 0);
}

function foundCards(state) {
  return new Set(Array.isArray(state?.museum) ? state.museum : []);
}

// Everything the room needs, worked out once per call.
export function archiveSummary(state) {
  const have = foundCards(state);
  const cards = allCards();
  const items = exhibits();
  const perDecade = new Map(ARCHIVE_DECADES.map((d) => [d, { total: 0, found: 0 }]));
  let found = 0;
  for (const c of cards) {
    const got = have.has(c.id);
    if (got) found += 1;
    const d = perDecade.get(cardDecade(c));
    if (d) {
      d.total += 1;
      if (got) d.found += 1;
    }
  }
  const foundIds = [];
  for (const it of items) {
    const got = exhibitStatus(state, it) !== "locked";
    if (got) {
      found += 1;
      foundIds.push(it.id);
    }
    const d = perDecade.get(archiveDecade(it.year));
    if (d) {
      d.total += 1;
      if (got) d.found += 1;
    }
  }
  const total = cards.length + items.length;
  const lit = ARCHIVE_DECADES.filter((d) => perDecade.get(d).total > 0 && perDecade.get(d).found === perDecade.get(d).total);
  return { share: total ? found / total : 0, lit, foundExhibits: foundIds, cardCount: have.size };
}

export function archiveShare(state) {
  return archiveSummary(state).share;
}

// prefs: { museumViewed: [ids], archiveSeen: count or null }. A missing
// archiveSeen (never opened Progress since this update) counts as seen, so
// an old save doesn't light the reader for cards it earned long ago.
export function archiveWaiting(summary, prefs) {
  const viewed = new Set(prefs?.museumViewed || []);
  if (summary.foundExhibits.some((id) => !viewed.has(id))) return true;
  const seen = Number.isFinite(prefs?.archiveSeen) ? prefs.archiveSeen : summary.cardCount;
  return summary.cardCount > seen;
}
