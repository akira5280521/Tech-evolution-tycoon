import { WEB_VERSION_CODE, WEB_VERSION_NAME } from "@/lib/appVersion";

// Every docs/releases/v*.md, loaded as raw text at build time by Vite.
const notesFiles = import.meta.glob("../../docs/releases/v*.md", { query: "?raw", import: "default", eager: true });

// The release file is the list players see. This only reads it.
// It picks docs/releases/v<WEB_VERSION_NAME>.md, so a version bump needs no import change here.
export function releaseNotes() {
  const notesMd = notesFiles[`../../docs/releases/v${WEB_VERSION_NAME}.md`] ?? "";
  const lines = String(notesMd).split(/\r?\n/);
  const start = lines.findIndex((line) => line.trim() === "## What's new");
  const items = [];
  for (let i = start + 1; i < lines.length; i++) {
    const line = lines[i];
    if (line.startsWith("## ")) break;
    if (line.startsWith("- ")) items.push(line.slice(2).trim());
  }
  return {
    version: WEB_VERSION_NAME,
    versionCode: WEB_VERSION_CODE,
    items,
  };
}

const SEEN_KEY = "pc-tycoon-seen-notes";

export function notesUnseen() {
  if (typeof window === "undefined") return false;
  try {
    return window.localStorage.getItem(SEEN_KEY) !== WEB_VERSION_CODE;
  } catch {
    return false;
  }
}

export function markNotesSeen() {
  try {
    window.localStorage.setItem(SEEN_KEY, WEB_VERSION_CODE);
  } catch {
    /* this visit still closes the popup */
  }
}
