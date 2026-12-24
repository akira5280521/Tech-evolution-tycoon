import { existsSync, readFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.dirname(fileURLToPath(import.meta.url));
const VIRTUAL_ID = "virtual:current-release-notes";

// Build-time single-file lookup for the What's New notes. An import of
// "virtual:current-release-notes" resolves to docs/releases/v<WEB_VERSION_NAME>.md?raw,
// read from src/lib/appVersion.js, so only the current version's notes are
// bundled and releaseNotes() stays synchronous.
export function currentReleaseNotes() {
  const notesFile = () => {
    const appVersion = readFileSync(path.join(root, "src/lib/appVersion.js"), "utf8");
    const name = appVersion.match(/WEB_VERSION_NAME\s*=\s*"([\d.]+)"/)?.[1];
    if (!name) throw new Error("current-release-notes: WEB_VERSION_NAME not found in src/lib/appVersion.js");
    const file = path.join(root, "docs/releases", `v${name}.md`);
    if (!existsSync(file)) throw new Error(`current-release-notes: docs/releases/v${name}.md is missing`);
    return file;
  };
  return {
    name: "current-release-notes",
    enforce: "pre",
    resolveId(id) {
      if (id !== VIRTUAL_ID) return null;
      return `${notesFile()}?raw`;
    },
    buildStart() {
      this.addWatchFile(path.join(root, "src/lib/appVersion.js"));
      this.addWatchFile(notesFile());
    },
  };
}
