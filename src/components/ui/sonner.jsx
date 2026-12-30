"use client";
import { useEffect, useState } from "react"
import { useTheme } from "next-themes"
import { Toaster as Sonner } from "sonner"

// Tips, "?" explanations, museum and storage sheets (.hint-sheet) sit just
// above the tab bar, where bottom toasts also sit, and the toaster's
// z-index (999999999) paints toasts over them. On a 320/360 px phone that
// covered the sheet's GOT IT / OK buttons, so they couldn't be tapped.
// While a bottom sheet is open, publish how far its top is from the bottom
// of the screen as --hint-sheet-lift; index.css moves the toasts up by it.
const SHEET = ".hint-sheet"
const LIFT = "--hint-sheet-lift"
// Full-screen pop-ups (What's New, story events, Welcome back, ...) dim the
// whole screen; their cards reach down into the toast band on short phones.
const MODAL = ".fixed.inset-0[role='dialog'], .fixed.inset-0[role='alertdialog']"
const MODAL_ATTR = "data-toast-over-modal"
const STACK = "--toast-stack-h"

// While a tutorial card is open, toasts go where they cover neither the card
// nor the thing it points at: top (under the money bar) or bottom (above the
// tab bar), whichever has room. PATENT WINDFALL could land on the step's
// target (OnePlus 15 playtest, Dec 30, 2026). With no room on either side
// (a 320x640 phone), the toast goes on the far side from the target, over
// the card's text rather than the button to tap. The pill counts as a card.
const TOAST_ROOM = 84
function coachPlace() {
  const box = (selector) => {
    let top = Infinity
    let bottom = -Infinity
    for (const el of document.querySelectorAll(selector)) {
      const rect = el.getBoundingClientRect()
      if (!rect.height) continue
      top = Math.min(top, rect.top)
      bottom = Math.max(bottom, rect.bottom)
    }
    return bottom > top ? { top, bottom } : null
  }
  const all = box("[data-coach], [data-coach-spot]")
  if (!all) return "bottom"
  const root = getComputedStyle(document.documentElement)
  const hud = parseFloat(root.getPropertyValue("--hud-h")) || 0
  const bar = parseFloat(root.getPropertyValue("--tabbar-h")) || 0
  const above = all.top - hud
  const below = window.innerHeight - bar - all.bottom
  if (above >= TOAST_ROOM && above >= below) return "top"
  if (below >= TOAST_ROOM) return "bottom"
  if (above >= TOAST_ROOM) return "top"
  const spot = box("[data-coach-spot]")
  if (!spot) return all.top + all.bottom > window.innerHeight ? "top" : "bottom"
  return spot.top + spot.bottom < window.innerHeight ? "bottom" : "top"
}

function useLiftToastsAboveSheets(setPlace) {
  useEffect(() => {
    if (typeof window === "undefined") return undefined
    const root = document.documentElement
    let frame = 0
    const measure = () => {
      frame = 0
      let lift = 0
      for (const sheet of document.querySelectorAll(SHEET)) {
        // Sheets moved to the top of the screen don't meet the toasts.
        if (sheet.classList.contains("hint-sheet-top") || sheet.getAttribute("data-help-place") === "top") continue
        const rect = sheet.getBoundingClientRect()
        if (!rect.height) continue
        lift = Math.max(lift, window.innerHeight - rect.top)
      }
      setPlace(coachPlace())
      if (lift > 0) root.style.setProperty(LIFT, `${Math.ceil(lift)}px`)
      else root.style.removeProperty(LIFT)
      const modal = [...document.querySelectorAll(MODAL)].some((el) => {
        const rect = el.getBoundingClientRect()
        return rect.width > 0 && rect.height > 0 && getComputedStyle(el).visibility !== "hidden"
      })
      if (modal) {
        // Bottom toasts hang above the toaster line, so the line goes this
        // far below the top edge for the whole stack to show.
        let stack = 0
        for (const toast of document.querySelectorAll("[data-sonner-toast]")) stack = Math.max(stack, toast.offsetHeight)
        root.style.setProperty(STACK, `${Math.ceil(stack)}px`)
        root.setAttribute(MODAL_ATTR, "")
      } else {
        root.removeAttribute(MODAL_ATTR)
        root.style.removeProperty(STACK)
      }
    }
    const schedule = () => {
      if (!frame) frame = window.requestAnimationFrame(measure)
    }
    const observer = new MutationObserver(schedule)
    observer.observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ["class", "style", "data-help-place"] })
    const resizer = typeof ResizeObserver === "function" ? new ResizeObserver(schedule) : null
    if (resizer) resizer.observe(document.body)
    window.addEventListener("resize", schedule)
    window.addEventListener("orientationchange", schedule)
    schedule()
    return () => {
      observer.disconnect()
      if (resizer) resizer.disconnect()
      window.removeEventListener("resize", schedule)
      window.removeEventListener("orientationchange", schedule)
      if (frame) window.cancelAnimationFrame(frame)
      root.style.removeProperty(LIFT)
      root.removeAttribute(MODAL_ATTR)
      root.style.removeProperty(STACK)
    }
  }, [setPlace])
}

const Toaster = ({
  ...props
}) => {
  const { theme = "system" } = useTheme()
  const [place, setPlace] = useState("bottom")
  useLiftToastsAboveSheets(setPlace)
  const top = place === "top"

  return (
    (<Sonner
      theme={theme}
      className="toaster group"
      // Bottom centre, just above the game's tab bar (--tabbar-h, measured in
      // BottomTabs.jsx, already holds the phone's navigation-bar space), and
      // never more than two at once (owner, Dec 19, 2026).
      position={top ? "top-center" : "bottom-center"}
      visibleToasts={2}
      offset={top ? { top: "calc(max(var(--hud-h, 0px), env(safe-area-inset-top, 0px)) + 0.5rem)" } : { bottom: "calc(var(--tabbar-h, 0px) + 0.5rem)" }}
      mobileOffset={top ? { top: "calc(max(var(--hud-h, 0px), env(safe-area-inset-top, 0px)) + 0.5rem)" } : { bottom: "calc(var(--tabbar-h, 0px) + 0.5rem)" }}
      toastOptions={{
        classNames: {
          toast:
            "group toast group-[.toaster]:bg-background group-[.toaster]:text-foreground group-[.toaster]:border-border group-[.toaster]:shadow-lg",
          description: "group-[.toast]:text-muted-foreground",
          actionButton:
            "group-[.toast]:bg-primary group-[.toast]:text-primary-foreground",
          cancelButton:
            "group-[.toast]:bg-muted group-[.toast]:text-muted-foreground",
        },
      }}
      {...props} />)
  );
}

export { Toaster }
