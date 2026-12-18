import { useEffect, useState } from "react";
import { useLocation, useNavigate } from "@tanstack/react-router";
import { getSaveData } from "@/lib/gameSave";
import { readPrefs, writePrefs } from "@/lib/gamePrefs";
import { useGameState } from "./GameState";
import ScreenShell, { Embedded, SubTabs } from "./chrome";
import RunsPage from "./RunsPage";
import BadgesPage from "./BadgesPage";
import MuseumPage from "./MuseumPage";
import { MoreLinks, Stats } from "./MorePage";

// PROGRESS (T3 item 26): runs, badges, the Hardware Museum and stats. Since
// Dec 11, 2026 it sits in MORE (the bottom bar has five buttons), beside
// SETTINGS and HOW TO PLAY.
export const PROGRESS_TABS = [
  { id: "runs", label: "RUNS" },
  { id: "badges", label: "BADGES" },
  { id: "museum", label: "MUSEUM" },
  { id: "stats", label: "STATS" },
];

export default function ProgressPage() {
  const { state } = useGameState();
  // Opening Progress counts as looking at the archive: B1's reader stops
  // for the history cards earned so far (prefs.archiveSeen).
  const cardCount = Array.isArray(state?.museum) ? state.museum.length : 0;
  useEffect(() => {
    if (readPrefs().archiveSeen !== cardCount) writePrefs({ archiveSeen: cardCount });
  }, [cardCount]);
  const location = useLocation();
  const navigate = useNavigate();
  const hash = (location.hash || "").replace("#", "");
  const tab = PROGRESS_TABS.some((t) => t.id === hash) ? hash : "runs";
  const pick = (id) => navigate({ to: "/progress", hash: id, replace: true });
  return (
    <ScreenShell title="PROGRESS" subtitle="" floor="progress">
      <MoreLinks active="progress" />
      <SubTabs tabs={PROGRESS_TABS} active={tab} onPick={pick} name="progress" />
      <Embedded>
        {tab === "runs" && <RunsPage />}
        {tab === "badges" && <BadgesPage />}
        {tab === "museum" && <MuseumPage />}
        {tab === "stats" && <StatsTab state={state} />}
      </Embedded>
    </ScreenShell>
  );
}

// The save is read from storage when STATS opens and with each autosave,
// never while drawing (it used to be parsed on every render, up to 4 times a
// second, audit Dec 5, 2026). Until then the panel says it is reading.
const STATS_REFRESH_MS = 5000;
function StatsTab({ state }) {
  const [data, setData] = useState(undefined);
  useEffect(() => {
    const read = () => setData(getSaveData());
    read();
    const id = setInterval(read, STATS_REFRESH_MS);
    return () => clearInterval(id);
  }, []);
  return <Stats state={state} data={data} />;
}
