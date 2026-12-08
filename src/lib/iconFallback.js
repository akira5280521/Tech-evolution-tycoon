// A part whose art isn't drawn yet (iconSoon) keeps its icon hook, the path
// the art lane will fill (/icons/bench/<id>.png). Until that file exists the
// picture falls back once to the placeholder, the same one the image
// component uses, so no broken image shows.
export const ICON_FALLBACK = "/icons/placeholder-era.svg";

export function onIconError(event) {
  const img = event?.currentTarget;
  if (!img || img.dataset.iconFallback) return;
  img.dataset.iconFallback = "1";
  img.src = ICON_FALLBACK;
}
