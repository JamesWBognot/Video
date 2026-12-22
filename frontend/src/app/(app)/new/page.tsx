"use client";
import { useMutation, useQuery } from "@tanstack/react-query";
import { ChevronRight, FileText, Layers, Lightbulb } from "lucide-react";
import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { Suspense, useDeferredValue, useMemo, useState } from "react";
import { toast } from "sonner";
import { AdvancedSettings, BasicSettings } from "@/components/settings-form";
import { Page, useMe } from "@/components/shell";
import { Button, buttonClass, Field, Input, Notice, Panel, Segmented, Textarea } from "@/components/ui";
import { api, refresh } from "@/lib/api";
import { clock, cn, plural, usd } from "@/lib/format";
import { DEFAULTS, KIND_LABEL } from "@/lib/options";
import type { Estimate, ProjectSettings } from "@/lib/types";

const SCRIPT_HELP = `# Title: The fastest stop in history

@stat value=1.80 | unit=seconds | label=McLaren, Qatar 2023
In 2023, McLaren changed four tyres in one point eight seconds.

Paragraphs without a direction line are designed for you.`;

type Check = { title: string; scenes: { narration: string; kind: string; template: string | null }[]; words: number; seconds: number };
type Mode = "idea" | "script" | "batch";

export default function NewPage() {
  return <Suspense><Create /></Suspense>;
}

function Create() {
  const me = useMe();
  const router = useRouter();
  const params = useSearchParams();
  const [mode, setMode] = useState<Mode>("idea");
  const [idea, setIdea] = useState(params.get("idea") ?? "");
  const [script, setScript] = useState("");
  const [title, setTitle] = useState("");
  const [list, setList] = useState("");
  const [advanced, setAdvanced] = useState(false);
  const [budget, setBudget] = useState("15");
  const [base, setBase] = useState<ProjectSettings>({ ...DEFAULTS, ...me.workspace.defaults });
  const text = useDeferredValue(script);

  const check = useQuery<Check>({
    queryKey: ["/script/check", text], enabled: mode === "script" && text.trim().length > 0, retry: false,
    queryFn: () => api("/script/check", "POST", { script: text }), placeholderData: (p) => p,
  });
  const settings = useMemo<ProjectSettings>(() => ({
    ...base, source: mode === "script" ? "script" : "idea",
    seconds: mode === "script" ? Math.min(600, Math.max(10, check.data?.seconds ?? 30)) : base.seconds,
  }), [base, mode, check.data?.seconds]);
  const est = useQuery<Estimate>({ queryKey: ["/estimate", settings], queryFn: () => api("/estimate", "POST", settings), placeholderData: (p) => p });

  const ideas = list.split("\n").map((x) => x.trim()).filter((x) => x.length > 2);
  const ready = mode === "idea" ? idea.trim().length > 2 : mode === "script" ? script.trim().length > 0 && !check.error : ideas.length > 0 && ideas.length <= 25;
  const cap = Number(budget) > 0 ? Number(budget) : undefined;
  const go = useMutation({
    mutationFn: async () => {
      if (mode === "batch") {
        await api("/projects/batch", "POST", { prompts: ideas, settings, budget_usd: cap });
        return null;
      }
      return (await api<{ id: string }>("/projects", "POST", { title, prompt: mode === "idea" ? idea : "", script: mode === "script" ? script : null, settings, budget_usd: cap })).id;
    },
    onSuccess: (id) => {
      refresh("/dashboard", "/projects");
      if (!id) toast.success(`${plural(ideas.length, "video")} in production`);
      router.push(id ? `/projects/${id}` : "/library");
    },
  });
  const count = mode === "batch" ? Math.max(1, ideas.length) : 1;
  const problems = est.data?.problems ?? [];

  return (
    <Page title="New video">
      <div className="grid gap-8 lg:grid-cols-[minmax(0,1fr)_320px]">
        <div className="min-w-0 space-y-8">
          <Segmented label="Start from" value={mode} onChange={(v) => setMode(v as Mode)} className="max-w-md" options={[
            { value: "idea", label: "An idea", icon: <Lightbulb /> }, { value: "script", label: "My script", icon: <FileText /> }, { value: "batch", label: "Several ideas", icon: <Layers /> },
          ]} />
          {mode === "idea" && (
            <Field label="What should the video be about?" hint="Name the angle if you have one. Facts are researched on the web and every claim keeps its source.">
              {(id) => <Textarea id={id} autoFocus rows={4} maxLength={4000} value={idea} onChange={(e) => setIdea(e.target.value)} className="text-base" placeholder="Create a 60-second cinematic video about the history of Formula 1" />}
            </Field>
          )}
          {mode === "batch" && (
            <Field label="One idea per line" aside={plural(ideas.length, "video")} hint="Up to 25. They share the settings below and render one after another.">
              {(id) => <Textarea id={id} autoFocus rows={7} value={list} onChange={(e) => setList(e.target.value)} placeholder={"How the halo changed Formula 1\nWhy the Lotus 79 was unbeatable\nThe fastest pit stop ever"} />}
            </Field>
          )}
          {mode === "script" && (
            <div className="space-y-4">
              <Field label="Your script" aside={check.data && !check.error && script ? `${check.data.words} words, about ${clock(check.data.seconds)}` : undefined} hint="A blank line starts a new scene. Your words are spoken exactly as written and are not fact-checked.">
                {(id) => <Textarea id={id} autoFocus rows={12} maxLength={40000} value={script} onChange={(e) => setScript(e.target.value)} className="font-mono text-[13px]" placeholder={SCRIPT_HELP} />}
              </Field>
              {check.error && script && <Notice tone="bad">{check.error.message}</Notice>}
              {!check.error && !!check.data?.scenes.length && script && (
                <ol className="flex gap-2 overflow-x-auto pb-1">
                  {check.data.scenes.map((s, i) => (
                    <li key={i} className="w-40 shrink-0 rounded-lg bg-panel p-2.5 text-xs">
                      <span className="text-faint">{i + 1}. {s.template ?? KIND_LABEL[s.kind]}</span>
                      <span className="mt-1 line-clamp-3 text-muted">{s.narration || "No narration"}</span>
                    </li>
                  ))}
                </ol>
              )}
              <details className="group text-[13px] text-muted">
                <summary className="flex w-fit items-center gap-1 font-medium hover:text-fg"><ChevronRight className="size-4 transition-transform group-open:rotate-90" />Direct a scene yourself</summary>
                <div className="mt-3 space-y-2 pl-5 leading-relaxed">
                  <p>Start a scene with a line such as <code className="font-mono text-fg">@stat value=1.80 | unit=seconds | label=Fastest pit stop</code>.</p>
                  <p>Graphics: title, statement, stat, timeline, compare, list, quote. Pictures: video, image, stock, followed by a description.</p>
                  <p>Lists are written as <code className="font-mono text-fg">items=1950: First race; 1978: Ground effect</code>. Add <code className="font-mono text-fg">transition=zoom</code> or <code className="font-mono text-fg">sfx=impact</code> to any scene.</p>
                </div>
              </details>
            </div>
          )}
          <Panel className="p-5"><BasicSettings value={settings} onChange={setBase} /></Panel>
          <div>
            <button type="button" aria-expanded={advanced} onClick={() => setAdvanced(!advanced)} className="flex items-center gap-1.5 font-medium text-muted hover:text-fg">
              <ChevronRight className={cn("size-4 transition-transform", advanced && "rotate-90")} />Advanced settings
            </button>
            {advanced && (
              <Panel className="mt-4 space-y-8 p-5">
                <AdvancedSettings value={settings} onChange={setBase} />
                {mode !== "batch" && <Field label="Working title" className="sm:max-w-sm" hint={mode === "idea" ? "The writer may improve it." : "Leave empty to use the script's title."}>{(id) => <Input id={id} maxLength={200} value={title} onChange={(e) => setTitle(e.target.value)} />}</Field>}
              </Panel>
            )}
          </div>
        </div>

        <aside className="lg:sticky lg:top-8 lg:self-start">
          <Panel className="p-5">
            <p className="text-[13px] text-muted">Expected cost{count > 1 ? ` for ${count} videos` : ""}</p>
            <p className="tnum mt-1 text-3xl font-semibold">{est.data ? usd(est.data.usd * count) : <span className="skeleton inline-block h-8 w-24 rounded" />}</p>
            {est.data?.billing_enabled && <p className="tnum text-[13px] text-muted">{(est.data.credits * count).toLocaleString("en-US")} of your {est.data.balance.toLocaleString("en-US")} credits</p>}
            {est.data && (
              <ul className="mt-4 space-y-2 border-t pt-4 text-[13px]">
                {est.data.lines.map((l) => (
                  <li key={l.label} className="flex justify-between gap-3">
                    <span className="min-w-0"><span className="block">{l.label}</span><span className="text-xs text-faint">{l.provider}{l.own_key && ", your key"}</span></span>
                    <span className="tnum shrink-0 text-muted">{l.usd ? usd(l.usd) : "Free"}</span>
                  </li>
                ))}
              </ul>
            )}
            {est.data && <p className="mt-4 text-xs leading-relaxed text-faint">Scenes can use: {est.data.picture_kinds.map((k) => KIND_LABEL[k].toLowerCase()).join(", ")}.</p>}
            <Field label="Never spend more than (US$)" className="mt-4">{(id) => <Input id={id} type="number" min={0.5} max={1000} step={0.5} value={budget} onChange={(e) => setBudget(e.target.value)} />}</Field>
            {problems.map((p) => <Notice key={p} tone="lamp" className="mt-4">{p}</Notice>)}
            {problems.length > 0 && <Link href="/settings?tab=integrations" className={buttonClass("secondary", "md", "mt-3 w-full")}>Connect providers</Link>}
            {go.error && <Notice tone="bad" className="mt-4">{go.error.message}</Notice>}
            <Button variant="primary" size="lg" className="mt-4 w-full" disabled={!ready || problems.length > 0 || !est.data} busy={go.isPending} onClick={() => go.mutate()}>
              {mode === "batch" ? `Produce ${plural(ideas.length, "video")}` : "Produce video"}
            </Button>
          </Panel>
        </aside>
      </div>
    </Page>
  );
}
