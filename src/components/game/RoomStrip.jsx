// A strip animation: a PNG of `frames` sprites side by side, one shown at a
// time (the same build as the approved storage-room reels). `frame` comes from
// useRoomFrame; with reduced motion the clock holds frame 0.
//
// Pixel-locked: see StripLayer (canvas of exactly one frame, never an offset
// <img>). A translateX of the strip, and then left:-N*100%, both shifted pixels.
import { memo, useEffect, useRef, useState } from "react";
import { stripFrame } from "@/lib/roomClock";
import { shadeSprite, catchLampLight, shadeChannels } from "@/lib/rooms/roomShade";
import { mothPhase, paintMoths } from "@/lib/rooms/moths";
import { amberLit, AMBER_ON, AMBER_OFF, cray1LampMode, xmpLampMode, plinthLampDim, dimChannel } from "@/lib/roomMotion";

export function useShadedSrc(src, lighting, x, y, sw, sh, { catchLamp = false } = {}) {
  const [url, setUrl] = useState(src);
  useEffect(() => {
    if (!src) return undefined;
    if (!lighting) {
      setUrl(src);
      return undefined;
    }
    let revoked = null;
    let cancelled = false;
    const img = new Image();
    img.onload = () => {
      if (cancelled) return;
      const c = document.createElement("canvas");
      c.width = img.naturalWidth;
      c.height = img.naturalHeight;
      const ctx = c.getContext("2d");
      ctx.drawImage(img, 0, 0);
      const id = ctx.getImageData(0, 0, c.width, c.height);
      const frames = sw > 0 ? Math.max(1, Math.round(c.width / sw)) : 1;
      const shaded = shadeSprite(id.data, c.width, c.height, x, y, lighting, { frames });
      if (catchLamp && lighting.hangingLamp) {
        catchLampLight(shaded, c.width, c.height, x, y, lighting.hangingLamp, 1, { frames });
      }
      id.data.set(shaded);
      ctx.putImageData(id, 0, 0);
      c.toBlob((blob) => {
        if (cancelled || !blob) return;
        const next = URL.createObjectURL(blob);
        setUrl(next);
        if (revoked) URL.revokeObjectURL(revoked);
        revoked = next;
      }, "image/png");
    };
    img.src = src;
    return () => {
      cancelled = true;
      if (revoked) URL.revokeObjectURL(revoked);
    };
  }, [src, lighting, x, y, sw, sh, catchLamp]);
  return url || src;
}

// Decoded strip images, shared by every layer that shows the same src.
const imageCache = new Map();
function useStripImage(src) {
  const [img, setImg] = useState(() => imageCache.get(src) || null);
  useEffect(() => {
    if (!src) return undefined;
    const hit = imageCache.get(src);
    if (hit) {
      setImg(hit);
      return undefined;
    }
    let cancelled = false;
    const el = new Image();
    el.onload = () => {
      if (imageCache.size > 120) imageCache.clear();
      imageCache.set(src, el);
      if (!cancelled) setImg(el); // the previous image stays up until this one is ready
    };
    el.src = src;
    return () => {
      cancelled = true;
    };
  }, [src]);
  return img;
}

// The visible frame is blitted to a <canvas> that is exactly one frame in size
// (drawImage of that frame's pixels, nothing scaled), and CSS stretches the
// canvas to the sprite box with nearest-neighbour like every other layer. So
// the browser scales one fixed bitmap, and no frame can shift a pixel. (An
// <img> moved with left:-N*100% was still not exact at non-integer device
// scales: edge columns and the whole sprite changed between frames.)
export function StripLayer({ src, originalSrc, frames = 24, frame, reduce = false, style, className = "", ...rest }) {
  const show = stripFrame(frame, frames, reduce);
  const img = useStripImage(src);
  const ref = useRef(null);
  useEffect(() => {
    const cv = ref.current;
    if (!cv || !img) return;
    const fw = Math.round(img.naturalWidth / frames);
    const fh = img.naturalHeight;
    if (cv.width !== fw || cv.height !== fh) {
      cv.width = fw;
      cv.height = fh;
    }
    const ctx = cv.getContext("2d");
    ctx.imageSmoothingEnabled = false;
    ctx.clearRect(0, 0, fw, fh);
    ctx.drawImage(img, show * fw, 0, fw, fh, 0, 0, fw, fh);
  }, [img, show, frames]);
  return (
    <div
      {...rest}
      data-strip-frame={show}
      data-strip-src={originalSrc || src}
      className={`facility-room-layer facility-room-strip pixel-art ${className}`}
      style={{ ...style, overflow: "hidden" }}
    >
      <canvas
        ref={ref}
        aria-hidden="true"
        className="pixel-art"
        style={{
          position: "absolute",
          left: 0,
          top: 0,
          width: "100%",
          height: "100%",
          imageRendering: "pixelated",
        }}
      />
    </div>
  );
}

// The blinking lights of one machine, drawn on a canvas the size of its sprite
// (one pixel per sprite pixel, stretched with nearest-neighbour like the art).
// Only the lights are painted, so the machine keeps its own picture under it and
// a rack in front still hides the lights of the rack behind it.
// `amber` (servers room short of power or cooling, lib/roomMotion.js): every
// light shows 4F's amber instead of its own pattern, bright then dim on
// AMBER_PULSE; frame 0 (Reduce motion, Room animations off) holds it bright.
// `sprite` + `motion` (Cray-1 and X-MP only, lib/roomMotion.js plinthLampDim):
// idle dims all of the Cray-1's 14 or the X-MP's 7 plinth lamps to 40% of their
// lit colour, steady; short keeps the amber pulse dimmed to 28%. Any other
// sprite ignores them.
function LedLayerBase({ leds, frame, style, spriteW, spriteH, ledOn, lighting, destX = 0, destY = 0, amber = false, sprite = null, motion = null, ...rest }) {
  const crayMode = cray1LampMode(sprite, motion);
  const xmpMode = xmpLampMode(sprite, motion);
  const dim = plinthLampDim(sprite, motion);
  const dimMode = dim?.mode || null;
  const ref = useRef(null);
  useEffect(() => {
    const cv = ref.current;
    const ctx = cv?.getContext?.("2d");
    if (!ctx) return;
    ctx.clearRect(0, 0, spriteW, spriteH);
    let lit = 0;
    for (const l of leds) {
      const idleDim = dimMode === "idle";
      const on = idleDim ? true : amber ? amberLit(frame) : ledOn(l.kind, l.seed, frame);
      if (on) lit++;
      let color = idleDim ? l.on : amber ? (on ? AMBER_ON : AMBER_OFF) : on ? l.on : l.off;
      let r = parseInt(color.slice(1, 3), 16);
      let g = parseInt(color.slice(3, 5), 16);
      let b = parseInt(color.slice(5, 7), 16);
      if (lighting) [r, g, b] = shadeChannels(r, g, b, destX + l.x, destY + l.y, lighting);
      if (dimMode) {
        const level = dim.level;
        r = dimChannel(r, level); g = dimChannel(g, level); b = dimChannel(b, level);
      }
      if (lighting || dimMode) color = `rgb(${r},${g},${b})`;
      ctx.fillStyle = color;
      ctx.fillRect(l.x, l.y, l.w, l.h);
    }
    cv.dataset.ledLit = String(lit);
    cv.dataset.ledAmber = amber ? "1" : "0";
  }, [leds, frame, spriteW, spriteH, ledOn, lighting, destX, destY, amber, dimMode, dim]);
  return (
    <canvas
      {...rest}
      ref={ref}
      width={spriteW}
      height={spriteH}
      data-led-cray-dim={crayMode || undefined}
      data-led-xmp-dim={xmpMode || undefined}
      aria-hidden="true"
      className="facility-room-layer pixel-art"
      style={{ ...style, pointerEvents: "none", imageRendering: "pixelated" }}
    />
  );
}
export const LedLayer = memo(LedLayerBase);

export function ShadedStripLayer({ src, lighting, x, y, w, h, catchLamp = false, ...rest }) {
  const shaded = useShadedSrc(src, lighting, x, y, w, h, { catchLamp });
  return <StripLayer src={shaded} originalSrc={src} {...rest} />;
}

// The moths round the hanging lamp (lib/rooms/moths.js): two 7x5 sprites on
// a canvas the size of the lamp slot, redrawn from `frame % MOTH_LOOP` on the
// room clock, then lit like the strip they used to be painted into (room
// shading, plus the lamp's colour near the lamp). With reduced motion the
// clock holds frame 0, so they sit still.
function MothLayerBase({ frame, reduce = false, lighting, destX = 0, destY = 0, w, h, style, ...rest }) {
  const ref = useRef(null);
  const phase = reduce ? 0 : mothPhase(frame);
  useEffect(() => {
    const cv = ref.current;
    const ctx = cv?.getContext?.("2d");
    if (!ctx) return;
    const id = ctx.createImageData(w, h);
    paintMoths(id.data, w, h, phase);
    let out = id.data;
    if (lighting) {
      out = shadeSprite(out, w, h, destX, destY, lighting);
      if (lighting.hangingLamp) catchLampLight(out, w, h, destX, destY, lighting.hangingLamp, 1);
    }
    id.data.set(out);
    ctx.clearRect(0, 0, w, h);
    ctx.putImageData(id, 0, 0);
  }, [phase, lighting, destX, destY, w, h]);
  return (
    <canvas
      {...rest}
      ref={ref}
      width={w}
      height={h}
      data-moth-frame={phase}
      aria-hidden="true"
      className="facility-room-layer pixel-art"
      style={{ ...style, pointerEvents: "none", imageRendering: "pixelated" }}
    />
  );
}
export const MothLayer = memo(MothLayerBase);
