"use client";

import { BarChart3, RefreshCw, Send } from "lucide-react";
import { useEffect, useMemo, useState } from "react";

import { captureEvent, fetchTrends, TrendPoint } from "../../common/api";

export function AnalyticsSlice() {
  const [eventName, setEventName] = useState("$pageview");
  const [points, setPoints] = useState<TrendPoint[]>([]);
  const [status, setStatus] = useState("Ready");
  const [isBusy, setIsBusy] = useState(false);

  const maxCount = useMemo(
    () => points.reduce((max, point) => Math.max(max, point.count), 1),
    [points]
  );

  async function refresh() {
    setIsBusy(true);
    setStatus("Loading trends");
    try {
      const trends = await fetchTrends(eventName);
      setPoints(trends.points);
      setStatus(`${trends.points.length} day${trends.points.length === 1 ? "" : "s"} loaded`);
    } catch (error) {
      setStatus(error instanceof Error ? error.message : "Failed to load trends");
    } finally {
      setIsBusy(false);
    }
  }

  async function sendTestEvent() {
    setIsBusy(true);
    setStatus("Sending event");
    try {
      await captureEvent(eventName);
      setStatus("Event accepted; refresh after the worker ingests it");
      window.setTimeout(refresh, 900);
    } catch (error) {
      setStatus(error instanceof Error ? error.message : "Failed to capture event");
      setIsBusy(false);
    }
  }

  useEffect(() => {
    refresh();
  }, []);

  const buttonClass =
    "inline-flex min-h-[42px] items-center justify-center gap-2 rounded-md border border-slate-800 bg-slate-800 px-3.5 text-white disabled:cursor-not-allowed disabled:opacity-55";

  return (
    <main className="min-h-screen px-5 py-5 md:px-8 md:py-8">
      <section className="mx-auto mb-6 grid max-w-6xl grid-cols-1 items-stretch gap-4 md:grid-cols-[minmax(180px,1fr)_minmax(220px,320px)_auto_auto] md:items-end">
        <div>
          <p className="mb-1.5 text-xs font-bold uppercase tracking-normal text-slate-500">miniPostHog</p>
          <h1 className="text-3xl font-bold tracking-normal text-slate-800">Analytics</h1>
        </div>
        <label className="grid gap-1.5">
          <span className="text-sm font-bold text-slate-600">Event</span>
          <input
            className="min-h-[42px] rounded-md border border-slate-300 px-3 outline-none transition focus:border-blue-500 focus:ring-2 focus:ring-blue-100"
            value={eventName}
            onChange={(event) => setEventName(event.target.value)}
            placeholder="$pageview"
          />
        </label>
        <button className={buttonClass} onClick={sendTestEvent} disabled={isBusy || eventName.length === 0} title="Capture event">
          <Send size={18} />
          Capture
        </button>
        <button className={buttonClass} onClick={refresh} disabled={isBusy || eventName.length === 0} title="Refresh trends">
          <RefreshCw size={18} />
          Refresh
        </button>
      </section>

      <section className="mx-auto min-h-[460px] max-w-6xl rounded-lg border border-slate-200 bg-white p-6">
        <div className="mb-8 flex flex-col items-start justify-between gap-4 md:flex-row md:items-center">
          <div>
            <p className="mb-1.5 text-xs font-bold uppercase tracking-normal text-slate-500">Project demo</p>
            <h2 className="text-2xl font-bold tracking-normal text-slate-800">{eventName || "No event selected"}</h2>
          </div>
          <div className="inline-flex min-h-[34px] items-center gap-1.5 whitespace-nowrap rounded-full border border-blue-200 bg-blue-50 px-3 text-sm text-blue-700">
            <BarChart3 size={16} />
            {status}
          </div>
        </div>

        {points.length === 0 ? (
          <div className="flex min-h-80 items-center justify-center rounded-lg border border-dashed border-slate-300 p-6 text-center text-slate-500">
            No events have reached ClickHouse for this query yet.
          </div>
        ) : (
          <div
            className="grid min-h-80 auto-cols-[minmax(78px,1fr)] grid-flow-col items-end gap-4 overflow-x-auto pb-2"
            aria-label="Daily event counts"
          >
            {points.map((point) => (
              <div className="grid min-w-[78px] gap-2 text-center" key={point.date}>
                <div className="flex h-60 w-full items-end overflow-hidden rounded-md bg-slate-100">
                  <div
                    className="w-full rounded-t-md bg-emerald-500 transition-[height] duration-200"
                    style={{ height: `${Math.max(8, (point.count / maxCount) * 100)}%` }}
                  />
                </div>
                <strong className="text-base">{point.count}</strong>
                <span className="whitespace-nowrap text-xs text-slate-500">{point.date}</span>
              </div>
            ))}
          </div>
        )}
      </section>
    </main>
  );
}
