import { rootRouteId, useMatch, useRouter } from "@tanstack/react-router";
import { useEffect, useState } from "react";
import { toast } from "sonner";
import { recordError } from "@/lib/errorLog";
import { copyText, describeError, formatCrashReport, recordCrash } from "@/lib/crashReport";
import { WEB_VERSION_NAME } from "@/lib/appVersion";

const COPIED = "Copied — paste into Stoat";
const button = "min-h-12 w-full select-none border-2 px-3 py-2 font-pixel text-[0.6rem] uppercase shadow-[3px_3px_0_0_#000]";

// The crash screen (Andrew, Dec 21, 2026): a screen that broke is recorded in
// the crash reporter and can be copied straight into Stoat. RELOAD starts the
// app again; TRY AGAIN re-renders the screen; HOME/BACK leaves it.
export function DefaultCatchBoundary({ error }) {
  const router = useRouter();
  const isRoot = useMatch({ strict: false, select: (state) => state.id === rootRouteId });
  const [entry, setEntry] = useState(null);
  const [copied, setCopied] = useState(null);
  useEffect(() => {
    recordError(error, WEB_VERSION_NAME);
    setEntry(recordCrash(error, { version: WEB_VERSION_NAME, source: "screen" }));
  }, [error]);
  const { message } = describeError(error);

  const copy = async () => {
    const text = formatCrashReport(entry || { message, version: WEB_VERSION_NAME, at: Date.now() });
    const ok = await copyText(text);
    setCopied(ok);
    if (ok) toast(COPIED);
    else toast("Couldn't copy. Long-press the message above instead.");
  };

  return (
    <div data-crash-screen className="mx-auto flex min-h-[100dvh] max-w-md flex-col justify-center gap-3 bg-[var(--game-bg)] p-4 text-[var(--game-fg)]">
      <div className="border-4 border-[var(--game-accent)] bg-[var(--game-card)] p-4 shadow-[6px_6px_0_0_#000]">
        <h1 className="font-pixel text-sm text-[var(--game-accent)]">SOMETHING BROKE</h1>
        <p className="mt-2 font-term text-lg leading-6">This screen crashed. Your last save is safe. Copy the crash report and paste it into Stoat so it can be fixed.</p>
        <p data-crash-message className="mt-2 break-words border-2 border-[var(--game-border)] bg-[var(--game-bg)] p-2 font-term text-base leading-5 text-[var(--game-danger)]">{message}</p>
        <div className="mt-3 flex flex-col gap-2">
          <button type="button" data-crash-copy onClick={copy} className={`${button} border-[var(--game-accent)] bg-[var(--game-accent)] text-[var(--game-accent-fg)]`}>
            COPY CRASH REPORT
          </button>
          <p data-crash-copied aria-live="polite" className="min-h-5 font-term text-base leading-5 text-[var(--game-success)]">
            {copied === true ? COPIED : copied === false ? "Couldn't copy. Long-press the message above instead." : ""}
          </p>
          <button type="button" data-crash-reload onClick={() => window.location.reload()} className={`${button} border-[var(--game-border-strong)] bg-[var(--game-panel)] text-[var(--game-fg)]`}>
            RELOAD
          </button>
          <div className="grid grid-cols-2 gap-2">
            <button type="button" data-crash-retry onClick={() => router.invalidate()} className={`${button} border-[var(--game-border)] text-[var(--game-muted)]`}>
              TRY AGAIN
            </button>
            <button
              type="button"
              data-crash-leave
              onClick={() => {
                if (isRoot) router.navigate({ to: "/" });
                else window.history.back();
              }}
              className={`${button} border-[var(--game-border)] text-[var(--game-muted)]`}
            >
              {isRoot ? "HOME" : "GO BACK"}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
