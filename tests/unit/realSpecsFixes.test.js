// Fixes from the Dec 2026 real-specs audit that Andrew approved.
import { test } from "node:test";
import assert from "node:assert/strict";
import { PARTS, cpuFitsBoard } from "../../src/lib/facilities.js";
import { RESEARCH } from "../../src/lib/research.js";

const part = (id) => PARTS.find((p) => p.id === id);
const research = (id) => RESEARCH.find((e) => e.id === id);

test("the Alder 64 launched on Socket 754 and has a 2003 board", () => {
  const cpu = part("c-a64");
  const board = part("b-k8t800");
  assert.equal(cpu.year, 2003);
  assert.equal(board.year, 2003);
  assert.equal(board.socket, "s754");
  assert.equal(cpuFitsBoard(cpu, board), null);
  assert.equal(cpuFitsBoard(cpu, part("b-nf3")), null, "Socket 939 boards still take it");
  assert.equal(cpuFitsBoard(cpu, part("b-875p")), "socket");
  assert.equal(cpuFitsBoard(part("c-x2"), board), "socket", "dual-core chips are Socket 939 only");
  assert.ok(research("board-k8t800").month <= research("cpu-alder64").month, "the board is out by the chip's month");
});

test("a 2003 cooler mounts on Socket 754", () => {
  assert.ok(part("h-cnps7000").sockets.includes("s754"));
  assert.ok(part("h-ninja").sockets.includes("s754"));
});

test("approved real dates: X-MP/48 1984, DL380 2000, 287 in 1982", () => {
  assert.equal(part("xmp").year, 1984);
  assert.equal(research("srv-xmp").year, 1984);
  assert.equal(part("dl380").year, 2000);
  assert.equal(research("srv-dl380").year, 2000);
  assert.equal(part("f-287").year, 1982);
  assert.equal(research("fpu-287").year, 1982);
});

test("the 400 W supply gives 400 W", () => {
  assert.equal(part("psu400").power, 400);
});
