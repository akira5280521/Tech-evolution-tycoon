"use client";
import { useTheme } from "next-themes"
import { Toaster as Sonner } from "sonner"

const Toaster = ({
  ...props
}) => {
  const { theme = "system" } = useTheme()

  return (
    (<Sonner
      theme={theme}
      className="toaster group"
      // Bottom centre, just above the game's tab bar (--tabbar-h, measured in
      // BottomTabs.jsx, already holds the phone's navigation-bar space), and
      // never more than two at once (owner, Dec 19, 2026).
      position="bottom-center"
      visibleToasts={2}
      offset={{ bottom: "calc(var(--tabbar-h, 0px) + 0.5rem)" }}
      mobileOffset={{ bottom: "calc(var(--tabbar-h, 0px) + 0.5rem)" }}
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
