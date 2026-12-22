"use client";
import { keepPreviousData, useQuery } from "@tanstack/react-query";
import { Download, Images, Library, Search, Volume2 } from "lucide-react";
import Link from "next/link";
import { useDeferredValue, useState } from "react";
import { CardGrid, CardSkeleton, Poster, StatusBadge } from "@/components/project-card";
import { Page } from "@/components/shell";
import { Badge, Button, buttonClass, Dialog, Empty, Failed, Input, Panel, Select, TabPanel, Tabs } from "@/components/ui";
import { fileUrl } from "@/lib/api";
import { ago, bytes, clock, provider, sentence, usd } from "@/lib/format";
import type { Asset, Card, Export } from "@/lib/types";

const STATUS = [["", "All"], ["running", "In production"], ["review", "Waiting for you"], ["complete", "Finished"], ["paused", "Paused"], ["failed", "Failed"], ["cancelled", "Stopped"]].map(([value, label]) => ({ value, label }));
const KINDS = [["", "Everything"], ["image", "Pictures"], ["video", "Clips"], ["voice", "Voice lines"], ["music", "Music"], ["sfx", "Sound effects"]].map(([value, label]) => ({ value, label }));
const PAGE = 24;

export default function LibraryPage() {
  const [tab, setTab] = useState("videos");
  return (
    <Page title="Library">
      <Tabs value={tab} onChange={setTab} tabs={[{ value: "videos", label: "Videos" }, { value: "assets", label: "Assets" }, { value: "exports", label: "Export history" }]}>
        <TabPanel value="videos" className="pt-6"><Videos /></TabPanel>
        <TabPanel value="assets" className="pt-6"><Assets /></TabPanel>
        <TabPanel value="exports" className="pt-6"><Exports /></TabPanel>
      </Tabs>
    </Page>
  );
}

function Pager({ total, offset, set }: { total: number; offset: number; set: (n: number) => void }) {
  if (total <= PAGE) return null;
  return (
    <div className="mt-8 flex items-center justify-center gap-3 text-muted">
      <Button size="sm" disabled={offset === 0} onClick={() => set(offset - PAGE)}>Newer</Button>
      <span className="tnum text-[13px]">{offset + 1} to {Math.min(total, offset + PAGE)} of {total}</span>
      <Button size="sm" disabled={offset + PAGE >= total} onClick={() => set(offset + PAGE)}>Older</Button>
    </div>
  );
}

function Videos() {
  const [text, setText] = useState("");
  const [status, setStatus] = useState("");
  const [offset, setOffset] = useState(0);
  const term = useDeferredValue(text);
  const q = useQuery<{ items: Card[]; total: number }>({
    queryKey: [`/projects?${new URLSearchParams({ q: term, status, limit: String(PAGE), offset: String(offset) })}`],
    placeholderData: keepPreviousData, refetchInterval: (s) => (s.state.data?.items.some((p) => p.status === "running") ? 4000 : false),
  });
  return (
    <>
      <div className="mb-6 flex flex-wrap gap-3">
        <div className="relative w-full max-w-xs"><Search className="pointer-events-none absolute left-3 top-2.5 size-4 text-faint" /><Input aria-label="Search videos" placeholder="Search titles" value={text} onChange={(e) => { setText(e.target.value); setOffset(0); }} className="pl-9" /></div>
        <Select label="Status" className="w-44" value={status} options={STATUS} onChange={(v) => { setStatus(v); setOffset(0); }} />
      </div>
      {q.error && !q.data ? <Failed error={q.error} retry={() => q.refetch()} /> : !q.data ? <CardSkeleton n={8} /> : q.data.items.length ? <><CardGrid items={q.data.items} /><Pager total={q.data.total} offset={offset} set={setOffset} /></> : (
        <Empty icon={<Library />} title={text || status ? "Nothing matches" : "No videos yet"} action={!text && !status && <Link href="/new" className={buttonClass("primary")}>Make the first one</Link>}>{text || status ? "Try another search or status." : null}</Empty>
      )}
    </>
  );
}

function Assets() {
  const [kind, setKind] = useState("");
  const [offset, setOffset] = useState(0);
  const [open, setOpen] = useState<Asset | null>(null);
  const q = useQuery<{ items: Asset[]; total: number }>({ queryKey: [`/assets?${new URLSearchParams({ kind, limit: String(PAGE), offset: String(offset) })}`], placeholderData: keepPreviousData });
  return (
    <>
      <Select label="Asset type" className="mb-6 w-44" value={kind} options={KINDS} onChange={(v) => { setKind(v); setOffset(0); }} />
      {q.error && !q.data ? <Failed error={q.error} /> : !q.data ? <CardSkeleton n={8} /> : !q.data.items.length ? <Empty icon={<Images />} title="No assets here">Pictures, clips, voice lines and music from your videos collect here.</Empty> : (
        <>
          <div className="grid grid-cols-2 gap-4 sm:grid-cols-3 lg:grid-cols-4 xl:grid-cols-6">
            {q.data.items.map((a) => (
              <button key={a.id} onClick={() => setOpen(a)} className="group min-w-0 text-left">
                <span className="grid aspect-square place-items-center overflow-hidden rounded-lg bg-panel ring-1 ring-inset ring-line group-hover:ring-line-strong">
                  {/* eslint-disable-next-line @next/next/no-img-element */}
                  {a.kind === "image" ? <img src={fileUrl(a.id)} alt="" loading="lazy" className="size-full object-cover" /> : a.kind === "video" ? <video src={`${fileUrl(a.id)}#t=0.5`} preload="metadata" muted className="size-full object-cover" /> : <Volume2 className="size-6 text-faint" strokeWidth={1.5} />}
                </span>
                <span className="mt-2 line-clamp-1 text-[13px]">{a.prompt || sentence(a.kind)}</span>
                <span className="text-xs text-faint">{a.seconds ? `${a.seconds.toFixed(1)} s, ` : ""}{ago(a.created_at)}</span>
              </button>
            ))}
          </div>
          <Pager total={q.data.total} offset={offset} set={setOffset} />
        </>
      )}
      <Dialog wide open={!!open} onOpenChange={() => setOpen(null)} title={open ? { image: "Picture", video: "Clip", voice: "Voice line", music: "Music", sfx: "Sound effect" }[open.kind] ?? sentence(open.kind) : ""}>
        {open && (
          <div className="space-y-5">
            {/* eslint-disable-next-line @next/next/no-img-element */}
            {open.kind === "image" ? <img src={fileUrl(open.id)} alt={open.prompt ?? ""} className="mx-auto max-h-[50vh] rounded-lg" /> : open.kind === "video" ? <video src={fileUrl(open.id)} controls className="mx-auto max-h-[50vh] rounded-lg" /> : <audio src={fileUrl(open.id)} controls className="w-full" />}
            {open.prompt && <p className="text-muted">{open.prompt}</p>}
            <dl className="grid grid-cols-2 gap-4 text-[13px] sm:grid-cols-4">
              {([["Made with", `${provider(open.provider)}${open.model ? `, ${open.model}` : ""}`], ["Size", `${open.width ? `${open.width}×${open.height}, ` : ""}${bytes(open.size_bytes)}`], ["Cost", open.cost_usd ? usd(open.cost_usd) : "Free"], ["Licence", open.license?.license ?? open.license?.source ?? "See the provider's terms"]] as const).map(([k, v]) => <div key={k}><dt className="text-faint">{k}</dt><dd className="break-words">{v}</dd></div>)}
            </dl>
            <div className="flex gap-2">
              <a className={buttonClass("primary")} href={fileUrl(open.id, true)} download><Download />Download</a>
              {open.project_id && <Link className={buttonClass()} href={`/projects/${open.project_id}`}>Open {open.project_title ? "its video" : "video"}</Link>}
            </div>
          </div>
        )}
      </Dialog>
    </>
  );
}

function Exports() {
  const q = useQuery<{ items: Export[] }>({ queryKey: ["/exports"] });
  if (q.error && !q.data) return <Failed error={q.error} />;
  if (!q.data) return <div className="skeleton h-40 rounded-xl" />;
  if (!q.data.items.length) return <Empty title="Nothing exported yet">Every finished version is listed here.</Empty>;
  return (
    <Panel className="overflow-x-auto">
      <table className="w-full text-left text-[13px]">
        <thead className="text-faint"><tr>{["Video", "Version", "Length", "Size", "Rendered", ""].map((h) => <th key={h} className="px-4 py-3 font-medium">{h}</th>)}</tr></thead>
        <tbody>
          {q.data.items.map((e) => (
            <tr key={e.id} className="border-t">
              <td className="px-4 py-2.5"><Link href={`/projects/${e.project_id}`} className="flex items-center gap-3 font-medium hover:underline"><Poster id={e.poster_asset_id} className="w-14 shrink-0 rounded" />{e.project_title}</Link></td>
              <td className="whitespace-nowrap px-4 py-2.5">{e.aspect}, {e.resolution}{e.is_master && <Badge className="ml-2">Main</Badge>}</td>
              <td className="tnum px-4 py-2.5">{e.seconds ? clock(e.seconds) : ""}</td>
              <td className="tnum whitespace-nowrap px-4 py-2.5">{e.size_bytes ? bytes(e.size_bytes) : ""}</td>
              <td className="whitespace-nowrap px-4 py-2.5 text-muted">{e.status === "ready" ? ago(e.updated_at) : <StatusBadge status={e.status === "failed" ? "failed" : "running"} />}</td>
              <td className="px-4 py-2.5 text-right">{e.video_asset_id && <a className={buttonClass("secondary", "icon")} aria-label={`Download ${e.project_title}, ${e.aspect}`} href={fileUrl(e.video_asset_id, true)} download><Download /></a>}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </Panel>
  );
}
