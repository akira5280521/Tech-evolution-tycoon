import { useEffect, useState } from "react";
import { silhouetteOf } from "@/lib/silhouette";
import { ICON_FALLBACK, onIconError } from "@/lib/iconFallback";

// A museum piece's picture: full color when shown, otherwise its keyed-out
// shape in one dark shade (T4 item 21). `shade` is "museum-sil" or
// "museum-shadow"; empty means full color.
// A piece whose art isn't drawn yet (iconSoon) shows the placeholder.
export default function MuseumIcon({ src, shade, className = "", soon = false }) {
  const [mask, setMask] = useState(null);
  const shown = soon ? ICON_FALLBACK : src;
  useEffect(() => {
    if (!shade) return undefined;
    let live = true;
    silhouetteOf(shown).then((url) => live && setMask(url));
    return () => {
      live = false;
    };
  }, [shown, shade]);
  if (!shade) return <img src={shown} alt="" data-icon-soon={soon ? "" : undefined} onError={onIconError} className={className} />;
  return <img src={mask || shown} alt="" data-sil={mask ? "ready" : "pending"} data-icon-soon={soon ? "" : undefined} onError={onIconError} className={`${className} ${shade} ${mask ? "" : "opacity-0"}`} />;
}
