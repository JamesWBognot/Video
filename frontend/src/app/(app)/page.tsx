"use client";
import { useQuery } from "@tanstack/react-query";
import { ArrowRight, Clapperboard, Plug } from "lucide-react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useState } from "react";
import { CardGrid, CardSkeleton, StatusBadge, stageLabel } from "@/components/project-card";
import { Page } from "@/components/shell";
import { Bar, Button, buttonClass, Empty, Failed, Panel } from "@/components/ui";
import { ago, plural, sentence, usd } from "@/lib/format";
import type { Card } from "@/lib/types";

type Dash = {
  recent: Card[]; active: Card[]; counts: Record<string, number>; finished_seconds: number; awaiting_approval: number; month_usd: number;
  monthly_budget_usd: number; credits: number; plan: string; plan_credits: number; billing_enabled: boolean;
  ready: Record<"reasoning" | "video" | "image" | "voice", boolean>;
};

export default function Dashboard() {
  const router = useRouter();
  const [idea, setIdea] = useState("");
  const q = useQuery<Dash>({ queryKey: ["/dashboard"], refetchInterval: (s) => (s.state.data?.active.some((p) => p.status === "running") ? 3000 : 20_000) });
  const d = q.data;
  if (q.error && !d) return <Page title="Dashboard"><Failed error={q.error} retry={() => q.refetch()} /></Page>;

  const missing = d && [!d.ready.reasoning && "research and script writing", !d.ready.image && "generated pictures", !d.ready.video && "generated footage"].filter(Boolean);
  return (
    <Page title="Dashboard">
      <form className="rounded-xl bg-panel p-2 ring-1 ring-inset ring-line focus-within:ring-line-strong" onSubmit={(e) => { e.preventDefault(); router.push(idea.trim() ? `/new?idea=${encodeURIComponent(idea.trim())}` : "/new"); }}>
        <div className="flex flex-col gap-2 sm:flex-row sm:items-center">
          <label htmlFor="idea" className="sr-only">Video idea</label>
          <input id="idea" value={idea} onChange={(e) => setIdea(e.target.value)} placeholder="A 60-second cinematic video about the history of Formula 1" className="h-12 min-w-0 sm:flex-1 bg-transparent px-3 text-base placeholder:text-faint focus:outline-none" />
          <Button type="submit" variant="primary" size="lg">Set it up<ArrowRight /></Button>
        </div>
      </form>

      {missing && missing.length > 0 && (
        <div className="mt-4 flex flex-wrap items-center gap-x-4 gap-y-2 px-1 text-[13px] text-muted">
          <Plug className="size-4 text-faint" />
          <span className="min-w-0 flex-1 basis-72">Not connected yet: {missing.join(", ")}. {d.ready.voice && "You can already make narrated motion-graphics videos from your own script."}</span>
          <Link href="/settings?tab=integrations" className={buttonClass("secondary", "sm")}>Connect providers</Link>
        </div>
      )}

      <div className="mt-9 grid gap-8 xl:grid-cols-[minmax(0,1fr)_300px]">
        <div className="min-w-0 space-y-9">
          {!!d?.active.length && (
            <section>
              <h2 className="mb-3 font-semibold">In production</h2>
              <Panel className="divide-y divide-line">
                {d.active.map((p) => (
                  <Link key={p.id} href={`/projects/${p.id}`} className="grid grid-cols-[minmax(0,1fr)_auto] items-center gap-x-4 gap-y-2 px-4 py-3 first:rounded-t-xl last:rounded-b-xl hover:bg-raised sm:grid-cols-[minmax(0,1fr)_150px_130px]">
                    <span className="truncate font-medium">{p.title}</span>
                    <Bar value={p.progress} tone={p.status === "running" ? "lamp" : "muted"} label={`${p.title}: ${stageLabel(p.stage)}`} className="col-span-2 row-start-2 sm:col-span-1 sm:row-start-auto" />
                    <span className="justify-self-end"><StatusBadge status={p.status} stage={p.stage} /></span>
                  </Link>
                ))}
              </Panel>
            </section>
          )}
          <section>
            <div className="mb-3 flex items-baseline justify-between">
              <h2 className="font-semibold">Recent videos</h2>
              {!!d?.recent.length && <Link href="/library" className="text-[13px] text-muted hover:text-fg">All videos</Link>}
            </div>
            {!d ? <CardSkeleton /> : d.recent.length ? <CardGrid items={d.recent} /> : (
              <Empty icon={<Clapperboard />} title="No videos yet" action={<Link href="/new" className={buttonClass("primary")}>Make the first one</Link>}>
                Start from an idea or paste your own script.
              </Empty>
            )}
          </section>
        </div>
        {d && (
          <aside className="space-y-6 text-[13px]">
            <div>
              <div className="flex items-baseline justify-between"><h2 className="font-semibold text-sm">This month</h2><Link href="/usage" className="text-muted hover:text-fg">Details</Link></div>
              <p className="tnum mt-3 text-2xl font-semibold">{usd(d.month_usd)}</p>
              <p className="text-faint">provider spend of a {usd(d.monthly_budget_usd)} limit</p>
              <Bar value={d.monthly_budget_usd ? d.month_usd / d.monthly_budget_usd : 0} tone={d.month_usd > d.monthly_budget_usd * 0.9 ? "bad" : "muted"} label="Monthly limit used" className="mt-3" />
            </div>
            {d.billing_enabled && (
              <div className="border-t pt-5">
                <p className="tnum text-2xl font-semibold">{d.credits.toLocaleString("en-US")}</p>
                <p className="text-faint">credits left on the {sentence(d.plan)} plan</p>
              </div>
            )}
            <dl className="space-y-2 border-t pt-5">
              {[["Finished", plural(d.counts.complete ?? 0, "video")], ["Total length", `${(d.finished_seconds / 60).toFixed(1)} min`], ["Waiting for approval", plural(d.awaiting_approval, "video")]].map(([k, v]) => (
                <div key={k} className="flex justify-between"><dt className="text-muted">{k}</dt><dd className="tnum">{v}</dd></div>
              ))}
            </dl>
            {d.recent[0] && <p className="text-faint">Last activity {ago(d.recent[0].updated_at)}</p>}
          </aside>
        )}
      </div>
    </Page>
  );
}
