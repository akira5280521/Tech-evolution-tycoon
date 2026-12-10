#!/usr/bin/env node
// Headless pacing run against the live game logic.
//   npm run sim:pace
//   node scripts/sim/pace.js --out docs/pacing/baseline-2026-11-24.md
//   node scripts/sim/pace.js --profile active
//   node scripts/sim/pace.js --servers            (opt-in servers-on bot)
//   node scripts/sim/pace.js --compare            (starter-only vs servers on,
//                                                  plus 4F machines per era)

import { mkdirSync, writeFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { compareMarkdown, formatDuration, machineLines, reportMarkdown, runCompare, runPacing, runProfile } from "../../src/lib/paceSim.js";

function arg(name, fallback = null) {
  const i = process.argv.indexOf(`--${name}`);
  if (i < 0) return fallback;
  return process.argv[i + 1] ?? fallback;
}

const HELP = `Pacing simulator: runs the live game logic headless and reports era times.

  node scripts/sim/pace.js                      both profiles (about 20 min)
  node scripts/sim/pace.js --profile active     one profile (about 6 min)
  node scripts/sim/pace.js --servers            opt-in bot that buys research machines
  node scripts/sim/pace.js --compare            starter-only vs servers on, plus 4F machines per era
  node scripts/sim/pace.js --out <file.md>      also write the report as markdown
      --title "<text>" --note "<text>"          heading and note for --out

Save the full output to a file (> /tmp/pace.txt); the era table is at the end.`;

if (process.argv.includes("--help") || process.argv.includes("-h")) {
  console.log(HELP);
  process.exit(0);
}

const started = Date.now();
const profile = arg("profile");
const title = arg("title", "Pacing report");
const note = arg("note", "");
const out = arg("out");
const servers = process.argv.includes("--servers");
const compare = process.argv.includes("--compare");

function writeOut(md) {
  if (out) {
    const path = resolve(out);
    mkdirSync(dirname(path), { recursive: true });
    writeFileSync(path, md);
    console.log(`wrote ${path}`);
  } else {
    process.stdout.write(md);
  }
}

if (compare) {
  const cmp = runCompare();
  for (const [mode, run] of [["starter-only", cmp.base], ["servers on", cmp.on]]) {
    for (const [label, r] of [["active", run.active], ["idle", run.idle]]) {
      console.log(`${mode} ${label}: prestige ${formatDuration(r.firstPrestige)}, quantum ${formatDuration(r.quantum)}, fork ${formatDuration(r.firstFork)} (${r.stopped}, ${r.steps} steps)`);
    }
  }
  writeOut(compareMarkdown(cmp, { title }));
  console.error(`sim finished in ${((Date.now() - started) / 1000).toFixed(1)}s`);
  process.exit(0);
}

let run;
if (profile === "active" || profile === "idle") {
  const one = runProfile(profile, { servers });
  run = { active: profile === "active" ? one : null, idle: profile === "idle" ? one : null, startedAt: one && 0 };
  const r = one;
  console.log(`${profile}: prestige ${formatDuration(r.firstPrestige)}, quantum ${formatDuration(r.quantum)}, fork ${formatDuration(r.firstFork)} (${r.stopped}, ${r.steps} steps)`);
} else {
  run = runPacing({ servers });
  for (const [label, r] of [["active", run.active], ["idle", run.idle]]) {
    console.log(`${label}: prestige ${formatDuration(r.firstPrestige)}, quantum ${formatDuration(r.quantum)}, fork ${formatDuration(r.firstFork)} (${r.stopped}, ${r.steps} steps)`);
  }
}

let md = reportMarkdown(run.active && run.idle ? run : {
  active: run.active || run.idle,
  idle: run.idle || run.active,
}, { title, note });

// Servers on: one line per era of 4F machines installed.
if (servers) {
  const parts = [md];
  for (const [label, r] of [["Nonstop (active)", run.active], ["Casual (idle sessions)", run.idle]]) {
    if (!r) continue;
    parts.push(`## ${label}: 4F machines installed per era (servers on)\n\n\`\`\`\n${machineLines(r).join("\n")}\n\`\`\`\n`);
  }
  md = parts.join("\n");
}

writeOut(md);

console.error(`sim finished in ${((Date.now() - started) / 1000).toFixed(1)}s`);
