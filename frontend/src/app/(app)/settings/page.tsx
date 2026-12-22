"use client";
import { useMutation, useQuery } from "@tanstack/react-query";
import { ExternalLink, KeyRound, Trash2 } from "lucide-react";
import { useRouter, useSearchParams } from "next/navigation";
import { Suspense, useState } from "react";
import { toast } from "sonner";
import type { Connections } from "@/components/channel-form";
import { AdvancedSettings, BasicSettings } from "@/components/settings-form";
import { Page, useMe } from "@/components/shell";
import { Badge, Button, buttonClass, Confirm, Dialog, Failed, Field, Input, Notice, Panel, TabPanel, Tabs, type Tone } from "@/components/ui";
import { api, refresh } from "@/lib/api";
import { ago, clock, cn, plural, sentence } from "@/lib/format";
import { DEFAULTS } from "@/lib/options";
import type { Integration, ProjectSettings } from "@/lib/types";

const TABS = [["integrations", "Integrations"], ["defaults", "Video defaults"], ["limits", "Studio and limits"], ["publishing", "Publishing"], ["billing", "Plan and billing"]].map(([value, label]) => ({ value, label }));

export default function SettingsPage() {
  return <Suspense><Settings /></Suspense>;
}

function Settings() {
  const params = useSearchParams();
  const router = useRouter();
  const tab = params.get("tab") ?? "integrations";
  return (
    <Page narrow title="Settings">
      <Tabs value={tab} onChange={(v) => router.replace(`/settings?tab=${v}`, { scroll: false })} tabs={TABS}>
        <TabPanel value="integrations" className="pt-6"><Integrations /></TabPanel>
        <TabPanel value="defaults" className="pt-6"><Defaults /></TabPanel>
        <TabPanel value="limits" className="pt-6"><Limits /></TabPanel>
        <TabPanel value="publishing" className="pt-6"><Publishing connected={params.get("connected") === "1"} error={params.get("error")} /></TabPanel>
        <TabPanel value="billing" className="pt-6"><Billing paid={params.get("paid") === "1"} /></TabPanel>
      </Tabs>
    </Page>
  );
}

const STATE: Record<Integration["state"], [string, Tone]> = { off: ["Not connected", "neutral"], unverified: ["Not tested yet", "lamp"], working: ["Working", "good"], error: ["Failing", "bad"] };
const CAP: Record<string, string> = { reasoning: "Research and writing", video: "Footage", image: "Still images", voice: "Voice", music: "Music", sfx: "Sound effects", stock_video: "Stock footage", stock_image: "Stock photos", transcribe: "Transcription" };

function Integrations() {
  const q = useQuery<{ items: Integration[] }>({ queryKey: ["/integrations"] });
  const [editing, setEditing] = useState<Integration | null>(null);
  const [key, setKey] = useState("");
  const done = () => refresh("/integrations", "/dashboard", "/voices", "/estimate");
  const verify = useMutation({
    mutationFn: (id: string) => api<{ ok: boolean; message: string }>(`/integrations/${id}/verify`, "POST"),
    onSuccess: (r) => (r.ok ? toast.success(r.message) : toast.error(r.message)), onSettled: done,
  });
  const save = useMutation({
    mutationFn: async (id: string) => { await api(`/integrations/${id}`, "PUT", { key }); return id; },
    onSuccess: (id) => { setEditing(null); setKey(""); verify.mutate(id); }, onError: () => {},
  });
  if (q.error && !q.data) return <Failed error={q.error} />;
  if (!q.data) return <div className="skeleton h-96 rounded-xl" />;
  return (
    <>
      <p className="mb-5 max-w-2xl text-muted">Keys are encrypted and never shown again. “Working” means a real call succeeded from this studio, not only that a key was saved.</p>
      <Panel className="divide-y divide-line">
        {q.data.items.map((i) => (
          <div key={i.id} className="flex flex-wrap items-start gap-x-6 gap-y-3 p-5">
            <div className="min-w-0 flex-1 basis-80">
              <p className="flex flex-wrap items-center gap-2 font-semibold">{i.name}<Badge tone={STATE[i.state][1]}>{STATE[i.state][0]}</Badge></p>
              <p className="mt-0.5 text-muted">{i.summary}</p>
              <p className="mt-2 text-[13px] text-faint">{i.capabilities.map((c) => CAP[c] ?? c).join(", ")}. {i.pricing.replace(/\.$/, "")}. {i.commercial}</p>
              {i.state === "working" && i.last_ok_at && <p className="mt-1 text-xs text-faint">Last worked {ago(i.last_ok_at)}</p>}
              {i.last_error && <p className="mt-1 text-[13px] text-bad">{i.last_error}</p>}
              {i.evidence === "contract" && i.state !== "working" && <p className="mt-1 text-xs text-faint">Built and tested against the provider&apos;s published API, but not yet with a live account.</p>}
            </div>
            <div className="flex items-center gap-2">
              {i.hint && <span className="tnum font-mono text-xs text-faint">{i.hint}</span>}
              {i.source === "platform" && <span className="text-xs text-faint">Server key</span>}
              {i.state !== "off" && <Button size="sm" busy={verify.isPending && verify.variables === i.id} onClick={() => verify.mutate(i.id)}>Test</Button>}
              {i.needs_key && <Button size="sm" variant={i.state === "off" ? "primary" : "secondary"} onClick={() => { setKey(""); setEditing(i); }}><KeyRound />{i.source === "own" ? "Replace key" : "Add key"}</Button>}
              {i.source === "own" && <Button size="icon" variant="ghost" aria-label={`Remove ${i.name} key`} onClick={() => api(`/integrations/${i.id}`, "DELETE").then(done).catch((e) => toast.error(e.message))}><Trash2 /></Button>}
            </div>
          </div>
        ))}
      </Panel>
      <Dialog open={!!editing} onOpenChange={() => setEditing(null)} title={`${editing?.name ?? ""} API key`} description={editing?.pricing}>
        {editing && (
          <form className="space-y-4" onSubmit={(e) => { e.preventDefault(); save.mutate(editing.id); }}>
            <Field label="Key" hint={<a className="inline-flex items-center gap-1 underline underline-offset-2 hover:text-fg" href={editing.key_url} target="_blank" rel="noreferrer">Get a key<ExternalLink className="size-3" /></a>}>{(id) => <Input id={id} type="password" autoComplete="off" required minLength={8} value={key} onChange={(e) => setKey(e.target.value)} />}</Field>
            {save.error && <Notice tone="bad">{save.error.message}</Notice>}
            <Button type="submit" variant="primary" className="w-full" busy={save.isPending}>Save and test</Button>
          </form>
        )}
      </Dialog>
    </>
  );
}

function Defaults() {
  const me = useMe();
  const [v, setV] = useState<ProjectSettings>({ ...DEFAULTS, ...me.workspace.defaults });
  const save = useMutation({ mutationFn: () => api("/workspace", "PATCH", { defaults: v }), onSuccess: () => { refresh("/auth/me"); toast.success("Defaults saved"); } });
  return (
    <div className="space-y-8">
      <p className="text-muted">New videos and channels start from these. You can change them each time.</p>
      <BasicSettings value={v} onChange={setV} />
      <div className="border-t pt-7"><AdvancedSettings value={v} onChange={setV} /></div>
      <Button variant="primary" busy={save.isPending} onClick={() => save.mutate()}>Save defaults</Button>
    </div>
  );
}

function Limits() {
  const { workspace: w } = useMe();
  const [name, setName] = useState(w.name);
  const [limit, setLimit] = useState(String(w.monthly_budget_usd));
  const save = useMutation({ mutationFn: () => api("/workspace", "PATCH", { name, monthly_budget_usd: Number(limit) }), onSuccess: () => { refresh("/auth/me", "/dashboard", "/usage"); toast.success("Saved"); } });
  return (
    <form className="max-w-sm space-y-5" onSubmit={(e) => { e.preventDefault(); save.mutate(); }}>
      <Field label="Studio name">{(id) => <Input id={id} required maxLength={120} value={name} onChange={(e) => setName(e.target.value)} />}</Field>
      <Field label="Monthly provider spend limit (US$)" hint="Production pauses before a call that would go over it. Each video also has its own limit.">{(id) => <Input id={id} type="number" min={0} max={100000} step="1" required value={limit} onChange={(e) => setLimit(e.target.value)} />}</Field>
      <Button type="submit" variant="primary" busy={save.isPending}>Save</Button>
    </form>
  );
}

function Publishing({ connected, error }: { connected: boolean; error: string | null }) {
  const q = useQuery<Connections>({ queryKey: ["/publishing/connections"] });
  if (!q.data) return q.error ? <Failed error={q.error} /> : <div className="skeleton h-32 rounded-xl" />;
  return (
    <div className="space-y-5">
      {connected && <Notice>YouTube is connected.</Notice>}
      {error && <Notice tone="bad">{error === "declined" ? "YouTube access was not granted." : "YouTube could not be connected. Try again."}</Notice>}
      <Panel className="p-5">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div className="min-w-0 flex-1 basis-72"><p className="font-semibold">YouTube</p><p className="text-muted">Uploads approved videos and Shorts. Until Google has audited your API project, it keeps every upload private.</p></div>
          {q.data.youtube_configured ? <a href="/api/publishing/youtube/connect" className={buttonClass("primary")}>Connect a channel</a> : <Badge>Not set up on this server</Badge>}
        </div>
        {!q.data.youtube_configured && <p className="mt-3 text-[13px] text-faint">The server needs RF_YOUTUBE_CLIENT_ID and RF_YOUTUBE_CLIENT_SECRET. The setup guide explains how to get them.</p>}
        {q.data.items.map((c) => (
          <div key={c.id} className="mt-4 flex items-center justify-between border-t pt-4"><span>{c.name}</span>
            <Confirm title={`Disconnect ${c.name}?`} body="Channels that publish to it will only prepare videos." action="Disconnect" onConfirm={async () => { await api(`/publishing/connections/${c.id}`, "DELETE"); await refresh("/publishing", "/channels"); }}>{(o) => <Button size="sm" variant="danger" onClick={o}>Disconnect</Button>}</Confirm>
          </div>
        ))}
      </Panel>
      <p className="text-[13px] text-faint">TikTok and Instagram uploads are not built. Download the file and post it from their apps.</p>
    </div>
  );
}

type BillingData = {
  enabled: boolean; payments_ready: boolean; plan: string; plan_status: string; credits: number; has_customer: boolean; can_topup: boolean;
  plans: { id: string; name: string; price_usd: number; credits: number; max_seconds: number; max_resolution: string; channels: number; concurrent: number; available: boolean }[];
  ledger: { id: number; kind: string; amount: number; balance: number; note: string; at: string }[];
};

function Billing({ paid }: { paid: boolean }) {
  const q = useQuery<BillingData>({ queryKey: ["/billing"], refetchInterval: paid ? 4000 : false });
  const go = useMutation({ mutationFn: (item: string) => api<{ url: string }>(item === "portal" ? "/billing/portal" : "/billing/checkout", "POST", item === "portal" ? undefined : { item }), onSuccess: ({ url }) => window.location.assign(url) });
  const b = q.data;
  if (!b) return q.error ? <Failed error={q.error} /> : <div className="skeleton h-72 rounded-xl" />;
  const subscribed = b.plan !== "trial";
  return (
    <div className="space-y-8">
      {!b.enabled && <Notice>Billing is off on this server, so credits are not charged. Provider spend is still tracked and capped. These are the plans customers will see.</Notice>}
      {paid && <Notice>Thank you. Credits appear here as soon as Stripe confirms the payment.</Notice>}
      {b.plan_status === "past_due" && <Notice tone="bad">Your last payment failed. Update your card to keep your plan.</Notice>}
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div><p className="tnum text-3xl font-semibold">{b.credits.toLocaleString("en-US")}</p><p className="text-muted">credits. One credit is one US cent of production.</p></div>
        <div className="flex gap-2">
          {b.can_topup && <Button busy={go.isPending && go.variables === "topup"} onClick={() => go.mutate("topup")}>Add 1,000 credits, $10</Button>}
          {b.has_customer && <Button busy={go.isPending && go.variables === "portal"} onClick={() => go.mutate("portal")}>Manage billing</Button>}
        </div>
      </div>
      <Panel className="overflow-x-auto">
        <table className="w-full min-w-[640px] text-[13px]">
          <thead><tr className="align-bottom"><th className="w-36" />{b.plans.map((p) => <th key={p.id} className="p-4 text-left"><span className={cn("block text-sm font-semibold", p.id === b.plan && "text-lamp")}>{p.name}</span><span className="tnum font-normal text-muted">{p.price_usd ? `$${p.price_usd} a month` : "Free"}</span></th>)}</tr></thead>
          <tbody>
            {([["Credits", (p) => `${p.credits.toLocaleString("en-US")}${p.price_usd ? " a month" : " once"}`], ["Longest video", (p) => clock(p.max_seconds)], ["Top resolution", (p) => (p.max_resolution === "2160p" ? "4K" : p.max_resolution)], ["Channels", (p) => p.channels], ["At the same time", (p) => plural(p.concurrent, "video")]] as [string, (p: BillingData["plans"][0]) => React.ReactNode][]).map(([k, f]) => (
              <tr key={k} className="border-t"><th className="px-4 py-2.5 text-left font-normal text-faint">{k}</th>{b.plans.map((p) => <td key={p.id} className="tnum px-4 py-2.5">{f(p)}</td>)}</tr>
            ))}
            <tr className="border-t"><td />{b.plans.map((p) => <td key={p.id} className="p-4">{p.id === b.plan ? <Badge tone="lamp">Your plan</Badge> : p.available && b.payments_ready && <Button size="sm" busy={go.isPending && go.variables === p.id} onClick={() => go.mutate(subscribed ? "portal" : p.id)}>{subscribed ? "Change plan" : "Choose"}</Button>}</td>)}</tr>
          </tbody>
        </table>
      </Panel>
      <section>
        <h2 className="mb-3 font-semibold">Credit history</h2>
        <ul className="divide-y divide-line text-[13px]">
          {b.ledger.map((e) => <li key={e.id} className="grid grid-cols-[minmax(0,1fr)_auto_5rem] gap-4 py-2"><span className="truncate">{e.note || sentence(e.kind)}</span><span className="text-faint">{ago(e.at)}</span><span className={cn("tnum text-right", e.amount > 0 && "text-good")}>{e.amount > 0 && "+"}{e.amount.toLocaleString("en-US")}</span></li>)}
        </ul>
      </section>
    </div>
  );
}
