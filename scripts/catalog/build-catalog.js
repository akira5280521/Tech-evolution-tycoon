#!/usr/bin/env node
// Builds the hardware catalog (every part in PARTS plus the museum-only
// keyboards and mice) from src/lib, with each item's real-world counterpart.
//
//   node scripts/catalog/build-catalog.js [--commit <sha>] [--out <file>] [--check]
//
// Counterparts come from docs/hardware/real-counterparts-catalog.tsv, with the
// finalized rows in docs/hardware/real-counterparts-2026-12-09.md on top.
// Real names live only in docs; the game keeps parody names.
// The output is deterministic: the same source gives byte-identical output
// (no clock, no locale-dependent formatting). --check prints the counts and
// exits 1 on a duplicate display name, a missing counterpart or a missing
// year, without writing anything. Default output: docs/catalog/hardware-catalog.md.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..", "..");
const lib = (f) => import(join(ROOT, "src", "lib", f));

const CATEGORIES = [
  ["CPUs", ["cpu", "fpu"]],
  ["Boards", ["board"]],
  ["Memory", ["stick", "cache", "ram"]],
  ["Graphics", ["video", "accel", "bridge"]],
  ["Sound", ["sound"]],
  ["Drives", ["drive", "disk"]],
  ["Power", ["psu", "power"]],
  ["Cases", ["case"]],
  ["Cooling", ["cooler", "cool"]],
  ["Monitors", ["monitor"]],
  ["Network", ["modem", "net", "link"]],
  ["Server/Research Machines", ["server", "tabulator", "scpu", "saccel", "smem", "gpu", "frame"]],
  ["Other", ["addin", "media"]],
];
const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

export function readCounterparts(root = ROOT) {
  const map = new Map();
  for (const line of readFileSync(join(root, "docs/hardware/real-counterparts-catalog.tsv"), "utf8").split("\n")) {
    if (!line || line.startsWith("#") || line.startsWith("id\t")) continue;
    const [id, text] = line.split("\t");
    if (id && text) map.set(id, { text, source: "catalog" });
  }
  // Finalized rows (Dec 9, 2026) win: | id | name | year | counterpart |
  for (const line of readFileSync(join(root, "docs/hardware/real-counterparts-2026-12-09.md"), "utf8").split("\n")) {
    const c = line.split("|").map((s) => s.trim());
    if (c.length >= 6 && /^[a-z0-9][\w.+-]*$/.test(c[1]) && c[1] !== "Id" && /^\d{4}$/.test(c[3])) map.set(c[1], { text: c[4], source: "final-1209" });
  }
  return map;
}

const cell = (s) => String(s ?? "").replace(/\|/g, "/").replace(/\s+/g, " ").trim();

export async function buildCatalog({ commit = "working tree" } = {}) {
  const [fac, museum, techFog, game, months] = await Promise.all([lib("facilities.js"), lib("museum.js"), lib("techFog.js"), lib("gameConfig.js"), lib("releaseMonths.js")]);
  const { PARTS, SOCKET_NAMES, MEM_NAMES, FACILITIES } = fac;
  const facName = Object.fromEntries((FACILITIES || []).map((f) => [f.id, f.name || f.id]));
  const counterparts = readCounterparts();
  const eraOf = (year) => game.BUSINESSES[techFog.eraIndexForYear(year)]?.name ?? "?";
  const when = (p) => {
    const m = months.RELEASE_MONTH[p.research];
    return m ? `${MONTHS[m - 1]} ${p.year}` : String(p.year);
  };
  const specs = (p) => {
    const bits = [];
    if (p.fits?.length) bits.push(`Fits: ${p.fits.map((f) => facName[f] || f).join(", ")}`);
    if (p.socket != null) bits.push(`Socket: ${SOCKET_NAMES[p.socket] ?? p.socket}`);
    if (p.mem) bits.push(`Memory: ${MEM_NAMES?.[p.mem] ?? p.mem}`);
    if (p.cores) bits.push(`Cores: ${p.cores}`);
    if (p.watts) bits.push(`${p.watts} W`);
    if (p.mb) bits.push(`${p.mb} MB`);
    if (p.speed) bits.push(`${p.speed} MT/s`);
    if (p.gb) bits.push(`${p.gb} GB`);
    if (p.slots) bits.push(`Slots: ${p.slots}`);
    if (Number.isFinite(p.cost)) bits.push(`Price: ${game.fmt(p.cost)} cash${p.coef > 1 ? ` (x${p.coef} per extra copy)` : ""}`);
    if (p.spec) bits.push(`Spec: ${p.spec}`);
    return bits.join("; ");
  };
  const rows = [];
  for (const [title, kinds] of CATEGORIES) {
    const list = PARTS.filter((p) => kinds.includes(p.kind));
    rows.push({ title, list });
  }
  const placed = new Set(rows.flatMap((r) => r.list.map((p) => p.id)));
  const leftover = PARTS.filter((p) => !placed.has(p.id));
  if (leftover.length) rows.push({ title: "Uncategorized", list: leftover });
  const periph = museum.PERIPHERALS.map((p) => ({ ...p, icon: p.icon || `/icons/museum/${p.id}.png` }));
  rows.push({ title: "Museum Items: keyboards and mice (museum-only)", list: periph, museum: true });

  const all = rows.flatMap((r) => r.list);
  const names = new Map();
  for (const p of all) names.set(p.name, [...(names.get(p.name) || []), p.id]);
  const duplicates = [...names].filter(([, ids]) => ids.length > 1);
  const missing = all.filter((p) => !counterparts.has(p.id)).map((p) => p.id);
  const noYear = all.filter((p) => !Number.isFinite(p.year)).map((p) => p.id);
  const finalized = all.filter((p) => counterparts.get(p.id)?.source === "final-1209").length;

  const out = [];
  out.push("# Current In-Game Hardware & Parts Catalog", "");
  out.push(`Source: ${commit}. Generated by \`node scripts/catalog/build-catalog.js\` from src/lib; do not edit by hand.`, "");
  out.push("Real-world counterparts: docs/hardware/real-counterparts-catalog.tsv, with the 26 finalized rows of docs/hardware/real-counterparts-2026-12-09.md on top. The game itself shows only parody names.", "");
  out.push("## Totals", "", "| Category | Items |", "| --- | --- |");
  for (const r of rows) out.push(`| ${r.title} | ${r.list.length} |`);
  out.push(`| **Total unique items** | **${all.length}** |`, "");
  out.push("## Checks", "");
  out.push(`- Duplicate display names: ${duplicates.length}${duplicates.length ? ` (${duplicates.map(([n, ids]) => `${n}: ${ids.join(", ")}`).join("; ")})` : ""}`);
  out.push(`- Items with no real-world counterpart: ${missing.length}${missing.length ? ` (${missing.join(", ")})` : ""}`);
  out.push(`- Items with no year: ${noYear.length}${noYear.length ? ` (${noYear.join(", ")})` : ""}`);
  out.push(`- Counterparts from the finalized Dec 9 list: ${finalized}`, "");
  for (const r of rows) {
    out.push(`## ${r.title} (${r.list.length})`, "");
    out.push("| Part ID | Current Display Name | Real-World Counterpart | Era / Year | Key Specs, Slot/Socket & Price | Current Icon Filename |", "| --- | --- | --- | --- | --- | --- |");
    for (const p of r.list) {
      const cp = counterparts.get(p.id)?.text ?? "unknown";
      const spec = r.museum ? `${p.kind === "mouse" ? "Mouse" : "Keyboard"}; Museum only (not buyable); Spec: ${p.spec}` : specs(p);
      out.push(`| ${cell(p.id)} | ${cell(p.name)} | ${cell(cp)} | ${cell(`${eraOf(p.year)} / ${r.museum ? p.year : when(p)}`)} | ${cell(spec)} | ${cell(`public${p.icon}`)} |`);
    }
    out.push("");
  }
  return { text: out.join("\n"), total: all.length, duplicates, missing, noYear, finalized };
}

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  const arg = (k) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : undefined; };
  const res = await buildCatalog({ commit: arg("--commit") || "working tree" });
  console.log(`items ${res.total}; duplicate names ${res.duplicates.length}; missing counterparts ${res.missing.length}; no year ${res.noYear.length}; finalized ${res.finalized}`);
  const bad = res.duplicates.length || res.missing.length || res.noYear.length;
  if (process.argv.includes("--check")) process.exit(bad ? 1 : 0);
  const file = arg("--out") || join(ROOT, "docs/catalog/hardware-catalog.md");
  mkdirSync(dirname(file), { recursive: true });
  writeFileSync(file, `${res.text}\n`);
  console.log(`wrote ${file}`);
  if (bad) process.exit(1);
}
