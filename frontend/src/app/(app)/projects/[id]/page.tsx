"use client";
import { useMutation, useQuery } from "@tanstack/react-query";
import { ArrowLeft, Clapperboard, Download, MoreHorizontal, Pencil, Play, Send, Square, Trash2 } from "lucide-react";
import Link from "next/link";
import { useParams, useRouter } from "next/navigation";
import { useMemo, useRef, useState } from "react";
import { toast } from "sonner";
import { StatusBadge } from "@/components/project-card";
import { Button, buttonClass, Confirm, Dialog, Failed, Field, Input, Menu, Notice, TabPanel, Tabs } from "@/components/ui";
import { projectAction, WorkContext, type Work } from "@/components/workspace/context";
import { SceneInspector } from "@/components/workspace/inspector";
import { ActivityPanel, ExportPanel, MixPanel, QualityPanel, ResearchPanel, ScriptPanel } from "@/components/workspace/panels";
import { Player } from "@/components/workspace/player";
import { Timeline } from "@/components/workspace/timeline";
import { api, fileUrl, refresh } from "@/lib/api";
import type { Project } from "@/lib/types";

export default function ProjectPage() {
  const { id } = useParams<{ id: string }>();
  const q = useQuery<Project>({
    queryKey: [`/projects/${id}`],
    refetchInterval: (s) => { const p = s.state.data; return p && (p.status === "running" || Object.keys(p.active_jobs).length) ? 1500 : false; },
  });
  if (q.error && !q.data) return <div className="p-10"><Failed error={q.error} retry={() => q.refetch()} /></div>;
  if (!q.data) return <div className="p-8" aria-busy="true"><div className="skeleton h-8 w-72 rounded" /><div className="skeleton mt-6 h-[60vh] rounded-xl" /></div>;
  return <Workspace p={q.data} />;
}

function Workspace({ p }: { p: Project }) {
  const router = useRouter();
  const [selectedId, setSelected] = useState<string | null>(null);
  const [tab, setTab] = useState(p.status === "review" && p.stage === "script" ? "script" : "scenes");
  const [renaming, setRenaming] = useState(false);
  const [title, setTitle] = useState(p.title);
  const [budget, setBudget] = useState(String(Math.ceil(p.budget_usd * 1.5)));
  const video = useRef<HTMLVideoElement>(null);
  const act = useMemo(() => projectAction(p.id), [p.id]);
  const work = useMemo<Work>(() => {
    const seek = (t: number) => { if (video.current) video.current.currentTime = Math.max(0, Math.min(t, video.current.duration || t)); };
    return {
      p, act, video, seek, locked: p.status === "running", selected: p.scenes.find((s) => s.id === selectedId),
      select: (id, jump) => {
        setSelected(id);
        if (id) setTab("scenes");
        const s = p.scenes.find((x) => x.id === id);
        if (jump && s) seek(s.start + Math.min(0.6, s.seconds / 3));
      },
    };
  }, [p, act, selectedId]);
  const run = useMutation({ mutationFn: ([path, body]: [string, unknown?]) => act(path, "POST", body) });
  const prepare = useMutation({ mutationFn: () => act("/publications"), onSuccess: () => { refresh("/publications"); router.push("/publishing"); } });
  const master = p.exports.find((e) => e.is_master);
  const overBudget = p.status === "paused" && /budget/i.test(p.error ?? "");
  const issues = p.qa?.findings.length ?? 0;
  const busy = Object.keys(p.active_jobs).length > 0;

  return (
    <WorkContext value={work}>
      <div className="flex flex-col lg:h-dvh">
        <header className="flex shrink-0 flex-wrap items-center gap-x-3 gap-y-2 border-b px-4 py-2.5">
          <Link href="/library" aria-label="Back to library" className={buttonClass("ghost", "icon")}><ArrowLeft /></Link>
          <h1 className="min-w-0 max-w-[40ch] flex-1 truncate font-semibold sm:flex-none">{p.title}</h1>
          <StatusBadge status={p.status} stage={p.stage} />
          <div className="ml-auto flex items-center gap-2">
            {p.status === "running" && (
              <Confirm title="Stop production?" body="Finished scenes are kept and you can continue later. Clips already ordered from a provider are still charged." action="Stop" onConfirm={() => act("/cancel").then(() => {})}>
                {(open) => <Button onClick={open}><Square />Stop</Button>}
              </Confirm>
            )}
            {p.status === "review" && <Button variant="primary" busy={run.isPending} onClick={() => run.mutate(["/resume"])}>Approve and continue</Button>}
            {["paused", "failed", "cancelled", "draft"].includes(p.status) && !overBudget && <Button variant="primary" busy={run.isPending} onClick={() => run.mutate(["/resume"])}><Play />Continue</Button>}
            {p.status === "complete" && p.needs_render && <Button variant="primary" busy={run.isPending || busy} onClick={() => run.mutate(["/rerun", { stage: "edit" }])}><Clapperboard />Render changes</Button>}
            {p.status === "complete" && !p.needs_render && master?.video_asset_id && <a className={buttonClass("primary")} href={fileUrl(master.video_asset_id, true)} download><Download />Download</a>}
            <Confirm title="Delete this video?" body="The film, every take and the project are removed for good." action="Delete video" onConfirm={async () => { await api(`/projects/${p.id}`, "DELETE"); refresh("/dashboard", "/library", "/projects?"); router.replace("/library"); }}>
              {(open) => (
                <Menu trigger={<Button variant="ghost" size="icon" aria-label="More actions"><MoreHorizontal /></Button>} items={[
                  { label: "Rename", icon: <Pencil />, onSelect: () => { setTitle(p.title); setRenaming(true); } },
                  p.status === "complete" && { label: "Prepare to publish", icon: <Send />, onSelect: () => prepare.mutate(), disabled: p.needs_render },
                  { label: "Delete video", icon: <Trash2 />, onSelect: open, danger: true },
                ]} />
              )}
            </Confirm>
          </div>
        </header>
        {p.error && p.status !== "running" && (
          <div className="shrink-0 px-4 pt-3">
            <Notice tone={p.status === "failed" ? "bad" : "lamp"} action={overBudget && (
              <form className="flex items-center gap-2" onSubmit={(e) => { e.preventDefault(); run.mutate(["/resume", { budget_usd: Number(budget) }]); }}>
                <label className="flex items-center gap-2">New limit $<Input type="number" min={p.budget_usd} max={1000} step="0.5" value={budget} onChange={(e) => setBudget(e.target.value)} className="h-8 w-20" /></label>
                <Button type="submit" size="sm" variant="primary" busy={run.isPending}>Raise and continue</Button>
              </form>
            )}>{p.error}</Notice>
          </div>
        )}
        {p.status === "review" && <div className="shrink-0 px-4 pt-3"><Notice>{p.stage === "script" ? "Read the script and change anything you like. Nothing is generated until you approve." : "Check the shot list and change anything you like. Pictures are made after you approve."}</Notice></div>}
        <div className="grid min-h-0 flex-1 lg:grid-cols-[minmax(0,1fr)_380px]">
          <section aria-label="Preview" className="h-[62vh] min-h-0 p-4 lg:h-auto"><Player /></section>
          <Tabs value={tab} onChange={setTab} className="flex min-h-0 flex-col border-l bg-panel max-lg:border-l-0 max-lg:border-t" tabs={[
            { value: "scenes", label: "Scenes" }, { value: "script", label: "Script" }, { value: "mix", label: "Sound and look" },
            { value: "quality", label: <>Checks{issues > 0 && <span className="tnum ml-1.5 text-lamp">{issues}</span>}</> },
            { value: "exports", label: "Files" }, { value: "sources", label: "Sources" }, { value: "activity", label: "Log" },
          ]}>
            <div className="min-h-0 flex-1 overflow-y-auto">
              <TabPanel value="scenes" className="h-full"><SceneInspector /></TabPanel>
              <TabPanel value="script"><ScriptPanel /></TabPanel>
              <TabPanel value="mix"><MixPanel key={JSON.stringify(p.edit)} /></TabPanel>
              <TabPanel value="quality"><QualityPanel /></TabPanel>
              <TabPanel value="exports"><ExportPanel /></TabPanel>
              <TabPanel value="sources"><ResearchPanel /></TabPanel>
              <TabPanel value="activity"><ActivityPanel /></TabPanel>
            </div>
          </Tabs>
        </div>
        {p.scenes.length > 0 && <Timeline />}
      </div>
      <Dialog open={renaming} onOpenChange={setRenaming} title="Rename video">
        <form className="space-y-4" onSubmit={async (e) => { e.preventDefault(); try { await act("", "PATCH", { title }); setRenaming(false); } catch (x) { toast.error((x as Error).message); } }}>
          <Field label="Title">{(id) => <Input id={id} required maxLength={200} value={title} onChange={(e) => setTitle(e.target.value)} />}</Field>
          <Button type="submit" variant="primary" className="w-full">Save title</Button>
        </form>
      </Dialog>
    </WorkContext>
  );
}
