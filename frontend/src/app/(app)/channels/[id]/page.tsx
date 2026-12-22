"use client";
import { useMutation, useQuery } from "@tanstack/react-query";
import { FileText, Plus, Sparkles, Trash2, Zap } from "lucide-react";
import Link from "next/link";
import { useParams, useRouter } from "next/navigation";
import { useState } from "react";
import { toast } from "sonner";
import { ChannelForm, scheduleText } from "@/components/channel-form";
import { Page } from "@/components/shell";
import { Badge, Button, Confirm, Dialog, Failed, Field, Input, Notice, Panel, TabPanel, Tabs, Textarea } from "@/components/ui";
import { api, refresh } from "@/lib/api";
import { when } from "@/lib/format";
import type { ChannelDetail } from "@/lib/types";

export default function ChannelPage() {
  const { id } = useParams<{ id: string }>();
  const router = useRouter();
  const [tab, setTab] = useState("topics");
  const [adding, setAdding] = useState(false);
  const [t, setT] = useState({ title: "", angle: "", script: "" });
  const q = useQuery<ChannelDetail>({ queryKey: [`/channels/${id}`], refetchInterval: (s) => (s.state.data?.planning ? 2000 : false) });
  const post = (path: string) => api(`/channels/${id}${path}`, "POST").then(() => refresh("/channels", "/dashboard"));
  const add = useMutation({ mutationFn: () => api(`/channels/${id}/topics`, "POST", { ...t, script: t.script || null }), onSuccess: () => { setT({ title: "", angle: "", script: "" }); setAdding(false); refresh("/channels"); } });
  const suggest = useMutation({ mutationFn: () => post("/topics/suggest") });
  const produce = useMutation({ mutationFn: () => post("/produce"), onSuccess: () => toast.success("Starting the next video") });
  const c = q.data;
  if (q.error && !c) return <Page title="Channel"><Failed error={q.error} /></Page>;
  if (!c) return <Page title="Channel"><div className="skeleton h-60 rounded-xl" /></Page>;
  const open = c.topics.filter((x) => !x.project_id);
  const done = c.topics.filter((x) => x.project_id);
  return (
    <Page narrow title={c.name} intro={`${c.niche}. ${scheduleText(c)}.`} actions={<Button variant="primary" busy={produce.isPending || c.planning} onClick={() => produce.mutate()}><Zap />Make the next video now</Button>}>
      {c.last_error && <Notice tone="bad" className="mb-6">{c.last_error}</Notice>}
      <Tabs value={tab} onChange={setTab} tabs={[{ value: "topics", label: "Topics" }, { value: "schedule", label: "Upcoming" }, { value: "settings", label: "Channel settings" }]}>
        <TabPanel value="topics" className="space-y-6 pt-6">
          <div className="flex flex-wrap items-center gap-2">
            <Button onClick={() => setAdding(true)}><Plus />Add a topic</Button>
            <Button busy={suggest.isPending || c.planning} onClick={() => suggest.mutate()}><Sparkles />Suggest topics</Button>
          </div>
          {open.length ? (
            <Panel className="divide-y divide-line">
              {open.map((x, i) => (
                <div key={x.id} className="flex items-start gap-4 px-4 py-3">
                  <span className="tnum pt-0.5 text-[13px] text-faint">{i + 1}</span>
                  <div className="min-w-0 flex-1"><p className="font-medium">{x.title}{x.has_script && <Badge className="ml-2"><FileText />Script</Badge>}</p>{x.angle && <p className="text-[13px] text-muted">{x.angle}</p>}</div>
                  <Button variant="ghost" size="icon" aria-label={`Remove ${x.title}`} onClick={() => api(`/channels/${id}/topics/${x.id}`, "DELETE").then(() => refresh("/channels")).catch((e) => toast.error(e.message))}><Trash2 /></Button>
                </div>
              ))}
            </Panel>
          ) : <p className="text-muted">No topics waiting. With Claude connected, the channel finds its own; otherwise add them here.</p>}
          {done.length > 0 && <section><h2 className="mb-2 font-semibold">Already made</h2><ul className="space-y-1.5">{done.map((x) => <li key={x.id}><Link href={`/projects/${x.project_id}`} className="text-muted hover:text-fg hover:underline">{x.title}</Link></li>)}</ul></section>}
        </TabPanel>
        <TabPanel value="schedule" className="pt-6">
          {!c.active && <Notice className="mb-5">The channel is off, so these slots are only a preview.</Notice>}
          <ol className="space-y-3">{c.upcoming.map((at, i) => <li key={at} className="flex flex-wrap gap-x-6"><span className="tnum w-56 font-medium">{when(at, c.timezone)}</span><span className="text-muted">{open[i]?.title ?? "Topic to be decided"}</span></li>)}</ol>
          {!c.upcoming.length && <p className="text-muted">Pick publishing days in the channel settings.</p>}
        </TabPanel>
        <TabPanel value="settings" className="space-y-10 pt-6">
          <ChannelForm key={c.id} channel={c} onDone={() => toast.success("Channel saved")} />
          <Confirm title="Delete this channel?" body="Its topics and schedule are removed. Videos it already made stay in your library." action="Delete channel" onConfirm={async () => { await api(`/channels/${id}`, "DELETE"); router.replace("/channels"); refresh("/channels"); }}>{(o) => <Button variant="danger" onClick={o}><Trash2 />Delete channel</Button>}</Confirm>
        </TabPanel>
      </Tabs>
      <Dialog open={adding} onOpenChange={setAdding} title="Add a topic">
        <form className="space-y-4" onSubmit={(e) => { e.preventDefault(); add.mutate(); }}>
          <Field label="Topic">{(i) => <Input id={i} required minLength={3} maxLength={200} value={t.title} onChange={(e) => setT({ ...t, title: e.target.value })} />}</Field>
          <Field label="Angle">{(i) => <Textarea id={i} rows={2} maxLength={1000} value={t.angle} onChange={(e) => setT({ ...t, angle: e.target.value })} />}</Field>
          <Field label="Finished script" hint="Optional. With a script, the video needs no AI provider.">{(i) => <Textarea id={i} rows={5} maxLength={40000} value={t.script} onChange={(e) => setT({ ...t, script: e.target.value })} className="font-mono text-[13px]" />}</Field>
          <Button type="submit" variant="primary" className="w-full" busy={add.isPending}>Add topic</Button>
        </form>
      </Dialog>
    </Page>
  );
}
