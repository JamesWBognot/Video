"use client";
import { useMutation } from "@tanstack/react-query";
import { ArrowRightLeft, ChevronLeft, ChevronRight, ImageUp, Plus, RefreshCw, Trash2, X } from "lucide-react";
import { useEffect, useRef, useState } from "react";
import { toast } from "sonner";
import { Badge, Button, Confirm, Dialog, Field, Input, Notice, Select, Slider, Textarea } from "@/components/ui";
import { fileUrl } from "@/lib/api";
import { clock, cn, provider, sentence, usd } from "@/lib/format";
import { CAMERAS, KIND_LABEL, TEMPLATES, TRANSITIONS } from "@/lib/options";
import type { Motion, Scene, VisualKind } from "@/lib/types";
import { useWork } from "./context";

const opts = (xs: string[]) => xs.map((v) => ({ value: v, label: sentence(v) }));
const BACKDROPS = [{ value: "", label: "Theme default" }, ...opts(["speed", "grid", "particles", "rays", "waves"])];
type Draft = Pick<Scene, "narration" | "visual_kind" | "visual_prompt" | "camera" | "motion" | "overlay" | "sfx" | "transition" | "pause_after" | "clip_in">;
const draftOf = (s: Scene): Draft => ({
  narration: s.narration, visual_kind: s.visual_kind, visual_prompt: s.visual_prompt, camera: s.camera, motion: s.motion, overlay: s.overlay,
  sfx: s.sfx, transition: s.transition, pause_after: s.pause_after, clip_in: s.clip_in,
});

export function SceneInspector() {
  const { selected: s, p, select, act } = useWork();
  const [adding, setAdding] = useState(false);
  if (!p.scenes.length) return <p className="p-5 text-muted">The shot list appears here once the storyboard is done.</p>;
  return (
    <>
      {s ? <Editor key={s.id} s={s} onAdd={() => setAdding(true)} /> : (
        <ol className="p-2">
          {p.scenes.map((x) => (
            <li key={x.id}>
              <button onClick={() => select(x.id, true)} className="grid w-full grid-cols-[3.5rem_minmax(0,1fr)] gap-3 rounded-lg p-2.5 text-left hover:bg-raised">
                <span className="tnum pt-0.5 font-mono text-xs text-faint">{clock(x.start, true)}</span>
                <span className="min-w-0">
                  <span className="line-clamp-2">{x.narration || <span className="text-faint">No narration</span>}</span>
                  <span className="mt-1 flex items-center gap-2 text-xs text-faint">
                    {KIND_LABEL[x.visual_kind]}{x.visual_kind === "motion" && x.motion && `, ${x.motion.template}`}
                    {x.status === "working" && <Badge tone="lamp">Generating</Badge>}
                    {x.status === "failed" && <Badge tone="bad">Failed</Badge>}
                  </span>
                </span>
              </button>
            </li>
          ))}
        </ol>
      )}
      <AddScene open={adding} onOpenChange={setAdding} after={s?.idx ?? p.scenes.length - 1} act={act} />
    </>
  );
}

function AddScene({ open, onOpenChange, after, act }: { open: boolean; onOpenChange: (v: boolean) => void; after: number; act: ReturnType<typeof useWork>["act"] }) {
  const { select } = useWork();
  const [text, setText] = useState("");
  const go = useMutation({
    mutationFn: () => act("/scenes", "POST", { after, narration: text }) as Promise<{ id: string }>,
    onSuccess: ({ id }) => { setText(""); onOpenChange(false); select(id); },
  });
  return (
    <Dialog open={open} onOpenChange={onOpenChange} title={`Add a scene after scene ${after + 1}`} description="It starts as a motion-graphics scene. You can change the picture afterwards.">
      <form onSubmit={(e) => { e.preventDefault(); go.mutate(); }} className="space-y-4">
        <Field label="Narration">{(id) => <Textarea id={id} rows={3} required maxLength={2000} value={text} onChange={(e) => setText(e.target.value)} />}</Field>
        <Button type="submit" variant="primary" busy={go.isPending} className="w-full">Add scene</Button>
      </form>
    </Dialog>
  );
}

function Editor({ s, onAdd }: { s: Scene; onAdd: () => void }) {
  const { p, act, locked, select } = useWork();
  const [d, setD] = useState<Draft>(() => draftOf(s));
  const [note, setNote] = useState("");
  const [takes, setTakes] = useState(false);
  const file = useRef<HTMLInputElement>(null);
  const saved = JSON.stringify(draftOf(s));
  const base = useRef(saved);
  useEffect(() => {  // take server changes unless they would overwrite unsaved typing
    setD((cur) => (JSON.stringify(cur) === base.current ? draftOf(s) : cur));
    base.current = saved;
  }, [saved]); // eslint-disable-line react-hooks/exhaustive-deps
  const dirty = JSON.stringify(d) !== saved;
  const set = <K extends keyof Draft>(k: K, v: Draft[K]) => setD({ ...d, [k]: v });
  const changes = () => Object.fromEntries(Object.entries(d).filter(([k, v]) => JSON.stringify(v) !== JSON.stringify(s[k as keyof Draft])));
  const save = useMutation({ mutationFn: () => act(`/scenes/${s.id}`, "PATCH", changes()) });
  const regen = useMutation({
    mutationFn: async () => { if (dirty) await act(`/scenes/${s.id}`, "PATCH", changes()); await act(`/scenes/${s.id}/regenerate`, "POST", { note: note || null }); },
    onSuccess: () => setNote(""),
  });
  const upload = useMutation({
    mutationFn: (f: File) => { const body = new FormData(); body.append("file", f); return act(`/scenes/${s.id}/upload`, "POST", body); },
    onSuccess: () => toast.success("Your file is on this scene"),
  });
  const asset = p.assets.find((a) => a.id === s.visual_asset_id);
  const options = p.assets.filter((a) => (a.kind === "image" || a.kind === "video") && a.width);
  const generated = ["video", "image", "stock"].includes(d.visual_kind);
  const footage = asset?.kind === "video";

  return (
    <div className="flex min-h-full flex-col">
      <div className="flex items-center gap-1 border-b px-3 py-2">
        <Button variant="ghost" size="icon" aria-label="Previous scene" disabled={s.idx === 0} onClick={() => select(p.scenes[s.idx - 1].id, true)}><ChevronLeft /></Button>
        <span className="tnum text-[13px] font-medium">Scene {s.idx + 1} of {p.scenes.length}</span>
        <Button variant="ghost" size="icon" aria-label="Next scene" disabled={s.idx === p.scenes.length - 1} onClick={() => select(p.scenes[s.idx + 1].id, true)}><ChevronRight /></Button>
        <span className="flex-1" />
        <Button variant="ghost" size="icon" aria-label="Add a scene after this one" title="Add a scene after this one" disabled={locked} onClick={onAdd}><Plus /></Button>
        <Confirm title={`Delete scene ${s.idx + 1}?`} body="Its narration and place in the cut are removed. Pictures stay in your library." action="Delete scene" onConfirm={async () => { select(null); await act(`/scenes/${s.id}`, "DELETE"); }}>
          {(open) => <Button variant="ghost" size="icon" aria-label="Delete scene" title="Delete scene" disabled={locked || p.scenes.length === 1} onClick={open}><Trash2 /></Button>}
        </Confirm>
        <Button variant="ghost" size="icon" aria-label="All scenes" title="All scenes" onClick={() => select(null)}><X /></Button>
      </div>
      <fieldset disabled={locked} className="flex-1 space-y-6 p-4">
        {s.error && <Notice tone="bad">{s.error}</Notice>}
        <Field label="Narration" aside={s.voice_seconds ? `${s.voice_seconds.toFixed(1)} s` : undefined} hint={d.narration !== s.narration ? "Saving records this line again in the same voice." : undefined}>
          {(id) => <Textarea id={id} rows={3} maxLength={2000} value={d.narration} onChange={(e) => set("narration", e.target.value)} />}
        </Field>
        {s.voice_asset_id && <audio key={s.voice_asset_id} controls preload="none" src={fileUrl(s.voice_asset_id)} className="h-9 w-full" />}

        <section className="space-y-4 border-t pt-5">
          <Field label="Picture">{(id) => (
            <Select id={id} disabled={locked} value={d.visual_kind} onChange={(v) => set("visual_kind", v as VisualKind)}
              options={Object.entries(KIND_LABEL).filter(([k]) => k !== "upload" || s.visual_kind === "upload").map(([value, label]) => ({ value, label }))} />
          )}</Field>
          {asset && d.visual_kind !== "motion" && (
            <figure>
              <div className="overflow-hidden rounded-lg bg-black">
                {/* eslint-disable-next-line @next/next/no-img-element */}
                {footage ? <video controls muted preload="metadata" src={fileUrl(asset.id)} className="mx-auto max-h-64" /> : <img src={fileUrl(asset.id)} alt={s.visual_prompt || "Scene picture"} className="mx-auto max-h-64" />}
              </div>
              <figcaption className="mt-1.5 text-xs text-faint">
                {provider(asset.provider)}{asset.cost_usd > 0 && `, ${usd(asset.cost_usd)}`}{s.review?.score && `, reviewed ${s.review.score}/10`}{asset.license?.author && `, by ${asset.license.author} (${asset.license.license})`}
              </figcaption>
            </figure>
          )}
          {generated && (
            <>
              <Field label={d.visual_kind === "stock" ? "Search words" : "Description"}>{(id) => <Textarea id={id} rows={4} maxLength={3000} value={d.visual_prompt} onChange={(e) => set("visual_prompt", e.target.value)} />}</Field>
              <Field label="What should change?" hint="Optional direction for the next take.">{(id) => <Input id={id} maxLength={500} value={note} onChange={(e) => setNote(e.target.value)} placeholder="Lower angle, more spray off the tyres" />}</Field>
              <Button className="w-full" onClick={() => regen.mutate()} busy={regen.isPending || s.status === "working" || (s.status === "planned" && !!p.active_jobs["scene.visual"])} disabled={locked}><RefreshCw />{asset ? "Make another take" : "Make this picture"}</Button>
            </>
          )}
          {d.visual_kind === "motion" && <MotionEditor value={d.motion ?? { template: "statement" }} onChange={(m) => set("motion", m)} locked={locked} />}
          <div className="flex gap-2">
            <Button size="sm" className="flex-1" disabled={locked} busy={upload.isPending} onClick={() => file.current?.click()}><ImageUp />Upload</Button>
            <Button size="sm" className="flex-1" disabled={locked || !options.length} onClick={() => setTakes(true)}><ArrowRightLeft />Swap picture</Button>
            <input ref={file} type="file" hidden accept=".mp4,.mov,.webm,.jpg,.jpeg,.png,.webp" onChange={(e) => { const f = e.target.files?.[0]; if (f) upload.mutate(f); e.target.value = ""; }} />
          </div>
        </section>

        <section className="space-y-4 border-t pt-5">
          {d.visual_kind !== "motion" && (
            <>
              {!footage && <Field label="Camera move">{(id) => <Select id={id} disabled={locked} value={d.camera} options={opts(CAMERAS)} onChange={(v) => set("camera", v)} />}</Field>}
              {footage && <Field label="Start the clip at" aside={`${d.clip_in.toFixed(1)} s`}>{(id) => <Slider id={id} label="Start the clip at" disabled={locked} min={0} max={Math.max(0.1, (asset.seconds ?? 1) - 0.5)} step={0.1} value={d.clip_in} onChange={(v) => set("clip_in", v)} />}</Field>}
              <Field label="On-screen label" hint="Use | for a second line: SILVERSTONE | 13 May 1950">{(id) => <Input id={id} maxLength={120} value={d.overlay ?? ""} onChange={(e) => set("overlay", e.target.value || null)} />}</Field>
            </>
          )}
          <div className="grid grid-cols-2 gap-3">
            <Field label="Transition out">{(id) => <Select id={id} disabled={locked} value={d.transition} options={opts(TRANSITIONS)} onChange={(v) => set("transition", v)} />}</Field>
            <Field label="Pause after" aside={`${d.pause_after.toFixed(1)} s`}>{(id) => <Slider id={id} label="Pause after" disabled={locked} min={0} max={5} step={0.1} value={d.pause_after} onChange={(v) => set("pause_after", v)} />}</Field>
          </div>
          <Field label="Sound effect" hint="Describe it: whoosh, deep impact, riser.">{(id) => <Input id={id} maxLength={200} value={d.sfx ?? ""} onChange={(e) => set("sfx", e.target.value || null)} />}</Field>
        </section>
      </fieldset>
      {dirty && (
        <div className="sticky bottom-0 flex justify-end gap-2 border-t bg-panel p-3">
          <Button onClick={() => setD(draftOf(s))}>Discard</Button>
          <Button variant="primary" disabled={locked} busy={save.isPending} onClick={() => save.mutate()}>Save scene</Button>
        </div>
      )}
      <Dialog open={takes} onOpenChange={setTakes} wide title="Swap picture" description="Everything made or uploaded for this video, including takes the checks turned down.">
        <div className="grid grid-cols-3 gap-3 sm:grid-cols-4">
          {options.map((a) => (
            <button key={a.id} className={cn("overflow-hidden rounded-lg bg-black text-left ring-1 ring-line-strong hover:ring-fg", a.id === s.visual_asset_id && "ring-2 ring-lamp")}
              onClick={async () => { try { await act(`/scenes/${s.id}/use`, "POST", { asset_id: a.id }); setTakes(false); } catch (e) { toast.error((e as Error).message); } }}>
              {/* eslint-disable-next-line @next/next/no-img-element */}
              {a.kind === "image" ? <img src={fileUrl(a.id)} alt={a.prompt ?? ""} loading="lazy" className="aspect-square w-full object-cover" /> : <video src={fileUrl(a.id)} muted preload="metadata" className="aspect-square w-full object-cover" />}
              {a.rejected && <span className="block truncate px-2 py-1 text-xs text-bad" title={a.rejected}>{a.rejected}</span>}
            </button>
          ))}
        </div>
      </Dialog>
    </div>
  );
}

function MotionEditor({ value: m, onChange, locked }: { value: Motion; onChange: (m: Motion) => void; locked: boolean }) {
  const set = (k: keyof Motion, v: unknown) => onChange({ ...m, [k]: v });
  const text = (k: "headline" | "kicker" | "sub" | "emphasis" | "value" | "unit" | "label", label: string, max: number, hint?: string) => (
    <Field label={label} hint={hint}>{(id) => <Input id={id} maxLength={max} value={m[k] ?? ""} onChange={(e) => set(k, e.target.value)} />}</Field>
  );
  const items = m.items ?? [];
  const setItem = (i: number, k: "value" | "label", v: string) => set("items", items.map((x, j) => (j === i ? { ...x, [k]: v } : x)));
  const t = m.template;
  return (
    <div className="space-y-4">
      <div className="grid grid-cols-2 gap-3">
        <Field label="Layout">{(id) => <Select id={id} disabled={locked} value={t} options={opts(TEMPLATES)} onChange={(v) => set("template", v)} />}</Field>
        <Field label="Backdrop">{(id) => <Select id={id} disabled={locked} value={m.backdrop ?? ""} options={BACKDROPS} onChange={(v) => set("backdrop", v)} />}</Field>
      </div>
      {t !== "stat" && text("headline", t === "quote" ? "Quote" : "Headline", 300)}
      {(t === "title" || t === "statement") && text("emphasis", "Highlighted words", 80)}
      {t === "stat" && <div className="grid grid-cols-2 gap-3">{text("value", "Figure", 40)}{text("unit", "Unit", 40)}</div>}
      {t === "stat" && text("label", "What it means", 200)}
      {(t === "title" || t === "stat") && text("kicker", "Small line above", 80)}
      {(t === "title" || t === "quote") && text("sub", t === "quote" ? "Who said it" : "Line below", 200)}
      {["timeline", "compare", "list"].includes(t) && (
        <div className="space-y-2">
          <p className="text-[13px] font-medium text-muted">Entries</p>
          {items.map((x, i) => (
            <div key={i} className="flex gap-2">
              {t !== "list" && <Input aria-label={`Entry ${i + 1} figure`} className="w-20 shrink-0" maxLength={120} value={x.value ?? ""} onChange={(e) => setItem(i, "value", e.target.value)} />}
              <Input aria-label={`Entry ${i + 1} text`} maxLength={120} value={x.label ?? ""} onChange={(e) => setItem(i, "label", e.target.value)} />
              <Button variant="ghost" size="icon" aria-label={`Remove entry ${i + 1}`} onClick={() => set("items", items.filter((_, j) => j !== i))}><X /></Button>
            </div>
          ))}
          {items.length < 5 && <Button size="sm" variant="ghost" onClick={() => set("items", [...items, { value: "", label: "" }])}><Plus />Add entry</Button>}
        </div>
      )}
    </div>
  );
}
