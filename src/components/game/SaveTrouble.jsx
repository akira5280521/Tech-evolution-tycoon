import { useState } from "react";

// Shown when the save on this device can't be read. Autosave is paused until
// the player picks: the newest backup (when there is one) or a new game. The
// unreadable save is copied aside before either one replaces it.
export const SAVE_TROUBLE_TITLE = "Save Data Corrupted";
export const SAVE_TROUBLE_BODY_BACKUP = "Your save file couldn't be loaded, so autosave was paused to protect your data. Restore your latest backup or start a new game?";
export const SAVE_TROUBLE_BODY_NONE = "Your save file couldn't be loaded, so autosave was paused to protect your data. Start a new game?";

export function SaveTroubleGate({ game }) {
  const [confirm, setConfirm] = useState(false);
  const [failed, setFailed] = useState(false);
  const trouble = game?.saveTrouble;
  if (!trouble) return null;
  const hasBackup = !!trouble.backup;
  const restore = () => {
    if (!game.restoreLatestBackup()) setFailed(true);
  };
  // With a backup to fall back on, a new game takes a second tap.
  const fresh = () => {
    if (hasBackup && !confirm) {
      setConfirm(true);
      return;
    }
    game.startNewAfterCorrupt();
  };
  return (
    <div role="alertdialog" aria-modal="true" aria-labelledby="save-trouble-title" data-save-trouble className="fixed inset-0 z-[60] flex items-center justify-center bg-black/80 p-4">
      <div className="game-modal flex max-h-[85vh] w-full max-w-md flex-col border-4 border-[var(--game-danger)] bg-[var(--game-card)] shadow-[6px_6px_0_0_#000]">
        <div className="overflow-y-auto p-4">
          <h2 id="save-trouble-title" className="font-pixel text-sm text-[var(--game-fg)]">
            {SAVE_TROUBLE_TITLE.toUpperCase()}
          </h2>
          <p data-save-trouble-body className="mt-3 font-term text-lg leading-6 text-[var(--game-fg)]">
            {hasBackup ? SAVE_TROUBLE_BODY_BACKUP : SAVE_TROUBLE_BODY_NONE}
          </p>
          {failed && (
            <p data-save-trouble-failed className="mt-2 font-term text-lg leading-6 text-[var(--game-danger)]">
              The backup couldn&apos;t be restored either. You can start a new game.
            </p>
          )}
          {confirm && (
            <p data-save-trouble-confirm className="mt-2 font-term text-lg leading-6 text-[var(--game-danger)]">
              A new game replaces this save. Your backups stay in MORE &gt; Settings &gt; Save Backup for a while. Tap again to confirm.
            </p>
          )}
        </div>
        <div className="space-y-2 border-t-2 border-[var(--game-border-strong)] p-3">
          {hasBackup && !failed && (
            <button type="button" data-save-trouble-restore onClick={restore} className="min-h-12 w-full border-2 border-[var(--game-accent)] bg-[var(--game-accent)] px-2 font-pixel text-[0.55rem] text-black">
              RESTORE BACKUP
            </button>
          )}
          <button
            type="button"
            data-save-trouble-new
            onClick={fresh}
            className="min-h-12 w-full border-2 border-[var(--game-danger)] px-2 font-pixel text-[0.55rem] text-[var(--game-danger)]"
          >
            {confirm ? "YES, START A NEW GAME" : "START NEW GAME"}
          </button>
        </div>
      </div>
    </div>
  );
}
