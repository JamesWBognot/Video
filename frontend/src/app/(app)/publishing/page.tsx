"use client";
import { useMutation, useQuery } from "@tanstack/react-query";
import { Check, Download, ExternalLink, Send, X } from "lucide-react";
import Link from "next/link";
import { useState } from "react";
import { PRIVACY, type Connections } from "@/components/channel-form";
import { Page } from "@/components/shell";
import { Badge, Button, buttonClass, Empty, Failed, Field, Input, Notice, Panel, Select, Textarea, type Tone } from "@/components/ui";
import { api, fileUrl, refresh } from "@/lib/api";
import { when } from "@/lib/format";
import type { Publication } from "@/lib/types";

const STATUS: Record<string, [string, Tone]> = {
  awaiting_approval: ["Waiting for approval", "lamp"], approved: ["Approved", "cool"], publishing: ["Uploading", "lamp"],
  published: ["Published", "good"], failed: ["Failed", "bad"], rejected: ["Turned down", "neutral"],
};

export default function PublishingPage() {
  const q = useQuery<{ items: Publication[] }>({ queryKey: ["/publications"], refetchInterval: (s) => (s.state.data?.items.some((p) => p.status === "publishing" || p.status === "approved") ? 4000 : 30_000) });
  const conns = useQuery<Connections>({ queryKey: ["/publishing/connections"] });
  const open = q.data?.items.filter((p) => ["awaiting_approval", "failed"].includes(p.status)) ?? [];
  const rest = q.data?.items.filter((p) => !open.includes(p)) ?? [];
  return (
    <Page narrow title="Publishing" intro="Nothing leaves this studio until you approve it.">
      {q.error && !q.data ? <Failed error={q.error} /> : !q.data ? <div className="skeleton h-60 rounded-xl" /> : !q.data.items.length ? (
        <Empty icon={<Send />} title="Nothing waiting">Channel videos arrive here when they finish. You can also choose “Prepare to publish” on any finished video.</Empty>
      ) : (
        <div className="space-y-8">
          {open.map((p) => <Review key={p.id} p={p} conns={conns.data} />)}
          {rest.length > 0 && (
            <section>
              <h2 className="mb-3 font-semibold">Handled</h2>
              <Panel className="divide-y divide-line">
                {rest.map((p) => (
                  <div key={p.id} className="flex flex-wrap items-center gap-x-4 gap-y-1 px-4 py-3">
                    <Link href={`/projects/${p.project_id}`} className="min-w-0 flex-1 basis-60 truncate font-medium hover:underline">{p.title}</Link>
                    {p.scheduled_for && p.status === "approved" && <span className="text-[13px] text-muted">{when(p.scheduled_for)}</span>}
                    <Badge tone={STATUS[p.status]?.[1]}>{STATUS[p.status]?.[0] ?? p.status}</Badge>
                    {p.external_url && <a href={p.external_url} target="_blank" rel="noreferrer" className={buttonClass("ghost", "sm")}>Watch<ExternalLink /></a>}
                  </div>
                ))}
              </Panel>
            </section>
          )}
        </div>
      )}
    </Page>
  );
}

const local = (iso: string | null) => { if (!iso) return ""; const d = new Date(iso); return new Date(d.getTime() - d.getTimezoneOffset() * 60_000).toISOString().slice(0, 16); };

function Review({ p, conns }: { p: Publication; conns?: Connections }) {
  const [f, setF] = useState({ title: p.title, description: p.description, tags: p.tags.join(", "), privacy: p.privacy, connection_id: p.connection_id ?? "", at: local(p.scheduled_for) });
  const body = () => ({ title: f.title, description: f.description, tags: f.tags.split(",").map((x) => x.trim()).filter(Boolean), privacy: f.privacy, connection_id: f.connection_id || null, scheduled_for: f.at ? new Date(f.at).toISOString() : null });
  const done = () => refresh("/publications", "/dashboard");
  const save = useMutation({ mutationFn: () => api(`/publications/${p.id}`, "PATCH", body()), onSuccess: done });
  const approve = useMutation({ mutationFn: async () => { await api(`/publications/${p.id}`, "PATCH", body()); await api(`/publications/${p.id}/approve`, "POST"); }, onSettled: done, onError: () => {} });
  const reject = useMutation({ mutationFn: () => api(`/publications/${p.id}/reject`, "POST"), onSuccess: done });
  const none = conns && !conns.items.length;
  return (
    <Panel className="grid gap-6 p-5 md:grid-cols-[240px_minmax(0,1fr)]">
      <div className="space-y-3">
        {p.video_asset_id && <video controls preload="none" poster={p.poster_asset_id ? fileUrl(p.poster_asset_id) : undefined} src={fileUrl(p.video_asset_id)} className="max-h-[420px] w-full rounded-lg bg-black" />}
        <div className="flex flex-wrap gap-2"><Badge tone={STATUS[p.status][1]}>{STATUS[p.status][0]}</Badge>{p.qa_passed === false && <Badge tone="bad">Checks found problems</Badge>}</div>
        <Link href={`/projects/${p.project_id}`} className={buttonClass("secondary", "sm", "w-full")}>Open in the workspace</Link>
      </div>
      <div className="space-y-4">
        {p.error && <Notice tone="bad">{p.error}</Notice>}
        {p.stale && <Notice tone="lamp">This video was edited after its last render. Render it again before approving.</Notice>}
        <Field label="Title" aside={`${f.title.length}/100`}>{(id) => <Input id={id} maxLength={100} value={f.title} onChange={(e) => setF({ ...f, title: e.target.value })} />}</Field>
        <Field label="Description">{(id) => <Textarea id={id} rows={5} maxLength={5000} value={f.description} onChange={(e) => setF({ ...f, description: e.target.value })} />}</Field>
        <Field label="Tags" hint="Separate with commas.">{(id) => <Input id={id} value={f.tags} onChange={(e) => setF({ ...f, tags: e.target.value })} />}</Field>
        <div className="grid gap-4 sm:grid-cols-3">
          <Field label="Account">{(id) => <Select id={id} disabled={none} value={f.connection_id} options={[{ value: "", label: none ? "None connected" : "Choose an account" }, ...(conns?.items ?? []).map((c) => ({ value: c.id, label: c.name }))]} onChange={(v) => setF({ ...f, connection_id: v })} />}</Field>
          <Field label="Visibility">{(id) => <Select id={id} value={f.privacy} options={PRIVACY} onChange={(v) => setF({ ...f, privacy: v as Publication["privacy"] })} />}</Field>
          <Field label="When" hint={f.at ? undefined : "Empty: as soon as you approve."}>{(id) => <Input id={id} type="datetime-local" value={f.at} onChange={(e) => setF({ ...f, at: e.target.value })} />}</Field>
        </div>
        {none && <Notice action={<Link href="/settings?tab=publishing" className={buttonClass("secondary", "sm")}>Connect YouTube</Link>}>No account is connected. You can still download the video and upload it yourself.</Notice>}
        {approve.error && <Notice tone="bad">{approve.error.message}</Notice>}
        <div className="flex flex-wrap gap-2 border-t pt-4">
          <Button variant="primary" disabled={!f.connection_id || p.stale} busy={approve.isPending} onClick={() => approve.mutate()}><Check />{f.at && new Date(f.at) > new Date() ? "Approve and schedule" : "Approve and publish"}</Button>
          <Button busy={save.isPending} onClick={() => save.mutate()}>Save</Button>
          {p.video_asset_id && <a className={buttonClass()} href={fileUrl(p.video_asset_id, true)} download><Download />Download</a>}
          <Button variant="ghost" className="ml-auto" busy={reject.isPending} onClick={() => reject.mutate()}><X />Turn down</Button>
        </div>
      </div>
    </Panel>
  );
}
