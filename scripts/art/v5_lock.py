"""Guard for the v5 SotN icons (Dec 2026): art scripts must not overwrite a locked icon.

scripts/art/v5_locked_icons.txt lists every wired v5 icon (repo-relative paths).
shrink_icons.save_small and guarded_save skip a locked path and print one line,
unless ALLOW_V5_OVERWRITE=1 is set (regenerating on purpose).
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
_LOCK = None


def is_locked(path):
    global _LOCK
    if os.environ.get("ALLOW_V5_OVERWRITE") == "1":
        return False
    if _LOCK is None:
        with open(os.path.join(HERE, "v5_locked_icons.txt")) as f:
            _LOCK = {l.strip() for l in f if l.strip() and not l.startswith("#")}
    rel = os.path.relpath(os.path.abspath(str(path)), ROOT).replace(os.sep, "/")
    return rel in _LOCK


def guarded_save(im, path, *args, **kw):
    if is_locked(path):
        print("SKIP (v5 locked): %s" % path)
        return
    im.save(path, *args, **kw)
