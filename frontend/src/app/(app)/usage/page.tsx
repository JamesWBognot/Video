"use client";
import { keepPreviousData, useQuery } from "@tanstack/react-query";
import Link from "next/link";
import { useMemo, useState } from "react";
import { Page, useMe } from "@/components/shell";
import { Bar, Failed, Panel, Segmented } from "@/components/ui";
import { cn, provider, usd } from "@/lib/format";

type Usage = {
  days: { date: string; usd: number; credits: number }[];
  providers: { provider: string; operation: string; calls: number; quantity: number; unit: string; usd: number; credits: number }[];
  projects: { id: string; title: string; usd: number; credits: number }[];
  month_usd: number; monthly_budget_usd: number;
};
const money = (v: number) => (v ? usd(v) : "Free");

export default function UsagePage() {
  const { billing_enabled } = useMe();
  const [days, setDays] = useState("30");
  const q = useQuery<Usage>({ queryKey: [`/usage?days=${days}`], placeholderData: keepPreviousData });
  const u = q.data;
  const total = u?.days.reduce((n, d) => n + d.usd, 0) ?? 0;
  if (q.error && !u) return <Page title="Usage"><Failed error={q.error} retry={() => q.refetch()} /></Page>;
  return (
    <Page title="Usage" intro="What your providers charged, call by call." actions={<Segmented label="Period" value={days} onChange={setDays} options={[["7", "7 days"], ["30", "30 days"], ["90", "90 days"]].map(([value, label]) => ({ value, label }))} />}>
      {!u ? <div className="skeleton h-72 rounded-xl" /> : (
        <div className="space-y-8">
          <Panel className="p-5">
            <div className="mb-6 flex flex-wrap items-end justify-between gap-x-10 gap-y-4">
              <div><p className="text-[13px] text-muted">Provider spend, last {days} days</p><p className="tnum text-3xl font-semibold">{usd(total)}</p></div>
              <div className="w-60 text-[13px]">
                <p className="tnum flex justify-between text-muted"><span>This month</span><span>{usd(u.month_usd)} of {usd(u.monthly_budget_usd)}</span></p>
                <Bar value={u.monthly_budget_usd ? u.month_usd / u.monthly_budget_usd : 0} tone={u.month_usd > u.monthly_budget_usd * 0.9 ? "bad" : "muted"} label="Monthly limit used" className="mt-2" />
              </div>
            </div>
            <Daily data={u.days} n={Number(days)} />
          </Panel>
          <div className="grid gap-8 lg:grid-cols-2">
            <Table title="By provider" empty="No provider calls in this period." head={["Provider", "Calls", ...(billing_enabled ? ["Credits"] : []), "Cost"]}
              rows={u.providers.map((p) => [<span key="n">{provider(p.provider)} <span className="text-faint">{p.operation}</span></span>, p.calls, ...(billing_enabled ? [p.credits] : []), money(p.usd)])} />
            <Table title="By video" empty="No videos in this period." head={["Video", ...(billing_enabled ? ["Credits"] : []), "Cost"]}
              rows={u.projects.map((p) => [<Link key="n" href={`/projects/${p.id}`} className="hover:underline">{p.title}</Link>, ...(billing_enabled ? [p.credits] : []), money(p.usd)])} />
          </div>
        </div>
      )}
    </Page>
  );
}

/** Spend per day. One series, so no legend; the tables below carry the same money as text. */
function Daily({ data, n }: { data: Usage["days"]; n: number }) {
  const [hover, setHover] = useState<number | null>(null);
  const bars = useMemo(() => {
    const by = new Map(data.map((d) => [d.date, d]));
    return Array.from({ length: n }, (_, i) => {
      const date = new Date(Date.now() - (n - 1 - i) * 86_400_000).toISOString().slice(0, 10);
      return { date, usd: by.get(date)?.usd ?? 0 };
    });
  }, [data, n]);
  const max = Math.max(...bars.map((b) => b.usd));
  if (!max) return <p className="border-t pt-5 text-muted">No paid calls in this period. The built-in voice, music and graphics are free.</p>;
  const mag = 10 ** Math.floor(Math.log10(max));
  const top = [1, 2, 2.5, 5, 10].map((m) => m * mag).find((m) => m >= max)!;
  const day = (d: string) => new Date(`${d}T00:00Z`).toLocaleDateString(undefined, { month: "short", day: "numeric", timeZone: "UTC" });
  const h = hover === null ? null : bars[hover];
  return (
    <figure aria-label={`Daily provider spend, highest ${usd(max)}`}>
      <div className="relative ml-12 h-48" onPointerLeave={() => setHover(null)}>
        {[0, 0.5, 1].map((f) => <div key={f} className="absolute inset-x-0 border-t border-line" style={{ bottom: `${f * 100}%` }}><span className="tnum absolute -left-12 -top-2 w-10 text-right text-[11px] text-faint">${(top * f).toFixed(top < 1 ? 2 : top < 10 ? 1 : 0)}</span></div>)}
        <div className="absolute inset-0 flex items-end gap-0.5">
          {bars.map((b, i) => (
            <div key={b.date} onPointerEnter={() => setHover(i)} className="flex h-full min-w-0 flex-1 items-end justify-center">
              <div className={cn("w-full max-w-6 rounded-t bg-cool", hover !== null && hover !== i && "opacity-45")} style={{ height: `${(b.usd / top) * 100}%`, minHeight: b.usd ? 2 : 0 }} />
            </div>
          ))}
        </div>
        {h && <div className="pointer-events-none absolute -top-2 z-10 -translate-x-1/2 -translate-y-full whitespace-nowrap rounded-md bg-raised px-2.5 py-1.5 text-xs ring-1 ring-line-strong" style={{ left: `${Math.min(94, Math.max(6, ((hover! + 0.5) / n) * 100))}%` }}><span className="tnum font-semibold">{usd(h.usd)}</span> <span className="text-muted">{day(h.date)}</span></div>}
      </div>
      <div className="tnum ml-12 mt-2 flex justify-between text-[11px] text-faint"><span>{day(bars[0].date)}</span><span>{day(bars[n >> 1].date)}</span><span>{day(bars[n - 1].date)}</span></div>
    </figure>
  );
}

const Table = ({ title, head, rows, empty }: { title: string; head: string[]; rows: React.ReactNode[][]; empty: string }) => (
  <section className="min-w-0">
    <h2 className="mb-3 font-semibold">{title}</h2>
    {!rows.length ? <p className="text-muted">{empty}</p> : (
      <Panel className="overflow-x-auto">
        <table className="w-full text-[13px]">
          <thead className="text-faint"><tr>{head.map((h, i) => <th key={h} className={cn("px-4 py-2.5 font-medium", i ? "text-right" : "text-left")}>{h}</th>)}</tr></thead>
          <tbody>{rows.map((r, i) => <tr key={i} className="border-t">{r.map((c, j) => <td key={j} className={cn("px-4 py-2.5", j ? "tnum whitespace-nowrap text-right" : "w-full")}>{c}</td>)}</tr>)}</tbody>
        </table>
      </Panel>
    )}
  </section>
);
