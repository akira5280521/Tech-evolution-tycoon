import { createFileRoute } from "@tanstack/react-router";
import WarehousePage from "@/components/game/WarehousePage";

export const Route = createFileRoute("/warehouse")({
  ssr: false,
  head: () => ({ meta: [{ title: "Warehouse — Tech Evolution Tycoon" }] }),
  component: WarehousePage,
});
