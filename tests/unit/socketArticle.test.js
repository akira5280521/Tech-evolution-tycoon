// "a" or "an" before socket names in bench messages (data batch D-7, Dec 10, 2026).
import test from "node:test";
import assert from "node:assert/strict";
import { withArticle, SOCKET_NAMES, fitPart } from "../../src/lib/facilities.js";

test("socket names take the article that matches how they are said", () => {
  const cases = {
    "AM3+": "an AM3+", AM4: "an AM4", AM5: "an AM5", "AM2+": "an AM2+", LGA1700: "an LGA1700", LGA775: "an LGA775",
    Nx586: "an Nx586", 8080: "an 8080", 8087: "an 8087", "Amiga 1200 CPU": "an Amiga 1200 CPU", ARM2: "an ARM2",
    "Socket 7": "a Socket 7", "Slot 1": "a Slot 1", 6502: "a 6502", 486: "a 486", 287: "a 287", TR4: "a TR4",
    Z80: "a Z80", "PowerPC 750": "a PowerPC 750", TMS9900: "a TMS9900", 68000: "a 68000",
  };
  for (const [name, want] of Object.entries(cases)) assert.equal(withArticle(String(name)), want, name);
});

test("every socket name gets a/an and no message says 'a A' or 'a 8'", () => {
  for (const name of Object.values(SOCKET_NAMES)) {
    const s = withArticle(name);
    assert.match(s, /^(a|an) /, name);
    assert.doesNotMatch(s, /^a (A|E|I|O|L|M|N|8)/, name);
  }
});

test("the bench tells you an AM4 CPU needs 'an AM4' board", () => {
  assert.equal(fitPart({}, "bench", "c-1800x").reason, "Needs a board with an AM4 socket.");
});

test("the CPU ? box says 'an AM3+ board' and 'an AM4 board'", async () => {
  const { itemInfo } = await import("../../src/lib/itemInfo.js");
  const text = (id) => JSON.stringify(itemInfo("part", `bench:${id}`, { facilities: {} }));
  assert.match(text("c-fx8150"), /It needs an AM3\+ board/);
  assert.match(text("c-1800x"), /It needs an AM4 board/);
  assert.doesNotMatch(text("c-fx8150"), /needs a AM/);
});
