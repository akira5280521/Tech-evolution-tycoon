// The live missing-icon fallback: a picture that fails to load swaps once to
// /icons/placeholder-era.png (src/lib/iconFallback.js; ui/image.jsx has its own twin).
import test from "node:test";
import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { ICON_FALLBACK, onIconError } from "../../src/lib/iconFallback.js";

const ROOT = new URL("../../", import.meta.url);
const fakeImg = (src) => ({ src, dataset: {} });

test("a missing icon falls back to placeholder-era.png, once", () => {
  assert.equal(ICON_FALLBACK, "/icons/placeholder-era.png");
  assert.ok(existsSync(new URL("public/icons/placeholder-era.png", ROOT)));
  const img = fakeImg("/icons/bench/nope.png");
  onIconError({ currentTarget: img });
  assert.equal(img.src, "/icons/placeholder-era.png");
  assert.equal(img.dataset.iconFallback, "1");
  // The fallback itself failing must not loop.
  img.src = "/broken-again.png";
  onIconError({ currentTarget: img });
  assert.equal(img.src, "/broken-again.png");
});

test("an error event with no image is ignored", () => {
  assert.doesNotThrow(() => onIconError(undefined));
  assert.doesNotThrow(() => onIconError({ currentTarget: null }));
});

test("the picture components still wire onError to the fallback", () => {
  for (const f of ["MuseumIcon", "FacilitiesPage", "ResearchPage", "RigsGarage"]) {
    assert.match(readFileSync(new URL("src/components/game/" + f + ".jsx", ROOT), "utf8"), /onError=\{onIconError\}/, f);
  }
  assert.match(readFileSync(new URL("src/components/ui/image.jsx", ROOT), "utf8"), /FALLBACK_IMAGE_URL = "\/icons\/placeholder-era\.png"/);
});
