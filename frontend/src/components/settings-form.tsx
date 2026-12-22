"use client";
import { useQuery } from "@tanstack/react-query";
import { Loader2, Play, RectangleHorizontal, RectangleVertical, Square } from "lucide-react";
import { useEffect, useRef, useState } from "react";
import { toast } from "sonner";
import { clock, sentence } from "@/lib/format";
import { ASPECTS, MIXES, MOODS, PLATFORMS, QUALITIES, RESOLUTIONS, STYLES, THEMES } from "@/lib/options";
import type { Integration, ProjectSettings, Voice } from "@/lib/types";
import { Button, Field, Input, Segmented, Select, Slider, Textarea, Toggle } from "./ui";

export type SettingsProps = { value: ProjectSettings; onChange: (v: ProjectSettings) => void };
const opts = (xs: readonly string[]) => xs.map((v) => ({ value: v, label: sentence(v) }));
const LENGTHS = [15, 30, 45, 60, 90, 120, 180, 300, 480, 600];

export function useVoices() {
  return useQuery<{ voices: Voice[]; errors: string[] }>({ queryKey: ["/voices"], staleTime: 300_000 });
}

/** The essentials: where it goes, its shape, length, look and voice. */
export function BasicSettings({ value: v, onChange }: SettingsProps) {
  const set = <K extends keyof ProjectSettings>(k: K, x: ProjectSettings[K]) => onChange({ ...v, [k]: x });
  const at = LENGTHS.reduce((best, s, i) => (Math.abs(s - v.seconds) < Math.abs(LENGTHS[best] - v.seconds) ? i : best), 0);
  return (
    <div className="grid gap-x-6 gap-y-5 sm:grid-cols-2">
      <Field label="Platform">{(id) => (
        <Select id={id} value={v.platform} options={PLATFORMS} onChange={(x) => {
          const p = PLATFORMS.find((y) => y.value === x)!;
          onChange({ ...v, platform: p.value, aspect: p.aspect });
        }} />
      )}</Field>
      <Field label="Shape">{() => (
        <Segmented label="Shape" value={v.aspect} onChange={(x) => set("aspect", x as ProjectSettings["aspect"])} options={ASPECTS.map((a) => ({
          value: a.value, label: a.value, icon: a.value === "9:16" ? <RectangleVertical /> : a.value === "16:9" ? <RectangleHorizontal /> : <Square />,
        }))} />
      )}</Field>
      {v.source === "idea" && (
        <Field label="Length" aside={clock(v.seconds)}>{(id) => <Slider id={id} label="Length" min={0} max={LENGTHS.length - 1} value={at} onChange={(i) => set("seconds", LENGTHS[i])} />}</Field>
      )}
      <Field label="Style">{(id) => <Select id={id} value={v.style} options={opts(STYLES)} onChange={(x) => set("style", x)} />}</Field>
      <VoicePicker value={v} onChange={onChange} />
    </div>
  );
}

export function VoicePicker({ value: v, onChange }: SettingsProps) {
  const q = useVoices();
  const audio = useRef<HTMLAudioElement | null>(null);
  const [busy, setBusy] = useState(false);
  useEffect(() => () => audio.current?.pause(), []);
  const voices = q.data?.voices ?? [];
  const mine = voices.filter((x) => !v.voice_provider || x.provider === v.voice_provider);
  const current = mine.find((x) => x.id === v.voice_id) ?? mine[0] ?? voices[0];
  const play = async () => {
    audio.current?.pause();
    setBusy(true);
    try {
      const r = await fetch("/api/voices/preview", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ provider: current.provider, voice_id: current.id, speed: v.voice_speed }) });
      if (!r.ok) throw new Error((await r.json()).detail);
      audio.current = new Audio(URL.createObjectURL(await r.blob()));
      await audio.current.play();
    } catch (e) {
      toast.error((e as Error).message);
    } finally {
      setBusy(false);
    }
  };
  return (
    <Field label="Voice" hint={q.data?.errors.length ? q.data.errors.join(" ") : undefined}>{(id) => (
      <div className="flex gap-2">
        <Select id={id} className="min-w-0 flex-1" disabled={!voices.length} value={current ? `${current.provider}/${current.id}` : ""}
          options={voices.length ? voices.map((x) => ({ value: `${x.provider}/${x.id}`, label: `${x.name}, ${[x.accent, x.gender].filter(Boolean).join(" ")}`, hint: x.description })) : [{ value: "", label: q.isLoading ? "Loading voices" : "No voice available" }]}
          onChange={(x) => { const i = x.indexOf("/"); onChange({ ...v, voice_provider: x.slice(0, i), voice_id: x.slice(i + 1) }); }} />
        <Button aria-label="Hear this voice" disabled={!current || current.provider !== "builtin" || busy} title={current && current.provider !== "builtin" ? "Samples play on the provider's site" : "Hear this voice"} onClick={play} className="w-9 px-0">
          {busy ? <Loader2 className="animate-spin" /> : <Play />}
        </Button>
      </div>
    )}</Field>
  );
}

export function AdvancedSettings({ value: v, onChange }: SettingsProps) {
  const set = <K extends keyof ProjectSettings>(k: K, x: ProjectSettings[K]) => onChange({ ...v, [k]: x });
  const integ = useQuery<{ items: Integration[]; order: Record<string, string[]> }>({ queryKey: ["/integrations"] });
  const choose = (cap: string) => [{ value: "", label: "Automatic" }, ...(integ.data?.order[cap] ?? []).map((id) => ({ value: id, label: integ.data!.items.find((i) => i.id === id)?.name ?? id }))];
  return (
    <div className="space-y-8">
      <Group title="Direction">
        <Field label="Audience">{(id) => <Input id={id} maxLength={200} value={v.audience} onChange={(e) => set("audience", e.target.value)} />}</Field>
        <Field label="Tone of voice">{(id) => <Input id={id} maxLength={120} value={v.tone} onChange={(e) => set("tone", e.target.value)} />}</Field>
        <Field label="Art direction" className="sm:col-span-2" hint="Lens, light, era, palette or references. Used in every generated picture.">{(id) => <Textarea id={id} rows={2} maxLength={600} value={v.look} onChange={(e) => set("look", e.target.value)} placeholder="35mm film, low winter sun, muted reds, heavy grain" />}</Field>
      </Group>
      <Group title="Pictures">
        <Field label="Picture source">{(id) => <Select id={id} value={v.visual_mix} options={MIXES} onChange={(x) => set("visual_mix", x as ProjectSettings["visual_mix"])} />}</Field>
        <Field label="Quality" hint={QUALITIES.find((q) => q.value === v.quality)?.hint}>{() => <Segmented label="Quality" value={v.quality} options={QUALITIES.map(({ value, label }) => ({ value, label }))} onChange={(x) => set("quality", x as ProjectSettings["quality"])} />}</Field>
        <Field label="Footage provider">{(id) => <Select id={id} value={v.video_provider ?? ""} options={choose("video")} onChange={(x) => set("video_provider", x || null)} />}</Field>
        <Field label="Still image provider">{(id) => <Select id={id} value={v.image_provider ?? ""} options={choose("image")} onChange={(x) => set("image_provider", x || null)} />}</Field>
        <Field label="Graphics theme">{(id) => <ThemeSelect id={id} auto value={v.theme} onChange={(x) => set("theme", x)} />}</Field>
        <Field label="Resolution">{(id) => <Select id={id} value={v.resolution} options={RESOLUTIONS} onChange={(x) => set("resolution", x as ProjectSettings["resolution"])} />}</Field>
      </Group>
      <Group title="Sound and captions">
        <Field label="Narration speed" aside={`${v.voice_speed.toFixed(2)}×`}>{(id) => <Slider id={id} label="Narration speed" min={0.7} max={1.3} step={0.05} value={v.voice_speed} onChange={(x) => set("voice_speed", Math.round(x * 100) / 100)} />}</Field>
        <Field label="Music mood">{(id) => <Select id={id} disabled={!v.music} value={v.music_mood} options={opts(["auto", ...MOODS])} onChange={(x) => set("music_mood", x)} />}</Field>
        <Toggle label="Music" checked={v.music} onChange={(x) => set("music", x)} />
        <Toggle label="Captions" checked={v.captions} onChange={(x) => set("captions", x)} />
        {v.captions && <Field label="Caption style">{() => <Segmented label="Caption style" value={v.caption_style} options={opts(["bold", "clean", "boxed"])} onChange={(x) => set("caption_style", x as ProjectSettings["caption_style"])} />}</Field>}
      </Group>
      <Group title="Check in with me">
        <Toggle label="Pause after the script" hint="Read and change it before anything is generated." checked={v.review_script} onChange={(x) => set("review_script", x)} />
        <Toggle label="Pause after the storyboard" hint="Check the shot list before paying for pictures." checked={v.review_storyboard} onChange={(x) => set("review_storyboard", x)} />
      </Group>
    </div>
  );
}

const Group = ({ title, children }: { title: string; children: React.ReactNode }) => (
  <fieldset>
    <legend className="mb-4 font-semibold">{title}</legend>
    <div className="grid gap-x-6 gap-y-5 sm:grid-cols-2">{children}</div>
  </fieldset>
);

export const ThemeSelect = ({ id, value, onChange, auto, disabled }: { id?: string; value: string; onChange: (v: string) => void; auto?: boolean; disabled?: boolean }) => (
  <Select id={id} value={value} disabled={disabled} onChange={onChange} options={[...(auto ? [{ value: "auto", label: "Match the topic" }] : []), ...THEMES.map((t) => ({
    value: t.value, label: t.label, icon: <span className="size-4 shrink-0 rounded ring-1 ring-line-strong" style={{ background: `linear-gradient(135deg, ${t.colors[0]} 50%, ${t.colors[1]} 50%)` }} />,
  }))]} />
);
