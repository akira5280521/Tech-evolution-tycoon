import { useEffect, useState } from "react";
import { rimSilhouetteOf, silhouetteOf } from "@/lib/silhouette";
import { onIconError } from "@/lib/iconFallback";

// A museum piece's picture: full color when shown, otherwise its keyed-out
// shape in one dark shade (T4 item 21). `shade` is "museum-sil" or
// "museum-shadow"; empty means full color. "locked-rim" is the locked-item
// look (owner, Dec 17, 2026): the same shape, dark, with a crisp 1 px rim
// light (warm top-left, cool lower-right).
// A picture that fails to load falls back once to the placeholder (onIconError).
export default function MuseumIcon({ src, shade, className = "" }) {
  const [mask, setMask] = useState(null);
  useEffect(() => {
    if (!shade) return undefined;
    let live = true;
    (shade === "locked-rim" ? rimSilhouetteOf(src) : silhouetteOf(src)).then((url) => live && setMask(url));
    return () => {
      live = false;
    };
  }, [src, shade]);
  if (!shade) return <img src={src} alt="" onError={onIconError} className={className} />;
  return <img src={mask || src} alt="" data-sil={mask ? "ready" : "pending"} onError={onIconError} className={`${className} ${shade === "locked-rim" ? "locked-rim" : shade} ${mask ? "" : "opacity-0"}`} />;
}
