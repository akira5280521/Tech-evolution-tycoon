// Layout-jump probe: samples every visible element's box while the game runs
// and reports the ones whose top or height moved (a jump), or whose left edge
// moved while its text changed (a ticking number pushing its neighbours).
// Progress bars that only change width are not jumps and are not reported.
export async function sampleJumps(page, { ms = 8000, every = 250, root = "body", ignore = [], whole = false } = {}) {
  return page.evaluate(
    async ({ ms, every, root, ignore, whole }) => {
      const base = document.querySelector(root) || document.body;
      const skip = (el) => ignore.some((sel) => el.closest(sel));
      const keyOf = (el) => {
        const parts = [];
        for (let n = el; n && n !== base; n = n.parentElement) {
          const i = n.parentElement ? Array.prototype.indexOf.call(n.parentElement.children, n) : 0;
          parts.push(`${n.tagName.toLowerCase()}${i}`);
        }
        return parts.reverse().join(">");
      };
      const label = (el) => {
        const tagged = el.closest("[data-material],[data-row],[data-tile],[data-buy],[data-tab],[data-storage-sheet],[data-facility],[data-room],[data-tech],[data-research],[data-cash-panel],[data-toast],[role=dialog]");
        const attrs = tagged ? [...tagged.attributes].filter((a) => a.name.startsWith("data-") || a.name === "role" || a.name === "aria-label").slice(0, 3).map((a) => `${a.name}=${a.value}`).join(" ") : "";
        return `${attrs} | ${el.tagName.toLowerCase()}.${String(el.className || "").slice(0, 80)}`;
      };
      const seen = new Map();
      let samples = 0;
      const take = () => {
        samples += 1;
        for (const el of base.querySelectorAll("*")) {
          if (skip(el)) continue;
          const r = el.getBoundingClientRect();
          if (r.width === 0 && r.height === 0) continue;
          if (!whole && (r.bottom < 0 || r.top > innerHeight)) continue;
          const k = keyOf(el);
          let e = seen.get(k);
          if (!e) seen.set(k, (e = { label: label(el), n: 0, y: new Set(), h: new Set(), x: new Set(), w: new Set(), text: new Set() }));
          e.n += 1;
          e.seq = (e.seq || "").padEnd(samples - 1, "_") + "#";
          e.hseq = (e.hseq || []).concat(Math.round(r.height));
          e.y.add(Math.round(r.top));
          e.h.add(Math.round(r.height));
          e.x.add(Math.round(r.left));
          e.w.add(Math.round(r.width));
          if (!el.children.length) e.text.add((el.textContent || "").trim().slice(0, 40));
        }
      };
      const end = performance.now() + ms;
      while (performance.now() < end) {
        take();
        await new Promise((r) => setTimeout(r, every));
      }
      const out = [];
      for (const [k, e] of seen) {
        const moved = e.y.size > 1 || e.h.size > 1;
        const pushed = e.x.size > 1 && e.text.size <= 1;
        const grew = e.w.size > 1 && e.text.size > 1;
        const flicker = e.n < samples && e.n > 0;
        if (moved || pushed || grew || flicker) {
          out.push({ key: k, label: e.label, n: e.n, samples, y: [...e.y], h: [...e.h], x: [...e.x], w: [...e.w], seq: (e.seq || "").padEnd(samples, "_"), hseq: e.hseq.join(",").slice(0, 200), text: [...e.text].slice(0, 6), moved, pushed, grew, flicker });
        }
      }
      return out;
    },
    { ms, every, root, ignore, whole },
  );
}

// Only the moves a player sees as a jump: an element's top or height changed.
// The deepest changed element per branch is usually the cause; its ancestors
// and the elements after it are the effect.
export function jumps(found) {
  return found.filter((f) => f.moved && f.n === f.samples);
}
