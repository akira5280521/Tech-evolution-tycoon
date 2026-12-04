// A strip animation: a PNG of `frames` sprites side by side, one shown at a
// time (the same build as the approved storage-room reels). `frame` comes from
// useRoomFrame; with reduced motion the clock holds frame 0.
import { memo, useEffect, useRef } from "react";
import { stripFrame } from "@/lib/roomClock";

export function StripLayer({ src, frames = 24, frame, reduce = false, style, className = "", ...rest }) {
  const show = stripFrame(frame, frames, reduce);
  return (
    <div
      {...rest}
      data-strip-frame={show}
      className={`facility-room-layer facility-room-strip pixel-art ${className}`}
      style={{ ...style, overflow: "hidden" }}
    >
      <img
        src={src}
        alt=""
        draggable={false}
        className="pixel-art"
        style={{
          position: "absolute",
          left: 0,
          top: 0,
          height: "100%",
          width: `${frames * 100}%`,
          maxWidth: "none",
          transform: `translateX(-${(show * 100) / frames}%)`,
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
function LedLayerBase({ leds, frame, style, spriteW, spriteH, ledOn, ...rest }) {
  const ref = useRef(null);
  useEffect(() => {
    const cv = ref.current;
    const ctx = cv?.getContext?.("2d");
    if (!ctx) return;
    ctx.clearRect(0, 0, spriteW, spriteH);
    let lit = 0;
    for (const l of leds) {
      const on = ledOn(l.kind, l.seed, frame);
      if (on) lit++;
      ctx.fillStyle = on ? l.on : l.off;
      ctx.fillRect(l.x, l.y, l.w, l.h);
    }
    cv.dataset.ledLit = String(lit);
  }, [leds, frame, spriteW, spriteH, ledOn]);
  return (
    <canvas
      {...rest}
      ref={ref}
      width={spriteW}
      height={spriteH}
      aria-hidden="true"
      className="facility-room-layer pixel-art"
      style={{ ...style, pointerEvents: "none", imageRendering: "pixelated" }}
    />
  );
}
export const LedLayer = memo(LedLayerBase);
