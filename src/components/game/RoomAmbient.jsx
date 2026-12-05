// Per-era room lighting for animated overlays: a soft hanging-lamp pool, the
// desk-lamp flicker, dust motes in the window shaft, and CRT/LED glow spill.
// Lighting is measured from the era's backdrop (see lib/rooms/roomShade.js).
import { useEffect, useRef, useState } from "react";
import {
  lightingFromPixels,
  lampFlicker,
  lampPoolPixels,
  deskLampGlowPixels,
  dustMotes,
  glowSpill,
  compositeLayers,
  lightSourcesFor,
} from "@/lib/rooms/roomShade";

const cache = new Map();

export function useBackdropLighting(src) {
  const [lighting, setLighting] = useState(null);
  useEffect(() => {
    if (!src) {
      setLighting(null);
      return undefined;
    }
    if (cache.has(src)) {
      setLighting(cache.get(src));
      return undefined;
    }
    let cancelled = false;
    const img = new Image();
    img.onload = () => {
      const c = document.createElement("canvas");
      c.width = img.naturalWidth;
      c.height = img.naturalHeight;
      const ctx = c.getContext("2d");
      ctx.drawImage(img, 0, 0);
      const id = ctx.getImageData(0, 0, c.width, c.height);
      const lit = lightingFromPixels(id.data, c.width, c.height, lightSourcesFor(src));
      cache.set(src, lit);
      if (!cancelled) setLighting(lit);
    };
    img.src = src;
    return () => {
      cancelled = true;
    };
  }, [src]);
  return lighting;
}

function paintPixels(ctx, pixels, w, h) {
  const id = ctx.createImageData(w, h);
  id.data.set(pixels);
  ctx.putImageData(id, 0, 0);
}

export function RoomAmbient({
  lighting,
  frame,
  reduce = false,
  glowRects = [],
  className = "",
  style,
}) {
  const backRef = useRef(null);
  const frontRef = useRef(null);
  const hasLamp = !!(lighting && lighting.hangingLamp);
  const hasDesk = !!(lighting && lighting.deskLamp);
  const hasShaft = !!(lighting && lighting.shaft);
  const hasGlow = glowRects.length > 0;

  useEffect(() => {
    if (!lighting) return;
    const w = lighting.w, h = lighting.h;
    const flicker = reduce ? 1 : lampFlicker(frame, 1);
    const deskFlicker = reduce ? 1 : lampFlicker(frame, 3);
    // Back canvas (under the sprites): lamp pool, desk-lamp flicker and screen
    // spill, composited into one layer so nothing paints over another.
    const back = backRef.current;
    if (back) {
      if (back.width !== w) { back.width = w; back.height = h; }
      const ctx = back.getContext("2d");
      ctx.clearRect(0, 0, w, h);
      const layers = [];
      if (hasLamp) layers.push(lampPoolPixels(lighting, flicker));
      if (hasDesk) layers.push(deskLampGlowPixels(lighting, deskFlicker));
      if (hasGlow) layers.push(glowSpill(glowRects, frame, lighting));
      if (layers.length) paintPixels(ctx, compositeLayers(layers, w, h), w, h);
    }
    // Front canvas: dust only.
    const front = frontRef.current;
    if (front) {
      if (front.width !== w) { front.width = w; front.height = h; }
      const ctx = front.getContext("2d");
      ctx.clearRect(0, 0, w, h);
      if (hasShaft && !reduce) {
        const motes = dustMotes(frame, lighting);
        for (const m of motes) {
          if ((m.alpha ?? 1) <= 0) continue;
          ctx.fillStyle = `rgba(${m.color[0]},${m.color[1]},${m.color[2]},${(m.alpha ?? 1) * 0.9})`;
          ctx.fillRect(m.x, m.y, 1, 1);
        }
        front.dataset.dustCount = String(motes.length);
      } else {
        front.dataset.dustCount = "0";
      }
    }
  }, [lighting, frame, reduce, hasLamp, hasDesk, hasShaft, hasGlow, glowRects]);

  if (!lighting) return null;
  const layer = {
    position: "absolute",
    left: 0,
    top: 0,
    width: "100%",
    height: "100%",
    pointerEvents: "none",
    imageRendering: "pixelated",
    ...style,
  };
  return (
    <>
      <canvas
        ref={backRef}
        data-room-ambient="back"
        data-has-lamp-pool={hasLamp ? "1" : "0"}
        data-has-desk-glow={hasDesk ? "1" : "0"}
        aria-hidden="true"
        className={`facility-room-layer pixel-art ${className}`}
        style={{ ...layer, zIndex: 4 }}
      />
      <canvas
        ref={frontRef}
        data-room-ambient="front"
        data-has-dust={hasShaft ? "1" : "0"}
        aria-hidden="true"
        className={`facility-room-layer pixel-art ${className}`}
        style={{ ...layer, zIndex: 36 }}
      />
    </>
  );
}
