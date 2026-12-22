"use client";
import { Film } from "lucide-react";
import Link from "next/link";
import { fileUrl } from "@/lib/api";
import { ago, clock, cn } from "@/lib/format";
import { STAGES } from "@/lib/options";
import type { Card, Stage, Status } from "@/lib/types";
import { Badge, Bar, type Tone } from "./ui";

const LABEL: Record<Status, [string, Tone]> = {
  draft: ["Draft", "neutral"], running: ["In production", "lamp"], review: ["Waiting for you", "cool"], paused: ["Paused", "cool"],
  complete: ["Finished", "good"], failed: ["Failed", "bad"], cancelled: ["Stopped", "neutral"],
};
export const stageLabel = (s: Stage) => STAGES.find((x) => x.id === s)?.label ?? s;

export function StatusBadge({ status, stage }: { status: Status; stage?: Stage }) {
  const [text, tone] = LABEL[status];
  return (
    <Badge tone={tone}>
      {status === "running" && <span className="size-1.5 rounded-full bg-lamp motion-safe:animate-pulse" />}
      {status === "running" && stage ? stageLabel(stage) : text}
    </Badge>
  );
}

/** Every poster sits in the same 4:3 well, whatever its shape, so mixed aspects still line up. */
export function Poster({ id, className }: { id: string | null; className?: string }) {
  return (
    <div className={cn("relative grid aspect-4/3 place-items-center overflow-hidden rounded-lg bg-black/40 ring-1 ring-inset ring-line", className)}>
      {id ? (
        <>
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img src={fileUrl(id)} alt="" className="absolute inset-0 size-full scale-110 object-cover opacity-35 blur-xl" />
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img src={fileUrl(id)} alt="" loading="lazy" className="absolute inset-0 size-full object-contain" />
        </>
      ) : <Film className="size-6 text-line-strong" strokeWidth={1.5} />}
    </div>
  );
}

export function ProjectCard({ p }: { p: Card }) {
  return (
    <Link href={`/projects/${p.id}`} className="group block rounded-lg">
      <div className="relative">
        <Poster id={p.poster_asset_id} className="transition group-hover:ring-line-strong" />
        <span className="absolute left-2 top-2"><StatusBadge status={p.status} stage={p.stage} /></span>
        {p.video_asset_id && <span className="tnum absolute bottom-2 right-2 rounded bg-black/75 px-1.5 py-0.5 font-mono text-[11px]">{clock(p.seconds)}</span>}
        {p.status === "running" && <Bar value={p.progress} label={`${p.title} progress`} className="absolute inset-x-2 bottom-2 bg-black/60" />}
      </div>
      <p className="mt-2.5 line-clamp-2 font-medium leading-snug group-hover:underline group-hover:decoration-line-strong group-hover:underline-offset-4">{p.title}</p>
      <p className="mt-0.5 text-xs text-faint">{p.aspect} · {ago(p.updated_at)}</p>
    </Link>
  );
}

export const CardGrid = ({ items }: { items: Card[] }) => (
  <div className="grid grid-cols-2 gap-x-4 gap-y-7 sm:grid-cols-3 xl:grid-cols-4">{items.map((p) => <ProjectCard key={p.id} p={p} />)}</div>
);
export const CardSkeleton = ({ n = 4 }: { n?: number }) => (
  <div className="grid grid-cols-2 gap-x-4 gap-y-7 sm:grid-cols-3 xl:grid-cols-4" aria-busy="true">
    {Array.from({ length: n }, (_, i) => <div key={i}><div className="skeleton aspect-4/3 rounded-lg" /><div className="skeleton mt-2.5 h-4 w-3/4 rounded" /></div>)}
  </div>
);
