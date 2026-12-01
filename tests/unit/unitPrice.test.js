// The market's unit price shows enough decimals that "each" times a lot of
// 100 reads the same as the SELL total for that lot.
import { test } from "node:test";
import assert from "node:assert/strict";
import { money, unitPrice } from "../../src/lib/gameConfig.js";
import { MARKET_LOT, materialPrice } from "../../src/lib/empire.js";
import { SUPPLY_KEYS } from "../../src/lib/gameConfig.js";

const each = (text) => Number(text.replace("$", ""));

test("prices under $10 show 4 decimals; bigger ones show money()", () => {
  assert.equal(unitPrice(0.5157795), "$0.5158");
  assert.equal(unitPrice(0.0204819), "$0.0205");
  assert.equal(unitPrice(0.005), "$0.0050");
  assert.equal(unitPrice(3.3313757), "$3.3314");
  assert.equal(unitPrice(15.37), "$15.37");
  assert.equal(unitPrice(0), "$0");
});

test("each times 100 matches the SELL total for every material over a year of drift", () => {
  const start = Date.UTC(2026, 0, 1);
  let checked = 0;
  for (const key of SUPPLY_KEYS) {
    for (let h = 0; h < 24 * 365; h += 7) {
      const price = materialPrice(key, start + h * 3600e3);
      const shown = unitPrice(price, MARKET_LOT);
      if (MARKET_LOT * price >= 1000) continue;
      assert.equal(money(MARKET_LOT * each(shown)), money(MARKET_LOT * price), `${key} at ${price}`);
      checked += 1;
    }
  }
  assert.ok(checked > 1000);
});

test("the rule follows the lot size", () => {
  assert.equal(unitPrice(0.123456, 1000), "$0.12346");
  assert.equal(unitPrice(0.123456, 10), "$0.123");
});
