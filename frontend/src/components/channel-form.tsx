"use client";
import { useMutation, useQuery } from "@tanstack/react-query";
import { useRouter } from "next/navigation";
import { useState } from "react";
import { api, refresh } from "@/lib/api";
import { cn } from "@/lib/format";
import { DEFAULTS } from "@/lib/options";
import type { Channel, ProjectSettings } from "@/lib/types";
import { AdvancedSettings, BasicSettings } from "./settings-form";
import { useMe } from "./shell";
import { Button, Field, Input, Notice, Select, Textarea, Toggle } from "./ui";

export const DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];
export const scheduleText = (c: Pick<Channel, "weekdays" | "publish_time">) => (c.weekdays.length ? `${c.weekdays.length === 7 ? "Every day" : c.weekdays.map((d) => DAYS[d]).join(", ")} at ${c.publish_time}` : "No publishing days");
export type Connections = { youtube_configured: boolean; items: { id: string; platform: string; name: string }[] };
export const PRIVACY = [{ value: "private", label: "Private" }, { value: "unlisted", label: "Unlisted" }, { value: "public", label: "Public" }];

export function ChannelForm({ channel, onDone }: { channel?: Channel; onDone?: () => void }) {
  const me = useMe();
  const router = useRouter();
  const conns = useQuery<Connections>({ queryKey: ["/publishing/connections"] });
  const [f, setF] = useState(() => ({
    name: channel?.name ?? "", niche: channel?.niche ?? "", guidelines: channel?.guidelines ?? "", weekdays: channel?.weekdays ?? [0, 2, 4],
    publish_time: channel?.publish_time ?? "17:00", timezone: channel?.timezone ?? Intl.DateTimeFormat().resolvedOptions().timeZone, lead_hours: channel?.lead_hours ?? 24,
    active: channel?.active ?? false, require_approval: channel?.require_approval ?? true, connection_id: channel?.connection_id ?? null, privacy: channel?.privacy ?? "private",
    settings: { ...DEFAULTS, ...me.workspace.defaults, ...channel?.settings } as ProjectSettings,
  }));
  const set = (x: Partial<typeof f>) => setF({ ...f, ...x });
  const zones = Intl.supportedValuesOf("timeZone");
  const save = useMutation({
    mutationFn: () => api<Channel>(channel ? `/channels/${channel.id}` : "/channels", channel ? "PUT" : "POST", f),
    onSuccess: (c) => { refresh("/channels"); onDone?.(); if (!channel) router.push(`/channels/${c.id}`); },
    onError: () => {},
  });
  return (
    <form className="space-y-6" onSubmit={(e) => { e.preventDefault(); save.mutate(); }}>
      <div className="grid gap-5 sm:grid-cols-2">
        <Field label="Name">{(id) => <Input id={id} required maxLength={120} value={f.name} onChange={(e) => set({ name: e.target.value })} />}</Field>
        <Field label="Subject" hint="Topics are chosen inside this.">{(id) => <Input id={id} required minLength={3} maxLength={1000} value={f.niche} onChange={(e) => set({ niche: e.target.value })} placeholder="Formula 1 history and engineering" />}</Field>
        <Field label="House rules" className="sm:col-span-2">{(id) => <Textarea id={id} rows={2} maxLength={4000} value={f.guidelines} onChange={(e) => set({ guidelines: e.target.value })} placeholder="Always open with a number. No betting content." />}</Field>
      </div>
      <fieldset className="space-y-4 border-t pt-5">
        <legend className="sr-only">Schedule</legend>
        <div className="flex flex-wrap gap-1.5" role="group" aria-label="Publishing days">
          {DAYS.map((d, i) => {
            const on = f.weekdays.includes(i);
            return <button key={d} type="button" aria-pressed={on} onClick={() => set({ weekdays: on ? f.weekdays.filter((x) => x !== i) : [...f.weekdays, i].sort() })} className={cn("h-9 w-12 rounded-md font-medium ring-1 ring-inset", on ? "bg-fg text-bg ring-fg" : "text-muted ring-line-strong hover:text-fg")}>{d}</button>;
          })}
        </div>
        <div className="grid gap-5 sm:grid-cols-3">
          <Field label="Publish at">{(id) => <Input id={id} type="time" required value={f.publish_time} onChange={(e) => set({ publish_time: e.target.value })} />}</Field>
          <Field label="Time zone">{(id) => <Select id={id} value={f.timezone} options={(zones.includes(f.timezone) ? zones : [f.timezone, ...zones]).map((z) => ({ value: z, label: z.replaceAll("_", " ") }))} onChange={(v) => set({ timezone: v })} />}</Field>
          <Field label="Start production" hint="Leaves you time to review.">{(id) => <Select id={id} value={String(f.lead_hours)} options={[2, 6, 12, 24, 48, 72].map((h) => ({ value: String(h), label: `${h} hours before` }))} onChange={(v) => set({ lead_hours: Number(v) })} />}</Field>
        </div>
      </fieldset>
      <fieldset className="grid gap-5 border-t pt-5 sm:grid-cols-2">
        <legend className="sr-only">Publishing</legend>
        <Field label="Publish to" hint={conns.data?.items.length ? undefined : "Connect YouTube in Settings. Until then, finished videos are ready to download."}>{(id) => <Select id={id} value={f.connection_id ?? ""} options={[{ value: "", label: "Nowhere, prepare only" }, ...(conns.data?.items ?? []).map((c) => ({ value: c.id, label: `YouTube: ${c.name}` }))]} onChange={(v) => set({ connection_id: v || null })} />}</Field>
        <Field label="Visibility">{(id) => <Select id={id} value={f.privacy} options={PRIVACY} onChange={(v) => set({ privacy: v as Channel["privacy"] })} />}</Field>
        <Toggle label="Ask me before publishing" hint={f.require_approval ? "Recommended. Nothing goes out without you." : "Videos that pass every check go out on schedule without anyone looking."} checked={f.require_approval} onChange={(v) => set({ require_approval: v })} />
        <Toggle label="Channel is on" hint="Makes videos on the schedule above." checked={f.active} onChange={(v) => set({ active: v })} />
      </fieldset>
      <details className="border-t pt-5"><summary className="font-medium text-muted hover:text-fg">Video settings</summary><div className="mt-5 space-y-8"><BasicSettings value={{ ...f.settings, source: "idea" }} onChange={(settings) => set({ settings })} /><AdvancedSettings value={f.settings} onChange={(settings) => set({ settings })} /></div></details>
      {save.error && <Notice tone="bad">{save.error.message}</Notice>}
      <div className="flex justify-end"><Button type="submit" variant="primary" busy={save.isPending}>{channel ? "Save channel" : "Create channel"}</Button></div>
    </form>
  );
}
