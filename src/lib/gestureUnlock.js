// The first-tap audio unlock, kept apart from sfx.js so it can be tested
// without a browser.
//
// Listen for the first tap (browsers start audio only after one), and stop
// listening once it has worked. The listeners used to stay for the whole
// session, so every tap re-ran the unlock twice (audit Dec 5, 2026). A tap
// that doesn't unlock (the context stays suspended) leaves them in place for
// the next one.
export function armGestureUnlock(target, unlock) {
  let busy = false;
  let done = false;
  const opts = { passive: true };
  const disarm = () => {
    done = true;
    target.removeEventListener("pointerdown", onGesture, opts);
    target.removeEventListener("touchstart", onGesture, opts);
  };
  function onGesture() {
    if (busy || done) return;
    busy = true;
    Promise.resolve(unlock())
      .then((ok) => {
        if (ok) disarm();
      })
      .catch(() => {})
      .finally(() => {
        busy = false;
      });
  }
  target.addEventListener("pointerdown", onGesture, opts);
  target.addEventListener("touchstart", onGesture, opts);
  return { disarm, armed: () => !done };
}
