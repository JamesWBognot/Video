"use client";
import { useMutation } from "@tanstack/react-query";
import { AlertTriangle, CheckCircle2, CircleDashed, Download, ExternalLink, FileArchive, Music, RefreshCw } from "lucide-react";
import { useState } from "react";
import { toast } from "sonner";
import { ThemeSelect } from "@/components/settings-form";
import { stageLabel } from "@/components/project-card";
import { Badge, Bar, Button, buttonClass, Field, Input, Notice, Segmented, Select, Slider, Textarea, Toggle } from "@/components/ui";
import { fileUrl } from "@/lib/api";
import { ago, bytes, clock, cn, sentence, usd } from "@/lib/format";
import { ASPECTS, GRADES, RESOLUTIONS } from "@/lib/options";
import type { Edit, Stage } from "@/lib/types";
import { useWork } from "./context";

export function ScriptPanel() {
  const { p, act, locked } = useWork();
  const [draft, setDraft] = useState(p.script);
  const [seen, setSeen] = useState(p.script);
  const [note, setNote] = useState("");
  if (JSON.stringify(seen) !== JSON.stringify(p.script)) { setSeen(p.script); setDraft(p.script); }
  const save = useMutation({ mutationFn: () => act("/script", "PUT", draft), onSuccess: () => toast.success("Script saved") });
  const rerun = useMutation({ mutationFn: (stage: "script" | "storyboard") => act("/rerun", "POST", { stage, note: note || null }), onSuccess: () => setNote("") });
  if (!draft) return <p className="p-5 text-muted">The script appears here once it is written.</p>;
  const own = p.settings.source === "script";
  const dirty = JSON.stringify(draft) !== JSON.stringify(p.script);
  const facts = p.research?.facts ?? [];
  if (own) {
    return (
      <div className="space-y-4 p-4">
        <p className="text-[13px] text-muted">This video uses your own script. Edit each line on its scene.</p>
        <pre className="whitespace-pre-wrap rounded-lg bg-bg/60 p-3 font-mono text-xs leading-relaxed text-muted">{p.source_script}</pre>
      </div>
    );
  }
  return (
    <div>
      <fieldset disabled={locked} className="space-y-5 p-4">
        <Field label="Title" aside={`${draft.title.length}/100`}>{(id) => <Input id={id} maxLength={200} value={draft.title} onChange={(e) => setDraft({ ...draft, title: e.target.value })} />}</Field>
        <Field label="Description">{(id) => <Textarea id={id} rows={3} maxLength={4000} value={draft.description} onChange={(e) => setDraft({ ...draft, description: e.target.value })} />}</Field>
        <div className="space-y-4 border-t pt-5">
          {draft.beats.map((b, i) => (
            <div key={i}>
              <Field label={sentence(b.purpose)} aside={`${b.narration.split(/\s+/).filter(Boolean).length} words`}>{(id) => <Textarea id={id} rows={3} value={b.narration} onChange={(e) => setDraft({ ...draft, beats: draft.beats.map((x, j) => (j === i ? { ...x, narration: e.target.value } : x)) })} />}</Field>
              {b.fact_numbers.map((n) => facts[n - 1] && (
                <a key={n} href={facts[n - 1].source_url} target="_blank" rel="noreferrer" className="mt-1.5 flex items-start gap-1.5 text-xs text-faint hover:text-fg"><ExternalLink className="mt-0.5 size-3 shrink-0" />{facts[n - 1].claim}</a>
              ))}
            </div>
          ))}
        </div>
        <div className="space-y-3 border-t pt-5">
          <Field label="Direction for a rewrite">{(id) => <Input id={id} maxLength={1000} value={note} onChange={(e) => setNote(e.target.value)} placeholder="Open on the crash, cut the second half" />}</Field>
          <div className="flex gap-2">
            <Button size="sm" className="flex-1" disabled={dirty} busy={rerun.isPending} onClick={() => rerun.mutate("script")}>Rewrite script</Button>
            <Button size="sm" className="flex-1" disabled={dirty} busy={rerun.isPending} onClick={() => rerun.mutate("storyboard")}>New storyboard</Button>
          </div>
          <p className="text-xs text-faint">A changed script reaches the film through a new storyboard, which replaces the current scenes.</p>
        </div>
      </fieldset>
      {dirty && (
        <div className="sticky bottom-0 flex justify-end gap-2 border-t bg-panel p-3">
          <Button onClick={() => setDraft(p.script)}>Discard</Button>
          <Button variant="primary" disabled={locked} busy={save.isPending} onClick={() => save.mutate()}>Save script</Button>
        </div>
      )}
    </div>
  );
}

export function ResearchPanel() {
  const { p } = useWork();
  const r = p.research;
  if (!r) return <p className="p-5 text-muted">{p.settings.source === "script" ? "No research was done, because this video uses your own script. Its claims have not been checked." : "Sources appear here once research is done."}</p>;
  return (
    <div className="space-y-6 p-4">
      <p>{r.summary}</p>
      <ol className="space-y-3">
        {r.facts.map((f, i) => (
          <li key={i} className="grid grid-cols-[1.5rem_minmax(0,1fr)] text-[13px]">
            <span className="tnum text-faint">{i + 1}</span>
            <span>{f.claim} <a href={f.source_url} target="_blank" rel="noreferrer" className="break-all text-faint underline underline-offset-2 hover:text-fg">{new URL(f.source_url).hostname}</a>{f.confidence !== "high" && <Badge className="ml-2">{sentence(f.confidence)} confidence</Badge>}</span>
          </li>
        ))}
      </ol>
      {r.cautions.length > 0 && <Notice>{r.cautions.map((c) => <p key={c}>{c}</p>)}</Notice>}
    </div>
  );
}

const BASE: Edit = { music_db: -17, sfx_db: 0, captions: true, caption_style: "bold", theme: "midnight", grade: "cinematic", grain: 4, music: true };

export function MixPanel() {
  const { p, act, locked } = useWork();
  const [e, setE] = useState<Edit>({ ...BASE, ...p.edit });
  const save = async (patch: Partial<Edit>) => { try { await act("/edit", "PATCH", patch); } catch (x) { toast.error((x as Error).message); setE({ ...BASE, ...p.edit }); } };
  const set = (patch: Partial<Edit>, commit = true) => { setE({ ...e, ...patch }); if (commit) void save(patch); };
  const music = useMutation({ mutationFn: () => act("/music"), onSuccess: () => toast.success("Making a new score") });
  const slide = (k: "music_db" | "sfx_db" | "grain", label: string, min: number, max: number, unit: string) => (
    <Field label={label} aside={`${e[k] > 0 && unit === "dB" ? "+" : ""}${e[k]} ${unit}`}>{(id) => <Slider id={id} label={label} disabled={locked} min={min} max={max} value={e[k]} onChange={(v) => set({ [k]: v }, false)} onCommit={(v) => save({ [k]: v })} />}</Field>
  );
  return (
    <div className="space-y-6 p-4">
      <section className="space-y-4">
        <Toggle label="Music" disabled={locked} checked={e.music} onChange={(v) => set({ music: v })} />
        {p.music_asset_id && <audio key={p.music_asset_id} controls preload="none" src={fileUrl(p.music_asset_id)} className="h-9 w-full" />}
        {slide("music_db", "Music level under the voice", -40, 0, "dB")}
        {slide("sfx_db", "Sound effects", -30, 12, "dB")}
        <Button size="sm" className="w-full" disabled={locked || !p.scenes.length} busy={music.isPending || !!p.active_jobs["scene.voice"]} onClick={() => music.mutate()}><Music />Make a new score</Button>
      </section>
      <section className="space-y-4 border-t pt-5">
        <Toggle label="Captions" disabled={locked} checked={e.captions} onChange={(v) => set({ captions: v })} />
        {e.captions && <Segmented label="Caption style" value={e.caption_style} onChange={(v) => set({ caption_style: v })} options={["bold", "clean", "boxed"].map((v) => ({ value: v, label: sentence(v) }))} />}
      </section>
      <section className="space-y-4 border-t pt-5">
        <Field label="Graphics theme">{(id) => <ThemeSelect id={id} disabled={locked} value={e.theme} onChange={(v) => set({ theme: v })} />}</Field>
        <Field label="Colour grade" hint="Applies to pictures and footage.">{(id) => <Select id={id} disabled={locked} value={e.grade} options={GRADES.map((v) => ({ value: v, label: sentence(v) }))} onChange={(v) => set({ grade: v })} />}</Field>
        {slide("grain", "Film grain", 0, 12, "")}
      </section>
    </div>
  );
}

export function QualityPanel() {
  const { p, seek, select } = useWork();
  if (!p.qa) return <p className="p-5 text-muted">Checks run on the finished cut and report here.</p>;
  return (
    <div className="space-y-5 p-4">
      <div className="flex items-center gap-2.5">
        {p.qa.passed ? <CheckCircle2 className="size-5 text-good" /> : <AlertTriangle className="size-5 text-bad" />}
        <span className="font-semibold">{p.qa.passed ? "Passed the checks that ran" : "Problems found"}</span>
        <span className="ml-auto text-xs text-faint">{ago(p.qa.at)}</span>
      </div>
      <ul className="space-y-3">
        {p.qa.checks.map((c) => (
          <li key={c.name} className="flex gap-3 text-[13px]">
            {c.ran ? <CheckCircle2 className="mt-0.5 size-4 shrink-0 text-muted" /> : <CircleDashed className="mt-0.5 size-4 shrink-0 text-faint" />}
            <span><span className="font-medium">{c.name}</span>{!c.ran && <span className="text-faint"> (not run)</span>}<span className="block text-muted">{c.detail}</span></span>
          </li>
        ))}
      </ul>
      {p.qa.findings.length > 0 && (
        <ul className="space-y-1 border-t pt-4">
          {p.qa.findings.map((f, i) => (
            <li key={i}>
              <button className="flex w-full gap-3 rounded-md p-2 text-left text-[13px] hover:bg-raised" onClick={() => { if (f.scene_id) select(f.scene_id); if (f.at != null) seek(f.at); }}>
                <Badge tone={f.severity === "error" ? "bad" : "neutral"}>{f.at != null ? clock(f.at, true) : sentence(f.code)}</Badge><span>{f.message}</span>
              </button>
            </li>
          ))}
        </ul>
      )}
      {p.needs_render && <Notice>These results are for the last render, before your edits.</Notice>}
    </div>
  );
}

export function ExportPanel() {
  const { p, act, locked } = useWork();
  const [aspect, setAspect] = useState<string>(p.aspect === "9:16" ? "16:9" : "9:16");
  const [res, setRes] = useState("1080p");
  const add = useMutation({ mutationFn: () => act("/exports", "POST", { aspect, resolution: res }) });
  const redo = useMutation({ mutationFn: (e: { aspect: string; resolution: string }) => act("/exports", "POST", e) });
  return (
    <div className="space-y-6 p-4">
      <ul className="space-y-3">
        {p.exports.map((e) => (
          <li key={e.id} className="rounded-lg bg-raised p-3">
            <div className="flex items-center gap-2">
              <span className="font-medium">{e.aspect}, {e.resolution}</span>
              {e.is_master && <Badge>Main</Badge>}
              {e.outdated && e.status === "ready" && <Badge tone="lamp">Older edit</Badge>}
              <span className="tnum ml-auto text-xs text-faint">{e.seconds ? clock(e.seconds) : ""}</span>
            </div>
            {(e.status === "rendering" || e.status === "queued") && <Bar value={e.progress} label="Rendering" className="mt-3" />}
            {e.status === "failed" && <p className="mt-2 text-[13px] text-bad">{e.error}</p>}
            {e.video_asset_id && e.status === "ready" && (
              <div className="mt-3 flex flex-wrap gap-2">
                <a className={buttonClass("primary", "sm")} href={fileUrl(e.video_asset_id, true)} download><Download />Video</a>
                {e.srt_asset_id && <a className={buttonClass("secondary", "sm")} href={fileUrl(e.srt_asset_id, true)} download>Subtitles</a>}
                {e.poster_asset_id && <a className={buttonClass("secondary", "sm")} href={fileUrl(e.poster_asset_id, true)} download>Poster</a>}
                {!e.is_master && <Button size={e.outdated ? "sm" : "icon"} variant={e.outdated ? "secondary" : "ghost"} title="Render this version again" aria-label="Render this version again" disabled={locked} onClick={() => redo.mutate({ aspect: e.aspect, resolution: e.resolution })}><RefreshCw />{e.outdated && "Update"}</Button>}
              </div>
            )}
          </li>
        ))}
        {!p.exports.length && <p className="text-muted">Finished files appear here.</p>}
      </ul>
      {p.status === "complete" && (
        <section className="space-y-4 border-t pt-5">
          <h3 className="font-semibold">Another version</h3>
          <p className="text-[13px] text-muted">Graphics and captions are laid out again for the new shape. Footage is re-framed around its centre.</p>
          <Segmented label="Shape" value={aspect} onChange={setAspect} options={ASPECTS.map((a) => ({ value: a.value, label: a.value }))} />
          <Select label="Resolution" value={res} onChange={setRes} options={RESOLUTIONS} />
          <Button className="w-full" busy={add.isPending} disabled={locked} onClick={() => add.mutate()}>Render this version</Button>
        </section>
      )}
      {p.scenes.length > 0 && (
        <section className="border-t pt-5">
          <a className={buttonClass("secondary", "md", "w-full")} href={`/api/projects/${p.id}/bundle`} download><FileArchive />Download project files</a>
          <p className="mt-2 text-xs text-faint">Every up-to-date version, subtitle, picture, voice line and the project as JSON. About {bytes(p.assets.reduce((n, a) => n + a.size_bytes, 0))}.</p>
        </section>
      )}
    </div>
  );
}

export function ActivityPanel() {
  const { p } = useWork();
  return (
    <div className="p-4">
      <dl className="mb-5 grid grid-cols-2 gap-4 border-b pb-5 text-[13px]">
        <div><dt className="text-faint">Provider spend</dt><dd className="tnum font-medium">{usd(p.spent_usd)} of {usd(p.budget_usd)}</dd></div>
        <div><dt className="text-faint">Credits</dt><dd className="tnum font-medium">{p.credits_spent}</dd></div>
      </dl>
      <ol className="space-y-3 text-[13px]">
        {p.events.map((e) => (
          <li key={e.id} className="grid grid-cols-[4rem_minmax(0,1fr)] gap-3">
            <time className="tnum font-mono text-xs text-faint" dateTime={e.at}>{new Date(e.at).toLocaleTimeString(undefined, { hour: "2-digit", minute: "2-digit", second: "2-digit", hour12: false })}</time>
            <span className={cn(e.level === "error" && "text-bad", e.level === "warn" && "text-lamp")}><span className="text-faint">{stageLabel(e.stage as Stage)}: </span>{e.message}</span>
          </li>
        ))}
      </ol>
    </div>
  );
}
